# CNCF Software Supply Chain Best Practices v2 Alignment Matrix

## Lifecycle Verification Coverage
1. **Securing Source Code**: Branch protection, mandatory PR reviews, Gitleaks pre-merge scanning, and signed commits.
2. **Securing Materials**: Pinned dependency digests, typosquatting screening, and CycloneDX SBOM/CBOM/ML-BOM manifests.
3. **Securing Build Pipelines**: Hermetic build verification, SLSA Level 3+ provenance, and ephemeral runners.
4. **Securing Artifacts & Deployments**: OCI 1.1 referrer signing, Kyverno admission enforcement, and eBPF kernel containment.
