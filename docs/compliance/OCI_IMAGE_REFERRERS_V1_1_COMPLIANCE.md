# OCI Distribution Spec v1.1 Referrers API Compliance Specification

## Overview
Standardizes attachment of security metadata (SLSA provenance, CycloneDX SBOM, CBOM, VEX, and Cosign signatures) directly to container digests using the OCI `subject` field.

## Artifact Type Registry
- `application/vnd.in-toto+json`: SLSA v1.0 Provenance Predicates
- `application/vnd.cyclonedx+json`: Software, Cryptographic, and ML Bills of Materials
- `application/vnd.openvex+json`: Vulnerability Exploitability eXchange Statements
- `application/vnd.dev.sigstore.bundle+json;version=0.3`: Sigstore Verification Bundles
