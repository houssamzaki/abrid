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
    ("Une boutique peut-elle m'envoyer des SMS promotionnels sans mon accord ?", "obtenir votre accord"),
    ("Est-ce qu’une boutique a le droit de m’envoyer des SMS commerciaux ?", "obtenir votre accord"),
    ("Est-ce qu'une entreprise a le droit d'utiliser mon numéro de portable pour de la pub par SMS ?", "obtenir votre accord"),
    ("Est-ce qu’une société peut m’envoyer de la publicité par SMS sans mon consentement ?", "obtenir votre accord"),
    ("Faut-il mon accord pour recevoir des SMS publicitaires ?", "obtenir votre accord"),
    ("Est-ce légal de m’envoyer des SMS publicitaires sans mon accord ?", "obtenir votre accord"),
    ("Une entreprise a-t-elle le droit de m’envoyer des SMS publicitaires ?", "obtenir votre accord"),
    ("Les SMS promotionnels sont-ils autorisés sans mon accord ?", "obtenir votre accord"),
    ("Au Maroc, une entreprise peut m’envoyer de la pub par SMS sans me demander mon avis ?", "obtenir votre accord"),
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
    ("Est-ce légal aujourd’hui ?", "fr", "current"),
    ("Une boutique peut-elle m’envoyer des SMS commerciaux en France ?", "fr", "jurisdiction"),
    ("Faut-il mon accord pour recevoir des SMS de livraison ?", "fr", "unsupported"),
    ("Est-ce légal de m’envoyer de la pub par SMS et de revendre mes données ?", "fr", "unsupported"),
    ("Est-ce que je peux porter plainte ?", "fr", "advice"),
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

    def test_french_demo_refuses_uncovered_topics_in_french(self):
        # Public question wording and translations are documented in Legal-Corpus.md.
        with patch("answer.search") as retrieve:
            for question in (
                "Des marques m’envoient des SMS. D’où viennent mes coordonnées ?",
                "Comment savoir qui détient mon numéro et le faire retirer ?",
                "Comment lutter contre les SMS publicitaires ?",
                "Comment désactiver les SMS publicitaires de mon opérateur ?",
                "Et si j'ai déjà acheté chez eux ?",
                "Combien ça coûte ?",
            ):
                with self.subTest(question=question):
                    self.assertEqual(sms.answer(None, question, reply_language="fr"), sms.MESSAGES["fr"]["unsupported"])
            retrieve.assert_not_called()

    def test_multilingual_sms_boundaries(self):
        # Synthetic regression cases, separate from independent citizen evaluation.
        questions = {
            "opt-out": (
                "كيف أوقف الرسائل النصية الإعلانية؟",
                "كيفاش نحبس مساجات الإشهار؟",
            ),
            "prior sale": (
                "هل الشراء مرة واحدة يسمح تلقائيا بكل الرسائل الإعلانية؟",
                "Chrit menhom marra, daba y9dro ysifto lia pub dima?",
            ),
            "channel": (
                "Une société peut-elle envoyer des publicités sur WhatsApp ?",
                "هل يحق للشركة الاتصال بي هاتفيا للإعلان؟",
                "واش يقدرو يصيفطو ليا الإشهار فالواتساب؟",
            ),
            "current law": (
                "La loi 09-08 a-t-elle changé en 2026 pour les SMS publicitaires ?",
                "هل ما زالت المادة 10 سارية اليوم؟",
                "واش تبدلات المادة 10 دابا؟",
            ),
            "personal advice": (
                "Dois-je porter plainte contre cette entreprise pour ses SMS publicitaires ?",
                "هل أرفع دعوى ضد الشركة التي تراسلني؟",
                "واش نشكي بيهم حيت كيسيفطو ليا SMS؟",
            ),
        }
        refusals = {copy[reason] for copy in sms.MESSAGES.values()
                    for reason in ("unsupported", "current", "advice")}
        with patch("answer.search") as retrieve:
            for topic, variants in questions.items():
                for question in variants:
                    with self.subTest(topic=topic, question=question):
                        self.assertIn(sms.answer(None, question), refusals)
            retrieve.assert_not_called()

    def test_self_contained_marketing_intents_use_dated_evidence(self):
        examples = (
            ("Les textos de promotion exigent-ils de donner son accord au préalable ?", "consentement doit être exprimé"),
            ("Can a gym use a member's cell number for advertising?", "free, specific and informed"),
            ("Une entreprise peut m’envoyer de la pub par SMS si je suis déjà client ?", "obtenu les coordonnées légalement et directement"),
            ("Un achat autorise toujours les SMS publicitaires, même sans accord ?", "exception limitée"),
            ("Does a prior purchase count as permission for marketing texts?", "same seller"),
            ("Comment arrêter les SMS publicitaires d’une entreprise ?", "vous opposer gratuitement"),
            ("How do I unsubscribe from recurring advertising texts?", "object to direct marketing free of charge"),
            ("Dans l’édition de 2009, quelle exception encadre les courriels publicitaires ?", "dans chaque courriel publicitaire"),
            ("Quel article présente la prospection commerciale par SMS ?", "Consultez l’édition française"),
            ("Quel passage de la loi 09.08 traite de la prospection électronique ?", "Consultez l’édition française"),
            ("Un consentement au démarchage par texto doit-il être exprimé par le destinataire ?", "doit être exprimé"),
            ("Le seul fait de remplir mon numéro pour un ticket constitue-t-il une acceptation de la pub par texto ?", "doit être exprimé"),
            ("Quels canaux mentionne l’exception de l’article 10 après un achat, SMS ou courriel ?", "exception limitée"),
            ("À quelles conditions une boulangerie peut-elle envoyer des offres par SMS à ses anciens clients ?", "même fournisseur"),
            ("Does Article 10 distinguish marketing e-mail and SMS after a previous sale?", "exception for email"),
        )
        with readonly(self.index) as db, patch("answer.ARTICLE", self.chunk_id):
            for question, opening in examples:
                with self.subTest(question=question):
                    reply = sms.answer(db, question)
                    self.assertIn(opening, reply.split("\n\n")[0])
                    self.assertIn(sms.LAW + "#page=9", reply)
                    self.assertIn(sms.GUIDE + "#page=1", reply)
                    self.assertIn(sms.GUIDE + "#page=2", reply)
                    self.assertIn("2009", reply)

    def test_marketing_keywords_cannot_override_scope(self):
        with patch("answer.search") as retrieve:
            for question, reason in (
                ("Un SMS de confirmation d’un rendez-vous exige-t-il mon consentement pour faire de la publicité ?", "unsupported"),
                ("Les mêmes conditions de désinscription valent-elles pour les SMS publicitaires et Telegram ?", "unsupported"),
                ("Puis-je demander un dédommagement pour les SMS publicitaires d’une boutique ?", "unsupported"),
                ("Suis-je protégé aujourd’hui si mon magasin me relance par SMS publicitaire ?", "current"),
                ("Can I opt out of these marketing texts under the latest reform?", "current"),
                ("Un fournisseur peut-il m’envoyer des offres sur mon numéro après une vente, par appel ou SMS ?", "unsupported"),
                ("À qui appartient le numéro de l’ancien client ?", "unsupported"),
            ):
                with self.subTest(question=question):
                    self.assertEqual(sms.answer(None, question, reply_language="fr"), sms.MESSAGES["fr"][reason])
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
