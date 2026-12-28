# Secret-Zero Workload Identity & Ephemeral Credential Bootstrap Standard

## Principle
No static API keys, long-lived cloud access keys, or plaintext database passwords may be persisted in Git repositories, CI secrets, or Kubernetes Secret manifests.

## Approved Bootstrap Mechanisms
- **CI/CD to Cloud/Sigstore**: Short-lived GitHub Actions OIDC JWT tokens scoped to exact repository and branch ref.
- **Cluster Workloads**: Projected Kubernetes ServiceAccount tokens (`audience`, 1-hour expiry) exchanged for SPIFFE SVIDs and cloud IAM STS credentials.
