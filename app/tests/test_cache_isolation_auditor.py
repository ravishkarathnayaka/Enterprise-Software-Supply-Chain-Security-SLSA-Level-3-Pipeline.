"""Unit tests for BuildCacheIsolationAuditor."""

from src.cache_isolation_auditor import BuildCacheIsolationAuditor


def test_cache_isolation_compliant():
    policy = {"pr_can_write_release_cache": False, "release_verifies_cas_hashes": True}
    res = BuildCacheIsolationAuditor.audit_cache_policy(policy)
    assert res["isolated"] is True
    assert res["finding_count"] == 0


def test_cache_isolation_poisoning_risk():
    policy = {"pr_can_write_release_cache": True, "release_verifies_cas_hashes": False}
    res = BuildCacheIsolationAuditor.audit_cache_policy(policy)
    assert res["isolated"] is False
    assert res["finding_count"] == 2
