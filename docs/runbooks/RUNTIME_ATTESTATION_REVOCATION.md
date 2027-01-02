# Incident Runbook: Revoking Running Workload Attestations & Forced Pod Eviction

## Trigger Condition
A previously admitted container digest is retroactively flagged due to a revoked signing certificate or newly disclosed active exploit.

## Automated Containment
1. Append compromised digest to cluster revocation ConfigMap via signed GitOps commit.
2. Continuous runtime attestation controller detects non-compliant running pods.
3. Label impacted pods `quarantine=true`, capture WORM forensic snapshot, and execute controlled eviction once replacement signed digest is ready.
