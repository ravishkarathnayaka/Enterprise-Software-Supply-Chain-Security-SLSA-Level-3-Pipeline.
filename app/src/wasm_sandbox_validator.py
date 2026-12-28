"""WebAssembly (Wasm/WASI) Capability Sandbox Policy Validator.

Enforces deterministic instruction fuel caps, linear memory ceilings, and WASI isolation.
"""

from typing import Any, Dict, List


class WasmSandboxValidator:
    """Validates Wasm runtime configuration against DoS and capability limits."""

    MAX_MEMORY_MIB = 32
    MAX_FUEL_LIMIT = 1_000_000

    @classmethod
    def validate_config(cls, config: Dict[str, Any]) -> Dict[str, Any]:
        violations: List[str] = []
        fuel = int(config.get("fuel_limit", 0))
        if fuel <= 0 or fuel > cls.MAX_FUEL_LIMIT:
            violations.append(
                f"fuel_limit must be between 1 and {cls.MAX_FUEL_LIMIT}"
            )
        memory_mib = int(config.get("max_memory_mib", 0))
        if memory_mib <= 0 or memory_mib > cls.MAX_MEMORY_MIB:
            violations.append(
                f"max_memory_mib must be between 1 and {cls.MAX_MEMORY_MIB}"
            )
        if config.get("preopened_dirs"):
            violations.append("WASI preopened_dirs must be empty for sandboxed modules")
        if not str(config.get("module_digest", "")).startswith("sha256:"):
            violations.append("module_digest must be pinned with sha256:")

        return {
            "valid": len(violations) == 0,
            "violation_count": len(violations),
            "violations": violations,
        }


wasm_sandbox_validator = WasmSandboxValidator()
