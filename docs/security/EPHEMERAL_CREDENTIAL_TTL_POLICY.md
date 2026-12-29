# Maximum Lifetime & Ephemeral Credential TTL Policy

## Mandatory Token Lifetime Ceilings
| Credential Class | Maximum Allowed TTL | Renewal Mechanism |
| :--- | :--- | :--- |
| GitHub Actions OIDC JWT | 15 minutes | Per-job issuance |
| Fulcio Keyless Signing Cert | 10 minutes | Single-artifact signing |
| SPIFFE Workload SVID | 60 minutes | Automated SPIRE Agent rotation |
| Kubernetes Projected SA Token | 60 minutes | Kubelet atomic mount refresh |
| Cloud STS Federated Session | 60 minutes | OIDC WebIdentity re-exchange |
