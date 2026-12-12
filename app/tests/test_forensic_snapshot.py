"""Unit tests for ForensicSnapshotBuilder."""

from src.forensic_snapshot import ForensicSnapshotBuilder


def test_forensic_snapshot_deterministic_seal():
    s1 = ForensicSnapshotBuilder.build_snapshot(
        "app-pod-1", "enterprise-sec-pipeline", "sha256:" + "a" * 64, "FalcoPtrace"
    )
    s2 = ForensicSnapshotBuilder.build_snapshot(
        "app-pod-1", "enterprise-sec-pipeline", "sha256:" + "a" * 64, "FalcoPtrace"
    )
    assert s1["worm_ready"] is True
    assert len(s1["seal_sha256"]) == 64
    assert s1["seal_sha256"] == s2["seal_sha256"]
