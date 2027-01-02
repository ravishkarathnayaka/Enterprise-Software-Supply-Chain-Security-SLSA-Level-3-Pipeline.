"""Sigstore Bundle v0.3 Offline Verification Material Validator.

Validates self-contained Sigstore bundle structure for air-gapped environments.
"""

from typing import Any, Dict, List


class SigstoreBundleValidator:
    """Validates Sigstore v0.3 offline verification bundle completeness."""

    EXPECTED_MEDIA_TYPE = "application/vnd.dev.sigstore.bundle+json;version=0.3"

    @classmethod
    def validate_bundle(cls, bundle: Dict[str, Any]) -> Dict[str, Any]:
        errors: List[str] = []
        if bundle.get("mediaType") != cls.EXPECTED_MEDIA_TYPE:
            errors.append("Bundle mediaType must be Sigstore v0.3")

        vm = bundle.get("verificationMaterial", {})
        if not vm.get("certificate"):
            errors.append("Missing Fulcio X.509 signing leaf certificate")
        if not vm.get("tlogEntries"):
            errors.append("Missing Rekor transparency log inclusion entry")
        if not bundle.get("dsseEnvelope"):
            errors.append("Missing DSSE signed attestation envelope")

        return {
            "valid": len(errors) == 0,
            "offline_verifiable": len(errors) == 0,
            "error_count": len(errors),
            "errors": errors,
        }


sigstore_bundle_validator = SigstoreBundleValidator()
