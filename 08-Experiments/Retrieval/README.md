# 08-Experiments / Retrieval

Edition-scoped retrieval benchmarks, reviewed legal passages, and local SQLite indexes.

- [reviewed-passages.json](reviewed-passages.json) — 28 page-checked legal passages admitted to local retrieval.
- Question sets: [questions.jsonl](questions.jsonl) (20), [data-protection-questions.jsonl](data-protection-questions.jsonl) (7), [data-protection-bilingual-questions.jsonl](data-protection-bilingual-questions.jsonl) (11), [abstention-validation-questions.jsonl](abstention-validation-questions.jsonl) (13).
- [French SMS candidate benchmark](French-Citizen-Evaluation.md) — 20 frozen prompts plus separate raw retrieval and grounded CLI results.
- Evaluation runs: 12 content-addressed `evaluation-*.json` retrieval reports and two `answer-evaluation-*.json` reports.
- `indexes/` (gitignored): 6 milestone SQLite indexes (current 28-passage keyword `dce7b92658ab7dd4.sqlite` and hybrid `989e821f5ea08e92.sqlite`).
- Reproduction & evaluation commands: [05-Documentation/Legal-Corpus.md](../../05-Documentation/Legal-Corpus.md).
