# Cryptographic Merkle Tree Consistency & Inclusion Verification

## Split-View Attack Mitigation
To prevent a compromised transparency log operator from serving divergent ledger histories to different verifiers, the supply chain pipeline enforces both inclusion proofs and consistency proofs.

## Verification Primitives
- **Inclusion Proof**: Verifies leaf hash $L_i$ reconstructs the signed tree head (STH) root $R_n$.
- **Consistency Proof**: Verifies an older signed checkpoint $R_m$ is a strict append-only prefix of newer checkpoint $R_n$ ($m \le n$).
- **Witness Cosigning**: Independent quorum witnesses cosign STH checkpoints every 60 seconds.
