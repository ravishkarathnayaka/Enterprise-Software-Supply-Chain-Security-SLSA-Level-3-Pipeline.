#!/usr/bin/env python3
"""Query GUAC SBOM graph snapshot JSON to determine blast radius of a package."""

import json
import sys


def query_impact(graph_path: str, package_name: str) -> int:
    with open(graph_path, "r", encoding="utf-8") as handle:
        sboms = json.load(handle)
    needle = package_name.strip().lower()
    impacted = [svc for svc, deps in sboms.items() if needle in {d.lower() for d in deps}]
    print(f"Package '{needle}' impacts {len(impacted)} services: {impacted}")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: query_guac_blast_radius.py <sboms.json> <package_name>")
        sys.exit(0)
    sys.exit(query_impact(sys.argv[1], sys.argv[2]))
