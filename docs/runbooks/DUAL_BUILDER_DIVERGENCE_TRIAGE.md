# Incident Runbook: Dual-Builder Reproducibility Digest Divergence Triage

## Trigger Condition
Independent hermetic builders A and B emit different SHA-256 digests for the same source commit SHA.

## Triage Steps
1. Block artifact signing and release promotion immediately.
2. Inspect builder environment manifests for unpinned timestamps (`SOURCE_DATE_EPOCH`), locale drift, or non-deterministic archive ordering.
3. Run binary diff inspection between outputs A and B to rule out malicious toolchain injection.
4. Remediate non-determinism or quarantine compromised runner image before re-running build.
