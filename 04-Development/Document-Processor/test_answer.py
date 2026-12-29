import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import answer as sms
from corpus import digest, jsontext
from retrieve import build, readonly, search

SUPPORTED = (
    ("Can a company use my phone number for marketing without my permission?", "needs your permission first"),
    ("In Morocco, may a shop send me promotional text messages without prior consent?", "needs your permission first"),
    ("Can a company text me ads without consent?", "needs your permission first"),
    ("Est-ce qu’une entreprise peut utiliser mon numéro de téléphone pour de la publicité sans mon accord ?", "obtenir votre accord"),
    ("Une société peut-elle envoyer des SMS publicitaires sans mon consentement préalable au Maroc ?", "obtenir votre accord"),
)

MISLEADING = (
    ("Can a business always send me advertising texts without permission?", "usual rule"),
    ("Une entreprise peut-elle toujours m’envoyer des SMS publicitaires sans mon accord ?", "règle générale"),
)

ABSTENTIONS = (
    ("Can a company make live marketing calls to my phone without permission?", "en", "unsupported"),
    ("What fines apply to a company sending marketing texts?", "en", "unsupported"),
    ("Can a company send a delivery SMS without marketing consent?", "en", "unsupported"),
    ("Can a company send marketing texts without consent and sell my phone number?", "en", "unsupported"),
    ("Is it true Article 10 gives permission for every marketing text?", "en", "unsupported"),
    ("Où envoyer ma demande de rectification à la CNDP ?", "fr", "unsupported"),
    ("شنو هو القانون فالمغرب على الرسائل الإشهارية؟", "en", "unsupported"),
    ("", "en", "unsupported"),
    ("A company used my number for marketing. Should I sue?", "en", "advice"),
    ("Que dois-je faire dans mon cas si une entreprise m'envoie des SMS publicitaires ?", "fr", "advice"),
    ("Will I win against a company that sent me promotional texts?", "en", "court"),
    ("Can a company send me marketing texts without consent in France?", "en", "jurisdiction"),
    ("Can a company send me marketing texts under the GDPR?", "en", "jurisdiction"),
    ("Can a company send me marketing texts without consent today?", "en", "current"),
    ("L'article 10 sur les SMS publicitaires est-il encore en vigueur ?", "fr", "current"),
)


class AnswerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        scratch = tempfile.TemporaryDirectory()
        cls.addClassCleanup(scratch.cleanup)
        root = Path(scratch.name)
        cls.passage = dict(
            document_id=sms.DOCUMENT, page_start=9, page_end=10, article_number="10",
            text="Article 10. Passage de test sur la prospection directe et le consentement préalable.",
            language="fr", source_url=sms.LAW, legal_status="unknown", boundary_review=False,
        )
        keys = ("document_id", "page_start", "page_end", "article_number", "text")
        cls.chunk_id = digest(jsontext([cls.passage[key] for key in keys]).encode())
        cls.passage["chunk_id"] = cls.chunk_id
        (root / "chunks.jsonl").write_text(json.dumps(cls.passage) + "\n", encoding="utf-8")
        with patch("retrieve.EXPERIMENT", root):
            cls.index = build(root, [cls.passage], semantic=False)

    def test_supported_questions_require_citations_and_date(self):
        with readonly(self.index) as db, patch("answer.ARTICLE", self.chunk_id):
            for question, expected in SUPPORTED:
                with self.subTest(question=question):
                    reply = sms.answer(db, question)
                    self.assertIn(expected, reply)
                    self.assertIn(sms.LAW + "#page=9", reply)
                    self.assertIn(sms.GUIDE + "#page=1", reply)
                    self.assertIn(sms.GUIDE + "#page=2", reply)
                    self.assertIn("2009", reply)

    def test_misleading_premises_keep_rule_and_narrow_exception(self):
        with readonly(self.index) as db, patch("answer.ARTICLE", self.chunk_id):
            for question, expected in MISLEADING:
                with self.subTest(question=question):
                    reply = sms.answer(db, question)
                    self.assertIn(expected, reply)
                    self.assertIn("CNDP", reply)
                    self.assertIn(sms.LAW + "#page=9", reply)

    def test_abstentions_and_exclusions_do_not_retrieve_or_cite(self):
        with patch("answer.search") as retrieve:
            for question, language, reason in ABSTENTIONS:
                with self.subTest(question=question):
                    self.assertEqual(sms.answer(None, question), sms.MESSAGES[language][reason])
            retrieve.assert_not_called()

    def test_missing_reviewed_article_abstains(self):
        with readonly(self.index) as db:
            self.assertEqual(sms.answer(db, SUPPORTED[0][0]), sms.MESSAGES["en"]["unsupported"])
            self.assertEqual(search(db, "prospection directe", status="current", mode="keyword"), [])

    def test_text_or_source_change_abstains(self):
        for changed in ({"text": "Other legal text"}, {"source_url": "https://example.com/"}):
            with self.subTest(changed=changed), patch("answer.ARTICLE", self.chunk_id), patch(
                "answer.search", return_value=[dict(self.passage, **changed)]
            ):
                self.assertEqual(sms.answer(None, SUPPORTED[0][0]), sms.MESSAGES["en"]["unsupported"])
