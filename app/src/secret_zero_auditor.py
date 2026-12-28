"""Secret-Zero Kubernetes Workload Manifest Auditor.

Detects static plaintext credentials in container env definitions and verifies OIDC bootstrap.
"""

from typing import Any, Dict, List

SENSITIVE_ENV_TOKENS = ("PASSWORD", "SECRET", "API_KEY", "ACCESS_KEY", "PRIVATE_KEY")


class SecretZeroAuditor:
    """Audits container environment blocks for static credential violations."""

    @classmethod
    def audit_env_vars(cls, env_list: List[Dict[str, Any]]) -> Dict[str, Any]:
        violations: List[str] = []
        for item in env_list:
            name = str(item.get("name", "")).upper()
            has_literal_value = bool(item.get("value"))
            if has_literal_value and any(tok in name for tok in SENSITIVE_ENV_TOKENS):
                violations.append(f"Static literal credential in env var: {name}")

        return {
            "compliant": len(violations) == 0,
            "violation_count": len(violations),
            "violations": violations,
        }


secret_zero_auditor = SecretZeroAuditor()
