"""Unit tests for WitnessQuorumVerifier."""

from src.witness_quorum import WitnessQuorumVerifier


def test_witness_quorum_met():
    res = WitnessQuorumVerifier.verify_checkpoint(
        origin="rekor.sigstore.dev - 1193050959916656506",
        tree_size=1500000,
        root_hash="a" * 64,
        witness_names=["witness-eu", "witness-us", "witness-apac"],
    )
    assert res["quorum_verified"] is True
    assert res["unique_witness_count"] == 3


def test_witness_quorum_insufficient():
    res = WitnessQuorumVerifier.verify_checkpoint(
        origin="rekor.sigstore.dev",
        tree_size=10,
        root_hash="b" * 64,
        witness_names=["witness-eu", "witness-eu"],
    )
    assert res["quorum_verified"] is False
