#!/usr/bin/env python3
"""Microbenchmark measuring TUF metadata freshness and witness quorum verification rate."""

import time
from datetime import datetime, timezone


def benchmark(iterations: int = 1000) -> None:
    expires = datetime.fromisoformat("2099-01-01T00:00:00+00:00")
    witnesses = ["witness-us", "witness-eu", "witness-apac"]
    start = time.perf_counter()
    for _ in range(iterations):
        _ = expires > datetime.now(timezone.utc) and len(set(witnesses)) >= 3
    elapsed = time.perf_counter() - start
    rate = iterations / elapsed if elapsed > 0 else 0.0
    print(f"Executed {iterations} TUF/witness checks in {elapsed:.4f}s ({rate:.2f} checks/sec)")


if __name__ == "__main__":
    benchmark()
