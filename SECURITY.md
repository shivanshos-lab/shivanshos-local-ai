# Security and privacy

Use local-only access by default. Treat the inference API as untrusted input and never assume it enforces authentication. Do not grant models or agents shell, network, credentials or file access without an explicit scoped design and approval.

Report vulnerabilities privately through the repository's private vulnerability reporting feature once enabled. If it is not enabled, use a private maintainer contact established by the project owner; do not post exploit details or credentials in public issues.

Keep private inventories, access grants, account identifiers, raw logs, and confidential datasets outside this repository. Review staged files and history before release. A secret exposed in Git history requires rotation and history remediation, not just removal from the newest commit.
