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

## Bilingual source review

Eight additional Law 09-08 passages passed comparison with the rendered CNDP editions on 29 December 2026. The review list preserves the raw extraction and records page-checked Arabic text where extraction had letter-order or spacing errors. The review text for French Articles 7 and 8 omits the printed page markers. The index retains the PDF page spans for every passage.

| Article | Arabic PDF pages | French PDF pages |
|---|---|---|
| 7 | 8–9 | 7–8 |
| 8 | 9–10 | 8–9 |
| 9 | 10 | 9 |
| 17 | 14 | 13 |
| 19 | 15 | 13 |
| 67 | 32 | 29 |

[CNDP Arabic edition](https://www.cndp.ma/wp-content/uploads/2022/08/Loi-09-08-Ar.pdf) · [CNDP French edition](https://www.cndp.ma/wp-content/uploads/2023/11/Loi-09-08-Fr.pdf)

The refreshed official-source searches covered amendments to Law 09-08 and its implementing decree. CNDP’s legal framework and recent guidance still cite the law. The searches did not establish the complete amendment history or article-level applicability, so both law editions and the decree remain `unknown` for current-law retrieval. [CNDP legal framework](https://www.cndp.ma/textes-et-lois/) · [CNDP guidance](https://www.cndp.ma/les-dix-imperatifs-a-respecter-durant-les-operations-et-les-consultations-electorales/)

The same eleven questions ran against the 19- and 27-passage indexes. Hybrid article recall@5 rose from 0/8 to 8/8 as the expected passages became available. Rank-one recall was 7/8 after expansion. Article 8 in French ranked fourth on its complaint question. Hybrid correctly abstained on the current-law question and returned passages for the personal case-number and astronomy questions. Keyword search returned 6/8 target articles at five and correctly abstained on two of three negatives. These checks cover source availability and small-sample ranking. A relevance gate still needs evaluation before using these results for generated answers. [Questions](../08-Experiments/Retrieval/data-protection-bilingual-questions.jsonl) · [19-passage run](../08-Experiments/Retrieval/evaluation-a3de81d601c6.json) · [27-passage run](../08-Experiments/Retrieval/evaluation-f16dde05fcdd.json)

## Retrieval abstention check

The score previously compared raw dot products from unnormalized MiniLM vectors with a fixed cutoff. Similarity now uses cosine with a 0.35 cutoff shared by semantic and hybrid retrieval. Keyword matches can change hybrid ranking among eligible passages. Local keyword search still works without the model. Recognized French and Moroccan Arabic requests for personal case references or status return no passages because the index contains legislation.

| Hybrid evaluation at five | Articles before → after | Correct abstentions before → after |
|---|---:|---:|
| Bilingual data-protection questions | 8/8 → 8/8 | 1/3 → 3/3 |
| Fresh validation questions | 5/5 → 5/5 | 1/8 → 7/8 |

Both comparisons use the same 27-passage index. The fresh questions were recorded before the retrieval change. The remaining false return asks for the current address to send a CNDP rectification request. It retrieves passages on the rectification right that contain no mailing address. Current-law controls still returned no passages for requests in the verified-current scope. These small sets measure retrieval behavior on a limited corpus. [Bilingual results](../08-Experiments/Retrieval/evaluation-93b5385413d2.json) · [Fresh questions](../08-Experiments/Retrieval/abstention-validation-questions.jsonl) · [Fresh baseline](../08-Experiments/Retrieval/evaluation-b1a7c4d53753.json) · [Fresh results](../08-Experiments/Retrieval/evaluation-05ecab75419b.json)

```powershell
$dev = '04-Development/Document-Processor'
$python = "$dev/.venv/Scripts/python.exe"
& $python -B "$dev/evaluate.py" 08-Experiments/Retrieval/indexes/3f14fb498000d476.sqlite --questions 08-Experiments/Retrieval/abstention-validation-questions.jsonl
& $python -B -m unittest discover -s $dev -p 'test_*.py' -v
```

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
