# Memory-Safe Security Tooling & Parser Selection Standard

## Policy Directive
Following NSA/CISA guidance on memory safety, all newly adopted parsers processing untrusted external metadata (SBOMs, OCI manifests, X.509 certs, provenance JSON) must execute in memory-safe runtimes (Go, Rust, Python, or Wasmtime sandboxes).

## Legacy Native Code Containment
Where legacy C/C++ shared libraries remain unavoidable, processes must execute with seccomp `RuntimeDefault`, read-only rootfs, ASLR/PIE, and gVisor isolation.
