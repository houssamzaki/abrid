---
title: "Phase 0 requirements and architecture options"
type: architecture
status: proposed
phase: 0
claimed_by: "unclaimed"
updated: 2027-01-01
tags: [abrid, architecture, retrieval, evaluation]
---

# Phase 0 requirements and architecture options

## Requirements

Serve one narrow, reproducible workflow using official evidence and page-level citations. Preserve original bytes, edition identity, article boundaries, independent legal dates and historical comparisons. Support Arabic and French native extraction and a reviewed OCR path. Measure corpus coverage, recall, abstention and claim support separately. The local baseline must operate offline on the available machine. Any shared pilot must additionally enforce access isolation, deletion, bounded processing, backup/restore, cost limits and verified source rights.

## Options against the requirements

| Layer and option | Quality and failure mode | Cost, privacy, maintenance and portability |
|---|---|---|
| PyMuPDF native extraction + targeted Tesseract | Observed on 47 PDFs. Exact source page retained. Scans and corrupt fonts need separate review, and mixed columns require edition-specific layout. | Local and pinned. Manual verification is the main recurring workload. Review PyMuPDF licensing and dependency policy before shipping. [PyMuPDF docs](https://pymupdf.readthedocs.io/en/latest/about.html) |
| Docling with local layout and OCR options | Candidate for reading order and structured PDF/HTML. Compare against manual labels on Arabic/French pages, including articles that continue over pages and gazette boundaries. Untested on ABRID. | Adds dependencies and model assets. Evaluate CPU/disk, extraction determinism, licensing and administrator effort using the same input set. [Docling architecture](https://docling-project.github.io/docling/concepts/architecture/) |
| SQLite FTS5 + local MiniLM ONNX | Existing deterministic index with relational metadata and exact filtered cosine search. Good audit trail at 28 passages. Full vector scan grows with eligible passages. Rank and abstention depend on language, cutoff and corpus. | Single portable database and local weights. No service bill for the current workflow. Coordinate safe reader/index replacement and validate concurrency before broadening the workload. [FTS5](https://www.sqlite.org/fts5.html) |
| PostgreSQL + pgvector + full-text | Relational constraints for events, passage identity and review work. Supports exact and indexed vector search. Approximate search with selective filters can alter recall. Arabic/French text configuration requires benchmark evidence. | One database service for structured records and hybrid retrieval. Add monitoring, upgrades, backups and least-privilege roles. SQL and vector exports support migration. [pgvector](https://github.com/pgvector/pgvector) |
| Qdrant with separately maintained legal registry | Payload filters and indexed vector retrieval are credible at larger volume. Validate keyword behavior and consistency across edits, retractions and partial updates. | A separate replication/backup boundary and operations workload. Track stable payload IDs and reconcile them against the canonical registry. Measure scale and filtered recall against PostgreSQL before adopting. [Qdrant filtering](https://qdrant.tech/documentation/search/filtering/) |
| Local prepared replies | Predictable citation support and abstention, with zero external query disclosure. Observed 0/10 intended answers on the newer French candidate set because routing is narrow. | Low runtime cost, manual maintenance per workflow. Extend via reviewed flows and reevaluate on fresh questions. |
| Local generative model, or hosted generation with provider adapter | Candidate for natural wording and wider intent coverage. Requires structured evidence, citation and claim checks, no execution tools, and bounded fallback. No ABRID quality results for either candidate. | Local models use machine capacity and require version/weight licensing review. Hosted models introduce provider spend, latency, outages and data-transfer assessment. Keep prompts and evidence portable and publish no vendor quality claim before evaluation. |

## Observed baseline · 2027-01-01

One local run over 28 passages used 30 warm repeat lookups of the same French Article 10 query and one first-call measurement per mode. It timed the in-process `search` call with an open connection and used French edition filters with `prospection directe consentement préalable`. Keyword was 0.91 ms warm median and 1.30 ms p95, with a 3.31 ms first lookup. Hybrid was 10.08 ms warm median and 12.60 ms p95, with a 3.29 s first lookup including model load. Database sizes were 131,072 and 184,320 bytes. Model assets were 266,905,833 bytes. These timings apply to the local process, query and machine. [Quality results](../08-Experiments/Retrieval/French-Citizen-Evaluation.md#baseline-results--2027-01-01)

## Data flow and operating decision

Keep approved acquisition and extraction outside the request path. Version inputs and build an audited, read-only index. Use edition and language filters before ranking, and validate passage identity before constructing a cited answer. A future provider would receive only approved text for its reviewed purpose. The [threat model](Security-Threat-Model.md) and [privacy assessment](../02-Research/Privacy-Assessment.md) define security and privacy gates. On missing assets, corruption, provider failure or insufficient evidence, report the affected state or abstain.

Keep D-007 as the local experimental baseline. Before a production database decision, test the same reviewed evidence on 28, 1,000 and 10,000 eligible passages where rights and review allow. Compare filtered recall@1/5, current-law leakage, p95 cold/warm latency, memory, throughput under concurrent traffic, rebuild time, required operational hours and restore time. Evaluate manual transcription time and critical errors before changing extractors. Compare generation only after independent questions, rights and privacy review. Require zero unsupported citations and zero current-law leakage in the verified benchmark. Approve budgets and target thresholds from pilot requirements and measurement.

The proposed decision is recorded in [D-009](../Decisions.md#d-009--phase-0-baselines-and-production-selection). Production selection and hosted spending remain pending.
