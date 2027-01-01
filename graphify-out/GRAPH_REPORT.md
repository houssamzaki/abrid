# Graph Report - Abrid  (2027-01-01)

## Corpus Check
- 149 files · ~92,788 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 19 file(s) not represented in the graph (top: .csv 6, .jsonl 6, (none) 5)

## Summary
- 539 nodes · 1249 edges · 25 communities (22 shown, 3 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 59 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `041fbdef`
- Check for source changes after this commit. Generated graph and handoff updates can follow the indexed source snapshot.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Document Processor & Legal Retrieval Pipeline
- Governance, Decisions & Backlog
- Roadmap, Legal Research & Vault Structure
- Local RAG Server & Hybrid Mark Scripts
- Presentations & Render Pipeline
- Corpus Docs, Brand & Web Experiments
- Alwayzz React Prototype
- Brand Identity SVG Generator
- SMS Answer Grounding Tests
- ABRID merge-readiness checklist
- Brand PNG PowerShell Renderer
- Advertising SMS vertical-slice specification
- Brand Font Export Script
- abrid-hybrid-v2.py
- ABRID Phase 0 security threat model
- Grounded answer user experience
- French citizen question evaluation
- Article 10 applicability and sectoral review
- Phase 0 legal obligations and source-rights register
- Official Moroccan source inventory
- Legal document provenance and lifecycle
- Phase 0 governance and client instruction audit
- abrid-lock-render.ps1
- abrid-png.ps1

## God Nodes (most connected - your core abstractions)
1. `ABRID Master Vault Index (INDEX.md)` - 43 edges
2. `ABRID Backlog (Backlog.md)` - 36 edges
3. `ABRID Agent Handoff (HANDOFF.md)` - 33 edges
4. `ABRID Project Status (STATUS.md)` - 32 edges
5. `ABRID Decision Log (Decisions.md)` - 26 edges
6. `digest()` - 24 edges
7. `ABRID Legal Corpus and Retrieval Guide` - 23 edges
8. `freeze()` - 21 edges
9. `jsontext()` - 21 edges
10. `ABRID Start Here Entry Point (START-HERE.md)` - 21 edges

## Surprising Connections (you probably didn't know these)
- `Backup, recovery and deletion` --references--> `audit()`  [INFERRED]
  03-Architecture/Deployment-and-Observability.md → 04-Development/Document-Processor/verify.py
- `Edition-Scoped SMS Citation and Abstention Contract` --references--> `answer()`  [EXTRACTED]
  03-Architecture/SMS-Vertical-Slice.md → 04-Development/Document-Processor/answer.py
- `French Candidate Retrieval and Answer Results` --references--> `answer()`  [EXTRACTED]
  08-Experiments/Retrieval/French-Citizen-Evaluation.md → 04-Development/Document-Processor/answer.py
- `Frozen French Citizen Question Candidate Set` --references--> `evaluate()`  [EXTRACTED]
  08-Experiments/Retrieval/French-Citizen-Evaluation.md → 04-Development/Document-Processor/evaluate.py
- `French Decree 2-09-165 Two-Column OCR Verification` --references--> `column_regions()`  [EXTRACTED]
  02-Research/Data-Protection-Verification.md → 04-Development/Document-Processor/ocr_sample.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Advertising SMS Grounded-Answer Vertical Slice** — 01_roadmap_abrid_product_and_engineering_roadmap_sms_use_case, 02_research_data_protection_verification_law_09_08_art_10, 02_research_data_protection_verification_cndp_guidance, 05_documentation_legal_corpus_grounded_sms_cli, 05_documentation_legal_corpus_sms_boundary_checks, 05_documentation_legal_corpus_french_sms_demo [EXTRACTED 1.00]
- **Offline French SMS Legal Demo Runtime Pipeline** — 08_experiments_rag_demo_readme_server, 08_experiments_rag_demo_readme_french_legal_demo, 08_experiments_web_readme_landing_page_repo, 04_development_readme_document_processor, 08_experiments_retrieval_readme_sqlite_indexes [EXTRACTED 1.00]
- **M0 Governance Baseline (Five Root Files)** — agents_policy_doc, status_doc, decisions_log_doc, conventions_doc, backlog_doc, backlog_abr_001, status_milestone_m0 [EXTRACTED 1.00]
- **Moroccan Data-Protection Legal Verification Corpus** — 02_research_data_protection_verification_law_09_08, 02_research_data_protection_verification_decree_2_09_165, 02_research_data_protection_verification_law_09_08_art_10, 02_research_data_protection_verification_cndp_guidance, 02_research_data_protection_verification_draft_053_26, 02_research_data_protection_verification_law_31_08_art_23_24 [EXTRACTED 1.00]
- **Presentations Reproducible Deck-Build Asset Pipeline** — 07_resources_presentations_readme_decks, 07_resources_presentations_readme_deck_build, 07_resources_presentations_readme_deck_assets, 07_resources_brand_readme_assets_hub, 08_experiments_web_readme_screenshots [EXTRACTED 1.00]
- **Advertising SMS First Vertical Slice (Law 09-08 Art. 10)** — decisions_d_007, decisions_d_008, backlog_abr_004, backlog_abr_008, backlog_abr_009, handoff_french_sms_demo, handoff_sms_boundary_draft_053_26, status_french_sms_milestone, index_core_pipeline, index_retrieval_evals [EXTRACTED 1.00]
- **Vault Reorganization, Canonical Layout & Graphify Navigation** — reorg_plan_doc, reorg_plan_type_home_mapping, reorg_plan_exceptions_e1_e7, conventions_repo_structure, handoff_reorg_prototypes, index_doc, start_here_doc, agents_graphify_knowledge_graph, index_knowledge_graph_assets [EXTRACTED 1.00]
- **ABRID Vault Reorganization, Provenance & Graphify Integration** — 00_overview_folder_map_top_level_structure, 00_overview_folder_map_immutable_legal_provenance, 06_logs_changelog_reorg_safety_git_prep, 06_logs_changelog_reorg_workspace_consolidation, 06_logs_changelog_reorg_graphify_integration [INFERRED 0.95]
- **River Bend + Parallel Brand & SVG Loader Family** — 07_resources_brand_readme_river_bend, 07_resources_brand_readme_river_parallel_v1, 07_resources_brand_readme_river_parallel_v2, 08_experiments_web_brand_showcase_index_page, 08_experiments_web_brand_showcase_loader_component, 08_experiments_web_loader_versions_two_element_abrid_loader_component [INFERRED 0.95]

## Communities (25 total, 3 thin omitted)

### Community 0 - "Document Processor & Legal Retrieval Pipeline"
Cohesion: 0.06
Nodes (34): acquire(), main(), OfficialRedirect, answer(), marketing_intent(), csvtext(), digest(), freeze() (+26 more)

### Community 1 - "Governance, Decisions & Backlog"
Cohesion: 0.09
Nodes (63): 00-Overview Index, Relational Data Model (18 Tables) & REST API v1 Outline, ABRID Product & Engineering Roadmap, Proposed Modular RAG System Architecture, 01-Roadmap Index, Business assumptions and validation framework, Evidence and pending decisions, Data-Protection Edition Verification (+55 more)

### Community 2 - "Roadmap, Legal Research & Vault Structure"
Cohesion: 0.05
Nodes (56): ABRID Folder Map & Naming Rules, Vault Placement & Naming Rules, Top-Level Vault Folder Structure (00-Overview to 09-Archive & graphify-out), Execution Checkpoint (2027-01-01) and Verified Phase Evidence, Security, Privacy & Legal Compliance Workstream (Law 09-08, Law 66-23, Law 31-08), 200-Question Evaluation Benchmark & Release Gates, Hybrid Retrieval, Structured Evidence Pack & Citation Validation, Official-Source Strategy, Document Versioning & Article Segmentation Pipeline (+48 more)

### Community 3 - "Local RAG Server & Hybrid Mark Scripts"
Cohesion: 0.06
Nodes (23): Offline Legal API Question Boundary, offset(), segment(), tangent(), ask(), ask_legal(), chat(), connect() (+15 more)

### Community 4 - "Presentations & Render Pipeline"
Cohesion: 0.06
Nodes (26): chrome, root, A, box(), C, CANONICAL_IMG, draft, footer() (+18 more)

### Community 5 - "Corpus Docs, Brand & Web Experiments"
Cohesion: 0.08
Nodes (38): Document-Processor Core Dependency Stack (PyMuPDF==1.26.7), Document-Processor Pinned Lock Stack (31 packages: PyMuPDF, fastembed, onnxruntime, numpy, huggingface_hub, httpx==0.29.0, tokenizers, PyYAML), Document-Processor Semantic Dependency Stack (fastembed==0.7.4), Document-Processor Pipeline (acquire, process, ocr_sample, retrieve, evaluate, verify, answer), Legal-Corpus Setup & Reproduction Guide (05-Documentation/Legal-Corpus.md), 04-Development Core Legal Processing Directory, Document-Processor Unit Test Suite (20 tests: test_pipeline.py, test_answer.py), ABRID Brand Assets Canonical Home (+30 more)

### Community 6 - "Alwayzz React Prototype"
Cohesion: 0.09
Nodes (39): Exploratory Citizen Needs Validation, Hypothetical Free Plus and Pro Pricing, Edition-Level Reuse Clearance, Moroccan Legal Information Product Obligations, Authenticity and Source Refresh, Fifteen Official Source Access Points, CLI and Upload Personal Data Flow, Proposed Retention and Data Rights Controls (+31 more)

### Community 7 - "Brand Identity SVG Generator"
Cohesion: 0.07
Nodes (36): dependencies, lucide-react@^0.544.0, react@^19.1.1, react-dom@^19.1.1, devDependencies, tailwindcss@^4.1.13, @tailwindcss/vite@^4.1.13, vite@^7.1.5 (+28 more)

### Community 8 - "SMS Answer Grounding Tests"
Cohesion: 0.27
Nodes (6): compact(), logo(), place(), symbol(), txt(), word()

### Community 9 - "ABRID merge-readiness checklist"
Cohesion: 0.50
Nodes (4): ABRID merge-readiness checklist, ABRID repository, Nested landing-page repository, Shared gates

### Community 10 - "Brand PNG PowerShell Renderer"
Cohesion: 0.40
Nodes (5): Backup, recovery and deletion, Deployment, observability and cost specification, Environments and promotion, Planning costs · 2027-01-01, Signals and response

### Community 11 - "Advertising SMS vertical-slice specification"
Cohesion: 0.40
Nodes (5): Data flow and operating decision, Observed baseline · 2027-01-01, Options against the requirements, Phase 0 requirements and architecture options, Requirements

### Community 12 - "Brand Font Export Script"
Cohesion: 0.40
Nodes (5): Acceptance checks, Advertising SMS vertical-slice specification, Answer and citation contract, Data flow, Scope and source

### Community 13 - "abrid-hybrid-v2.py"
Cohesion: 0.50
Nodes (4): Observed data flow, Phase 0 privacy and data governance assessment, Primary-source assessment, Proposed controls and ownership

### Community 14 - "ABRID Phase 0 security threat model"
Cohesion: 0.50
Nodes (4): ABRID Phase 0 security threat model, Local verification · 2027-01-01, Trust boundaries and controls, Validation and incidents

### Community 15 - "Grounded answer user experience"
Cohesion: 0.50
Nodes (4): Answer and source presentation, Grounded answer user experience, Interaction and language, Local verification · 2027-01-01

### Community 16 - "French citizen question evaluation"
Cohesion: 0.50
Nodes (4): Baseline results · 2027-01-01, French citizen question evaluation, Reproduce retrieval from the repository root, Scoring protocol

### Community 17 - "Article 10 applicability and sectoral review"
Cohesion: 0.67
Nodes (3): Applicability matrix, Article 10 applicability and sectoral review, Qualified review packet

### Community 18 - "Phase 0 legal obligations and source-rights register"
Cohesion: 0.67
Nodes (3): Phase 0 legal obligations and source-rights register, Product obligations, Publisher rights by catalogue entry

### Community 19 - "Official Moroccan source inventory"
Cohesion: 0.67
Nodes (3): Acceptance and refresh, Official Moroccan source inventory, What each authority can establish

### Community 20 - "Legal document provenance and lifecycle"
Cohesion: 0.67
Nodes (3): Legal document provenance and lifecycle, Mapping and gates, Validation and remaining decisions

### Community 21 - "Phase 0 governance and client instruction audit"
Cohesion: 0.67
Nodes (3): Client matrix · 2027-01-01, Governance baseline, Phase 0 governance and client instruction audit

## Ambiguous Edges - Review These
- `Brand Showcase Static Page (River Bend + Parallel Study 07, styles.css, Forest/Ivory Colorways)` → `River-Parallel-v2 Brand Study (Study 07 v2 Offset-Curve Hybrid Mark)`  [AMBIGUOUS]
  08-Experiments/Web/brand-showcase/index.html · relation: implements

## Knowledge Gaps
- **20 isolated node(s):** `Relational Data Model (18 Tables) & REST API v1 Outline`, `Multi-Agent & Subagent Policy`, `Naming & YAML Frontmatter Schema`, `D-002: Project Name (ABRID)`, `Stage 1 Read-Only Audit Baseline (60,934 Files, 2,408 MB, 47 PDFs)` (+15 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 142 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **3 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `answer()` connect `Document Processor & Legal Retrieval Pipeline` to `Alwayzz React Prototype`?**
  _High betweenness centrality (0.132) - this node is a cross-community bridge._
- **What connects `Relational Data Model (18 Tables) & REST API v1 Outline`, `Multi-Agent & Subagent Policy`, `Naming & YAML Frontmatter Schema` to the rest of the system?**
  _20 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Document Processor & Legal Retrieval Pipeline` be split into smaller, more focused modules?**
  _Cohesion score 0.06116207951070336 - nodes in this community are weakly interconnected._
- **Why does `ABRID Master Vault Index (INDEX.md)` connect `Governance, Decisions & Backlog` to `Roadmap, Legal Research & Vault Structure`, `Corpus Docs, Brand & Web Experiments`?**
  _High betweenness centrality (0.127) - this node is a cross-community bridge._
- **Should `Governance, Decisions & Backlog` be split into smaller, more focused modules?**
  _Cohesion score 0.08558108558108558 - nodes in this community are weakly interconnected._
- **Why does `Edition-Scoped SMS Citation and Abstention Contract` connect `Alwayzz React Prototype` to `Document Processor & Legal Retrieval Pipeline`, `Governance, Decisions & Backlog`, `Roadmap, Legal Research & Vault Structure`?**
  _High betweenness centrality (0.103) - this node is a cross-community bridge._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `Brand Showcase Static Page (River Bend + Parallel Study 07, styles.css, Forest/Ivory Colorways)` and `River-Parallel-v2 Brand Study (Study 07 v2 Offset-Curve Hybrid Mark)`?**
  _Edge tagged AMBIGUOUS (relation: implements) - confidence is low._
