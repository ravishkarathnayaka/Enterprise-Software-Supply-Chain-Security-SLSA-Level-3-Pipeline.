# Threat Model: Metadata Rollback, Freeze & Mix-and-Match Repository Attacks

## Adversary Capabilities
A network MITM or compromised mirror serves older validly signed metadata containing known vulnerable package hashes (rollback) or suppresses security updates indefinitely (freeze).

## Mitigations
- **Rollback**: Clients persist last-seen version numbers and reject any metadata with `version < last_seen_version`.
- **Freeze**: Clients reject `timestamp.json` whose UTC `expires` timestamp is in the past.
- **Mix-and-Match**: `snapshot.json` cryptographically binds consistent versions of all `targets` files atomically.
