#!/usr/bin/env python3
"""Audit model artifact directory to reject unsafe pickle checkpoints."""

import os
import sys

UNSAFE_EXTS = {".pkl", ".pickle", ".pt", ".pth", ".ckpt"}


def scan_directory(target_dir: str) -> int:
    violations = []
    for root, _, files in os.walk(target_dir):
        for fname in files:
            _, ext = os.path.splitext(fname.lower())
            if ext in UNSAFE_EXTS:
                violations.append(os.path.join(root, fname))
    if violations:
        print(f"Unsafe serialized model artifacts detected: {violations}")
        return 1
    print("All model artifacts conform to safe serialization standards.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: audit_ml_model_formats.py <models-directory>")
        sys.exit(0)
    sys.exit(scan_directory(sys.argv[1]))
