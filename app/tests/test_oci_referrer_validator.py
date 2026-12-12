"""Unit tests for OCIReferrerValidator."""

from src.oci_referrer_validator import OCIReferrerValidator


def test_oci_referrers_complete():
    subj = "sha256:" + "1" * 64
    refs = [
        {"subjectDigest": subj, "artifactType": "application/vnd.in-toto+json"},
        {"subjectDigest": subj, "artifactType": "application/vnd.cyclonedx+json"},
        {
            "subjectDigest": subj,
            "artifactType": "application/vnd.dev.sigstore.bundle+json;version=0.3",
        },
    ]
    res = OCIReferrerValidator.validate_referrers(subj, refs)
    assert res["valid"] is True
    assert res["missing_artifact_types"] == []


def test_oci_referrers_missing_sbom():
    subj = "sha256:" + "1" * 64
    refs = [{"subjectDigest": subj, "artifactType": "application/vnd.in-toto+json"}]
    res = OCIReferrerValidator.validate_referrers(subj, refs)
    assert res["valid"] is False
    assert "application/vnd.cyclonedx+json" in res["missing_artifact_types"]
