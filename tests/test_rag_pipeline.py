import os
import unittest
from unittest.mock import patch
from src.rag_pipeline import Chunk, get_rag_answer, load_documents, _validate_response

class RagTests(unittest.TestCase):
    def test_documents(self):
        self.assertTrue(load_documents())

    @patch.dict(os.environ, {"OPENAI_API_KEY": ""})
    def test_missing_key(self):
        self.assertEqual(get_rag_answer("credit score").mode, "not_configured")

    @patch.dict(os.environ, {"OPENAI_API_KEY": "test-only"})
    @patch("src.rag_pipeline.retrieve", return_value=[])
    def test_abstain(self, retrieve):
        self.assertEqual(get_rag_answer("unknown").mode, "abstained")

    @patch.dict(os.environ, {"OPENAI_API_KEY": "test-only"})
    @patch("src.rag_pipeline._generate", return_value=("Generated answer", ("policy#p1",)))
    @patch("src.rag_pipeline.retrieve", return_value=[(Chunk("policy#p1", "evidence"), .8)])
    def test_generation(self, retrieve, generate):
        result = get_rag_answer("credit score")
        self.assertEqual(result.mode, "llm")
        self.assertEqual(result.sources, ("policy#p1",))

    def test_invalid_citation(self):
        with self.assertRaises(ValueError):
            _validate_response({"answer":"example","supported":True,"citations":["invalid"]}, {"policy#p1"})

    @patch.dict(os.environ, {"OPENAI_API_KEY": "test-only"})
    @patch("src.rag_pipeline.retrieve", side_effect=RuntimeError("provider failure"))
    def test_provider_failure(self, retrieve):
        self.assertEqual(get_rag_answer("credit score").mode, "unavailable")

    def test_blank(self):
        self.assertEqual(get_rag_answer(" ").mode, "invalid")
