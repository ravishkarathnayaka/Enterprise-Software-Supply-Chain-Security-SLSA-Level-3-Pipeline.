# Operational Runbook: Superseding Inaccurate OpenVEX Not-Affected Statements

## Trigger Condition
Security research reveals a previously classified `not_affected` CVE is reachable through a newly discovered indirect code path.

## Corrective Actions
1. Immediately publish a superseding signed OpenVEX statement setting `status: affected` with incremented document version.
2. Attach the updated VEX referrer to affected OCI image digests.
3. Trigger emergency dependency patch PR and rebuild release candidate via hermetic pipeline.
4. Enforce rolling deployment and verify old digests are evicted cluster-wide.
