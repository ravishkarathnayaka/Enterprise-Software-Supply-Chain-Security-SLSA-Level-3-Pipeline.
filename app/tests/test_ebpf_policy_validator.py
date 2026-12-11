"""Unit tests for EBPFPolicyValidator."""

from src.ebpf_policy_validator import EBPFPolicyValidator


def test_valid_ebpf_tracing_policy():
    policy = {
        "kind": "TracingPolicy",
        "spec": {"kprobes": [{"call": "sys_execve", "action": "Sigkill"}]},
    }
    res = EBPFPolicyValidator.validate_policy(policy)
    assert res["valid"] is True
    assert res["kprobe_count"] == 1


def test_invalid_ebpf_policy_action():
    policy = {
        "kind": "TracingPolicy",
        "spec": {"kprobes": [{"call": "sys_execve", "action": "UnknownAction"}]},
    }
    res = EBPFPolicyValidator.validate_policy(policy)
    assert res["valid"] is False
    assert len(res["errors"]) == 1
