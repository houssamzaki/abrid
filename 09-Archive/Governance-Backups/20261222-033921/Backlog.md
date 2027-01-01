---
title: "ABRID Backlog"
type: backlog
status: active
phase: 0
claimed_by: "ABRID maintainers"
updated: 2026-12-22
tags: [abrid, backlog, planning]
---

# ABRID — Backlog

## Priority definitions

- P0: Foundation blocker.
- P1: Required for the first useful vertical slice.
- P2: Important follow-up work.
- P3: Later or optional work.

## Status definitions

- not-started
- in-progress
- blocked
- in-review
- done

Every task needs an owner or must remain explicitly unclaimed.

---

# P0 — Foundation

## ABR-001 — Review and adopt governance baseline

- Priority: P0
- Status: in-progress
- Owner: Houssam Zaki
- Phase: 0

Deliverables:
- AGENTS.md
- STATUS.md
- Decisions.md
- Conventions.md
- Backlog.md

Acceptance criteria:

- Review all five files against the roadmap.
- Confirm no invented implementation claims.
- Confirm frontmatter and naming conventions.
- Commit the approved baseline to ABRID main.

## ABR-002 — Verify AI client instruction loading

- Priority: P0
- Status: not-started
- Owner: unclaimed
- Phase: 0
- Dependency: ABR-001

Acceptance criteria:

- Identify the intended AI coding clients.
- Check official instruction-discovery behavior for installed versions.
- Configure each client's native project instruction mechanism.
- Ensure delegated agents receive the canonical policy.
- Test actual loading with a harmless task.
- Record verified, unverified, or unsupported status for each client.

Do not assume every client automatically reads AGENTS.md.

## ABR-003 — Reconcile roadmap and project status

- Priority: P0
- Status: not-started
- Owner: unclaimed
- Phase: 0
- Dependency: ABR-001

Acceptance criteria:

- Read the full roadmap.
- Reconcile phases and milestones.
- Separate proposals from accepted decisions.
- Update STATUS.md with verified progress only.

## ABR-004 — Define first target user and workflow

- Priority: P0
- Status: not-started
- Owner: unclaimed
- Phase: 0
- Dependency: ABR-003

Acceptance criteria:

- Identify a specific initial user segment.
- Define one high-value problem.
- Describe the current user workaround.
- Define the first end-to-end journey.
- Identify out-of-scope use cases.
- Validate assumptions or explicitly label them unvalidated.

## ABR-005 — Inventory authoritative Moroccan legal sources

- Priority: P0
- Status: not-started
- Owner: unclaimed
- Phase: 0
- Dependency: ABR-004

Acceptance criteria:

- Identify relevant official institutions and sources.
- Record canonical access points.
- Record formats and update behavior.
- Define document authenticity checks.
- Identify access, licensing, and reuse constraints.
- Record gaps and conflicts.
- Avoid claims of comprehensive coverage.

## ABR-006 — Define legal document provenance and lifecycle

- Priority: P0
- Status: not-started
- Owner: unclaimed
- Phase: 0
- Dependency: ABR-005

Acceptance criteria:

- Define instrument identity fields.
- Distinguish publication and effective dates.
- Represent amendments, repeal, and consolidated versions.
- Define article and section identifiers.
- Preserve page-level provenance where possible.
- Record unresolved legal questions for qualified review.

## ABR-007 — Create privacy, security, and legal review register

- Priority: P0
- Status: not-started
- Owner: unclaimed
- Phase: 0
- Dependencies: ABR-004, ABR-005

Acceptance criteria:

- Identify personal-data flows.
- Identify source licensing and reuse questions.
- Identify prompt-injection risks.
- Identify security and retention risks.
- Identify Moroccan legal and regulatory questions requiring qualified review.
- Assign an owner and next action to each issue.

---

# P1 — First vertical slice

## ABR-008 — Specify the first vertical slice

- Priority: P1
- Status: not-started
- Owner: unclaimed
- Phase: 0
- Dependencies: ABR-005, ABR-006

Acceptance criteria:

- Select one authoritative legal document.
- Specify extraction and segmentation.
- Specify metadata and document versioning.
- Specify indexing and retrieval.
- Define citation behavior.
- Define failure behavior when evidence is insufficient.
- Establish measurable acceptance tests.

## ABR-009 — Build the initial evaluation set

- Priority: P1
- Status: not-started
- Owner: unclaimed
- Phase: 0
- Dependencies: ABR-004, ABR-005, ABR-006

Acceptance criteria:

- Create representative user questions.
- Include retrieval and source-discovery cases.
- Include ambiguous and insufficient-evidence cases.
- Include version-awareness cases.
- Include Arabic and French cases where relevant.
- Record expected source passages.
- Define evaluation metrics before implementation claims.

## ABR-010 — Compare architecture options

- Priority: P1
- Status: not-started
- Owner: unclaimed
- Phase: 0
- Dependencies: ABR-008, ABR-009

Acceptance criteria:

- Define requirements first.
- Compare extraction, storage, search, retrieval, and model options.
- Include cost, quality, privacy, maintenance, and portability.
- Record alternatives and evidence.
- Accept material choices through Decisions.md.

---

# P2 — Product and operations

## ABR-011 — Define answer UX

- Priority: P2
- Status: not-started
- Owner: unclaimed
- Phase: 1
- Dependencies: ABR-004, ABR-008

Acceptance criteria:

- Define citation presentation.
- Display source and version information.
- Distinguish source text from generated explanation.
- Present uncertainty clearly.
- Consider accessibility and mobile usage.

## ABR-012 — Define deployment and observability

- Priority: P2
- Status: not-started
- Owner: unclaimed
- Phase: 1
- Dependency: ABR-010

Acceptance criteria:

- Define environments and deployment controls.
- Define backups and recovery.
- Define monitoring and incident response.
- Define cost measurement.
- Define retention and deletion behavior.

## ABR-013 — Validate business assumptions

- Priority: P2
- Status: not-started
- Owner: unclaimed
- Phase: 1
- Dependencies: ABR-004, ABR-011

Acceptance criteria:

- Validate willingness to pay.
- Estimate realistic operating costs.
- Test pricing assumptions with target users.
- Document evidence and uncertainty.

---

# Backlog maintenance

- Add concrete tasks with measurable acceptance criteria.
- Assign one owner per task.
- Keep unassigned tasks marked unclaimed.
- Split unrelated work into separate tasks.
- Link relevant research and decisions.
- Preserve completed task IDs and evidence.
- Reprioritize when new evidence changes dependencies or risk.
