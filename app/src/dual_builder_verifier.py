"""Dual-Builder Binary Transparency Convergence Verifier.

Ensures independent hermetic builders emit byte-identical SHA-256 artifact digests.
"""

import hmac
from typing import Any, Dict


class DualBuilderVerifier:
    """Verifies bit-for-bit digest convergence across two distinct builders."""

    @staticmethod
    def verify_convergence(
        builder_a: Dict[str, str],
        builder_b: Dict[str, str],
    ) -> Dict[str, Any]:
        id_a = builder_a.get("builder_id", "").strip()
        id_b = builder_b.get("builder_id", "").strip()
        digest_a = builder_a.get("sha256", "").strip().lower()
        digest_b = builder_b.get("sha256", "").strip().lower()

        distinct_builders = bool(id_a) and bool(id_b) and (id_a != id_b)
        digests_match = (
            len(digest_a) == 64
            and len(digest_b) == 64
            and hmac.compare_digest(digest_a, digest_b)
        )
        reproducible = distinct_builders and digests_match
        return {
            "reproducible": reproducible,
            "distinct_builders": distinct_builders,
            "digests_match": digests_match,
            "status": "CONVERGED" if reproducible else "DIVERGENT_OR_INVALID",
        }


dual_builder_verifier = DualBuilderVerifier()
