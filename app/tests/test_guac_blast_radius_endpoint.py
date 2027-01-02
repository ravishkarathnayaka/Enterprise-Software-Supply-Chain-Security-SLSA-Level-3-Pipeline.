"""Integration tests for /api/v1/graph/blast-radius endpoint."""

from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_post_guac_blast_radius_endpoint():
    payload = {
        "target_package": "cryptography",
        "service_sboms": {"secure-api": ["fastapi", "cryptography"]},
    }
    resp = client.post("/api/v1/graph/blast-radius", json=payload)
    assert resp.status_code == 200
    assert resp.json()["impacted_count"] == 1
