"""Offline, version-filtered passage retrieval over an explicitly reviewed sample."""
import argparse
import json
import math
import re
import sqlite3
import struct
import unicodedata
from collections import Counter
from contextlib import closing
from functools import lru_cache
from pathlib import Path

from corpus import CORPUS, ROOT, digest, freeze, jsontext, official

MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
REV = "faf4aa4225822f3bc6376869cb1164e8e3feedd0"
EXPERIMENT = ROOT/"08-Experiments/Retrieval"
STOP = set("a au aux ce ces dans de des du en est et il la le les ma mon ou par pour que quel quelle quelles quels qui sa se son sur un une à أي أن أو التي الذي على عن في ما من هل هو هي و واش شنو".split())

# shortcut: calibrated on the reviewed demo corpus, re-evaluate when the index or model changes.
MIN_COSINE = 0.35
CASE_REFERENCE = re.compile(
    r"^(?:quel(?:le)? est|donne[ -]moi|indique[ -]moi|retrouve)"
    r"\s+(?:le |la )?(?:numero(?: de suivi)?|reference|statut|etat)"
    r"(?: personnel(?:le)?)?\s+(?:de )?(?:mon|ma|mes)\s+(?:dossier|demande|declaration|plainte)\b"
    r"|^ou en (?:est|sont)\s+(?:mon|ma|mes)\s+(?:dossier|demande|declaration|plainte)\b"
    r"|^(?:ما هو|ماهو|شنو|اعطني|اعطيني)\s+رقم\s+"
    r"(?:(?:ملفي|طلبي|شكايتي)|(?:الملف|الطلب|الشكاية)\s+ديالي)\b"
)


def normalize(text):
    norm = unicodedata.normalize("NFKD", text.casefold())
    return "".join(c for c in norm if unicodedata.category(c) != "Mn")


def terms(text):
    return list(dict.fromkeys(w for w in re.findall(r"[^\W_]+", normalize(text)) if len(w)>1 and w not in STOP))

@lru_cache(maxsize=1)
def encoder():
    from fastembed import TextEmbedding
    path=CORPUS/"Derived/models"/REV
    if not (path/"model_optimized.onnx").is_file():
        raise FileNotFoundError(f"missing pinned model: {path}")
    return TextEmbedding(MODEL,specific_model_path=str(path),local_files_only=True,threads=2)

def build(snapshot, approved, semantic=True):
    reviews={r['chunk_id']:r for r in approved}
    wanted=set(reviews)
    if len(wanted)!=len(approved):
        raise ValueError('duplicate review')
    if not wanted:
        raise ValueError("empty passage approval list")
    items=[]
    with (snapshot/"chunks.jsonl").open(encoding="utf-8") as f:
        for line in f:
            c=json.loads(line)
            if c["chunk_id"] not in wanted:
                continue
            official(c["source_url"])
            identity=[c[k] for k in ("document_id","page_start","page_end","article_number","text")]
            if digest(jsontext(identity).encode())!=c["chunk_id"]:
                raise ValueError("candidate text or source span changed after review")
            if c["boundary_review"] or not c["article_number"] or c["legal_status"]=="repealed":
                raise ValueError("ineligible reviewed passage")
            review=reviews[c["chunk_id"]]
            if any(review[k]!=c[k] for k in ("document_id","article_number","page_start","page_end")):
                raise ValueError("review source mismatch")
            if "transcription" in review:
                c["native_text"]=c["text"]
                c["text"]=review["transcription"]
                c["text_origin"]="page-checked transcription"
            else:
                c["text_origin"]="page-checked native extraction"
            items.append(c)
    if len(items)!=len(wanted) or len({c["chunk_id"] for c in items})!=len(items):
        raise ValueError("reviewed passage IDs did not resolve uniquely")
    db=sqlite3.connect(":memory:")
    db.executescript("""
    CREATE TABLE passage(id INTEGER PRIMARY KEY, chunk TEXT UNIQUE, doc TEXT, lang TEXT, status TEXT, payload TEXT, vector BLOB);
    CREATE VIRTUAL TABLE terms_idx USING fts5(terms);
    CREATE TABLE config(semantic INTEGER, model TEXT, revision TEXT);
    """)
    db.execute("INSERT INTO config VALUES (?,?,?)",(semantic,MODEL if semantic else "",REV if semantic else ""))
    vectors=encoder().embed([c["text"] for c in items]) if semantic else (None for c in items)
    for i,(c,vector) in enumerate(zip(items,vectors,strict=True),1):
        blob=vector.astype("<f4").tobytes() if semantic else None
        db.execute("INSERT INTO passage VALUES (?,?,?,?,?,?,?)",(i,c["chunk_id"],c["document_id"],c["language"],c["legal_status"],jsontext(c),blob))
        db.execute("INSERT INTO terms_idx(rowid,terms) VALUES (?,?)",(i," ".join(terms(c["text"]))))
    db.commit()
    data=db.serialize()
    db.close()
    path=EXPERIMENT/"indexes"/(digest(data)[:16]+".sqlite")
    freeze(path,data)
    return path

def search(db, query, k=5, language=None, document_id=None, status="current", mode="hybrid"):
    if not 1<=k<=100 or mode not in {"keyword","semantic","hybrid"} or status not in {"edition","unknown","historical","current","repealed"}:
        raise ValueError("invalid retrieval options")
    words=terms(query)
    if not words or CASE_REFERENCE.search(normalize(query).strip()):
        return []
    predicates=["p.status != 'repealed'"]
    args=[]
    for key,value in [("lang",language),("doc",document_id),("status",None if status=="edition" else status)]:
        if value is not None:
            predicates.append("p."+key+"=?")
            args.append(value)
    where=" AND ".join(predicates)
    rows=db.execute("SELECT p.id,p.payload,p.vector FROM passage p WHERE "+where,args).fetchall()
    if not rows:
        return []
    ranks = Counter()
    eligible = {i for i, _, _ in rows}
    if mode in {"semantic", "hybrid"}:
        if db.execute("SELECT semantic,revision FROM config").fetchone() != (1, REV):
            raise ValueError("semantic mode requires the matching vector index")
        vector = list(next(iter(encoder().embed([query]))))
        query_length = math.hypot(*vector)
        similarities = []
        for i, _, blob in rows:
            candidate = struct.unpack("<" + "f" * (len(blob) // 4), blob)
            magnitude = query_length * math.hypot(*candidate)
            if magnitude == 0:
                continue
            cosine = math.fsum(float(a) * b for a, b in zip(vector, candidate, strict=True)) / magnitude
            if cosine >= MIN_COSINE:
                similarities.append((cosine, i))
        eligible = {i for _, i in similarities}
        for rank, (_, i) in enumerate(sorted(similarities, key=lambda x: (-x[0], x[1])), 1):
            ranks[i] += 1 / (30 + rank)
    if mode in {"keyword", "hybrid"}:
        match = " OR ".join('"' + word + '"' for word in words[:50])
        hits = db.execute(
            "SELECT p.id FROM terms_idx JOIN passage p ON p.id=terms_idx.rowid "
            "WHERE terms_idx MATCH ? AND " + where + " ORDER BY bm25(terms_idx),p.id", [match, *args]
        )
        for rank, i in enumerate((i for (i,) in hits if i in eligible), 1):
            ranks[i] += 1 / (30 + rank)
    payload={i:json.loads(p) for i,p,_ in rows}
    return [dict(payload[i],score=ranks[i],citation=payload[i]["source_url"]+"#page="+str(payload[i]["page_start"]))
            for i in sorted(ranks,key=lambda i:(-ranks[i],i))[:k]]

def readonly(path):
    return closing(sqlite3.connect(path.resolve().as_uri()+"?mode=ro",uri=True))

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    sub=ap.add_subparsers(dest="action",required=True)
    b=sub.add_parser("build")
    b.add_argument("snapshot",type=Path)
    b.add_argument("--keyword-only",action="store_true")
    s=sub.add_parser("search")
    s.add_argument("index",type=Path)
    s.add_argument("query")
    s.add_argument("--language",choices=["ar","fr"])
    s.add_argument("--document-id")
    s.add_argument("--status",default="current",choices=["current","historical","unknown","edition","repealed"])
    s.add_argument("--mode",default="hybrid",choices=["hybrid","semantic","keyword"])
    s.add_argument("-k",type=int,default=5)
    args=ap.parse_args()
    if args.action=="build":
        approved=json.loads((EXPERIMENT/"reviewed-passages.json").read_text("utf-8"))
        print(build(args.snapshot,approved,not args.keyword_only))
    else:
        with readonly(args.index) as conn:
            print(jsontext(search(conn,args.query,args.k,args.language,args.document_id,args.status,args.mode)))
