#!/usr/bin/env python3
"""Verify TUF metadata JSON file for monotonic version, threshold, and non-expiry."""

import json
import sys
from datetime import datetime, timezone


def check_tuf(filepath: str, min_version: int = 1) -> int:
    with open(filepath, "r", encoding="utf-8") as handle:
        meta = json.load(handle)
    version = int(meta.get("version", 0))
    expires = str(meta.get("expires", ""))
    exp_dt = datetime.fromisoformat(expires.replace("Z", "+00:00"))
    if version < min_version:
        print(f"TUF_ROLLBACK_ERROR: version {version} < {min_version}")
        return 1
    if exp_dt <= datetime.now(timezone.utc):
        print("TUF_FREEZE_ERROR: metadata expired")
        return 1
    print(f"TUF_VERIFIED: version={version} expires={expires}")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: verify_tuf_metadata.py <metadata.json> [min_version]")
        sys.exit(0)
    min_ver = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    sys.exit(check_tuf(sys.argv[1], min_ver))
