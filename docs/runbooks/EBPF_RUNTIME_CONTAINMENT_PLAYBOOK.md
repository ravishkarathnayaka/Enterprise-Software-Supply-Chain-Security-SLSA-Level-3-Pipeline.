# Incident Runbook: eBPF Runtime Execution Anomaly & Automated Containment

## Alert Trigger
Tetragon or Falco eBPF sensor detects execution of an unattested binary or unauthorized kernel module probe inside `enterprise-sec-pipeline`.

## Automated & Operator Response
1. **Immediate Kernel Enforcement**: eBPF LSM enforces `SIGKILL` on the offending process tree.
2. **Network Isolation**: Apply `quarantine=true` pod label to trigger Calico GlobalNetworkPolicy egress deny.
3. **Forensic Preservation**: Capture pod filesystem diff, `/proc` metadata, and active socket descriptors prior to eviction.
4. **Root Cause Reconciliation**: Verify running container digest against Rekor signed provenance log.
