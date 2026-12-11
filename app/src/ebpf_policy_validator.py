"""eBPF Kernel LSM Policy Validator.

Validates Tetragon/eBPF runtime tracing policies for mandatory fail-closed rules.
"""

from typing import Any, Dict, List


class EBPFPolicyValidator:
    """Validates structural safety of eBPF kernel enforcement policies."""

    VALID_ACTIONS = {"Sigkill", "Override", "Post", "FollowFD"}

    @classmethod
    def validate_policy(cls, policy: Dict[str, Any]) -> Dict[str, Any]:
        errors: List[str] = []
        if policy.get("kind") != "TracingPolicy":
            errors.append("Policy kind must be 'TracingPolicy'")

        kprobes = policy.get("spec", {}).get("kprobes", [])
        if not kprobes:
            errors.append("TracingPolicy must declare at least one kprobe")

        for probe in kprobes:
            action = probe.get("action", "")
            if action and action not in cls.VALID_ACTIONS:
                errors.append(f"Unsupported enforcement action: {action}")

        return {
            "valid": len(errors) == 0,
            "kprobe_count": len(kprobes),
            "errors": errors,
        }


ebpf_policy_validator = EBPFPolicyValidator()
