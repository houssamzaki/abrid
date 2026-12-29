"""Run edition-scoped OCR on explicit 1-based PDF pages. Results stay quarantined."""
import argparse
import json
from pathlib import Path

import pymupdf

from corpus import CORPUS, digest, freeze, jsontext, read_manifest, validate
from process import quality

def sample(row, numbers, dpi=250):
    root = CORPUS/"Derived/ocr"
    language = {"ar":"ara","fr":"fra"}[row["language"]]
    trained = root/"tessdata"/(language+".traineddata")
    config = dict(engine="Tesseract via MuPDF",pymupdf=pymupdf.VersionBind,mupdf=pymupdf.VersionFitz,
                  dpi=dpi,full_page=True,language=language,traineddata_sha256=digest(trained.read_bytes()))
    with pymupdf.open(stream=validate(row),filetype="pdf") as doc:
        for n in numbers:
            if not 1 <= n <= len(doc):
                raise ValueError("page out of range")
            page=doc[n-1]
            tp=page.get_textpage_ocr(language=language,dpi=dpi,full=True,tessdata=str(trained.parent))
            text=page.get_text(textpage=tp)
            record=dict(document_id=row["document_id"],source_url=row["source_url"],page=n,config=config,
                        text=text,quality=quality(text,row["language"]),review="unverified; excluded from index")
            path=root/"samples"/f"{row['sha256']}-p{n}-{digest(jsontext(record).encode())[:12]}.json"
            freeze(path,jsontext(record)+"\n")
            print(path.name,record["quality"],len(text))

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("manifest",type=Path)
    ap.add_argument("document_id")
    ap.add_argument("pages",type=int,nargs="+")
    args=ap.parse_args()
    rows=[r for r in read_manifest(args.manifest) if r["document_id"]==args.document_id]
    if len(rows)!=1:
        ap.error("select one manifest edition")
    sample(rows[0],args.pages)
