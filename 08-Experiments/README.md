# 08-Experiments

Controlled retrieval benchmarks, web UI prototypes, and standalone RAG demos.

- [Retrieval/](Retrieval/README.md) — Reviewed passages (`reviewed-passages.json`), 4 multilingual question benchmarks, 10 evaluation runs, and 6 local gitignored SQLite indexes.
- [Web/](Web/README.md) — All web/UI prototypes with a visual HTML directory at [Web/index.html](Web/index.html).
- [RAG-Demo/](RAG-Demo/README.md) — Local FastAPI server (`rag_app.py`, `test_rag.py`, `Abrid-FR.cmd`) serving `Web/landing-page/` with both the offline French SMS legal demo (`/legal.html` -> `/api/legal/ask` -> `Document-Processor/answer.py`) and Gemini/OpenAI/Hive document upload chat (`/chat.html`).
