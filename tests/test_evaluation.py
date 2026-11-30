from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from aiml_retrieval.cli import evaluate
from aiml_retrieval.retrieval import Chunk, LexicalIndex, load_chunks


class EvaluationTests(unittest.TestCase):
    def test_rank_and_keyword_coverage_use_returned_passages(self):
        index = LexicalIndex([Chunk("a", 1, "dog"), Chunk("b", 1, "dog cat")])
        questions = [{"question": "dog", "source": "b", "keywords": ["cat", "fish"]}]
        report = evaluate(index, questions, 2)
        self.assertEqual((report["hit_rate"], report["mrr"], report["keyword_coverage"]), (1, 0.5, 0.5))
        self.assertEqual(evaluate(index, questions, 1)["mrr"], 0)

    def test_heading_only_corpus_is_rejected(self):
        with TemporaryDirectory() as tmp:
            (Path(tmp)/"empty.md").write_text("# Heading")
            with self.assertRaisesRegex(ValueError, "paragraph"):
                load_chunks(tmp)

    def test_equal_scores_keep_corpus_order(self):
        chunks = [Chunk(name, 1, "shared") for name in ("first", "second")]
        self.assertEqual(LexicalIndex(chunks).search("shared", 1)[0].chunk, chunks[0])
