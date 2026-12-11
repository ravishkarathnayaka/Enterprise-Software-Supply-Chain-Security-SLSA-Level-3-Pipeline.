"""Merkle Tree Inclusion Proof Verifier.

Computes RFC 6962 style SHA-256 Merkle inclusion paths for transparency logs.
"""

import hashlib
import hmac
from typing import Any, Dict, List


class MerkleProofVerifier:
    """Verifies leaf inclusion against a signed Merkle tree root hash."""

    @staticmethod
    def hash_leaf(data: bytes) -> str:
        return hashlib.sha256(b"\x00" + data).hexdigest()

    @staticmethod
    def hash_nodes(left_hex: str, right_hex: str) -> str:
        combined = b"\x01" + bytes.fromhex(left_hex) + bytes.fromhex(right_hex)
        return hashlib.sha256(combined).hexdigest()

    @classmethod
    def verify_inclusion(
        cls,
        leaf_hash: str,
        audit_path: List[Dict[str, str]],
        expected_root: str,
    ) -> Dict[str, Any]:
        current = leaf_hash.lower()
        for step in audit_path:
            sibling = step.get("hash", "").lower()
            position = step.get("position", "right")
            if position == "left":
                current = cls.hash_nodes(sibling, current)
            else:
                current = cls.hash_nodes(current, sibling)

        verified = hmac.compare_digest(current, expected_root.lower())
        return {
            "verified": verified,
            "computed_root": current,
            "expected_root": expected_root.lower(),
            "depth": len(audit_path),
        }


merkle_verifier = MerkleProofVerifier()
