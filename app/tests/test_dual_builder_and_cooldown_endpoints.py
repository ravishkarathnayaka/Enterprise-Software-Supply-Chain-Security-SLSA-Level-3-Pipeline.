"""Integration tests for dual-builder and dependency cooldown endpoints."""

from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_post_dual_builder_endpoint():
    digest = "a" * 64
    resp = client.post(
        "/api/v1/reproducibility/dual-builder",
        json={
            "builder_a": {"builder_id": "b1", "sha256": digest},
            "builder_b": {"builder_id": "b2", "sha256": digest},
        },
    )
    assert resp.status_code == 200
    assert resp.json()["reproducible"] is True


def test_post_dependency_cooldown_endpoint():
    resp = client.post(
        "/api/v1/dependencies/cooldown/check",
        json={"package_name": "uvicorn", "hours_since_publish": 96},
    )
    assert resp.status_code == 200
    assert resp.json()["allowed"] is True
