"""Integration tests for /api/v1/crypto/cbom endpoint."""

from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_get_cbom_endpoint():
    resp = client.get("/api/v1/crypto/cbom")
    assert resp.status_code == 200
    data = resp.json()
    assert data["bomFormat"] == "CycloneDX"
    assert data["specVersion"] == "1.6"
    assert data["asset_count"] >= 3
