# Abrid RAG prototype

## French legal demo

On this Windows machine, double-click [Abrid-FR.cmd](Abrid-FR.cmd) and keep the window open. The launcher uses the installed dependencies and clears provider keys for that process. Press Ctrl+C in the window to stop the server.

Open the [French legal demo](http://127.0.0.1:8000/legal.html), select **Essayer un exemple**, and press Enter. Shift+Enter inserts a line break. The numbered links point to the reviewed 2009 edition of Article 10 and the CNDP guidance. Try **Est-ce légal aujourd’hui ?** to check the current-law refusal. The demo reads the pinned keyword index through ABRID’s offline answer script. Questions are handled independently.

The legal endpoint runs locally even when the server has model provider keys for document upload chat. It passes each question to the CLI through standard input. [Threat model](../../03-Architecture/Security-Threat-Model.md)

The French legal page and script are committed locally in the nested landing-page repository on `work/french-legal-ux` at `c991b2a`. [Answer UX and verification](../../05-Documentation/Answer-UX.md)

The default ABRID checkout is `SecondBrain/Projects/Abrid` under your home folder. Set `ABRID_REPO` if yours is elsewhere. The checkout needs the document processor’s Windows virtual environment and the local keyword index `dce7b92658ab7dd4.sqlite`.

## Document upload demo

Run from the workspace root with Python 3.12 or newer. The server serves the existing Abrid page and the API on the same local address.

```powershell
python -m pip install --target .rag-deps -r requirements.txt
$env:PYTHONPATH = '.rag-deps'
$env:GEMINI_EMBEDDING_API_KEY = Read-Host -MaskInput 'Gemini embedding API key'
$env:GEMINI_GENERATION_API_KEY = Read-Host -MaskInput 'Gemini generation API key'
python -m uvicorn rag_app:app --host 127.0.0.1 --port 8000
```

Open [Abrid](http://127.0.0.1:8000/chat.html), choose **Add document**, select [sample-source.md](sample-source.md), click **Index document**, and ask **How long can members borrow a field recorder?** Expect five days and a citation to the sample. Then ask **What is the late return fee?** The sample has no fee information.

Upload UTF-8 Markdown, plain text, or searchable PDFs. PDFs are indexed page by page so citations can show the page number. Re-uploading a matching filename replaces its passages after embedding succeeds.

Gemini handles both embeddings and answer generation. Use separate keys and projects if you want separate usage tracking. `GEMINI_API_KEY` remains supported as one-key shorthand. Set `GEMINI_MODEL` to override the default answer model if needed. Only upload material you can share with Google. SQLite stores vectors and source text locally in `rug.sqlite3`. Switching embedding providers requires re-uploading existing documents.

The default Hive model key is `deepseek-ai/deepseek-v4.1-flash-1214`. Confirm the exact key in the 1214 playground's API tab and set `HIVE_MODEL` if it differs. Keep the server bound to loopback because the prototype has a shared index and no sign-in.

Run the offline integration checks with `python -m unittest -v test_rag` after setting `PYTHONPATH` as above. The tests simulate both providers and use a temporary SQLite database.
