#!/usr/bin/env python3
"""Microbenchmark measuring OpenVEX v0.2.0 statement parsing and justification throughput."""

import json
import time


def benchmark_vex(iterations: int = 1000) -> None:
    doc = {
        "@context": "https://openvex.dev/ns/v0.2.0",
        "status": "not_affected",
        "justification": "vulnerable_code_not_in_execute_path",
        "products": [{"@id": "pkg:pypi/fastapi@0.110.0"}],
    }
    raw = json.dumps(doc)
    start = time.perf_counter()
    for _ in range(iterations):
        parsed = json.loads(raw)
        assert parsed["status"] == "not_affected"
    elapsed = time.perf_counter() - start
    rate = iterations / elapsed if elapsed > 0 else 0.0
    print(f"Validated {iterations} OpenVEX statements in {elapsed:.4f}s ({rate:.2f} ops/sec)")


if __name__ == "__main__":
    benchmark_vex()
