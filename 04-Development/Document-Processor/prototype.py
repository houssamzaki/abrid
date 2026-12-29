"""Serve the reviewed ABRID corpus on loopback for a live demonstration."""
import argparse
import json
from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from string import Template
from urllib.parse import parse_qs

from corpus import REGISTRY, official, pdf_path, read_manifest, validate
from retrieve import EXPERIMENT, readonly, search

UI = Path(__file__).with_name("prototype")
LANGUAGES = {"": "Toutes", "fr": "Français", "ar": "Arabe"}
SCOPES = {"edition": "Éditions du corpus", "current": "Droit en vigueur vérifié"}
STATUS = {"unknown": "Vigueur non vérifiée", "historical": "Édition historique", "current": "Vigueur vérifiée"}
EXAMPLES = {
    "dp-fr-receipt-held-out": "Français : récépissé CNDP",
    "dp-ar-simplified": "العربية : التصريح المبسط",
    "dp-ary-opposition": "الدارجة : الإشهار فالميل",
}


def options(labels, selected):
    return "".join(
        f'<option value="{code}"{" selected" if code == selected else ""}>{escape(label)}</option>'
        for code, label in labels.items()
    )


def result_card(hit, documents):
    row = documents[hit["document_id"]]
    lang = hit["language"]
    page = hit["page_start"]
    end = hit["page_end"]
    page_label = str(page) if page == end else f"{page}–{end}"
    source = escape(official(hit["citation"]))
    local = f'/source/{escape(hit["document_id"])}#page={page}'
    edition = hit["edition_date"] or row["publication_date"]
    details = " / ".join(filter(None, (LANGUAGES[lang], edition, row["publisher"])))
    text = escape(hit["text"])
    return f"""
    <article class="result">
      <div class="result-heading">
        <h3 lang="{lang}" dir="auto">{escape(hit["title"])}</h3>
        <span class="status">{STATUS[hit["legal_status"]]}</span>
      </div>
      <p class="meta">Article {escape(hit["article_number"])} · Texte {escape(hit["legal_identifier"])} · PDF p. {page_label}</p>
      <p class="meta">{escape(details)}</p>
      <blockquote lang="{lang}" dir="auto">{text}</blockquote>
      <div class="source-links">
        <a href="{local}" target="_blank" rel="noopener">Ouvrir la page du PDF local</a>
        <a href="{source}" target="_blank" rel="noopener">Source officielle</a>
      </div>
    </article>"""


def grounded_response(hits):
    if not hits:
        return ""
    source = hits[0]
    page = source["page_start"]
    doc = escape(source["document_id"])
    lang = source["language"]
    text = escape(source["text"])
    reference = escape(f'{source["legal_identifier"]}, article {source["article_number"]}, PDF p. {page}')
    return f"""
    <aside class="answer" aria-labelledby="answer-title">
      <h3 id="answer-title">Réponse par extrait</h3>
      <p>Passage le mieux classé dans le périmètre choisi.</p>
      <blockquote lang="{lang}" dir="auto">{text}</blockquote>
      <a href="/source/{doc}#page={page}" target="_blank" rel="noopener">{reference}</a>
      <span class="status">{STATUS[source["legal_status"]]}</span>
    </aside>"""


class Prototype(HTTPServer):
    def __init__(self, port, index):
        self.index = index
        self.template = Template((UI / "index.html").read_text(encoding="utf-8"))
        self.css = (UI / "style.css").read_bytes()
        manifest = read_manifest(REGISTRY / "document-registry.csv")
        with readonly(index) as db:
            indexed = {doc for (doc,) in db.execute("SELECT DISTINCT doc FROM passage")}
            self.count, self.current = db.execute(
                "SELECT count(*), coalesce(sum(status = 'current'), 0) FROM passage"
            ).fetchone()
            self.mode = "hybrid" if db.execute("SELECT semantic FROM config").fetchone()[0] else "keyword"
        self.documents = {row["document_id"]: row for row in manifest if row["document_id"] in indexed}
        if indexed != self.documents.keys():
            raise ValueError("indexed editions are missing from the registry")
        for row in self.documents.values():
            if not pdf_path(row).is_file():
                raise FileNotFoundError(f"source PDF is missing: {row['document_id']}")
        with (EXPERIMENT / "data-protection-questions.jsonl").open(encoding="utf-8") as cases:
            self.examples = {case["case_id"]: case for line in cases if (case := json.loads(line))["case_id"] in EXAMPLES}
        super().__init__(("127.0.0.1", port), Handler)


class Handler(BaseHTTPRequestHandler):
    timeout = 10

    def parse_request(self):
        if not super().parse_request():
            return False
        if self.headers.get("Host") != f"127.0.0.1:{self.server.server_port}":
            self.send_error(403)
            return False
        return True

    def log_message(self, *_):
        # Search inputs stay within the local request.
        pass

    def send(self, body, content_type, status=200):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "same-origin")
        self.send_header("Content-Security-Policy", "default-src 'none'; style-src 'self'; form-action 'self'; frame-ancestors 'none'")
        self.end_headers()
        self.wfile.write(body)

    def page(self, query="", lang="", scope="edition", hits=(), error="", searched=False):
        if error:
            message = error
        elif hits:
            message = f"{len(hits)} résultat{'s' if len(hits) > 1 else ''} · {SCOPES[scope]}"
        elif searched and scope == "current" and not self.server.current:
            message = "Aucun passage du corpus ne dispose encore d’une vérification de vigueur."
        elif searched:
            message = "Aucun passage trouvé. Essayez un autre terme ou élargissez le filtre de langue."
        else:
            message = "Lancez un exemple ou saisissez votre propre recherche."
        buttons = "".join(
            f'<button name="example" value="{key}" dir="auto">{escape(label)}</button>'
            for key, label in EXAMPLES.items()
        )
        html = self.server.template.substitute(
            query=escape(query), languages=options(LANGUAGES, lang), scopes=options(SCOPES, scope),
            examples=buttons, count=self.server.count, document_count=len(self.server.documents),
            message=escape(message), answer=grounded_response(hits),
            results="".join(result_card(hit, self.server.documents) for hit in hits),
        )
        self.send(html.encode("utf-8"), "text/html; charset=utf-8", 400 if error else 200)

    def do_GET(self):
        if self.path == "/":
            self.page()
        elif self.path == "/style.css":
            self.send(self.server.css, "text/css; charset=utf-8")
        elif (row := self.server.documents.get(self.path.removeprefix("/source/"))) and self.path.startswith("/source/"):
            try:
                content = validate(row)
            except (OSError, ValueError):
                self.send_error(404, "Verified PDF unavailable")
                return
            self.send(content, "application/pdf")
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path != "/":
            self.send_error(404)
            return
        origin = self.headers.get("Origin")
        if origin and origin != f"http://127.0.0.1:{self.server.server_port}":
            self.send_error(403)
            return
        if not self.headers.get("Content-Length", "").isdigit() or self.headers.get_content_type() != "application/x-www-form-urlencoded":
            self.send_error(400)
            return
        size = int(self.headers["Content-Length"])
        if not 0 < size <= 8192:
            self.send_error(413)
            return
        try:
            fields = parse_qs(self.rfile.read(size).decode("ascii"), encoding="utf-8", errors="strict", max_num_fields=4)
        except (UnicodeError, ValueError):
            self.send_error(400)
            return
        query = fields.get("query", [""])[0].strip()
        lang = fields.get("language", [""])[0]
        scope = fields.get("scope", ["edition"])[0]
        example = self.server.examples.get(fields.get("example", [""])[0])
        doc = None
        if example:
            query = example["question"]
            lang = example["filters"]["language"]
            doc = example["filters"]["document_id"]
        if not 1 <= len(query) <= 500 or lang not in LANGUAGES or scope not in SCOPES:
            self.page(error="Saisissez une recherche de 1 à 500 caractères et choisissez des filtres proposés.")
            return
        with readonly(self.server.index) as db:
            hits = search(db, query, k=5, language=lang or None, document_id=doc, status=scope, mode=self.server.mode)
        self.page(query, lang, scope, hits, searched=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--index", required=True, type=Path)
    parser.add_argument("--port", type=int, default=0, help="0 selects a free loopback port")
    args = parser.parse_args()
    with Prototype(args.port, args.index) as server:
        print(f"ABRID | http://127.0.0.1:{server.server_port}/ | {server.mode}", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
