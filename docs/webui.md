# Optional Open WebUI

Use a separately verified Open WebUI image version. Read the [upstream setup guide](https://docs.openwebui.com/getting-started/quick-start/) and [environment variables](https://docs.openwebui.com/reference/env-configuration/).

On the same host, set the local environment privately (do not commit secret values):

```sh
export WEBUI_IMAGE='ghcr.io/open-webui/open-webui:REPLACE_WITH_VERIFIED_TAG'
read -r -s -p 'Persistent random WebUI secret from vault: ' WEBUI_SECRET_KEY; echo
export WEBUI_SECRET_KEY
docker compose -f compose.yaml -f compose.webui.yaml up -d
```

Requires Bash for the interactive read. Supply the same strong generated secret from a private vault on future launches. Compose may expose resolved configuration to anyone with Docker access; do not publish config output.

Use http://127.0.0.1:3000 from the local host. Set up the initial administrator in isolation and disable further public signups in the admin settings. Confirm authentication is enforced, disable external provider integrations, check the persistent settings and choose an installed local model. Offline-mode settings do not substitute for firewall and egress verification. Do not enable arbitrary tools or plugins.

For GPU mode include compose.nvidia.yaml as an additional file for all lifecycle commands. Back up the UI data separately; it may contain conversations and documents. Stop this project with the same Compose file set using down, without deleting its volumes.

This overlay is a configuration example; actual UI startup and authentication require host testing.
