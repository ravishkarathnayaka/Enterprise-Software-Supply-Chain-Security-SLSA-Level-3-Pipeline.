# Incident Runbook: Transparency Witness Quorum Loss or Checkpoint Stall

## Alert Condition
Fewer than 3 independent witnesses have cosigned the latest transparency log checkpoint within the 15-minute freshness window.

## Response Actions
1. Check individual witness telemetry endpoints to distinguish network partition from split-view refusal.
2. Verify consistency proof manually between last quorum-verified STH and current log head.
3. If consistency holds and outage is transient network failure, promote standby witness node.
4. If consistency fails, trigger P0 Transparency Log Split-View emergency containment immediately.
