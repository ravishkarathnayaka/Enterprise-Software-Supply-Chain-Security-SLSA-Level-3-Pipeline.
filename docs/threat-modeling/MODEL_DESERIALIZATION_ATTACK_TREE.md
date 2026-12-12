# Attack Tree: Malicious AI/ML Model Deserialization & Arbitrary Code Execution

## Root Threat
Adversary embeds malicious `__reduce__` opcodes inside a publicly hosted model checkpoint to gain RCE on inference cluster nodes.

## Mitigation Branches
- **Format Enforcement**: Reject `.pkl`, `.pt`, `.bin` pickle archives at CI and admission stages; require `safetensors`.
- **Static Opcode Scan**: Run model scanner prior to mirror ingestion.
- **Runtime Sandboxing**: Execute inference workloads inside gVisor `RuntimeClass` with read-only rootfs and default-deny egress.
