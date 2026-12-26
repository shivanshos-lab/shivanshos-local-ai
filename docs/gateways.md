# AI gateways and optional secure remote access

## Local AI gateway (design)

A local gateway such as LiteLLM can normalize access to an OpenAI-compatible API for notebooks and agents. Run it only after reviewing the version and adapter configuration. Route exclusively to installed local models by default, using explicit model aliases and authenticated requests. Require per-client authorization and rate limits, restrict network access to approved callers, bound model concurrency, disable raw prompt logging, and keep keys in a vault. Reject unknown aliases and fail closed if the local backend is unavailable; never auto-fallback to a hosted service. Test allowed and denied requests, timeouts and log redaction using synthetic inputs.

See [LiteLLM documentation](https://docs.litellm.ai/). This release does not include a live proxy deployment.

## Cloudflare Access and Tunnel (optional, not local-only)

A managed tunnel can connect an authenticated remote user to Open WebUI without opening origin inbound ports. Keep the local UI and Ollama loopback-bound. Deploy the connector on the origin or an explicitly authorized network segment. Create the Access application and narrow allow policy with MFA before publishing a route, enable origin-side Access token validation where supported, and test unauthenticated and unauthorized access from an independent client. No raw inference, dashboards, cluster API, SSH password login or databases should be publicly exposed via this example. Keep Open WebUI authentication enabled as a separate layer. Verify origin certificates and do not disable TLS verification for HTTPS origins. Test file uploads, sessions and streaming only with synthetic content.

Use a private named tunnel and a dedicated test hostname; do not use anonymous quick tunnels. Tokens and account identifiers remain private. To withdraw access, disable the route, revoke relevant credentials, verify public access is denied and retain local availability. Cloudflare processes traffic for this path; do not claim it keeps all request data inside the lab.

References: [Tunnel fundamentals](https://developers.cloudflare.com/tunnel/concepts/), [private web apps](https://developers.cloudflare.com/cloudflare-one/setup/secure-private-apps/private-web-app/), [Access protection](https://developers.cloudflare.com/cloudflare-one/access-controls/access-settings/require-access-protection/).

## Cloudflare AI Gateway (separate optional research route)

Cloudflare AI Gateway provides hosted provider routing and related observability, rate limiting and caching features. Configure it only in a separate experimental client with explicit consent to send selected inputs outside the lab. Use synthetic or public inputs; review provider terms and gateway data handling, explicitly disable or minimize request/response content logging and caching, and set usage/rate/cost limits where supported. Store API keys privately; never put them into examples. No automatic fallback from local-only workflows. Verify that local calls do not touch the gateway, hosted calls use the intended provider, and denied calls fail closed. Disable the integration and revoke its credentials when finished.

Reference: [Cloudflare AI Gateway setup](https://developers.cloudflare.com/ai-gateway/get-started/). Separate from Cloudflare Tunnel/Access, and not needed for Ollama or Open WebUI.
