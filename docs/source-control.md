# Self-hosted Git and research provenance

Gitea is the optional local source-control forge for experiment code, manifests, runbooks, issues and reproducible research. Keep operational repositories private. External GitHub/GitLab publication uses a separate sanitized repository and reviewed commits; never mirror private repositories by default.

The [Gitea Compose example](../deploy/gitea/compose.yaml) is an isolated loopback-only test forge with SQLite and persistent storage. It does not expose SSH or enable registration. Choose a verified Gitea image and run from the template's directory only after reviewing port conflicts and backups. Initial setup and administrator creation must be done by an authorized operator locally. Verify all repository visibility settings and sign-up restrictions before connecting clients. Use an independently authenticated HTTPS or SSH remote for real shared usage; the template is not a production setup. For a larger deployment, prefer a reviewed PostgreSQL-backed stack following upstream guidance.

Use Git branches and pull requests with review, masked evidence, test results, and explicit deployment approvals. Treat CI runners as privileged execution surfaces: no untrusted PR builds on your home network or production machines, no Docker socket mounts, no general secrets passed to arbitrary workflows. Isolate runners or leave them disabled; keep backups of Git repositories, databases, attachments, configuration and identity dependencies. Restore into an isolated test environment and verify clone, issue data and access before accepting.

Optional GitOps controllers may reconcile a dedicated test cluster from reviewed, immutable deployment revisions. Keep private state and secrets outside Git; never auto-apply public contributions. The public repository's CI validates only code, not actual infrastructure.

References: [Gitea Docker install](https://docs.gitea.com/installation/install-with-docker/), [Gitea documentation](https://docs.gitea.com/).
