"""Unit tests for HSMQuorumValidator."""

from src.hsm_quorum_validator import HSMQuorumValidator


def test_hsm_quorum_satisfied():
    res = HSMQuorumValidator.validate_quorum(
        threshold_m=3,
        total_n=5,
        custodian_ids=["cust-1", "cust-2", "cust-3"],
        air_gapped=True,
    )
    assert res["quorum_met"] is True
    assert res["unique_signers"] == 3


def test_hsm_quorum_duplicate_custodians_rejected():
    res = HSMQuorumValidator.validate_quorum(
        threshold_m=3,
        total_n=5,
        custodian_ids=["cust-1", "cust-1", "cust-2"],
        air_gapped=False,
    )
    assert res["quorum_met"] is False
    assert len(res["errors"]) == 2
