"""Service Mesh mTLS Policy Compliance Auditor.

Evaluates PeerAuthentication and AuthorizationPolicy manifests for STRICT mTLS.
"""

from typing import Any, Dict, List


class ServiceMeshMTLSAuditor:
    """Audits service mesh policy documents against Zero Trust transport rules."""

    @staticmethod
    def audit_policy(policy: Dict[str, Any]) -> Dict[str, Any]:
        findings: List[str] = []
        mtls_mode = policy.get("spec", {}).get("mtls", {}).get("mode", "")
        if mtls_mode != "STRICT":
            findings.append(f"mTLS mode must be STRICT (found: '{mtls_mode or 'UNSET'}')")

        principals = policy.get("principals", [])
        if "*" in principals:
            findings.append("Wildcard principal '*' violates least-privilege east-west policy")

        compliant = len(findings) == 0
        return {
            "compliant": compliant,
            "mtls_mode": mtls_mode or "UNSET",
            "finding_count": len(findings),
            "findings": findings,
        }


mesh_mtls_auditor = ServiceMeshMTLSAuditor()
