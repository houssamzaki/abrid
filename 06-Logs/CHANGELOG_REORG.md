---
title: "ABRID Vault Reorganization Changelog"
type: log
status: complete
phase: 0
claimed_by: "ABRID maintainers"
updated: 2027-01-01
tags: [abrid, log, changelog, reorganization]
---

# Reorganization Changelog (`2027-01-01`)

Records every action performed during Stage 2 of [REORG_PLAN.md](../REORG_PLAN.md) on branch `chore/reorg-workspace` (never pushed).

## 1. Safety & Git Preparation
- Verified user backup confirmed before making any changes.
- Recorded pre-reorg SHA-256 hashes of all **47 official PDFs** against `07-Resources/Legal-Corpus/Source-Registry/document-registry.csv` (`0` mismatches).
- Ran baseline tests before moving anything: `Document-Processor` unit tests (`20/20` OK), `verify.py` on keyword & hybrid indexes (both OK), and `test_rag.py` (`2/2` OK via Python 3.15 + `rag/.rag-deps`).
- Recorded `git status --short --branch` inside `rag/outputs/abrid/` before moving.
- Committed prior uncommitted `HANDOFF.md` edit on `feat/sms-arabic-darija` (`6f2827b`) and switched to branch `chore/reorg-workspace`.
- Created and verified complete `--all` Git bundle `09-Archive/Bundles/landing-page.bundle` (653,155 bytes, 6 refs, `git bundle verify` passed).

## 2. Files & Folders Moved / Renamed

### Legal Research Visual-Review Evidence (`02-Research/Law-09-08-Reviews/`)
- `rag/abrid-law-13.png` -> `02-Research/Law-09-08-Reviews/loi-09-08-fr-p13.png`
- `rag/abrid-law-29.png` -> `02-Research/Law-09-08-Reviews/loi-09-08-fr-p29.png`
- `rag/abrid-review-ar-8.png` -> `02-Research/Law-09-08-Reviews/loi-09-08-ar-p08.png`
- `rag/abrid-review-ar-9.png` -> `02-Research/Law-09-08-Reviews/loi-09-08-ar-p09.png`
- `rag/abrid-review-ar-10.png` -> `02-Research/Law-09-08-Reviews/loi-09-08-ar-p10.png`
- `rag/abrid-review-ar-15.png` -> `02-Research/Law-09-08-Reviews/loi-09-08-ar-p15.png`
- `rag/abrid-review-ar-32.png` -> `02-Research/Law-09-08-Reviews/loi-09-08-ar-p32.png`
- `rag/abrid-review-fr-7.png` -> `02-Research/Law-09-08-Reviews/loi-09-08-fr-p07.png`
- `rag/abrid-review-fr-8.png` -> `02-Research/Law-09-08-Reviews/loi-09-08-fr-p08.png`
- `rag/abrid-review-fr-9.png` -> `02-Research/Law-09-08-Reviews/loi-09-08-fr-p09.png`
- `rag/abrid-review-fr-13.png` -> `02-Research/Law-09-08-Reviews/loi-09-08-fr-p13-bilingual.png`

### Brand Identity, Mascot & Generator Scripts (`07-Resources/Brand/`)
- `rag/outputs/ABRID-identity-study/` -> `07-Resources/Brand/Identity-Study/`
- `rag/outputs/ABRID-River-Bend/` -> `07-Resources/Brand/River-Bend/`
- `rag/outputs/ABRID-River-Parallel/` -> `07-Resources/Brand/River-Parallel/`
- `rag/outputs/ABRID-River-Parallel-v2/` -> `07-Resources/Brand/River-Parallel-v2/`
- 12 unique mascot PNGs + `kling_20261231_VIDEO_Animate_th_2659_0.mp4` (from `rag/outputs/abrid/assets/`) -> `07-Resources/Brand/Mascot/`
- `rag/{abrid-build.py,abrid-hybrid.py,abrid-hybrid-v2.py,abrid-lock.py,abrid-render.mjs,abrid-font.ps1,abrid-png.ps1,abrid-lock-render.ps1,abrid-font-Regular.json,abrid-font-Medium.json,abrid-font-Bold.json}` -> `07-Resources/Brand/Scripts/`

### Websites, UI Prototypes & Standalone RAG Demo (`08-Experiments/`)
- `rag/outputs/abrid/` (whole folder with `.git` intact; never committed/reset/cleaned) -> `08-Experiments/Web/landing-page/`
- `08-Experiments/Website-Workspace/outputs/abrid/` -> `08-Experiments/Web/rug-home/`
- `rag/refs/verify-abrid.cjs` -> `08-Experiments/Web/rug-home/verify-abrid.cjs`
- `rag/outputs/abrid-static/` -> `08-Experiments/Web/static-site/`
- `rag/outputs/ABRID-HTML-CSS/` -> `08-Experiments/Web/brand-showcase/`
- `rag/outputs/ABRID-loader-versions/` -> `08-Experiments/Web/loader-versions/`
- `Alwayzz/{.gitignore,index.html,package.json,package-lock.json,vite.config.js,src/main.jsx,src/styles.css}` -> `08-Experiments/Web/alwayzz/`
- `rag/outputs/{abrid-desktop,abrid-mobile,abrid-full,abrid-open-mobile,abrid-chat-mobile,abrid-chat-motion,rug-home}.png` -> `08-Experiments/Web/screenshots/{welcome-desktop,welcome-mobile,welcome-full,welcome-open-mobile,chat-mobile,chat-motion,rug-home}.png`
- `rag/{abrid-desktop,abrid-mobile,abrid-jury-result}.png` -> `08-Experiments/Web/screenshots/{jury-desktop,jury-mobile,jury-result}.png`
- `rag/{rag_app.py,test_rag.py,requirements.txt,sample-source.md,README.md,.gitignore,.rag-deps/}` -> `08-Experiments/RAG-Demo/`

### Archive (`09-Archive/`)
- `_governance-backups/` -> `09-Archive/Governance-Backups/`
- `rag/outputs/Abrid-welcome-home.zip` -> `09-Archive/Abrid-welcome-home.zip`
- Created `09-Archive/Bundles/landing-page.bundle`

## 3. Items Soft-Deleted to `_trash/` (Nothing Permanently Deleted)
- `07-Resources/Legal-Corpus/Derived/chat-runtime/` -> `_trash/07-Resources/Legal-Corpus/Derived/chat-runtime/` (807.92 MB incomplete `.download` + 26.53 MB `llama-b13801.zip`)
- 13 empty unused placeholder dirs in `07-Resources/Legal-Corpus/{00-Source-Registry..07-Administrative-Publications}` -> `_trash/07-Resources/Legal-Corpus/`
- `Alwayzz/{node_modules,dist,src/mascot-scroll.mp4}` -> `_trash/Alwayzz/`
- `rag/Alwayzz/` -> `_trash/rag/Alwayzz/` (exact duplicate #2)
- `rag/outputs/abrid/Alwayzz/` -> `_trash/rag/outputs/abrid/Alwayzz/` (exact duplicate #3)
- `rag/outputs/abrid/assets/Left-profile fez mascot turnaround-1.png` -> `_trash/rag/outputs/abrid/assets/` (exact duplicate)
- `rag/outputs/ABRID-River-Bend/png/masters/` -> `_trash/rag/outputs/ABRID-River-Bend/png/masters/` (empty)
- `rag/outputs/{.abrid-render-profile,ABRID-HTML-CSS.zip,ABRID-identity-study.zip,ABRID-loader-versions.zip,ABRID-River-Bend.zip,ABRID-River-Parallel.zip,ABRID-River-Parallel-v2.zip}` -> `_trash/rag/outputs/`
- `rag/{abrid-edge,abrid-edge-cdp,abrid-edge-jury-final,abrid-edge-mobile,refs,__pycache__,abrid-font.json}` -> `_trash/rag/`
- `08-Experiments/Website-Workspace/` (remainder after moving `outputs/abrid` -> `Web/rug-home`) -> `_trash/08-Experiments/Website-Workspace/`
- `RAG-Project.md` -> `_trash/RAG-Project.md`
- Removed emptied shells `Alwayzz/`, `rag/`, `08-Experiments/Website-Workspace/`, `_governance-backups/`.

## 4. Path, Config & Documentation Updates
- `.gitignore`: added `node_modules/`, `dist/`, `_trash/`, `08-Experiments/Web/landing-page/`, `08-Experiments/RAG-Demo/.rag-deps/`, `08-Experiments/RAG-Demo/rug.sqlite3*`.
- `08-Experiments/RAG-Demo/rag_app.py`: fixed `WEB = ROOT.parent / "Web" / "rug-home"`.
- `08-Experiments/RAG-Demo/README.md` & `08-Experiments/Web/rug-home/README.md`: updated paths.
- `08-Experiments/Web/rug-home/verify-abrid.cjs`: updated `index.html` and `screenshots/` paths.
- `08-Experiments/Web/static-site/*.html` (6 files): updated logo & mascot links to `../../../07-Resources/Brand/...`.
- `07-Resources/Brand/Scripts/*` (7 scripts): updated relative output paths to `../Identity-Study`, `../River-Bend`, `../River-Parallel`, `../River-Parallel-v2`, and OS temp dir for Chrome render profile.
- `AGENTS.md`: added rule to update navigation indexes when files/projects are added, moved, renamed, or removed.
- `Conventions.md` & `HANDOFF.md`: updated repository structure and prototype references.
- Created `START-HERE.md`, `INDEX.md`, `00-Overview/Folder-Map.md`, `08-Experiments/Web/index.html`, and short `README.md` files in every main folder.

## 5. Consolidation, Deduplication & Graphify Integration (`2027-01-01`)
Consolidated `Projects/rag-workspace` and `Projects/rag-graphify` into `Projects/Abrid` so `Abrid` is the single directory under `C:\Users\Houssam\SecondBrain\Projects\`, removed all duplicate files/folders, and built a fresh Graphify knowledge graph in `graphify-out/`.

### Consolidated Unique Assets into `Abrid`
- `rag-workspace/{rag_app.py,test_rag.py,Abrid-FR.cmd,README.md}` -> `08-Experiments/RAG-Demo/` (upgraded to Gemini/OpenAI/Hive + `/api/legal/ask`, fixed line 333 newline `SyntaxError`, pointed `WEB` to `08-Experiments/Web/landing-page` and `repo` to `Abrid`).
- `rag-workspace/outputs/abrid/` -> merged `pages/legal.html`, `scripts/legal.js`, `components/abrid-loader.html`, updated `scripts/rag.js`, `README.md`, and merged `pages/hero.html`, `pages/chat.html`, `scripts/chat.js`, `styles/chat.css` into `08-Experiments/Web/landing-page/` (preserving both `#legal-notice`/`.legal-footer` from `ca1b07a` and French legal / RAG upload UI; no Git commit/reset/checkout/clean run inside `landing-page/`).
- `rag-workspace/legal-qa-{320,390,1440}.png` -> `08-Experiments/Web/screenshots/`.
- `rag-workspace/outputs/{ABRID-presentation,ABRID-simple}` + `abrid-deck-build/` (excluding duplicate `candidate.pptx` and Edge profiles) + `abrideck-private/capture.mjs` + 10 unique `abrid-deck-assets/` -> `07-Resources/Presentations/` (updated `.mjs` build scripts to reference canonical `07-Resources/Brand/` and `08-Experiments/Web/screenshots/` directly).
- `rag-workspace/HANDOFF.md` -> `09-Archive/rag-workspace-HANDOFF.md`.
- Created and verified complete `--all` Git bundles `09-Archive/Bundles/landing-page.bundle` (updated to `ca1b07a`) and `09-Archive/Bundles/rag-workspace-abrid-2027-01-01.bundle` (6 refs).

### Duplicates & Retired Folders Deleted (Per User Authorization)
- Deleted `Projects/rag-graphify/` (100% duplicate stale Graphify Obsidian export; replaced by `Abrid/graphify-out/obsidian/`).
- Deleted `Projects/rag-workspace/` (all unique assets consolidated into `Abrid`; original backup remains at `C:\Users\Houssam\Documents\ChatGPT\rag`).
- Deleted `Abrid/_trash/` (56,404 verified duplicate/junk files, ~1.72 GB).
- Removed tracked duplicate `08-Experiments/Web/mascot/` (12 files, 100% identical to `07-Resources/Brand/Mascot/`).
- Removed duplicate copies inside `08-Experiments/Web/landing-page/` (`mascot/`, `assets/mascot/`, `alwayzz/`, `brand-showcase/`, `loader-versions/`, `screenshots/`, `index.html`).

### Graphify Architecture & Agent Access
- Added `.graphifyignore` excluding `.venv/`, `.rag-deps/`, `node_modules/`, binary legal PDFs/derived artifacts, images, videos, and archives.
- Built fresh Graphify knowledge graph in `graphify-out/` (`graph.json`, `GRAPH_REPORT.md`, `graph.html`, and `obsidian/` vault with `graph.canvas`).
- Added Section 15 (`Graphify knowledge graph`) to `AGENTS.md` and updated `START-HERE.md`, `INDEX.md`, `Conventions.md`, `00-Overview/Folder-Map.md`, `08-Experiments/Web/index.html`, and folder `README.md`s.
