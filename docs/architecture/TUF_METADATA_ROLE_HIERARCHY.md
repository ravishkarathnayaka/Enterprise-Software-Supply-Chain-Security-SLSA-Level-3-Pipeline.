# The Update Framework (TUF) Role Separation & Metadata Hierarchy

## Architectural Overview
Prevents freeze, rollback, mix-and-match, and arbitrary software installation attacks against artifact signing trust roots by separating responsibilities across four distinct cryptographic TUF roles.

```mermaid
flowchart TD
    R["Root Role (Offline HSM 3-of-5)"] --> T["Targets Role (Release Signing)"]
    R --> S["Snapshot Role (Consistency Lock)"]
    R --> TS["Timestamp Role (Freshness 24h TTL)"]
    TS --> S
    S --> T
```

## Security Guarantees
- **Rollback Protection**: Monotonically increasing version numbers enforced in `timestamp.json`, `snapshot.json`, and `targets.json`.
- **Freeze Attack Mitigation**: Short-lived `timestamp.json` expiration forces clients to reject stale metadata replays.
- **Compromise Resilience**: Compromising online Timestamp/Snapshot keys cannot forge Targets or Root trust anchors.
