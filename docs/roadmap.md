# Roadmap

- v0.1: Linux readiness probe, CPU-first local runtime recipe, optional NVIDIA override, fixed-prompt benchmark and automated unit tests.
- v0.2: Open WebUI Compose overlay, Kubernetes example, local and Cloudflare gateway architecture, secure remote-access design. Next: validate these templates on an isolated environment.
- Future evaluation work: synthetic evaluation suite, execution-mode validation, energy measurement protocol, evidence-backed hardware compatibility matrix.
- v0.3: Gitea test forge template, authentik SSO and identity design, network segmentation and private tunnel/overlay guidance.
- v0.4 (in progress): Offline BM25 retrieval baseline using a synthetic corpus; next, compare model-based retrieval and build an isolated local retrieval service and agents with bounded tool access.
- v0.5: Multi-node research orchestration, edge device profiles, repeatable deployment and restore evidence.

These are research milestones, not delivery commitments. Accept each with reproducible tests and documented failure modes. Prefer a proven single machine to unnecessary clusters.

No adoption, community usage or benchmark performance is claimed until demonstrated.
