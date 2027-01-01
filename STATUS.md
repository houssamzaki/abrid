---
title: "ABRID Project Status"
type: project-status
status: active
phase: 0
claimed_by: "Houssam Zaki"
updated: 2027-01-01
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
| Application status | Document processor, retrieval and local cited SMS answers |
| Launch status | Not launched |

The corpus and experiment were audited on 2026-12-29. Batch 01 has 47 official PDFs and 5,355 pages. Of 11,361 candidate chunks, 17 page-checked passages were indexed. Hybrid article recall@5 was 13/14, with 3/5 expected abstentions. The current-law scope is empty pending legal verification. Four OCR samples ran. The full OCR queue is 287 pages across five PDFs. All 13 automated tests passed. [Legal corpus and retrieval](05-Documentation/Legal-Corpus.md)

The follow-up verified historical data-protection dates against CNDP and SGG, ran two-column OCR on five decree pages, and evaluated seven supplemental questions. The unknown-status editions still require an amendment and applicability review. [Data-protection verification](02-Research/Data-Protection-Verification.md)

The earlier local search demo was retired. The current loopback prototype serves the cited French SMS workflow. The maintainer confirmed Moroccan citizens and personal data protection, starting with a question about using a phone number for marketing. The roadmap reconciles evidence and open milestones for Phases 0–8 against D-001 through D-008. [Roadmap checkpoint](01-Roadmap/ABRID_Product_and_Engineering_Roadmap.md#execution-checkpoint--2027-01-01)

The prior 27-passage index used cosine-gated hybrid retrieval. It retrieved all expected articles at five on the bilingual and fresh validation sets. Correct abstentions improved to 3/3 and 7/8 respectively. The remaining false return asks for a current CNDP mailing address. The 15 remaining corpus and retrieval tests passed after the website was retired. [Retrieval abstention check](02-Research/Data-Protection-Verification.md#retrieval-abstention-check)

The 28-passage index adds the checked French Article 10. The local CLI provides dated, cited answers about SMS marketing in English and French and abstains when it lacks reviewed evidence. Both indexes passed the corpus audit. The 20 unit tests and 22 CLI question cases passed. These small sets cover the local slice and its boundary checks. Current-law applicability remains unverified. [Implementation and reproduction](05-Documentation/Legal-Corpus.md#grounded-cli-answer-for-advertising-sms)

## Product direction

ABRID is a conversational Moroccan legal-information assistant for citizens. It will start with personal data protection and privacy, answer everyday questions briefly, cite official Moroccan provisions and acknowledge uncertainty. Personal legal advice, court predictions, non-Moroccan law and uncited answers are outside its scope. [D-008](Decisions.md#d-008--first-audience-domain-and-answer-experience)

The roadmap is a proposal, not proof of implementation.

## Confirmed achievements

- 2027-01-01 · [Intent routing follow-up](08-Experiments/Retrieval/French-Citizen-Evaluation.md#intent-routing-follow-up--2027-01-01) produced 7/10 grounded answers and 10/10 correct refusals on both indexes. Alwayzz at `522d760` passed the production build. [Merge-readiness checklist](05-Documentation/Merge-Readiness.md)

- 2027-01-01 · [Deployment and observability](03-Architecture/Deployment-and-Observability.md) and [business validation](02-Research/Business-Assumptions-Validation.md) proposals documented. Both local SQLite backup copies passed audit. Pilot and paid-service evidence remain open.

- 2027-01-01 · [French answer UX](05-Documentation/Answer-UX.md) verified in Edge at 320, 390 and 1440 CSS px. The page and script are checkpointed locally in the nested repo at `c991b2a`. The four demo tests passed.

- 2027-01-01 · [Governance and client instruction audit](05-Documentation/Governance-and-Client-Loading.md) checked the five root files, verified three installed CLI versions and added the Claude adapter. Maintainer adoption and fresh-session verification remain open.

- 2027-01-01 · [Architecture comparison](03-Architecture/Phase-0-Architecture-Comparison.md) records candidate pipelines and measured local keyword/hybrid timings. D-009 is proposed. Production selection remains open.

- 2027-01-01 · [Legal obligations and rights register](02-Research/Legal-Obligations-and-Source-Rights.md) covers every baseline portal, Law 66.23, official-text rights and the planned paid-offer boundary. Qualified review and edition-level reuse clearance remain open.

- 2027-01-01 · [Security threat model](03-Architecture/Security-Threat-Model.md) and defensive fixes. The legal endpoint uses only local retrieval even with provider keys. The processor suite passed 23 tests, the demo suite passed four and both corpus/index audits passed.
- 2027-01-01 · [Privacy assessment](02-Research/Privacy-Assessment.md) documents the observed CLI and demo data flows, provider boundary and outstanding retention and rights decisions. ABR-007 is in review.
- 2027-01-01 · [Source inventory](02-Research/Official-Source-Inventory.md) and [lifecycle specification](03-Architecture/Legal-Document-Lifecycle.md) now cover 15 access points and discrete legal events. Regenerated snapshot `ad421433296c20c9` with three metadata updates and byte-identical candidate chunks. Both indexes audited successfully against it.
- 2027-01-01 · The [French SMS candidate benchmark](08-Experiments/Retrieval/French-Citizen-Evaluation.md#baseline-results--2027-01-01) found 9/10 exact passage hits at five for keyword and 8/10 for hybrid. The CLI declined all ten answerable cases and all ten expected refusals on both indexes. Independent citizen evaluation remains open.
- 2027-01-01 · Five [decree OCR](02-Research/Data-Protection-Verification.md#french-decree-ocr) pages passed boundary review. The new crop excludes the next decree on page 5. Processor tests passed 23, demo tests passed four, and both index audits passed. Text admission remains open.
- 2027-01-01 · The [SMS specification](03-Architecture/SMS-Vertical-Slice.md) and [applicability matrix](02-Research/Article-10-Applicability.md) document the dated evidence, sectoral gaps and tests. The latest verified stage of draft 053.26 is referral to SGG. Current-law retrieval stays closed pending qualified review.

- 2027-01-01 · [French SMS demo](05-Documentation/Legal-Corpus.md#french-sms-demo) passed 22 processor tests and 37 questions per local index. The French web client displays page-specific references and French refusals.
- 2027-01-01 · [SMS boundary checks](05-Documentation/Legal-Corpus.md#sms-boundary-checks) passed for 15 synthetic prompts. General Arabic and Darija permission probes still received refusals.

- [x] Project name selected.
- [x] Initial folder structure created.
- [x] Product and engineering roadmap created.
- [x] Dedicated GitHub repository created.
- [x] Independent ABRID Git repository initialized.
- [x] Main branch established.
- [x] Initial roadmap committed.
- [x] Initial push completed successfully.
- [x] Parent SecondBrain repository locally excludes Projects/Abrid.

### Verification · 2027-01-01

The processor suite passed 25 tests and the local demo suite passed four. Both audits passed and reported 47 PDFs, 5,355 pages, 11,361 candidate chunks and 28 indexed passages each. The audit CLI requires both positional arguments.

```powershell
$processor = '04-Development/Document-Processor'
$processorPython = "$processor/.venv/Scripts/python.exe"
$snapshot = '07-Resources/Legal-Corpus/Derived/quality-reports/ad421433296c20c9'
$indexes = '08-Experiments/Retrieval/indexes'
& $processorPython -B -m unittest discover -s $processor -p 'test_*.py' -v
& $processorPython -B "$processor/verify.py" $snapshot "$indexes/dce7b92658ab7dd4.sqlite"
& $processorPython -B "$processor/verify.py" $snapshot "$indexes/989e821f5ea08e92.sqlite"
Push-Location 08-Experiments/RAG-Demo
$env:PYTHONPATH = '.rag-deps'
python -B -m unittest -v test_rag
Pop-Location
```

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

1. Verify Article 10 applicability and watch draft 053.26 before considering current-law answers. [Research](02-Research/Data-Protection-Verification.md#direct-marketing-by-sms--article-10)
2. Obtain independently collected and labelled French questions before expanding the [answer slice](Backlog.md#abr-008--specify-the-first-vertical-slice). The candidate baseline documents retrieval and routing gaps. Arabic and Darija are deferred for this demo.
3. Track governance review and client instruction loading in the [foundation backlog](Backlog.md#p0--foundation).

## Open questions

- Which official sources provide reliable access?
- How should amendments and repeals be represented?
- Which languages are essential for the first release?
- What evidence will demonstrate retrieval quality?
- Which privacy, licensing, and regulatory obligations apply?

## Status update rules

Update this document when a milestone, phase, significant risk, or verified project state changes.

Never mark proposed, unverified, or incomplete work as completed.

Every completion claim should have observable evidence.
