---
title: "ABRID — Master Vault Index"
type: index
status: active
phase: 0
claimed_by: "ABRID maintainers"
updated: 2027-01-01
tags: [abrid, index, navigation]
---

# ABRID — Master Index

Every meaningful file and project in the ABRID vault, grouped by type. Update this file whenever files or projects are added, moved, renamed, or removed (per [AGENTS.md](AGENTS.md)).

## Governance & Navigation (Root)
- [START-HERE.md](START-HERE.md) — One-screen daily entry point ("I want to...").
- [INDEX.md](INDEX.md) — This master catalog of vault files and projects.
- [AGENTS.md](AGENTS.md) — Canonical policy for all AI agents and subagents.
- [STATUS.md](STATUS.md) — Current project snapshot, milestones, and verified checks.
- [Decisions.md](Decisions.md) — Durable product, architecture, and research decisions (`D-001`–`D-008`).
- [Conventions.md](Conventions.md) — Repository structure, naming, frontmatter, and Git rules.
- [Backlog.md](Backlog.md) — Prioritized tasks (`ABR-001`–`ABR-015`) with acceptance criteria.
- [HANDOFF.md](HANDOFF.md) — Session continuity checkpoint and next concrete actions.
- [REORG_PLAN.md](REORG_PLAN.md) — Approved Stage 1/2 vault reorganization plan.

## Overview & Roadmap (`00-Overview/`, `01-Roadmap/`)
- [00-Overview/README.md](00-Overview/README.md) — Quick vault orientation and daily links.
- [00-Overview/Folder-Map.md](00-Overview/Folder-Map.md) — Visual folder map, type-to-home table, and naming rules.
- [01-Roadmap/ABRID_Product_and_Engineering_Roadmap.md](01-Roadmap/ABRID_Product_and_Engineering_Roadmap.md) — Full proposed product, architecture, evaluation, and delivery roadmap (Phases 0–8).

## Legal Research & Verification (`02-Research/`)
- [02-Research/Data-Protection-Verification.md](02-Research/Data-Protection-Verification.md) — Law 09-08 & Decree 2-09-165 edition verification, SMS Article 10 review, bilingual review, abstention check, and decree OCR findings.
- [02-Research/Law-09-08-Reviews/](02-Research/README.md) — 11 rendered PDF page-review PNGs for Law 09-08 (Arabic pp. 8–10, 15, 32; French pp. 7–9, 13, 29) backing `reviewed-passages.json`.

## Architecture & Documentation (`03-Architecture/`, `05-Documentation/`, `06-Logs/`)
- [03-Architecture/README.md](03-Architecture/README.md) — Architecture docs home (open Phase 0 decisions tracked in `Decisions.md`).
- [05-Documentation/Legal-Corpus.md](05-Documentation/Legal-Corpus.md) — End-to-end corpus ingestion, OCR, retrieval, audit (`verify.py`), and grounded SMS CLI reproduction guide.
- [06-Logs/CHANGELOG_REORG.md](06-Logs/CHANGELOG_REORG.md) — Complete log of moves, renames, path fixes, Git bundle backup, and `_trash/` items from the 2027-01-01 vault reorganization.

## Core Pipeline (`04-Development/Document-Processor/`)
- [04-Development/README.md](04-Development/README.md) — Overview and test/audit commands for the core Python pipeline.
- [corpus.py](04-Development/Document-Processor/corpus.py) — Shared paths, immutable `freeze()` writes, official-host URL allowlist, manifest & PDF SHA-256 validation.
- [acquire.py](04-Development/Document-Processor/acquire.py) — Reproducible HTTPS acquisition and receipt pinning for official Moroccan legal PDFs.
- [prepare_assets.py](04-Development/Document-Processor/prepare_assets.py) & [asset-lock.json](04-Development/Document-Processor/asset-lock.json) — SHA-256 verifier/downloader for pinned MiniLM ONNX model and Tesseract `ara`/`fra` data.
- [process.py](04-Development/Document-Processor/process.py) — Deterministic page extraction, quality heuristics, article segmentation, and content-addressed snapshot builder.
- [ocr_sample.py](04-Development/Document-Processor/ocr_sample.py) — Quarantined edition-scoped OCR sampler (full-page and French two-column mode).
- [retrieve.py](04-Development/Document-Processor/retrieve.py) — SQLite FTS5 + MiniLM cosine-gated hybrid retrieval and index builder over reviewed passages.
- [answer.py](04-Development/Document-Processor/answer.py) — Grounded offline EN/FR CLI for Moroccan advertising SMS questions (Law 09-08 Art. 10 + CNDP guidance) with strict abstention boundaries.
- [evaluate.py](04-Development/Document-Processor/evaluate.py) — Retrieval recall@k and abstention evaluator writing content-addressed JSON reports.
- [verify.py](04-Development/Document-Processor/verify.py) — Offline end-to-end integrity audit across originals, extracted pages, chunks, manifests, and SQLite indexes.
- [test_pipeline.py](04-Development/Document-Processor/test_pipeline.py) & [test_answer.py](04-Development/Document-Processor/test_answer.py) — 20 offline unit tests covering corpus provenance, extraction, retrieval gating, and SMS answers.
- [requirements.txt](04-Development/Document-Processor/requirements.txt), [requirements-semantic.txt](04-Development/Document-Processor/requirements-semantic.txt), [requirements-lock.txt](04-Development/Document-Processor/requirements-lock.txt) — Pinned Python 3.12 dependencies (local `.venv/` gitignored).

## Authoritative Legal Corpus (`07-Resources/Legal-Corpus/`)
- [Source Registry (`document-registry.csv`)](07-Resources/Legal-Corpus/Source-Registry/document-registry.csv) — Master metadata, SHA-256 hashes, dates, and legal statuses for all 47 official editions.
- [Official Sources (`official-sources.csv`)](07-Resources/Legal-Corpus/Source-Registry/official-sources.csv) — Inventory of 12 Moroccan official publisher portals (SGG, Adala, CNDP, DGI, etc.).
- [Edition Notes (`edition-notes.json`)](07-Resources/Legal-Corpus/Source-Registry/edition-notes.json) — Per-SHA-256 edition annotations, consolidation dates, and repeal/historical evidence.
- [Download Targets](07-Resources/Legal-Corpus/Source-Registry/download-targets.json) & [Additional Targets](07-Resources/Legal-Corpus/Source-Registry/additional-targets.json) — Pinned URL definitions for the 47 Batch 01 PDFs.
- [Version Searches (`version-searches.jsonl`)](07-Resources/Legal-Corpus/Source-Registry/version-searches.jsonl) — 37 instrument-group amendment/version search leads.
- [Batch 01 (`Batch-01/README.md`)](07-Resources/Legal-Corpus/Batch-01/README.md) — 47 immutable official PDFs (35 AR, 12 FR; 5,355 pages; gitignored), 47 pinned SHA-256 JSON receipts (tracked), and 4 acquisition manifests (`manifest*.csv`).
- **Derived artifacts (`Derived/`, gitignored)** — 48 extracted-text JSONLs, 2 extraction snapshots (`b9414e4de6792098` active; `1ab0d2f8be2576dd` historical), 9 OCR samples + `ara`/`fra.traineddata`, and pinned MiniLM ONNX model (`faf4aa42...`).

## Brand & Visual Identity (`07-Resources/Brand/`)
- [07-Resources/Brand/README.md](07-Resources/Brand/README.md) — Overview of logo studies, approved direction, mascot art, and generator scripts.
- [Identity Study (Studies 01–06)](07-Resources/Brand/Identity-Study/Brand-guide.md) — 81 SVG/PNG/ICO files exploring 6 wordmark and path directions.
- [River Bend (Approved Study 06)](07-Resources/Brand/River-Bend/Brand-guide.md) — 27 SVG/PNG/ICO master files and brand guide.
- [River Parallel v1 (Study 07)](07-Resources/Brand/River-Parallel/Brand-guide.md) — 25 SVG/PNG/ICO hybrid mark files.
- [River Parallel v2 (Study 07 refined)](07-Resources/Brand/River-Parallel-v2/Brand-guide.md) — 25 SVG/PNG/ICO refined parallel-offset mark files.
- **Mascot (`07-Resources/Brand/Mascot/`)** — 12 unique mascot PNGs (turnarounds, portraits, zellige frame) and 1 animated MP4 (`kling_20261231_VIDEO_Animate_th_2659_0.mp4`).
- **Scripts (`07-Resources/Brand/Scripts/`)** — 8 logo/icon generation & rendering scripts (`abrid-*.py`, `.mjs`, `.ps1`) plus 3 `Najma 212` glyph JSONs (`Regular`, `Medium`, `Bold`).

## Retrieval Evaluations (`08-Experiments/Retrieval/`)
- [08-Experiments/Retrieval/README.md](08-Experiments/Retrieval/README.md) — Benchmark overview and evaluation commands.
- [reviewed-passages.json](08-Experiments/Retrieval/reviewed-passages.json) — 28 page-checked legal passages admitted to local edition-scoped retrieval.
- [questions.jsonl](08-Experiments/Retrieval/questions.jsonl) — 20 baseline multilingual (AR/FR/Darija) lookup and abstention cases.
- [data-protection-questions.jsonl](08-Experiments/Retrieval/data-protection-questions.jsonl) — 7 supplemental Law 09-08 lookup & abstention cases.
- [data-protection-bilingual-questions.jsonl](08-Experiments/Retrieval/data-protection-bilingual-questions.jsonl) — 11 bilingual AR/FR/Darija Law 09-08 cases.
- [abstention-validation-questions.jsonl](08-Experiments/Retrieval/abstention-validation-questions.jsonl) — 13 fresh abstention & positive validation cases.
- **Evaluation runs (`evaluation-*.json`)** — 10 recorded JSON evaluation runs across 17-, 19-, 27-, and 28-passage indexes.
- **Local SQLite indexes (`indexes/`, gitignored)** — 6 milestone `.sqlite` indexes (current 28-passage keyword `dce7b92658ab7dd4.sqlite` & hybrid `989e821f5ea08e92.sqlite`).

## Web Prototypes & Standalone RAG Demo (`08-Experiments/Web/`, `08-Experiments/RAG-Demo/`)
- [08-Experiments/Web/index.html](08-Experiments/Web/index.html) — Visual HTML directory listing and linking all 6 websites and screenshots.
- [08-Experiments/Web/README.md](08-Experiments/Web/README.md) — Guide to web prototypes and nested Git repo status.
- **Landing Page (`08-Experiments/Web/landing-page/`, gitignored nested repo)** — `houssamzaki/Abrid-landing-page` (`pages/hero.html`, `pages/chat.html`, `components/abrid-loader.html`); `.git` preserved intact.
- [Rug Home (`08-Experiments/Web/rug-home/README.md`)](08-Experiments/Web/rug-home/README.md) — Flat HTML/CSS/JS home page (`index.html`, `verify-abrid.cjs`) served by `RAG-Demo/rag_app.py`.
- [Static Site (`08-Experiments/Web/static-site/index.html`)](08-Experiments/Web/static-site/index.html) — 6-page static HTML/CSS legal-information website concept.
- [Alwayzz (`08-Experiments/Web/alwayzz/package.json`)](08-Experiments/Web/alwayzz/package.json) — Source-only React 19 / Vite / Tailwind landing-page concept (7 files).
- [Brand Showcase (`08-Experiments/Web/brand-showcase/index.html`)](08-Experiments/Web/brand-showcase/index.html) — Static HTML/CSS River Bend + Parallel brand showcase and loader.
- [Loader Versions (`08-Experiments/Web/loader-versions/index.html`)](08-Experiments/Web/loader-versions/index.html) — Side-by-side single-element vs two-element SVG loader demo.
- **Screenshots (`08-Experiments/Web/screenshots/`)** — 10 disambiguated desktop/mobile UI & retired jury-demo PNG captures.
- [RAG-Demo (`08-Experiments/RAG-Demo/README.md`)](08-Experiments/RAG-Demo/README.md) — Standalone FastAPI + OpenAI + Hive upload-and-ask prototype (`rag_app.py`, `test_rag.py`, `sample-source.md`, gitignored `.rag-deps/`).

## Archive (`09-Archive/`)
- [09-Archive/README.md](09-Archive/README.md) — Archive inventory and restore notes.
- **Governance Backups (`09-Archive/Governance-Backups/`)** — 6 timestamped folders (9 pre-commit governance drafts from `2026-12-22`).
- **Git Bundles (`09-Archive/Bundles/landing-page.bundle`)** — Complete verified `--all` Git bundle backup of `08-Experiments/Web/landing-page/`.
- **Welcome Home Archive (`09-Archive/Abrid-welcome-home.zip`)** — Earlier welcome-home prototype snapshot (contains 4 historical files not unzipped on disk).
