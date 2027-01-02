"""Unit tests for RuntimeAttestationMonitor."""

from src.runtime_attestation import RuntimeAttestationMonitor


def test_runtime_attestation_flags_revoked_digest():
    revoked = "sha256:" + "9" * 64
    res = RuntimeAttestationMonitor.evaluate_workload("app-0", revoked, [revoked])
    assert res["attested"] is False
    assert res["action"] == "QUARANTINE_AND_EVICT"


def test_runtime_attestation_allows_clean_digest():
    clean = "sha256:" + "1" * 64
    res = RuntimeAttestationMonitor.evaluate_workload("app-0", clean, [])
    assert res["attested"] is True
    assert res["action"] == "ALLOW_CONTINUE"
