#!/usr/bin/env python3
"""Audit Python requirements files for potential dependency typosquatting."""

import re
import sys

TIER1 = {"fastapi", "pydantic", "uvicorn", "cryptography", "requests", "pytest", "httpx"}


def edit_distance(a: str, b: str) -> int:
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a):
        curr = [i + 1]
        for j, cb in enumerate(b):
            curr.append(min(prev[j + 1] + 1, curr[j] + 1, prev[j] + (ca != cb)))
        prev = curr
    return prev[-1]


def audit_file(path: str) -> int:
    flagged = []
    with open(path, "r", encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            name = re.split(r"[=<>!~\[]", line)[0].strip().lower()
            if name in TIER1:
                continue
            for ref in TIER1:
                if 0 < edit_distance(name, ref) <= 2:
                    flagged.append((name, ref))
    if flagged:
        print(f"Typosquatting risk detected: {flagged}")
        return 1
    print("No typosquatting anomalies detected.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: audit_typosquat_requirements.py <requirements.txt>")
        sys.exit(0)
    sys.exit(audit_file(sys.argv[1]))
