# Operational Runbook: Admission Policy Mutation Test Regression Triage

## Trigger Condition
Automated policy mutation suite reports kill-rate < 100% (a mutated insecure pod manifest unexpectedly passed admission evaluation).

## Remediation Steps
1. Identify the surviving mutant manifest and the Kyverno/OPA rule expected to reject it.
2. Inspect policy match/exclude filters and field wildcards for unintended bypass gaps.
3. Patch policy rule, add explicit regression fixture to test corpus, and re-run mutation suite until kill-rate returns to 100%.
