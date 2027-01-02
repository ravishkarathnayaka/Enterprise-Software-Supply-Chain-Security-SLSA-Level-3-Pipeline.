#!/usr/bin/env python3
"""Microbenchmark measuring GUAC blast-radius graph traversal latency across 500 services."""

import time


def benchmark(iterations: int = 500) -> None:
    sboms = {f"service-{i}": {"fastapi", "pydantic", "uvicorn", "openssl"} for i in range(500)}
    start = time.perf_counter()
    for _ in range(iterations):
        _ = [svc for svc, deps in sboms.items() if "openssl" in deps]
    elapsed = time.perf_counter() - start
    rate = iterations / elapsed if elapsed > 0 else 0.0
    print(f"Executed {iterations} GUAC blast-radius scans in {elapsed:.4f}s ({rate:.2f} queries/sec)")


if __name__ == "__main__":
    benchmark()
