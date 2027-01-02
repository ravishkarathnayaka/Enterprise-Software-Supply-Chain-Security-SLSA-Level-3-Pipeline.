#!/usr/bin/env python3
"""Verify constant-time SHA-256 convergence across two independent hermetic builder reports."""

import hmac
import json
import sys


def verify_pair(file_a: str, file_b: str) -> int:
    with open(file_a, "r", encoding="utf-8") as fa, open(file_b, "r", encoding="utf-8") as fb:
        a = json.load(fa)
        b = json.load(fb)
    if a.get("builder_id") == b.get("builder_id"):
        print("FAILURE: Attestations originated from identical builder_id")
        return 1
    if not hmac.compare_digest(str(a.get("sha256", "")).lower(), str(b.get("sha256", "")).lower()):
        print("FAILURE: Dual-builder SHA-256 digest divergence detected")
        return 1
    print("SUCCESS: Dual-builder bit-for-bit convergence verified.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: verify_dual_builder_digests.py <builder_a.json> <builder_b.json>")
        sys.exit(0)
    sys.exit(verify_pair(sys.argv[1], sys.argv[2]))
