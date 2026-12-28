#!/usr/bin/env python3
"""Validate OpenVEX v0.2.0 JSON documents for mandatory reachability justifications."""

import json
import sys

ALLOWED_JUST = {
    "component_not_present",
    "vulnerable_code_not_present",
    "vulnerable_code_not_in_execute_path",
    "vulnerable_code_cannot_be_controlled_by_adversary",
    "inline_mitigations_already_exist",
}


def validate_file(filepath: str) -> int:
    with open(filepath, "r", encoding="utf-8") as handle:
        doc = json.load(handle)
    if doc.get("@context") != "https://openvex.dev/ns/v0.2.0":
        print("ERROR: Unsupported OpenVEX @context")
        return 1
    for stmt in doc.get("statements", []):
        if stmt.get("status") == "not_affected" and stmt.get("justification") not in ALLOWED_JUST:
            print(f"ERROR: Missing valid justification for {stmt.get('vulnerability')}")
            return 1
    print("OpenVEX document validated successfully.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: validate_openvex_document.py <statement.openvex.json>")
        sys.exit(0)
    sys.exit(validate_file(sys.argv[1]))
