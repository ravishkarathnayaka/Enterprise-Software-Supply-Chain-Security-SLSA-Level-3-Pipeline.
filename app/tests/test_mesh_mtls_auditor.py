"""Unit tests for ServiceMeshMTLSAuditor."""

from src.mesh_mtls_auditor import ServiceMeshMTLSAuditor


def test_mesh_mtls_strict_compliant():
    policy = {
        "spec": {"mtls": {"mode": "STRICT"}},
        "principals": ["cluster.local/ns/enterprise-sec-pipeline/sa/app"],
    }
    res = ServiceMeshMTLSAuditor.audit_policy(policy)
    assert res["compliant"] is True
    assert res["finding_count"] == 0


def test_mesh_mtls_permissive_flagged():
    policy = {"spec": {"mtls": {"mode": "PERMISSIVE"}}, "principals": ["*"]}
    res = ServiceMeshMTLSAuditor.audit_policy(policy)
    assert res["compliant"] is False
    assert res["finding_count"] == 2
