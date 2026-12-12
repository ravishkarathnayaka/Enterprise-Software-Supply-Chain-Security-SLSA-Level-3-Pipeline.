# Service Mesh STRICT mTLS & East-West Authorization Architecture

## Zero Trust Transport Invariants
All pod-to-pod traffic within `enterprise-sec-pipeline` is encrypted with mutually authenticated TLS 1.3 via Envoy/Ambient mesh proxies bound to SPIFFE SVIDs.

```mermaid
flowchart LR
    A["Ingress Gateway (TLS 1.3)"] -->|mTLS SVID| B["enterprise-secure-app"]
    B -->|mTLS SVID| C["Attestation Verifier"]
    B -->|Deny by Default| D["Unauthorized Peer"]
```

## Policy Baseline
- **PeerAuthentication**: `mode: STRICT` namespace-wide; plaintext fallback is rejected at the sidecar/ztunnel layer.
- **AuthorizationPolicy**: Explicit principal-to-method allowlists referencing `cluster.local/ns/enterprise-sec-pipeline/sa/*`.
- **Certificate Rotation**: Automated 1-hour SVID rotation with zero dropped connections.
