# Rug RAG prototype

Run from `08-Experiments/RAG-Demo` with Python 3.12 or newer (the bundled `.rag-deps` was built for Python 3.15). The server serves `../Web/rug-home/` and the API on the same local address.

```powershell
python -m pip install --target .rag-deps -r requirements.txt
$env:PYTHONPATH = '.rag-deps'
$env:OPENAI_API_KEY = Read-Host -MaskInput 'OpenAI API key'
$env:HIVE_API_KEY = Read-Host -MaskInput 'Hive V3 API key'
python -m uvicorn rag_app:app --host 127.0.0.1 --port 8000
```

Open [Rug](http://127.0.0.1:8000/#start), index [sample-source.md](sample-source.md), and ask **How long can members borrow a field recorder?** Expect five days and a citation to the sample. Then ask **What is the late return fee?** The sample has no fee information.

Upload UTF-8 Markdown, plain text, or searchable PDFs. PDFs are indexed page by page so citations can show the page number. Re-uploading a matching filename replaces its passages after embedding succeeds.

Document passages and questions go to [OpenAI for embeddings](https://developers.openai.com/api/docs/guides/embeddings). The question and top five passages go to [Hive for generation](https://docs.thehive.ai/docs/chat-completions-openai-compatible-llms). Only upload material you can share with both providers. SQLite stores vectors and source text locally in `rug.sqlite3`.

The default Hive model key is `deepseek-ai/deepseek-v4.1-flash-1214`. Confirm the exact key in the 1214 playground's API tab and set `HIVE_MODEL` if it differs. Keep the server bound to loopback because the prototype has a shared index and no sign-in.

Run the offline integration checks with `python -m unittest -v test_rag` after setting `PYTHONPATH` as above. The tests simulate both providers and use a temporary SQLite database.
