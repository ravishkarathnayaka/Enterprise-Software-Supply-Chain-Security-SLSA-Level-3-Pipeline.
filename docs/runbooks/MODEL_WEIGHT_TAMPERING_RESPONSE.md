# Incident Runbook: AI/ML Model Weight Integrity Failure & Quarantine

## Severity: P0 - Critical
## Detection Signal
Inference startup verification or `/api/v1/ml/model/verify` reports a SHA-256 hash mismatch or detects disallowed pickle bytecode inside model storage.

## Containment Steps
1. Abort model loading immediately (fail-closed startup probe).
2. Quarantine inference pod and revoke read-write access to model object bucket.
3. Audit bucket access logs and verify Sigstore bundle signature on last known-good model revision.
4. Restore verified `safetensors` weights from immutable versioned backup.
