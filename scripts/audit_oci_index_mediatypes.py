#!/usr/bin/env python3
"""Audit OCI multi-architecture Image Index JSON for mediaType confusion."""

import json
import sys

ALLOWED = {
    "application/vnd.oci.image.manifest.v1+json",
    "application/vnd.docker.distribution.manifest.v2+json",
}


def audit_index(filepath: str) -> int:
    with open(filepath, "r", encoding="utf-8") as handle:
        index = json.load(handle)
    bad = [
        m.get("mediaType")
        for m in index.get("manifests", [])
        if m.get("mediaType") not in ALLOWED
    ]
    if bad:
        print(f"OCI_INDEX_MEDIATYPE_VIOLATION: {bad}")
        return 1
    print("OCI Image Index mediaTypes verified.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: audit_oci_index_mediatypes.py <index.json>")
        sys.exit(0)
    sys.exit(audit_index(sys.argv[1]))
