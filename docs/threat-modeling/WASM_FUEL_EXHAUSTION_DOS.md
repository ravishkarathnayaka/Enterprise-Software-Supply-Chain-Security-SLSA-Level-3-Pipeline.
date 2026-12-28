# Threat Model: WebAssembly Module Resource Exhaustion & Side-Channel Risks

## Attack Scenarios
1. **CPU Starvation**: Adversary submits deeply nested JSON payloads to Wasm policy evaluators causing unbounded loop execution.
2. **Linear Memory Amplification**: Crafted inputs trigger uncontrolled Wasm linear memory page growth.

## Countermeasures
- **Strict Fuel Quotas**: Cap deterministic instruction fuel per invocation (e.g., 1,000,000 fuel units).
- **Linear Memory Ceilings**: Restrict maximum Wasm linear memory to 32 MiB per sandbox instance.
- **Epoch Interruption**: Host runtime enforces hard 25ms wall-clock timeout per admission call.
