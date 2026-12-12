# Threat Model: Service Mesh Sidecar Bypass & UID 1337 Spoofing

## Attack Vector
A compromised application container attempts to bypass iptables redirection by running as the Envoy proxy UID (1337) or manipulating `NET_ADMIN` capabilities.

## Controls Enforced
1. **Capability Stripping**: Kyverno drops `ALL` Linux capabilities (`NET_ADMIN`, `NET_RAW` forbidden).
2. **Reserved UID Blocking**: Admission policy prohibits application containers from running with UID 1337 or UID 0.
3. **Cilium eBPF Datapath**: Socket-level eBPF redirection eliminates reliance on fragile in-pod iptables rules.
