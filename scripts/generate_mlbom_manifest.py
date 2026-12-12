#!/usr/bin/env python3
"""Generate CycloneDX 1.6 Machine Learning Bill of Materials (ML-BOM) manifest."""

import json
import sys
from datetime import datetime, timezone


def generate_mlbom(output_path: str) -> None:
    mlbom = {
        "bomFormat": "CycloneDX",
        "specVersion": "1.6",
        "metadata": {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "component": {"name": "enterprise-ml-verifier", "type": "machine-learning-model"},
        },
        "models": [
            {
                "name": "supply-chain-anomaly-classifier",
                "format": "safetensors",
                "license": "Apache-2.0",
            }
        ],
    }
    with open(output_path, "w", encoding="utf-8") as handle:
        json.dump(mlbom, handle, indent=2)
    print(f"Generated CycloneDX 1.6 ML-BOM at {output_path}")


if __name__ == "__main__":
    dest = sys.argv[1] if len(sys.argv) > 1 else "build/mlbom.json"
    generate_mlbom(dest)
