# Continuous Admission Policy Mutation Testing & Negative Verification Framework

## Motivation
Static YAML linting confirms policy syntax but cannot prove that Kyverno and OPA rules actively reject real adversary payloads. Mutation testing systematically injects policy-violating pod manifests to measure detection kill-rates.

## Mutation Catalog
- Privileged container escalation (`privileged: true`)
- Unsigned or mutable `:latest` image reference
- Reserved mesh proxy UID `1337` spoofing
- Missing `readOnlyRootFilesystem` or non-empty Linux capability `add` list
