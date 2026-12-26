# Modular platform architecture

## Design principles
Reuse first; local data first; no mandatory cloud account; Linux-first but hardware-agnostic; explicit opt-in for remote exposure and hosted AI; reproducible experiments; recovery before irreversible changes.

| Layer | Recommended option | Scope |
|---|---|---|
| Hardware | Reused laptop, desktop, GPU workstation, ARM/edge board | Select by measured capacity and energy |
| Host | Supported Linux distribution, firmware and driver baseline | Operator-managed, audit first |
| Containers | Docker Engine / Compose; containerd for Kubernetes | Baseline Compose config |
| Orchestration | Kubernetes or lightweight K3s | Optional example, not required for a single node |
| Inference | Ollama CPU/GPU; alternative runtimes evaluated separately | Local model server |
| UI | Open WebUI | Optional Compose overlay |
| Local API gateway | LiteLLM or another reviewed OpenAI-compatible proxy | Design only; authenticated, explicit allowlist |
| Cloud AI gateway | Cloudflare AI Gateway | Optional separate hosted-provider research route |
| Identity / SSO | authentik, OIDC, MFA and scoped service accounts | Design; no live provider configuration |
| Private networking | Segmented LAN, DNS, optional Tailscale or WireGuard | Design; no host or router changes |
| Remote access | SSH; optional Cloudflare Tunnel + Access | Identity-gated UI only |
| Retrieval | Qdrant or PostgreSQL/pgvector; local embeddings | Planned |
| Agents / integration | MCP, sandboxed agents, notebook clients | Planned; scoped tool grants |
| Observability | Prometheus, Grafana, GPU exporter | Planned; no public metrics endpoint |
| Storage | Local SSD, persistent volumes, independent backup | Baseline model and UI persistence |
| Dev workflow | Gitea private forge; sanitized GitHub/GitLab publication, CI and optional GitOps | Gitea example and unit tests; no automatic deployment |
| Fleet management | Inventory aliases, Ansible, maintenance and recovery gates | Planned, read-only by default |

## Data flow

```text
MANAGEMENT ZONE (restricted)
Operator -> authentik (SSO policy) / SSH / cluster control
Developer -> Gitea (private source control) -> isolated CI (planned)

LOCAL ZONE (default)
User or notebook -> Open WebUI / local client -> Ollama -> local model data
                 -> optional local authenticated gateway -> Ollama
                 -> future local retrieval / approved agent tools

OPTIONAL REMOTE ACCESS (explicit consent)
Authorized user -> Cloudflare Access -> Tunnel -> Open WebUI
                         (never the raw Ollama endpoint)

OPTIONAL HOSTED RESEARCH (separate consent and policy)
Synthetic/public requests -> Cloudflare AI Gateway -> approved external provider
(no automatic fallback from confidential local workflows)
```

Keep private prompt and document traffic local by default. Cloudflare remote access crosses a third-party network; the AI Gateway route sends selected AI request content outside the homelab. Neither is strictly local-only. Cloud gateway credentials, tunnel tokens, account IDs, domains and private model data stay in a vault. Open-source toolkit does not mean that every vendor component, model, or hosted service is open source; review individual license and service terms.

## Build sequence
1. Single CPU node: readiness, model serving, synthetic benchmark.
2. GPU node: optional GPU reservation; measured acceleration and thermal/power checks.
3. UI: private authenticated setup, local model connection, offline model selection.
4. Identity and private networking: establish role policies, independent recovery, segmentation and Gitea source control.
5. Gateway: locally authenticated routing, no fallback and no raw prompts in logs.
6. Cluster: homogeneous or mixed worker roles; persistent storage, RBAC, network policy and recovery.
7. Retrieval, agents, observability and edge experimentation: add after acceptance checks.

Each tier must have a rollback plan, known limits and measured results; do not advertise untested capabilities as shipped.
