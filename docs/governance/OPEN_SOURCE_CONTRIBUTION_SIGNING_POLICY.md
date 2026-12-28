# Maintainer Commit Identity & Hardware Key Signing Governance Policy

## Policy Scope
Applies to all engineers, automated release bots, and security auditors committing code or policy changes to protected supply chain repositories.

## Requirements
1. **Verified Commit Attribution**: Commits must carry verified author emails and cryptographic GPG or SSH signatures.
2. **Hardware Token Backing**: Maintainer signing keys should reside on FIDO2 / YubiKey hardware modules with touch enforcement.
3. **Pull Request Exclusivity**: All commits land on `main` exclusively via CI-verified pull requests preserving linear history.
