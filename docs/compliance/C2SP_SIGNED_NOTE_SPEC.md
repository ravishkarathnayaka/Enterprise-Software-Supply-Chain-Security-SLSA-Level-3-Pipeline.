# C2SP Signed Note & Witness Checkpoint Format Compliance

## Specification Reference
Implements the Community Cryptography Specification Project (C2SP) `signed-note` and `tlog-checkpoint` conventions for portable transparency checkpoints.

## Structural Invariants
- Origin line uniquely identifies the transparency log instance.
- Positive integer tree size followed by base64-encoded 32-byte SHA-256 root hash.
- Blank separator line followed by one or more `— <name> <base64-signature>` witness lines.
