"""Unit tests for GUACLineageGraph."""

from src.guac_graph import GUACLineageGraph


def test_guac_blast_radius_hits():
    sboms = {
        "api-gateway": ["fastapi", "openssl", "uvicorn"],
        "billing-svc": ["pydantic", "openssl"],
        "static-docs": ["nginx"],
    }
    res = GUACLineageGraph.find_blast_radius("openssl", sboms)
    assert res["impacted_count"] == 2
    assert res["impacted_services"] == ["api-gateway", "billing-svc"]
    assert res["requires_emergency_patch"] is True
