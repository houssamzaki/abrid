import io
import json
import tempfile
import unittest
from contextlib import contextmanager
from pathlib import Path
from unittest.mock import patch

import httpx
from fastapi.testclient import TestClient
from pypdf import PdfWriter
from pypdf.generic import DecodedStreamObject, DictionaryObject, NameObject as Name

import rag_app


class RagTest(unittest.TestCase):
    def test_legal_chat_uses_reviewed_local_index(self):
        with (
            tempfile.TemporaryDirectory() as directory,
            patch.dict("os.environ", {"ABRID_REPO": directory, "GEMINI_GENERATION_API_KEY": "configured-mock"}),
            patch("rag_app.httpx.post") as network,
            patch("rag_app.subprocess.run") as run,
            TestClient(rag_app.app, base_url="http://localhost") as client,
        ):
            self.assertIn('href="legal.html"', client.get("/").text)
            self.assertIn('lang="fr"', client.get("/legal.html").text)
            self.assertEqual(client.get("/scripts/legal.js").status_code, 200)
            question = "Une entreprise peut-elle envoyer des SMS publicitaires sans mon accord ?"
            payload = {"question": question}
            self.assertEqual(client.post("/api/legal/ask", json=payload).status_code, 503)
            self.assertEqual(client.post("/api/legal/ask", json={"question": " "}).status_code, 422)
            run.assert_not_called()
            index = Path(directory) / "08-Experiments/Retrieval/indexes/dce7b92658ab7dd4.sqlite"
            index.parent.mkdir(parents=True)
            index.touch()
            for reply in ("D’après l’édition de 2009. [Source](https://www.cndp.ma/test)",
                          "Je n'ai pas assez de sources vérifiées pour répondre."):
                with self.subTest(reply=reply):
                    run.return_value.stdout = reply + "\n"
                    response = client.post("/api/legal/ask", json={**payload, "history": ["Une question précédente."]})
                    self.assertEqual(response.status_code, 200)
                    self.assertEqual(response.json(), {"answer": reply})
                    self.assertEqual(run.call_args.args[0][-3:], ["--reply-language", "fr", str(index.resolve())])
                    self.assertEqual(run.call_args.kwargs["input"], question)
                    self.assertEqual(run.call_args.kwargs["timeout"], 10)
            network.assert_not_called()

    def test_gemini_flow(self):
        request = httpx.Request("POST", "https://generativelanguage.googleapis.com")

        def gemini(url, *, headers, json, **kwargs):
            self.assertNotIn("params", kwargs)
            if ":batchEmbedContents" in url:
                self.assertEqual(headers, {"x-goog-api-key": "embedding-mock"})
                return httpx.Response(200, request=request, json={
                    "embeddings": [{"values": [1] + [0] * 1535} for _ in json["requests"]]
                })
            self.assertIn(":generateContent", url)
            self.assertEqual(headers, {"x-goog-api-key": "generation-mock"})
            self.assertIn("five days", json["contents"][0]["parts"][0]["text"])
            return httpx.Response(200, request=request, json={
                "candidates": [{"content": {"parts": [{"text": "Five days [S1]."}]}}]
            })

        with (
            tempfile.TemporaryDirectory() as directory,
            patch.object(rag_app, "DB", Path(directory) / "test.sqlite3"),
            patch.dict("os.environ", {
                "GEMINI_EMBEDDING_API_KEY": "embedding-mock",
                "GEMINI_GENERATION_API_KEY": "generation-mock",
            }, clear=True),
            patch("rag_app.httpx.post", side_effect=gemini),
            TestClient(rag_app.app, base_url="http://localhost") as client,
        ):
            response = client.post("/api/sources", params={"filename": "loans.md"},
                                   content=b"The recorder loan lasts five days.",
                                   headers={"Content-Type": "application/octet-stream"})
            self.assertEqual(response.status_code, 200, response.text)
            response = client.post("/api/ask", json={"question": "How long can I borrow a recorder?"})
            self.assertEqual(response.status_code, 200, response.text)
            self.assertEqual(response.json()["answer"], "Five days [S1].")

    def test_local_flow(self):
        request = httpx.Request("POST", "https://example.test")
        answer = "The loan lasts five days [S1]."
        fail_embedding = False

        def embeddings(url, *, json, **kwargs):
            self.assertEqual(url, "https://api.openai.com/v1/embeddings")
            if fail_embedding:
                return httpx.Response(429, request=request)
            data = []
            for i, text in enumerate(json["input"]):
                relevant = "loan" in text.lower() or "recorder" in text.lower()
                data.append({"index": i, "embedding": [int(relevant), int(not relevant)] + [0] * 1534})
            return httpx.Response(200, request=request, json={"data": data})

        @contextmanager
        def hive(method, url, **kwargs):
            self.assertEqual(url, "https://api-cdn.thehive.ai/api/v3/chat/completions")
            payload = kwargs["json"]
            self.assertEqual(payload["model"], rag_app.HIVE_MODEL)
            passages = json.loads(payload["messages"][1]["content"])["passages"]
            self.assertEqual(passages[0]["source"], "loans.md")
            event = {"choices": [{"delta": {"reasoning_content": "private", "content": answer}}]}
            yield httpx.Response(200, request=request, text=f"data: {json.dumps(event)}\n\ndata: [DONE]\n\n")

        with (
            tempfile.TemporaryDirectory() as directory,
            patch.object(rag_app, "DB", Path(directory) / "test.sqlite3"),
            patch.dict("os.environ", {"OPENAI_API_KEY": "mock", "HIVE_API_KEY": "mock"}, clear=True),
            patch("rag_app.httpx.post", side_effect=embeddings),
            patch("rag_app.httpx.stream", side_effect=hive),
            TestClient(rag_app.app, base_url="http://localhost") as client,
        ):
            self.assertIn('href="chat.html"', client.get("/").text)
            page = client.get("/chat.html")
            for form in ("rag-upload", "rag-ask"):
                self.assertIn(f'id="{form}"', page.text)
            for path in ("/hero.html", "/scripts/hero.js", "/scripts/chat.js", "/scripts/rag.js",
                         "/styles/hero.css", "/styles/chat.css", "/assets/abali-logo.svg"):
                self.assertEqual(client.get(path).status_code, 200, path)
            self.assertEqual(client.get("/rag_app.py").status_code, 404)

            def upload(name, contents):
                return client.post("/api/sources", params={"filename": name}, content=contents,
                                   headers={"Content-Type": "application/octet-stream"})

            def ask():
                response = client.post("/api/ask", json={"question": "How long can I borrow a recorder?"})
                self.assertEqual(response.status_code, 200, response.text)
                return response.json()

            self.assertEqual(ask()["citations"], [])
            with patch.dict("os.environ", {}, clear=True):
                missing = upload("loans.md", b"Recorder loan")
                self.assertEqual(missing.status_code, 503)
                self.assertIn("OPENAI_API_KEY", missing.json()["detail"])
            self.assertEqual(upload("bad.pdf", b"broken").status_code, 422)
            self.assertEqual(upload("..\\bad.md", b"unsafe name").status_code, 422)
            self.assertEqual(upload("other.txt", b"The lab is painted green.").status_code, 200)
            self.assertEqual(upload("loans.md", b"The recorder loan lasts five days.").status_code, 200)
            fail_embedding = True
            self.assertEqual(upload("loans.md", b"The recorder loan lasts two days.").status_code, 502)
            fail_embedding = False
            result = ask()
            self.assertEqual(result["answer"], answer)
            self.assertIn("five days", result["citations"][0]["text"])
            answer = "An unsupported claim [S99]."
            self.assertEqual(ask(), {"answer": rag_app.NO_ANSWER, "citations": []})

    def test_pdf_pages_and_chunk_overlap(self):
        writer = PdfWriter()
        writer.add_blank_page(width=300, height=300)
        page = writer.add_blank_page(width=300, height=300)
        page[Name("/Resources")] = DictionaryObject({Name("/Font"): DictionaryObject({
            Name("/F1"): DictionaryObject({Name("/Type"): Name("/Font"), Name("/Subtype"): Name("/Type1"),
                                           Name("/BaseFont"): Name("/Helvetica")})
        })})
        stream = DecodedStreamObject()
        stream.set_data(b"BT /F1 12 Tf 30 100 Td (Equipment desk) Tj ET")
        page[Name("/Contents")] = stream
        buffer = io.BytesIO()
        writer.write(buffer)
        self.assertEqual(rag_app.extract("notes.pdf", buffer.getvalue()), [(2, "Equipment desk")])
        content = " ".join(f"word{i:04d}" for i in range(250)).encode()
        chunks = rag_app.extract("long.md", content)
        self.assertGreater(len(chunks), 1)
        overlap_start = chunks[0][1].find(chunks[1][1][:30])
        self.assertGreater(overlap_start, 0)
        overlap = chunks[0][1][overlap_start:]
        self.assertGreaterEqual(len(overlap), 145)
        self.assertTrue(chunks[1][1].startswith(overlap))


if __name__ == "__main__":
    unittest.main()
