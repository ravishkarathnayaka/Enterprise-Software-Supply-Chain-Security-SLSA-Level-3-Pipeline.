# Threat Model: OCI Multi-Arch Index & Manifest MediaType Confusion

## Attack Vector
Adversary crafts a polyglot OCI image index where an attestation mediaType is confused with a runnable container layer, or swaps an unverified architecture entry inside a multi-arch manifest list.

## Controls Enforced
1. Strict mediaType allowlisting during OCI 1.1 referrer verification.
2. Per-platform digest pinning and signing of every architecture manifest (`linux/amd64`, `linux/arm64`) inside OCI Image Indexes.
3. Kyverno digest resolution verifies signatures on the resolved platform manifest prior to containerd pull.
