# SLSA v1.1 Approved BuildType URI & Builder Verification Catalog

## Approved BuildTypes
| BuildType URI | Environment | Maximum Certified Level |
| :--- | :--- | :--- |
| `https://slsa-framework.github.io/github-actions-buildtypes/workflow/v1` | Ephemeral GitHub Hosted Runner | SLSA Build Level 3 |
| `https://enterprise.supplychain.net/buildtypes/hermetic-microvm/v1` | Air-Gapped Firecracker MicroVM | SLSA Build Level 4 |
| `https://enterprise.supplychain.net/buildtypes/wasm-component/v1` | Hermetic Wasmtime Compiler | SLSA Build Level 3 |

## Enforcement
Admission controllers reject provenance predicates whose `buildDefinition.buildType` is absent from this signed catalog.
