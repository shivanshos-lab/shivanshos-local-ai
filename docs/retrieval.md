# Offline retrieval research baseline

This first v0.4 experiment evaluates lexical retrieval without an LLM, vector database,
network access or additional dependencies. It is a reference for future embedding-based
retrieval, not a production RAG service.

Run from the repository root:

```sh
python3 scripts/retrieval.py --k 2
python3 -m unittest discover -s tests -v
```

The deliberately small [synthetic dataset](../examples/retrieval.synthetic.json)
contains five generic documents and four queries with labeled relevant document IDs.
The evaluator uses deterministic BM25 scoring (k1=1.2, b=0.75), English-oriented
alphanumeric tokenization, and document ID ordering for ties. It reports document IDs
and aggregate recall@k and truncated mean reciprocal rank (MRR@k). Recall measures
the fraction of all relevant documents retrieved; reciprocal rank measures the inverse
rank of the first relevant hit, or zero when no hit occurs.

The fixture is a smoke test, not evidence of real-world retrieval accuracy. Model-based
retrieval, larger datasets, multilingual evaluation and latency measurement are future
experiments. Do not include private documents, actual identifiers or proprietary data in
public fixtures. The CLI reads only the chosen local dataset; IDs are included in its
output, so use synthetic IDs for shareable results.
