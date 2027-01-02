# Air-Gapped Sovereign Environment Signed Bundle Distribution (Zarf / OCI)

## Objective
Enables deterministic deployment of SLSA Level 4 verified workloads into sovereign, classified, or disconnected Kubernetes clusters lacking outbound Internet connectivity to public Rekor or Fulcio endpoints.

## Bundle Contents
- Immutable OCI image tarballs with preserved SHA-256 manifest digests.
- Offline Sigstore verification bundles containing Fulcio leaf certificates, RFC 6962 Merkle inclusion proofs, and C2SP witness-cosigned checkpoints.
- Offline pinned TUF `trusted_root.json` metadata snapshot.
