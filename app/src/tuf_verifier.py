"""The Update Framework (TUF) Metadata Verifier.

Guards against rollback and freeze attacks by enforcing monotonic versions and freshness.
"""

from datetime import datetime, timezone
from typing import Any, Dict, List


class TUFMetadataVerifier:
    """Validates TUF signed metadata version progression, expiry, and thresholds."""

    VALID_ROLES = {"root", "targets", "snapshot", "timestamp"}

    @classmethod
    def verify_metadata(
        cls,
        role: str,
        version: int,
        last_seen_version: int,
        expires_iso: str,
        signature_count: int,
        threshold: int,
    ) -> Dict[str, Any]:
        errors: List[str] = []
        if role not in cls.VALID_ROLES:
            errors.append(f"Unsupported TUF role: '{role}'")
        if version < last_seen_version:
            errors.append(
                f"Rollback detected: version {version} < last_seen {last_seen_version}"
            )
        if signature_count < threshold or threshold < 1:
            errors.append(
                f"Signature threshold not met: {signature_count} < {threshold}"
            )

        try:
            exp_dt = datetime.fromisoformat(expires_iso.replace("Z", "+00:00"))
            if exp_dt <= datetime.now(timezone.utc):
                errors.append("Freeze attack risk: metadata is expired")
        except ValueError:
            errors.append("Invalid ISO-8601 expires timestamp")

        return {
            "valid": len(errors) == 0,
            "role": role,
            "version": version,
            "error_count": len(errors),
            "errors": errors,
        }


tuf_verifier = TUFMetadataVerifier()
