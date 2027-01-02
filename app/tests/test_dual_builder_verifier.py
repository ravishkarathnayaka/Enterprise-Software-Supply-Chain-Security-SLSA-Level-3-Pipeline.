"""Unit tests for DualBuilderVerifier."""

from src.dual_builder_verifier import DualBuilderVerifier


def test_dual_builder_converged():
    digest = "e" * 64
    res = DualBuilderVerifier.verify_convergence(
        {"builder_id": "builder-amd64-us", "sha256": digest},
        {"builder_id": "builder-arm64-eu", "sha256": digest},
    )
    assert res["reproducible"] is True
    assert res["status"] == "CONVERGED"


def test_dual_builder_same_id_rejected():
    digest = "e" * 64
    res = DualBuilderVerifier.verify_convergence(
        {"builder_id": "same-builder", "sha256": digest},
        {"builder_id": "same-builder", "sha256": digest},
    )
    assert res["reproducible"] is False
