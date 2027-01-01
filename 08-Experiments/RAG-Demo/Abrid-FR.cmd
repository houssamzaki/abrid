@echo off
setlocal
cd /d "%~dp0" || exit /b 1
set "PYTHONPATH=.rag-deps"
for %%K in (GEMINI_API_KEY GEMINI_EMBEDDING_API_KEY GEMINI_GENERATION_API_KEY OPENAI_API_KEY HIVE_API_KEY) do set "%%K="
echo ABRID - Ouvrez http://127.0.0.1:8000/legal.html
echo Appuyez sur Ctrl+C pour fermer le serveur.
python -B -m uvicorn rag_app:app --host 127.0.0.1 --port 8000
if errorlevel 1 pause
