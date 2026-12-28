# FIPS 140-3 Approved Cryptographic Module Compliance Baseline

## Scope
Establishes mandatory validated cryptographic library configurations for container runtimes, TLS termination proxies, and Python microservice dependencies.

## Enforcement Controls
- **OpenSSL FIPS Provider**: Enabled in base runtime images with non-approved algorithms disabled at initialization.
- **Key Management**: Root and intermediate signing keys stored strictly in FIPS 140-3 validated Cloud KMS / HSM boundaries.
- **Continuous Audit**: CBOM scanner verifies zero unapproved ciphers or hashes on every release candidate.
