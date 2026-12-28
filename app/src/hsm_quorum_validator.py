"""FIPS 140-3 HSM Root Key Ceremony Quorum Validator.

Validates M-of-N custodian quorum sign-offs and air-gapped ceremony assertions.
"""

from typing import Any, Dict, List


class HSMQuorumValidator:
    """Enforces M-of-N cryptographic custodian quorum thresholds."""

    @staticmethod
    def validate_quorum(
        threshold_m: int,
        total_n: int,
        custodian_ids: List[str],
        air_gapped: bool,
    ) -> Dict[str, Any]:
        unique_custodians = sorted(set(c.strip() for c in custodian_ids if c.strip()))
        errors: List[str] = []
        if threshold_m < 2 or threshold_m > total_n:
            errors.append("Invalid M-of-N quorum bounds (require 2 <= M <= N)")
        if len(unique_custodians) < threshold_m:
            errors.append(
                f"Insufficient unique custodians: {len(unique_custodians)} < {threshold_m}"
            )
        if not air_gapped:
            errors.append("Root key ceremony must execute in an air-gapped environment")

        return {
            "quorum_met": len(errors) == 0,
            "unique_signers": len(unique_custodians),
            "threshold_m": threshold_m,
            "errors": errors,
        }


hsm_quorum_validator = HSMQuorumValidator()
