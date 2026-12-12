"""Integration tests for /api/v1/mesh/mtls/audit endpoint."""

from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_post_mesh_mtls_audit_endpoint():
    payload = {
        "spec": {"mtls": {"mode": "STRICT"}},
        "principals": ["cluster.local/ns/enterprise-sec-pipeline/sa/enterprise-app-sa"],
    }
    resp = client.post("/api/v1/mesh/mtls/audit", json=payload)
    assert resp.status_code == 200
    data = resp.json()
    assert data["compliant"] is True
