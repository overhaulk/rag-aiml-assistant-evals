import unittest
from pathlib import Path

from fastapi.testclient import TestClient

from aiml_retrieval.api import create_app
from aiml_retrieval.retrieval import LexicalIndex, load_chunks


class RetrievalTests(unittest.TestCase):
    def setUp(self):
        self.index = LexicalIndex(load_chunks(Path("knowledge_base")))
        self.client = TestClient(create_app())

    def test_ranked_hits_have_public_source_references(self):
        hits = self.index.search("FAISS cosine similarity", 20)
        self.assertEqual(hits[0].chunk.source, "retrieval.md")
        self.assertGreater(hits[0].chunk.paragraph, 0)
        self.assertEqual([hit.score for hit in hits], sorted((hit.score for hit in hits), reverse=True))

    def test_out_of_vocabulary_query_abstains(self):
        self.assertEqual(self.index.search("unseenwordzz"), [])

    def test_api_serves_sources_and_validates_requests(self):
        self.assertEqual(self.client.get("/health").json()["status"], "ok")
        result = self.client.post("/retrieve", json={"query": "Docker image", "top_k": 1})
        self.assertEqual(result.json()["results"][0]["chunk"]["source"], "deployment.md")
        self.assertEqual(self.client.post("/retrieve", json={"query": " ", "top_k": 1}).status_code, 422)
        self.assertEqual(self.client.post("/retrieve", json={"query": "test", "top_k": 21}).status_code, 422)
