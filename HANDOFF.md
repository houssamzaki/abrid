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

- Corpus baseline `67659c7` contains 47 pinned official PDF receipts, 5,355 pages and a processor with 13 passing tests. The local index has 17 reviewed passages. Originals, virtual environment, model weights, OCR output and databases are ignored by Git. [Reproduction guide](05-Documentation/Legal-Corpus.md)
- The data-protection review established historical commencement evidence for Law 09-08 and ran column OCR on all five pages of the French decree. Its supplemental evaluation found 3/5 expected articles and abstained on 2/2 queries. All three data-protection editions remain `unknown` for current-law retrieval. [Review and exact commands](02-Research/Data-Protection-Verification.md)
- The local index has 27 reviewed passages. The cosine cutoff and case-reference rule improved hybrid abstention to 3/3 on the bilingual set and 7/8 on fresh questions. Both sets retained all expected articles at five. The remaining false return is a current CNDP mailing-address question. Current-law status verification remains open. [Retrieval abstention check](02-Research/Data-Protection-Verification.md#retrieval-abstention-check)
- The local search demo was retired and its servers stopped. The roadmap records the confirmed first audience, workflow and legal domain. [Roadmap checkpoint](01-Roadmap/ABRID_Product_and_Engineering_Roadmap.md#execution-checkpoint--2026-12-29)
- The existing `_governance-backups/` directory is user work outside this change. Preserve it and stage by explicit path.

## Resume here

1. Build the first CLI answer for phone-number use in advertising SMS. Verify Article 10 against the official edition and check CNDP guidance and later changes before describing applicability.
2. Evaluate supported variants, misleading premises, missing evidence and excluded requests. Continue the decree OCR and applicability review as future corpus work.
3. Pull the latest GitHub refs before publishing. Use a focused branch, make meaningful verified commits, and push to `origin`. Land checked changes on the default branch without rewriting history or bypassing required checks. Keep work-in-progress on its feature branch and record its URL when useful.

## Update before handoff

Refresh the date and checkpoint after each verified milestone. Record the work finished, exact verification commands and outcome, the next concrete action, and any blocker or open claim. Use [STATUS.md](STATUS.md) for milestones, [Backlog.md](Backlog.md) for task IDs and acceptance criteria, [Decisions.md](Decisions.md) for durable choices, and links for detailed evidence. Keep this page short enough to read at the start of every session.
