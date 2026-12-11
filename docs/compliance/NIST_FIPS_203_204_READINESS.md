# NIST FIPS 203 (ML-KEM) & FIPS 204 (ML-DSA) Cryptographic Readiness Assessment

## Regulatory Mandate
Aligns enterprise supply chain cryptographic primitives with CNSA 2.0 and NIST PQC standardization timelines.

## Inventory & Crypto-Agility Matrix
- **Code Signing Keys**: Tracked in automated Cryptographic Bill of Materials (CBOM).
- **TLS Ingress Certificates**: Hybrid key exchange support staged on Envoy / NGINX ingress controllers.
- **Artifact Signatures**: Dual-signature DSSE envelopes carrying both ECDSA P-256 and ML-DSA-65 payloads during transition.
