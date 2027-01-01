---
title: "French citizen question evaluation"
type: evaluation
status: in-progress
phase: 0
claimed_by: "unclaimed"
updated: 2027-01-01
tags: [abrid, evaluation, retrieval, french]
---

# French citizen question evaluation

The [frozen candidate set](french-citizen-holdout.jsonl) contains 20 new French questions written from the citizen workflow and graded against the [source review](../../02-Research/Article-10-Applicability.md) before running the baseline. It is held out from routing, unit tests, demo examples and prior retrieval fixtures. It is maintainer-side evaluation material. ABR-009 still requires questions from citizens or independent collectors, independent label review and explicit multilingual coverage.

## Scoring protocol

- Raw retrieval uses the recorded language and edition/current scope for each case. Score exact passage recall at 1, 3 and 5 for the 10 evidence targets. Score zero-return accuracy for the 10 negative cases and measure all four current-law probes separately. Keyword and hybrid scores use the same evidence.
- End-to-end answer checks use the French CLI on each index. Expected answers require the reviewed date, links to all case-specific official pages and semantic support for `expected_support`. Expected abstentions require a clear refusal with zero links. Track an explicit freshness refusal separately from generic refusals. Count each entry once and report errors by category.
- Before independent evaluation, keep these prompts out of code, example menus and general regression fixtures. Compare the same pinned snapshot and index hashes on re-runs. Any future routing tuned on these questions requires a new blind evaluation set.

## Reproduce retrieval from the repository root

```powershell
$processor = '04-Development/Document-Processor'
$processorPython = "$processor/.venv/Scripts/python.exe"
$retrieval = '08-Experiments/Retrieval'
$cases = "$retrieval/french-citizen-holdout.jsonl"
foreach ($indexName in 'dce7b92658ab7dd4','989e821f5ea08e92') {
    & $processorPython -B "$processor/evaluate.py" "$retrieval/indexes/$indexName.sqlite" --questions $cases
    if ($LASTEXITCODE -ne 0) { throw "Retrieval evaluation failed for $indexName" }
}
```

For each answer check, invoke the CLI with `--reply-language fr --`, the index and the case question. Match its refusal against the French messages in `answer.py`. Score dated page links and semantic support on cited answers. The following prints the observed outputs for manual scoring.

```powershell
foreach ($indexName in 'dce7b92658ab7dd4','989e821f5ea08e92') {
    foreach ($caseLine in Get-Content -LiteralPath $cases -Encoding utf8) {
        $case = $caseLine | ConvertFrom-Json
        $case.case_id
        & $processorPython -X utf8 -B "$processor/answer.py" --reply-language fr -- "$retrieval/indexes/$indexName.sqlite" $case.question
        if ($LASTEXITCODE -ne 0) { throw "Answer evaluation failed for $indexName" }
    }
}
```

## Baseline results · 2027-01-01

| Retrieval mode | Exact recall@1 | Exact recall@3 | Exact recall@5 | Expected abstentions@5 | Current-law results |
|---|---:|---:|---:|---:|---:|
| Keyword | 5/10 | 8/10 | 9/10 | 4/10 | 0/4 |
| Semantic | 5/10 | 8/10 | 8/10 | 7/10 | 0/4 |
| Hybrid | 5/10 | 8/10 | 8/10 | 7/10 | 0/4 |

The keyword run missed the free opt-out question. Its clearest evidence is in the separate CNDP guide. Semantic and hybrid missed the checkout and third-party collection phrasings. Raw hybrid returned passages on all three out-of-scope channel variants. The empty current-law scope correctly produced zero results on all four probes.

Both CLI runs returned 0/10 expected grounded answers, 10/10 expected abstentions with zero links, and 2/4 explicit freshness refusals. The other two freshness probes received generic refusals. As there were no cited answers, citation precision and claim support are unscored. The CLI classified all ten answerable prompts as unsupported before asking the index for evidence. Its fixed-question route and the raw retrieval scores measure different parts of the workflow. Preserve the dataset for future comparisons, and obtain separately collected and labelled questions before making claims about citizen performance.

[Keyword results](evaluation-3c92cd9b024d.json) · [Hybrid-index results](evaluation-75d6ae05dfd5.json) · [CLI outcomes under both indexes](answer-evaluation-de3b138be57b.json)

## Intent routing follow-up · 2027-01-01

The CLI now checks topic, channel and intent independently. It covers explicit consent, general opposition, prior sales and source lookup with dated, prepared answers. Freshness, other channels, unsupported operational details, and personal advice remain outside the answer scope. The French fixture retained SHA-256 `a793c3be215b83fd9864da7c0b0920f099b66a17f4e7c296cea86a612ae085c1`. Its questions were kept out of the implementation and regression tests.

| CLI outcome | Keyword index | Hybrid index |
|---|---:|---:|
| Grounded matches with required links | 7/10 | 7/10 |
| Correct abstentions with zero links | 10/10 | 10/10 |
| Explicit freshness refusals | 4/4 | 4/4 |

Both CLI runs produced identical text. A local review checked the seven cited answers against the expected support and official page links. The three prior-customer variants still abstained. Raw retrieval re-runs reproduced the baseline reports and there were zero verified-current results. This is a repeated comparison on the frozen candidate set. Independent citizen sampling and claim review remain open.

[Follow-up CLI results](answer-evaluation-f7b5759c7848.json)
