---
title: "Data-protection edition verification"
type: research
status: in-progress
phase: 1
claimed_by: "unclaimed"
updated: 2026-12-29
tags: [abrid, data-protection, legal-corpus, ocr]
---

# Data-protection edition verification

| Evidence | Finding |
|---|---|
| [CNDP Arabic law PDF, p. 1](https://www.cndp.ma/wp-content/uploads/2022/08/Loi-09-08-Ar.pdf#page=1) and [French PDF, p. 1](https://www.cndp.ma/wp-content/uploads/2023/11/Loi-09-08-Fr.pdf#page=1) | Dahir 1-09-15 of 18 February 2009 promulgates Law 09-08. The Arabic text identifies BO 5711 of 23 February 2009. The French edition identifies BO 5714 of 5 March 2009. |
| [CNDP FAQ](https://www.cndp.ma/faq/) | The regulator gives 23 February 2009 as commencement. It gives 15 November 2012 as the regularization deadline for processing started before commencement. |
| [Law 09-08, art. 67](https://www.cndp.ma/wp-content/uploads/2023/11/Loi-09-08-Fr.pdf#page=29) and [SGG BO 5891](https://www.sgg.gov.ma/BO/bo_ar/2010/BO_5891_Ar.pdf#page=3) | Article 67 ties the transitional two-year period to the Commission's installation. BO 5891 of 15 November 2010 identifies the installation decision dated 31 August 2010 on printed p. 5007. Retain the decision date, publication date and CNDP's reported deadline as separate evidence. |
| [SGG decree, Arabic gazette PDF p. 33](https://www.sgg.gov.ma/BO/bo_ar/2009/BO_5744_Ar.pdf#page=33) and [CNDP French extract, p. 1](https://www.cndp.ma/wp-content/uploads/2023/06/Decret-2-09-165-FR.pdf#page=1) | Both identify implementing decree 2-09-165 of 21 May 2009. The French extract starts at printed p. 1006 of BO 5744. |
| [CNDP legal framework](https://www.cndp.ma/textes-et-lois/) and [CNDP August 2026 guidance](https://www.cndp.ma/les-dix-imperatifs-a-respecter-durant-les-operations-et-les-consultations-electorales/) | The regulator lists the law and decree and still cites the law in August 2026. A complete later-amendment, repeal and sectoral review remains open. The Batch 01 status remains `unknown` for current-law retrieval. |

Official searches on 29 December 2026 covered `09-08`/ `09.08`, `2-09-165`/ `2.09.165`, amendment terms in French and Arabic, BO 5744 and BO 5891. The source checks above establish edition identity and historical dates. Keep the gate closed until a provision-level update and applicability review is complete.

## French decree OCR

Rendered all five pages to verify the two-column layout. At 250 DPI, processing each column separately and reading left before right eliminated the page 1 interleaving. The recognizable numbered headings appeared in increasing order on all five pages. OCR still misread punctuation, including `ART, 2.` on page 1. Page 5 contains the next gazette instrument after Article 51 and needs cropping at the document boundary. Whole pages and partial OCR passages remain excluded from retrieval.

```powershell
$python = '04-Development/Document-Processor/.venv/Scripts/python.exe'
& $python -B 04-Development/Document-Processor/ocr_sample.py 07-Resources/Legal-Corpus/Batch-01/manifest.csv ma-0a930a84d692c5b7e82a328970c52f10c52ee55ba75bb974918f0694a901365b 1 2 3 4 5 --two-columns
```

## Jury prototype review

The full French text and article boundaries for Articles 19 and 67 match rendered PDF pages 13 and 29. Both passages were admitted to edition-scoped retrieval. Their current-law status remains unknown. The same seven questions on the enlarged jury index returned 5/5 expected articles at rank one in hybrid mode, with 2/2 expected abstentions. This comparison measures coverage after adding the two target articles. [Article 19](https://www.cndp.ma/wp-content/uploads/2023/11/Loi-09-08-Fr.pdf#page=13) · [Article 67](https://www.cndp.ma/wp-content/uploads/2023/11/Loi-09-08-Fr.pdf#page=29) · [Post-review results](../08-Experiments/Retrieval/evaluation-d30dc5ffb062.json)

## Supplemental retrieval check

Seven questions were labelled against the editions before scoring the existing index, including two deliberately unavailable article targets and two expected abstentions. Arabic, French and Darija-to-French cases used the same index and rankings as the baseline. The dataset is small and edition-filtered.

| Mode | Article recall@5 | Document hits@5 | Expected abstentions |
|---|---:|---:|---:|
| Keyword | 2/5 | 4/5 | 2/2 |
| Semantic | 3/5 | 5/5 | 2/2 |
| Hybrid | 3/5 | 5/5 | 2/2 |

Hybrid ranked the three indexed target articles first and missed the two held-out French articles, 19 and 67. The current-law case returned zero passages. [Questions](../08-Experiments/Retrieval/data-protection-questions.jsonl) · [Results](../08-Experiments/Retrieval/evaluation-e876166e197e.json)

```powershell
& $python -B 04-Development/Document-Processor/evaluate.py 08-Experiments/Retrieval/indexes/cc70ffd4ea67042a.sqlite --questions 08-Experiments/Retrieval/data-protection-questions.jsonl
```
