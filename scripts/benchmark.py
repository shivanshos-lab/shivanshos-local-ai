#!/usr/bin/env python3
"""Measure local Ollama generation; retain only aggregate metrics, not outputs."""
import argparse
import json
import statistics
import time
import urllib.request

BASE = "http://127.0.0.1:11434"
PROMPT = "Explain why reusing a working computer can be useful for a research lab in three short bullet points."

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

def request(path, payload=None):
    if path not in ("/api/generate", "/api/version", "/api/tags"):
        raise ValueError("Unsupported local API path")
    data = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request(BASE + path, data=data,
        headers={"Content-Type": "application/json"})
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())
    with opener.open(req, timeout=300) as response:
        return json.load(response)

def sample(model):
    start = time.monotonic()
    result = request("/api/generate", {
        "model": model, "prompt": PROMPT, "stream": False,
        "options": {"temperature": 0, "seed": 42, "num_predict": 128},
        "keep_alive": "5m",
    })
    elapsed = time.monotonic() - start
    if result.get("done") is not True:
        raise ValueError("Generation did not finish")
    count, duration = result.get("eval_count"), result.get("eval_duration")
    if type(count) is not int or type(duration) is not int or count <= 0 or duration <= 0:
        raise ValueError("Missing valid generation metrics")
    return {"wall_seconds": round(elapsed, 3), "output_tokens": count,
            "tokens_per_second": round(count * 1e9 / duration, 3)}

def benchmark(model, runs):
    version = request("/api/version")["version"]
    models = request("/api/tags").get("models", [])
    match = next((item for item in models if model in (item.get("name"), item.get("model"))), None)
    if not match:
        raise ValueError("Model tag must match an installed local model exactly")
    sample(model)  # warm-up excluded
    rows = [sample(model) for _ in range(runs)]
    return {"schema_version": 1, "model": model, "model_digest": match.get("digest"),
            "runtime_version": version, "prompt_id": "reuse-lab-v1",
            "temperature": 0, "seed": 42, "num_predict": 128,
            "warmup_runs": 1, "measured_runs": rows,
            "median_wall_seconds": statistics.median(r["wall_seconds"] for r in rows),
            "median_tokens_per_second": statistics.median(r["tokens_per_second"] for r in rows)}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", required=True)
    parser.add_argument("--runs", type=int, default=3, choices=range(1, 11), metavar="1..10")
    args = parser.parse_args()
    try:
        print(json.dumps(benchmark(args.model, args.runs), indent=2))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, "Benchmark failed; check the local runtime, model and resources.\n")

if __name__ == "__main__":
    main()
