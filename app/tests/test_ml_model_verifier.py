"""Unit tests for MLModelVerifier."""

from src.ml_model_verifier import MLModelVerifier


def test_ml_model_safetensors_valid():
    digest = "a" * 64
    res = MLModelVerifier.verify_model("weights.safetensors", digest, digest)
    assert res["verified"] is True
    assert res["format_safe"] is True
    assert res["digest_match"] is True


def test_ml_model_blocks_pickle():
    digest = "a" * 64
    res = MLModelVerifier.verify_model("checkpoint.pkl", digest, digest)
    assert res["verified"] is False
    assert res["format_safe"] is False
