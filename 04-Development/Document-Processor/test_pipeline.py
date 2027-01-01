import json
import sqlite3
import struct
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

from acquire import acquire

import pymupdf

import corpus
from ocr_sample import FRENCH_DECREE_SHA256, column_regions
from process import chunks, extract, process, quality
from retrieve import REV, build, readonly, search

class CorpusTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        self.corpus_patch=patch("corpus.CORPUS",self.root)
        self.corpus_patch.start()
        self.addCleanup(self.corpus_patch.stop)
        pdf=pymupdf.open()
        pdf.new_page().insert_text((50,50),"Article premier\nLe décret protège les données personnelles.")
        pdf.new_page().insert_text((50,50),"Suite du texte.\nArt. 2\nLa règle de compétence est définie.")
        data=pdf.tobytes()
        pdf.close()
        h=corpus.digest(data)
        self.row={k:"" for k in corpus.FIELDS}
        self.row.update(document_id="ma-"+h,sha256=h,local_path="Batch-01/originals/fr/test.pdf",title="Fixture",
                        legal_identifier="synthetic",language="fr",page_count="2",legal_status="unknown",
                        source_url="https://www.sgg.gov.ma/",edition_date="test")
        corpus.freeze(self.root/self.row["local_path"],data)
        self.manifest=self.root/"manifest.csv"
        corpus.freeze(self.manifest,corpus.csvtext([self.row]))

    def test_manifest_roundtrip_and_missing_schema(self):
        self.assertEqual(corpus.read_manifest(self.manifest),[self.row])
        other=self.root/"bad.csv"
        other.write_text("document_id\nx\n")
        with self.assertRaises(ValueError):
            corpus.read_manifest(other)

    def test_hash_identity_count_and_signature(self):
        self.assertTrue(corpus.validate(self.row).startswith(b"%PDF-"))
        for key,value in [("document_id","other"),("sha256","0"*64),("page_count","3")]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                corpus.validate(dict(self.row,**{key:value}))
        with self.assertRaises(ValueError):
            corpus.inspect_pdf(b"<html>error</html>")

    def test_restore_missing_original_from_pinned_receipt(self):
        row=self.row
        source=corpus.pdf_path(row)
        data=source.read_bytes()
        source.unlink()
        target=dict(slug="test",language="fr",source_url=row["source_url"])
        corpus.freeze(self.root/"Batch-01/receipts/test-fr.json",json.dumps(row))
        response=MagicMock()
        response.status=200
        response.geturl.return_value=row["source_url"]
        response.read.return_value=data
        opener=MagicMock()
        opener.open.return_value.__enter__.return_value=response
        with patch("acquire.CORPUS",self.root), patch("acquire.build_opener",return_value=opener):
            self.assertEqual(acquire(target),row)
            self.assertEqual(source.read_bytes(),data)
            source.unlink()
            response.read.return_value=data+b"changed"
            with self.assertRaises(ValueError):
                acquire(target)
            self.assertFalse(source.exists())

    def test_trust_boundaries(self):
        for url in ["http://www.sgg.gov.ma/","https://www.sgg.gov.ma.example.org/","https://x@www.sgg.gov.ma/"]:
            with self.assertRaises(ValueError):
                corpus.official(url)
        with self.assertRaises(ValueError):
            corpus.pdf_path(dict(self.row,local_path="../outside.pdf"))

    def test_immutable_output(self):
        path=self.root/"first"
        corpus.freeze(path,"é")
        corpus.freeze(path,"é")
        with self.assertRaises(ValueError):
            corpus.freeze(path,"different")
        self.assertEqual(path.read_text("utf-8"),"é")

    def test_extraction_boundaries_and_determinism(self):
        pages=extract(corpus.validate(self.row),self.row)
        items=chunks(self.row,pages)
        self.assertEqual(items,chunks(self.row,pages))
        self.assertEqual([c["article_number"] for c in items],["premier","2"])
        self.assertEqual((items[0]["page_start"],items[0]["page_end"]),(1,2))
        self.assertIn("protège",items[0]["text"])
        self.assertEqual(items[0]["source_url"],self.row["source_url"])
        self.assertNotEqual(items[0]["chunk_id"],items[1]["chunk_id"])

    def test_arabic_headings_and_fragment(self):
        p=dict(page=1,quality="text",text="ديباجة\nالمادة الأولى\nالنص التجريبي.\nالفصل\n٢\nنص آخر.")
        items=chunks(dict(self.row,language="ar"),[p])
        self.assertEqual([c["article_number"] for c in items],[None,"الأولى","٢"])
        self.assertTrue(items[0]["boundary_review"])
        self.assertIn("نص آخر",items[-1]["text"])

    def test_bad_page_breaks_continuation(self):
        pages=[dict(page=1,quality="text",text="Article 4\nTexte\n"),dict(page=2,quality="requires_ocr",text=""),
               dict(page=3,quality="text",text="Continuation sans titre.\nArticle 5\nFin.")]
        items=chunks(self.row,pages)
        self.assertTrue(items[0]["boundary_review"])
        self.assertIsNone(items[1]["article_number"])
        self.assertEqual(items[1]["page_start"],3)

    def test_quality(self):
        self.assertEqual(quality("", "ar",.8),"requires_ocr")
        self.assertEqual(quality("","fr"),"sparse_or_empty")
        self.assertEqual(quality("French source of sufficient length","ar"),"script_mismatch")
        self.assertEqual(quality("garbled characters in source \ufffd","fr"),"garbled")

    def test_pinned_decree_columns_exclude_next_instrument(self):
        with pymupdf.open() as pdf:
            for _ in range(5):
                pdf.new_page()
            second_left, second_right = column_regions(pdf[1], FRENCH_DECREE_SHA256)
            self.assertLess(second_left.x1, second_right.x0)
            self.assertLess(second_right.x0, pdf[1].rect.width / 2)
            page = pdf[4]
            page.insert_text((40, 50), "Gazette header")
            page.insert_text((40, 790), "Article 50")
            page.insert_text((330, 75), "Article 51")
            page.insert_text((330, 330), "Unrelated decree")
            left, right = column_regions(page, FRENCH_DECREE_SHA256)
            self.assertEqual(page.get_text(clip=left).strip(), "Article 50")
            self.assertEqual(page.get_text(clip=right).strip(), "Article 51")
            _, ordinary_right = column_regions(page, "other edition")
            self.assertIn("Unrelated decree", page.get_text(clip=ordinary_right))

    def test_duplicate_files_broken_row_and_atomic_reports(self):
        bad=dict(self.row,local_path="missing.pdf")
        different=self.root/"other.csv"
        corpus.freeze(different,corpus.csvtext([self.row,bad]))
        with patch("process.CORPUS",self.root):
            out,report=process([self.manifest,different],{})
            again,_=process([self.manifest,different],{})
        self.assertEqual(out,again)
        self.assertTrue(report["documents"][1]["duplicate_file"])
        self.assertIn("error",report["documents"][2])
        self.assertEqual(report["unique_chunks"],2)

    def test_duplicate_headings_need_review(self):
        p=dict(page=1,quality="text",text="Article 2\nUne phrase.\nArticle 2\nUne phrase.\n")
        self.assertTrue(all(c["boundary_review"] for c in chunks(self.row,[p])))

    def test_retrieval_filters_conflicting_editions_and_provenance(self):
        items=chunks(self.row,extract(corpus.validate(self.row),self.row))
        items.append(dict(items[0],document_id="older-edition",chunk_id="older-chunk",legal_status="historical"))
        older=items[-1]
        older["chunk_id"]=corpus.digest(corpus.jsontext([older[k] for k in ("document_id","page_start","page_end","article_number","text")]).encode())
        path=self.root/"chunks.jsonl"
        corpus.freeze(path,"".join(json.dumps(c)+"\n" for c in items))
        with patch("retrieve.EXPERIMENT",self.root):
            index=build(self.root,items,False)
            with self.assertRaises(ValueError):
                build(self.root,[dict(items[0],page_start=200)],False)
        with readonly(index) as db:
            self.assertEqual(search(db,"données",mode="keyword"),[])
            self.assertEqual(search(db,"données",language="ar",status="edition",mode="keyword"),[])
            hits=search(db,"données",status="edition",mode="keyword")
            self.assertEqual({h["document_id"] for h in hits},{self.row["document_id"],"older-edition"})
            hits=search(db,"données",document_id="older-edition",status="historical",mode="keyword")
            self.assertEqual(len(hits),1)
            self.assertTrue(hits[0]["citation"].endswith("#page=1"))
            self.assertEqual(search(db,"données",status="repealed",mode="keyword"),[])
            self.assertEqual(search(db,"",status="edition",mode="keyword"),[])

    def test_cosine_gate_ignores_vector_scale_and_filters_weak_keyword_hits(self):
        with sqlite3.connect(":memory:") as db:
            db.executescript("""
                CREATE TABLE passage(id INTEGER, doc TEXT, lang TEXT, status TEXT, payload TEXT, vector BLOB);
                CREATE VIRTUAL TABLE terms_idx USING fts5(terms);
                CREATE TABLE config(semantic INTEGER, revision TEXT);
                INSERT INTO terms_idx(rowid, terms) VALUES (1, 'donnees'), (2, 'donnees');
            """)
            db.execute("INSERT INTO config VALUES (1, ?)", (REV,))
            for i, vector in enumerate(((1, 0), (10, 100)), 1):
                payload = json.dumps({"source_url": "https://www.sgg.gov.ma/test.pdf", "page_start": i})
                db.execute("INSERT INTO passage VALUES (?, 'fixture', 'fr', 'unknown', ?, ?)",
                           (i, payload, struct.pack("<ff", *vector)))
            with patch("retrieve.encoder") as encoder:
                for scale in (0.01, 100):
                    encoder.return_value.embed.return_value = [[scale, 0]]
                    hits = search(db, "données", status="edition")
                    self.assertEqual([hit["page_start"] for hit in hits], [1])
                encoder.return_value.embed.return_value = [[0, 0]]
                self.assertEqual(search(db, "données", status="edition"), [])

    def test_personal_case_lookups_abstain_without_touching_index(self):
        for question in (
            "Quel est le numéro de suivi personnel de ma demande de rectification ?",
            "Où en est ma demande de rectification ?",
            "شنو رقم الملف ديالي فالشكاية؟",
        ):
            with self.subTest(question=question):
                self.assertEqual(search(None, question, status="edition"), [])

    def test_repealed_and_unreviewed_never_enter_index(self):
        c=chunks(self.row,extract(corpus.validate(self.row),self.row))[0]
        for n,changes in enumerate([dict(legal_status="repealed"),dict(boundary_review=True)]):
            folder=self.root/str(n)
            corpus.freeze(folder/"chunks.jsonl",json.dumps(dict(c,**changes))+"\n")
            with self.assertRaises(ValueError):
                build(folder,[c],False)

if __name__=="__main__":
    unittest.main()
