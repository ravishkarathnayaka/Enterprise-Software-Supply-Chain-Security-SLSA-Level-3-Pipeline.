# Ephemeral CI/CD Builder VM Attestation & Post-Job Scrubbing Architecture

## Runner Lifecycle Invariants
Every CI build executes on a single-use, microVM-isolated runner (Firecracker / Kata) booted from a signed immutable golden image.

## Security Guarantees
- **Single-Job Isolation**: VM instance is destroyed immediately upon workflow step completion; zero disk or memory persistence across runs.
- **Hardware Attested OIDC**: Runner identity tokens include VM boot measurement claims bound to the workflow SHA.
- **Egress Firewall**: Outbound build network traffic is restricted strictly to allowlisted artifact mirrors.
