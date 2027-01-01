# Graph Report - Abrid  (2027-01-01)

## Corpus Check
- 136 files · ~68,171 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 17 file(s) not represented in the graph (top: .csv 6, .jsonl 5, (none) 4)

## Summary
- 423 nodes · 925 edges · 13 communities (8 shown, 5 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 52 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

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
- Brand Lockup PowerShell Renderer
- Brand PNG PowerShell Renderer

## God Nodes (most connected - your core abstractions)
1. `digest()` - 24 edges
2. `freeze()` - 21 edges
3. `jsontext()` - 21 edges
4. `validate()` - 18 edges
5. `search()` - 17 edges
6. `CorpusTests` - 17 edges
7. `ABRID Master Vault Index (INDEX.md)` - 17 edges
8. `ABRID Backlog (Backlog.md)` - 16 edges
9. `acquire()` - 15 edges
10. `build()` - 14 edges

## Surprising Connections (you probably didn't know these)
- `Immutable Legal Provenance Rule` --rationale_for--> `Batch 01 Official Legal Corpus (47 PDFs, 5,355 Pages)`  [INFERRED]
  00-Overview/Folder-Map.md → 05-Documentation/Legal-Corpus.md
- `Grounded CLI Answer Workflow for Advertising SMS (answer.py)` --implements--> `First Citizen Workflow: Advertising SMS Marketing Consent`  [INFERRED]
  05-Documentation/Legal-Corpus.md → 01-Roadmap/ABRID_Product_and_Engineering_Roadmap.md
- `Reviewed Legal Passages (reviewed-passages.json: 28 Page-Checked Passages)` --shares_data_with--> `Legal Corpus Batch 01 (47 PDF Editions: 35 Arabic, 12 French; 5,355 Pages)`  [INFERRED]
  08-Experiments/Retrieval/README.md → 07-Resources/Legal-Corpus/Batch-01/README.md
- `Brand Showcase Static Page (River Bend + Parallel Study 07, styles.css, Forest/Ivory Colorways)` --implements--> `River-Parallel-v2 Brand Study (Study 07 v2 Offset-Curve Hybrid Mark)`  [AMBIGUOUS]
  08-Experiments/Web/brand-showcase/index.html → 07-Resources/Brand/README.md
- `Handoff Resume Actions (Art. 10 Gap, Independent FR Questions, Decree OCR)` --semantically_similar_to--> `Immediate Next Steps & Open Questions (Article 10 / Draft 053.26)`  [INFERRED] [semantically similar]
  HANDOFF.md → STATUS.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **M0 Governance Baseline (Five Root Files)** — agents_policy_doc, status_doc, decisions_log_doc, conventions_doc, backlog_doc, backlog_abr_001, status_milestone_m0 [EXTRACTED 1.00]
- **Advertising SMS First Vertical Slice (Law 09-08 Art. 10)** — decisions_d_007, decisions_d_008, backlog_abr_004, backlog_abr_008, backlog_abr_009, handoff_french_sms_demo, handoff_sms_boundary_draft_053_26, status_french_sms_milestone, index_core_pipeline, index_retrieval_evals [EXTRACTED 1.00]
- **Vault Reorganization, Canonical Layout & Graphify Navigation** — reorg_plan_doc, reorg_plan_type_home_mapping, reorg_plan_exceptions_e1_e7, conventions_repo_structure, handoff_reorg_prototypes, index_doc, start_here_doc, agents_graphify_knowledge_graph, index_knowledge_graph_assets [EXTRACTED 1.00]
- **Advertising SMS Grounded-Answer Vertical Slice** — 01_roadmap_abrid_product_and_engineering_roadmap_sms_use_case, 02_research_data_protection_verification_law_09_08_art_10, 02_research_data_protection_verification_cndp_guidance, 05_documentation_legal_corpus_grounded_sms_cli, 05_documentation_legal_corpus_sms_boundary_checks, 05_documentation_legal_corpus_french_sms_demo [EXTRACTED 1.00]
- **Moroccan Data-Protection Legal Verification Corpus** — 02_research_data_protection_verification_law_09_08, 02_research_data_protection_verification_decree_2_09_165, 02_research_data_protection_verification_law_09_08_art_10, 02_research_data_protection_verification_cndp_guidance, 02_research_data_protection_verification_draft_053_26, 02_research_data_protection_verification_law_31_08_art_23_24 [EXTRACTED 1.00]
- **ABRID Vault Reorganization, Provenance & Graphify Integration** — 00_overview_folder_map_top_level_structure, 00_overview_folder_map_immutable_legal_provenance, 06_logs_changelog_reorg_safety_git_prep, 06_logs_changelog_reorg_workspace_consolidation, 06_logs_changelog_reorg_graphify_integration [INFERRED 0.95]
- **Offline French SMS Legal Demo Runtime Pipeline** — 08_experiments_rag_demo_readme_server, 08_experiments_rag_demo_readme_french_legal_demo, 08_experiments_web_readme_landing_page_repo, 04_development_readme_document_processor, 08_experiments_retrieval_readme_sqlite_indexes [EXTRACTED 1.00]
- **River Bend + Parallel Brand & SVG Loader Family** — 07_resources_brand_readme_river_bend, 07_resources_brand_readme_river_parallel_v1, 07_resources_brand_readme_river_parallel_v2, 08_experiments_web_brand_showcase_index_page, 08_experiments_web_brand_showcase_loader_component, 08_experiments_web_loader_versions_two_element_abrid_loader_component [INFERRED 0.95]
- **Presentations Reproducible Deck-Build Asset Pipeline** — 07_resources_presentations_readme_decks, 07_resources_presentations_readme_deck_build, 07_resources_presentations_readme_deck_assets, 07_resources_brand_readme_assets_hub, 08_experiments_web_readme_screenshots [EXTRACTED 1.00]

## Communities (13 total, 5 thin omitted)

### Community 0 - "Document Processor & Legal Retrieval Pipeline"
Cohesion: 0.07
Nodes (30): acquire(), main(), OfficialRedirect, csvtext(), digest(), freeze(), inspect_pdf(), jsontext() (+22 more)

### Community 1 - "Governance, Decisions & Backlog"
Cohesion: 0.08
Nodes (64): Graphify Knowledge Graph Policy, Instruction Priority Hierarchy, Mandatory Onboarding & Handoff Protocol, ABRID Mission & Legal-Information Boundary, ABRID Agent Instructions (AGENTS.md), Legal Research & Provenance Standards, Retrieval & Grounded Answer Quality Rules, Security, Engineering & Independent Git Rules (+56 more)

### Community 2 - "Roadmap, Legal Research & Vault Structure"
Cohesion: 0.06
Nodes (61): ABRID Folder Map & Naming Rules, Vault Placement & Naming Rules, Top-Level Vault Folder Structure (00-Overview to 09-Archive & graphify-out), 00-Overview Index, Execution Checkpoint (2026-12-29) & First Vertical Slice, Security, Privacy & Legal Compliance Workstream (Law 09-08, Law 66-23, Law 31-08), Relational Data Model (18 Tables) & REST API v1 Outline, ABRID Product & Engineering Roadmap (+53 more)

### Community 3 - "Local RAG Server & Hybrid Mark Scripts"
Cohesion: 0.07
Nodes (22): offset(), segment(), tangent(), ask(), ask_legal(), chat(), connect(), embed() (+14 more)

### Community 4 - "Presentations & Render Pipeline"
Cohesion: 0.06
Nodes (26): chrome, root, A, box(), C, CANONICAL_IMG, draft, footer() (+18 more)

### Community 5 - "Corpus Docs, Brand & Web Experiments"
Cohesion: 0.07
Nodes (39): Document-Processor Core Dependency Stack (PyMuPDF==1.26.7), Document-Processor Pinned Lock Stack (31 packages: PyMuPDF, fastembed, onnxruntime, numpy, huggingface_hub, httpx==0.29.0, tokenizers, PyYAML), Document-Processor Semantic Dependency Stack (fastembed==0.7.4), Document-Processor Pipeline (acquire, process, ocr_sample, retrieve, evaluate, verify, answer), Legal-Corpus Setup & Reproduction Guide (05-Documentation/Legal-Corpus.md), 04-Development Core Legal Processing Directory, Document-Processor Unit Test Suite (20 tests: test_pipeline.py, test_answer.py), ABRID Brand Assets Canonical Home (+31 more)

### Community 6 - "Alwayzz React Prototype"
Cohesion: 0.08
Nodes (28): dependencies, lucide-react@^0.544.0, react@^19.1.1, react-dom@^19.1.1, devDependencies, tailwindcss@^4.1.13, @tailwindcss/vite@^4.1.13, vite@^7.1.5 (+20 more)

### Community 7 - "Brand Identity SVG Generator"
Cohesion: 0.27
Nodes (6): compact(), logo(), place(), symbol(), txt(), word()

## Ambiguous Edges - Review These
- `River-Parallel-v2 Brand Study (Study 07 v2 Offset-Curve Hybrid Mark)` → `Brand Showcase Static Page (River Bend + Parallel Study 07, styles.css, Forest/Ivory Colorways)`  [AMBIGUOUS]
  08-Experiments/Web/brand-showcase/index.html · relation: implements

## Knowledge Gaps
- **22 isolated node(s):** `Multi-Agent & Subagent Policy`, `Naming & YAML Frontmatter Schema`, `D-002: Project Name (ABRID)`, `Stage 1 Read-Only Audit Baseline (60,934 Files, 2,408 MB, 47 PDFs)`, `Soft-Delete Deduplication Plan (_trash/, ~56,670 Files)` (+17 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 107 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `answer()` connect `SMS Answer Grounding Tests` to `Document Processor & Legal Retrieval Pipeline`?**
  _High betweenness centrality (0.009) - this node is a cross-community bridge._
- **What connects `Multi-Agent & Subagent Policy`, `Naming & YAML Frontmatter Schema`, `D-002: Project Name (ABRID)` to the rest of the system?**
  _22 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Document Processor & Legal Retrieval Pipeline` be split into smaller, more focused modules?**
  _Cohesion score 0.07298101121024937 - nodes in this community are weakly interconnected._
- **Why does `freeze()` connect `Document Processor & Legal Retrieval Pipeline` to `Local RAG Server & Hybrid Mark Scripts`?**
  _High betweenness centrality (0.008) - this node is a cross-community bridge._
- **Should `Governance, Decisions & Backlog` be split into smaller, more focused modules?**
  _Cohesion score 0.07837301587301587 - nodes in this community are weakly interconnected._
- **Should `Roadmap, Legal Research & Vault Structure` be split into smaller, more focused modules?**
  _Cohesion score 0.059227921734531994 - nodes in this community are weakly interconnected._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `River-Parallel-v2 Brand Study (Study 07 v2 Offset-Curve Hybrid Mark)` and `Brand Showcase Static Page (River Bend + Parallel Study 07, styles.css, Forest/Ivory Colorways)`?**
  _Edge tagged AMBIGUOUS (relation: implements) - confidence is low._