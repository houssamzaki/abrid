---
title: "ABRID Legal Corpus and Retrieval"
type: documentation
status: active
phase: 1
claimed_by: "unclaimed"
updated: 2027-01-01
tags: [abrid, legal-corpus, ocr, retrieval, evaluation]
---

# ABRID legal corpus and retrieval

ABRID began at `423ce6f` on `main`, aligned with the locally recorded `origin/main`. It had governance files, a proposed roadmap, and untracked governance backups. The project directories contained no corpus, processor, or retrieval experiment.

## Official sources and versions

[Batch 01](../07-Resources/Legal-Corpus/Batch-01/README.md) contains **47 original PDFs, 35 Arabic and 12 French, covering 5,355 pages**. Adala supplied 34, SGG 4, CNDP 3, Competition Council 2, MEF/DGI 2, the Constitutional Court 1, and OMPIC 1. The [source inventory](../07-Resources/Legal-Corpus/Source-Registry/official-sources.csv) records the verified entry points. The [document registry](../07-Resources/Legal-Corpus/Source-Registry/document-registry.csv) gives each PDF’s official URL, edition identity, language, hash, page count, retrieval timestamp, and available publication and version evidence.

Acquisition checks HTTPS on approved official hosts, HTTP 200, PDF signature, encryption, readability, page count, and SHA-256. A fresh checkout can restore an original when the publisher still returns the exact bytes pinned in its receipt. A changed file calls for a separate, reviewed edition. Public redistribution rights remain under ABR-015.

The [Phase 0 inventory](../02-Research/Official-Source-Inventory.md) adds both chambers and ANRT as discovery sources. Snapshot `ad421433296c20c9` records the CNDP's historical commencement date for Law 09-08 and the reviewed decree page span. All candidate chunks were byte-identical to the prior snapshot, and both existing indexes passed the audit against the new registry.

The registry has **42 unknown, 4 historical and 1 repealed** editions. Printed consolidation dates describe the edition. Lifecycle status requires its own evidence. The [edition notes](../07-Resources/Legal-Corpus/Source-Registry/edition-notes.json) track evidence by PDF hash. The [version search log](../07-Resources/Legal-Corpus/Source-Registry/version-searches.jsonl) covers 37 instrument groups and records leads for follow-up verification.

- **Civil procedure.** Law 58.25 cites BO 7485, 23 February 2026. Article 643 provides for commencement six months after publication and specifies transition rules. Article 644 lists repeals, including Law 41.90. Check the transition against the procedural event before applying either edition to a case. [Adala civil legislation](https://adala.justice.gov.ma/fr/resources/19)
- **Criminal procedure.** The 22.01 consolidation dated 8 September 2025 lists Laws 03.23 and 43.22 on PDF page 2. Later changes and provision-specific commencement remain open.
- **Employment.** The 16 July 2026 Arabic edition names Laws 032.26 and 02.21. The 2011 French edition is historical.
- **Procurement.** The 5 November 2026 consolidation lists ministerial orders 1913.26, 1914.26 and 1915.26. Check their effect and subsequent changes.
- **Road Code.** The 2016 edition lists Law 116.14. Footnotes quote implementing instruments and repeat article numbers. Check later amendments and confirm the instrument identity before approving more passages.
- **Tax.** Both DGI 2026 compilations identify finance law 50.25. Verify later finance legislation and effective dates by provision.
- **Competition Council.** Two different French PDFs cite Law 41-21. Resolve edition differences before approving either for current-law use.

## Extraction and OCR

Page records preserve native Unicode text and one-based PDF page numbers. Article detection covers Arabic and French headings and retains continuous page spans when it can identify a boundary. Chunk IDs derive from edition identity, page span, article label, and native text. Uncertain fragments keep a null article or a boundary-review flag.

The [quality summary](../07-Resources/Legal-Corpus/Derived/quality-reports/b9414e4de6792098/summary.md) and [machine report](../07-Resources/Legal-Corpus/Derived/quality-reports/b9414e4de6792098/quality.json) record 11,361 candidate chunks, 2,926 boundary-review flags, one suppressed duplicate chunk, zero exact duplicate PDFs, one possible edition conflict, and zero document or page extraction exceptions. The text heuristic passed 4,767 pages. It flagged 298 for garbling, two for script mismatch, and one for sparse text.

**OCR was required on 287 pages across five PDFs.** The Arabic and French Constitutions contributed 82 and 64 respectively, the Arabic Criminal Code four, the French privacy decree five, and the corrupt-font Arabic company-law edition 132. PyMuPDF 1.26.7 ran its bundled Tesseract integration at 250 DPI with pinned `ara` and `fra` data. A standalone Tesseract executable was absent.

Four OCR samples ran. French Constitution page 8 recovered readable articles. The two-column French privacy decree interleaved columns. Arabic Constitution page 8 and the Arabic company-law cover still had recognition or order errors. [Sample output](../07-Resources/Legal-Corpus/Derived/ocr/samples/) preserves page mapping, engine versions, and data hashes. OCR stays outside retrieval pending visual review.

The subsequent five-page [decree review](../02-Research/Data-Protection-Verification.md#french-decree-ocr) verified the column dividers and excluded the following gazette decree from page 5. The new samples record exact crop coordinates and residual transcription errors. The native index still has zero admitted decree passages.

## Retrieval and evaluation

The offline SQLite experiment combines FTS5 with a pinned multilingual MiniLM ONNX model and rank fusion. The [review list](../08-Experiments/Retrieval/reviewed-passages.json) admits 17 visually checked passages from nine editions. Seven Arabic passages use page-checked transcriptions and retain the original native extraction. Results provide document, edition, article, PDF page span, legal status and citation. The default `current` scope has no eligible passages. Use `--status edition` for explicitly edition-scoped research. Repealed editions are excluded. [D-007](../Decisions.md#d-007--local-retrieval-experiment)

The [questions](../08-Experiments/Retrieval/questions.jsonl) include 14 verified article lookups, five expected abstentions, and one unscored procurement example. They exercise Arabic, French, Darija and cross-language search. One of the 14 positive articles was deliberately held out of the index. [Per-case results](../08-Experiments/Retrieval/evaluation-4afb9693830d.json)

| Mode | Article recall@1 | Article recall@3 | Article recall@5 | Document hits@5 | Correct abstentions@5 |
|---|---:|---:|---:|---:|---:|
| Keyword | 10/14 | 11/14 | 11/14 | 12/14 | 4/5 |
| Semantic | 11/14 | 11/14 | 13/14 | 14/14 | 3/5 |
| Hybrid | 12/14 | 12/14 | 13/14 | 14/14 | 3/5 |

Hybrid found the French-to-Arabic commerce article at rank 1 and Darija-to-French privacy article at rank 4. It missed the held-out labour article even though it found the edition. It returned irrelevant passages for the personal tax-file and Neptune questions. All three current-law queries abstained. Zero incorrect current-law returns reflect the empty verified-current scope. These scores describe a small, selected edition-lookup experiment.

## Reproduce from the ABRID root

The commands below use PowerShell and Python 3.12. Install `requirements.txt` alone for extraction and keyword retrieval. The full lock pins the Windows semantic experiment dependencies.

```powershell
$dev = '04-Development/Document-Processor'
$corpus = '07-Resources/Legal-Corpus'
$batch = "$corpus/Batch-01/manifest.csv"
uv venv --python 3.12 "$dev/.venv"
$python = "$dev/.venv/Scripts/python.exe"
uv pip sync --python $python "$dev/requirements-lock.txt"
& $python -B "$dev/acquire.py"
& $python -B "$dev/prepare_assets.py"
& $python -B "$dev/process.py" $batch
$snapshot = "$corpus/Derived/quality-reports/ad421433296c20c9"
$index = & $python -B "$dev/retrieve.py" build $snapshot
if ($LASTEXITCODE -ne 0) { throw 'Index build failed' }
& $python -B "$dev/retrieve.py" search $index 'Où un commerçant doit-il ouvrir un compte pour son activité ?' --language ar --status edition -k 3
& $python -B "$dev/evaluate.py" $index
& $python -B "$dev/verify.py" $snapshot $index
& $python -B -m unittest discover -s $dev -p 'test_*.py' -v
```

The processor and builder print their output paths. The benchmark table above describes the original 17-passage index. The current review list builds the 28-passage local research index. For an offline keyword-only index, run `retrieve.py build $snapshot --keyword-only`, use the printed index path and pass `--mode keyword` to search. Acquisition and asset verification run offline when all pinned files are present.

```powershell
& $python -B "$dev/ocr_sample.py" $batch ma-51b0d054effc827665ee2d02d73696120fc494dfdea0d6829f92e0072b0624bc 8
```

## Grounded CLI answer for advertising SMS

[answer.py](../04-Development/Document-Processor/answer.py) accepts a general question in English or French about permission to use a phone number for advertising SMS. It reuses SQLite keyword retrieval with an intent check and requires the exact reviewed French Article 10 passage before it can return a prepared explanation. The answer links to the dated law edition and the CNDP brochure, identifies the limit of current applicability, and keeps the authority of each source visible. It runs locally with the existing dependencies and either index type. Calls, other channels, other legal domains and unsupported phrasings fall outside this slice. Arabic and Darija answer coverage needs evaluation and implementation.

The later [intent routing follow-up](../08-Experiments/Retrieval/French-Citizen-Evaluation.md#intent-routing-follow-up--2027-01-01) adds general opposition, prior-sale and source-lookup routes within the reviewed evidence. Edition-scoped answers can explain Article 10's email language where it is relevant to the advertising question. Operator-specific actions and requests about current applicability still abstain.

Once the corpus snapshot exists, run from the project root:

```powershell
$dev = '04-Development/Document-Processor'
$python = "$dev/.venv/Scripts/python.exe"
$snapshot = '07-Resources/Legal-Corpus/Derived/quality-reports/ad421433296c20c9'
$index = & $python -B "$dev/retrieve.py" build $snapshot --keyword-only
if ($LASTEXITCODE -ne 0) { throw 'Index build failed' }
& $python -B "$dev/verify.py" $snapshot $index
& $python -B "$dev/answer.py" $index 'Can a company use my phone number for marketing without my permission?'
& $python -B "$dev/answer.py" $index 'Une société peut-elle envoyer des SMS publicitaires sans mon consentement préalable au Maroc ?'
& $python -B "$dev/answer.py" $index 'Can a company send me marketing texts without consent today?'
& $python -B -m unittest discover -s $dev -p 'test_*.py' -v
```

Verified on 2026-12-29. Both keyword and hybrid audits accounted for 47 PDFs, 5,355 pages and 28 reviewed passages. The real CLI returned the expected result in 22/22 question cases from [test_answer.py](../04-Development/Document-Processor/test_answer.py). It gave cited answers to five supported questions and two questions with an overbroad premise, and abstained on eight unsupported questions, two personal-advice requests, one court-prediction request, two foreign-law requests and two explicit current-law requests. An older index without Article 10 abstained, and a missing index produced a CLI error. All 20 unit tests passed.

The 28-passage hybrid index reproduced the previous top-five results using [evaluate.py](../04-Development/Document-Processor/evaluate.py) and the existing questions. It retrieved 8/8 articles with 3/3 expected abstentions on the [bilingual set](../08-Experiments/Retrieval/data-protection-bilingual-questions.jsonl), and 5/5 articles with 7/8 expected abstentions on the [fresh retrieval set](../08-Experiments/Retrieval/abstention-validation-questions.jsonl). The current CNDP mailing-address question still returns an unrelated passage in raw retrieval. The answer CLI abstains on it. Article 10 ranked first for the French SMS evidence query in edition scope and was absent from current-law scope. These are local regression checks on small sets.

### SMS boundary checks

On 2027-01-01 the unit suite above passed 21 tests. [The synthetic cases](../04-Development/Document-Processor/test_answer.py) require zero retrieval calls and a refusal for 15 out-of-scope prompts. Each topic has one French, one Arabic and one Darija example. Topics cover opting out, presumed permission after purchase, other channels, current law and individual advice. The check allows a generic refusal and does not measure fluency or correct refusal reasons.

Read-only checks on both local indexes (`dce7b92658ab7dd4`, `989e821f5ea08e92`) returned no citations for all 15 prompts. Each index returned the expected wording and links to the reviewed Article 10 and CNDP guidance for all five existing supported controls. The answer path uses keyword search on both indexes.

| Additional general permission probe | Observed on both indexes |
|---|---|
| Une entreprise peut-elle envoyer des SMS publicitaires sans mon accord ? | Cited answer |
| هل يمكن لشركة إرسال رسائل نصية إعلانية دون موافقتي؟ | Abstained |
| واش الشركة تقدر تصيفط ليا SMS ديال الإشهار بلا موافقتي؟ | Abstained |

These are author-written examples. ABR-009 still needs independent citizen questions and language review.

### French SMS demo

On 2027-01-01, nine more phrasings of the same consent question received cited French answers. Matching the complete question first fixes the earlier English fallback for “boutique” with “SMS promotionnels”. The French web demo requests `--reply-language fr` for every response, including refusals. Each question stands alone.

The unit command above passed 22 tests. Using `answer()` on each local index, 14 supported and two overbroad questions returned the dated article and both CNDP page links. All 21 exclusion cases returned their expected refusal and also passed with forced French output. The keyword index audit covered 47 PDFs, 5,355 pages and 28 reviewed passages.

Reproduce the two response types with the variables from the command block above.

```powershell
& $python -B "$dev/answer.py" --reply-language fr -- $index "Une boutique peut-elle m'envoyer des SMS promotionnels sans mon accord ?"
& $python -B "$dev/answer.py" --reply-language fr -- $index "Est-ce légal aujourd'hui ?"
```

Four public questions tested refusal behavior before and after the change. All four received refusals in both runs. One originally switched to English. All four now receive French replies through the web demo. The [test file](../04-Development/Document-Processor/test_answer.py) also includes two synthetic follow-ups. These examples are regression checks. Independent citizen testing is still open.

| Moroccan public wording accessed 2027-01-01 | Use and verification |
|---|---|
| [TelQuel Impact, personal data Q&A](https://telquel.ma/sponsors/fuites-cameras-sms-chatgpt-vos-donnees-personnelles-en-10-questions-cles_2023214), partner content, 2026-12-16, question 6 | Two questions on the source and removal of phone details. Wording verified in the indexed article. |
| [Yabiladi, public discussion on advertising SMS](https://www.yabiladi.com/forum/comment-lutter-contre-publicitaires-2-3086019.html), 2009-05-04 | Thread title about combating advertising SMS. Wording verified in the indexed title. |
| [r/Morocco, operator advertising messages](https://www.reddit.com/r/Morocco/comments/f7g4xz), community post, 2020-02-21 | French adaptation of an English request to disable operator messages. Translation unverified. |

These sources supply question wording only. The [legal review](../02-Research/Data-Protection-Verification.md#direct-marketing-by-sms--article-10) identifies the evidence for the answer.

## Next milestone

Continue the [data-protection verification](../02-Research/Data-Protection-Verification.md). Historical dates and two-column OCR have been checked, and seven follow-up questions have been evaluated. The remaining work is to reconcile later changes and applicability, review the complete decree within its gazette boundaries, and verify missing passages for retrieval. The additional coverage queue includes the former Civil Procedure Code, newer road compilations, more implementing instruments, newer stock-company editions, and official jurisprudence. Before expanding this answer workflow, review Article 10's current applicability, including draft 053.26 and interaction with consumer and telecom rules. Then evaluate French, Arabic and Darija questions selected independently of the current routing patterns.
