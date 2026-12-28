"""SLSA Source Track Level 3 Repository Evaluator.

Evaluates Git repository governance posture for immutable history and verified reviews.
"""

from typing import Any, Dict, List


class SourceTrackEvaluator:
    """Assesses repository compliance against SLSA Source Track Level 3."""

    @staticmethod
    def evaluate_repo(settings: Dict[str, Any]) -> Dict[str, Any]:
        missing: List[str] = []
        if not settings.get("branch_protection_enabled", False):
            missing.append("branch_protection_enabled")
        if not settings.get("force_push_blocked", False):
            missing.append("force_push_blocked")
        if not settings.get("two_party_review", False):
            missing.append("two_party_review")
        if not settings.get("signed_commits_required", False):
            missing.append("signed_commits_required")

        is_l3 = len(missing) == 0
        return {
            "slsa_source_level": "SLSA_SOURCE_LEVEL_3" if is_l3 else "BELOW_LEVEL_3",
            "compliant": is_l3,
            "missing_controls": missing,
        }


source_track_evaluator = SourceTrackEvaluator()
