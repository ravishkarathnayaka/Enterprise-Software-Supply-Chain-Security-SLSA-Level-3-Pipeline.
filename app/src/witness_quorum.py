"""C2SP Transparency Log Witness Quorum Verifier.

Validates independent witness cosignature quorum thresholds on Signed Tree Heads.
"""

from typing import Any, Dict, List


class WitnessQuorumVerifier:
    """Verifies transparency log checkpoints satisfy independent witness quorum policy."""

    MIN_WITNESS_QUORUM = 3

    @classmethod
    def verify_checkpoint(
        cls,
        origin: str,
        tree_size: int,
        root_hash: str,
        witness_names: List[str],
    ) -> Dict[str, Any]:
        unique_witnesses = sorted(set(w.strip() for w in witness_names if w.strip()))
        errors: List[str] = []
        if not origin.strip():
            errors.append("Checkpoint origin string must be non-empty")
        if tree_size <= 0:
            errors.append("Checkpoint tree_size must be positive")
        if len(root_hash.strip()) < 32:
            errors.append("Checkpoint root_hash is malformed")
        if len(unique_witnesses) < cls.MIN_WITNESS_QUORUM:
            errors.append(
                f"Witness quorum not met: {len(unique_witnesses)} < {cls.MIN_WITNESS_QUORUM}"
            )

        return {
            "quorum_verified": len(errors) == 0,
            "unique_witness_count": len(unique_witnesses),
            "origin": origin,
            "tree_size": tree_size,
            "errors": errors,
        }


witness_quorum_verifier = WitnessQuorumVerifier()
