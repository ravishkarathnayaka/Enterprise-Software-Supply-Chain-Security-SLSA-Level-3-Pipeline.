# Operational Runbook: Rapid Zero-Day Blast-Radius Impact Analysis via GUAC

## Scenario
A critical zero-day vulnerability (CVSS >= 9.0) is disclosed in a widely used transitive library.

## Rapid Response Workflow
1. Query `/api/v1/graph/blast-radius` with affected package PURL and version range.
2. Enumerate every impacted OCI container digest and live Kubernetes Deployment within 60 seconds.
3. Cross-check active OpenVEX reachability statements to prioritize immediately exploitable services.
4. Push emergency CVE denylist update and trigger automated hermetic patch builds.
