"""Unit tests for SourceTrackEvaluator."""

from src.source_track_evaluator import SourceTrackEvaluator


def test_source_track_level_3():
    settings = {
        "branch_protection_enabled": True,
        "force_push_blocked": True,
        "two_party_review": True,
        "signed_commits_required": True,
    }
    res = SourceTrackEvaluator.evaluate_repo(settings)
    assert res["compliant"] is True
    assert res["slsa_source_level"] == "SLSA_SOURCE_LEVEL_3"


def test_source_track_incomplete():
    res = SourceTrackEvaluator.evaluate_repo({"branch_protection_enabled": True})
    assert res["compliant"] is False
    assert len(res["missing_controls"]) == 3
