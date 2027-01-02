"""Integration tests for /api/v1/sigstore/bundle/validate endpoint."""

from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_post_sigstore_bundle_validate_endpoint():
    payload = {
        "mediaType": "application/vnd.dev.sigstore.bundle+json;version=0.3",
        "verificationMaterial": {
            "certificate": {"rawBytes": "MIIB..."},
            "tlogEntries": [{"logIndex": 42}],
        },
        "dsseEnvelope": {"payloadType": "application/vnd.in-toto+json"},
    }
    resp = client.post("/api/v1/sigstore/bundle/validate", json=payload)
    assert resp.status_code == 200
    assert resp.json()["offline_verifiable"] is True
