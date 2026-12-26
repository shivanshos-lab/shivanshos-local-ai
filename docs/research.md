# Reproducible local AI research

Research questions: Which existing machine is adequate for a given task? How do quantization and context size affect throughput and quality? What is the tradeoff between energy and useful output?

## Baseline
The benchmark uses one fixed synthetic prompt, fixed seed and temperature (which do not guarantee identical output), an output cap of 128 tokens, one excluded warm-up and 1–10 measured rounds. It reports end-to-end wall time and generation throughput from model API counters, not prompt ingestion throughput. Output and raw logs are not persisted by the client.

Run comparisons on the same model digest, runtime version, context setting, prompt set, and power profile. Ensure comparable warm-up and no unrelated workloads. Record hardware class, CPU/GPU execution mode, approximate memory, and ambient conditions privately. A local model tag can change: digest is the comparison identifier where available. Repeat experiments and report variability as well as median.

## Experiment expansion

| Track | Research artifact | Acceptance |
|---|---|---|
| Inference | Latency, tokens/sec, error rates | Repeated local runs with model digest |
| Retrieval (baseline available) | [Synthetic retrieval corpus, recall@k and MRR@k](retrieval.md) | Ground truth and no private data |
| Local agents (planned) | Task success, tool authorization cases | Explicit approval and sandbox boundaries |
| Energy (planned) | Idle/load Wh and task duration | Meter observations and method |
| Multi-node (planned) | Job placement and failure recovery | Verified authenticated access and rollback |

Separate synthetic evaluation from confidential projects. Models, corpora and outputs may have their own licenses and privacy risks. Never commit prompts or data containing personal or proprietary content. Use [the experiment template](../examples/experiment.example.json) for shareable reports after review.
