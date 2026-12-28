# Operational Runbook: HSM Quorum Custodian Smartcard Loss & Key Recovery

## Trigger Scenario
One of the N cryptographic custodians loses a hardware smartcard or departs the organization.

## Execution Steps
1. Convene M-of-N remaining custodians in physical secure facility under dual-camera audit logging.
2. Revoke compromised custodian share identifier in HSM administration log.
3. Re-split encrypted backup shares onto newly initialized FIPS 140-3 smartcards.
4. Validate test signature against non-production artifact and update WORM ceremony transcript.
