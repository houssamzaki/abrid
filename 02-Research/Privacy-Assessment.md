---
title: "Phase 0 privacy and data governance assessment"
type: research
status: in-progress
phase: 0
claimed_by: "unclaimed"
updated: 2027-01-01
tags: [abrid, privacy, data-governance, morocco]
---

# Phase 0 privacy and data governance assessment

The corpus CLI and French loopback demo can support general questions with local public-law evidence. Free text can still contain identifiers, case details or information about other people. The separate upload demo processes documents through model providers and a shared local SQLite store. Its data flow requires review before real personal data is used.

## Observed data flow

| Entry and purpose | Personal-data exposure | Flow, storage and access |
|---|---|---|
| Corpus acquisition and indexing | Official texts and any identifiable people mentioned inside them. | Source URL → pinned original/receipt → derived text and quality records → reviewed SQLite passage index. The UI can link to the official source. Local workspace users can read local artifacts. |
| Direct legal CLI | Question fragments, identifiers, contact details, family/health or litigation context if entered by the user. | Process input → in-memory intent classification and read-only local retrieval → terminal answer. No application question store. A literal command argument can be visible through shell history or process diagnostics. |
| French web legal route | Current question and up to six recent messages from the browser. | Browser memory → local FastAPI → legal CLI stdin → DOM. The [isolation fix](../03-Architecture/Security-Threat-Model.md#local-verification--2027-01-01) removed provider routing. The server accepts legacy history fields and ignores them. The browser holds the displayed conversation until reset or navigation. |
| Upload demo | Filename, document body, pages, file contents about users and third parties, and derived vectors. | Browser → FastAPI → local extraction → Gemini/OpenAI embeddings → shared `rug.sqlite3` containing source name, page, text and vector. For an answer, query embeddings and selected passages go to the configured providers, and cited excerpts return to the browser. |
| Operations and evaluation | Browser settings, IP/connection metadata, filename in upload URL, errors, test cases. | Browser theme is stored locally. Default local server access logs can contain the path and query string. Use aggregate metrics and synthetic evaluation. Git, backups and exports create additional retention surfaces. |

## Primary-source assessment

Sources checked 2027-01-01, jurisdiction Morocco. References to Law 09-08 below are to the reviewed 2009 French edition reproduced by CNDP (BO 5714, 2009-03-05), grade `verified` for edition wording. The project records present applicability separately.

- Define collection purpose, minimize inputs and limit identifiable retention. Review the appropriate legal basis per purpose, including questions, uploads, feedback and telemetry. [Law 09-08, arts. 3–4, PDF pp. 5–6](https://www.cndp.ma/wp-content/uploads/2023/11/Loi-09-08-Fr.pdf#page=5)
- Provide clear collection information and a way to exercise access, rectification and opposition. Assess identity verification for rights requests without requesting identity documents through the chat. [Law 09-08, arts. 5 and 7–9, PDF pp. 6–9](https://www.cndp.ma/wp-content/uploads/2023/11/Loi-09-08-Fr.pdf#page=6) · [CNDP rights guidance, date unverified](https://www.cndp.ma/vos-droits-en-matiere-de-protection-des-donnees-a-caractere-personnel/)
- Review security measures and written provider obligations. Identify controller, processors, subprocessors, countries, retention, provider data-use settings and applicable formalities before transmitting personal data. [Law 09-08, arts. 23–25 and 43–44, PDF pp. 15–16 and 23](https://www.cndp.ma/wp-content/uploads/2023/11/Loi-09-08-Fr.pdf#page=15) · [CNDP notification guidance, date unverified](https://www.cndp.ma/notifier-un-traitement/)

## Proposed controls and ownership

| Issue | Owner role and next action |
|---|---|
| Sensitive question and history disclosure | Engineering maintainer. Keep the tested legal API local regardless of provider keys. Send only the current question from the browser, and keep raw queries out of persistent logs and telemetry. Direct CLI callers can pass the question through standard input. |
| Third-party uploads, sensitive categories and contracts | Maintainer and qualified Moroccan privacy reviewer. Use synthetic files in development. Before external testing with personal data, list recipients, verify processing terms and countries, determine notification or authorization requirements, and approve a user notice. |
| Shared SQLite and deletion | Engineering maintainer. Keep local use single-user. Before multi-user access, enforce ownership at repository and API boundaries and validate removal from text, vectors, caches, snapshots and backup restore workflows. |
| Retention | Product maintainer and reviewer. Proposed baseline is request-lifetime raw legal questions and no persistent history. Set a documented expiration for upload data and access logs before onboarding testers. Distinguish working files from legally necessary records and do not infer retention periods from current prototype defaults. |
| Data-subject rights | Maintainer and qualified reviewer. Determine who handles access, correction, deletion and objection requests. Establish secure verification, provider propagation, deadlines and escalation for children and sensitive data. Separate this workflow from collecting legal questions. |
| Incidents and evidence | Engineering maintainer. Redact filenames, prompts, logs and screenshots. Restrict operational access and test deletion and restore using synthetic records. Confirm notification obligations with qualified review before production. |

Open sign-off covers the current legal basis, CNDP filing and transfer analysis, vendor data handling, reviewer-owned retention rules, access controls and the pilot notice. The current prototype uses local OS-level access and no account isolation. This assessment supports design and review of ABR-007.
