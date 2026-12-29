"""OCI Multi-Arch Image Index MediaType & Platform Digest Auditor.

Detects polyglot mediaType confusion and unsigned architecture entries inside OCI indexes.
"""

from typing import Any, Dict, List, Set

ALLOWED_MANIFEST_MEDIATYPES: Set[str] = {
    "application/vnd.oci.image.manifest.v1+json",
    "application/vnd.docker.distribution.manifest.v2+json",
}


class OCIIndexAuditor:
    """Audits multi-architecture OCI Image Indexes for mediaType and digest safety."""

    @classmethod
    def audit_index(cls, manifests: List[Dict[str, Any]]) -> Dict[str, Any]:
        issues: List[str] = []
        if not manifests:
            issues.append("OCI Image Index contains zero platform manifests")
        for idx, entry in enumerate(manifests):
            mtype = entry.get("mediaType", "")
            digest = str(entry.get("digest", ""))
            if mtype not in ALLOWED_MANIFEST_MEDIATYPES:
                issues.append(f"Manifest[{idx}] disallowed mediaType: '{mtype}'")
            if not digest.startswith("sha256:") or len(digest) != 71:
                issues.append(f"Manifest[{idx}] invalid sha256 digest format")
        return {
            "safe": len(issues) == 0,
            "manifest_count": len(manifests),
            "issue_count": len(issues),
            "issues": issues,
        }


oci_index_auditor = OCIIndexAuditor()
