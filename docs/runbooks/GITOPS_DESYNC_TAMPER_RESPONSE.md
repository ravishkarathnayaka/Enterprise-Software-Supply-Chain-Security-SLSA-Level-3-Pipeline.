# Incident Runbook: GitOps Reconciliation Desync & Unauthorized Cluster Mutation

## Detection Trigger
ArgoCD / Flux controller emits `GitOpsOutOfSyncPersistent` alert or Kubernetes Audit Sink logs direct `PATCH`/`UPDATE` from a non-controller principal.

## Response Procedure
1. Capture live diff between desired signed Git state and actual cluster state.
2. Inspect Kubernetes API audit logs to identify the mutating identity and source IP.
3. Revoke compromised service account or break-glass credential immediately.
4. Trigger forced GitOps hard refresh and verify Kyverno background compliance report returns zero failures.
