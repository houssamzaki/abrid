"""Offline final integrity audit of originals, extracted pages, chunks and the index."""
import argparse
import json
from collections import Counter
from pathlib import Path

from corpus import CORPUS, REGISTRY, digest, jsontext, read_manifest, validate
from retrieve import EXPERIMENT, readonly

def require(ok, msg):
    if not ok:
        raise ValueError(msg)

def audit(snapshot,index):
    rows=read_manifest(REGISTRY/"document-registry.csv")
    require(rows==read_manifest(snapshot/"document-registry.csv"),"stale source registry")
    by_id={r["document_id"]:r for r in rows}
    require(len(by_id)==len(rows),"duplicate registered edition")
    reports=json.loads((snapshot/"quality.json").read_bytes())["documents"]
    pages={}
    for r in reports:
        row=by_id[r["document_id"]]
        validate(row)
        require(not r.get("error") and not r["page_errors"],"processing error")
        p=[json.loads(l) for l in (CORPUS/r["pages_path"]).read_text("utf-8").splitlines()]
        require([i["page"] for i in p]==list(range(1,int(row["page_count"])+1)),"page order")
        require(all(i["document_id"]==row["document_id"] for i in p),"page source")
        pages[row["document_id"]]=p
    require(set(pages)==set(by_id),"missing edition")
    checked={}
    with (snapshot/"chunks.jsonl").open(encoding="utf-8") as f:
        for line in f:
            c=json.loads(line)
            k=c["chunk_id"]
            doc=c["document_id"]
            start,end=c["page_start"],c["page_end"]
            require(k not in checked and k==digest(jsontext([doc,start,end,c["article_number"],c["text"]]).encode()),"chunk ID")
            require(1<=start<=end<=len(pages[doc]),"page bounds")
            src=pages[doc][start-1:end]
            require(all(p["quality"]=="text" for p in src) and c["text"] in "".join(p["text"] for p in src),"page text mismatch")
            require(all(c[n]==by_id[doc][n] for n in ("legal_identifier","legal_status","source_url","language","edition_date")),"metadata mismatch")
            checked[k]=c
    approved={c["chunk_id"]:c for c in json.loads((EXPERIMENT/"reviewed-passages.json").read_bytes())}
    with readonly(index) as db:
        require(db.execute("PRAGMA integrity_check").fetchone()==("ok",),"SQLite integrity")
        indexed={k:json.loads(p) for k,p in db.execute("SELECT chunk,payload FROM passage")}
        require(approved.keys()==indexed.keys(),"index scope changed")
        for k,c in indexed.items():
            raw=checked[k]
            require(not raw["boundary_review"] and c["legal_status"]!="repealed","ineligible chunk")
            require(c["text"]==approved[k].get("transcription",raw["text"]),"indexed text mismatch")
            require(all(c[n]==raw[n] for n in ("document_id","page_start","page_end","source_url","legal_status")),"index provenance")
    for path in (CORPUS/"Batch-01").glob("manifest*.csv"):
        for r in read_manifest(path):
            require(r["document_id"] in by_id and r["sha256"]==by_id[r["document_id"]]["sha256"] and
                    r["local_path"]==by_id[r["document_id"]]["local_path"],"acquisition snapshot mismatch")
    return dict(documents=len(rows),pages=sum(map(len,pages.values())),candidate_chunks=len(checked),
                indexed=len(indexed),languages=dict(Counter(r["language"] for r in rows)),
                statuses=dict(Counter(r["legal_status"] for r in rows)))

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("snapshot",type=Path)
    ap.add_argument("index",type=Path)
    args=ap.parse_args()
    print(jsontext(audit(args.snapshot,args.index)))
