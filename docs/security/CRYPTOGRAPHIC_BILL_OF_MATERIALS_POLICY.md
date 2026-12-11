# Enterprise Cryptographic Bill of Materials (CBOM) Governance Policy

## Policy Mandate
Every deployable microservice release must publish a signed CBOM cataloging all active cryptographic algorithms, hash functions, and cipher modes.

## Prohibited Primitives (Immediate CI Failure)
- Hash algorithms: MD5, SHA-1 (for security/signing contexts)
- Symmetric ciphers: DES, 3DES, RC4, AES-ECB
- Asymmetric key lengths: RSA < 2048-bit, ECDSA < 256-bit
- TLS protocols: SSLv3, TLS 1.0, TLS 1.1
