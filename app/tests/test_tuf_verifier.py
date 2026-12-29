"""Unit tests for TUFMetadataVerifier."""

from src.tuf_verifier import TUFMetadataVerifier


def test_tuf_metadata_valid():
    res = TUFMetadataVerifier.verify_metadata(
        role="timestamp",
        version=5,
        last_seen_version=4,
        expires_iso="2099-01-01T00:00:00Z",
        signature_count=2,
        threshold=2,
    )
    assert res["valid"] is True
    assert res["error_count"] == 0


def test_tuf_metadata_detects_rollback_and_expiry():
    res = TUFMetadataVerifier.verify_metadata(
        role="root",
        version=2,
        last_seen_version=5,
        expires_iso="2020-01-01T00:00:00Z",
        signature_count=1,
        threshold=3,
    )
    assert res["valid"] is False
    assert res["error_count"] == 3
