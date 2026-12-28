# GitOps Signed Reconciliation, Wasm Sandboxing & OpenVEX Assurance Report (Phase 8)

## Executive Summary
Phase 8 hardens continuous delivery reconciliation via cryptographically verified GitOps controllers (ArgoCD & Flux), isolates policy evaluators in capability-bounded WebAssembly sandboxes, formalizes FIPS 140-3 M-of-N HSM root key ceremonies, and automates OpenVEX v0.2.0 reachability validation.

## Control Assurance Matrix
| Capability Domain | Implemented Components | Enforcement Surface |
| :--- | :--- | :--- |
| Signed GitOps Reconciliation | `argocd-application-signed.yaml`, `flux-gitrepository-verified.yaml`, `/api/v1/gitops/verify` | GPG Commit Verification & Self-Heal Drift |
| Wasm Capability Sandboxing | `runtime-class-wasmtime.yaml`, `app/src/wasm_sandbox_validator.py`, `/api/v1/wasm/sandbox/validate` | Fuel Metering, 32 MiB Ceiling & Cosign Wasm |
| OpenVEX v0.2.0 Reachability | `app/src/vex_reachability.py`, `openvex-reachability-policy.rego`, `/api/v1/vex/validate` | Justified `not_affected` Admission Gate |
| HSM Quorum & Secret-Zero | `app/src/hsm_quorum_validator.py`, `app/src/secret_zero_auditor.py`, `kyverno-disallow-static-env-secrets.yaml` | FIPS 140-3 Quorum & Ephemeral Projected Tokens |
