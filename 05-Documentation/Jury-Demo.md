---
title: "ABRID Jury Demo"
type: documentation
status: active
phase: 1
claimed_by: "unclaimed"
updated: 2026-12-29
tags: [abrid, prototype, demo]
---

# ABRID jury demo

ABRID searches reviewed Moroccan legal passages and produces an extractive response with an article reference and a link to the original page. The demo runs locally in French, with French, Arabic and Darija queries. The interface displays edition status on each result.

## Launch

Run from the ABRID root in PowerShell.

```powershell
$python = '04-Development/Document-Processor/.venv/Scripts/python.exe'
$dev = '04-Development/Document-Processor'
$index = '08-Experiments/Retrieval/indexes/3f14fb498000d476.sqlite'
& $python -B "$dev/prototype.py" --index $index
```

Open the loopback address printed in the terminal. Keep the terminal open while presenting. This run uses the installed corpus, pinned embedding model and hybrid SQLite index. The official publisher links require internet access. The local PDF links open verified copies offline. If the index or model is missing, use the [corpus guide](Legal-Corpus.md) to rebuild the assets and pass the new index path to the command.

## Three-minute walkthrough

1. **Find a source.** Click **Français : récépissé CNDP**. The first result should show Law 09-08, Article 19, PDF page 13. Open the local PDF at that page.
2. **Change query language.** Click the Arabic example for Article 17. Then click the Darija example to retrieve Article 9 from the French edition.
3. **Show the legal-status check.** Select **Droit en vigueur vérifié** and repeat a search. The demo reports that no indexed passage has verified-current status. Restore **Éditions du corpus** to browse the checked editions.
4. **Explain the pipeline.** ABRID retrieves passages with keyword and multilingual similarity search, selects the highest-ranked passage, and renders a response quoting it with an explicit citation. All computation runs locally. The response is extractive.

## Evidence

- 47 original PDF receipts, 27 visually reviewed passages from nine editions in the updated jury index.
- Hybrid search now finds all eight expected bilingual articles at five and abstains on all three negative cases. The separate fresh set has five of five article hits and seven of eight correct abstentions. [Retrieval abstention check](../02-Research/Data-Protection-Verification.md#retrieval-abstention-check)
- Open items include broader independent relevance evaluation, current-law review, and visual inspection of the full decree OCR. [Data-protection review](../02-Research/Data-Protection-Verification.md)
