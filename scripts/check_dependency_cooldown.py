#!/usr/bin/env python3
"""Evaluate candidate dependency publication age against 72-hour cool-down policy."""

import json
import sys


def check_cooldown(filepath: str, min_hours: int = 72) -> int:
    with open(filepath, "r", encoding="utf-8") as handle:
        entries = json.load(handle)
    blocked = [
        e["name"]
        for e in entries
        if int(e.get("hours_since_publish", 0)) < min_hours
        and not (e.get("is_security_patch") and e.get("dual_reviewed"))
    ]
    if blocked:
        print(f"COOLDOWN_BLOCKED: {blocked}")
        return 1
    print("All candidate dependencies satisfy the 72-hour cool-down policy.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: check_dependency_cooldown.py <candidates.json>")
        sys.exit(0)
    sys.exit(check_cooldown(sys.argv[1]))
