"""Integration tests for /api/v1/vex/validate endpoint."""

from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_post_vex_validate_endpoint():
    payload = {
        "@context": "https://openvex.dev/ns/v0.2.0",
        "status": "not_affected",
        "justification": "vulnerable_code_not_in_execute_path",
        "products": [{"@id": "pkg:pypi/pydantic@2.6.4"}],
    }
    resp = client.post("/api/v1/vex/validate", json=payload)
    assert resp.status_code == 200
    assert resp.json()["valid"] is True
