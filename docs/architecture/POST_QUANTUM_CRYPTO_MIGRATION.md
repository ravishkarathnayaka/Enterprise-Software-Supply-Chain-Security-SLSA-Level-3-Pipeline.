# Post-Quantum Cryptography (PQC) Migration Blueprint for Supply Chain Signing

## Cryptographic Transition Goals
To mitigate Harvest-Now-Decrypt-Later (HNDL) and future quantum signature forgery risks against long-lived container provenance records, this blueprint establishes the phased transition from classical ECDSA P-256 to NIST FIPS 203/204/205 primitives.

| Function | Current Classical Standard | Target NIST PQC Standard | Transition Mode |
| :--- | :--- | :--- | :--- |
| Artifact Signing | ECDSA P-256 / Ed25519 | ML-DSA-65 (FIPS 204) | Hybrid Composite |
| Stateless Hash Signatures | N/A | SLH-DSA-SHA2-128s (FIPS 205) | Root CA Anchors |
| Key Encapsulation (mTLS) | ECDHE X25519 | ML-KEM-768 (FIPS 203) | Hybrid X25519MLKEM768 |
| Digest Integrity | SHA-256 | SHA-384 / SHA3-256 | Immediate Enforcement |
