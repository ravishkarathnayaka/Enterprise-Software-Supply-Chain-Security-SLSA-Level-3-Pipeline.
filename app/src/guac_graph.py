"""GUAC Artifact Lineage & Blast-Radius Query Engine.

Resolves direct and transitive service dependencies to compute rapid zero-day impact.
"""

from typing import Any, Dict, List, Set


class GUACLineageGraph:
    """In-memory artifact composition graph supporting blast-radius queries."""

    @staticmethod
    def find_blast_radius(
        target_package: str,
        service_sboms: Dict[str, List[str]],
    ) -> Dict[str, Any]:
        needle = target_package.strip().lower()
        impacted: List[str] = []
        for service, deps in sorted(service_sboms.items()):
            normalized: Set[str] = {d.strip().lower() for d in deps}
            if needle in normalized:
                impacted.append(service)
        return {
            "target_package": needle,
            "impacted_count": len(impacted),
            "impacted_services": impacted,
            "requires_emergency_patch": len(impacted) > 0,
        }


guac_lineage_graph = GUACLineageGraph()
