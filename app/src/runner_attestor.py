"""Ephemeral MicroVM CI/CD Runner Attestation Verifier.

Validates single-use runner isolation claims before accepting build provenance.
"""

from typing import Any, Dict, List


class EphemeralRunnerAttestor:
    """Verifies ephemeral microVM lifecycle and egress firewall claims on build runners."""

    @staticmethod
    def verify_runner(claims: Dict[str, Any]) -> Dict[str, Any]:
        issues: List[str] = []
        if not claims.get("ephemeral_single_use", False):
            issues.append("Runner must be ephemeral and single-use")
        if claims.get("isolation_runtime") not in {"firecracker", "kata"}:
            issues.append("Runner must execute in hardware-virtualized microVM isolation")
        if not claims.get("egress_restricted", False):
            issues.append("Runner egress firewall must be enabled")

        trusted = len(issues) == 0
        return {
            "trusted": trusted,
            "issue_count": len(issues),
            "issues": issues,
            "isolation_runtime": claims.get("isolation_runtime", "unknown"),
        }


runner_attestor = EphemeralRunnerAttestor()
