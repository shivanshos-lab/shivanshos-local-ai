# Networking: private-first, no mandatory public ingress

Use the existing router and supported equipment. Begin with a single isolated test host, then segment only when supported by the router/switch and justified by the risk.

| Zone | Examples | Access policy |
|---|---|---|
| Management | Operator, SSH, authentik administration, cluster control | Authorized operator only, separate recovery path |
| Research | Open WebUI, model workers, private notebooks | Authenticated users and named service-to-service paths |
| Data | Model artifacts, private corpora, databases and backups | Approved service identities; no public exposure |
| Development | Gitea, isolated CI, test environments | Reviewed source and least-privilege runners |
| Guest / IoT | Shared or unknown devices | No access to lab zones by default |

Use VLANs where supported, otherwise separate networks or workload isolation; verify actual router/firewall/CNI behavior. Keep DHCP reservations and internal DNS records private; use split DNS only after confirming resolution, certificate trust and recovery. Use stable service aliases rather than machine-specific names in deployment templates.

## Remote access options

- **SSH tunneling:** for an authorized administrator, local port forwarding with host-key verification, key authentication and explicit authorization. Do not open raw service ports to the internet.
- **Tailscale:** optional private mesh overlay for managed devices. Use scoped grants, explicit route approval and restricted subnet advertisements only where required. Verify allowed and denied device-to-device access; review tags, key expiry and recovery. Tailscale has a hosted coordination service; it is not necessarily fully sovereign.
- **WireGuard:** optional self-managed encrypted overlay when the operator can securely handle routing, keys, firewall and peers. Do not deploy both overlay designs unnecessarily. Verify route overlaps, endpoint authorization and fail-closed policies.
- **Cloudflare Tunnel + Access:** optional browser-facing, identity-gated reverse access to a limited web application, not the management plane or raw model API. Follow [gateway guidance](gateways.md).

## Design guardrails

Default all services to loopback or private network scopes. Do not assume a host firewall automatically filters every Docker-published port; test binding and reachability independently. Block unsolicited WAN access and avoid enabling UPnP/port forwarding for lab services. Never change router, DNS, firewall or tunnel configurations until the operator has verified an independent access/recovery path. Deny management access from guest devices. Restrict outbound traffic based on workload needs; verify cloud-free workloads do not contact hosted AI endpoints. Logs should contain metadata needed for diagnostics but not raw prompts, secrets or personal identifiers.

Acceptance checks:
1. Record a masked logical network diagram and role matrix.
2. Independently test authorized access and denied access from each zone.
3. Test authentication, certificate and DNS resolution behavior from local and remote clients.
4. Verify public reachability is limited to explicitly approved applications.
5. Test loss of overlay/tunnel without losing local recovery access.
6. Document and review rollback before accepting any network change.

References: [Tailscale access control](https://tailscale.com/docs/features/access-control), [subnet routers](https://tailscale.com/docs/features/subnet-routers), [Cloudflare Tunnel](https://developers.cloudflare.com/tunnel/concepts/).
