import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from scripts import benchmark, readiness

class ReadinessTests(unittest.TestCase):
    def test_minimal_schema_and_memory(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "meminfo"
            path.write_text("MemTotal: 8388608 kB\n")
            result = readiness.snapshot(folder, path)
        self.assertEqual(result["memory_gib"], 8.0)
        self.assertEqual(set(result), {"schema_version", "platform", "architecture",
            "logical_cpu_count", "memory_gib", "free_disk_gib_on_checked_filesystem",
            "docker_cli_detected", "nvidia_cli_detected"})
    def test_missing_memory(self):
        self.assertIsNone(readiness.snapshot(meminfo="/nonexistent/meminfo")["memory_gib"])

class BenchmarkTests(unittest.TestCase):
    @patch("scripts.benchmark.request")
    def test_metrics_without_raw_response(self, req):
        req.side_effect = [{"version": "test"},
            {"models": [{"name": "test:1", "digest": "test-digest"}]}] + [
            {"done": True, "response": "not retained", "eval_count": 20,
             "eval_duration": 2_000_000_000}] * 3
        result = benchmark.benchmark("test:1", 2)
        self.assertEqual(result["median_tokens_per_second"], 10.0)
        self.assertEqual(len(result["measured_runs"]), 2)
        self.assertNotIn("not retained", json.dumps(result))
        self.assertEqual(req.call_count, 5)
    @patch("scripts.benchmark.request", return_value={"done": True, "eval_count": 0, "eval_duration": 0})
    def test_invalid_metrics(self, req):
        with self.assertRaises(ValueError):
            benchmark.sample("test:1")
    @patch("scripts.benchmark.request")
    def test_missing_model_never_generates(self, req):
        req.side_effect = [{"version": "test"}, {"models": []}]
        with self.assertRaises(ValueError):
            benchmark.benchmark("missing:1", 1)
        self.assertEqual(req.call_count, 2)
    def test_api_path_allowlist(self):
        with self.assertRaises(ValueError):
            benchmark.request("/other")

if __name__ == "__main__":
    unittest.main()
