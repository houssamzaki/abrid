---
title: "ABRID Project Status"
type: project-status
status: active
phase: 0
claimed_by: "Houssam Zaki"
updated: 2026-12-29
tags: [abrid, status, project-management]
---

# ABRID — Project Status

## Project snapshot

| Field | State |
|---|---|
| Project | ABRID |
| Domain | Moroccan legal information and knowledge retrieval |
| Lifecycle | Foundation with local corpus and retrieval experiment |
| Current phase | Phase 0 |
| Primary branch | main |
| GitHub | https://github.com/houssamzaki/abrid |
| Local repository | SecondBrain/Projects/Abrid |
| Corpus baseline commit | 67659c7 |
| Agent continuity | [Handoff](HANDOFF.md) |
| Application status | Document processor and command-line retrieval experiment |
| Launch status | Not launched |

The corpus and experiment were audited on 2026-12-29. Batch 01 has 47 official PDFs and 5,355 pages. Of 11,361 candidate chunks, 17 page-checked passages were indexed. Hybrid article recall@5 was 13/14, with 3/5 expected abstentions. The current-law scope is empty pending legal verification. Four OCR samples ran. The full OCR queue is 287 pages across five PDFs. All 13 automated tests passed. [Legal corpus and retrieval](05-Documentation/Legal-Corpus.md)

The follow-up verified historical data-protection dates against CNDP and SGG, ran two-column OCR on five decree pages, and evaluated seven supplemental questions. The unknown-status editions still require an amendment and applicability review. [Data-protection verification](02-Research/Data-Protection-Verification.md)

The local search demo was retired. The roadmap is the active plan. The first target user, workflow and legal domain remain open Phase 0 decisions. [Roadmap checkpoint](01-Roadmap/ABRID_Product_and_Engineering_Roadmap.md#execution-checkpoint--2026-12-29)

The current 27-passage index uses cosine-gated hybrid retrieval. It retrieved all expected articles at five on the bilingual and fresh validation sets. Correct abstentions improved to 3/3 and 7/8 respectively. The remaining false return asks for a current CNDP mailing address. The 15 remaining corpus and retrieval tests passed after the website was retired. [Retrieval abstention check](02-Research/Data-Protection-Verification.md#retrieval-abstention-check)

## Product direction

ABRID aims to make Moroccan legal and regulatory information easier to discover, retrieve, understand, and navigate.

The product must preserve source traceability and distinguish legal information from legal advice.

The roadmap is a proposal, not proof of implementation.

## Confirmed achievements

- [x] Project name selected.
- [x] Initial folder structure created.
- [x] Product and engineering roadmap created.
- [x] Dedicated GitHub repository created.
- [x] Independent ABRID Git repository initialized.
- [x] Main branch established.
- [x] Initial roadmap committed.
- [x] Initial push completed successfully.
- [x] Parent SecondBrain repository locally excludes Projects/Abrid.

## Current milestone

**M0 — Governance and project foundation**

Deliverables:

- AGENTS.md
- STATUS.md
- Decisions.md
- Conventions.md
- Backlog.md

These documents are an initial baseline and require review before being considered fully adopted.

## Current phase: Phase 0

Objective: establish a reliable foundation before committing to expensive implementation choices.

### Exit criteria

- Governance files reviewed and committed.
- Agent instruction loading verified for intended AI clients.
- Initial target user and workflow defined.
- Official-source strategy documented.
- Legal document versioning requirements specified.
- Architecture options compared against actual requirements.
- Initial evaluation criteria established.
- Legal, privacy, security, and data-rights questions recorded.

## Immediate next steps

1. Confirm the first user, high-value workflow, and legal domain under [ABR-004](Backlog.md#abr-004--define-first-target-user-and-workflow).
2. Use that decision to scope source terms, version and applicability review, and the representative benchmark. Data protection has source material and retrieval evidence for evaluating a candidate workflow.
3. Define citation, minimum supporting evidence, and abstention requirements for the [first vertical slice](Backlog.md#abr-008--specify-the-first-vertical-slice). Use the existing command-line experiment for measurement.
4. Track governance review and client instruction loading in the [foundation backlog](Backlog.md#p0--foundation).

## Open questions

- Who is the first target user?
- Which legal domain should be supported first?
- Which official sources provide reliable access?
- How should amendments and repeals be represented?
- Which languages are essential for the first release?
- What evidence will demonstrate retrieval quality?
- Which privacy, licensing, and regulatory obligations apply?

## Status update rules

Update this document when a milestone, phase, significant risk, or verified project state changes.

Never mark proposed, unverified, or incomplete work as completed.

Every completion claim should have observable evidence.
