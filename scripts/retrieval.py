#!/usr/bin/env python3
"""Offline lexical retrieval baseline for a synthetic corpus (no model or network)."""
import argparse
import json
import math
import re
from collections import Counter
from pathlib import Path

DEFAULT_DATA = Path(__file__).resolve().parents[1] / "examples" / "retrieval.synthetic.json"


def tokens(text):
    return re.findall(r"[a-z0-9]+", text.lower())


def validate(data):
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        raise ValueError("Expected dataset schema_version 1")
    docs, queries = data.get("documents"), data.get("queries")
    if not isinstance(docs, list) or not docs or not isinstance(queries, list) or not queries:
        raise ValueError("Expected nonempty documents and queries")
    for collection, field in ((docs, "text"), (queries, "text")):
        ids = set()
        for item in collection:
            if not isinstance(item, dict):
                raise ValueError("Expected an object")
            ident, content = item.get("id"), item.get(field)
            if not isinstance(ident, str) or not ident or ident in ids:
                raise ValueError("IDs must be unique nonempty strings")
            if not isinstance(content, str) or not tokens(content):
                raise ValueError("Text must contain at least one token")
            ids.add(ident)
    doc_ids = {d["id"] for d in docs}
    for q in queries:
        rel = q.get("relevant")
        if (not isinstance(rel, list) or not rel or
                any(not isinstance(i, str) or i not in doc_ids for i in rel) or
                len(set(rel)) != len(rel)):
            raise ValueError("Relevant IDs must be unique known document IDs")


def rank(docs, query, k):
    """BM25 with fixed k1=1.2, b=0.75; break score ties by document ID."""
    counts = [Counter(tokens(d["text"])) for d in docs]
    lengths = [sum(c.values()) for c in counts]
    avg = sum(lengths) / len(lengths)
    terms = set(tokens(query))
    scores = []
    for doc, count, length in zip(docs, counts, lengths):
        score = 0.0
        for term in sorted(terms):
            tf = count[term]
            if not tf:
                continue
            df = sum(term in other for other in counts)
            idf = math.log1p((len(docs) - df + 0.5) / (df + 0.5))
            score += idf * tf * 2.2 / (tf + 1.2 * (0.25 + 0.75 * length / avg))
        if score > 0:
            scores.append((doc["id"], score))
    scores.sort(key=lambda pair: (-pair[1], pair[0]))
    return [ident for ident, _ in scores[:k]]


def evaluate(data, k):
    validate(data)
    if type(k) is not int or not 1 <= k <= len(data["documents"]):
        raise ValueError("k must be between 1 and corpus size")
    rows = []
    for query in data["queries"]:
        retrieved = rank(data["documents"], query["text"], k)
        relevant = set(query["relevant"])
        hits = [n for n, ident in enumerate(retrieved, 1) if ident in relevant]
        rows.append({
            "query_id": query["id"],
            "retrieved_ids": retrieved,
            "recall_at_k": len(hits) / len(relevant),
            "reciprocal_rank_at_k": 1 / hits[0] if hits else 0.0,
        })
    return {
        "schema_version": 1, "method": "bm25", "k": k,
        "document_count": len(data["documents"]), "query_count": len(rows),
        "mean_recall_at_k": sum(r["recall_at_k"] for r in rows) / len(rows),
        "mrr_at_k": sum(r["reciprocal_rank_at_k"] for r in rows) / len(rows),
        "queries": rows,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", type=Path, default=DEFAULT_DATA)
    parser.add_argument("--k", type=int, default=2)
    args = parser.parse_args()
    try:
        data = json.loads(args.dataset.read_text(encoding="utf-8"))
        print(json.dumps(evaluate(data, args.k), indent=2))
    except (OSError, ValueError):
        parser.exit(1, "Retrieval evaluation failed: check dataset and k.\n")


if __name__ == "__main__":
    main()
