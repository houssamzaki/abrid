---
title: "Deployment, observability and cost specification"
type: architecture
status: proposed
phase: 1
claimed_by: "unclaimed"
updated: 2027-01-01
tags: [abrid, operations, deployment, observability]
---

# Deployment, observability and cost specification

## Environments and promotion

| Environment | Controls | Release evidence |
|---|---|---|
| Local development | Loopback demos, pinned corpus and model assets, synthetic uploads and fixtures, no shared data store. | Run processor and RAG tests, both audit modes and interface checks. |
| Staging | Private endpoint, separate credentials/data, signed-off sample corpus and dedicated resettable database. Keep ingestion separate from interactive serving. | Test authenticated ownership, load limits, error states, approved provider settings, rollback, source refresh, retention and restore. |
| Private pilot | Name owners for service, corpus, privacy and support. Version the runtime, reviewed corpus and dataset, set explicit quotas and launch with an approved source set and retention schedule. | Require current acceptance reviews, independent evaluation, monitored availability, incident playbook and a tested rollback. |
| Production | Review domain and hosting decision, regional transfers, account roles, audit controls, deployment authorizations, subscriptions and user rights. | Re-run the quality and security gates on each release. Hold deployment or paid usage until explicitly approved. |

Build an immutable reviewed corpus off the request path. Capture source receipts, exact version, question set hashes and test results in the release record. Promote the index as one coherent version. Retain the last approved build and verify its applicability before rollback. Ingestion and model files remain inaccessible to ordinary app requests.

## Signals and response

| Signal | What to measure | Owner and action |
|---|---|---|
| Availability and latency | Eligible requests, response status, p50/p95 cold and warm, freshness of last audited index. Keep synthetic health checks separate from real traffic. | Service maintainer. Roll back on a sustained error or latency rise, after checking rollout and provider health. |
| Answer quality | Independently scored exact-passage retrieval, claim support, citation resolution, current-law leakage, and expected abstention by language and topic. | Corpus maintainer. Stop affected scope on invalid citations or current-law leakage and re-run benchmark after repair. |
| Ingestion and source freshness | Sources checked, failed fetches, changed hashes, new editions, unknown applicability counts and time since last review. | Corpus maintainer. Keep old receipts, verify changed documents and close affected current-law answers on unresolved status. |
| Privacy and security | Detect spikes in rejected requests and scope mismatches. Log only route template, status, request ID, timing, release, and coarse cost counters. | Service maintainer. Restrict access, redact evidence, rotate compromised credentials and coordinate with the privacy reviewer before disclosure. |
| Cost | Input/output tokens, paid attempts, retries, infrastructure and storage, support time, audited successful answers and active users. | Product maintainer. Compare costs against the approved cap before enabling more routes or increasing quotas. |

Proposed pilot thresholds are 95% of eligible requests below 2 s in the local retrieval path, zero known fabricated citations, and zero current-law leakage. Set availability, alert windows and user-level cost limits from staging observations. Document service impact, owner, version, timestamps and correction before reopening a paused scope. A local timing run is not an end-to-end service-level estimate.

## Backup, recovery and deletion

Keep receipts, reviewed lists, source evidence and environment locks versioned. Preserve permitted originals separately from operational data. A legal index can be rebuilt from the audited snapshot. Use a consistent SQLite backup or a database-native backup if production storage changes. Validate restores on a clean environment, including audit, query behavior, permissions and corpus status. Proposed pilot objectives are recovery within one business day and no loss of an approved corpus snapshot. Establish a separate RPO for any owned account or transaction data and rehearse it before collecting those records. [SQLite backup API](https://www.sqlite.org/backup.html) · [PostgreSQL backup documentation](https://www.postgresql.org/docs/current/backup.html)

Proposed default is request-lifetime raw legal queries, aggregate telemetry only and no persistent legal chat history. Define exact retention for uploads, backups, feedback, logs and rights requests with the privacy reviewer. Verify expiration, access-controlled deletion and deletion replay after restore. See the [privacy assessment](../02-Research/Privacy-Assessment.md#proposed-controls-and-ownership).

On 2027-01-01, a local drill used `sqlite3.Connection.backup()` with a read-only source and a temporary destination for each of the two approved indexes, then applied `verify.audit()` against snapshot `ad421433296c20c9`. Both restored copies passed (47 PDFs, 5,355 pages and 28 reviewed passages each). Backup plus audit took about 0.85 s for keyword and 1.14 s for hybrid on this machine. Shared hosting, backup permissions, disaster recovery and data deletion still need staging verification.

## Planning costs · 2027-01-01

Model cost per period is input tokens × input rate plus output tokens × output rate, with units reconciled, plus any tools, retries and embedding fees. Add compute, storage, network, tax, payment fees and review/support labor separately. Divide by successful evidence-grounded answers and by active users when measuring unit economics. Count failed/abstained calls in spend.

The current local legal workflow has zero model API cost. For planning, Google lists Gemini 3.5 Flash-Lite standard text at USD 0.30 per million input tokens and USD 2.50 per million output tokens. AWS's illustrative Linux bundles list USD 12/month at 2 GB and USD 24/month at 4 GB. The estimates use reference prices while provider selection and capacity testing remain open. [Gemini pricing](https://aistudio.google.com/docs/pricing#gemini-3.5-flash-lite) · [Lightsail bundles](https://aws.amazon.com/lightsail/pricing/)

| Monthly assumption | Compute example | Generation example | Partial monthly subtotal |
|---|---:|---:|---:|
| 10,000 local prepared answers | USD 12 | USD 0 | USD 12 |
| 10,000 hosted calls, 1,500 input and 400 output tokens each | USD 12 | USD 14.50 | USD 26.50 |
| 50,000 hosted calls, 3,500 input and 1,000 output tokens each | USD 24 | USD 177.50 | USD 201.50 |

Subtotal excludes the separate budget categories above. Measure actual stage demand, corpus and review workload before accepting a cost or architecture proposal.
