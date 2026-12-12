#!/usr/bin/env python3
"""Microbenchmark measuring canonical JSON forensic bundle SHA-256 sealing throughput."""

import hashlib
import json
import time


def benchmark_sealing(iterations: int = 1000) -> None:
    sample = {
        "pod_name": "enterprise-secure-app-0",
        "namespace": "enterprise-sec-pipeline",
        "image_digest": "sha256:" + "a" * 64,
        "trigger_rule": "FalcoMeshTamper",
    }
    start = time.perf_counter()
    for _ in range(iterations):
        canonical = json.dumps(sample, sort_keys=True).encode("utf-8")
        _ = hashlib.sha256(canonical).hexdigest()
    elapsed = time.perf_counter() - start
    rate = iterations / elapsed if elapsed > 0 else 0.0
    print(f"Sealed {iterations} forensic snapshots in {elapsed:.4f}s ({rate:.2f} snapshots/sec)")


if __name__ == "__main__":
    benchmark_sealing()
