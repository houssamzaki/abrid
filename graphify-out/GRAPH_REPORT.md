# Graph Report - Abrid  (2027-01-01)

## Corpus Check
- 153 files · ~84,674 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 19 file(s) not represented in the graph (top: .csv 6, .jsonl 6, (none) 5)

## Summary
- 518 nodes · 1201 edges · 25 communities (21 shown, 4 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 59 edges (avg confidence: 0.92)
- Metered API token cost: 0 input · 0 output. Semantic review used the host agent offline.

## Graph Freshness
- Built from commit: `40c1e31a`
- Check for source changes since that commit. A later commit of the generated graph or handoff alone leaves the indexed source snapshot intact.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Document Processor & Legal Retrieval Pipeline
- Governance, Decisions & Backlog
- Roadmap, Legal Research & Vault Structure
- Local RAG Server & Hybrid Mark Scripts
- Presentations & Render Pipeline
- Corpus Docs, Brand & Web Experiments
- Backlog
- Alwayzz React Prototype
- Brand Identity SVG Generator
- SMS Answer Grounding Tests
- Deployment And Observability
- Phase 0 Architecture Comparison
- Sms Vertical Slice
- Privacy Assessment
- Security Threat Model
- Answer Ux
- French Citizen Evaluation
- Article 10 Applicability
- Legal Obligations And Source Rights
- Official Source Inventory
- Legal Document Lifecycle
- Governance And Client Loading
- Brand Lockup PowerShell Renderer
- Brand PNG PowerShell Renderer

## God Nodes (most connected - your core abstractions)
1. `ABRID Master Vault Index (INDEX.md)` - 42 edges
2. `ABRID Backlog (Backlog.md)` - 35 edges
3. `ABRID Agent Handoff (HANDOFF.md)` - 32 edges
4. `ABRID Project Status (STATUS.md)` - 31 edges
5. `ABRID Decision Log (Decisions.md)` - 25 edges
6. `digest()` - 24 edges
7. `ABRID Legal Corpus and Retrieval Guide` - 22 edges
8. `freeze()` - 21 edges
9. `jsontext()` - 21 edges
10. `ABRID Start Here Entry Point (START-HERE.md)` - 21 edges

## Surprising Connections (you probably didn't know these)
- `Backup, recovery and deletion` --references--> `audit()`  [INFERRED]
  03-Architecture/Deployment-and-Observability.md → 04-Development/Document-Processor/verify.py
- `Frozen French Citizen Question Candidate Set` --references--> `evaluate()`  [EXTRACTED]
  08-Experiments/Retrieval/French-Citizen-Evaluation.md → 04-Development/Document-Processor/evaluate.py
- `French Decree 2-09-165 Two-Column OCR Verification` --references--> `column_regions()`  [EXTRACTED]
  02-Research/Data-Protection-Verification.md → 04-Development/Document-Processor/ocr_sample.py
- `Edition-Scoped SMS Citation and Abstention Contract` --references--> `answer()`  [EXTRACTED]
  03-Architecture/SMS-Vertical-Slice.md → 04-Development/Document-Processor/answer.py
- `French Candidate Retrieval and Answer Results` --references--> `answer()`  [EXTRACTED]
  08-Experiments/Retrieval/French-Citizen-Evaluation.md → 04-Development/Document-Processor/answer.py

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

## Communities (25 total, 4 thin omitted)

### Community 0 - "Document Processor & Legal Retrieval Pipeline"
Cohesion: 0.07
Nodes (31): acquire(), main(), OfficialRedirect, csvtext(), digest(), freeze(), inspect_pdf(), jsontext() (+23 more)

### Community 1 - "Governance, Decisions & Backlog"
Cohesion: 0.08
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
Cohesion: 0.07
Nodes (39): Document-Processor Core Dependency Stack (PyMuPDF==1.26.7), Document-Processor Pinned Lock Stack (31 packages: PyMuPDF, fastembed, onnxruntime, numpy, huggingface_hub, httpx==0.29.0, tokenizers, PyYAML), Document-Processor Semantic Dependency Stack (fastembed==0.7.4), Document-Processor Pipeline (acquire, process, ocr_sample, retrieve, evaluate, verify, answer), Legal-Corpus Setup & Reproduction Guide (05-Documentation/Legal-Corpus.md), 04-Development Core Legal Processing Directory, Document-Processor Unit Test Suite (20 tests: test_pipeline.py, test_answer.py), French Legal Answer Browser Verification (+31 more)

### Community 6 - "Backlog"
Cohesion: 0.10
Nodes (38): Exploratory Citizen Needs Validation, Hypothetical Free Plus and Pro Pricing, Edition-Level Reuse Clearance, Moroccan Legal Information Product Obligations, Authenticity and Source Refresh, Fifteen Official Source Access Points, CLI and Upload Personal Data Flow, Proposed Retention and Data Rights Controls (+30 more)

### Community 7 - "Alwayzz React Prototype"
Cohesion: 0.08
Nodes (28): dependencies, lucide-react@^0.544.0, react@^19.1.1, react-dom@^19.1.1, devDependencies, tailwindcss@^4.1.13, @tailwindcss/vite@^4.1.13, vite@^7.1.5 (+20 more)

### Community 8 - "Brand Identity SVG Generator"
Cohesion: 0.27
Nodes (6): compact(), logo(), place(), symbol(), txt(), word()

### Community 10 - "Deployment And Observability"
Cohesion: 0.40
Nodes (5): Backup, recovery and deletion, Deployment, observability and cost specification, Environments and promotion, Planning costs · 2027-01-01, Signals and response

### Community 11 - "Phase 0 Architecture Comparison"
Cohesion: 0.40
Nodes (5): Data flow and operating decision, Observed baseline · 2027-01-01, Options against the requirements, Phase 0 requirements and architecture options, Requirements

### Community 12 - "Sms Vertical Slice"
Cohesion: 0.40
Nodes (5): Acceptance checks, Advertising SMS vertical-slice specification, Answer and citation contract, Data flow, Scope and source

### Community 13 - "Privacy Assessment"
Cohesion: 0.50
Nodes (4): Observed data flow, Phase 0 privacy and data governance assessment, Primary-source assessment, Proposed controls and ownership

### Community 14 - "Security Threat Model"
Cohesion: 0.50
Nodes (4): ABRID Phase 0 security threat model, Local verification · 2027-01-01, Trust boundaries and controls, Validation and incidents

### Community 15 - "Answer Ux"
Cohesion: 0.50
Nodes (4): Answer and source presentation, Grounded answer user experience, Interaction and language, Local verification · 2027-01-01

### Community 16 - "French Citizen Evaluation"
Cohesion: 0.50
Nodes (4): Baseline results · 2027-01-01, French citizen question evaluation, Reproduce retrieval from the repository root, Scoring protocol

### Community 17 - "Article 10 Applicability"
Cohesion: 0.67
Nodes (3): Applicability matrix, Article 10 applicability and sectoral review, Qualified review packet

### Community 18 - "Legal Obligations And Source Rights"
Cohesion: 0.67
Nodes (3): Phase 0 legal obligations and source-rights register, Product obligations, Publisher rights by catalogue entry

### Community 19 - "Official Source Inventory"
Cohesion: 0.67
Nodes (3): Acceptance and refresh, Official Moroccan source inventory, What each authority can establish

### Community 20 - "Legal Document Lifecycle"
Cohesion: 0.67
Nodes (3): Legal document provenance and lifecycle, Mapping and gates, Validation and remaining decisions

### Community 21 - "Governance And Client Loading"
Cohesion: 0.67
Nodes (3): Client matrix · 2027-01-01, Governance baseline, Phase 0 governance and client instruction audit

## Ambiguous Edges - Review These
- `Brand Showcase Static Page (River Bend + Parallel Study 07, styles.css, Forest/Ivory Colorways)` → `River-Parallel-v2 Brand Study (Study 07 v2 Offset-Curve Hybrid Mark)`  [AMBIGUOUS]
  08-Experiments/Web/brand-showcase/index.html · relation: implements

## Knowledge Gaps
- **20 isolated node(s):** `Relational Data Model (18 Tables) & REST API v1 Outline`, `Multi-Agent & Subagent Policy`, `Naming & YAML Frontmatter Schema`, `D-002: Project Name (ABRID)`, `Stage 1 Read-Only Audit Baseline (60,934 Files, 2,408 MB, 47 PDFs)` (+15 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 137 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **4 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ABRID Master Vault Index (INDEX.md)` connect `Governance, Decisions & Backlog` to `Roadmap, Legal Research & Vault Structure`, `Corpus Docs, Brand & Web Experiments`?**
  _High betweenness centrality (0.135) - this node is a cross-community bridge._
- **What connects `Relational Data Model (18 Tables) & REST API v1 Outline`, `Multi-Agent & Subagent Policy`, `Naming & YAML Frontmatter Schema` to the rest of the system?**
  _20 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Document Processor & Legal Retrieval Pipeline` be split into smaller, more focused modules?**
  _Cohesion score 0.0700171821305842 - nodes in this community are weakly interconnected._
- **Why does `answer()` connect `SMS Answer Grounding Tests` to `Document Processor & Legal Retrieval Pipeline`, `Backlog`?**
  _High betweenness centrality (0.134) - this node is a cross-community bridge._
- **Should `Governance, Decisions & Backlog` be split into smaller, more focused modules?**
  _Cohesion score 0.08475734791524266 - nodes in this community are weakly interconnected._
- **Why does `Edition-Scoped SMS Citation and Abstention Contract` connect `Backlog` to `Governance, Decisions & Backlog`, `Roadmap, Legal Research & Vault Structure`, `SMS Answer Grounding Tests`?**
  _High betweenness centrality (0.107) - this node is a cross-community bridge._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `Brand Showcase Static Page (River Bend + Parallel Study 07, styles.css, Forest/Ivory Colorways)` and `River-Parallel-v2 Brand Study (Study 07 v2 Offset-Curve Hybrid Mark)`?**
  _Edge tagged AMBIGUOUS (relation: implements) - confidence is low._
