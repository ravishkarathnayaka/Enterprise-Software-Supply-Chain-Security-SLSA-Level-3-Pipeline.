# GitOps Cryptographically Signed Reconciliation Architecture

## Overview
All Kubernetes state transitions are driven exclusively by pull-based GitOps controllers (ArgoCD / Flux) enforcing GPG/SSH commit signature verification and OCI Helm chart Cosign verification before applying manifests.

```mermaid
flowchart LR
    A["Signed Git Commit (GPG/SSH)"] --> B["GitOps Source Controller"]
    B --> C{"Signature Valid & Branch Protected?"}
    C -->|Yes| D["Reconcile + Kyverno Admission"]
    C -->|No| E["Halt Sync + Emit P1 Alert"]
```

## Core Invariants
- **Zero Human `kubectl apply`**: Direct cluster write RBAC is disabled for human accounts outside audited break-glass flows.
- **Verified Commit Ancestry**: Controllers reject unsigned commits, force-pushed histories, and untrusted committer keys.
- **Continuous Drift Healing**: Self-heal reconciles unauthorized live cluster mutations within 60 seconds.
