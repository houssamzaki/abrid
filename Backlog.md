---
title: "ABRID Backlog"
type: backlog
status: active
phase: 0
claimed_by: "ABRID maintainers"
updated: 2027-01-01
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
- Status: in-review
- Owner: Houssam Zaki
- Phase: 0
- Related decisions: [D-006](Decisions.md#d-006--agentsmd-is-the-canonical-agent-policy)
- Related research: [Governance and instruction audit](05-Documentation/Governance-and-Client-Loading.md)
- Review needed: Maintainer acceptance and landing of the approved five-file baseline on `main`.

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
- Status: in-review
- Owner: unclaimed
- Phase: 0
- Dependency: ABR-001
- Related decisions: [D-006](Decisions.md#d-006--agentsmd-is-the-canonical-agent-policy)
- Related research: [Client loading matrix](05-Documentation/Governance-and-Client-Loading.md#client-matrix--2027-01-01)
- Review needed: Fresh authenticated-session and delegation checks for Codex CLI, Claude Code and OpenCode.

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
- Status: done
- Owner: unclaimed
- Phase: 0
- Dependency: ABR-001
- Related decisions: [D-005](Decisions.md#d-005--roadmap-technology-choices-remain-proposals)
- Related research: [Reconciled roadmap checkpoint](01-Roadmap/ABRID_Product_and_Engineering_Roadmap.md#execution-checkpoint--2027-01-01)
- Completed: 2027-01-01. The execution review checked Phases 0–8 against [verified status](STATUS.md#verification--2027-01-01) and D-001 through D-008. Formal adoption of the governance baseline remains tracked in ABR-001.

Acceptance criteria:

- Read the full roadmap.
- Reconcile phases and milestones.
- Separate proposals from accepted decisions.
- Update STATUS.md with verified progress only.

## ABR-004 — Define first target user and workflow

- Priority: P0
- Status: done
- Owner: unclaimed
- Phase: 0
- Dependency: ABR-003
- Related decisions: [D-008](Decisions.md#d-008--first-audience-domain-and-answer-experience)
- Related research: [Data-protection verification](02-Research/Data-Protection-Verification.md)
- Completed: 2026-12-29. The maintainer confirmed the audience, domain and answer experience. The workflow begins with a citizen asking about marketing use of their phone number, reading a short answer and checking its official sources. The likely workaround of searching regulator sites or the gazette and interpreting provisions manually still needs citizen validation.

Acceptance criteria:

- Identify a specific initial user segment.
- Define one high-value problem.
- Describe the current user workaround.
- Define the first end-to-end journey.
- Identify out-of-scope use cases.
- Validate assumptions or explicitly label them unvalidated.

## ABR-005 — Inventory authoritative Moroccan legal sources

- Priority: P0
- Status: in-review
- Owner: unclaimed
- Phase: 0
- Related decisions: [D-003](Decisions.md#d-003--initial-product-direction)
- Related research: [Official-source inventory](02-Research/Official-Source-Inventory.md), [Article 10 applicability matrix](02-Research/Article-10-Applicability.md)
- Checkpoint: 15 access points and 47 pinned editions audited. Source-reuse permissions and provision-level conflicts remain open.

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
- Status: in-review
- Owner: unclaimed
- Phase: 0
- Dependency: ABR-005
- Related decisions: [D-003](Decisions.md#d-003--initial-product-direction)
- Related research: [Provenance and lifecycle specification](03-Architecture/Legal-Document-Lifecycle.md), [Article 10 review packet](02-Research/Article-10-Applicability.md#qualified-review-packet)
- Checkpoint: [Five decree pages](02-Research/Data-Protection-Verification.md#french-decree-ocr) have checked order and crop bounds. The scan still needs verified transcription and OCR-to-index provenance before admission.

Acceptance criteria:

- Define instrument identity fields.
- Distinguish publication and effective dates.
- Represent amendments, repeal, and consolidated versions.
- Define article and section identifiers.
- Preserve page-level provenance where possible.
- Record unresolved legal questions for qualified review.

## ABR-007 — Assess privacy and data governance

- Priority: P0
- Status: in-review
- Owner: unclaimed
- Phase: 0
- Dependency: ABR-004
- Related decisions: Pending
- Related research: [Privacy assessment](02-Research/Privacy-Assessment.md)
- Review needed: Legal basis, CNDP filing and transfer requirements, provider terms and retention/rights workflow. The general RAG server's legal routing is covered by ABR-014.

Acceptance criteria:

- Identify personal-data categories and processing purposes.
- Map personal-data flows across the proposed product.
- Identify data minimization requirements.
- Assess retention, deletion, and access-control requirements.
- Identify privacy risks affecting users and data subjects.
- Record questions requiring qualified privacy or legal review.
- Assign an owner and next action to each issue.

## ABR-014 — Establish the security threat model

- Priority: P0
- Status: in-review
- Owner: unclaimed
- Phase: 0
- Related decisions: Pending
- Related research: [Security threat model](03-Architecture/Security-Threat-Model.md)
- Checkpoint: Verified local-only legal routing, stdin question passing and Gemini header authentication. Maintainer review and pre-pilot isolation, logging and recovery checks remain open.

Acceptance criteria:

- Identify system assets and trust boundaries.
- Identify likely threat actors and attack surfaces.
- Assess prompt injection and malicious retrieved content.
- Assess authentication, authorization, and secrets management risks.
- Assess ingestion, extraction, storage, and retrieval security risks.
- Identify logging, monitoring, backup, and incident-response requirements.
- Define security validation priorities.
- Assign an owner and next action to each issue.

## ABR-015 — Assess legal obligations and source rights

- Priority: P0
- Status: in-review
- Owner: unclaimed
- Phase: 0
- Dependency: ABR-005
- Related decisions: [D-003](Decisions.md#d-003--initial-product-direction), [D-004](Decisions.md#d-004--information-not-legal-representation)
- Related research: [Legal obligations and publisher rights register](02-Research/Legal-Obligations-and-Source-Rights.md)
- Review needed: Counsel approval of legal-information positioning, commercial terms, official-text versus compilation rights, and source-by-source reuse clearance.

Acceptance criteria:

- Identify relevant Moroccan legal and regulatory obligations.
- Assess source licensing and reproduction permissions.
- Record terms of use and reuse restrictions for official sources.
- Identify copyright and database-right questions where applicable.
- Assess obligations related to generated legal information.
- Identify questions requiring qualified Moroccan legal review.
- Assign an owner and next action to each issue.

---

# P1 — First vertical slice

## ABR-008 — Specify the first vertical slice

- Priority: P1
- Status: in-review
- Owner: unclaimed
- Phase: 0
- Dependencies: ABR-004, ABR-005, ABR-006, ABR-007, ABR-014, ABR-015
- Related decisions: [D-003](Decisions.md#d-003--initial-product-direction), [D-005](Decisions.md#d-005--roadmap-technology-choices-remain-proposals)
- Related research: [Applicability and qualified review](02-Research/Article-10-Applicability.md), [vertical-slice specification](03-Architecture/SMS-Vertical-Slice.md)
- Local checkpoint: The English and French SMS workflow passed 20 unit tests and 22 CLI question cases. Review Article 10's applicability and the treatment of the SMS exception before a wider rollout. [Implementation and checks](05-Documentation/Legal-Corpus.md#grounded-cli-answer-for-advertising-sms)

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
- Status: in-review
- Owner: unclaimed
- Phase: 0
- Dependencies: ABR-004, ABR-005, ABR-006
- Related decisions: [D-003](Decisions.md#d-003--initial-product-direction), [D-005](Decisions.md#d-005--roadmap-technology-choices-remain-proposals)
- Related research: [Answer and retrieval evaluation](05-Documentation/Legal-Corpus.md#grounded-cli-answer-for-advertising-sms)
- [Synthetic regression checks](05-Documentation/Legal-Corpus.md#sms-boundary-checks) cover 15 refusal cases. Keep these out of the independent evaluation set.
- [French demo checks](05-Documentation/Legal-Corpus.md#french-sms-demo) cover nine additional consent phrasings and four public refusal examples. Exclude these from future independent scoring.
- [French candidate benchmark](08-Experiments/Retrieval/French-Citizen-Evaluation.md) ran 20 new, held-out questions. Keyword retrieved 9/10 expected passages at five, hybrid retrieved 8/10, and the CLI answered 0/10 expected grounded cases. Both CLI runs correctly abstained on all ten negatives. Independent collection and labelling remain open. Arabic and Darija answer evaluation is deferred for this demo.
- [Intent routing follow-up](08-Experiments/Retrieval/French-Citizen-Evaluation.md#intent-routing-follow-up--2027-01-01) reached 7/10 grounded answers, 10/10 correct refusals and 4/4 explicit freshness refusals on both indexes. Obtain independently collected and labelled prior-customer and mixed-channel questions before extending coverage again.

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
- Status: in-review
- Owner: unclaimed
- Phase: 0
- Dependencies: ABR-008, ABR-009
- Related decisions: [D-005](Decisions.md#d-005--roadmap-technology-choices-remain-proposals), [D-009](Decisions.md#d-009--phase-0-baselines-and-production-selection)
- Related research: [Requirements-first architecture comparison](03-Architecture/Phase-0-Architecture-Comparison.md)
- Review needed: Benchmarked alternatives at approved scale and maintainer acceptance before production selection.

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
- Status: in-review
- Owner: unclaimed
- Phase: 1
- Dependencies: ABR-004, ABR-008
- Related decisions: Pending
- Related research: [Answer UX specification and browser verification](05-Documentation/Answer-UX.md)
- Checkpoint: Nested `c991b2a`, 320/390/1440-pixel Edge checks and four passing demo tests. Manual screen-reader review and maintainer acceptance remain open.

Acceptance criteria:

- Define citation presentation.
- Display source and version information.
- Distinguish source text from generated explanation.
- Present uncertainty clearly.
- Consider accessibility and mobile usage.

## ABR-012 — Define deployment and observability

- Priority: P2
- Status: in-review
- Owner: unclaimed
- Phase: 1
- Dependency: ABR-010
- Related decisions: [D-005](Decisions.md#d-005--roadmap-technology-choices-remain-proposals)
- Related research: [Deployment, observability and cost specification](03-Architecture/Deployment-and-Observability.md)
- Checkpoint: Both local SQLite backups restored and passed the corpus audit. Staging load, recovery, retention and cost-limit validation remain open.

Acceptance criteria:

- Define environments and deployment controls.
- Define backups and recovery.
- Define monitoring and incident response.
- Define cost measurement.
- Define retention and deletion behavior.

## ABR-013 — Validate business assumptions

- Priority: P2
- Status: in-review
- Owner: unclaimed
- Phase: 1
- Dependencies: ABR-004, ABR-011
- Related decisions: [D-003](Decisions.md#d-003--initial-product-direction)
- Related research: [Business validation framework](02-Research/Business-Assumptions-Validation.md)
- Review needed: Approve the research protocol and collect actual citizen, pricing and operating cost evidence.

Acceptance criteria:

- Validate willingness to pay.
- Estimate realistic operating costs.
- Test pricing assumptions with target users.
- Document evidence and uncertainty.

---

## Corpus experiment progress · 2026-12-29

- **ABR-005.** Official source inventory and 47 verified PDF downloads are available. Publisher reuse review and additional sources remain open.
- **ABR-006.** The registry preserves byte identity, consolidation metadata and edition evidence. Verify current legal status and amendment timelines by instrument.
- **ABR-008.** The processor, local article index, citation fields, OCR sampling and abstention evaluation ran successfully. Validate a selected user workflow and its release criteria.
- **ABR-009.** The 20-case evaluation has recorded evidence and per-case results. Review the small case set and add independent labels before acceptance.
- **ABR-010.** The experiment comparison and local choice are recorded in [D-007](Decisions.md#d-007--local-retrieval-experiment). Production search architecture remains open.

[Legal corpus and retrieval](05-Documentation/Legal-Corpus.md) links the artifacts and follow-up checks.

Data-protection follow-up for ABR-005, ABR-006 and ABR-009 records historical dates, the French decree’s OCR boundary, and seven supplemental cases. Articles 19 and 67 passed full-page review and are indexed for edition lookup. Amendment and applicability review remains open. [Data-protection verification](02-Research/Data-Protection-Verification.md)

The roadmap checkpoint records verified corpus and retrieval progress, the confirmed ABR-004 product decision, and the tested ABR-008 CLI slice. The earlier local search website was retired. [Roadmap checkpoint](01-Roadmap/ABRID_Product_and_Engineering_Roadmap.md#execution-checkpoint--2027-01-01)

# Backlog maintenance

- Add concrete tasks with measurable acceptance criteria.
- Assign one owner per task.
- Keep unassigned tasks marked unclaimed.
- Split unrelated work into separate tasks.
- Link relevant research and decisions.
- Preserve completed task IDs and evidence.
- Reprioritize when new evidence changes dependencies or risk.
