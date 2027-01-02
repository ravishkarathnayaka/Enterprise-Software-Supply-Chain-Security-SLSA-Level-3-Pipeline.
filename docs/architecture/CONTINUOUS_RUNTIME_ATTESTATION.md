# Continuous Post-Admission Runtime Attestation & Live Memory Integrity

## Beyond Point-in-Time Admission
Kubernetes admission verification validates container integrity at pod creation time, but long-lived workloads require continuous re-attestation against runtime drift, library injection, and revoked signatures.

## Verification Loop
1. Periodic kubelet/eBPF sensor collects live container image digests and mounted executable hashes.
2. Telemetry engine correlates running hashes against active Rekor/TUF revocation feeds.
3. Workloads failing continuous attestation are cordoned, snapshotted, and rotated automatically.
