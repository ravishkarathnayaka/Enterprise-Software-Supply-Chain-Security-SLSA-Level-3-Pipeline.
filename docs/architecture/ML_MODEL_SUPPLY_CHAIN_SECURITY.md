# AI/ML Model Supply Chain Security & Sigstore Model Signing Specification

## Scope
Extends SLSA Level 3 provenance and Sigstore cryptographic signing to machine learning model weights, tokenizer vocabularies, and inference containers.

## Required Controls
1. **Safe Tensor Serialization**: Prohibit arbitrary Python `pickle` (`.pkl`, `.pt`) model loading in production inference pods; enforce `safetensors` or ONNX with verified schemas.
2. **Sigstore Model Signing**: Sign model directory Merkle manifests via keyless OIDC identity and record digests in Rekor.
3. **Dataset Provenance**: Record training corpus SHA-256 hashes and filtering metadata in CycloneDX ML-BOM entries.
