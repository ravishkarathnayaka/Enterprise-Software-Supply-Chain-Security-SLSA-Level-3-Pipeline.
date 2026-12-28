"""Unit tests for SecretZeroAuditor."""

from src.secret_zero_auditor import SecretZeroAuditor


def test_secret_zero_compliant():
    envs = [
        {"name": "APP_ENV", "value": "production"},
        {"name": "OIDC_AUDIENCE", "value": "sigstore"},
    ]
    res = SecretZeroAuditor.audit_env_vars(envs)
    assert res["compliant"] is True
    assert res["violation_count"] == 0


def test_secret_zero_flags_literal_credential():
    envs = [{"name": "DB_PASSWORD", "value": "placeholder-test-val"}]
    res = SecretZeroAuditor.audit_env_vars(envs)
    assert res["compliant"] is False
    assert res["violation_count"] == 1
