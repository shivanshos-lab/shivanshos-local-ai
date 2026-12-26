import json
import unittest

from scripts import retrieval


class RetrievalTests(unittest.TestCase):
    def test_fixture_metrics_and_no_raw_text(self):
        data = json.loads(retrieval.DEFAULT_DATA.read_text())
        result = retrieval.evaluate(data, 2)
        self.assertEqual(result["query_count"], 4)
        self.assertEqual(result["mean_recall_at_k"], 1.0)
        self.assertEqual(result["mrr_at_k"], 1.0)
        self.assertNotIn(data["documents"][0]["text"], json.dumps(result))
        self.assertEqual(result, retrieval.evaluate(data, 2))

    def test_tie_break_and_no_match(self):
        docs = [{"id": "z", "text": "alpha"}, {"id": "a", "text": "alpha"}]
        self.assertEqual(retrieval.rank(docs, "alpha", 2), ["a", "z"])
        self.assertEqual(retrieval.rank(docs, "unmatched", 2), [])

    def test_recall_and_rank(self):
        data = {"schema_version": 1, "documents": [
            {"id": "a", "text": "alpha"}, {"id": "b", "text": "beta"}],
            "queries": [{"id": "q", "text": "alpha", "relevant": ["a", "b"]}]}
        result = retrieval.evaluate(data, 1)
        self.assertEqual(result["mean_recall_at_k"], 0.5)
        self.assertEqual(result["mrr_at_k"], 1.0)
        data["queries"][0]["relevant"] = ["b"]
        self.assertEqual(retrieval.evaluate(data, 1)["mrr_at_k"], 0.0)

    def test_invalid_input(self):
        data = json.loads(retrieval.DEFAULT_DATA.read_text())
        for k in (0, True, 99):
            with self.assertRaises(ValueError):
                retrieval.evaluate(data, k)
        data["queries"][0]["relevant"] = ["missing"]
        with self.assertRaises(ValueError):
            retrieval.evaluate(data, 2)


if __name__ == "__main__":
    unittest.main()
