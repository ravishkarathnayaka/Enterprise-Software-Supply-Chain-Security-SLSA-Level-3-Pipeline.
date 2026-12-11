# Threat Model: Harvest-Now-Decrypt-Later (HNDL) Against Supply Chain Telemetry

## Attack Scenario
Nation-state adversaries capture encrypted east-west cluster traffic, archived audit logs, and KMS key exchange sessions today to decrypt them once cryptographically relevant quantum computers (CRQC) emerge.

## Defense Strategy
- Prioritize ML-KEM-768 hybrid TLS key exchange for all telemetry pipelines carrying long-lived compliance audit data.
- Enforce forward secrecy with short-lived ephemeral SPIFFE SVIDs (1-hour TTL).
- Inventory all asymmetric algorithms continuously via CycloneDX CBOM scanning.
