---
title: "ABRID Decision Log"
type: decision-log
status: active
phase: 0
claimed_by: "ABRID maintainers"
updated: 2026-12-22
tags: [abrid, decisions, architecture, governance]
---

# ABRID — Decision Log

## Purpose

This document records durable decisions affecting ABRID's product, architecture, research, security, operations, and governance.

A decision must explain what was decided, why, what alternatives were considered, and what consequences follow.

Do not use this document as a task list.

## Decision statuses

- Proposed: under consideration.
- Accepted: approved and currently applicable.
- Superseded: replaced by another decision.
- Rejected: considered but not selected.

---

## D-001 — Independent Git repository

**Status:** Accepted
**Date:** 2026-12-22

**Context:** ABRID is stored inside the SecondBrain directory, which is itself a separate Git repository.

**Decision:** ABRID maintains an independent Git repository at:

`C:\Users\Houssam\SecondBrain\Projects\Abrid`

Remote:

`https://github.com/houssamzaki/abrid.git`

**Rationale:** Separate history, project ownership, and release lifecycle.

**Consequences:**

- Git operations must target the ABRID repository.
- The parent SecondBrain repository must not absorb ABRID's files.
- Verify repository separation after structural or Git changes.

**Evidence:** Initial commit `83cb8f1` successfully pushed to `origin/main` on 2026-12-22.

---

## D-002 — Project name

**Status:** Accepted
**Date:** 2026-12-22

**Decision:** Use ABRID as the project name.

**Consequences:** Use ABRID consistently in repository documentation. This does not establish trademark availability or final visual branding.

---

## D-003 — Initial product direction

**Status:** Accepted as current direction; detailed scope remains open
**Date:** 2026-12-22

**Decision:** Begin with Morocco-first legal information and knowledge retrieval.

**Rationale:** A defined jurisdiction makes source verification, document versioning, and evaluation more manageable.

**Consequences:** The first legal domain, user segment, and workflow still require validation. Do not claim comprehensive coverage.

---

## D-004 — Information, not legal representation

**Status:** Accepted
**Date:** 2026-12-22

**Decision:** ABRID must distinguish sourced legal information and explanations from personalized legal advice, legal determinations, and representation.

**Consequences:** Product language and generated answers must not imply that ABRID replaces qualified legal professionals.

---

## D-005 — Roadmap technology choices remain proposals

**Status:** Accepted
**Date:** 2026-12-22

**Decision:** Technologies mentioned in the roadmap are not binding until requirements-based evaluation and an explicit decision.

**Consequences:** Compare alternatives and record material choices here, including rationale, costs, risks, and evidence.

---

## D-006 — AGENTS.md is the canonical agent policy

**Status:** Accepted
**Date:** 2026-12-22

**Decision:** AGENTS.md is the repository-wide source of truth for AI agent instructions.

**Consequences:** Every intended client must have its own instruction-loading behavior verified. Subagents must receive the same policy.

---

## Open decisions

The following remain unresolved:

1. Initial target user and workflow.
2. Initial legal domain.
3. Authoritative source inventory.
4. Legal document identity and versioning model.
5. Amendment and repeal handling.
6. Extraction and OCR technology.
7. Retrieval and ranking architecture.
8. Database and search infrastructure.
9. Model providers and fallback policy.
10. Hosting and deployment architecture.
11. Authentication and user-data retention.
12. Pricing and monetization.
13. Applicable legal and regulatory obligations.

## New decision template

### D-XXX — Decision title

- Status:
- Date:
- Owner:
- Context:
- Decision:
- Rationale:
- Alternatives:
- Evidence:
- Consequences:
- Supersedes:
