"""Evaluate edition lookup and abstentions separately. One expected article per positive."""
import argparse
import json
from pathlib import Path

from corpus import digest, freeze, jsontext
from retrieve import EXPERIMENT, readonly, search

def evaluate(conn, cases, mode, k):
    results=[]
    for case in cases:
        if case["verification"]=="unverified":
            results.append(dict(case_id=case["case_id"],outcome="unscored"))
            continue
        hits=search(conn,case["question"],k,mode=mode,**case["filters"])
        ids=[h["chunk_id"] for h in hits]
        positive=case["kind"]=="article"
        current=case["filters"].get("status")=="current"
        results.append(dict(case_id=case["case_id"],language=case["language"],kind=case["kind"],
                            outcome=("hit" if case["expected_chunk"] in ids else "miss") if positive else ("false_return" if hits else "abstained"),
                            document_hit=any(h["document_id"]==case["expected_document"] for h in hits),
                            article_hit=any(h["document_id"]==case["expected_document"] and h["article_number"]==case["expected_article"] for h in hits),
                            rank=(ids.index(case["expected_chunk"])+1) if positive and case["expected_chunk"] in ids else None,
                            incorrect_current=sum(current and h["legal_status"]!="current" for h in hits),returned=ids))
    pos=[r for r in results if r.get("kind")=="article"]
    negatives=[r for r in results if r["outcome"] in ("false_return","abstained")]
    return dict(mode=mode,k=k,positives=len(pos),document_hits=sum(r["document_hit"] for r in pos),
                article_hits=sum(r["article_hit"] for r in pos),recall_at_k=sum(r["outcome"]=="hit" for r in pos)/len(pos),
                correct_abstentions=sum(r["outcome"]=="abstained" for r in negatives),negatives=len(negatives),
                incorrect_current=sum(r.get("incorrect_current",0) for r in results),results=results)

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("index",type=Path)
    ap.add_argument("--questions",type=Path,default=EXPERIMENT/"questions.jsonl")
    args=ap.parse_args()
    question_bytes=args.questions.read_bytes()
    cases=[json.loads(line) for line in question_bytes.decode("utf-8").splitlines()]
    with readonly(args.index) as conn:
        modes=["keyword","semantic","hybrid"] if conn.execute("SELECT semantic FROM config").fetchone()[0] else ["keyword"]
        runs=[evaluate(conn,cases,mode,k) for mode in modes for k in (1,3,5)]
    result=dict(index_sha256=digest(args.index.read_bytes()),runs=runs)
    if args.questions != EXPERIMENT/"questions.jsonl":
        result["questions_sha256"]=digest(question_bytes)
    out=EXPERIMENT/("evaluation-"+digest(jsontext(result).encode())[:12]+".json")
    freeze(out,jsontext(result)+"\n")
    for run in runs:
        print(run["mode"],run["k"],run["document_hits"],run["article_hits"],run["positives"],run["correct_abstentions"],run["negatives"])
    print(out)
