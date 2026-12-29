"""Admission Policy Mutation Test Runner.

Injects synthetic policy-violating pod manifests to verify 100% policy kill-rate.
"""

from typing import Any, Dict, List
from src.policy_engine import AdmissionPolicyEngine


class PolicyMutationRunner:
    """Runs negative security mutations against the admission policy engine."""

    MUTANT_CATALOG: List[Dict[str, Any]] = [
        {
            "name": "privileged-escalation-mutant",
            "manifest": {
                "metadata": {
                    "labels": {
                        "app.kubernetes.io/name": "mutant",
                        "app.kubernetes.io/part-of": "test",
                    }
                },
                "spec": {
                    "containers": [
                        {
                            "name": "app",
                            "securityContext": {
                                "privileged": True,
                                "readOnlyRootFilesystem": True,
                            },
                        }
                    ]
                },
            },
        },
        {
            "name": "writable-rootfs-mutant",
            "manifest": {
                "metadata": {
                    "labels": {
                        "app.kubernetes.io/name": "mutant",
                        "app.kubernetes.io/part-of": "test",
                    }
                },
                "spec": {
                    "containers": [
                        {
                            "name": "app",
                            "securityContext": {
                                "privileged": False,
                                "readOnlyRootFilesystem": False,
                            },
                        }
                    ]
                },
            },
        },
        {
            "name": "missing-labels-mutant",
            "manifest": {
                "metadata": {"labels": {}},
                "spec": {
                    "containers": [
                        {
                            "name": "app",
                            "securityContext": {
                                "privileged": False,
                                "readOnlyRootFilesystem": True,
                            },
                        }
                    ]
                },
            },
        },
    ]

    @classmethod
    def run_mutation_suite(cls) -> Dict[str, Any]:
        killed = 0
        survivors: List[str] = []
        for case in cls.MUTANT_CATALOG:
            res = AdmissionPolicyEngine.evaluate(case["manifest"])
            if not res["allowed"]:
                killed += 1
            else:
                survivors.append(case["name"])
        total = len(cls.MUTANT_CATALOG)
        kill_rate = round((killed / total) * 100.0, 2) if total > 0 else 0.0
        return {
            "total_mutants": total,
            "killed_mutants": killed,
            "surviving_mutants": survivors,
            "kill_rate_percent": kill_rate,
            "passed": len(survivors) == 0,
        }


policy_mutation_runner = PolicyMutationRunner()
