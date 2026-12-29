import unittest

from prototype import grounded_response


class PrototypeTests(unittest.TestCase):
    def test_answer_quotes_only_the_top_source_and_preserves_its_status(self):
        html = grounded_response([
            {
                "article_number": "19", "legal_identifier": "09-08", "page_start": 13,
                "document_id": "ma-test", "language": "fr", "legal_status": "unknown",
                "text": "Contenu <source>",
            },
            {"text": "Other source"},
        ])
        self.assertIn("Contenu &lt;source&gt;", html)
        self.assertIn("/source/ma-test#page=13", html)
        self.assertIn("Vigueur non vérifiée", html)
        self.assertNotIn("Other source", html)

    def test_empty_retrieval_produces_no_answer(self):
        self.assertEqual(grounded_response([]), "")
