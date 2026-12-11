# Threat Analysis: Diverse Double-Compiling (DDC) Against Compiler Backdoors

## Ken Thompson "Trusting Trust" Vector
A compromised compiler or base toolchain binary could inject persistent backdoors into newly compiled microservices while remaining invisible in source code audits.

## Architectural Countermeasures
1. **Multi-Toolchain Reproducibility**: Rebuild release artifacts across independent compiler toolchains (GCC vs Clang, independent Python build images).
2. **Bit-for-Bit Comparison**: Compare resulting output SHA-256 digests; any non-deterministic divergence blocks release promotion.
3. **Bootstrap Traceability**: Anchor base container digests to minimal reproducible bootstrap seeds.
