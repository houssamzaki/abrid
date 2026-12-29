"""Shared ABRID paths, immutable outputs and manifest validation."""
import csv
import hashlib
import io
import json
import os
import re
import tempfile
from pathlib import Path
from urllib.parse import urlsplit

import pymupdf

ROOT = Path(__file__).resolve().parents[2]
CORPUS = ROOT / "07-Resources/Legal-Corpus"
REGISTRY = CORPUS / "Source-Registry"
FIELDS = """document_id title legal_identifier document_type legal_domain language publisher source_url local_path sha256 page_count retrieved_utc publication_date effective_date consolidation_date amendment_references repeal_reference legal_status verification_evidence review_notes edition_date edition_kind publication_reference http_status""".split()
HOSTS = {"adala.justice.gov.ma", "www.sgg.gov.ma", "www.finances.gov.ma", "www.cndp.ma", "conseil-concurrence.ma", "www.conseil-concurrence.ma", "www.ammc.ma", "www.bkam.ma", "www.cour-constitutionnelle.ma", "www.courconstitutionnelle.ma", "www.ompic.ma", "ompic.ma"}

def official(url):
    parts = urlsplit(url)
    if parts.scheme != "https" or parts.hostname not in HOSTS or parts.username or parts.password or parts.port not in (None, 443):
        raise ValueError("unapproved source URL")
    return url

def digest(data):
    return hashlib.sha256(data).hexdigest()

def freeze(path, data):
    """Publish complete bytes exclusively, including on concurrent retries."""
    if isinstance(data, str):
        data = data.encode("utf-8")
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        temp = Path(f.name)
        try:
            f.write(data)
        except BaseException:
            f.close()
            temp.unlink()
            raise
    try:
        try:
            if os.name == "nt":
                temp.rename(path)  # Windows rename refuses to replace an existing file.
            else:
                os.link(temp, path)
        except FileExistsError:
            if path.read_bytes() != data:
                raise ValueError(f"existing file differs: {path}")
    finally:
        temp.unlink(missing_ok=True)

def jsontext(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True)

def csvtext(rows):
    buf = io.StringIO(newline="")
    writer = csv.DictWriter(buf, FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue()

def read_manifest(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not set(FIELDS).issubset(reader.fieldnames or []):
            raise ValueError("incomplete manifest schema")
        return list(reader)

def pdf_path(row):
    path = (CORPUS / row["local_path"]).resolve()
    if not path.is_relative_to(CORPUS.resolve()) or path.suffix.lower() != ".pdf":
        raise ValueError("invalid corpus path")
    return path

def inspect_pdf(data):
    if not data.startswith(b"%PDF-"):
        raise ValueError("invalid PDF signature")
    with pymupdf.open(stream=data, filetype="pdf") as doc:
        if doc.needs_pass or not len(doc):
            raise ValueError("unreadable or encrypted PDF")
        for page in doc:
            _ = page.rect
        return len(doc)

def validate(row):
    official(row["source_url"])
    data = pdf_path(row).read_bytes()
    h = digest(data)
    if h != row["sha256"] or row["document_id"] != "ma-" + h or not re.fullmatch("[0-9a-f]{64}", h):
        raise ValueError("checksum or edition identity mismatch")
    if inspect_pdf(data) != int(row["page_count"]):
        raise ValueError("page count mismatch")
    return data
