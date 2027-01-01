---
title: "ABRID merge-readiness checklist"
type: documentation
status: in-progress
phase: 0
claimed_by: "unclaimed"
updated: 2027-01-01
tags: [abrid, git, governance, verification]
---

# ABRID merge-readiness checklist

The local ABRID review branch is `work/abrid-execution`. The nested landing-page review branch is `work/french-legal-ux`. They have independent histories and default branches. Prepare and approve each landing separately.

## Shared gates

- [ ] Record the maintainer's acceptance of the [ABR-001 baseline](../Backlog.md#abr-001--review-and-adopt-governance-baseline) and disposition of [D-009](../Decisions.md#d-009--phase-0-baselines-and-production-selection). Keep open legal, privacy, source-rights, client-loading and citizen-evaluation items visible. Confirm that current-law and corpus expansion remain closed.
- [ ] Update remote refs when authorized. Verify ancestry and review the exact feature-to-default diffs. Use a fresh checkout for release verification, without carrying forward uncommitted changes from either current workspace.
- [ ] Inspect committed file lists for credentials, local databases, original PDFs, dependencies and build output. Follow the repository's review and branch protections. Use a normal PR or verified fast-forward as appropriate. Record the landed commits.

## ABRID repository

- [ ] Review the roadmap, research, answer changes, frozen evaluation reports and Alwayzz prototype against [STATUS.md](../STATUS.md). Confirm the French dataset digest and retain its original outcomes.
- [ ] Run the [processor and RAG suites and both index audits](../STATUS.md#verification--2027-01-01), the [French CLI and retrieval checks](../08-Experiments/Retrieval/French-Citizen-Evaluation.md), and `npm ci` then `npm run build` in [Alwayzz](../08-Experiments/Web/README.md). Check that required links and Graphify entries resolve.
- [ ] Run a local integration smoke test with the reviewed nested checkout. Confirm that a dated SMS answer cites official sources, a freshness probe refuses, and the legal endpoint remains offline with provider keys simulated.

## Nested landing-page repository

- [ ] Review `main...work/french-legal-ux` within `08-Experiments/Web/landing-page`. The scoped checkpoint `c991b2a` contains only `pages/legal.html` and `scripts/legal.js`. Keep the separate worktree reorganizations out of this landing.
- [ ] Validate `/legal.html` through the local ABRID server with the reviewed nested sources. Recheck citations, date display, keyboard interaction, request minimization, and 320/390 px reflow. Record manual accessibility findings in [Answer UX](Answer-UX.md).
- [ ] Coordinate both landing SHAs and confirm that the integrated local demo starts from them. Keep deployment and paid provider use under separate authorization.

The local ancestry check on 2027-01-01 returned 0/14 for ABRID at the start of this follow-up and 0/1 for the nested branch. Both default tips were ancestors of their feature branch. The nested worktree still contains pre-existing edits. Verify remote state and approvals before landing.
