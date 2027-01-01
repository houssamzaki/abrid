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
- [CLAUDE.md](CLAUDE.md) — Native Claude Code import of the canonical project policy.
- [STATUS.md](STATUS.md) — Current project snapshot, milestones, and verified checks.
- [Decisions.md](Decisions.md) — Durable product, architecture, and research decisions (`D-001`–`D-009`).
- [Conventions.md](Conventions.md) — Repository structure, naming, frontmatter, and Git rules.
- [Backlog.md](Backlog.md) — Prioritized tasks (`ABR-001`–`ABR-015`) with acceptance criteria.
- [HANDOFF.md](HANDOFF.md) — Session continuity checkpoint and next concrete actions.
- [REORG_PLAN.md](REORG_PLAN.md) — Approved Stage 1/2 vault reorganization plan.
- [.graphifyignore](.graphifyignore) — Excludes heavy dependencies, binary corpora, media, and archives from Graphify indexing.

## Knowledge Graph (`graphify-out/`)
- [graphify-out/GRAPH_REPORT.md](graphify-out/GRAPH_REPORT.md) — Graphify audit report: god nodes, communities, surprising connections, and suggested questions for AI agents.
- [graphify-out/graph.json](graphify-out/graph.json) — Queryable NetworkX/GraphRAG JSON graph (`graphify query`, `def`, `callers`, `callees`, `outline`).
- [graphify-out/graph.html](graphify-out/graph.html) — Interactive browser visualization of the ABRID knowledge graph.
- [graphify-out/obsidian/graph.canvas](graphify-out/obsidian/graph.canvas) — Graphify Obsidian vault & canvas export (replaces retired `Projects/rag-graphify`).

## Overview & Roadmap (`00-Overview/`, `01-Roadmap/`)
- [00-Overview/README.md](00-Overview/README.md) — Quick vault orientation and daily links.
- [00-Overview/Folder-Map.md](00-Overview/Folder-Map.md) — Visual folder map, type-to-home table, and naming rules.
- [01-Roadmap/ABRID_Product_and_Engineering_Roadmap.md](01-Roadmap/ABRID_Product_and_Engineering_Roadmap.md) — Proposed Phases 0–8 and the [verified execution checkpoint](01-Roadmap/ABRID_Product_and_Engineering_Roadmap.md#execution-checkpoint--2027-01-01).

## Legal Research & Verification (`02-Research/`)
- [Business assumptions validation](02-Research/Business-Assumptions-Validation.md) — Proposed user, retention, pricing and cost tests.
- [Legal obligations and source-rights register](02-Research/Legal-Obligations-and-Source-Rights.md) — Product boundaries, licensing, publisher terms and review ownership.
- [Privacy and data governance assessment](02-Research/Privacy-Assessment.md) — Data flows, storage, transfers, retention and accountable review.
- [Official-source inventory](02-Research/Official-Source-Inventory.md) — Authority, access, authenticity and freshness across 15 official entry points.
- [Article 10 applicability](02-Research/Article-10-Applicability.md) — Source-graded statutory, regulator and sectoral review.
- [02-Research/Data-Protection-Verification.md](02-Research/Data-Protection-Verification.md) — Law 09-08 & Decree 2-09-165 edition verification, SMS Article 10 review, bilingual review, abstention check, and decree OCR findings.
- [02-Research/Law-09-08-Reviews/](02-Research/README.md) — 11 rendered PDF page-review PNGs for Law 09-08 (Arabic pp. 8–10, 15, 32; French pp. 7–9, 13, 29) backing `reviewed-passages.json`.

## Architecture & Documentation (`03-Architecture/`, `05-Documentation/`, `06-Logs/`)
- [Merge-readiness checklist](05-Documentation/Merge-Readiness.md) — Separate landing gates for ABRID and the nested French demo.
- [Deployment, observability and cost](03-Architecture/Deployment-and-Observability.md) — Promotion, monitoring, recovery, retention and scenario costs.
- [Grounded answer UX](05-Documentation/Answer-UX.md) — Citation, edition, abstention, accessibility and mobile behavior for the local French demo.
- [Governance and client instruction audit](05-Documentation/Governance-and-Client-Loading.md) — Five-file baseline review, client versions, adapters and runtime checks.
- [Phase 0 architecture comparison](03-Architecture/Phase-0-Architecture-Comparison.md) — Requirements, extraction and retrieval alternatives, cost and selection evidence.
- [Security threat model](03-Architecture/Security-Threat-Model.md) — Ingestion, retrieval and demo boundaries and defensive validation.
- [Legal document provenance and lifecycle](03-Architecture/Legal-Document-Lifecycle.md) — Instrument, publication, edition, lifecycle event, provision and review fields.
- [Advertising SMS vertical-slice specification](03-Architecture/SMS-Vertical-Slice.md) — Sources, retrieval, citations, abstentions and acceptance checks.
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
- [test_pipeline.py](04-Development/Document-Processor/test_pipeline.py) & [test_answer.py](04-Development/Document-Processor/test_answer.py) — 25 offline unit tests covering corpus provenance, OCR boundaries, extraction, retrieval gating and EN/FR SMS answers.
- [requirements.txt](04-Development/Document-Processor/requirements.txt), [requirements-semantic.txt](04-Development/Document-Processor/requirements-semantic.txt), [requirements-lock.txt](04-Development/Document-Processor/requirements-lock.txt) — Pinned Python 3.12 dependencies (local `.venv/` gitignored).

## Authoritative Legal Corpus (`07-Resources/Legal-Corpus/`)
- [Source Registry (`document-registry.csv`)](07-Resources/Legal-Corpus/Source-Registry/document-registry.csv) — Master metadata, SHA-256 hashes, dates, and legal statuses for all 47 official editions.
- [Official Sources (`official-sources.csv`)](07-Resources/Legal-Corpus/Source-Registry/official-sources.csv) — Inventory of 15 official access points, including both chambers and ANRT discovery sources.
- [Edition Notes (`edition-notes.json`)](07-Resources/Legal-Corpus/Source-Registry/edition-notes.json) — Per-SHA-256 edition annotations, consolidation dates, and repeal/historical evidence.
- [Download Targets](07-Resources/Legal-Corpus/Source-Registry/download-targets.json) & [Additional Targets](07-Resources/Legal-Corpus/Source-Registry/additional-targets.json) — Pinned URL definitions for the 47 Batch 01 PDFs.
- [Version Searches (`version-searches.jsonl`)](07-Resources/Legal-Corpus/Source-Registry/version-searches.jsonl) — 37 instrument-group amendment/version search leads.
- [Batch 01 (`Batch-01/README.md`)](07-Resources/Legal-Corpus/Batch-01/README.md) — 47 immutable official PDFs (35 AR, 12 FR; 5,355 pages; gitignored), 47 pinned SHA-256 JSON receipts (tracked), and 4 acquisition manifests (`manifest*.csv`).
- **Derived artifacts (`Derived/`, gitignored)** — Extracted page JSONLs, active extraction snapshot `ad421433296c20c9`, prior snapshots, quarantined OCR and pinned Tesseract data and MiniLM ONNX model.

## Brand & Visual Identity (`07-Resources/Brand/`)
- [07-Resources/Brand/README.md](07-Resources/Brand/README.md) — Overview of logo studies, approved direction, mascot art, and generator scripts.
- [Identity Study (Studies 01–06)](07-Resources/Brand/Identity-Study/Brand-guide.md) — 81 SVG/PNG/ICO files exploring 6 wordmark and path directions.
- [River Bend (Approved Study 06)](07-Resources/Brand/River-Bend/Brand-guide.md) — 27 SVG/PNG/ICO master files and brand guide.
- [River Parallel v1 (Study 07)](07-Resources/Brand/River-Parallel/Brand-guide.md) — 25 SVG/PNG/ICO hybrid mark files.
- [River Parallel v2 (Study 07 refined)](07-Resources/Brand/River-Parallel-v2/Brand-guide.md) — 25 SVG/PNG/ICO refined parallel-offset mark files.
- **Mascot (`07-Resources/Brand/Mascot/`)** — 12 unique mascot PNGs (turnarounds, portraits, zellige frame) and 1 animated MP4 (`kling_20261231_VIDEO_Animate_th_2659_0.mp4`).
- **Scripts (`07-Resources/Brand/Scripts/`)** — 8 logo/icon generation & rendering scripts (`abrid-*.py`, `.mjs`, `.ps1`) plus 3 `Najma 212` glyph JSONs (`Regular`, `Medium`, `Bold`).

## Presentations (`07-Resources/Presentations/`)
- [07-Resources/Presentations/README.md](07-Resources/Presentations/README.md) — Overview of ABRID project decks and generation pipeline.
- **Slide Decks** — `ABRID_Project_Journey.pptx` (15-slide full review) and `ABRID_Project_Journey_Simple.pptx` (6-slide summary + `.inspect.ndjson`).
- **Deck Build (`07-Resources/Presentations/deck-build/`)** — `build.mjs`, `simple.mjs`, `finalize.mjs`, `capture.mjs`, layout inspection log, and rendered slide previews (`slide-01`–`16`, `simple-1`–`6`).
- **Deck Assets (`07-Resources/Presentations/deck-assets/`)** — 10 unique website/chat captures (shared brand/mascot/screenshots referenced directly from canonical homes).

## Retrieval Evaluations (`08-Experiments/Retrieval/`)
- [08-Experiments/Retrieval/README.md](08-Experiments/Retrieval/README.md) — Benchmark overview and evaluation commands.
- [reviewed-passages.json](08-Experiments/Retrieval/reviewed-passages.json) — 28 page-checked legal passages admitted to local edition-scoped retrieval.
- [questions.jsonl](08-Experiments/Retrieval/questions.jsonl) — 20 baseline multilingual (AR/FR/Darija) lookup and abstention cases.
- [data-protection-questions.jsonl](08-Experiments/Retrieval/data-protection-questions.jsonl) — 7 supplemental Law 09-08 lookup & abstention cases.
- [data-protection-bilingual-questions.jsonl](08-Experiments/Retrieval/data-protection-bilingual-questions.jsonl) — 11 bilingual AR/FR/Darija Law 09-08 cases.
- [abstention-validation-questions.jsonl](08-Experiments/Retrieval/abstention-validation-questions.jsonl) — 13 fresh abstention & positive validation cases.
- [French SMS candidate benchmark](08-Experiments/Retrieval/French-Citizen-Evaluation.md) — 20 held-out questions and evaluation records for raw retrieval and the grounded CLI.
- **Retrieval runs (`evaluation-*.json`)** — 12 recorded JSON evaluation runs across 17-, 19-, 27-, and 28-passage indexes.
- **Local SQLite indexes (`indexes/`, gitignored)** — 6 milestone `.sqlite` indexes (current 28-passage keyword `dce7b92658ab7dd4.sqlite` & hybrid `989e821f5ea08e92.sqlite`).

## Web Prototypes & Local RAG Server (`08-Experiments/Web/`, `08-Experiments/RAG-Demo/`)
- [08-Experiments/Web/index.html](08-Experiments/Web/index.html) — Visual HTML directory listing and linking all active websites and screenshots.
- [08-Experiments/Web/README.md](08-Experiments/Web/README.md) — Guide to web prototypes and nested Git repo status.
- **Landing Page & Legal Chat (`08-Experiments/Web/landing-page/`, gitignored nested repo)** — `houssamzaki/Abrid-landing-page` (`pages/hero.html`, `pages/legal.html`, `pages/chat.html`, `components/abrid-loader.html`); `.git` preserved intact and duplicates removed.
- [Alwayzz](08-Experiments/Web/alwayzz/package.json) — River-Bend React/Vite prototype with bilingual [content](08-Experiments/Web/alwayzz/src/content.js), a [brand mark](08-Experiments/Web/alwayzz/src/components/BrandMark.jsx), and a [scripted Law 09-08 demo](08-Experiments/Web/alwayzz/src/components/LegalDemo.jsx).
- [Brand Showcase (`08-Experiments/Web/brand-showcase/index.html`)](08-Experiments/Web/brand-showcase/index.html) — Static HTML/CSS River Bend + Parallel brand showcase and loader.
- [Loader Versions (`08-Experiments/Web/loader-versions/two-element/abrid-loader.html`)](08-Experiments/Web/loader-versions/two-element/abrid-loader.html) — Two-element ABRID SVG loader prototype.
- **Screenshots (`08-Experiments/Web/screenshots/`)** — 5 UI PNG captures (`chat-mobile.png`, `chat-motion.png`, `legal-qa-320.png`, `legal-qa-390.png`, `legal-qa-1440.png`).
- [RAG-Demo (`08-Experiments/RAG-Demo/README.md`)](08-Experiments/RAG-Demo/README.md) — Local FastAPI server (`rag_app.py`, `test_rag.py` 4 tests, [Abrid-FR.cmd](08-Experiments/RAG-Demo/Abrid-FR.cmd), `sample-source.md`, gitignored `.rag-deps/`) serving `Web/landing-page/` for both the offline French SMS legal demo (`/legal.html`) and Gemini/OpenAI/Hive document upload chat (`/chat.html`).

## Archive (`09-Archive/`)
- [09-Archive/README.md](09-Archive/README.md) — Archive inventory and restore notes.
- **Governance Backups (`09-Archive/Governance-Backups/`)** — 6 timestamped folders (9 pre-commit governance drafts from `2026-12-22`).
- **Git Bundles (`09-Archive/Bundles/`)** — Verified `--all` Git bundles `landing-page.bundle` and `rag-workspace-abrid-2027-01-01.bundle`.
- **Welcome Home Archive (`09-Archive/Abrid-welcome-home.zip`)** — Earlier welcome-home prototype snapshot (contains 4 historical files not unzipped on disk).
- [09-Archive/rag-workspace-HANDOFF.md](09-Archive/rag-workspace-HANDOFF.md) — Historical migration handoff from the retired `Projects/rag-workspace/` directory.
