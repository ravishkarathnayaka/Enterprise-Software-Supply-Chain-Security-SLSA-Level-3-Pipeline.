#!/usr/bin/env python3
"""Compare running pod image digests against cluster emergency revocation denylist."""

import json
import sys


def audit_running(pods_file: str, revoked_file: str) -> int:
    with open(pods_file, "r", encoding="utf-8") as fp, open(revoked_file, "r", encoding="utf-8") as fr:
        pods = json.load(fp)
        revoked = {d.lower() for d in json.load(fr).get("revoked_digests", [])}
    compromised = [p["pod_name"] for p in pods if p.get("digest", "").lower() in revoked]
    if compromised:
        print(f"REVOKED_WORKLOADS_DETECTED: {compromised}")
        return 1
    print("All running workloads verified against active digest revocation list.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: audit_runtime_revocations.py <running_pods.json> <revoked.json>")
        sys.exit(0)
    sys.exit(audit_running(sys.argv[1], sys.argv[2]))
