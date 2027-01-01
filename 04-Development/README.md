# 04-Development

Core ABRID legal processing, retrieval, verification, and grounded CLI implementation.

- `Document-Processor/` — Official PDF acquisition (`acquire.py`), deterministic extraction (`process.py`), quarantined OCR sampling (`ocr_sample.py`), hybrid SQLite retrieval (`retrieve.py`), evaluation (`evaluate.py`), integrity audit (`verify.py`), offline EN/FR SMS answer CLI (`answer.py`), 25 unit tests (`test_pipeline.py`, `test_answer.py`), and local `.venv/` (gitignored).
- Full setup and reproduction commands: [05-Documentation/Legal-Corpus.md](../05-Documentation/Legal-Corpus.md).
