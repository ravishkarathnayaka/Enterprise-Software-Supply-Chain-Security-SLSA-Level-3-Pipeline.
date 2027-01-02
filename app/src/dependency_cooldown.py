"""Package Release Cool-Down & Malicious Update Quarantine Gate.

Enforces minimum 72-hour publication soak time unless an approved security patch is flagged.
"""

from typing import Any, Dict


class DependencyCooldownGate:
    """Evaluates candidate package age against the 72-hour cool-down policy."""

    MIN_COOLDOWN_HOURS = 72

    @classmethod
    def evaluate_package(
        cls,
        package_name: str,
        hours_since_publish: int,
        is_security_patch: bool = False,
        dual_reviewed: bool = False,
    ) -> Dict[str, Any]:
        if is_security_patch and dual_reviewed:
            return {
                "allowed": True,
                "package": package_name,
                "reason": "Approved emergency security patch exemption",
            }
        allowed = hours_since_publish >= cls.MIN_COOLDOWN_HOURS
        return {
            "allowed": allowed,
            "package": package_name,
            "hours_since_publish": hours_since_publish,
            "required_hours": cls.MIN_COOLDOWN_HOURS,
            "reason": "Cooldown satisfied" if allowed else "Package still within 72-hour quarantine window",
        }


dependency_cooldown_gate = DependencyCooldownGate()
