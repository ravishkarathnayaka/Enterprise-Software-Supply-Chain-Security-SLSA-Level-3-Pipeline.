# Hermetic Build Network Isolation & Deterministic Input Specification

## SLSA Level 4 Hermeticity Requirements
A build is strictly hermetic when all source files, compilers, and third-party packages are pre-fetched and verified by cryptographic hash prior to disconnecting the builder from all external networks.

## Enforcement Stages
1. **Fetch Phase**: Pull pinned wheels and base images into an air-gapped content-addressable store (CAS).
2. **Verify Phase**: Validate SHA-512 hashes of every fetched artifact against the signed dependency lockfile.
3. **Isolated Compile Phase**: Execute build inside a `--network=none` ephemeral container with `SOURCE_DATE_EPOCH` pinned.
4. **Attest Phase**: Record exact CAS digest trees into the SLSA v1.0 `resolvedDependencies` block.
