"""Integration tests for /api/v1/witness/quorum/verify endpoint."""

from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_post_witness_quorum_endpoint():
    payload = {
        "origin": "rekor.sigstore.dev",
        "tree_size": 500000,
        "root_hash": "c" * 64,
        "witness_names": ["witness-a", "witness-b", "witness-c"],
    }
    resp = client.post("/api/v1/witness/quorum/verify", json=payload)
    assert resp.status_code == 200
    assert resp.json()["quorum_verified"] is True
