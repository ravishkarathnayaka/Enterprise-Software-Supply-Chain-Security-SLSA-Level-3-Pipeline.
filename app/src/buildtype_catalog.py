"""SLSA v1.1 Approved BuildType URI Catalog Resolver.

Validates provenance buildType URIs against the enterprise certified builder registry.
"""

from typing import Any, Dict

APPROVED_BUILD_TYPES: Dict[str, str] = {
    "https://slsa-framework.github.io/github-actions-buildtypes/workflow/v1": "SLSA_BUILD_LEVEL_3",
    "https://enterprise.supplychain.net/buildtypes/hermetic-microvm/v1": "SLSA_BUILD_LEVEL_4",
    "https://enterprise.supplychain.net/buildtypes/wasm-component/v1": "SLSA_BUILD_LEVEL_3",
}


class BuildTypeCatalog:
    """Resolves and validates SLSA v1.1 BuildType URIs."""

    @staticmethod
    def resolve_build_type(build_type_uri: str) -> Dict[str, Any]:
        level = APPROVED_BUILD_TYPES.get(build_type_uri.strip())
        return {
            "approved": level is not None,
            "build_type": build_type_uri,
            "certified_level": level or "UNTRUSTED",
        }


buildtype_catalog = BuildTypeCatalog()
