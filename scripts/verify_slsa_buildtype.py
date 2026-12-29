#!/usr/bin/env python3
"""Verify SLSA v1.1 provenance predicate buildType against enterprise catalog."""

import json
import sys

APPROVED = {
    "https://slsa-framework.github.io/github-actions-buildtypes/workflow/v1",
    "https://enterprise.supplychain.net/buildtypes/hermetic-microvm/v1",
    "https://enterprise.supplychain.net/buildtypes/wasm-component/v1",
}


def verify_predicate(filepath: str) -> int:
    with open(filepath, "r", encoding="utf-8") as handle:
        doc = json.load(handle)
    btype = doc.get("predicate", {}).get("buildDefinition", {}).get("buildType", "")
    if btype not in APPROVED:
        print(f"UNTRUSTED_BUILDTYPE: '{btype}'")
        return 1
    print(f"APPROVED_BUILDTYPE: {btype}")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: verify_slsa_buildtype.py <provenance.json>")
        sys.exit(0)
    sys.exit(verify_predicate(sys.argv[1]))
