# ShivanshOS Local AI

**Reuse hardware. Run AI locally. Make experiments reproducible.**

An open toolkit for turning existing laptops, desktops, retired workstations and small computers into a research and development homelab for local AI. Start with one machine and expand only when an experiment demands it.

This is an independent community-oriented edition, not a copy of a private deployment. It does not contain real infrastructure inventories, user data, credentials, or production configurations.

## What it enables

- Assess reusable Linux hardware without privileged changes or collecting machine identities.
- Run local language model inference using CPU or an optional supported NVIDIA GPU.
- Compare latency and generation throughput under consistent experimental settings.
- Separate research artifacts, model licenses, and private data from shareable tooling.
- Evaluate an offline lexical retrieval baseline using synthetic data; extend into agents, secure gateways and multi-node workflows through gated experiments.
- Add an optional Open WebUI front end and evaluate Kubernetes for heterogeneous hardware.

## Architecture

```
Existing hardware
  ├─ Operator laptop         : development, notebooks, orchestration
  ├─ Reused desktop           : local inference, model storage
  ├─ Optional GPU workstation : accelerated inference
  └─ Optional small device    : edge experiments and monitoring

Local runtime → experiments → masked metrics → reproducible reports
       ↑
Read-only readiness check → operator approval → controlled deployment
```

These are roles, not required purchases. A single Linux computer can perform all three core tasks: inventory, inference and evaluation.

## Quick start (Linux)

Prerequisites: Python 3.10+, Docker Engine with Compose v2 for the container route, and sufficient disk and memory for a chosen model. If the machine already runs Ollama, skip deployment and use the existing loopback endpoint only if you administer it.

1. Run the read-only hardware readiness check:

   ```sh
   python3 scripts/readiness.py
   ```

2. Review [hardware reuse and safety](docs/hardware.md) and [deployment](docs/deployment.md). Choose a published Ollama image tag or digest from the official registry, and set it explicitly:

   ```sh
   export OLLAMA_IMAGE='ollama/ollama:REPLACE_WITH_VERIFIED_TAG'
   docker compose config
   docker compose up -d
   ```

   Replace the placeholder before running Compose. For an NVIDIA GPU, use the optional override only after confirming driver and container toolkit compatibility.

3. Choose a local model tag from the Ollama library. Check its license, size and capabilities. The following pulls model data from the registry; it does not train a model.

   ```sh
   export MODEL='REPLACE_WITH_VERIFIED_LOCAL_MODEL_TAG'
   docker compose exec ollama ollama pull "$MODEL"
   docker compose exec ollama ollama list
   ```

4. Run a small experiment and write aggregate metrics to a local ignored folder:

   ```sh
   mkdir -p results
   python3 scripts/benchmark.py --model "$MODEL" --runs 3 > results/benchmark.json
   ```

5. Use [research protocol](docs/research.md) to compare results fairly. Run tests with `python3 -m unittest discover -s tests -v`.

## Project status

Early MVP (v0.3). The hardware probe and benchmark client have automated tests. Compose UI, Gitea and Kubernetes resources are reviewable configuration examples, not verified deployments. Actual inference, GPU performance, cluster, Gitea, identity, networking, access and gateway integrations require host testing. A synthetic offline retrieval baseline is available; model-based retrieval, local agents, monitoring and edge inference remain roadmap items.

## Documentation

- [Full modular platform architecture](docs/platform.md)
- [Open WebUI](docs/webui.md)
- [Self-hosted source control with Gitea](docs/source-control.md)
- [Identity, authentik and SSO](docs/identity.md)
- [Private networking, tunnels and overlays](docs/networking.md)
- [Kubernetes and K3s](docs/kubernetes.md)
- [Local AI gateway, Cloudflare Access / Tunnel and Cloudflare AI Gateway](docs/gateways.md)
- [Hardware reuse and safety](docs/hardware.md)
- [Deployment and recovery](docs/deployment.md)
- [Research protocol](docs/research.md)
- [Offline retrieval baseline](docs/retrieval.md)
- [Roadmap](docs/roadmap.md)
- [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

Project code is licensed under the MIT License. Third-party runtimes, model weights and datasets have separate terms. Nothing here includes or redistributes model weights.
