---
title: "ABRID Decision Log"
type: decision-log
status: active
phase: 0
claimed_by: "ABRID maintainers"
updated: 2027-01-01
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

**Status:** Accepted. Detailed initial scope is recorded in D-008.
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

## D-007 — Local retrieval experiment

**Status:** Implemented for this experiment. Production decision open.

**Date:** 2026-12-29

**Context:** The first experiment requires reproducible, local article lookup across Arabic and French, explicit edition and status filtering, and page-level citations.

**Decision:** Use SQLite FTS5 with SQLite-stored float32 embeddings from the pinned multilingual MiniLM ONNX model. Apply metadata filters before scoring, use exact dot products for the reviewed sample, and combine keyword and semantic ranks. Provide keyword-only mode and keep the current-law scope empty until an edition has status evidence.

**Revision:** Compare normalized cosine similarity to a 0.35 cutoff for the pinned model and reviewed corpus. Hybrid keyword ranking only promotes passages that pass that cutoff. The demo also abstains on recognized requests for an individual file reference or case status. Re-evaluate the cutoff and coverage as the corpus changes. [Abstention evaluation](02-Research/Data-Protection-Verification.md#retrieval-abstention-check)

**Alternatives and cost:** Qdrant provides vector indexing and payload filtering, with a separate service or local-mode dependency. PostgreSQL with pgvector provides relational constraints, full-text search and vector indexes, with a database service to configure. SQLite fits the 17-passage workload without a service. The model assets use about 267 MB of disk and CPU inference was tested with two model threads. The run required no paid API. Exact scoring scans the filtered sample. Compare indexed alternatives and Arabic, French and Darija relevance on a larger reviewed set before deployment. [SQLite FTS5](https://www.sqlite.org/fts5.html), [Qdrant filtering](https://qdrant.tech/documentation/concepts/filtering/), [pgvector](https://github.com/pgvector/pgvector), [pinned model repository](https://huggingface.co/qdrant/paraphrase-multilingual-MiniLM-L12-v2-onnx-Q/tree/faf4aa4225822f3bc6376869cb1164e8e3feedd0)

**Evidence:** The hybrid experiment retrieved 13 of 14 expected edition articles at five and returned irrelevant results for two of five abstention questions. [Legal corpus and retrieval](05-Documentation/Legal-Corpus.md)

## D-008 — First audience, domain and answer experience

**Status:** Accepted by the maintainer<br>
**Date:** 2026-12-29

**Decision:** Start with Moroccan citizens asking natural-language questions about personal data protection and privacy. Give short, conversational explanations, link substantive legal claims to official Moroccan provisions, and identify uncertainty or abstain when evidence is insufficient. Personal legal advice, court outcome predictions, non-Moroccan law and answers without supporting citations are excluded.

**First workflow:** A citizen asks whether a company can use their phone number for marketing without permission. Start with advertising SMS. Validate retrieval, claim support and abstention through the CLI before designing the conversational interface. Gradually expand to other Moroccan legal fields after verifying evidence and answer quality.

---

## D-009 — Phase 0 baselines and production selection

- Status: Proposed
- Date: 2027-01-01
- Owner: ABRID maintainers
- Proposal: Continue the tested local PDF, SQLite and prepared-reply workflow under D-007. Compare Docling, PostgreSQL and Qdrant on the same provenance-preserving benchmark before choosing a production stack. Review local and hosted generation against answer quality, legal boundaries, privacy and measured cost.
- Evidence: [Requirements and options](03-Architecture/Phase-0-Architecture-Comparison.md), [French evaluation](08-Experiments/Retrieval/French-Citizen-Evaluation.md).
- Consequences: Preserve portable edition metadata and versioned inputs. A storage, model or hosting decision requires explicit maintainer acceptance.

## Open decisions

The following remain unresolved:
1. Authoritative source inventory.
2. Legal document identity and versioning model.
3. Amendment and repeal handling.
4. Extraction and OCR technology.
5. Retrieval and ranking architecture.
6. Database and search infrastructure.
7. Model providers and fallback policy.
8. Hosting and deployment architecture.
9. Authentication and user-data retention.
10. Pricing and monetization.
11. Applicable legal and regulatory obligations.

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
