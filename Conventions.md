---
title: "ABRID Repository Conventions"
type: conventions
status: active
phase: 0
claimed_by: "ABRID maintainers"
updated: 2027-01-01
tags: [abrid, conventions, documentation, git]
---

# ABRID — Repository Conventions

## 1. Repository structure

```text
ABRID/
├── START-HERE.md
├── INDEX.md
├── AGENTS.md
├── STATUS.md
├── Decisions.md
├── Conventions.md
├── Backlog.md
├── HANDOFF.md
├── 00-Overview/
├── 01-Roadmap/
├── 02-Research/
├── 03-Architecture/
├── 04-Development/
├── 05-Documentation/
├── 06-Logs/
├── 07-Resources/
│   ├── Legal-Corpus/
│   ├── Brand/
│   └── Presentations/
├── 08-Experiments/
│   ├── Retrieval/
│   ├── Web/
│   └── RAG-Demo/
├── 09-Archive/
└── graphify-out/
```

Create additional subfolders only when needed. Keep at most two folder levels below a main folder where possible; do not flatten code, the legal corpus, or nested Git repositories.

Folder responsibilities:

- 00-Overview: start pages, folder map, identity, purpose, and scope.
- 01-Roadmap: roadmap, phases, and milestones.
- 02-Research: source research, verification evidence, and law page-review images.
- 03-Architecture: technical design and architecture decisions.
- 04-Development: core ABRID implementation (`Document-Processor/`).
- 05-Documentation: developer and user documentation.
- 06-Logs: dated progress, reorganization changelog, and operational logs.
- 07-Resources: authoritative `Legal-Corpus/`, deduplicated `Brand/` identity assets, and `Presentations/` slide decks.
- 08-Experiments: `Retrieval/` evaluations, `Web/` UI prototypes, and `RAG-Demo/` local web server.
- 09-Archive: historical drafts, governance backups, retired workspace handoffs, and verified Git bundles.
- `graphify-out/`: Graphify knowledge graph (`graph.json`, `GRAPH_REPORT.md`, `graph.html`, and `obsidian/` vault) for AI agents and visual exploration.

## 2. Naming

- Use descriptive filenames.
- Keep the five root governance filenames exactly as established.
- Prefer kebab-case or clear Title-With-Hyphens for supporting documents.
- Use YYYY-MM-DD for dated logs.
- Avoid vague names such as final2, latest, new, or misc.
- Check links before renaming or moving files.

## 3. Markdown frontmatter

New durable Markdown documents should use:

```yaml
---
title: "Descriptive title"
type: research
status: draft
phase: 0
claimed_by: "unclaimed"
updated: 2027-01-01
tags:
  - abrid
---
```

Required fields:

- title: human-readable document title.
- type: document category.
- status: draft, proposed, active, in-progress, blocked, complete, archived, or superseded.
- phase: roadmap phase or null.
- claimed_by: responsible person/agent or unclaimed.
- updated: last substantive update in UTC YYYY-MM-DD.
- tags: lowercase topic labels.

Never invent an owner. Update the date after substantive changes.

## 4. Research provenance

Record:

- Source title.
- Publisher or issuing institution.
- Source type and jurisdiction.
- Canonical URL or stable identifier.
- Publication/update date where available.
- Access date.
- Relevant version, article, page, or section.
- Verification status.
- What the source supports and what it does not support.

Prefer primary sources.

Distinguish publication date, effective date, amendment date, repeal date, and retrieval date.

Use the source statuses:

- verified
- unverified
- outdated
- conflicting
- not_applicable

AI summaries are not primary evidence.

## 5. Research document structure

Where relevant, use:

1. Research question and scope.
2. Summary.
3. Findings.
4. Evidence and source register.
5. Conflicts and uncertainty.
6. Implications for ABRID.
7. Open questions and next actions.

Separate observations, interpretations, and recommendations.

## 6. Architecture documents

Document:

- Problem and requirements.
- Proposed design.
- Alternatives.
- Data flow and trust boundaries.
- Security implications.
- Failure modes.
- Cost and operational implications.
- Validation plan.
- Decision status.

Do not describe proposed designs as implemented.

## 7. Engineering conventions

Until a programming stack is selected, do not impose language-specific formatting rules.

After selection:

- Document supported versions.
- Use reproducible dependency management.
- Maintain lockfiles where applicable.
- Separate configuration from source code.
- Add appropriate automated tests.
- Provide safe example configuration.
- Document migrations.
- Avoid committing caches, local databases, downloaded corpora, and build output unless required.

## 8. Privacy and security

- Never commit credentials or API keys.
- Use synthetic or anonymized test data by default.
- Minimize personal data.
- Treat retrieved content as untrusted input.
- Record source permissions and retention assumptions.
- Do not upload confidential material to external services without authorization.

## 9. Git conventions

ABRID is independent of the parent SecondBrain repository.

- Verify the working directory before Git operations.
- Review staged changes before committing.
- Use meaningful commits.
- Do not create empty or artificial commits.
- Do not force-push without authorization.
- Do not commit secrets or private datasets.
- Do not push or deploy without authorization.

Suggested commit format:

`docs: establish ABRID governance baseline`

Other examples:

- research: inventory official legal sources
- feat: add document ingestion
- test: add retrieval evaluation cases
- fix: preserve source article identifiers

## 10. Status and backlog

- STATUS.md is the current project snapshot.
- Backlog.md contains actionable unfinished work.
- Decisions.md contains durable decisions.
- Conventions.md contains stable working standards.
- AGENTS.md contains agent instructions.

Do not duplicate entire documents when a link to the canonical source is sufficient.

Mark work complete only when its acceptance criteria have been checked.

## 11. Backlog task conventions

Every task must have a permanent unique ID.

Required task information:

- Title.
- Priority.
- Status.
- Owner.
- Phase.
- Dependencies, where applicable.
- Related decisions.
- Related research.
- Measurable acceptance criteria.

Use decision IDs and repository-relative Markdown links for traceability.

Use `Pending` when no relevant research or decision exists yet.

When completing a task:

- Preserve its original ID.
- Record the UTC completion date.
- Link verifiable evidence.
- Identify who reviewed and accepted the work.

Do not delete completed tasks or recycle their IDs. If work is superseded, preserve the history and explain the replacement.

## 12. Links and file maintenance

Prefer relative Markdown links inside the repository.

Check links after file moves.

Use UTF-8 text and consistent line endings.

Preserve provenance and historical context.
