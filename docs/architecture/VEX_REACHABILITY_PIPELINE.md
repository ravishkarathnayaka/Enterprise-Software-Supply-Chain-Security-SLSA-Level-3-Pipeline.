# Automated Call-Graph Reachability & OpenVEX Attestation Pipeline

## Purpose
Eliminates alert fatigue by pairing static dependency vulnerability findings with call-graph reachability analysis, publishing cryptographically signed OpenVEX `not_affected` statements only when code-level proof exists.

## Pipeline Stages
1. **SBOM Ingestion**: Parse exact dependency tree from CycloneDX 1.6 manifest.
2. **Reachability Graph**: Trace entrypoint symbols to vulnerable function signatures.
3. **OpenVEX Signing**: Emit `vulnerable_code_not_in_execute_path` justification only for unreachable symbols, signed via Cosign.
4. **Admission Correlation**: Admission controllers evaluate Trivy reports jointly with signed OpenVEX referrers.
