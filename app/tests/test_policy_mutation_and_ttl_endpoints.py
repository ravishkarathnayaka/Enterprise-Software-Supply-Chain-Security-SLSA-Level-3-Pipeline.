"""Integration tests for /api/v1/policy/mutation/run and /api/v1/credentials/ttl/check."""

from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_post_policy_mutation_endpoint():
    resp = client.post("/api/v1/policy/mutation/run")
    assert resp.status_code == 200
    data = resp.json()
    assert data["passed"] is True
    assert data["kill_rate_percent"] == 100.0


def test_post_credential_ttl_endpoint():
    resp = client.post(
        "/api/v1/credentials/ttl/check",
        json={"credential_class": "spiffe_svid", "ttl_seconds": 3600},
    )
    assert resp.status_code == 200
    assert resp.json()["compliant"] is True
