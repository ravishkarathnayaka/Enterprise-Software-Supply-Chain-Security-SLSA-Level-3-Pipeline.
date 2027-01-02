# Threat Model: Maintainer Account Takeover & Transitive Dependency Hijack

## Attack Pattern
Adversary compromises a legitimate open-source maintainer's package registry credentials and publishes a trojanized patch release of a deep transitive dependency.

## Layered Mitigations
- **Exact Hash Pinning**: Lockfiles pin SHA-256/SHA-512 hashes of every transitive dependency preventing silent upstream substitution.
- **Release Cool-Down Window**: Automated dependency ingestion enforces a 72-hour quarantine cool-down for non-security patch updates.
- **Behavioral Runtime Containment**: Default-deny egress NetworkPolicies and Falco eBPF sensors block post-install C2 beacons.
