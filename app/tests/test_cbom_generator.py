"""Unit tests for CBOMGenerator."""

from src.cbom_generator import CBOMGenerator


def test_cbom_structure():
    cbom = CBOMGenerator.generate_service_cbom("test-service")
    assert cbom["bomFormat"] == "CycloneDX"
    assert cbom["specVersion"] == "1.6"
    assert cbom["asset_count"] >= 3
    names = [c["name"] for c in cbom["components"]]
    assert "ML-DSA-65" in names
