"""Extract immutable edition snapshots. Only individually reviewed passages enter search."""
import argparse
import collections
import json
import re
import unicodedata
from pathlib import Path

import pymupdf

from corpus import CORPUS, REGISTRY, csvtext, digest, freeze, jsontext, read_manifest, validate

NUMBER = r"(?:\d+(?:[.-]\d+)*(?:\s+(?:bis|ter|مكرر))?|premier|1er|الأولى|الأول|األولى|األول)"
HEAD = re.compile(r"^\s*(?:المادة|الفصل|Article|Art\.)\s*("+NUMBER+r")\s*[.:ـ–-]?\s*$", re.I)
PREFIX = re.compile(r"^\s*(المادة|الفصل|Article|Art\.)\s*$", re.I)

def quality(text, language, image_area=0):
    letters = [c for c in text if c.isalpha()]
    if len(letters) < 14:
        return "requires_ocr" if image_area > .15 else "sparse_or_empty"
    if any(ord(c)<32 and c not in "\r\n\t" for c in text) or "\ufffd" in text or "(cid:" in text or any(unicodedata.category(c)=="Co" for c in text):
        return "garbled"
    script = "ARABIC" if language=="ar" else "LATIN"
    if sum(script in unicodedata.name(c,"") for c in letters) < .72*len(letters):
        return "script_mismatch"
    if len(letters)>85 and (sum(len(w)==1 for w in text.split()) > .48*len(text.split()) or
                             any(len(w)>95 for w in text.split())):
        return "garbled"
    return "text"

def extract(data, row):
    pages = []
    with pymupdf.open(stream=data, filetype="pdf") as doc:
        for n, page in enumerate(doc, 1):
            try:
                text = page.get_text("text")
                images = page.get_image_info() if len(text.strip()) < 160 else []
                ratio = max(((pymupdf.Rect(i["bbox"]) & page.rect).get_area()/max(1,page.rect.get_area()) for i in images), default=0)
                pages.append(dict(page=n,text=text,quality=quality(text,row["language"],ratio)))
            except Exception as exc:
                pages.append(dict(page=n,text="",quality="extraction_error",error=str(exc)))
    return pages

def chunks(row, pages):
    found = []
    parts = []
    article = None
    def flush(incomplete=False):
        if not parts:
            return
        text = "".join(t for _,t in parts).strip()
        if not text:
            return
        start, end = parts[0][0], parts[-1][0]
        cid = digest(jsontext([row["document_id"],start,end,article,text]).encode())
        found.append(dict({k:row.get(k,"") for k in ("document_id","legal_identifier","title","language","source_url","edition_date","legal_status")},
                          chunk_id=cid,article_number=article,page_start=start,page_end=end,text=text,
                          boundary_review=not article or incomplete or len(text)>12000 or end-start>2))
    for p in pages:
        n = p["page"]
        if p["quality"] != "text":
            flush(True)
            parts, article = [], None
            continue
        lines = p["text"].splitlines(keepends=True)
        idx = 0
        while idx < len(lines):
            line = lines[idx]
            match = HEAD.fullmatch(line.strip())
            if not match and PREFIX.fullmatch(line.strip()) and idx+1 < len(lines):
                match = HEAD.fullmatch(line.strip()+" "+lines[idx+1].strip())
                if match:
                    idx += 1
                    line += lines[idx]
            if match:
                flush()
                parts, article = [], match[1]
            parts.append((n,line))
            idx += 1
        if article is None:
            flush(True)
            parts = []
    flush()
    counts = collections.Counter(c["article_number"] for c in found)
    for c in found:
        if counts[c["article_number"]]>1:
            c["boundary_review"] = True
    return found

def jsonlines(items):
    return "".join(jsontext(i)+"\n" for i in items)

def process(manifests, annotations):
    reports, all_chunks, rows = [], [], []
    seen, editions = set(), collections.defaultdict(list)
    for path in manifests:
        for raw in read_manifest(path):
            row = dict(raw)
            report = dict(document_id=row["document_id"],path=row["local_path"])
            try:
                data = validate(row)
                if row["sha256"] in seen:
                    report["duplicate_file"] = True
                    reports.append(report)
                    continue
                seen.add(row["sha256"])
                note = dict(annotations.get(row["sha256"],{}))
                force_ocr = note.pop("native_ocr_required",False)
                allowed = {"legal_status","edition_kind","edition_date","consolidation_date","publication_date","publication_reference","effective_date","amendment_references","repeal_reference","verification_evidence","review_notes","title","legal_identifier"}
                if set(note)-allowed:
                    raise ValueError("invalid annotation fields")
                row.update(note)
                if row["legal_status"]!="unknown" and not note.get("verification_evidence"):
                    raise ValueError("legal status requires edition-specific evidence")
                pages = extract(data,row)
                for page in pages:
                    page["document_id"] = row["document_id"]
                    if force_ocr:
                        page["native_quality"] = page["quality"]
                        page["quality"] = "requires_ocr"
                        page["reason"] = "edition font mapping failed visual review"
                raw_pages = jsonlines(pages)
                page_file = CORPUS/"Derived/extracted-text"/f"{row['sha256']}-{digest(raw_pages.encode())[:12]}.jsonl"
                freeze(page_file,raw_pages)
                items = chunks(row,pages)
                unique = {c["chunk_id"]: c for c in items}
                report["duplicate_chunks_suppressed"] = len(items)-len(unique)
                items = list(unique.values())
                all_chunks.extend(items)
                rows.append(row)
                editions[(row["legal_domain"],row["legal_identifier"],row["language"])].append(row["document_id"])
                report.update(pages=len(pages),pages_path=page_file.relative_to(CORPUS).as_posix(),
                              page_quality=dict(collections.Counter(p["quality"] for p in pages)),
                              ocr_pages=[p["page"] for p in pages if p["quality"]=="requires_ocr"],
                              page_errors=[p for p in pages if "error" in p], chunks=len(items),
                              boundary_review=sum(c["boundary_review"] for c in items), legal_status=row["legal_status"],
                              missing_metadata=[k for k,v in row.items() if not v])
            except Exception as exc:
                report["error"] = str(exc)
            reports.append(report)
    payload = jsonlines(all_chunks)
    registry = csvtext(rows)
    conflicts = [v for v in editions.values() if len(v)>1]
    report = dict(documents=reports,possible_conflicting_editions=conflicts,unique_chunks=len({c["chunk_id"] for c in all_chunks}))
    if report["unique_chunks"] != len(all_chunks):
        raise ValueError("duplicate chunk identity")
    key = digest((payload+registry+jsontext(report)).encode())[:16]
    out = CORPUS/"Derived/quality-reports"/key
    freeze(out/"chunks.jsonl",payload)
    freeze(out/"document-registry.csv",registry)
    freeze(out/"quality.json",jsontext(report)+"\n")
    freeze(out/"summary.md",f"# Extraction {key}\n\n{len(rows)} valid editions, {len(all_chunks)} candidate passages. "
           f"{sum(bool(r.get('ocr_pages')) for r in reports)} documents have pages flagged for OCR. "
           f"{sum('error' in r for r in reports)} document errors. See quality.json for per-page and legal-review gaps.\n")
    return out, report

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("manifest",type=Path,nargs="+")
    args = ap.parse_args()
    notes = REGISTRY/"edition-notes.json"
    out, report = process(args.manifest,json.loads(notes.read_text("utf-8")) if notes.exists() else {})
    print(out)
    raise SystemExit(int(any("error" in r for r in report["documents"])))
