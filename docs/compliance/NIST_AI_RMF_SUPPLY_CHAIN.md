# NIST AI Risk Management Framework (AI RMF 1.0) Supply Chain Mapping

## Mapped Core Functions
| AI RMF Function | Control Focus | Pipeline Enforcement |
| :--- | :--- | :--- |
| GOVERN 1.7 | Third-party AI component accountability | Mandatory CycloneDX ML-BOM + License Gate |
| MAP 3.4 | Model artifact provenance & integrity | Cosign Model Signatures & Rekor Log |
| MEASURE 2.7 | Model security & serialization scanning | Semgrep Pickle Block + SafeTensors Validator |
| MANAGE 4.1 | Continuous post-deployment drift monitoring | Runtime Digest Drift & Falco eBPF Alerts |
