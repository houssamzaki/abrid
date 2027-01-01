---
type: community
cohesion: 0.39
members: 9
---

# SMS Answer Grounding Tests

**Cohesion:** 0.39 - loosely connected
**Members:** 9 nodes

## Members
- [[dot-test_abstentions_and_exclusions_do_not_retrieve_or_cite()]] - code - 04-Development/Document-Processor/test_answer.py
- [[dot-test_french_demo_refuses_uncovered_topics_in_french()]] - code - 04-Development/Document-Processor/test_answer.py
- [[dot-test_misleading_premises_keep_rule_and_narrow_exception()]] - code - 04-Development/Document-Processor/test_answer.py
- [[dot-test_missing_reviewed_article_abstains()]] - code - 04-Development/Document-Processor/test_answer.py
- [[dot-test_multilingual_sms_boundaries()]] - code - 04-Development/Document-Processor/test_answer.py
- [[dot-test_supported_questions_require_citations_and_date()]] - code - 04-Development/Document-Processor/test_answer.py
- [[dot-test_text_or_source_change_abstains()]] - code - 04-Development/Document-Processor/test_answer.py
- [[AnswerTests]] - code - 04-Development/Document-Processor/test_answer.py
- [[answer()]] - code - 04-Development/Document-Processor/answer.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/SMS_Answer_Grounding_Tests
SORT file.name ASC
```

## Connections to other communities
- 12 edges to [[_COMMUNITY_Document Processor & Legal Retrieval Pipeline]]

## Top bridge nodes
- [[answer()]] - degree 13, connects to 1 community
- [[AnswerTests]] - degree 9, connects to 1 community
- [[dot-test_missing_reviewed_article_abstains()]] - degree 4, connects to 1 community
- [[dot-test_misleading_premises_keep_rule_and_narrow_exception()]] - degree 3, connects to 1 community
- [[dot-test_supported_questions_require_citations_and_date()]] - degree 3, connects to 1 community