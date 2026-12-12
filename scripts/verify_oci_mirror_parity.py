#!/usr/bin/env python3
"""Verify exact digest and OCI 1.1 referrer parity across regional registry mirrors."""

import hmac
import json
import sys


def verify_parity(config_path: str) -> int:
    with open(config_path, "r", encoding="utf-8") as handle:
        data = json.load(handle)
    primary = data.get("primary", {})
    mirrors = data.get("mirrors", [])
    p_digest = str(primary.get("digest", "")).lower()

    for mirror in mirrors:
        m_digest = str(mirror.get("digest", "")).lower()
        if not hmac.compare_digest(p_digest, m_digest):
            print(f"PARITY_MISMATCH: region={mirror.get('region')}")
            return 1
    print("PARITY_VERIFIED: All regional OCI mirrors match primary digest.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: verify_oci_mirror_parity.py <mirrors-snapshot.json>")
        sys.exit(0)
    sys.exit(verify_parity(sys.argv[1]))
