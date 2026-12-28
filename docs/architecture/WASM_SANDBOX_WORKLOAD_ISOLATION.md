# WebAssembly (Wasm/WASI) Capability-Based Workload & Policy Sandboxing

## Architectural Rationale
Running untrusted plugin evaluation or admission verification modules inside WebAssembly (Wasmtime / SpinKube) eliminates OS shell attack surfaces, libc vulnerabilities, and raw syscall exposure.

## Capability Controls
- **Zero Implicit Filesystem Access**: WASI preopened directories default to empty read-only mounts.
- **Deterministic Fuel Metering**: Execution instructions are capped to prevent algorithmic complexity DoS attacks.
- **Signed OCI Wasm Modules**: Wasm components are packaged as OCI 1.1 artifacts signed with Cosign keyless OIDC identities.
