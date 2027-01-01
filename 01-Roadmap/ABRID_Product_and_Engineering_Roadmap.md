---
title: "ABRID — Product & Engineering Roadmap"
type: roadmap
status: proposed
phase: 0
claimed_by: Houssam Zaki
updated: 2027-01-01
tags:
  - abrid
  - rag
  - legal-information
  - morocco
  - product-roadmap
---

# ABRID — Product & Engineering Roadmap

> **The Path to Knowledge.**  
> A Morocco-first legal-information and knowledge-retrieval platform that helps people find, understand, and verify information in Moroccan legislation through cited, source-grounded answers.

**Document status:** Proposed working roadmap  
**Product:** ABRID  
**Initial market:** Morocco  
**Initial audience:** Moroccan citizens with everyday legal questions<br>
**First domain:** Personal data protection and privacy<br>
**Initial delivery:** Web application  
**Core technology:** Retrieval-augmented generation (RAG)  
**Primary product promise:** Find relevant Moroccan legal provisions quickly, explain them in accessible language, and show the user exactly where the information came from.

---

## 1. Executive summary

ABRID is a planned conversational legal-information assistant for Moroccan citizens, starting with personal data protection and privacy. The intended experience is to ask a natural-language question and get a short, plain-language reply with official Moroccan provisions, links and any applicability limits. A user asks a question in Arabic, French, Darija, English, or a mixture of languages. ABRID searches a curated collection of legal sources, retrieves the most relevant provisions, and produces a concise explanation grounded in those sources.

ABRID is **not a law firm, lawyer, attorney, or substitute for professional legal advice**. It should help users locate and understand legal information, not make case-specific legal decisions on their behalf.

The first release should solve one problem reliably:

> A person should be able to ask a practical question about Moroccan law and receive a useful explanation with the exact legal text, article or provision, official source link, applicable version/date, and clear warnings when the available sources do not support a confident answer.

The first version should not attempt to cover every legal topic, every document type, or every possible legal workflow. It should establish a trustworthy pipeline for collecting official sources, structuring them at article level, retrieving them accurately, and generating answers that can be checked.

### 1.1 Product principles

1. **Sources before fluency.** A polished answer is worthless if its legal source is wrong.
2. **Citations are part of the answer.** Every material legal claim should be traceable to a source passage.
3. **No invented law.** If retrieval is weak or sources conflict, ABRID must say so.
4. **Version awareness.** Legal texts change. The system must preserve publication, amendment, effective, and retrieval dates where available.
5. **Multilingual access.** Users should be able to ask in their natural language without losing the meaning of the underlying legal text.
6. **Clear boundaries.** ABRID provides legal information and document navigation, not personalized legal representation or definitive legal advice.
7. **Low-cost, replaceable infrastructure.** Models and vendors should be interchangeable; avoid coupling the product to one expensive provider.
8. **Measure before scaling.** Expand coverage only after accuracy and source quality are demonstrated.

---

## 2. Scope and non-goals

### 2.1 V0 / MVP scope

The initial product should include:

- A public web application with a simple question-and-answer interface.
- A curated corpus of official Moroccan personal data protection and privacy sources. Expand to additional Moroccan legal fields as source and answer quality can be verified.
- Document processing for HTML and PDF, with OCR only where required.
- Article-level and provision-level document segmentation.
- Metadata for source, document title, jurisdiction, language, dates, article number, and version.
- Hybrid retrieval combining semantic/vector search and keyword/full-text search.
- A model layer that can use a low-cost default model and route difficult questions to a stronger model when justified.
- Answers in the user's language where practical: Arabic, French, Darija, English, or mixed input.
- Exact citations to retrieved legal provisions.
- Links to the original source.
- A visible uncertainty and limitation mechanism.
- Basic user accounts, usage limits, and operational monitoring.
- A small, controlled beta before public subscription launch.

### 2.2 Explicit non-goals for V0

ABRID excludes personal legal advice, court outcome predictions, non-Moroccan law and answers without supporting citations. The first release also excludes:

- Automated legal representation or lawyer-client services.
- Drafting and filing court documents on a user's behalf.
- A complete database of every Moroccan legal document from day one.
- A mobile native application.
- Voice calls, WhatsApp automation, or complex agent workflows.
- Fine-tuning a model before a reliable evaluation dataset exists.
- Training a foundation model.
- Complex multi-agent orchestration.
- Automatic ingestion of arbitrary unverified websites.
- A claim that ABRID is always current or legally exhaustive.

---

## 3. Users and core use cases

### 3.1 Initial user groups

| User group | Need | Initial priority |
|---|---|---:|
| Moroccan citizens | Understand everyday questions about their personal data and check the official provision | First |
| Students, small businesses, researchers and journalists | Research legislation and regulatory requirements | Later validation |
| Legal professionals | Faster source discovery and research support | Later validation |

### 3.2 Initial use cases

The first workflow answers an everyday data-protection question such as **“Can a company use my phone number for marketing without my permission?”** The local slice starts with advertising SMS, links each legal statement to official evidence, identifies the edition and its limitations, and abstains if the retrieved evidence cannot answer the question. Candidate uses for later evaluation include:

1. **Locate a provision:** “Which article covers this subject?”
2. **Explain a provision:** “Explain this article in simple French.”
3. **Ask in Darija:** “شنو كايقول القانون فهاد الحالة؟”
4. **Compare provisions:** “What is the difference between these two articles?”
5. **Find the source:** “Give me the official text and link.”
6. **Check a date or amendment:** “Was this provision changed?”
7. **Clarify uncertainty:** “Does this text actually answer my question?”

### 3.3 User journey

1. User opens ABRID.
2. User enters a question in their preferred language.
3. ABRID classifies the question and identifies the likely legal domain.
4. Retrieval searches the approved corpus using semantic and lexical methods.
5. The system reranks candidate passages and checks metadata and source quality.
6. The answer generator receives only the selected evidence and explicit instructions to stay within it.
7. The response presents:
   - A short answer.
   - Explanation in the user's language.
   - Exact article/provision references.
   - Short source excerpts where permitted and useful.
   - Official source links.
   - Source/version dates.
   - Confidence or uncertainty notes.
   - A clear boundary between general legal information and advice.
8. The user can open the original source and inspect the cited provision.

---

## 4. Proposed system architecture

The architecture below is a starting design, not a claim that these components have already been implemented. Keep each layer replaceable.

```text
                         ABRID WEB APP
                              |
                       API / AUTH LAYER
                              |
                    QUESTION ORCHESTRATOR
                              |
              +---------------+----------------+
              |               |                |
        Query analysis   Language handling   Safety / scope
              |               |                |
              +---------------+----------------+
                              |
                       RETRIEVAL SERVICE
                              |
               +--------------+--------------+
               |                             |
        Vector retrieval              Keyword retrieval
        (Qdrant)                      (PostgreSQL FTS)
               |                             |
               +--------------+--------------+
                              |
                         RERANKING
                              |
                    EVIDENCE / CONTEXT PACK
                              |
                       MODEL ROUTER
                              |
                  Low-cost model by default
                 Stronger model when needed
                              |
                    CITATION VALIDATOR
                              |
                       RESPONSE API
                              |
                         WEB CLIENT


     INGESTION PIPELINE (separate from user request path)

 Official sources -> source registry -> fetch/import -> extraction
       -> OCR if needed -> normalize -> document structure
       -> article segmentation -> metadata/versioning
       -> embeddings + keyword index -> quality checks
       -> publish approved corpus version
```

### 4.1 Suggested technology choices

| Layer | Initial option | Reason / requirement |
|---|---|---|
| Frontend | React or Next.js | Mature web ecosystem and good UI flexibility |
| Backend API | Python + FastAPI | Python ecosystem for document processing and retrieval |
| RAG orchestration | LlamaIndex or a small custom orchestration layer | Start simple; avoid unnecessary framework lock-in |
| Vector database | Qdrant | Dedicated vector retrieval and metadata filtering |
| Keyword search | PostgreSQL full-text search | Exact terms, article numbers, and lexical matching |
| Main database | PostgreSQL | Users, documents, metadata, subscriptions, usage, audit records |
| Authentication | Supabase Auth or equivalent | Reduce initial authentication work |
| File storage | S3-compatible object storage | Preserve source files and processed artifacts |
| Document extraction | Docling and/or robust HTML/PDF parsers | Structured extraction from source documents |
| OCR | Add only where scans require it | OCR errors must be detectable and reviewable |
| Embeddings | Benchmark multilingual BGE-family models | Arabic/French multilingual retrieval; test Darija queries |
| LLM | Low-cost DeepSeek/Qwen candidate, with provider abstraction | Cost control and replaceability |
| Deployment | Simple container-based deployment | Reproducible environments and easy migration |
| Monitoring | Structured logs plus error/latency/cost metrics | Observe quality and operating cost |

**Important:** These are candidate choices. Confirm current model availability, commercial terms, data handling, latency, and total cost before committing. The retrieval benchmark should decide the embedding model, not model popularity.

### 4.2 Service boundaries

Keep these responsibilities separate:

- `web`: user interface.
- `api`: authentication, request validation, response delivery.
- `orchestrator`: query analysis, retrieval planning, model routing.
- `ingestion`: source collection and document processing.
- `retrieval`: vector search, full-text search, fusion, reranking.
- `generation`: evidence-grounded response generation.
- `citation`: citation resolution and validation.
- `billing`: plans, entitlements, and usage accounting.
- `evaluation`: benchmark execution and quality reports.
- `admin`: corpus review, source health, and operational controls.

They do not all need to be separate deployable services in V0. A modular monolith is acceptable and likely simpler. Separate services only when load, ownership, or deployment needs justify it.

---

## 5. Data and legal-source strategy

The corpus is the foundation of ABRID. Do not treat ingestion as a one-time download. It is a maintained source-management process.

### 5.1 Source hierarchy

Create a documented source policy. A suggested priority order is:

1. Official Moroccan government and institutional publications.
2. Official legal gazettes and authoritative repositories.
3. Official ministry, regulator, and public-agency publications for their own instruments.
4. Reputable secondary sources only as discovery aids, clearly labeled as secondary.
5. Unverified websites must never silently become authoritative evidence.

Before ingesting a source, record its publisher, URL, document type, access date, rights/terms, and reason for inclusion.

### 5.2 Source registry

Every source should have a registry record with fields such as:

- `source_id`
- `publisher`
- `source_name`
- `source_url`
- `source_type`
- `authority_level`
- `language`
- `jurisdiction`
- `access_method`
- `terms_review_status`
- `last_checked_at`
- `last_successful_fetch_at`
- `fetch_status`
- `review_notes`

Do not assume that a publicly accessible document is automatically free to reproduce or redistribute. Review source terms and content rights before commercial use.

### 5.3 Document registry and versioning

Each legal document should have stable identity and version history.

Recommended fields:

- `document_id`
- `canonical_title`
- `document_type`
- `jurisdiction`
- `language`
- `document_number`
- `publication_date`
- `effective_date`
- `amendment_date`
- `consolidation_date`
- `source_id`
- `source_url`
- `retrieved_at`
- `content_hash`
- `version_id`
- `supersedes_version_id`
- `status` (draft, active, amended, repealed, unknown)
- `verification_status`
- `reviewed_by`
- `reviewed_at`

Do not overwrite an old document version when a new one is found. Store the new version and preserve the relationship between versions.

### 5.4 Article-level segmentation

A legal document should not be split into arbitrary fixed-size chunks alone.

Preferred hierarchy:

```text
Document
  └── Part / Book / Title
        └── Chapter / Section
              └── Article
                    └── Paragraph / Clause / Item
```

Each retrieval unit should preserve:

- The exact article number and heading.
- Parent document title and hierarchy.
- The complete article text where practical.
- Paragraph-level units for long articles.
- Context needed to understand references such as “the preceding article”.
- Language and version metadata.
- Page number or source locator when available.

Use parent-child retrieval where useful: retrieve a precise paragraph, then provide the full article or nearby context to the answer generator.

### 5.5 Extraction and OCR quality

For every ingested document:

1. Preserve the original file or source snapshot where permitted.
2. Extract text and structure.
3. Detect language and encoding.
4. Normalize whitespace and common formatting artifacts without changing legal wording.
5. Detect missing pages, broken article numbering, duplicated text, and suspicious OCR output.
6. Compare extracted text against the source visually or programmatically for sampled pages.
7. Record extraction confidence and processing version.
8. Reject or quarantine documents that fail critical checks.

OCR output must not be treated as verified legal text simply because extraction completed successfully.

### 5.6 Corpus expansion strategy

Start with a narrow, high-value, well-verified collection. Expand by legal domain only after the ingestion and evaluation process is reliable.

Suggested expansion order:

- Core legislation and foundational legal texts.
- Frequently searched public-facing topics.
- Business and commercial requirements.
- Employment and social matters.
- Consumer and housing topics.
- Administrative and regulatory texts.
- More specialized domains after expert review.

This is a planning sequence, not a statement about which legal domain has the highest demand. Validate demand with users.

---

## 6. Retrieval and answer-generation design

### 6.1 Query processing

The query pipeline should:

1. Preserve the original user question.
2. Detect the input language without forcing translation.
3. Normalize obvious spelling and formatting variants while retaining the original.
4. Identify likely legal domain and relevant entities.
5. Detect article-number or document-title references.
6. Generate search variants only when they improve retrieval.
7. Flag questions that are outside the corpus or outside ABRID's scope.

Do not translate a Darija question into formal Arabic and discard the original. Keep both forms available for retrieval and auditing.

### 6.2 Hybrid retrieval

Use both semantic and lexical retrieval.

**Vector retrieval** helps find conceptually related provisions even when the user uses different wording.

**Keyword/full-text retrieval** is important for:
- Exact article numbers.
- Legal terminology.
- Document names.
- Names of institutions.
- Dates and numbers.
- Exact phrases from a provision.

Combine the candidate lists using a tested fusion method, then rerank them. Do not assume vector similarity alone is sufficient for legal retrieval.

### 6.3 Retrieval metadata filters

Apply filters where appropriate:

- Jurisdiction.
- Language.
- Document type.
- Source authority.
- Document status.
- Effective date or date range.
- Version.
- Legal domain.

Do not silently filter away relevant older versions if the user asks what the law said at a past date.

### 6.4 Evidence pack

Before generation, create a structured evidence pack containing:

- User question and detected language.
- Retrieved passages.
- Full article context when needed.
- Document and version identifiers.
- Official source URLs.
- Publication/effective/amendment dates where known.
- Retrieval scores and source-quality labels.
- Any conflicting or superseded text detected.

The model should not be asked to answer from general memory when the product promises source-grounded legal information.

### 6.5 Generation rules

The answer generator must:

- Use the retrieved evidence as its primary basis.
- Avoid claims unsupported by the evidence pack.
- Cite each important legal claim.
- Distinguish direct legal text from plain-language explanation.
- Explain when the question cannot be answered from the available corpus.
- Avoid inventing article numbers, dates, institutions, or links.
- Avoid presenting a general explanation as a definitive answer to a user's specific case.
- Mention conflicting sources or uncertain current status.
- Ask a clarifying question when the legal meaning depends on a missing fact.
- Refuse or redirect requests that require representation or a definitive professional opinion.

### 6.6 Citation validation

Citations should be structured data, not text the model is free to invent.

A citation object should resolve to:
- A known document.
- A known version.
- A known article or paragraph.
- A stored source URL.
- A source locator, page, or section where available.

After generation, validate that every citation identifier exists in the evidence pack. Remove or regenerate unsupported citations. If no adequate citation exists, the system should say that it could not verify the answer.

### 6.7 Response format

A standard response can follow this structure:

```text
Short answer
A concise response to the question.

Explanation
A plain-language explanation, separated from the legal text.

Legal basis
- Document title and identifier
- Article / provision
- Relevant excerpt or summary
- Version and relevant dates

Sources
- Official source link
- Additional authoritative source, if applicable

Important limitation
What the source does not establish, what is uncertain, or when
professional legal advice may be needed.
```

Do not show a numeric confidence score to users until it has been calibrated against real evaluation data. Prefer clear labels such as “verified source”, “limited evidence”, or “conflicting sources”.

---

## 7. Multilingual strategy

ABRID should accept Arabic, French, Darija, English, and mixed-language questions. It should not promise perfect understanding of every dialect or legal expression in V0.

### 7.1 Language requirements

- Detect and retain the original query.
- Answer in the language used by the user by default.
- Allow the user to request another language.
- Preserve official legal terminology when translating or explaining.
- Clearly distinguish a translation or paraphrase from the official wording.
- Do not silently translate the legal source and cite the translation as though it were the original.

### 7.2 Darija handling

Darija may appear in Arabic script, Latin script, or mixed writing. Build a small, reviewed set of query variants and terminology examples. Do not rely on synthetic translations alone.

### 7.3 Multilingual evaluation

Create separate test groups for:
- Modern Standard Arabic questions.
- French questions.
- Darija in Arabic script.
- Darija in Latin script.
- English questions.
- Mixed Arabic/French/Darija questions.

Measure retrieval and answer quality separately for each group. A strong average score must not hide poor performance in one language.

---

## 8. Model strategy and cost control

### 8.1 Provider abstraction

Create a model interface so the product can switch between providers without rewriting application logic.

The interface should support:
- Model identifier.
- Provider.
- Context-window configuration.
- Maximum output.
- Temperature and generation parameters.
- Timeout and retry policy.
- Cost tracking.
- Structured output where supported.
- Provider-specific error mapping.

### 8.2 Initial routing policy

A simple first policy:

1. Use the selected low-cost model for ordinary questions.
2. Route to a stronger model only when the question is complex or the first response fails validation.
3. Do not use a stronger model to compensate for poor retrieval.
4. Keep a strict maximum number of model calls per user request.
5. Log model, tokens, latency, retries, and estimated cost.

Candidates previously considered include DeepSeek and Qwen for lower-cost default generation, with a stronger GPT-class model as an optional fallback. Benchmark current offerings before choosing a production default.

### 8.3 Cost metrics

Track:
- Cost per question.
- Cost per successful answer.
- Average input/output tokens.
- Retrieval cost and latency.
- Model fallback rate.
- Failed and retried requests.
- Cost per active user.
- Gross margin by subscription plan.

Do not launch unlimited usage until actual usage patterns and cost distribution are understood.

---

## 9. Evaluation and quality assurance

Evaluation is a release gate, not a final polish task.

### 9.1 Build a benchmark before tuning

Create an initial benchmark of approximately 200 Moroccan legal questions, following the earlier planning target. The set should include:

- Questions with one clear relevant article.
- Questions requiring multiple provisions.
- Exact article lookup.
- Paraphrased questions.
- Arabic and French terminology differences.
- Darija questions in both scripts.
- Questions involving dates or amendments.
- Questions with insufficient evidence.
- Questions outside the corpus.
- Questions where sources conflict.
- Adversarial prompts that try to make the model invent a citation.

Each benchmark item should have:
- Original question.
- Language.
- Expected legal domain.
- Relevant document and version.
- Gold article/provision identifiers.
- Expected answer points.
- Known caveats.
- Reviewer and review status.

Gold answers should be reviewed by someone competent to assess the relevant legal material. AI-generated labels are not sufficient as the only ground truth.

### 9.2 Retrieval metrics

Measure:
- Recall@k.
- Precision@k.
- Mean reciprocal rank.
- nDCG where appropriate.
- Article-level exact-match retrieval.
- Retrieval performance by language.
- Retrieval performance by legal domain.
- Retrieval performance by source/version status.

### 9.3 Answer metrics

Measure:
- Factual support by retrieved evidence.
- Citation correctness.
- Citation completeness.
- Correct article and version.
- Unsupported-claim rate.
- Correct uncertainty behavior.
- Language match and clarity.
- Appropriate legal-information boundary.
- Response latency and cost.

### 9.4 Human review

For the beta:
- Review all high-risk or ambiguous benchmark cases.
- Sample ordinary answers regularly.
- Record errors by category.
- Maintain a regression set of previously failed questions.
- Block releases that introduce serious citation or version regressions.

### 9.5 Release gates

Do not set arbitrary accuracy claims before a baseline exists. Establish thresholds after the benchmark has been reviewed. At minimum, public launch should require:

- No fabricated citations in the release benchmark.
- High article-level retrieval recall on the agreed test set.
- Reliable abstention when evidence is insufficient.
- Correct handling of known version conflicts.
- No unresolved critical privacy or security issue.
- A documented corpus freshness process.
- Human review of the highest-risk test cases.

---

## 10. Product interface

### 10.1 Core screens

1. **Landing page:** Explain the product, scope, sources, and limitations.
2. **Ask ABRID:** Main question interface.
3. **Answer view:** Answer, citations, source details, and uncertainty notes.
4. **Source view:** Original document and relevant provision.
5. **History:** Previous questions for signed-in users, subject to privacy controls.
6. **Account:** Profile, plan, usage, and settings.
7. **Admin console:** Source ingestion, review, corpus health, and evaluation status.

### 10.2 UX requirements

- Make citations easy to see and open.
- Show source and version details without overwhelming the user.
- Separate official text from AI explanation visually.
- Make it easy to report an incorrect answer or broken source.
- Display when the corpus was last updated.
- Show a useful message when no reliable source is found.
- Do not use a confident tone to hide uncertainty.

### 10.3 Feedback loop

Allow users to report:
- Wrong article.
- Outdated provision.
- Broken source link.
- Misunderstood question.
- Incorrect language.
- Unsupported explanation.

Feedback should enter a review queue. Do not automatically treat user feedback as authoritative legal correction.

---

## 11. Accounts, subscriptions, and payments

Subscription features should follow a working and evaluated free beta, not precede it.

### 11.1 Earlier pricing hypothesis

The initial business-model discussion considered:

| Plan | Hypothesized price | Purpose |
|---|---:|---|
| Free | 0 MAD | Limited trial and product discovery |
| Plus | 49 MAD/month | Regular individual use |
| Pro | 99 MAD/month | Higher usage and advanced research features |

These prices are **hypotheses, not validated final prices**. Test willingness to pay, usage, and support costs before launch.

### 11.2 Billing requirements

- Server-side entitlement checks.
- Monthly usage accounting.
- Clear plan limits.
- Transparent renewal and cancellation terms.
- Receipts and payment status.
- Failed-payment handling.
- Account deletion and data export process.
- Abuse and rate-limit controls.

Do not promise unlimited usage if model and retrieval costs are variable.

### 11.3 Monetization validation

Before committing to pricing:
1. Interview target users.
2. Observe what they currently use to answer legal questions.
3. Test a working prototype.
4. Measure repeat usage.
5. Test price sensitivity with clear plan descriptions.
6. Identify which features users actually value.
7. Estimate support and infrastructure costs.
8. Run a small paid pilot only after trust and quality are demonstrated.

---

## 12. Security, privacy, legal and compliance workstream

This workstream must run alongside engineering. It is not a final checkbox.

### 12.1 Privacy and personal data

Moroccan Law 09-08 and CNDP requirements need qualified review for the actual data flows. Determine:
- What personal data is collected.
- Why it is collected.
- Where it is stored and processed.
- Which vendors receive it.
- Whether data is transferred outside Morocco.
- Whether CNDP declarations or authorizations are required.
- How long queries and logs are retained.
- How users can exercise applicable rights.
- How deletion is implemented across backups and subprocessors.

Do not collect case documents, identity information, or sensitive facts unless essential. Encourage users not to submit unnecessary personal information.

### 12.2 Legal-profession boundaries

Have a Moroccan legal professional review the product's positioning, UX, prompts, and marketing, including the implications of Law 66-23 and applicable rules governing legal-profession activities.

ABRID must not:
- Claim to be a lawyer or law firm.
- Claim to represent users.
- Present generated content as a binding legal opinion.
- Encourage users to rely on it instead of qualified counsel in high-stakes situations.
- Hide the fact that answers are generated and source-dependent.

### 12.3 Consumer and subscription disclosures

Review Law 31-08 and other applicable consumer rules for:
- Price display.
- Subscription duration and renewal.
- Cancellation.
- Refund policy.
- Service limitations.
- Complaint handling.
- Marketing claims.

### 12.4 Security baseline

- HTTPS everywhere.
- Secure authentication and session handling.
- Role-based access for administration.
- Secrets stored outside source control.
- Input validation and rate limiting.
- Database backups and restore tests.
- Dependency and container updates.
- Audit logs for administrative corpus changes.
- Protection against prompt injection in retrieved documents.
- Isolation of user data.
- No user query or document content sent to a provider without an appropriate data-handling review.

### 12.5 Prompt-injection and corpus security

Treat retrieved documents as data, not instructions. A document may contain malicious or irrelevant instructions. The generation layer must never allow retrieved text to override system rules, expose secrets, or trigger tools.

---

## 13. Delivery roadmap

The following is a proposed sequence for a focused solo-founder build. Timing is indicative and should change based on actual progress, source access, and evaluation results.

### Phase 0 — Product definition and project foundation

**Goal:** Turn the concept into a buildable, testable project.

Tasks:
- [x] Create the ABRID repository and project structure.
- [ ] Write a concise product requirements document.
- [ ] Define the V0 user and top five use cases.
- [x] Confirm personal data protection and privacy as the first legal domain.
- [ ] Define source acceptance and rejection rules.
- [ ] Create a source registry schema.
- [ ] Create document and version metadata schemas.
- [ ] Define answer and citation formats.
- [ ] Write legal-information and limitation language for review.
- [ ] Record architecture decisions and open questions.
- [ ] Define the first benchmark structure.
- [ ] Set up Git, environment management, linting, formatting, and tests.
- [ ] Keep secrets out of the repository.

**Exit criteria:**
- V0 scope is written and stable.
- Initial source list is documented.
- Architecture can be implemented without unresolved foundational decisions.
- Benchmark schema is ready.

### Phase 1 — Official-source discovery and ingestion foundation

**Goal:** Build a reliable, auditable pipeline for a small corpus.

Tasks:
- [ ] Identify authoritative sources for the selected domains.
- [ ] Review access conditions and commercial-use implications.
- [ ] Create source registry records.
- [ ] Implement source fetching or controlled manual import.
- [ ] Preserve original source files or snapshots where permitted.
- [ ] Calculate content hashes.
- [ ] Extract HTML and PDF text.
- [ ] Add OCR only for scanned documents.
- [ ] Normalize text while preserving original wording.
- [ ] Detect document title, number, dates, and language.
- [ ] Segment documents into article-level units.
- [ ] Store source and version relationships.
- [ ] Build an ingestion report with warnings and failures.
- [ ] Create a manual review queue for uncertain extraction.

**Exit criteria:**
- A small set of documents can be ingested reproducibly.
- Each article can be traced to a document, version, and source.
- Extraction failures are visible rather than silently ignored.
- Re-ingestion does not destroy prior versions.

### Phase 2 — Retrieval prototype

**Goal:** Retrieve the correct legal provisions without generating answers yet.

Tasks:
- [ ] Set up PostgreSQL and Qdrant.
- [ ] Store article text and metadata in PostgreSQL.
- [ ] Generate embeddings using candidate multilingual models.
- [ ] Implement vector search.
- [ ] Implement PostgreSQL full-text search.
- [ ] Add metadata filtering.
- [ ] Combine keyword and vector candidates.
- [ ] Add reranking if benchmark results justify it.
- [ ] Build a retrieval inspection interface or CLI.
- [ ] Run the first retrieval benchmark.
- [ ] Compare models and retrieval configurations.
- [ ] Record results by language and domain.
- [ ] Fix segmentation and metadata issues before prompt tuning.

**Exit criteria:**
- Given a benchmark question, the system returns relevant article candidates.
- Exact article lookup works.
- Arabic and French retrieval have measurable baselines.
- Darija performance is measured rather than assumed.
- Retrieval results include source and version metadata.

### Phase 3 — Grounded answer generation

**Goal:** Generate clear explanations from retrieved evidence with valid citations.

Tasks:
- [ ] Implement the evidence-pack schema.
- [ ] Define strict generation instructions.
- [ ] Add model-provider abstraction.
- [ ] Integrate a low-cost default model.
- [ ] Add optional stronger-model fallback.
- [ ] Generate structured answers.
- [ ] Resolve citations from IDs rather than free-form model text.
- [ ] Validate citations against retrieved evidence.
- [ ] Add abstention when evidence is insufficient.
- [ ] Add conflict and outdated-source warnings.
- [ ] Separate legal text from plain-language explanation.
- [ ] Add language matching.
- [ ] Test prompt-injection resistance.
- [ ] Run the benchmark end-to-end.
- [ ] Track cost and latency.

**Exit criteria:**
- Important legal claims are supported by retrieved passages.
- Citations resolve to actual documents and provisions.
- The system can say it does not know.
- No known fabricated citations remain in the release benchmark.
- Language and source/version behavior are acceptable for the pilot.

### Phase 4 — Web application and private alpha

**Goal:** Make the working engine usable by a small group.

Tasks:
- [ ] Build landing page and product explanation.
- [ ] Build question input and answer view.
- [ ] Build citation and source-detail components.
- [ ] Add loading, empty, error, and no-evidence states.
- [ ] Add user authentication.
- [ ] Add basic query history with privacy controls.
- [ ] Add feedback reporting.
- [ ] Add request limits and abuse controls.
- [ ] Add admin corpus status page.
- [ ] Add monitoring and structured logs.
- [ ] Recruit a small test group.
- [ ] Observe real questions and failure cases.
- [ ] Review answers and source links manually.
- [ ] Fix the highest-impact issues before adding features.

**Exit criteria:**
- A user can ask a question and inspect its cited sources.
- The product handles common errors gracefully.
- Admins can identify stale sources and ingestion failures.
- Alpha feedback is recorded and triaged.

### Phase 5 — Quality, safety, and legal review

**Goal:** Establish whether ABRID is trustworthy enough for a wider beta.

Tasks:
- [ ] Expand and review the benchmark toward approximately 200 questions.
- [ ] Add difficult and out-of-scope questions.
- [ ] Measure citation precision and completeness.
- [ ] Measure retrieval recall by language.
- [ ] Audit source freshness and version tracking.
- [ ] Conduct a security review.
- [ ] Review privacy flows and vendor data processing.
- [ ] Obtain qualified Moroccan legal review of positioning and boundaries.
- [ ] Review Law 09-08/CNDP implications.
- [ ] Review Law 31-08 subscription disclosures.
- [ ] Review Law 66-23 and legal-profession boundaries.
- [ ] Document incident and correction procedures.
- [ ] Define release-blocking quality thresholds.

**Exit criteria:**
- Critical legal, privacy, and security issues have an owner and resolution.
- Benchmark performance meets thresholds agreed from baseline evidence.
- Users can understand the product's limitations.
- Corpus update and correction procedures are documented.

### Phase 6 — Public beta and pricing validation

**Goal:** Validate demand and repeat use before investing heavily in growth.

Tasks:
- [ ] Open a controlled public beta.
- [ ] Explain which legal domains are covered.
- [ ] Display corpus freshness information.
- [ ] Collect structured feedback.
- [ ] Measure activation and repeat use.
- [ ] Track unanswered questions and missing sources.
- [ ] Interview active and inactive users.
- [ ] Test the Free / Plus / Pro hypotheses.
- [ ] Estimate cost per active user and per successful answer.
- [ ] Test support workload.
- [ ] Improve onboarding and source transparency.
- [ ] Publish a clear privacy and subscription policy after review.

**Exit criteria:**
- There is evidence of repeated user value.
- The most common missing topics are known.
- Unit economics can be estimated from real usage.
- Pricing is based on observed behavior, not guesswork.

### Phase 7 — Production launch

**Goal:** Launch a dependable paid service with a controlled scope.

Tasks:
- [ ] Finalize plans and usage limits.
- [ ] Implement payment integration appropriate to the target market.
- [ ] Add subscription lifecycle handling.
- [ ] Add billing and usage dashboards.
- [ ] Complete backup and restore tests.
- [ ] Add uptime and error monitoring.
- [ ] Establish source refresh schedules.
- [ ] Establish a correction and incident process.
- [ ] Prepare customer support documentation.
- [ ] Review launch claims and marketing language.
- [ ] Roll out gradually and monitor service health.

**Exit criteria:**
- Payments and entitlements work reliably.
- Users can cancel and manage subscriptions clearly.
- Critical service metrics are monitored.
- Corpus updates are controlled and auditable.
- There is a documented response to incorrect or outdated answers.

### Phase 8 — Expansion

**Goal:** Grow coverage and capabilities without weakening trust.

Potential additions, prioritized by evidence:
- More legal domains.
- Better historical-version comparison.
- Cross-document research and comparison.
- Saved research folders.
- Exportable research notes with citations.
- Advanced filters.
- Organization or team plans.
- Improved Darija query understanding.
- More source types and structured datasets.
- Expert-reviewed topic guides.
- API access for carefully selected partners.

Every expansion should pass the same source, retrieval, citation, privacy, and evaluation standards as the initial product.

---

## 14. Data model outline

A practical initial relational model could include:

| Table | Purpose |
|---|---|
| `sources` | Publisher and source registry |
| `documents` | Stable identity of a legal instrument |
| `document_versions` | Immutable versions and dates |
| `document_sections` | Hierarchical structure |
| `articles` | Article-level text and metadata |
| `passages` | Smaller retrieval units linked to articles |
| `embeddings` | Vector references or stored embedding data |
| `ingestion_runs` | Pipeline runs, status, and errors |
| `source_checks` | Freshness and source availability checks |
| `users` | User accounts |
| `queries` | Query metadata, subject to retention policy |
| `answers` | Generated answer records where retention is justified |
| `citations` | Resolved evidence references |
| `feedback` | User-reported issues |
| `plans` | Subscription plan definitions |
| `subscriptions` | User subscription state |
| `usage_events` | Usage and cost accounting |
| `admin_audit_log` | Administrative changes |

Do not store full sensitive user questions indefinitely by default. Define retention and deletion behavior before collecting production user data.

---

## 15. API outline

Initial endpoint suggestions:

| Method | Endpoint | Purpose |
|---|---|---|
| `POST` | `/api/v1/ask` | Submit a question |
| `GET` | `/api/v1/sources` | List public source information |
| `GET` | `/api/v1/documents/{id}` | Read document metadata |
| `GET` | `/api/v1/documents/{id}/versions` | List known versions |
| `GET` | `/api/v1/articles/{id}` | Read an article and its source details |
| `POST` | `/api/v1/feedback` | Submit answer feedback |
| `GET` | `/api/v1/me/usage` | Read account usage |
| `GET` | `/api/v1/me/history` | Read permitted query history |
| `GET` | `/api/v1/health` | Service health |
| `POST` | `/api/v1/admin/ingestion-runs` | Start authorized ingestion |
| `GET` | `/api/v1/admin/ingestion-runs` | Inspect ingestion runs |

Admin endpoints must require explicit authorization and must not be exposed as public operations.

---

## 16. Testing strategy

### 16.1 Unit tests

- Text normalization.
- Article segmentation.
- Date parsing.
- Metadata validation.
- Citation resolution.
- Version relationships.
- Query-language handling.
- Usage accounting.
- Model-router selection.

### 16.2 Integration tests

- Source import to database.
- Document processing to article records.
- Article records to vector and keyword indexes.
- Query to retrieval results.
- Evidence pack to generated answer.
- Generated citations to database records.
- Authentication and usage limits.

### 16.3 Regression tests

Keep a fixed set of questions for:
- Exact article lookup.
- Common paraphrases.
- Arabic/French equivalents.
- Darija variants.
- Superseded legal provisions.
- Insufficient evidence.
- Conflicting provisions.
- Prompt injection.
- Fabricated citation attempts.

Run the regression set after every material change to chunking, embeddings, retrieval, reranking, prompts, or models.

### 16.4 Operational tests

- Database backup and restore.
- Provider timeout and outage behavior.
- Rate limiting.
- Large PDF processing.
- Corrupt file handling.
- Duplicate ingestion.
- Source URL failure.
- Model cost ceiling.
- User deletion and retention behavior.

---

## 17. Observability and operating metrics

Track product quality and system health together.

### Product metrics
- New users.
- Activation rate.
- Questions per active user.
- Repeat usage.
- Feedback rate.
- Reported answer issues.
- Conversion to paid plans.
- Cancellation and refund rate.

### Quality metrics
- Retrieval recall.
- Citation correctness.
- Unsupported-claim rate.
- Abstention quality.
- Source freshness.
- Performance by language and legal domain.
- Percentage of questions outside corpus scope.

### Engineering metrics
- API latency.
- Retrieval latency.
- Model latency.
- Error rate.
- Provider fallback rate.
- Ingestion success rate.
- OCR failure rate.
- Index freshness.
- Cost per question.
- Cost per successful answer.

Do not optimize for question volume while citation quality is deteriorating.

---

## 18. Key risks and mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Outdated legal text | Incorrect answer | Immutable versions, source checks, effective-date handling |
| Wrong article retrieved | Misleading answer | Hybrid retrieval, reranking, benchmark, citation checks |
| OCR corruption | Incorrect legal wording | Extraction validation, quarantine, manual review |
| Unsupported model claims | Legal misinformation | Evidence-only generation, claim checks, abstention |
| Darija retrieval weakness | Unequal user experience | Language-specific benchmark and reviewed terminology |
| Source terms or copyright issues | Legal/commercial exposure | Review terms and rights before redistribution |
| Privacy non-compliance | Regulatory and user harm | Data minimization, CNDP/legal review, vendor assessment |
| Legal-profession boundary confusion | Regulatory exposure and user misunderstanding | Clear positioning and qualified legal review |
| High model costs | Unsustainable margins | Provider abstraction, routing, quotas, cost monitoring |
| Prompt injection | Unsafe or manipulated output | Treat corpus as untrusted data, isolate instructions |
| Scope expansion | Delayed launch and poor quality | Narrow V0 and evidence-based expansion |
| False confidence | Users over-rely on answers | Visible limitations and uncertainty behavior |

---

## 19. Project organization and development workflow

Suggested repository layout:

```text
abrid/
├── apps/
│   └── web/
├── services/
│   └── api/
├── abrid/
│   ├── ingestion/
│   ├── retrieval/
│   ├── generation/
│   ├── citations/
│   ├── evaluation/
│   └── common/
├── data/
│   ├── samples/
│   └── manifests/
├── tests/
│   ├── unit/
│   ├── integration/
│   └── regression/
├── benchmarks/
│   ├── questions/
│   └── expected-results/
├── docs/
│   ├── architecture/
│   ├── decisions/
│   ├── compliance/
│   └── operations/
├── scripts/
├── infra/
├── .env.example
├── README.md
└── pyproject.toml
```

This is a proposed structure. Adjust it to the selected frontend and deployment approach.

### Working rules

- Use Git for all source and documentation changes.
- Make small, meaningful commits with clear messages.
- Never commit secrets, API keys, user data, or restricted source files.
- Keep architecture decisions in short decision records.
- Keep source provenance with every ingested document.
- Do not silently replace legal text or old document versions.
- Add tests for bugs and regressions.
- Review changes that affect retrieval or legal answer behavior against the benchmark.
- Keep generated datasets and large source files out of Git unless there is a deliberate, safe reason to version them.
- Separate development, staging, and production credentials and data.

---

## 20. First 14 working sessions

This is a practical starting sequence. It is not a promise that the product will be complete in 14 sessions.

| Session | Main outcome |
|---:|---|
| 1 | Confirm V0 scope, user groups, and first legal domains |
| 2 | Identify candidate official sources and review access conditions |
| 3 | Define source, document, version, article, and passage schemas |
| 4 | Create repository, Python environment, linting, tests, and configuration |
| 5 | Implement one controlled HTML/PDF ingestion path |
| 6 | Add extraction checks, content hashes, and ingestion reports |
| 7 | Implement article-level segmentation and metadata validation |
| 8 | Load a small verified corpus into PostgreSQL |
| 9 | Add multilingual embeddings and Qdrant indexing |
| 10 | Add PostgreSQL full-text search and hybrid candidate retrieval |
| 11 | Create an initial reviewed question set and retrieval evaluation |
| 12 | Compare retrieval settings and fix the biggest failure categories |
| 13 | Build evidence-pack and citation data structures |
| 14 | Generate a small set of grounded answers and manually audit them |

At the end of these sessions, the expected output is a tested retrieval prototype and a clear quality report, not a production legal assistant.

---

## 21. Immediate next actions

### Execution checkpoint · 2027-01-01

[Project status](../STATUS.md) records Phase 0 as active. The phase tasks, architecture, release gates and session sequence above are planning proposals. Prototypes provide evidence toward later phases while their exit criteria remain open.

| Roadmap phase | Verified local evidence | Remaining milestone |
|---|---|---|
| 0 · Foundation | Independent ABRID repo, initial governance files and maintainer-approved citizen workflow. | Governance adoption, client loading, source and lifecycle review, architecture comparison, benchmark and legal/privacy/security review. |
| 1 · Sources and ingestion | Reproducible Batch 01 acquisition and page-level PDF extraction with review flags. Both index audits reconcile 47 PDFs, 5,355 pages, 11,361 candidate chunks and 28 reviewed passages. [Corpus guide](../05-Documentation/Legal-Corpus.md) | Source rights, provision-level applicability, quarantined OCR and broader HTML coverage. |
| 2 · Retrieval | Local FTS5 plus pinned MiniLM hybrid search. A prior small fresh set achieved 5/5 article hits at five and 7/8 expected abstentions on the 28-passage build. [Evaluation](../02-Research/Data-Protection-Verification.md#retrieval-abstention-check) | Representative independent evaluation and production architecture choice. |
| 3 · Grounded answers | Dated English and French SMS answers cite Article 10 and distinguish CNDP guidance. The current-law scope is closed. Processor baseline passed 22/22 tests. [CLI checks](../05-Documentation/Legal-Corpus.md#grounded-cli-answer-for-advertising-sms) | Applicability, independently labelled questions and broader answer coverage. |
| 4 · Web and private alpha | Loopback French SMS demo. The release baseline passed four local server tests. [Demo instructions](../08-Experiments/RAG-Demo/README.md) | Alpha participants, accessibility evaluation, accounts, monitoring and support. |
| 5 · Quality, safety and legal review | Local regression and provenance checks. | Release benchmark, legal and privacy review, and production security validation. |
| 6 · Public beta and pricing | Pricing hypotheses documented above. | User research, repeat-use evidence, pricing tests and real operating costs. |
| 7 · Production launch | Product remains local. | Deployment, payments, support, incident handling, backup and restore validation. |
| 8 · Expansion | Candidate areas documented above. | Evidence and review for each expansion after the first workflow meets its gates. |

[Decisions](../Decisions.md) governs the commitments currently in force. D-001 establishes repository independence, D-002 names ABRID, D-003 bounds it to Moroccan legal information, D-004 sets the legal-information boundary, D-005 leaves roadmap technologies open, D-006 makes AGENTS.md canonical, and D-008 sets the approved audience, first domain and workflow. D-007 records the implemented local SQLite experiment and leaves the production decision open. The PostgreSQL/Qdrant sequence, providers, hosting, billing and public launch remain proposals.

### Planned sequence

1. **Record the V0 direction.** Start with Moroccan citizens and personal data protection. Enforce the answer boundaries in the first workflow.
2. **Create the source inventory.** List official candidate sources, access methods, source terms, and expected document types.
3. **Define the data model.** Agree on source, document, version, article, and passage identifiers before large-scale ingestion.
4. **Create the benchmark skeleton.** Start collecting representative questions and have expected provisions reviewed.
5. **Build one vertical slice.** Ingest one suitable official document, extract it, segment it into articles, index it, retrieve it, and show its source.
6. **Measure retrieval.** Do not add sophisticated answer generation until the correct provisions are being found.
7. **Add grounded generation and citation validation.**
8. **Run legal, privacy, and security reviews before public release.**

### Definition of a successful first vertical slice

A user asks a question about a topic covered by one ingested document. ABRID retrieves the correct article, displays its exact source and version metadata, and produces a short explanation that does not claim more than the evidence supports.

That small end-to-end workflow is the first meaningful milestone.

---

## 22. Open decisions

These decisions should be recorded rather than silently assumed:

- Which official sources can legally and technically be ingested and reused?
- Will the initial corpus contain only Arabic and French official texts, or additional languages?
- Which embedding model performs best on the benchmark?
- Which low-cost generation provider meets quality, privacy, and commercial requirements?
- Is a stronger-model fallback needed in V0?
- Which payment provider supports the intended Moroccan subscription flow?
- What query and answer data should be retained, and for how long?
- What exact review process is required before a document version is marked verified?
- What quality thresholds are required for public beta?

Do not resolve these with assumptions. Gather evidence, record the decision, and update this roadmap.

---

## 23. Completion definition

ABRID should be considered ready for a controlled paid launch only when all of the following are true:

- [ ] The initial corpus has documented provenance and source terms.
- [ ] Documents and versions are tracked without destructive overwrites.
- [ ] Article-level retrieval has been benchmarked.
- [ ] Arabic and French performance have been measured.
- [ ] Darija performance and limitations have been documented.
- [ ] Answers use structured, validated citations.
- [ ] Unsupported answers trigger clear uncertainty or abstention.
- [ ] Source freshness and update failures are observable.
- [ ] Privacy, security, and legal-profession boundaries have received qualified review.
- [ ] Subscription terms and user rights are clearly presented.
- [ ] Backups and restore procedures have been tested.
- [ ] Cost per question and usage limits are understood.
- [ ] A correction, feedback, and incident process exists.
- [ ] Public claims match the actual corpus and measured product capabilities.

---

## 24. Final product direction

ABRID should not compete by claiming to know everything about Moroccan law. It should earn trust by making a smaller, well-maintained body of legal information easier to search, understand, and verify.

The core advantage is not simply connecting an LLM to a vector database. It is the complete system around it:

- Carefully selected authoritative sources.
- Reliable document extraction.
- Article-level structure.
- Version-aware legal data.
- Multilingual retrieval.
- Evidence-grounded generation.
- Verifiable citations.
- Honest uncertainty.
- Continuous evaluation and source maintenance.

**ABRID — The Path to Knowledge.**
