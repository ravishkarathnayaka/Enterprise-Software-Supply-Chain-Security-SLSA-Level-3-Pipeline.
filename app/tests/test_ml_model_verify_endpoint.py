"""Integration tests for /api/v1/ml/model/verify endpoint."""

from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_post_ml_model_verify_endpoint():
    digest = "b" * 64
    payload = {
        "filename": "encoder.safetensors",
        "expected_sha256": digest,
        "actual_sha256": digest,
    }
    resp = client.post("/api/v1/ml/model/verify", json=payload)
    assert resp.status_code == 200
    data = resp.json()
    assert data["verified"] is True
