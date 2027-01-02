# Graph for Understanding Artifact Composition (GUAC) Lineage Architecture

## Overview
Aggregates CycloneDX SBOMs, CBOMs, ML-BOMs, SLSA v1.1 provenance predicates, OpenVEX statements, and OpenSSF Scorecards into a unified queryable supply chain knowledge graph.

```mermaid
flowchart LR
    A["CycloneDX SBOM / CBOM"] --> G["GUAC Knowledge Graph"]
    B["SLSA v1.1 Provenance"] --> G
    C["OpenVEX v0.2.0"] --> G
    D["OSV / EPSS Feeds"] --> G
    G --> E["Instant Blast-Radius Query API"]
```

## Operational Value
- Answers "which production pods transitively depend on CVE-X?" in under 100ms.
- Links source commits to deployed container digests across multi-cluster estates.
