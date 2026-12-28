# OpenVEX v0.2.0 Machine-Readable Exploitability Compliance Matrix

## Required Statement Fields
| OpenVEX Field | Validation Rule | Pipeline Source |
| :--- | :--- | :--- |
| `@context` | `https://openvex.dev/ns/v0.2.0` | Automated VEX Emitter |
| `status` | `not_affected`, `affected`, `fixed`, `under_investigation` | Reachability Analyzer |
| `justification` | Mandatory when `status == not_affected` | Static Call-Graph Proof |
| `products[].@id` | Immutable PURL or OCI `@sha256:` digest | CycloneDX SBOM Catalog |
