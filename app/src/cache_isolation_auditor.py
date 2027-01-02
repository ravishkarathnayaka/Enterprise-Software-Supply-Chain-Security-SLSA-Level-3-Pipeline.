"""CI/CD Build Cache Scope Isolation Auditor.

Prevents untrusted feature branch pull requests from writing into release build caches.
"""

from typing import Any, Dict, List


class BuildCacheIsolationAuditor:
    """Validates CI cache read/write permissions against branch trust boundaries."""

    @staticmethod
    def audit_cache_policy(policy: Dict[str, Any]) -> Dict[str, Any]:
        findings: List[str] = []
        if policy.get("pr_can_write_release_cache", False):
            findings.append("Pull requests must not have write access to release build cache")
        if not policy.get("release_verifies_cas_hashes", False):
            findings.append("Release builds must verify CAS hashes for all cached inputs")

        return {
            "isolated": len(findings) == 0,
            "finding_count": len(findings),
            "findings": findings,
        }


cache_isolation_auditor = BuildCacheIsolationAuditor()
