"""Multi-Region OCI Registry Mirror Parity Checker.

Verifies exact SHA-256 digest and referrer count parity across primary and failover mirrors.
"""

import hmac
from typing import Any, Dict


class MirrorParityChecker:
    """Compares primary and regional mirror registry descriptors for cryptographic parity."""

    @staticmethod
    def compare_mirrors(
        primary: Dict[str, Any],
        secondary: Dict[str, Any],
    ) -> Dict[str, Any]:
        p_digest = str(primary.get("digest", "")).lower()
        s_digest = str(secondary.get("digest", "")).lower()
        digest_match = bool(p_digest) and hmac.compare_digest(p_digest, s_digest)
        referrers_match = int(primary.get("referrer_count", 0)) == int(
            secondary.get("referrer_count", 0)
        )
        return {
            "in_sync": digest_match and referrers_match,
            "digest_match": digest_match,
            "referrers_match": referrers_match,
            "primary_region": primary.get("region", "unknown"),
            "secondary_region": secondary.get("region", "unknown"),
        }


mirror_parity_checker = MirrorParityChecker()
