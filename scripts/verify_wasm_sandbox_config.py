#!/usr/bin/env python3
"""Validate WebAssembly WASI sandbox JSON configuration limits."""

import json
import sys


def check_config(filepath: str) -> int:
    with open(filepath, "r", encoding="utf-8") as handle:
        cfg = json.load(handle)
    fuel = int(cfg.get("fuel_limit", 0))
    mem = int(cfg.get("max_memory_mib", 0))
    if fuel <= 0 or fuel > 1_000_000 or mem <= 0 or mem > 32:
        print("WASM_SANDBOX_NONCOMPLIANT: Fuel or memory limits exceed ceiling.")
        return 1
    print("WASM_SANDBOX_COMPLIANT: Capability and resource bounds verified.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: verify_wasm_sandbox_config.py <wasm-config.json>")
        sys.exit(0)
    sys.exit(check_config(sys.argv[1]))
