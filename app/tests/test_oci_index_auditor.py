"""Unit tests for OCIIndexAuditor."""

from src.oci_index_auditor import OCIIndexAuditor


def test_oci_index_safe():
    manifests = [
        {
            "mediaType": "application/vnd.oci.image.manifest.v1+json",
            "digest": "sha256:" + "a" * 64,
        }
    ]
    res = OCIIndexAuditor.audit_index(manifests)
    assert res["safe"] is True
    assert res["issue_count"] == 0


def test_oci_index_flags_confusion():
    manifests = [{"mediaType": "application/octet-stream", "digest": "bad-digest"}]
    res = OCIIndexAuditor.audit_index(manifests)
    assert res["safe"] is False
    assert res["issue_count"] == 2
