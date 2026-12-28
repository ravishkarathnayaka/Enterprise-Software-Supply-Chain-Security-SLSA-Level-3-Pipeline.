"""Unit tests for WasmSandboxValidator."""

from src.wasm_sandbox_validator import WasmSandboxValidator


def test_wasm_sandbox_valid():
    cfg = {
        "fuel_limit": 500000,
        "max_memory_mib": 16,
        "preopened_dirs": [],
        "module_digest": "sha256:" + "a" * 64,
    }
    res = WasmSandboxValidator.validate_config(cfg)
    assert res["valid"] is True
    assert res["violation_count"] == 0


def test_wasm_sandbox_rejects_excessive_memory():
    cfg = {
        "fuel_limit": 5_000_000,
        "max_memory_mib": 256,
        "preopened_dirs": ["/etc"],
        "module_digest": "latest",
    }
    res = WasmSandboxValidator.validate_config(cfg)
    assert res["valid"] is False
    assert res["violation_count"] == 4
