# Third-Party Base Image & Upstream Container Ingestion Policy

## Zero Direct Pull Mandate
Production Kubernetes clusters must never pull container images directly from public registries (`docker.io`, `quay.io`). All upstream dependencies pass through a curated golden ingestion pipeline.

## Ingestion Gate Requirements
1. Trivy scan reports 0 Critical / 0 High unpatched CVEs.
2. Complete CycloneDX SBOM and license check pass allowlist validation.
3. Image is re-signed with enterprise Cosign identity and mirrored by immutable digest into the private registry.
