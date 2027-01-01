---
title: "Official Moroccan source inventory"
type: research
status: in-progress
phase: 0
claimed_by: "unclaimed"
updated: 2027-01-01
tags: [abrid, source-registry, provenance, morocco]
---

# Official Moroccan source inventory

ABRID tracks a finite set of Moroccan sources for edition-scoped research. The [machine-readable catalogue](../07-Resources/Legal-Corpus/Source-Registry/official-sources.csv) records publisher, access point, format, update pattern, acquisition and review dates. The [document registry](../07-Resources/Legal-Corpus/Source-Registry/document-registry.csv) identifies the 47 acquired editions with individual receipt hashes. The catalogue covers 12 baseline access points and three sectoral or legislative discovery sources added on 2027-01-01.

## What each authority can establish

| Access points | Verified scope and cadence | Admission or follow-up |
|---|---|---|
| SGG [Bulletin officiel](https://www.sgg.gov.ma/Bulletinofficiel.aspx) and [full-text catalogue](https://www.sgg.gov.ma/legimaroc/) | Official issue-based publication in Arabic and French official translations. Query the catalogue and inspect the issue, printed page and source language. | Four Batch 01 PDFs. Confirm issued text and later versions in BO before current-law review. Search hits are leads until the published page is checked. |
| Justice Ministry [Adala Arabic](https://adala.justice.gov.ma/) and [French](https://adala.justice.gov.ma/fr) | Ministry catalogue and document-specific PDF uploads, including consolidated texts. | 34 PDFs across the two portals. Use printed consolidation information and trace changes to gazette instruments. |
| [CNDP](https://www.cndp.ma/) | Regulator reproductions, decisions and guidance, updated by publication. | Three PDFs in Batch 01. Label regulator interpretation and statutory text independently. Review the deliberation catalogue, Article 10 scope and mandate before promoting guidance. |
| [Ministry of Economy and Finance / DGI](https://www.finances.gov.ma/) | Fiscal-year code editions and official financial material, with finance-act updates. | Two PDFs. Review amendments and tax-period boundaries at provision level. |
| [AMMC](https://www.ammc.ma/), [Conseil de la concurrence](https://conseil-concurrence.ma/) and [Bank Al-Maghrib](https://www.bkam.ma/) | Official sectoral catalogues, original publications and consolidated documents, updated by instrument. | Two PDFs from the Competition Council. The two compilations of Law 41-21 require reconciliation. AMMC and BAM are discovery sources in this batch. |
| [CSPJ](https://www.cspj.ma/) and [Constitutional Court](https://www.cour-constitutionnelle.ma/) | Judiciary catalogue and constitutional documents with updates tied to decisions or instruments. | One Court PDF. No CSPJ decision was acquired. Review decision identifiers, completeness, redactions and publication permissions before ingesting jurisprudence. |
| [OMPIC](https://www.ompic.ma/) | Intellectual property publications and legal/financial data products with differing terms. | One PDF. The [website terms](https://www.ompic.ma/index.php/fr/mentions-legales) restrict copying site content. The separate [database service](https://www.ompic.ma/fr/Services/Bases-de-donnees-legales-et-financieres) needs its own rights review. |
| [House of Representatives report](https://www.chambredesrepresentants.ma/system/files/documents/RapportBudgetJustice.pdf#page=82) and [House of Councillors](https://www.chambredesconseillers.ma/ar) | Stage-specific reports, bills and voted texts. The report confirms draft 053.26 referral. | Discovery only. Cross-check both chambers and SGG. Record adoption, promulgation, BO publication and commencement as distinct events. |
| [ANRT](https://www.anrt.ma/reglementation/lois/telecommunications) | Official telecom legal catalogue, published instruments and readable consolidations. | Discovery only. Review Law 24-96 and subordinate text, including Arrêté 649-07, in the [SMS applicability matrix](Article-10-Applicability.md). |

Publisher access and reuse grades are separate. Baseline access observations date from 2026-12-28. The three supplemental records rely on regulator/parliamentary documents and catalogues checked on 2027-01-01. They record discovery without an acquisition HTTP status or permission assertion. Legal authority is specific to the cited edition and issuer. Public access alone provides no site-wide reuse permission. The [source-rights task](../Backlog.md#abr-015--assess-legal-obligations-and-source-rights) tracks permission for originals, derivatives, excerpts and bulk access separately.

## Acceptance and refresh

1. Confirm official publisher, stable locator, instrument number, issuer, original language and gazette identity. Record retrieval time and acquisition method. Maintain unresolved contradictions as review records.
2. Use HTTPS with approved hosts and validate every redirect, success status, PDF signature, readable non-encrypted structure, page count and expected SHA-256. A digest pins the acquired bytes. Publisher identity and gazette comparison support authenticity.
3. Preserve receipts and binaries. If bytes change, retain the old edition, verify the new issue or consolidation, and link editions through sourced events. Reorder or replace index membership only after passage review, regression checks and audit.
4. Check new BO issues, legislative stages and regulator postings before making any fresh applicability claim. Record failed/protected routes and last verified date rather than backfilling a success. Escalate uncertain legal effects, contradictory texts and reuse permissions to the maintainer for qualified review.

Known gaps include 42 editions with unknown applicability, no reviewed decree OCR passages, limited benchmarks, incomplete jurisprudence, provision-level amendments and publisher terms. The [lifecycle specification](../03-Architecture/Legal-Document-Lifecycle.md) defines how to record and resolve those gaps without overwriting source evidence.
