"""Fetch official PDFs, preserving per-file receipts for offline resumption."""
import json
import re
import sys
import subprocess
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
from urllib.request import HTTPRedirectHandler, Request, build_opener

from corpus import CORPUS, REGISTRY, csvtext, digest, freeze, inspect_pdf, jsontext, official, pdf_path, validate

class OfficialRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return super().redirect_request(req, fp, code, msg, headers, official(newurl))

def acquire(target):
    target = dict(target)
    slug = target.pop("slug")
    lang = target["language"]
    if not re.fullmatch("[a-z0-9-]+", slug) or lang not in {"ar", "fr"}:
        raise ValueError("invalid filename metadata")
    receipt = CORPUS / "Batch-01/receipts" / f"{slug}-{lang}.json"
    url = official(target["source_url"])
    recorded = json.loads(receipt.read_text("utf-8")) if receipt.exists() else None
    if recorded:
        if recorded["source_url"] != url:
            raise ValueError("changed source requires a new batch")
        if pdf_path(recorded).exists():
            validate(recorded)
            return recorded
    if sys.platform == "win32" and url.startswith("https://conseil-concurrence.ma/"):
        # Schannel can complete this publisher's certificate chain on Windows.
        response = subprocess.run(["curl.exe","-q","--silent","--show-error","--fail","--proto","=https",
                                   "--max-time","75","--max-filesize","100000000","--write-out",r"\n%{http_code}",
                                   url], check=True, capture_output=True).stdout
        data, status = response.rsplit(b"\n",1)
        if status != b"200":
            raise ValueError("unexpected HTTP status")
    else:
        with build_opener(OfficialRedirect()).open(Request(url, headers={"User-Agent":"ABRID research PDF acquisition/1"}), timeout=65) as r:
            official(r.geturl())
            if r.status != 200:
                raise ValueError(f"unexpected HTTP {r.status}")
            data = r.read(100_000_001)
    if len(data) > 100_000_000:
        raise ValueError("PDF exceeds 100 MB")
    count = inspect_pdf(data)
    h = digest(data)
    if recorded:
        if h != recorded["sha256"] or count != int(recorded["page_count"]) or recorded["document_id"] != "ma-"+h:
            raise ValueError("official bytes differ from pinned receipt; preserve as a separate reviewed edition")
        freeze(pdf_path(recorded), data)
        return recorded
    local = f"Batch-01/originals/{lang}/{slug}-{h[:12]}.pdf"
    row = dict(target, local_path=local, document_id="ma-"+h, sha256=h, page_count=count,
               retrieved_utc=datetime.now(UTC).isoformat(timespec="seconds"), http_status=200,
               legal_status="unknown", verification_evidence=url)
    freeze(CORPUS / local, data)
    freeze(receipt, jsontext(row)+"\n")
    return row

def main():
    targets = json.loads((REGISTRY/"download-targets.json").read_text("utf-8"))
    targets.extend(json.loads((REGISTRY/"additional-targets.json").read_text("utf-8")))
    rows, errors = [], []
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = [(t, pool.submit(acquire, t)) for t in targets]
        for t, future in futures:
            try:
                rows.append(future.result())
            except Exception as exc:
                errors.append((t["slug"], t["language"], str(exc)))
    print(f"Verified {len(rows)} of {len(targets)} editions", flush=True)
    for error in errors:
        print(error)
    # Receipts persist after partial runs. A changed inventory gets a new snapshot.
    manifest = csvtext(sorted(rows, key=lambda r: r["local_path"]))
    if rows:
        path = CORPUS/"Batch-01/manifest.csv"
        if errors or (path.exists() and path.read_bytes() != manifest.encode()):
            path = path.with_name(f"manifest-{digest(manifest.encode())[:12]}.csv")
        freeze(path, manifest)
        print(path)
    return int(bool(errors))

if __name__ == "__main__":
    sys.exit(main())
