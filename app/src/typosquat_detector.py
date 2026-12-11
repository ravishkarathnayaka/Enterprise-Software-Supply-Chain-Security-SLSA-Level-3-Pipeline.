"""Dependency Typosquatting & Edit Distance Detector.

Detects suspicious package names closely resembling Tier-1 Python dependencies.
"""

from typing import Any, Dict, List, Set

TRUSTED_PACKAGES: Set[str] = {
    "fastapi",
    "pydantic",
    "uvicorn",
    "cryptography",
    "requests",
    "pytest",
    "starlette",
    "httpx",
}


def levenshtein_distance(s1: str, s2: str) -> int:
    """Computes Levenshtein edit distance between two normalized strings."""
    if len(s1) < len(s2):
        return levenshtein_distance(s2, s1)
    if len(s2) == 0:
        return len(s1)
    previous_row = list(range(len(s2) + 1))
    for i, c1 in enumerate(s1):
        current_row = [i + 1]
        for j, c2 in enumerate(s2):
            insertions = previous_row[j + 1] + 1
            deletions = current_row[j] + 1
            substitutions = previous_row[j] + (c1 != c2)
            current_row.append(min(insertions, deletions, substitutions))
        previous_row = current_row
    return previous_row[-1]


class TyposquatDetector:
    """Screens candidate dependency names for typosquatting similarity."""

    @classmethod
    def check_dependencies(cls, packages: List[str]) -> Dict[str, Any]:
        alerts: List[Dict[str, Any]] = []
        for raw_pkg in packages:
            pkg = raw_pkg.strip().lower()
            if pkg in TRUSTED_PACKAGES:
                continue
            for trusted in sorted(TRUSTED_PACKAGES):
                dist = levenshtein_distance(pkg, trusted)
                if 0 < dist <= 2:
                    alerts.append(
                        {
                            "package": pkg,
                            "similar_to": trusted,
                            "edit_distance": dist,
                        }
                    )
                    break
        return {
            "scanned_count": len(packages),
            "suspicious_count": len(alerts),
            "safe": len(alerts) == 0,
            "alerts": alerts,
        }


typosquat_detector = TyposquatDetector()
