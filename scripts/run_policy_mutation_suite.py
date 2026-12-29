#!/usr/bin/env python3
"""Execute local admission policy mutation suite and enforce 100% kill-rate."""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))
from src.policy_mutator import PolicyMutationRunner


def main() -> int:
    res = PolicyMutationRunner.run_mutation_suite()
    print(
        f"Mutation Suite: killed={res['killed_mutants']}/{res['total_mutants']} "
        f"({res['kill_rate_percent']}%)"
    )
    return 0 if res["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
