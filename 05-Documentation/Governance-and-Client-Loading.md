---
title: "Phase 0 governance and client instruction audit"
type: documentation
status: in-progress
phase: 0
claimed_by: "unclaimed"
updated: 2027-01-01
tags: [abrid, governance, ai-clients]
---

# Phase 0 governance and client instruction audit

## Governance baseline

All five canonical files use the project naming and frontmatter fields. The [roadmap reconciliation](../01-Roadmap/ABRID_Product_and_Engineering_Roadmap.md#execution-checkpoint--2027-01-01) traces Phase 0 evidence and distinguishes later-phase prototypes. The complete baseline awaits maintainer adoption on `main`.

| File | Review against Phase 0 |
|---|---|
| [AGENTS.md](../AGENTS.md) | Defines authority, onboarding, provenance, security, verification and release boundaries. D-006 establishes the canonical project policy. Client discovery and transfer to delegated agents need verified runtime evidence. |
| [STATUS.md](../STATUS.md) | Tracks Phase 0 and local experiment evidence, including unit runs, corpus audit and applicable reviews. Phase exit still depends on named backlog acceptance items. |
| [Decisions.md](../Decisions.md) | Separates D-001–D-006 and D-008 accepted project constraints, D-007 local experimental choices, and D-009 proposed work. Production commitments remain open. |
| [Conventions.md](../Conventions.md) | Covers UTF-8, UTC, provenance, architecture evidence and task review. The current worktree is independent of the SecondBrain repository. |
| [Backlog.md](../Backlog.md) | Persistent IDs and evidence link each Phase 0 deliverable. Independent questions, qualified reviews, production architecture selection and client evidence remain open. |

## Client matrix · 2027-01-01

| Client | Local version and documented discovery | Observed status and next validation |
|---|---|---|
| Codex CLI | 0.180.0. Loads the Git-root AGENTS.md chain with global policy and optional overrides. [Codex documentation](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | The Codex desktop conversation received and applied the project policy. Clean CLI auto-loading remains unverified. Run a fresh authenticated CLI session from the ABRID root and ask it to identify the repository policy, independent Git boundary, and current-law gate. |
| Claude Code | 2.1.353. This version supports native AGENTS.md. Under default discovery a parent CLAUDE.md takes precedence. The SecondBrain parent has one, so the project now provides [a one-line import](../CLAUDE.md) of the canonical file. [Claude Code documentation](https://code.claude.com/docs/en/memory) | The import target resolves locally. Verify actual loading in a fresh session with `/memory`, then repeat the harmless repository-policy check. Preserve parent and user configuration. |
| OpenCode | 2.6.6. Loads AGENTS.md for workspace scope, with global instruction rules and configuration-dependent discovery. [OpenCode instructions](https://opencode.ai/docs/instructions/) | The executable version was verified. The canonical root file is present. Confirm which rules are actually loaded in a fresh ABRID session and check parent policy for conflicts before delegation. |
| Other clients | No project-specific Antigravity, Cursor, Gemini or Copilot adapter was present in this checkout. | Intended support and version are unverified. Validate each client before claiming coverage. |

Before delegated work, record the canonical policy path and a harmless test result for the delegated context. The current work validated static inputs and installed versions. Separate authenticated model sessions and delegation probes remain open. The maintainer owns client acceptance and the governance baseline review.
