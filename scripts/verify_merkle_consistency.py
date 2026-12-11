#!/usr/bin/env python3
"""Verify RFC 6962 Merkle tree leaf inclusion proof from CLI."""

import hashlib
import hmac
import sys


def compute_root(leaf_payload: bytes, sibling_hex: str) -> str:
    leaf_hash = hashlib.sha256(b"\x00" + leaf_payload).digest()
    sibling_bytes = bytes.fromhex(sibling_hex)
    return hashlib.sha256(b"\x01" + leaf_hash + sibling_bytes).hexdigest()


if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: verify_merkle_consistency.py <leaf_text> <sibling_hex> <expected_root>")
        sys.exit(0)
    computed = compute_root(sys.argv[1].encode("utf-8"), sys.argv[2])
    ok = hmac.compare_digest(computed, sys.argv[3].lower())
    print("MERKLE_PROOF_VALID" if ok else "MERKLE_PROOF_INVALID")
    sys.exit(0 if ok else 1)
