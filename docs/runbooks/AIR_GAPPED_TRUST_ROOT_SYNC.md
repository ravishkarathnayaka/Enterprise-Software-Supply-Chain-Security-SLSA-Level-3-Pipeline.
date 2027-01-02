# Operational Runbook: Air-Gapped Cluster Offline Sigstore & TUF Trust Root Sync

## Purpose
Guides operators through safely transferring updated TUF `root.json` and Sigstore `trusted_root.json` bundles into disconnected sovereign environments.

## Procedure
1. Export signed offline trust bundle and verify 3-witness C2SP checkpoint on staging bastion.
2. Record SHA-256 checksum on dual-custody transfer media.
3. Verify checksum inside air-gapped enclave and apply immutable ConfigMap via local GitOps mirror.
4. Run offline Cosign bundle verification smoke test against canary pod digest.
