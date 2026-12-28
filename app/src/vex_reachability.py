"""OpenVEX v0.2.0 Statement & Reachability Justification Validator.

Verifies OpenVEX exploitability statements carry mandatory justifications when not_affected.
"""

from typing import Any, Dict, List, Set

VALID_STATUSES: Set[str] = {
    "not_affected",
    "affected",
    "fixed",
    "under_investigation",
}

VALID_JUSTIFICATIONS: Set[str] = {
    "component_not_present",
    "vulnerable_code_not_present",
    "vulnerable_code_not_in_execute_path",
    "vulnerable_code_cannot_be_controlled_by_adversary",
    "inline_mitigations_already_exist",
}


class VEXReachabilityValidator:
    """Validates OpenVEX v0.2.0 schema invariants and reachability justifications."""

    @classmethod
    def validate_statement(cls, doc: Dict[str, Any]) -> Dict[str, Any]:
        errors: List[str] = []
        if doc.get("@context") != "https://openvex.dev/ns/v0.2.0":
            errors.append("Invalid OpenVEX @context URI")

        status = doc.get("status", "")
        if status not in VALID_STATUSES:
            errors.append(f"Invalid VEX status: '{status}'")

        if status == "not_affected":
            just = doc.get("justification", "")
            if just not in VALID_JUSTIFICATIONS:
                errors.append(
                    "not_affected statements require a valid OpenVEX justification"
                )

        if not doc.get("products"):
            errors.append("OpenVEX statement must reference at least one product")

        return {
            "valid": len(errors) == 0,
            "status": status,
            "error_count": len(errors),
            "errors": errors,
        }


vex_reachability_validator = VEXReachabilityValidator()
