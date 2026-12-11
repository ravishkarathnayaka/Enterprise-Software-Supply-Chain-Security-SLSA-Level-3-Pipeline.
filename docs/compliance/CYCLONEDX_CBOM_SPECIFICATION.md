# CycloneDX 1.6 Cryptography Bill of Materials (CBOM) Specification

## Purpose
Extends standard software component inventories with machine-readable catalogs of every cryptographic asset used across application code, TLS endpoints, and container signing keys.

## Tracked Cryptographic Asset Types
- **Algorithms**: Key sizes, modes (GCM, Poly1305), padding schemes, and NIST quantum security levels.
- **Certificates**: Issuer DN, validity windows, signature algorithms, and key usage constraints.
- **Protocols**: TLS versions, cipher suites, and SPIFFE SVID mTLS parameters.
