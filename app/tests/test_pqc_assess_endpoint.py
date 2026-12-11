"""Integration tests for /api/v1/crypto/pqc/assess endpoint."""

from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_post_pqc_assess_endpoint():
    payload = {"algorithms": ["ML-KEM-768", "ML-DSA-65", "SHA-384"]}
    resp = client.post("/api/v1/crypto/pqc/assess", json=payload)
    assert resp.status_code == 200
    data = resp.json()
    assert data["compliant"] is True
    assert data["pqc_readiness_percent"] == 100.0
