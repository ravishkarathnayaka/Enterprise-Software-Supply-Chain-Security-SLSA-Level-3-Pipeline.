# FIPS 140-3 Level 3 HSM Root Key Ceremony & Quorum Governance

## Cryptographic Root of Trust
Private offline root keys anchoring TUF metadata, Sigstore private trust bundles, and enterprise SPIRE trust domains are generated strictly inside FIPS 140-3 Level 3 Hardware Security Modules.

## Quorum Requirements
- **M-of-N Split Knowledge**: Minimum 3-of-5 cryptographic custodian smartcards required to activate signing operations.
- **Air-Gapped Generation**: Ceremony executes on verified live-boot read-only media with zero wireless or Ethernet hardware attached.
- **Tamper-Evident Transcript**: Complete ceremony log and public key SHA-256 fingerprints are archived in WORM compliance storage.
