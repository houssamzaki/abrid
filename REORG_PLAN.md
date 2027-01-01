---
title: "ABRID Vault Reorganization Plan (Stage 1)"
type: plan
status: proposed
phase: 0
claimed_by: "unclaimed"
updated: 2027-01-01
tags: [abrid, audit, reorganization, vault, provenance]
---

# ABRID — Vault Reorganization Plan (`REORG_PLAN.md`)

**Target folder:** `C:\Users\Houssam\SecondBrain\Projects\Abrid`  
**Updated (UTC):** `2027-01-01`  
**Stage 1 status:** Read-only audit complete. **Zero existing files have been moved, edited, or deleted.** Only `REORG_PLAN.md` was updated.  
**Supersedes:** Earlier Phase 1 proposed tree (`docs/`, `pipeline/`, `corpus/`, etc.).  
**Action required:** Review this plan, confirm your backup is ready, and reply to approve Stage 2 execution.

---

## 1. Executive Summary & Audit Baseline

| Metric | Current State | After Stage 2 (excl. `_trash/`) |
|---|---:|---:|
| Total files (incl. dependencies/profiles/repos) | **60,934** | **~4,260** |
| Total size on disk | **2,408.43 MB** | **~685 MB** |
| Non-heavy content/data files | **961** (1,384.87 MB) | **~595** (~485 MB) |
| Heavy directories (`.git`, `.venv`, `.rag-deps`, etc.) | **20 dirs** (59,973 files, 1,023.56 MB) | **5 dirs** (~3,680 files, ~199 MB) |
| Official Moroccan legal PDFs (`Batch-01`) | **47 PDFs** (0 exact duplicates, 5,355 pages) | **47 PDFs** (untouched, SHA-256 verified) |
| Exact SHA-256 duplicate groups (non-heavy) | **278 groups** (365 extra files, 62.51 MB) | **0 cross-tree duplicates** |
| Secrets scan (`.env`, `.key`, `.pem`, `.crt`, etc.) | **0 found** *(5 Edge profiles moved to `_trash/`)* | **0** |

### Git State (Verified Read-Only)
- **Active branch:** `feat/sms-arabic-darija` at `b496213` (matches `main` and `origin/main`).
- **Tracked files:** 98 files across root governance, `01-Roadmap`, `02-Research`, `04-Development/Document-Processor`, `05-Documentation`, `07-Resources/Legal-Corpus` metadata/receipts, and `08-Experiments/Retrieval`.
- **Uncommitted modification:** `HANDOFF.md` (+4 lines). Will be committed first in Stage 2 before branching `chore/reorg-workspace`.
- **Nested Git repo with unpushed work:** `rag/outputs/abrid/.git` (`https://github.com/houssamzaki/Abrid-landing-page.git`, `main` ahead 4 commits, `abrid-loader-smooth-morph` ahead 1 commit). Will be backed up with `git bundle create --all` to `09-Archive/Bundles/landing-page.bundle` (verified via `git bundle verify`) and moved as one whole folder with its `.git` to `08-Experiments/Web/landing-page/`.

---

## 2. Type -> Home Folder Table

One canonical home folder per content type. Exceptions required by code, Git, or legal provenance are listed in Section 6.

| Content Type | Home Folder | What Lives Here |
|---|---|---|
| Root entry & global navigation | Repository root (`/`) | `START-HERE.md`, `INDEX.md`, `REORG_PLAN.md`, `.gitignore`, and existing governance files (`AGENTS.md`, `STATUS.md`, `Decisions.md`, `Conventions.md`, `Backlog.md`, `HANDOFF.md`) |
| Orientation & folder map | `00-Overview/` | `README.md`, `Folder-Map.md` (start pages & structure guide) |
| Product & engineering roadmap | `01-Roadmap/` | `README.md`, `ABRID_Product_and_Engineering_Roadmap.md` |
| Legal source research & page-review evidence | `02-Research/` | `README.md`, `Data-Protection-Verification.md`, `Law-09-08-Reviews/` (11 rendered PDF review PNGs) |
| Technical architecture & design docs | `03-Architecture/` | `README.md` (placeholder until Phase 0 architecture comparisons are recorded) |
| Core ABRID application & pipeline code | `04-Development/` | `README.md`, `Document-Processor/` (stays in place with `.venv/`) |
| Developer & corpus workflow documentation | `05-Documentation/` | `README.md`, `Legal-Corpus.md` |
| Operational, progress & reorg logs | `06-Logs/` | `README.md`, `CHANGELOG_REORG.md` |
| Authoritative legal corpus & provenance | `07-Resources/Legal-Corpus/` | Stays in place: `Source-Registry/`, `Batch-01/`, `Derived/` (incl. older extraction snapshot `1ab0d2f8be2576dd`) |
| Brand identity, logos, mascot & vector scripts | `07-Resources/Brand/` | `README.md`, `Identity-Study/`, `River-Bend/`, `River-Parallel/`, `River-Parallel-v2/`, `Mascot/`, `Scripts/` |
| Retrieval benchmarks, reviewed passages & indexes | `08-Experiments/Retrieval/` | Stays in place: `reviewed-passages.json`, 4 `*.jsonl` question sets, 10 `evaluation-*.json`, `indexes/*.sqlite` |
| Websites, HTML/CSS/React UI concepts & screenshots | `08-Experiments/Web/` | `README.md`, `index.html` (catalog of every site), `<site-name>/` (`landing-page/`, `rug-home/`, `static-site/`, `alwayzz/`, `brand-showcase/`, `loader-versions/`), `screenshots/` |
| Standalone Rug RAG FastAPI prototype | `08-Experiments/RAG-Demo/` | `README.md`, `rag_app.py`, `test_rag.py`, `requirements.txt`, `sample-source.md`, `.gitignore`, `.rag-deps/` |
| Historical drafts, backups & git bundles | `09-Archive/` | `README.md`, `Governance-Backups/`, `Bundles/landing-page.bundle`, `Abrid-welcome-home.zip` |
| Soft-deleted duplicates, vendor bloat & junk | `_trash/` | Everything removed in Stage 2 (gitignored; never permanently deleted) |

---

## 3. Proposed New Tree

```text
Abrid/
├── .git/                                           # Independent ABRID Git repo (untouched)
├── .gitignore                                      # Updated for _trash/, .rag-deps/, landing-page/, etc.
├── START-HERE.md                                   # [NEW] One-screen daily entry ("I want to...")
├── INDEX.md                                        # [NEW] Master catalog of every meaningful file/project
├── REORG_PLAN.md                                   # This plan
├── AGENTS.md                                       # Existing canonical policy (+ Stage 2 rule to keep indexes updated)
├── STATUS.md                                       # Existing project status
├── Decisions.md                                    # Existing decision log
├── Conventions.md                                  # Existing conventions (updated for 09-Archive, Brand, Web, RAG-Demo)
├── Backlog.md                                      # Existing backlog
├── HANDOFF.md                                      # Existing handoff (committed first, then updated for new paths)
│
├── 00-Overview/                                    # Start pages and folder map
│   ├── README.md                                   # [NEW] Folder README & quick orientation
│   └── Folder-Map.md                               # [NEW] Visual folder map, naming rules & conventions summary
│
├── 01-Roadmap/
│   ├── README.md                                   # [NEW] Short folder README
│   └── ABRID_Product_and_Engineering_Roadmap.md    # [STAYS] Tracked roadmap
│
├── 02-Research/
│   ├── README.md                                   # [NEW] Short folder README
│   ├── Data-Protection-Verification.md             # [STAYS] Tracked Law 09-08 verification
│   └── Law-09-08-Reviews/                          # [NEW] 11 rendered Law 09-08 PDF page-review PNGs (from rag/)
│
├── 03-Architecture/
│   └── README.md                                   # [NEW] Short folder README
│
├── 04-Development/
│   ├── README.md                                   # [NEW] Short folder README
│   └── Document-Processor/                         # [STAYS] All 15 tracked pipeline files + .venv/ (untouched)
│
├── 05-Documentation/
│   ├── README.md                                   # [NEW] Short folder README
│   └── Legal-Corpus.md                             # [STAYS] Tracked corpus & CLI workflow guide
│
├── 06-Logs/
│   ├── README.md                                   # [NEW] Short folder README
│   └── CHANGELOG_REORG.md                          # [NEW] Complete log of Stage 2 moves, renames & _trash/ items
│
├── 07-Resources/
│   ├── README.md                                   # [NEW] Short folder README
│   ├── Legal-Corpus/                               # [STAYS] Source-Registry/, Batch-01/ (47 PDFs), Derived/ (both snapshots)
│   └── Brand/                                      # Deduplicated visual identity, mascot & generator scripts
│       ├── README.md                               # [NEW] Short brand assets guide
│       ├── Identity-Study/                         # <- rag/outputs/ABRID-identity-study/ (Studies 01–06)
│       ├── River-Bend/                             # <- rag/outputs/ABRID-River-Bend/ (Approved Study 06)
│       ├── River-Parallel/                         # <- rag/outputs/ABRID-River-Parallel/ (Study 07 v1)
│       ├── River-Parallel-v2/                      # <- rag/outputs/ABRID-River-Parallel-v2/ (Study 07 v2)
│       ├── Mascot/                                 # <- 12 unique mascot PNGs + 1 MP4 (deduplicated from 3–7 copies)
│       └── Scripts/                                # <- abrid-{build,hybrid,hybrid-v2,lock}.py, abrid-render.mjs, abrid-*.ps1, 3 font JSONs
│
├── 08-Experiments/
│   ├── README.md                                   # [NEW] Short folder README
│   ├── Retrieval/                                  # [STAYS] Tracked evals, reviewed-passages.json & 6 indexes/*.sqlite
│   ├── Web/                                        # All websites & HTML/React UI prototypes
│   │   ├── README.md                               # [NEW] Short web prototypes guide
│   │   ├── index.html                              # [NEW] Visual directory listing & linking every website below
│   │   ├── landing-page/                           # <- rag/outputs/abrid/ (whole folder + .git; dup Alwayzz & untracked mascots removed)
│   │   ├── rug-home/                               # <- 08-Experiments/Website-Workspace/outputs/abrid/ (flat site served by rag_app.py) + verify-abrid.cjs
│   │   ├── static-site/                            # <- rag/outputs/abrid-static/ (6-page static site; asset links fixed)
│   │   ├── alwayzz/                                # <- Alwayzz/ source-only (7 files; no node_modules, dist, or unreferenced mp4)
│   │   ├── brand-showcase/                         # <- rag/outputs/ABRID-HTML-CSS/ (HTML/CSS identity showcase)
│   │   ├── loader-versions/                        # <- rag/outputs/ABRID-loader-versions/ (animated loader demos)
│   │   └── screenshots/                            # <- 10 disambiguated UI & jury-demo screenshots
│   └── RAG-Demo/                                   # Standalone Rug RAG FastAPI prototype (1 clean working copy)
│       ├── README.md                               # <- rag/README.md (updated paths)
│       ├── rag_app.py                              # <- rag/rag_app.py (WEB updated to ../Web/rug-home)
│       ├── test_rag.py                             # <- rag/test_rag.py
│       ├── requirements.txt                        # <- rag/requirements.txt
│       ├── sample-source.md                        # <- rag/sample-source.md
│       ├── .gitignore                              # <- rag/.gitignore
│       └── .rag-deps/                              # <- rag/.rag-deps/ (gitignored local deps so test_rag.py runs offline!)
│
├── 09-Archive/
│   ├── README.md                                   # [NEW] Short folder README
│   ├── Governance-Backups/                         # <- _governance-backups/ (6 folders, 9 pre-commit drafts from 2026-12-22)
│   ├── Bundles/                                    # [NEW] Verified git bundles saved outside nested repos
│   │   └── landing-page.bundle                     # [NEW in Stage 2] git bundle create --all of landing-page repo
│   └── Abrid-welcome-home.zip                      # <- rag/outputs/Abrid-welcome-home.zip (4 unique earlier prototype files)
│
└── _trash/                                         # [NEW in Stage 2] All soft-deleted duplicates, vendor bloat & junk (gitignored)
```

---

## 4. Every Old -> New Path (Complete Move & Rename Manifest)

### 4.1 Items Staying in Place (Zero Path Changes)
| Path | Status | Notes |
|---|---|---|
| `.git/`, `.gitignore` | Stays | `.gitignore` updated in Stage 2 |
| `AGENTS.md`, `STATUS.md`, `Decisions.md`, `Conventions.md`, `Backlog.md`, `HANDOFF.md`, `REORG_PLAN.md` | Stays | Root governance preserved; `AGENTS.md` gets index-maintenance rule; `Conventions.md` & `HANDOFF.md` updated |
| `01-Roadmap/ABRID_Product_and_Engineering_Roadmap.md` | Stays | Tracked file untouched |
| `02-Research/Data-Protection-Verification.md` | Stays | Tracked file untouched |
| `04-Development/Document-Processor/` (15 tracked files + `.venv/`) | Stays | Core Python pipeline & `.venv` untouched (`corpus.py`, `retrieve.py`, `verify.py` paths stay valid!) |
| `05-Documentation/Legal-Corpus.md` | Stays | Tracked file untouched |
| `07-Resources/Legal-Corpus/{Source-Registry,Batch-01,Derived/{extracted-text,quality-reports,ocr,models}}` | Stays | All 47 PDFs, 4 manifests, 47 receipts, 6 registry files, both extraction snapshots (`b9414e4de6792098` and `1ab0d2f8be2576dd`), OCR samples, and MiniLM model stay untouched! |
| `08-Experiments/Retrieval/` (15 tracked files + 6 `indexes/*.sqlite`) | Stays | Benchmarks, reviewed passages & all 6 milestone SQLite indexes stay untouched |

### 4.2 Legal Research Visual-Review Moves (`02-Research/Law-09-08-Reviews/`)
| Old Path | New Path | Notes |
|---|---|---|
| `rag/abrid-law-13.png` | `02-Research/Law-09-08-Reviews/loi-09-08-fr-p13.png` | Rendered French Law 09-08 p. 13 (Art. 19 visual review; SHA-256 `93A9C72B...`) |
| `rag/abrid-law-29.png` | `02-Research/Law-09-08-Reviews/loi-09-08-fr-p29.png` | Rendered French Law 09-08 p. 29 (Art. 67 visual review; SHA-256 `4BC5C108...`) |
| `rag/abrid-review-ar-8.png` | `02-Research/Law-09-08-Reviews/loi-09-08-ar-p08.png` | Rendered Arabic Law 09-08 p. 8 (Art. 7) |
| `rag/abrid-review-ar-9.png` | `02-Research/Law-09-08-Reviews/loi-09-08-ar-p09.png` | Rendered Arabic Law 09-08 p. 9 (Art. 7–8) |
| `rag/abrid-review-ar-10.png` | `02-Research/Law-09-08-Reviews/loi-09-08-ar-p10.png` | Rendered Arabic Law 09-08 p. 10 (Art. 8–9) |
| `rag/abrid-review-ar-15.png` | `02-Research/Law-09-08-Reviews/loi-09-08-ar-p15.png` | Rendered Arabic Law 09-08 p. 15 (Art. 19) |
| `rag/abrid-review-ar-32.png` | `02-Research/Law-09-08-Reviews/loi-09-08-ar-p32.png` | Rendered Arabic Law 09-08 p. 32 (Art. 67) |
| `rag/abrid-review-fr-7.png` | `02-Research/Law-09-08-Reviews/loi-09-08-fr-p07.png` | Rendered French Law 09-08 p. 7 (Art. 7) |
| `rag/abrid-review-fr-8.png` | `02-Research/Law-09-08-Reviews/loi-09-08-fr-p08.png` | Rendered French Law 09-08 p. 8 (Art. 7–8) |
| `rag/abrid-review-fr-9.png` | `02-Research/Law-09-08-Reviews/loi-09-08-fr-p09.png` | Rendered French Law 09-08 p. 9 (Art. 8–9) |
| `rag/abrid-review-fr-13.png` | `02-Research/Law-09-08-Reviews/loi-09-08-fr-p13-bilingual.png` | Rendered French Law 09-08 p. 13 bilingual review (distinct SHA-256 `F2476640...`) |

### 4.3 Brand Assets & Generator Scripts (`07-Resources/Brand/`)
| Old Path | New Path | Notes |
|---|---|---|
| `rag/outputs/ABRID-identity-study/*` (81 files) | `07-Resources/Brand/Identity-Study/*` | Studies 01–06 (masters, icons, png, Brand-guide.md, OFL.txt) |
| `rag/outputs/ABRID-River-Bend/*` (27 files, excl. empty `png/masters/`) | `07-Resources/Brand/River-Bend/*` | Approved Study 06 |
| `rag/outputs/ABRID-River-Parallel/*` (25 files) | `07-Resources/Brand/River-Parallel/*` | Study 07 v1 |
| `rag/outputs/ABRID-River-Parallel-v2/*` (25 files) | `07-Resources/Brand/River-Parallel-v2/*` | Study 07 v2 |
| `rag/outputs/abrid/assets/{11 unique mascot PNGs + Majorelle Blue Zellige Star Frame.png + kling_20261231_VIDEO_Animate_th_2659_0.mp4}` (13 files, excl. dup `-1.png`) | `07-Resources/Brand/Mascot/*` | Single deduplicated home for mascot art & video (untracked in landing-page `.git` and unreferenced by landing-page HTML/CSS/JS) |
| `rag/{abrid-build.py,abrid-hybrid.py,abrid-hybrid-v2.py,abrid-lock.py,abrid-render.mjs,abrid-font.ps1,abrid-png.ps1,abrid-lock-render.ps1,abrid-font-Regular.json,abrid-font-Medium.json,abrid-font-Bold.json}` (11 files) | `07-Resources/Brand/Scripts/*` | Update relative output paths (`../Identity-Study`, `../River-Bend`, `../River-Parallel`, `../River-Parallel-v2`) in Stage 2 |

### 4.4 Websites & UI Prototypes (`08-Experiments/Web/`)
| Old Path | New Path | Notes |
|---|---|---|
| `rag/outputs/abrid/` *(whole repo with `.git/`, `README.md`, `pages/`, `styles/`, `scripts/`, `components/`, `assets/{abali-logo.svg,manrope*,newsreader*}`)* | `08-Experiments/Web/landing-page/` | Moved as ONE whole folder with its `.git` preserved (after moving untracked dup `Alwayzz/` to `_trash/` and untracked mascots to `07-Resources/Brand/Mascot/`). Bundle created & verified first! |
| `08-Experiments/Website-Workspace/outputs/abrid/*` (flat `index.html`, `styles.css`, `abrid-loader.*`, `rag.*`, `welcome.js`, `hero.*`, `chat.*`, `README.md`, `assets/{abali-logo.svg,manrope*,newsreader*,4 .webp}`) | `08-Experiments/Web/rug-home/*` | Working flat web UI served by `08-Experiments/RAG-Demo/rag_app.py` |
| `rag/refs/verify-abrid.cjs` | `08-Experiments/Web/rug-home/verify-abrid.cjs` | Update relative `index.html` & screenshot paths inside `verify-abrid.cjs` |
| `rag/outputs/abrid-static/*` (7 files: 6 HTML + `styles.css`) | `08-Experiments/Web/static-site/*` | Update logo/mascot relative paths to `../../../07-Resources/Brand/...` |
| `Alwayzz/{.gitignore,index.html,package.json,package-lock.json,vite.config.js,src/main.jsx,src/styles.css}` (7 files) | `08-Experiments/Web/alwayzz/*` | Single source-only copy (no `node_modules/`, `dist/`, or unreferenced dup `.mp4`) |
| `rag/outputs/ABRID-HTML-CSS/*` (4 files) | `08-Experiments/Web/brand-showcase/*` | Static HTML/CSS identity showcase |
| `rag/outputs/ABRID-loader-versions/*` (5 files) | `08-Experiments/Web/loader-versions/*` | Animated dot-to-logo loader demo variants |
| `rag/outputs/{abrid-desktop.png,abrid-mobile.png,abrid-full.png,abrid-open-mobile.png,abrid-chat-mobile.png,abrid-chat-motion.png,rug-home.png}` | `08-Experiments/Web/screenshots/{welcome-desktop.png,welcome-mobile.png,welcome-full.png,welcome-open-mobile.png,chat-mobile.png,chat-motion.png,rug-home.png}` | Disambiguated prototype screenshots |
| `rag/{abrid-desktop.png,abrid-mobile.png,abrid-jury-result.png}` | `08-Experiments/Web/screenshots/{jury-desktop.png,jury-mobile.png,jury-result.png}` | Disambiguated jury-demo screenshots (different SHA-256 hashes from `welcome-*.png`) |

### 4.5 Standalone RAG Demo (`08-Experiments/RAG-Demo/`) & Archive (`09-Archive/`)
| Old Path | New Path | Notes |
|---|---|---|
| `rag/{rag_app.py,test_rag.py,requirements.txt,sample-source.md,README.md,.gitignore}` | `08-Experiments/RAG-Demo/*` | Update `rag_app.py` line 21: `WEB = ROOT.parent / "Web" / "rug-home"` (fixes broken path!) & update `README.md` |
| `rag/.rag-deps/` (1,009 files, 19.70 MB) | `08-Experiments/RAG-Demo/.rag-deps/` | Gitignored local deps kept with `RAG-Demo` so `test_rag.py` runs offline (see Exception E-4) |
| `_governance-backups/*` (6 folders, 9 `.md` files) | `09-Archive/Governance-Backups/*` | Pre-commit governance drafts from `2026-12-22 03:36–03:43 UTC` |
| `rag/outputs/Abrid-welcome-home.zip` (1 copy) | `09-Archive/Abrid-welcome-home.zip` | Preserves 4 earlier welcome-home HTML/CSS/JS/MD files not unzipped on disk |
| *(generated in Stage 2)* | `09-Archive/Bundles/landing-page.bundle` | `git bundle create --all` backup of `landing-page` repo, verified via `git bundle verify` |

### 4.6 New Navigation, Index & Log Files Created in Stage 2
- `START-HERE.md` (root — one screen, "I want to..." links to daily tasks)
- `INDEX.md` (root — every meaningful file/project grouped by type with one-line description and link; large sets summarized in one line)
- `00-Overview/README.md` and `00-Overview/Folder-Map.md`
- Short `README.md` in each main folder: `01-Roadmap/README.md`, `02-Research/README.md`, `03-Architecture/README.md`, `04-Development/README.md`, `05-Documentation/README.md`, `06-Logs/README.md`, `07-Resources/README.md`, `07-Resources/Brand/README.md`, `08-Experiments/README.md`, `08-Experiments/Retrieval/README.md`, `08-Experiments/Web/README.md`, `09-Archive/README.md`
- `08-Experiments/Web/index.html` (visual index listing & linking all 6 websites + screenshots)
- `06-Logs/CHANGELOG_REORG.md` (complete record of every move, rename, edit, and `_trash/` item)

---

## 5. Every Item Going to `_trash/` (With Reason & Evidence)

Nothing is permanently deleted; every item below is moved into `_trash/` preserving its original relative path.

| Item Moved to `_trash/` | Files | Size (MB) | Reason & Evidence |
|---|---:|---:|---|
| `07-Resources/Legal-Corpus/Derived/chat-runtime/` (`qwen2.5-1.5b-instruct-q4_k_m.gguf.download`, `llama-b13801.zip`) | 2 | 834.45 | Incomplete `.download` file (807.92 MB) + unextracted public llama.cpp release zip (26.53 MB) from 2026-12-29; zero references in repo. |
| `rag/refs/astroship/` (incl. `.git/`, `.astro/`, `node_modules/`, duplicate `abali assets/`, `pnpm-workspace.yaml`) | 35,607 | 501.68 | Unmodified third-party GPL-3.0 Astro template (`surjithctly/astroship@da1272b`); `git status` confirms 0 modifications; all 13 `abali assets/` files are exact SHA-256 duplicates consolidated into `07-Resources/Brand/Mascot/`. |
| `08-Experiments/Website-Workspace/refs/astroship/` | 64 | 21.80 | Exact duplicate source copy of unmodified third-party `astroship` + exact duplicate `abali assets/`. |
| `Alwayzz/node_modules/`, `Alwayzz/dist/`, `Alwayzz/src/mascot-scroll.mp4` | 6,466 | 104.11 | Reinstallable npm dependencies (`package-lock.json` kept in `08-Experiments/Web/alwayzz/`), build output, and unreferenced video (`35FC5B94...`, 1 of 7 exact copies; canonical copy in `07-Resources/Brand/Mascot/`). |
| `rag/Alwayzz/` (entire copy incl. `node_modules/`, `dist/`) | 6,473 | 104.19 | Exact SHA-256 duplicate #2 of `Alwayzz/` across all 8 non-heavy files (`8233DDFA...`, `053E6CD4...`, etc.). |
| `rag/outputs/abrid/Alwayzz/` (entire copy incl. `node_modules/`, `dist/`) | 6,473 | 104.19 | Exact SHA-256 duplicate #3 of `Alwayzz/`, untracked inside `rag/outputs/abrid/`. |
| `08-Experiments/Website-Workspace/Alwayzz/` | 8 | 1.30 | Exact SHA-256 duplicate #4 of `Alwayzz/`. |
| `rag/abrid-edge/`, `rag/abrid-edge-cdp/`, `rag/abrid-edge-jury-final/`, `rag/abrid-edge-mobile/`, `rag/outputs/.abrid-render-profile/` | 1,013 | 36.72 | Disposable Edge/Chrome browser automation profile caches (`Default/`, `ShaderCache/`, `Crashpad/`, `Vpn Tokens`, `Trust Tokens`). |
| `rag/__pycache__/` | 2 | 0.02 | Regenerated Python bytecode cache. |
| `08-Experiments/Website-Workspace/` *(all remaining files after moving flat `outputs/abrid/` -> `08-Experiments/Web/rug-home/`)* | ~290 | ~13.00 | Exact SHA-256 duplicates of `rag/` (297 identical files); `Website-Workspace/README.md` superseded by `START-HERE.md`, `INDEX.md`, and folder `README.md`s. |
| `08-Experiments/Website-Workspace/refs/ImageToGridTransition/` & `IntroGridMotionTransition/` | 62 | 1.50 | Unmodified third-party MIT Codrops animation demos with stock images & `.DS_Store` files; zero code references (upstream URLs preserved in `09-Archive/Abrid-welcome-home.zip`). |
| 6 redundant brand `.zip` files in `rag/outputs/` (`ABRID-HTML-CSS.zip`, `ABRID-identity-study.zip`, `ABRID-loader-versions.zip`, `ABRID-River-Bend.zip`, `ABRID-River-Parallel.zip`, `ABRID-River-Parallel-v2.zip`) | 6 | 2.05 | Entry-by-entry SHA-256 verification confirmed 0 mismatches vs unzipped sibling folders preserved in `07-Resources/Brand/` and `08-Experiments/Web/`. |
| `08-Experiments/Website-Workspace/outputs/Abrid-welcome-home.zip` | 1 | 0.59 | Exact SHA-256 duplicate (`927101CA...`) of `09-Archive/Abrid-welcome-home.zip`. |
| `rag/outputs/abrid/assets/Left-profile fez mascot turnaround-1.png` | 1 | 1.70 | Exact SHA-256 duplicate (`5D93E0C3E043...`) of `Left-profile fez mascot turnaround.png`. |
| `rag/abrid-font.json` | 1 | <0.01 | Exact SHA-256 duplicate (`DED160EA...`) of `abrid-font-Medium.json` (unused by `abrid-build.py`). |
| `RAG-Project.md` | 1 | <0.01 | Untracked 10-line pointer to removed `./rag/` folder; superseded by `INDEX.md` and `08-Experiments/RAG-Demo/README.md`. |
| 14 empty placeholder dirs (`07-Resources/Legal-Corpus/00-Source-Registry` .. `07-Administrative-Publications` [13 dirs] + `ABRID-River-Bend/png/masters`) | 0 files | 0.00 | Empty unused scaffolding (`00-Source-Registry` was an empty shadow of active `Source-Registry`). |
| **Total moved to `_trash/`** | **~56,670** | **~1,727 MB** | **Zero legal source or provenance loss; 100% reversible.** |

*(Empty source shells `rag/`, `Alwayzz/`, `08-Experiments/Website-Workspace/`, and `_governance-backups/` are removed once every child item has been moved to its new home or `_trash/`.)*

---

## 6. Exceptions (Where Code, Git, or Legal Provenance Dictates Structure)

| ID | Path | Rule Exception | Justification |
|---|---|---|---|
| **E-1** | `07-Resources/Legal-Corpus/` (`Source-Registry/`, `Batch-01/originals/{ar,fr}/`, `Batch-01/receipts/`, `Derived/{extracted-text,quality-reports,ocr,models}/`) | Exceeds 2 levels below `07-Resources/`; keeps internal `Batch-01`, `Source-Registry`, `Derived` casing; keeps older snapshot `1ab0d2f8be2576dd` | Legal provenance & immutability: `corpus.py`, `verify.py`, 47 receipts, 4 manifests, `document-registry.csv`, and content-addressed snapshot `b9414e4de6792098` pin these exact relative paths and SHA-256 hashes. Older snapshot `1ab0d2f8be2576dd` kept per your instruction. |
| **E-2** | `04-Development/Document-Processor/` (incl. `.venv/`) | Keeps `.venv/` (2,540 files, 177.9 MB) inside `04-Development/Document-Processor/` | Required by existing scripts, `Data-Protection-Verification.md`, `Legal-Corpus.md`, and offline `unittest` / `verify.py` execution; already gitignored. |
| **E-3** | `08-Experiments/Web/landing-page/` (incl. `.git/`, `pages/`, `styles/`, `scripts/`, `components/`, `assets/`) | Nested Git repository (`houssamzaki/Abrid-landing-page`) with 3rd-level subfolders; contains its own copy of `abali-logo.svg` & `manrope`/`newsreader` fonts | Moved as one whole repo with `.git` intact per instruction (5 unpushed commits + uncommitted layout). Fonts/logo stay inside `assets/` because `pages/*.html` and `styles/*.css` load them locally. |
| **E-4** | `08-Experiments/RAG-Demo/.rag-deps/` | Keeps vendored Python deps (1,009 files, 19.7 MB) alongside `rag_app.py` (gitignored) | Neither system Python nor `Document-Processor/.venv` has `fastapi`/`pydantic`/`starlette` installed; keeping `.rag-deps/` lets `test_rag.py` pass offline both before and after reorganization without network installs. |
| **E-5** | `08-Experiments/Web/rug-home/` | Keeps its own `assets/` (`abali-logo.svg`, `manrope*`, `newsreader*`, 4 `.webp` files) & `verify-abrid.cjs` | `rag_app.py` mounts `WEB / "assets"` directly via FastAPI `StaticFiles` and serves `index.html`, `styles.css`, `rag.css`, `rag.js`, `welcome.js`, `abrid-loader.css` from this exact flat folder. |
| **E-6** | `07-Resources/Brand/{Identity-Study,River-Bend,River-Parallel,River-Parallel-v2}/` | Contains 3rd-level `masters/`, `icons/`, `png/` subfolders and per-package `OFL.txt` / Study `06` copies | Self-contained brand deliverable packages generated by `Brand/Scripts/` and referenced by `Brand-guide.md` & `static-site/*.html`; flattening would break generator scripts and license attribution. |
| **E-7** | `09-Archive/Governance-Backups/` | Retains 6 timestamped subfolders from `2026-12-22` | Preserves original timestamp/batch provenance of the 9 pre-commit governance drafts (`20261222-*`). |

---

## 7. Stage 2 Execution & Verification Plan (Only After Your Approval)

1. **Backup confirmation:** Confirm you have completed your own backup before any file changes begin.
2. **Pre-reorg baseline checks (before moving anything):**
   - Record SHA-256 hashes of all 47 PDFs in `07-Resources/Legal-Corpus/Batch-01/originals/`.
   - Run `Document-Processor` unit tests (`test_pipeline.py`, `test_answer.py` — expect 20/20 pass).
   - Run `verify.py` against snapshot `b9414e4de6792098` and current indexes `dce7b92658ab7dd4.sqlite` & `989e821f5ea08e92.sqlite`.
   - Run `test_rag.py` (with `PYTHONPATH=rag\.rag-deps` against `08-Experiments/Website-Workspace/test_rag.py` — baseline check before moving).
3. **Git preparation (never push):**
   - Commit the existing `HANDOFF.md` edit first on the current branch (no unrelated files staged).
   - Create and switch to branch `chore/reorg-workspace`.
   - Create `09-Archive/Bundles/` and run `git -C rag/outputs/abrid bundle create ... --all` -> `09-Archive/Bundles/landing-page.bundle`, then verify with `git bundle verify`.
4. **Execute moves & `_trash/`:**
   - Use `git mv` for any tracked file moves (note: all core tracked files stay in place; any moved tracked file uses `git mv`).
   - Move all files per Section 4 and soft-delete all Section 5 items into `_trash/`. Remove empty `rag/`, `Alwayzz/`, `08-Experiments/Website-Workspace/`, and `_governance-backups/`.
5. **Fix paths, configs & create easy-access docs:**
   - Fix `08-Experiments/RAG-Demo/rag_app.py` (`WEB = ROOT.parent / "Web" / "rug-home"`), `08-Experiments/RAG-Demo/README.md`, `08-Experiments/Web/rug-home/verify-abrid.cjs`, `08-Experiments/Web/static-site/*.html`, and `07-Resources/Brand/Scripts/*`.
   - Update `.gitignore` (add `_trash/`, `08-Experiments/RAG-Demo/.rag-deps/`, `08-Experiments/RAG-Demo/rug.sqlite3*`, `08-Experiments/Web/landing-page/` or track decision cleanly), `Conventions.md`, `HANDOFF.md`, and add the index-update rule to `AGENTS.md`.
   - Create `START-HERE.md`, `INDEX.md`, `00-Overview/Folder-Map.md`, all main-folder `README.md`s, `08-Experiments/Web/index.html`, and `06-Logs/CHANGELOG_REORG.md`.
6. **Post-reorg verification (stop & report if anything fails):**
   - Re-verify all 47 PDF SHA-256 hashes match the pre-reorg baseline and `document-registry.csv` 100%.
   - Re-run `Document-Processor` unit tests (`test_pipeline.py`, `test_answer.py`), `verify.py` (both indexes), and `08-Experiments/RAG-Demo/test_rag.py` (using `08-Experiments/RAG-Demo/.rag-deps`).
   - Programmatically verify every local Markdown/HTML link in `START-HERE.md`, `INDEX.md`, every `README.md`, and `08-Experiments/Web/index.html` resolves to an existing file or folder.
   - Review `git status --short --branch` and diff; commit cleanly on `chore/reorg-workspace` (NEVER push).

---

**STOPPING HERE FOR APPROVAL.** Please confirm:
1. You approve this updated `REORG_PLAN.md` (including Exception E-4 keeping `08-Experiments/RAG-Demo/.rag-deps/` so `test_rag.py` runs offline).
2. Your own backup is ready and I have your go-ahead to start Stage 2.
