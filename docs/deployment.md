# Controlled deployment and recovery

## Preconditions

Use a supported Linux distribution and install Docker/Compose from trusted instructions if not present. Docker access is privileged-equivalent on conventional installs. Do not grant it to untrusted users. Check existing workloads and port 11434 before proceeding; do not stop another deployment. Confirm storage budget and backups.

Review the official [Ollama Docker guide](https://docs.ollama.com/docker), [GPU compatibility](https://docs.ollama.com/gpu), and [Compose GPU guide](https://docs.docker.com/compose/how-tos/gpu-support/). The included Compose configuration is a local starting point, not a fully hardened endpoint.

Use a verified explicit image tag or immutable digest as OLLAMA_IMAGE; record the resolved digest in the private experiment record. The default service binds to IPv4 loopback and disables Ollama cloud features. This is not an air gap: downloads, updates, and other network access may occur. Verify the egress policy separately for sensitive research. Never pull a cloud model for a local-only run.

## Optional NVIDIA

After confirming drivers and NVIDIA Container Toolkit are working on your chosen host:

```sh
docker compose -f compose.yaml -f compose.nvidia.yaml config
docker compose -f compose.yaml -f compose.nvidia.yaml up -d
```

Use the same file combination for inspection and rollback. Verify execution on the intended device with runtime and GPU diagnostics before claiming GPU acceleration. Other GPU vendors and embedded boards may require different runtimes; their setups are not part of this MVP.

## Acceptance

- Readiness check produces only its documented fields.
- `docker compose ps` shows the intended service.
- `curl --fail http://127.0.0.1:11434/api/version` succeeds.
- From a separate device, confirm the service is not reachable over the LAN.
- A local model generation succeeds and the benchmark records measured values.
- Check that no unexpected external requests occur before using confidential inputs.

For remote use, prefer authenticated SSH forwarding over exposing the API:
`ssh -N -L 11434:127.0.0.1:11434 USER@HOST_ALIAS`
Use actual values privately and verify the host key. The built-in client is for the same host or this explicitly established loopback tunnel only. Never forward the local port to the public internet.

## Recovery

Stop only this Compose project using `docker compose down`. The named volume is retained unless explicitly removed. Do not use volume deletion as routine cleanup. Back up model metadata, configurations, and experiment artifacts to an independent private location; for model volumes, stop the lab service for a consistent backup or use a verified snapshot method. Restore to an isolated test project and verify model digest and API health before accepting a recovery. Do not overwrite an existing model volume without a verified backup.
