---
title: "ABRID Agent Handoff"
type: handoff
status: active
phase: 1
claimed_by: "unclaimed"
updated: 2026-12-29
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

- SMS answer implementation `7fd1a3e` on `feat/sms-grounded-answer`, based on `0065d1d` and the product-direction commit `163a6ab`. Use `git branch -a --contains 7fd1a3e` to confirm where the feature has landed.
- The offline CLI answers general English and French questions about advertising SMS from the reviewed Law 09-08 Article 10 passage and cited CNDP guidance. It labels the 2009 source and applicability limit, abstains on uncovered requests, and declines case advice, court predictions and non-Moroccan law. Current-law status remains unknown. [Legal review](02-Research/Data-Protection-Verification.md#direct-marketing-by-sms--article-10)
- Last checks on 2026-12-29 passed 20/20 unit tests and 22/22 CLI question cases, plus two missing-evidence/index checks. Both index audits covered 47 PDFs, 5,355 pages and 28 reviewed passages. Local keyword index `dce7b92658ab7dd4.sqlite` and hybrid index `989e821f5ea08e92.sqlite` are ignored artifacts. [Exact commands and retrieval results](05-Documentation/Legal-Corpus.md#grounded-cli-answer-for-advertising-sms)

- Corpus baseline `67659c7` contains 47 pinned official PDF receipts, 5,355 pages and a processor with 13 passing tests. The original index had 17 reviewed passages. Originals, virtual environment, model weights, OCR output and databases are ignored by Git. [Reproduction guide](05-Documentation/Legal-Corpus.md)
- The data-protection review established historical commencement evidence for Law 09-08 and ran column OCR on all five pages of the French decree. Its supplemental evaluation found 3/5 expected articles and abstained on 2/2 queries. All three data-protection editions remain `unknown` for current-law retrieval. [Review and exact commands](02-Research/Data-Protection-Verification.md)
- In the prior 27-passage index, the cosine cutoff and case-reference rule improved hybrid abstention to 3/3 on the bilingual set and 7/8 on fresh questions. Both sets retained all expected articles at five. The remaining false return is a current CNDP mailing-address question. Current-law status verification remains open. [Retrieval abstention check](02-Research/Data-Protection-Verification.md#retrieval-abstention-check)
- The local search demo was retired and its servers stopped. The roadmap records the confirmed first audience, workflow and legal domain. [Roadmap checkpoint](01-Roadmap/ABRID_Product_and_Engineering_Roadmap.md#execution-checkpoint--2026-12-29)
- The existing `_governance-backups/` directory is user work outside this change. Preserve it and stage by explicit path.

## Website workspace prototype

A copy of the separate website and RAG experiments is in [Website-Workspace](08-Experiments/Website-Workspace/README.md). The connected home page is `outputs/abrid`; the changes made to its home page were reverted after the intended website was unclear. Its two offline Python tests passed after copying using the original workspace dependencies. The React concept built in the original workspace. These prototypes are not integrated with the reviewed legal-answer CLI. Browser profiles, dependencies, builds, local databases, environment files and nested Git metadata were excluded; the original remains in place.

## Resume here

1. Resolve the Article 10 applicability gap. Check draft 053.26 against SGG and Parliament for adoption and commencement, and reconcile the statute, CNDP SMS guidance and consumer and telecom rules before opening current-law answers.
2. Collect independent citizen questions in French, Arabic and Darija, including opt-out, channel and prior-customer variants, and evaluate abstention before expanding the answer workflow. The CLI currently uses fixed intent patterns and the two supported answer languages.
3. Continue the decree OCR page-boundary and applicability review before admitting decree passages.

## Update before handoff

Refresh the date and checkpoint after each verified milestone. Record the work finished, exact verification commands and outcome, the next concrete action, and any blocker or open claim. Use [STATUS.md](STATUS.md) for milestones, [Backlog.md](Backlog.md) for task IDs and acceptance criteria, [Decisions.md](Decisions.md) for durable choices, and links for detailed evidence. Keep this page short enough to read at the start of every session.
