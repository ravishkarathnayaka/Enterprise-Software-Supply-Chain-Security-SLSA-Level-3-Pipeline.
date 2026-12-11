# AI/ML Model Artifact & Automated Dependency Provenance Policy

## Scope
Governs integrity verification for serialized model weights, tokenization assets, and AI-assisted code patches entering the supply chain.

## Mandatory Controls
1. **Safe Serialization Formats**: Strictly require `safetensors` over arbitrary `pickle` model checkpoints.
2. **Model Bill of Materials (MBOM)**: Track training dataset lineage, model SHA-256 hashes, and evaluation benchmark attestations.
3. **Mandatory Human + SAST Gate**: All automated dependency update PRs and generated patches must pass Semgrep, Trivy, Gitleaks, and signed maintainer review.
