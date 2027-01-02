# NIST SP 800-190 Application Container Security Guide Control Mapping

## Risk Countermeasure Alignment
1. **Image Risks (Section 4.1)**: Distroless minimal base images, Trivy CVE gates, Semgrep SAST, and immutable digest pinning.
2. **Registry Risks (Section 4.2)**: Approved private mirrors, OCI 1.1 referrer integrity, and Cosign keyless verification.
3. **Orchestrator Risks (Section 4.3)**: Least-privilege RBAC, Kyverno PSS Restricted, and etcd encryption at rest.
4. **Container & Host OS Risks (Section 4.4–4.5)**: Non-root UIDs, dropped capabilities, gVisor/Wasmtime sandboxing, and eBPF runtime enforcement.
