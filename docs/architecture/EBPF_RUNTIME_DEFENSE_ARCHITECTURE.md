# eBPF Kernel-Level Runtime Defense & Continuous Integrity Architecture

## Overview
User-space monitoring agents can be bypassed or blinded by rootkits inside compromised containers. Extended Berkeley Packet Filter (eBPF) hooks inside the Linux kernel enforce non-bypassable runtime integrity directly on syscalls, LSM hooks, and socket operations.

```mermaid
flowchart TD
    A["Container Process Execution"] --> B["eBPF LSM Hook (bprm_check_security)"]
    B --> C{"Binary SHA-256 in SBOM Allowlist?"}
    C -->|Yes| D["Allow Execution + Emit Telemetry"]
    C -->|No| E["SIGKILL + Quarantine Pod Label"]
```

## Core Enforcements
- **Execution Integrity**: Block execution of binaries dropped into `/tmp` or writable mounts.
- **Credential Theft Prevention**: Intercept `ptrace` and `/proc/*/mem` reads across process namespaces.
- **Network Socket Policy**: Bind Cilium eBPF socket filters directly to SPIFFE workload identities.
