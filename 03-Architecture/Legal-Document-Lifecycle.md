---
title: "Legal document provenance and lifecycle"
type: specification
status: proposed
phase: 0
claimed_by: "unclaimed"
updated: 2027-01-01
tags: [abrid, legal-corpus, schema, provenance]
---

# Legal document provenance and lifecycle

Separate legal identity, source publication, immutable PDF edition and passage identity. The current CSV and JSON annotations support local edition research. The proposed event model adds provision-level applicability and review without changing the receipts or selecting a production database.

| Record | Required identity and fields |
|---|---|
| Instrument | Jurisdiction, issuing authority, normalized instrument type and official number, promulgating instrument where relevant, title per language, and stable scoped ID. Resolve aliases such as `09-08` and `09.08` to a verified identity. Preserve the name printed on each edition. |
| Publication | Source ID, issuing body, official or reproduction role, publication language, issue and printed page span, publication date, canonical URL, access date and grade. Attach a verified official translation to the same instrument with separate publication evidence. |
| Edition | Immutable document ID and content SHA-256, publication reference, language, page count, receipt timestamp, original path, edition kind and explicit consolidation-as-of date if present. A later download of identical bytes can add provenance without changing edition identity. |
| Lifecycle event | Event ID, target instrument or provision, type (enactment, promulgation, publication, commencement, amendment, repeal, correction, consolidation), source instrument and provision, publication and effective dates as separate fields, applicability/transition condition, source locator, evidence grade and reviewer. Unknown date stays empty. Preserve the original relative date clause when effective date depends on a trigger. |
| Provision and passage | Stable provision key from instrument and normalized structural path, including article, paragraph or item label, plus edition-specific occurrence. Record 1-based PDF start/end pages and printed pages where known. Preserve OCR or native extraction, checked transcription, review date and outcome. Keep existing chunk hashes tied to exact text, edition and page span. |
| Applicability review | Target provision and edition, date/scope checked, qualifying history, conflicts, source grade, reviewer and review date. Model applicability independently from the fact that a PDF is official. Store prior review events for audit. |

### Mapping and gates

- The current [registry and edition notes](../07-Resources/Legal-Corpus/Source-Registry/document-registry.csv) hold the flattened edition view. [Receipts](../07-Resources/Legal-Corpus/Batch-01/README.md) pin acquisition. The [version search log](../07-Resources/Legal-Corpus/Source-Registry/version-searches.jsonl) holds discovery leads. Model events with explicit evidence before using those leads to change a status.
- For Law 09-08, the regulator gives commencement as 2009-02-23. The Arabic BO publication and the French publication of 2009-03-05 are separate records. Draft 053.26 is a legislative lead. Its effective date and impact remain unknown. [CNDP FAQ](https://www.cndp.ma/faq/) · [Review packet](../02-Research/Article-10-Applicability.md)
- A consolidation arranges text as of a stated date. Preserve which provisions changed and when. Repeal can retain transitional effects for certain events or cohorts. Keep superseded links and present historical editions only under an explicit edition scope.
- For conflicts, record each competing edition and cite the differing provision. For unverified article boundaries, hold the passage in the review queue. Admit current-law results only with qualified review, verified official evidence, a resolved event chain and no applicable conflict.

### Validation and remaining decisions

Reconcile each registered hash against its receipt and derived snapshot, verify page order and reviewed membership, and compare legal statuses before rebuilding. Test distinct translation dates, delayed and conditional commencement, partial repeal, duplicate versions, conflicting publishers and a negative current-law query. Rights and legal gates belong to the maintainer with qualified Moroccan review. ABR-010 tracks storage choice and implementation cost.
