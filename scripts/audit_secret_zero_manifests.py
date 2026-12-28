#!/usr/bin/env python3
"""Scan Kubernetes manifests directory for Secret-Zero envFrom.secretRef violations."""

import os
import sys


def audit_manifests(manifests_dir: str) -> int:
    violations = []
    for root, _, files in os.walk(manifests_dir):
        for fname in files:
            if not fname.endswith((".yaml", ".yml")):
                continue
            fpath = os.path.join(root, fname)
            with open(fpath, "r", encoding="utf-8") as handle:
                content = handle.read()
            if "secretRef:" in content and "envFrom:" in content:
                violations.append(fpath)
    if violations:
        print(f"Secret-Zero envFrom.secretRef violations found: {violations}")
        return 1
    print("All Kubernetes manifests pass Secret-Zero environment inspection.")
    return 0


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "kubernetes/manifests"
    sys.exit(audit_manifests(target))
