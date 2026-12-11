"""Unit tests for HermeticBuildVerifier."""

from src.hermetic_verifier import HermeticBuildVerifier


def test_hermetic_build_pass():
    meta = {
        "network_mode": "none",
        "source_date_epoch": 1700000000,
        "cas_digest_pinned": True,
    }
    res = HermeticBuildVerifier.verify_invocation(meta)
    assert res["hermetic"] is True
    assert res["target_level"] == "SLSA_BUILD_LEVEL_4"


def test_hermetic_build_fail_network():
    meta = {"network_mode": "bridge", "cas_digest_pinned": False}
    res = HermeticBuildVerifier.verify_invocation(meta)
    assert res["hermetic"] is False
    assert res["failure_count"] == 3
