# Operational Runbook: Automated Kubernetes Pod Forensic Evidence Capture

## Purpose
Standardizes tamper-evident forensic evidence preservation before evicting a compromised container workload.

## Evidence Bundle Contents
1. Pod manifest YAML, live status, and recent Kubernetes events.
2. Container image digest, attached OCI attestations, and Falco/Tetragon alert payload.
3. SHA-256 checksum manifest signing all collected evidence artifacts into an immutable WORM archive.
