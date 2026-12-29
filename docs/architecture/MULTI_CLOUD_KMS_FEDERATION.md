# Multi-Cloud KMS Asymmetric Signing Federation & Failover Architecture

## Objective
Avoids single-cloud availability risks for release signing and Kubernetes secret decryption by federating asymmetric signing keys across AWS KMS, GCP Cloud KMS, and HashiCorp Vault HSM partitions.

## Federation Controls
- **Non-Exportable Keys**: Private key material never leaves FIPS 140-3 HSM hardware boundaries.
- **Cross-Cloud Verification Bundle**: Kyverno admission policies trust the combined signed public key set from all active regional KMS providers.
- **Automated Health Probing**: Signing pipelines fail over deterministically when primary KMS latency exceeds 500ms.
