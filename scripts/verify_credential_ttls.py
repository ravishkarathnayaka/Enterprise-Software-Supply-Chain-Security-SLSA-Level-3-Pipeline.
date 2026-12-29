#!/usr/bin/env python3
"""Audit credential TTL configuration JSON against Secret-Zero maximum lifetime ceilings."""

import json
import sys

CEILINGS = {
    "github_oidc_jwt": 900,
    "fulcio_cert": 600,
    "spiffe_svid": 3600,
    "k8s_projected_sa": 3600,
    "cloud_sts_session": 3600,
}


def audit_ttls(filepath: str) -> int:
    with open(filepath, "r", encoding="utf-8") as handle:
        cfg = json.load(handle)
    violations = []
    for key, val in cfg.items():
        ceiling = CEILINGS.get(key)
        if ceiling is None or int(val) <= 0 or int(val) > ceiling:
            violations.append((key, val, ceiling))
    if violations:
        print(f"TTL_POLICY_VIOLATIONS: {violations}")
        return 1
    print("All ephemeral credential TTLs comply with Secret-Zero policy.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: verify_credential_ttls.py <ttl-config.json>")
        sys.exit(0)
    sys.exit(audit_ttls(sys.argv[1]))
