# Threat Model: GitOps Controller Privilege Escalation & Repo Spoofing

## Attack Surface
Because GitOps controllers hold cluster reconciliation permissions, a compromised controller or spoofed Git webhook could deploy rogue workloads across namespaces.

## Defense-in-Depth Mitigations
- **Namespace-Scoped Controllers**: Separate reconciliation service accounts per tenant namespace; prohibit cluster-admin bindings.
- **Independent Admission Gate**: Kyverno verifies Cosign signatures independently of the GitOps controller; even a compromised controller cannot schedule unsigned images.
- **Signed Git Commits**: Controller refuses to sync commits lacking valid maintainer GPG/SSH signatures.
