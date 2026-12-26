# Identity, SSO and trust

Use authentik as an optional self-hosted identity provider for human users and groups. Authentik is not a secrets vault, hardware attestation system or replacement for host-level authentication.

Use the current [authentik Docker Compose installation](https://docs.goauthentik.io/install-config/install/docker-compose/) from a reviewed version, in a separate project with persistent database and independent backups. Generate installation secrets privately, keep bootstrap administration on a restricted management path, review listening interfaces and ensure secure HTTPS before using real identities. No live authentik credentials or generated provider config are included.

## Proposed trust design

| Identity | Authentication | Scope |
|---|---|---|
| Operator | Strong MFA/passkeys where supported and independent recovery | Management plane only |
| Researcher | OIDC/SSO, role membership | UI and experiment repositories |
| Service | Dedicated scoped credentials | Named API/service only |
| Agent | Separate constrained service identity | Approved tools, no inherited admin |
| Machine | Host keys, device identity and inventory alias | Authorized device roles |

Create separate OAuth2/OIDC providers for Gitea and Open WebUI. Use exact callback URLs (no wildcard), minimum scopes, HTTPS issuer validation, and client secrets stored securely. Review group claims, default user roles, authorization mapping, sign-up behavior, account linking and logout. Keep Gitea and WebUI authorization policies distinct from authentik authentication. For WebUI, refer to its [SSO guidance](https://docs.openwebui.com/features/authentication-access/auth/sso/).

For remote UI access, Cloudflare Access may enforce an additional identity boundary; do not assume it automatically grants or synchronizes application permissions. Maintain independently tested break-glass access to the management plane, with vaulted recovery credentials. Test unauthorized user rejection, least-privilege assignment, MFA, revocation, session expiry, and recovery before integrating a live service.

For future fleet identity, explore machine passports: typed inventories and attestations, versioned policy and evidence without real personal identities or device details in public Git. Identity templates are a design direction, not an implemented enrollment service.

No real IdP, user, domain, token or provider binding is configured by this package.
