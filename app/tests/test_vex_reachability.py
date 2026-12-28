"""Unit tests for VEXReachabilityValidator."""

from src.vex_reachability import VEXReachabilityValidator


def test_openvex_not_affected_valid():
    doc = {
        "@context": "https://openvex.dev/ns/v0.2.0",
        "status": "not_affected",
        "justification": "vulnerable_code_not_in_execute_path",
        "products": [{"@id": "pkg:pypi/fastapi@0.110.0"}],
    }
    res = VEXReachabilityValidator.validate_statement(doc)
    assert res["valid"] is True
    assert res["error_count"] == 0


def test_openvex_missing_justification_rejected():
    doc = {
        "@context": "https://openvex.dev/ns/v0.2.0",
        "status": "not_affected",
        "products": [{"@id": "pkg:pypi/fastapi@0.110.0"}],
    }
    res = VEXReachabilityValidator.validate_statement(doc)
    assert res["valid"] is False
    assert res["error_count"] == 1
