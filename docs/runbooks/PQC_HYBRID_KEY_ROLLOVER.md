# Operational Runbook: Post-Quantum Hybrid Key Rollover Procedure

## Overview
Provides zero-downtime instructions for rotating dual-algorithm (ECDSA P-256 + ML-DSA-65) artifact signing keys without disrupting Kubernetes admission verification.

## Rollover Phases
1. **Stage Trust Anchor**: Append new hybrid public key bundle to Kyverno `ClusterPolicy` trust store alongside existing active key.
2. **Switch Signing Active Key**: Update CI/CD KMS reference to sign new releases using the new hybrid key version.
3. **Drain Legacy Releases**: Verify all running workloads match newly signed digests via `/api/v1/drift/verify`.
4. **Retire Old Key**: Remove superseded key from active admission policy while preserving read-only archive for historical audit verification.
