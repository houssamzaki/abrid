---
title: "ABRID Agent Handoff"
type: handoff
status: active
phase: 0
claimed_by: "unclaimed"
updated: 2027-01-01
tags: [abrid, handoff]
---

# ABRID agent handoff

ABRID is an independent Git repository at `C:\Users\Houssam\SecondBrain\Projects\Abrid`. Start with [AGENTS.md](AGENTS.md), this file and the task at hand. Check the live branch, recent commits and worktree before using any recorded state.

```powershell
git status --short --branch
git log -5 --oneline --decorate
```

## Product direction

Moroccan citizens are the initial audience. They should be able to ask everyday questions in natural language and get short, conversational replies with specific provisions, official links and clear uncertainty. Start with personal data protection and privacy, then expand across Moroccan law as evidence coverage improves. Personal legal advice, court outcome predictions, non-Moroccan law and uncited answers are out of scope. [D-008](Decisions.md#d-008--first-audience-domain-and-answer-experience)

## Current checkpoint

- 2027-01-01 · [ABR-009 routing follow-up](08-Experiments/Retrieval/French-Citizen-Evaluation.md#intent-routing-follow-up--2027-01-01). Both indexes returned 7/10 grounded answers, 10/10 correct refusals and 4/4 explicit freshness refusals. Prior-customer variants and independent evaluation remain open. Alwayzz `522d760` is catalogued and built locally. The two branches have a [merge-readiness checklist](05-Documentation/Merge-Readiness.md).

- 2027-01-01 · ABR-012/013, commit `40c1e31`. [Deployment and cost](03-Architecture/Deployment-and-Observability.md) and [business validation](02-Research/Business-Assumptions-Validation.md) proposals. Both temporary SQLite backup copies passed corpus/index audit. Staging and citizen research remain in review.

- 2027-01-01 · ABR-011 [French answer UX](05-Documentation/Answer-UX.md), ABRID commit `3718326`, nested branch `work/french-legal-ux` at `c991b2a`. Edge checks passed at 320, 390 and 1440 CSS px. The four demo tests passed. Manual accessibility and maintainer review remain open.

- 2027-01-01 · ABR-001/002 [governance and client loading](05-Documentation/Governance-and-Client-Loading.md), commit `63aca24`. Codex 0.180.0, Claude Code 2.1.353 and OpenCode 2.6.6 verified. The Claude adapter imports the canonical policy. Separate authenticated loading and adoption remain in review.

- 2027-01-01 · ABR-010 [architecture comparison](03-Architecture/Phase-0-Architecture-Comparison.md), commit `27b5600`, proposal D-009. Benchmarked 30 local warm lookups per mode with 28 indexed passages. Production candidates require representative measurements and maintainer review.

- 2027-01-01 · ABR-015 [legal obligations and source rights](02-Research/Legal-Obligations-and-Source-Rights.md), commit `86624a9`. Terms and evidence gaps recorded for all 12 baseline entries. Qualified Moroccan review and per-edition permission decisions are pending.

- 2027-01-01 · ABR-014 [threat model and local checks](03-Architecture/Security-Threat-Model.md#local-verification--2027-01-01), commit `a2408fb`. Removed provider routing from legal questions, moved legal question input to stdin and moved Gemini credentials to headers. Tests 23/23 and 4/4, plus both index audits and two live local CLI smoke cases.

- 2027-01-01 · ABR-007 [privacy assessment](02-Research/Privacy-Assessment.md), commit `21d1670`. Baseline data flows and qualified-review questions recorded.

- 2027-01-01 · ABR-005/006, commit `8f9d9be`. [Source inventory](02-Research/Official-Source-Inventory.md), [lifecycle specification](03-Architecture/Legal-Document-Lifecycle.md) and snapshot `ad421433296c20c9` updated. Three metadata records changed. Both indexes passed audit with byte-identical candidate chunks. [Verification](STATUS.md#verification--2027-01-01)
- 2027-01-01 · ABR-009, commit `8bd16cb`. [French candidate benchmark](08-Experiments/Retrieval/French-Citizen-Evaluation.md) scored 20 separate prompts on both audited indexes. Keyword hit 9/10 expected passages at five and hybrid 8/10. The CLI gave no grounded answer to ten expected positives and correctly abstained on all ten negatives. Independent citizen questions and labels are pending.

- 2027-01-01 · ABR-006/008 [decree OCR review](02-Research/Data-Protection-Verification.md#french-decree-ocr), commit `480a903`. All five rendered pages checked. The new crops follow the scanned columns and exclude the next decree on p. 5. Five samples remain quarantined with page-specific blockers. Processor tests passed 23, demo tests passed four, and both unchanged 28-passage indexes passed the audit.

- 2027-01-01 · ABR-005/006/008, commit `87713ea`. The [applicability matrix](02-Research/Article-10-Applicability.md#qualified-review-packet) records evidence for the dated edition, draft referral and consumer/telecom overlap. The [vertical-slice specification](03-Architecture/SMS-Vertical-Slice.md) is ready for review. Current-law remains closed.

- 2027-01-01 · ABR-003 [roadmap reconciliation](01-Roadmap/ABRID_Product_and_Engineering_Roadmap.md#execution-checkpoint--2027-01-01) committed as `c19dbdc`. From consolidated baseline `c4f83cb`, the processor suite passed 22 tests, the local RAG suite passed four, and both index audits passed. Each audit covered 47 PDFs, 5,355 pages and 28 reviewed passages. [Commands](STATUS.md#verification--2027-01-01)
- [French SMS demo](05-Documentation/Legal-Corpus.md#french-sms-demo). Launch [Abrid-FR.cmd](08-Experiments/RAG-Demo/Abrid-FR.cmd) from the consolidated workspace. It serves [the French legal page](08-Experiments/Web/landing-page/pages/legal.html) from the nested landing-page repository at `/legal.html`. Historical Edge checks at 320, 390 and 1440 px covered submission, citations, editing and refusals. Historical CLI checks passed 37 questions on each index.

- 2027-01-01 · ABR-009 [SMS boundary checks](05-Documentation/Legal-Corpus.md#sms-boundary-checks). Ran `& './04-Development/Document-Processor/.venv/Scripts/python.exe' -B -m unittest discover -s 04-Development/Document-Processor -p 'test_*.py'` from the repository root. All 21 passed. Both local indexes passed 15 refusal checks and five supported controls. Collect independent questions next. Arabic and Darija answers remain unsupported. The [Ministry report](https://www.chambredesrepresentants.ma/system/files/documents/RapportBudgetJustice.pdf#page=82) records referral. Searches of SGG and the House of Representatives for 053.26 and 09-08 did not establish adoption or commencement. Keep the current-law restriction.

- SMS answer implementation `7fd1a3e` on `feat/sms-grounded-answer`, based on `0065d1d` and the product-direction commit `163a6ab`. Use `git branch -a --contains 7fd1a3e` to confirm where the feature has landed.
- The offline CLI answers general English and French questions about advertising SMS from the reviewed Law 09-08 Article 10 passage and cited CNDP guidance. It labels the 2009 source and applicability limit, abstains on uncovered requests, and declines case advice, court predictions and non-Moroccan law. Current-law status remains unknown. [Legal review](02-Research/Data-Protection-Verification.md#direct-marketing-by-sms--article-10)
- Last checks on 2026-12-29 passed 20/20 unit tests and 22/22 CLI question cases, plus two missing-evidence/index checks. Both index audits covered 47 PDFs, 5,355 pages and 28 reviewed passages. Local keyword index `dce7b92658ab7dd4.sqlite` and hybrid index `989e821f5ea08e92.sqlite` are ignored artifacts. [Exact commands and retrieval results](05-Documentation/Legal-Corpus.md#grounded-cli-answer-for-advertising-sms)

- Corpus baseline `67659c7` contains 47 pinned official PDF receipts, 5,355 pages and a processor with 13 passing tests. The original index had 17 reviewed passages. Originals, virtual environment, model weights, OCR output and databases are ignored by Git. [Reproduction guide](05-Documentation/Legal-Corpus.md)
- The data-protection review established historical commencement evidence for Law 09-08 and ran column OCR on all five pages of the French decree. Its supplemental evaluation found 3/5 expected articles and abstained on 2/2 queries. All three data-protection editions remain `unknown` for current-law retrieval. [Review and exact commands](02-Research/Data-Protection-Verification.md)
- In the prior 27-passage index, the cosine cutoff and case-reference rule improved hybrid abstention to 3/3 on the bilingual set and 7/8 on fresh questions. Both sets retained all expected articles at five. The remaining false return is a current CNDP mailing-address question. Current-law status verification remains open. [Retrieval abstention check](02-Research/Data-Protection-Verification.md#retrieval-abstention-check)
- The earlier local search demo was retired. The current prototype serves the French SMS workflow. [Roadmap checkpoint](01-Roadmap/ABRID_Product_and_Engineering_Roadmap.md#execution-checkpoint--2027-01-01)
- The historical governance drafts were moved from `_governance-backups/` to [09-Archive/Governance-Backups/](09-Archive/Governance-Backups/).

## Vault reorganization & prototypes

- Reorganized the workspace on branch `chore/reorg-workspace` (see [06-Logs/CHANGELOG_REORG.md](06-Logs/CHANGELOG_REORG.md) and [INDEX.md](INDEX.md)). Daily entry point is [START-HERE.md](START-HERE.md).
- Web prototypes live under [08-Experiments/Web/](08-Experiments/Web/README.md) (visual index: [08-Experiments/Web/index.html](08-Experiments/Web/index.html)). The nested landing-page repository (`houssamzaki/Abrid-landing-page`) was moved whole with its `.git` to `08-Experiments/Web/landing-page/` (gitignored by the main repo) and backed up as a verified bundle in `09-Archive/Bundles/landing-page.bundle`.
- [RAG-Demo](08-Experiments/RAG-Demo/README.md) serves the nested landing page. `/legal.html` uses the offline Moroccan legal-answer CLI. `/chat.html` uses the separate document-upload workflow.
- Brand identity studies, mascot artwork, and generator scripts were deduplicated into [07-Resources/Brand/](07-Resources/Brand/README.md), and the 11 Law 09-08 PDF page-review renders live in [02-Research/Law-09-08-Reviews/](02-Research/Law-09-08-Reviews/).

## Resume here

1. Continue Wave 1–2 acceptance. Start with `Get-Content 02-Research/Article-10-Applicability.md,08-Experiments/Retrieval/French-Citizen-Evaluation.md`. Obtain qualified applicability review and independently collected, labelled French questions. Retain the current-law gate and existing 28 reviewed passages.
2. Expansion remains gated by those Wave 1–2 criteria. After acceptance, page-check and evaluate the next eligible Law 09-08 rights passages under edition scope. Decree promotion also needs reviewed OCR transcriptions and replayable admission.

## Final verification · 2027-01-01

- [Core and demo commands](STATUS.md#verification--2027-01-01) passed 23 processor tests and four RAG demo tests. Both corpus/index audits and both restored copies covered 47 PDFs, 5,355 pages and 28 indexed passages. The baseline answer outcomes reproduced on all 20 candidate cases per index.
- [Graphify](graphify-out/GRAPH_REPORT.md) was refreshed from committed source snapshot `40c1e31` using `graphify update .` in an isolated archive and offline semantic review. Verified 518 nodes, 1,201 edges, 25 communities and all 518 file references in the [Obsidian canvas](graphify-out/obsidian/graph.canvas). `graphify def column_regions` and `graphify query "French answer UX edition badges backup restore business validation" --depth 1 --budget 1400` resolved locally.
- ABRID checkpoints are on `work/abrid-execution`. The nested legal pages are on `work/french-legal-ux`. Existing unrelated Web work remains in both worktrees. No branch was pushed or deployed.

## Update before handoff

Refresh the date and checkpoint after each verified milestone. Record the work finished, exact verification commands and outcome, the next concrete action, and any blocker or open claim. Use [STATUS.md](STATUS.md) for milestones, [Backlog.md](Backlog.md) for task IDs and acceptance criteria, [Decisions.md](Decisions.md) for durable choices, and links for detailed evidence. Keep this page short enough to read at the start of every session.
