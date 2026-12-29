"""Multi-Cloud KMS Signing Provider Federation Selector.

Selects the highest-priority healthy FIPS 140-3 KMS signing provider within SLA latency.
"""

from typing import Any, Dict, List


class KMSFederationSelector:
    """Evaluates multi-cloud KMS endpoints and selects deterministic failover target."""

    MAX_LATENCY_MS = 500

    @classmethod
    def select_provider(cls, providers: List[Dict[str, Any]]) -> Dict[str, Any]:
        healthy = [
            p
            for p in providers
            if p.get("healthy", False)
            and p.get("fips_validated", False)
            and int(p.get("latency_ms", 9999)) <= cls.MAX_LATENCY_MS
        ]
        healthy.sort(key=lambda item: (int(item.get("priority", 100)), int(item.get("latency_ms", 9999))))
        if not healthy:
            return {
                "available": False,
                "selected_provider": None,
                "failover_triggered": True,
                "reason": "No healthy FIPS-validated KMS provider within latency SLA",
            }
        chosen = healthy[0]
        return {
            "available": True,
            "selected_provider": chosen.get("name"),
            "region": chosen.get("region"),
            "latency_ms": chosen.get("latency_ms"),
            "failover_triggered": int(chosen.get("priority", 1)) > 1,
        }


kms_federation_selector = KMSFederationSelector()
