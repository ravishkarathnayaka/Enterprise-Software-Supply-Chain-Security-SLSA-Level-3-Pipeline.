# Operational Runbook: Multi-Cloud KMS Signing Provider Regional Failover

## Trigger Condition
Primary Cloud KMS endpoint returns HTTP 5xx or throttling errors preventing CI artifact signing.

## Failover Steps
1. Validate secondary KMS public key is active in Kyverno `sigstore-trusted-root-bundle` ConfigMap.
2. Switch pipeline KMS URI variable to secondary FIPS 140-3 KMS key ARN/resource path.
3. Execute canary build and verify Cosign signature + Rekor inclusion proof.
4. Record failover window in SOC change audit log.
