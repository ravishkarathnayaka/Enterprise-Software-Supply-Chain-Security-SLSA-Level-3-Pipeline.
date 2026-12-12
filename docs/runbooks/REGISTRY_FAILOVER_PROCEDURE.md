# Operational Runbook: Regional OCI Container Registry Failover

## Trigger Conditions
Primary container registry (`ghcr.io`) experiences sustained HTTP 5xx outages exceeding SLA thresholds during production scale-out.

## Failover Steps
1. Verify secondary mirror parity and OCI referrer digest alignment using `scripts/verify_oci_mirror_parity.py`.
2. Enable Kyverno image registry mirror mutating rule pointing to secondary verified regional registry.
3. Confirm Cosign verification passes against the mirrored digest without relaxing signature policies.
4. Restore primary registry routing once health probes remain green for 30 minutes.
