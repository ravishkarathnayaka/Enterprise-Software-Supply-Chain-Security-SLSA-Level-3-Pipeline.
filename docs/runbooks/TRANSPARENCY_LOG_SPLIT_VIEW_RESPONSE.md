# Emergency Runbook: Transparency Log Split-View / Checkpoint Divergence

## Severity: P0 - Critical Cryptographic Integrity Failure
## Trigger
Witness quorum detects two signed tree heads (STH) at identical tree sizes with conflicting Merkle root hashes.

## Containment Steps
1. Switch admission controllers to strict offline pinned trust bundle verification.
2. Freeze all automated production container promotions.
3. Preserve conflicting signed checkpoints as cryptographic fraud proof.
4. Re-anchor artifact verification against secondary independent mirror ledger.
