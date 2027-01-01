---
type: community
members: 3
---

# Legal Document Lifecycle

**Members:** 3 nodes

## Members
- [[Legal document provenance and lifecycle]] - document - 03-Architecture/Legal-Document-Lifecycle.md
- [[Mapping and gates]] - document - 03-Architecture/Legal-Document-Lifecycle.md
- [[Validation and remaining decisions]] - document - 03-Architecture/Legal-Document-Lifecycle.md

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Legal_Document_Lifecycle
SORT file.name ASC
```

## Connections to other communities
- 1 edge to [[_COMMUNITY_Governance, Decisions & Backlog]]

## Top bridge nodes
- [[Legal document provenance and lifecycle]] - degree 3, connects to 1 community