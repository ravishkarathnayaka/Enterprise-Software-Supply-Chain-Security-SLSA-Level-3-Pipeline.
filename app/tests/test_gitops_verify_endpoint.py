"""Integration tests for /api/v1/gitops/verify endpoint."""

from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_post_gitops_verify_endpoint():
    payload = {
        "commit_signed": True,
        "target_ref": "main",
        "self_heal_enabled": True,
        "commit_sha": "deadbeef",
    }
    resp = client.post("/api/v1/gitops/verify", json=payload)
    assert resp.status_code == 200
    assert resp.json()["approved"] is True
