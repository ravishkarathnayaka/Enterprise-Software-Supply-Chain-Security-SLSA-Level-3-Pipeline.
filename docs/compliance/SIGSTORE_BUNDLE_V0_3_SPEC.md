# Sigstore Bundle v0.3 Self-Contained Offline Verification Standard

## Bundle MediaType
`application/vnd.dev.sigstore.bundle+json;version=0.3`

## Required Verification Material
- Single X.509 Fulcio signing leaf certificate (short-lived OIDC identity).
- Transparency log entry with RFC 6962 Merkle inclusion proof and signed checkpoint.
- RFC 3161 signed timestamp or integrated Rekor timestamp proving signature validity within certificate lifetime.
- DSSE envelope wrapping the in-toto SLSA provenance, SBOM, CBOM, or OpenVEX predicate.
