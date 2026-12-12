# Multi-Region OCI Registry Replication & Referrer Integrity Specification

## Objective
Guarantees high availability and cryptographic parity of signed container images, SBOMs, VEX documents, and SLSA attestations across geographically distributed registries.

## OCI 1.1 Referrers API Guarantees
- **Atomic Bundle Replication**: Replicate image manifests together with all attached OCI referrers (`.sig`, `.att`, `.sbom`).
- **Digest Preservation**: Secondary regional mirrors must preserve exact manifest SHA-256 digests without re-compression.
- **Fail-Closed Verification**: Regional clusters verify Cosign signatures independently before admitting workloads.
