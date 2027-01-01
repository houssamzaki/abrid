---
title: "ABRID Phase 0 security threat model"
type: architecture
status: in-progress
phase: 0
claimed_by: "unclaimed"
updated: 2027-01-01
tags: [abrid, security, threat-model, retrieval]
---

# ABRID Phase 0 security threat model

Scope is the local document processor, legal-answer CLI, and loopback FastAPI demos. Protect official source integrity, reviewed passage provenance, questions and uploads, credentials, provider budget and availability. Threat actors include hostile web origins, malicious or compromised content publishers, untrusted document submitters, provider or supply-chain failures, and local users or operators with excessive access.

## Trust boundaries and controls

| Boundary | Threat and observed controls | Owner role and validation |
|---|---|---|
| Official source → acquisition | Publisher/redirect substitution, partial imports and changed PDFs. HTTPS allowlist, pinned SHA-256, page counts and immutable receipts protect approved inputs. Batch changes get new provenance. | Corpus maintainer. Verify all redirects and manifest paths, review changes against BO and test restoration from authentic pins. |
| File → PDF/OCR/parser | Untrusted PDFs can consume memory or CPU, corrupt text layout or yield misleading metadata. Local acquisition has a 100 MB cap. The web upload caps bytes, pages and chunk count. OCR remains quarantined. | Engineering maintainer. Before remote access, isolate extraction with bounded runtime/resources, review supported parser versions, and test failures on synthetic fixtures. |
| Extracted text → reviewed index | Candidate poisoning, mixed versions, malformed path and accidental promotion of unknown law. The audit checks hashes, page spans, text membership and approved IDs. SQLite query values are parameterized and the legal answer opens read-only. | Corpus maintainer. Sign off each reviewed edition, keep current-law approval explicit and replay candidate and index audits when a snapshot changes. |
| Browser → local FastAPI | Hostile origins and shared machine access. Loopback binding and TrustedHost restrict the expected surface. The upload demo has a shared database and no per-user authorization. | Service maintainer. Keep the prototype single-user and loopback. Before deployment, require authenticated ownership, request limits, explicit origin policy, and role separation for ingestion and reads. |
| Legal question → answer worker | Prior provider routing could disclose question/history or override an unsupported answer. The API now uses the reviewed local CLI for every outcome and passes the question through standard input. | Service maintainer. Regression-test cited and refused responses with provider keys configured. Confirm zero network calls and no raw question in the spawned process arguments. |
| Upload evidence → document-chat model | Prompt injection or fabricated support can alter an answer. Retrieved passages are passed as untrusted data. The model receives no execution tools. Citation validation checks returned IDs against supplied passages. IDs alone cannot establish that claims are supported. | Service maintainer. Keep untrusted inputs isolated from instructions, validate claim support and provider output, and use reviewed synthetic data before exposing the feature. [OWASP prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) |
| Service → provider | Credentials can leak through URL logging, and outbound payloads contain questions or uploaded excerpts. Gemini now uses a request header for the API key. Access to document chat remains bound to configured server credentials. | Service maintainer. Limit and rotate provider-scoped credentials, keep body/header capture off, confirm recipient and contractual review, and monitor spend with content-free metrics. [Gemini authentication](https://ai.google.dev/api#authentication) |
| Index/database → storage, backup and restore | Lost or disclosed files and rollback to stale content. Legal indexes can be rebuilt from verified inputs. The shared upload database contains raw text and vectors. | Operations maintainer. Restrict local ACLs and backups, test restoration of the pinned legal index and verified status, and validate deletion of upload data across backups before pilot. |
| Server, providers and browser → operational records | URLs can include filenames, and errors or traces can expose sensitive content. A browser session retains visible chat until reset or navigation. | Operations maintainer. Log route template, status, request ID and duration only. Define log expiration and restricted access. Review for body, filename, key and prompt capture. |

## Validation and incidents

1. Verify every processor and demo test plus both corpus/index modes before landing a change. Check valid parent paths, read-only indexes, failed upload replacement, missing evidence and configured-provider isolation.
2. Before expanding beyond loopback, validate access isolation, parsing limits, tool-free generation, citation claim support, redaction, retention and backup restore under production-like settings.
3. On a suspected integrity or privacy incident, the maintainer pauses the affected feature or index, preserves minimal restricted evidence, rotates affected credentials where relevant, and restores only a verified snapshot. Record timing, affected data, user impact and the evidence needed for legal/notification review. The maintainer assigns a responder before pilot.

## Local verification · 2027-01-01

The processor suite passed 23 tests, the RAG demo suite passed four and both indexes passed audit against snapshot `ad421433296c20c9`. Two local API smoke cases invoked the real CLI with provider keys simulated and observed zero outbound HTTP calls. They covered a cited 2009 answer and a current-law refusal. The demo's mocked Gemini upload and answer tests verify header authentication. Live provider calls, production access controls, dependency vulnerability review and recovery exercises remain open. [Commands](../STATUS.md#verification--2027-01-01)
