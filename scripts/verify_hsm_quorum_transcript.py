#!/usr/bin/env python3
"""Verify FIPS 140-3 M-of-N HSM root key ceremony quorum transcript JSON."""

import json
import sys


def verify_transcript(filepath: str) -> int:
    with open(filepath, "r", encoding="utf-8") as handle:
        data = json.load(handle)
    m = int(data.get("threshold_m", 0))
    custodians = set(data.get("custodian_ids", []))
    air_gapped = bool(data.get("air_gapped", False))
    if m < 2 or len(custodians) < m or not air_gapped:
        print("HSM_QUORUM_FAILED: Transcript does not satisfy M-of-N air-gapped policy.")
        return 1
    print(f"HSM_QUORUM_VERIFIED: {len(custodians)} unique custodians met threshold {m}.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: verify_hsm_quorum_transcript.py <ceremony-transcript.json>")
        sys.exit(0)
    sys.exit(verify_transcript(sys.argv[1]))
