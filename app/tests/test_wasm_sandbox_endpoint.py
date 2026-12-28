"""Integration tests for /api/v1/wasm/sandbox/validate endpoint."""

from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_post_wasm_sandbox_validate_endpoint():
    payload = {
        "fuel_limit": 250000,
        "max_memory_mib": 16,
        "preopened_dirs": [],
        "module_digest": "sha256:" + "c" * 64,
    }
    resp = client.post("/api/v1/wasm/sandbox/validate", json=payload)
    assert resp.status_code == 200
    assert resp.json()["valid"] is True
