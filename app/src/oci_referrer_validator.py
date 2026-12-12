"""OCI Distribution 1.1 Referrer Manifest Validator.

Verifies that attached signatures, SBOMs, and SLSA attestations bind to the subject digest.
"""

from typing import Any, Dict, List, Set

REQUIRED_ARTIFACT_TYPES: Set[str] = {
    "application/vnd.in-toto+json",
    "application/vnd.cyclonedx+json",
    "application/vnd.dev.sigstore.bundle+json;version=0.3",
}


class OCIReferrerValidator:
    """Validates completeness and subject binding of OCI 1.1 referrer descriptors."""

    @classmethod
    def validate_referrers(
        cls,
        subject_digest: str,
        referrers: List[Dict[str, Any]],
    ) -> Dict[str, Any]:
        present_types: Set[str] = set()
        mismatched: List[str] = []

        for ref in referrers:
            ref_subject = ref.get("subjectDigest", "")
            art_type = ref.get("artifactType", "")
            if ref_subject != subject_digest:
                mismatched.append(art_type or "unknown")
            else:
                present_types.add(art_type)

        missing = sorted(REQUIRED_ARTIFACT_TYPES - present_types)
        valid = len(missing) == 0 and len(mismatched) == 0
        return {
            "valid": valid,
            "subject_digest": subject_digest,
            "missing_artifact_types": missing,
            "mismatched_subjects": mismatched,
        }


oci_referrer_validator = OCIReferrerValidator()
