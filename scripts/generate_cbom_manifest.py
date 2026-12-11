#!/usr/bin/env python3
"""Generate CycloneDX 1.6 Cryptography Bill of Materials (CBOM) JSON artifact."""

import json
import sys
from datetime import datetime, timezone


def build_cbom(output_path: str) -> None:
    document = {
        "bomFormat": "CycloneDX",
        "specVersion": "1.6",
        "metadata": {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "component": {"name": "enterprise-supply-chain-api", "version": "1.0.0"},
        },
        "components": [
            {"type": "cryptographic-asset", "name": "ML-DSA-65"},
            {"type": "cryptographic-asset", "name": "ML-KEM-768"},
            {"type": "cryptographic-asset", "name": "SHA-384"},
            {"type": "cryptographic-asset", "name": "TLS-1.3"},
        ],
    }
    with open(output_path, "w", encoding="utf-8") as handle:
        json.dump(document, handle, indent=2)
    print(f"Generated CycloneDX 1.6 CBOM at {output_path}")


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "build/cbom.json"
    build_cbom(target)
