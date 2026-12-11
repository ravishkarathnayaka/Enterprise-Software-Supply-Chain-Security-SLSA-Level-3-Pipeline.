#!/usr/bin/env python3
"""Microbenchmark measuring RFC 6962 Merkle tree hash verification throughput."""

import hashlib
import time


def run_benchmark(iterations: int = 1000) -> None:
    leaf = hashlib.sha256(b"\x00slsa-provenance-record").digest()
    sibling = hashlib.sha256(b"\x00neighbor-leaf-record").digest()
    start = time.perf_counter()
    for _ in range(iterations):
        _ = hashlib.sha256(b"\x01" + leaf + sibling).hexdigest()
    elapsed = time.perf_counter() - start
    rate = iterations / elapsed if elapsed > 0 else 0.0
    print(f"Verified {iterations} Merkle nodes in {elapsed:.4f}s ({rate:.2f} ops/sec)")


if __name__ == "__main__":
    run_benchmark()
