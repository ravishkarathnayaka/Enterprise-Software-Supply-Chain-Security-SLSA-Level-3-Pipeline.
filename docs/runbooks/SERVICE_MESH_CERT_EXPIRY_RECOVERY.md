# Operational Runbook: Service Mesh Root CA & SVID Expiry Recovery

## Alert Condition
Prometheus fires `MeshRootCAExpiringSoon` (< 7 days) or east-west mTLS handshakes fail with `CERTIFICATE_VERIFY_FAILED`.

## Recovery Sequence
1. Inspect active mesh trust bundle expiration via `kubectl get configmap -n istio-system istio-ca-root-cert`.
2. Provision new intermediate CA certificate from enterprise KMS/Vault PKI engine.
3. Perform dual-root trust bundle rollout prior to switching active signing CA.
4. Trigger rolling restart of workloads in `enterprise-sec-pipeline` and verify mTLS status.
