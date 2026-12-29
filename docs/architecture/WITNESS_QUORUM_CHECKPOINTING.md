# Independent Quorum Witness Cosigning for Transparency Log Checkpoints

## Purpose
Eliminates single-operator trust in transparency logs by requiring independent witness organizations to verify append-only consistency proofs and cosign every Signed Tree Head (STH) checkpoint.

## Quorum Verification Rules
- **Minimum Witness Threshold**: At least 3 distinct witness cosignatures across independent autonomous systems.
- **Checkpoint Format**: C2SP Signed Note format carrying origin string, tree size, root hash, and timestamped Ed25519/ML-DSA cosignatures.
- **Divergence Alarm**: Any witness observing an inconsistent root triggers an immediate cluster-wide admission freeze.
