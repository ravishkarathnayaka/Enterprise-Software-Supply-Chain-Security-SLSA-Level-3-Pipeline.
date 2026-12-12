"""Unit tests for MirrorParityChecker."""

from src.mirror_parity_checker import MirrorParityChecker


def test_mirror_parity_synced():
    digest = "sha256:" + "f" * 64
    p = {"region": "us-east-1", "digest": digest, "referrer_count": 4}
    s = {"region": "eu-central-1", "digest": digest, "referrer_count": 4}
    res = MirrorParityChecker.compare_mirrors(p, s)
    assert res["in_sync"] is True
    assert res["digest_match"] is True


def test_mirror_parity_drift():
    p = {"region": "us-east-1", "digest": "sha256:" + "a" * 64, "referrer_count": 4}
    s = {"region": "eu-central-1", "digest": "sha256:" + "b" * 64, "referrer_count": 3}
    res = MirrorParityChecker.compare_mirrors(p, s)
    assert res["in_sync"] is False
