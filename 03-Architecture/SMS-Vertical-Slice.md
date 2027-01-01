---
title: "Advertising SMS vertical-slice specification"
type: specification
status: proposed
phase: 0
claimed_by: "unclaimed"
updated: 2027-01-01
tags: [abrid, retrieval, citations, data-protection]
---

# Advertising SMS vertical-slice specification

## Scope and source

Answer a Moroccan citizen's general question about permission to use their phone number for advertising SMS. The primary instrument is Law 09-08, Article 10, in the pinned CNDP reproduction of the 2009 French gazette edition, PDF pp. 9–10. The checked Arabic edition supports source review. The CNDP direct marketing guide, PDF pp. 1–2, supplies separately attributed interpretation about SMS and opt-out. The [applicability review](../02-Research/Article-10-Applicability.md) governs the current-law gate.

## Data flow

1. Acquire from registered official HTTPS endpoints. Save immutable PDF receipts and verify bytes against the recorded SHA-256 before extraction. Preserve the publisher, authority, retrieval time, jurisdiction, title, legal identifier, language, BO issue and publication date.
2. Extract native text by 1-based PDF page. Segment contiguous article text and retain start/end pages and original wording. Quarantine image-only or ambiguous boundaries. OCR requires edition-specific visual comparison before admission.
3. Identify the instrument by jurisdiction, type and official number. Identify the PDF edition by document SHA-256 and its passage by the hash of document ID, page span, article and extracted text. A checked transcription retains raw extraction separately. Record enactment, publication, commencement, amendment, repeal, consolidation and retrieval as distinct fields or sourced events. Missing legal dates stay unknown.
4. Build SQLite FTS5 over explicitly reviewed passages. The local hybrid experiment runs the pinned multilingual MiniLM ONNX model, applies edition and language filters first, admits cosine scores at or above 0.35, then combines semantic and keyword ranks for eligible passages. Keyword remains available offline without the model. D-007 records the experiment. Compare infrastructure before selecting a production design.
5. The CLI checks advertising purpose, channel and supported intent after applying refusal boundaries. Consent, opposition, prior sale and source lookup use the fixed French retrieval query in the pinned edition. The CLI verifies the passage identity before presenting the relevant explanation and official page links. The path runs offline with keyword search on either index.

## Answer and citation contract

Every claim about the law names the instrument, article, edition date, PDF page span and official page link. The guidance is labelled CNDP and cited by page. Distinguish the statutory email exception from CNDP's SMS interpretation. Identify the answer as general information from the 2009 source and make current applicability uncertainty visible. Any displayed verbatim excerpt must match the reviewed source and be visually distinct from explanation.

If the passage is missing, changed, conflicted or outside the reviewed scope, return a clear abstention with zero citations. Explicit freshness probes abstain while applicability remains unverified. Personal case advice, judicial predictions, foreign law, unsupported channels and facts requiring a separate source are outside the answer scope. An unreadable index produces an error rather than case-specific guidance.

## Acceptance checks

| Check | Acceptance |
|---|---|
| Corpus audit | Both index modes pass the offline integrity audit with source hashes and all admitted passages accounted for. Art. 10 resolves to the pinned French edition and PDF pp. 9–10. |
| Retrieval | Measure exact passage recall at 1, 3 and 5, abstention and current-law leakage by index mode. Require exact Article 10 coverage at five on every in-scope fixture that explicitly requests the edition and zero results for verified-current probes until the gate is approved. Record lexical and hybrid results independently. |
| Answer | Score supported and abstention cases separately. Every cited answer must have required date, exact official page links and correct attribution. Every expected refusal must have zero citations. Check changed/missing evidence explicitly. Require human claim-support review of supported held-out cases before any quality claim. |
| Generalization | Report answer coverage and error categories on questions produced and labelled independently of the routing rules. Keep published demos and synthetic regression prompts out of this score. |
| Applicability | Passage review can support edition-scoped use. Authorize current-law answers only after version and sectoral sign-off in the applicability review. |

The [reproduction guide](../05-Documentation/Legal-Corpus.md#grounded-cli-answer-for-advertising-sms) records the existing local checks. The [evaluation task](../Backlog.md#abr-009--build-the-initial-evaluation-set) tracks independent questions. The specification requires maintainer review alongside source rights, privacy and security prerequisites.
