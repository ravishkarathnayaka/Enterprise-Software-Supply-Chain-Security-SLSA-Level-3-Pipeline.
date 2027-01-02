"""Unit tests for SigstoreBundleValidator."""

from src.sigstore_bundle_validator import SigstoreBundleValidator


def test_sigstore_bundle_v0_3_valid():
    bundle = {
        "mediaType": "application/vnd.dev.sigstore.bundle+json;version=0.3",
        "verificationMaterial": {
            "certificate": {"rawBytes": "MIIB..."},
            "tlogEntries": [{"logIndex": 12345}],
        },
        "dsseEnvelope": {"payloadType": "application/vnd.in-toto+json"},
    }
    res = SigstoreBundleValidator.validate_bundle(bundle)
    assert res["valid"] is True
    assert res["offline_verifiable"] is True


def test_sigstore_bundle_missing_fields():
    res = SigstoreBundleValidator.validate_bundle({"mediaType": "invalid"})
    assert res["valid"] is False
    assert res["error_count"] == 4
