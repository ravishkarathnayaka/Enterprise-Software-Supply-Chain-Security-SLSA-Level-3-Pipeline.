# Operational Runbook: Sandboxed Wasm Module Fault & Cryptographic Rollback

## Alert Trigger
Wasmtime runtime reports elevated fuel-exhaustion traps or admission verification latency spikes following a module update.

## Rollback Steps
1. Identify previous signed OCI Wasm module digest from GitOps release history.
2. Revert GitOps manifest digest pin via signed PR and wait for CI verification.
3. Confirm Wasm runtime health probes recover and fuel trap rate returns to zero.
4. Perform offline deterministic replay of failing payload against quarantined Wasm binary.
