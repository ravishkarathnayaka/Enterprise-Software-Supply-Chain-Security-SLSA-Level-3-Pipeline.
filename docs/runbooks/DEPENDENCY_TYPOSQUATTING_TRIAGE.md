# Incident Runbook: Dependency Typosquatting & Package Confusion Triage

## Detection Signals
- Automated package similarity check flags a newly introduced dependency within Levenshtein distance <= 2 of a Tier 1 package.
- Private artifact mirror detects unexpected resolution of an internal package namespace from public PyPI.

## Remediation Actions
1. Halt PR merge pipeline and lock dependency manifests.
2. Inspect package wheel metadata, `setup.py` install hooks, and maintainer signing keys.
3. Pin exact package hashes (`--require-hashes`) and configure explicit internal index priority.
4. Rotate any CI tokens potentially exposed during malicious wheel evaluation.
