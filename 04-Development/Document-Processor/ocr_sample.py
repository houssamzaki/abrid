"""Run edition-scoped OCR on explicit 1-based PDF pages. Results stay quarantined."""
import argparse
import json
from pathlib import Path

import pymupdf

from corpus import CORPUS, digest, freeze, jsontext, read_manifest, validate
from process import quality

def column_text(page, dpi, language, tessdata):
    """Read the explicitly selected French, left-to-right two-column layout."""
    bounds = page.rect
    mid = (bounds.x0 + bounds.x1) / 2
    regions = (
        pymupdf.Rect(bounds.x0, bounds.y0, mid, bounds.y1),
        pymupdf.Rect(mid, bounds.y0, bounds.x1, bounds.y1),
    )
    columns = []
    for region in regions:
        pixmap = page.get_pixmap(dpi=dpi, clip=region)
        pdf = pixmap.pdfocr_tobytes(language=language, tessdata=tessdata)
        with pymupdf.open(stream=pdf, filetype="pdf") as scanned:
            columns.append(scanned[0].get_text())
    return columns

def sample(row, numbers, dpi=250, two_columns=False):
    root = CORPUS/"Derived/ocr"
    language = {"ar":"ara","fr":"fra"}[row["language"]]
    trained = root/"tessdata"/(language+".traineddata")
    config = dict(engine="Tesseract via MuPDF",pymupdf=pymupdf.VersionBind,mupdf=pymupdf.VersionFitz,
                  dpi=dpi,full_page=True,language=language,traineddata_sha256=digest(trained.read_bytes()))
    if two_columns and language != "fra":
        raise ValueError("two-column mode is for French left-to-right pages")
    if two_columns:
        config.update(full_page=False, layout="two equal columns, left then right")
    with pymupdf.open(stream=validate(row),filetype="pdf") as doc:
        for n in numbers:
            if not 1 <= n <= len(doc):
                raise ValueError("page out of range")
            page=doc[n-1]
            if two_columns:
                columns = column_text(page, dpi, language, str(trained.parent))
                text = "\n".join(columns)
            else:
                tp=page.get_textpage_ocr(language=language,dpi=dpi,full=True,tessdata=str(trained.parent))
                text=page.get_text(textpage=tp)
            record=dict(document_id=row["document_id"],source_url=row["source_url"],page=n,config=config,
                        text=text,quality=quality(text,row["language"]),review="unverified; excluded from index")
            if two_columns:
                record["columns"] = columns
            path=root/"samples"/f"{row['sha256']}-p{n}-{digest(jsontext(record).encode())[:12]}.json"
            freeze(path,jsontext(record)+"\n")
            print(path.name,record["quality"],len(text))

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("manifest",type=Path)
    ap.add_argument("document_id")
    ap.add_argument("pages",type=int,nargs="+")
    ap.add_argument("--two-columns",action="store_true",help="French pages with two equal-width columns")
    args=ap.parse_args()
    rows=[r for r in read_manifest(args.manifest) if r["document_id"]==args.document_id]
    if len(rows)!=1:
        ap.error("select one manifest edition")
    sample(rows[0],args.pages,two_columns=args.two_columns)
