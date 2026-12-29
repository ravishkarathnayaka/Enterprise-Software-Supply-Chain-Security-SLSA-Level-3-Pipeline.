"""Unit tests for CredentialTTLEnforcer."""

from src.ttl_enforcer import CredentialTTLEnforcer


def test_ttl_compliant():
    res = CredentialTTLEnforcer.check_ttl("fulcio_cert", 600)
    assert res["compliant"] is True


def test_ttl_exceeds_ceiling():
    res = CredentialTTLEnforcer.check_ttl("github_oidc_jwt", 7200)
    assert res["compliant"] is False
    assert res["max_allowed_ttl_seconds"] == 900
