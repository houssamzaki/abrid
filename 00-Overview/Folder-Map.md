---
title: "ABRID Folder Map & Naming Rules"
type: overview
status: active
phase: 0
claimed_by: "ABRID maintainers"
updated: 2027-01-01
tags: [abrid, folder-map, conventions]
---

# ABRID — Folder Map & Naming Rules

## Top-Level Structure

| Folder | Role |
|---|---|
| `/` (root) | `START-HERE.md`, `INDEX.md`, `REORG_PLAN.md`, `.gitignore`, and the canonical governance files (`AGENTS.md`, `STATUS.md`, `Decisions.md`, `Conventions.md`, `Backlog.md`, `HANDOFF.md`). |
| `00-Overview/` | Start pages, orientation, and this folder map. |
| `01-Roadmap/` | Product & engineering roadmap. |
| `02-Research/` | Legal source verification notes and rendered Law 09-08 PDF page-review images. |
| `03-Architecture/` | Technical architecture and design comparison documents. |
| `04-Development/` | Core ABRID code (`Document-Processor/` + local `.venv/`). |
| `05-Documentation/` | Workflow, setup, and reproduction guides (`Legal-Corpus.md`). |
| `06-Logs/` | Operational logs and `CHANGELOG_REORG.md`. |
| `07-Resources/` | Immutable `Legal-Corpus/` (47 official PDFs, registries, receipts, derived artifacts), deduplicated `Brand/` assets, and `Presentations/` slide decks. |
| `08-Experiments/` | `Retrieval/` benchmarks & indexes, `Web/` UI prototypes (indexed in `Web/index.html`), and `RAG-Demo/` (French legal Q&A + document upload server). |
| `09-Archive/` | Historical governance backups, archived prototype zips, retired workspace handoffs, and verified Git bundles. |
| `graphify-out/` | Graphify knowledge graph (`graph.json`, `GRAPH_REPORT.md`, `graph.html`, and `obsidian/` vault) for fast AI-agent and Obsidian navigation. |

## Placement & Naming Rules

1. **One home per type:** Put each new file in the single folder matching its type above. Do not drop new projects or scratch dumps at the repository root.
2. **Shallow depth:** Keep at most two folder levels below each main folder (`00-`–`09-`), except where code, Git repos, or legal corpus provenance require deeper paths (`Legal-Corpus/`, `Document-Processor/`, `Brand/`, `landing-page/`).
3. **Consistent filenames:** Use descriptive `Title-With-Hyphens.md` or lowercase `kebab-case`. Use `YYYY-MM-DD` for dated logs. Avoid vague names (`final2`, `new`, `misc`).
4. **Immutable legal provenance:** Never edit official PDFs, receipts, manifests, or historical snapshots under `07-Resources/Legal-Corpus/`.
5. **Keep indexes current:** Whenever files or projects are added, moved, renamed, or removed, update [INDEX.md](../INDEX.md), [START-HERE.md](../START-HERE.md) (if a daily entry changes), the owning folder's `README.md`, and [08-Experiments/Web/index.html](../08-Experiments/Web/index.html) (for web prototypes).
