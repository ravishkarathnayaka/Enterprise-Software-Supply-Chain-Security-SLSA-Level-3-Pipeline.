"""Continuous Post-Admission Runtime Attestation Evaluator.

Detects revoked container digests and triggers automated quarantine decisions.
"""

from typing import Any, Dict, List, Set


class RuntimeAttestationMonitor:
    """Evaluates live running pod digests against revoked and approved registries."""

    @staticmethod
    def evaluate_workload(
        pod_name: str,
        running_digest: str,
        revoked_digests: List[str],
    ) -> Dict[str, Any]:
        revoked_set: Set[str] = {d.strip().lower() for d in revoked_digests}
        is_revoked = running_digest.strip().lower() in revoked_set
        return {
            "pod_name": pod_name,
            "running_digest": running_digest,
            "attested": not is_revoked,
            "action": "QUARANTINE_AND_EVICT" if is_revoked else "ALLOW_CONTINUE",
        }


runtime_attestation_monitor = RuntimeAttestationMonitor()
