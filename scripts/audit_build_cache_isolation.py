#!/usr/bin/env python3
"""Audit CI build cache configuration JSON for cross-branch poisoning isolation."""

import json
import sys


def audit_cache(filepath: str) -> int:
    with open(filepath, "r", encoding="utf-8") as handle:
        cfg = json.load(handle)
    if cfg.get("pr_can_write_release_cache", False) or not cfg.get("release_verifies_cas_hashes", False):
        print("CACHE_ISOLATION_FAILED: Release build cache exposed to untrusted PR writes")
        return 1
    print("CACHE_ISOLATION_VERIFIED: Branch cache scopes properly isolated.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: audit_build_cache_isolation.py <cache-policy.json>")
        sys.exit(0)
    sys.exit(audit_cache(sys.argv[1]))
