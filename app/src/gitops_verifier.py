"""GitOps Cryptographically Signed Reconciliation Verifier.

Validates commit signatures, protected branch refs, and self-heal drift policy.
"""

from typing import Any, Dict, List


class GitOpsReconciliationVerifier:
    """Verifies GitOps sync payloads meet signed reconciliation standards."""

    PROTECTED_REFS = {"refs/heads/main", "main"}

    @classmethod
    def verify_sync(cls, payload: Dict[str, Any]) -> Dict[str, Any]:
        errors: List[str] = []
        if not payload.get("commit_signed", False):
            errors.append("Git commit lacks a verified GPG or SSH signature")
        if payload.get("target_ref", "") not in cls.PROTECTED_REFS:
            errors.append("Production GitOps sync must target protected main branch")
        if not payload.get("self_heal_enabled", False):
            errors.append("Automated drift self-heal must be enabled")

        approved = len(errors) == 0
        return {
            "approved": approved,
            "error_count": len(errors),
            "errors": errors,
            "commit_sha": payload.get("commit_sha", ""),
        }


gitops_verifier = GitOpsReconciliationVerifier()
