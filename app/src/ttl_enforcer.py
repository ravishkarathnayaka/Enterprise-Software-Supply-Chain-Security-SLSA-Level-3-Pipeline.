"""Ephemeral Credential Maximum Lifetime (TTL) Enforcer.

Enforces strict maximum TTL ceilings across OIDC, Fulcio, SPIFFE, and projected tokens.
"""

from typing import Any, Dict

MAX_TTL_SECONDS: Dict[str, int] = {
    "github_oidc_jwt": 900,
    "fulcio_cert": 600,
    "spiffe_svid": 3600,
    "k8s_projected_sa": 3600,
    "cloud_sts_session": 3600,
}


class CredentialTTLEnforcer:
    """Validates credential lifetime requests against Secret-Zero TTL ceilings."""

    @classmethod
    def check_ttl(cls, credential_class: str, ttl_seconds: int) -> Dict[str, Any]:
        ceiling = MAX_TTL_SECONDS.get(credential_class)
        if ceiling is None:
            return {
                "compliant": False,
                "credential_class": credential_class,
                "reason": "Unknown credential class",
            }
        compliant = 0 < ttl_seconds <= ceiling
        return {
            "compliant": compliant,
            "credential_class": credential_class,
            "requested_ttl_seconds": ttl_seconds,
            "max_allowed_ttl_seconds": ceiling,
        }


ttl_enforcer = CredentialTTLEnforcer()
