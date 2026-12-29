"""Integration tests for /api/v1/tuf/verify endpoint."""

from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_post_tuf_verify_endpoint():
    payload = {
        "role": "snapshot",
        "version": 12,
        "last_seen_version": 11,
        "expires_iso": "2099-01-01T00:00:00Z",
        "signature_count": 2,
        "threshold": 2,
    }
    resp = client.post("/api/v1/tuf/verify", json=payload)
    assert resp.status_code == 200
    assert resp.json()["valid"] is True
