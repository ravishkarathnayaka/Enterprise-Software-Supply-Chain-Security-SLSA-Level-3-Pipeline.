#!/usr/bin/env python3
"""Verify declared cryptographic suite JSON against NSA CNSA 2.0 2027 mandates."""

import json
import sys

REQUIRED = {
    "symmetric": {"AES-256-GCM"},
    "hash": {"SHA-384", "SHA-512", "SHA3-384"},
    "signature": {"ML-DSA-87", "SLH-DSA-SHA2-256s", "LMS", "XMSS"},
    "kem": {"ML-KEM-1024", "X25519MLKEM1024"},
}


def verify_cnsa(filepath: str) -> int:
    with open(filepath, "r", encoding="utf-8") as handle:
        suite = json.load(handle)
    bad = [k for k, vals in REQUIRED.items() if suite.get(k) not in vals]
    if bad:
        print(f"CNSA_2_0_NONCOMPLIANT: {bad}")
        return 1
    print("CNSA_2_0_COMPLIANT: Cryptographic suite satisfies 2027 mandates.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: verify_cnsa_2_0_suite.py <crypto-suite.json>")
        sys.exit(0)
    sys.exit(verify_cnsa(sys.argv[1]))
