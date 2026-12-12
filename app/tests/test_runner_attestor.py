"""Unit tests for EphemeralRunnerAttestor."""

from src.runner_attestor import EphemeralRunnerAttestor


def test_runner_attestation_trusted():
    claims = {
        "ephemeral_single_use": True,
        "isolation_runtime": "firecracker",
        "egress_restricted": True,
    }
    res = EphemeralRunnerAttestor.verify_runner(claims)
    assert res["trusted"] is True
    assert res["issue_count"] == 0


def test_runner_attestation_untrusted():
    claims = {"ephemeral_single_use": False, "isolation_runtime": "docker"}
    res = EphemeralRunnerAttestor.verify_runner(claims)
    assert res["trusted"] is False
    assert res["issue_count"] == 3
