"""Integration tests for /api/v1/oci/referrers/validate endpoint."""

from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_post_oci_referrers_validate_endpoint():
    subj = "sha256:" + "d" * 64
    payload = {
        "subject_digest": subj,
        "referrers": [
            {"subjectDigest": subj, "artifactType": "application/vnd.in-toto+json"},
            {"subjectDigest": subj, "artifactType": "application/vnd.cyclonedx+json"},
            {
                "subjectDigest": subj,
                "artifactType": "application/vnd.dev.sigstore.bundle+json;version=0.3",
            },
        ],
    }
    resp = client.post("/api/v1/oci/referrers/validate", json=payload)
    assert resp.status_code == 200
    data = resp.json()
    assert data["valid"] is True
