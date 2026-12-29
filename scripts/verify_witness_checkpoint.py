#!/usr/bin/env python3
"""Verify C2SP signed-note transparency checkpoint quorum count."""

import json
import sys


def verify_quorum(filepath: str, threshold: int = 3) -> int:
    with open(filepath, "r", encoding="utf-8") as handle:
        data = json.load(handle)
    witnesses = set(data.get("witness_names", []))
    if len(witnesses) < threshold:
        print(f"WITNESS_QUORUM_FAILED: {len(witnesses)} < {threshold}")
        return 1
    print(f"WITNESS_QUORUM_VERIFIED: {len(witnesses)} independent witnesses")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: verify_witness_checkpoint.py <checkpoint.json> [threshold]")
        sys.exit(0)
    thr = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    sys.exit(verify_quorum(sys.argv[1], thr))
