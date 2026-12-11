"""Integration tests for /api/v1/dependencies/typosquat/check endpoint."""

from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_post_typosquat_check_endpoint():
    payload = {"packages": ["fastapi", "uvicrn"]}
    resp = client.post("/api/v1/dependencies/typosquat/check", json=payload)
    assert resp.status_code == 200
    data = resp.json()
    assert data["safe"] is False
    assert data["suspicious_count"] == 1
