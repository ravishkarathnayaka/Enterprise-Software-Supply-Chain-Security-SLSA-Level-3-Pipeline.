# SLSA Source Track Level 3 Verification & Continuity Requirements

## Source Integrity Controls
- **Immutable History**: Force pushes and branch deletions disabled on `main` via GitHub branch protection rules.
- **Two-Party Review**: Every production change requires independent pull request verification and passing automated CI gates.
- **Cryptographic Identity**: All commits authored with verified identities and tracked via immutable git commit SHAs in SLSA build provenance.
- **Retention**: Complete source audit history retained for minimum 7 years alongside release attestations.
