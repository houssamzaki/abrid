"""Run edition-scoped OCR on explicit 1-based PDF pages. Results stay quarantined."""
import argparse
from pathlib import Path

import pymupdf

from corpus import CORPUS, digest, freeze, jsontext, read_manifest, validate
from process import quality

FRENCH_DECREE_SHA256 = "0a930a84d692c5b7e82a328970c52f10c52ee55ba75bb974918f0694a901365b"
# shortcut: measured PDF-point bounds for this pinned scan, add a reviewed layout for another edition.
DECREE_DIVIDERS = (307, 288, 309, 295, 302)


def column_regions(page, sha256):
    bounds = page.rect
    if sha256 == FRENCH_DECREE_SHA256:
        divider = DECREE_DIVIDERS[page.number]
        # The gazette rule above the following instrument is at y=313 on page 5.
        right_bottom = 309 if page.number == 4 else bounds.y1
        return (
            pymupdf.Rect(bounds.x0, 63, divider - 2, bounds.y1),
            pymupdf.Rect(divider + 2, 63, bounds.x1, right_bottom),
        )
    middle = (bounds.x0 + bounds.x1) / 2
    return (
        pymupdf.Rect(bounds.x0, bounds.y0, middle, bounds.y1),
        pymupdf.Rect(middle, bounds.y0, bounds.x1, bounds.y1),
    )


def column_text(page, regions, dpi, language, tessdata):
    """Read the explicitly selected French, left-to-right two-column layout."""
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
        layout = "two equal columns, left then right"
        if row["sha256"] == FRENCH_DECREE_SHA256:
            layout = "pinned French decree, left then right"
        config.update(full_page=False, layout=layout)
    with pymupdf.open(stream=validate(row),filetype="pdf") as doc:
        for n in numbers:
            if not 1 <= n <= len(doc):
                raise ValueError("page out of range")
            page=doc[n-1]
            if two_columns:
                regions = column_regions(page, row["sha256"])
                columns = column_text(page, regions, dpi, language, str(trained.parent))
                text = "\n".join(columns)
            else:
                tp=page.get_textpage_ocr(language=language,dpi=dpi,full=True,tessdata=str(trained.parent))
                text=page.get_text(textpage=tp)
            record=dict(document_id=row["document_id"],source_url=row["source_url"],page=n,config=config,
                        text=text,quality=quality(text,row["language"]),review="unverified; excluded from index")
            if two_columns:
                record["columns"] = columns
                if row["sha256"] == FRENCH_DECREE_SHA256:
                    record["clip_pdf_points"] = [list(region) for region in regions]
            path=root/"samples"/f"{row['sha256']}-p{n}-{digest(jsontext(record).encode())[:12]}.json"
            freeze(path,jsontext(record)+"\n")
            print(path.name,record["quality"],len(text))

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("manifest",type=Path)
    ap.add_argument("document_id")
    ap.add_argument("pages",type=int,nargs="+")
    ap.add_argument("--two-columns",action="store_true",help="French two-column pages, read left then right")
    args=ap.parse_args()
    rows=[r for r in read_manifest(args.manifest) if r["document_id"]==args.document_id]
    if len(rows)!=1:
        ap.error("select one manifest edition")
    sample(rows[0],args.pages,two_columns=args.two_columns)
