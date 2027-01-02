#!/usr/bin/env python3
"""Validate Sigstore Bundle v0.3 JSON files for offline verification completeness."""

import json
import sys

MEDIA_TYPE = "application/vnd.dev.sigstore.bundle+json;version=0.3"


def validate_bundle(filepath: str) -> int:
    with open(filepath, "r", encoding="utf-8") as handle:
        bundle = json.load(handle)
    vm = bundle.get("verificationMaterial", {})
    ok = (
        bundle.get("mediaType") == MEDIA_TYPE
        and bool(vm.get("certificate"))
        and bool(vm.get("tlogEntries"))
        and bool(bundle.get("dsseEnvelope"))
    )
    if not ok:
        print("BUNDLE_INVALID: Missing required Sigstore v0.3 offline verification fields")
        return 1
    print("BUNDLE_VALID: Sigstore v0.3 offline verification material complete.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: validate_sigstore_bundle_v0_3.py <bundle.sigstore.json>")
        sys.exit(0)
    sys.exit(validate_bundle(sys.argv[1]))
