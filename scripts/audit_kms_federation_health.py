#!/usr/bin/env python3
"""Audit multi-cloud KMS signing provider federation health snapshot."""

import json
import sys


def audit_kms(filepath: str) -> int:
    with open(filepath, "r", encoding="utf-8") as handle:
        providers = json.load(handle)
    healthy = [
        p for p in providers if p.get("healthy") and p.get("fips_validated") and p.get("latency_ms", 9999) <= 500
    ]
    if not healthy:
        print("KMS_FEDERATION_CRITICAL: Zero healthy FIPS signing providers available")
        return 1
    print(f"KMS_FEDERATION_HEALTHY: {len(healthy)} active FIPS providers")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: audit_kms_federation_health.py <kms-status.json>")
        sys.exit(0)
    sys.exit(audit_kms(sys.argv[1]))
