"""Unit tests for PolicyMutationRunner."""

from src.policy_mutator import PolicyMutationRunner


def test_policy_mutation_100_percent_kill_rate():
    res = PolicyMutationRunner.run_mutation_suite()
    assert res["passed"] is True
    assert res["kill_rate_percent"] == 100.0
    assert res["surviving_mutants"] == []
