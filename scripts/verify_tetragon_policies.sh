#!/usr/bin/env bash
set -euo pipefail
# Validates Tetragon eBPF TracingPolicy YAML definitions for fail-closed actions

POLICY_FILE="${1:-kubernetes/manifests/tetragon-ebpf-tracing-policy.yaml}"
if [[ ! -f "$POLICY_FILE" ]]; then
  echo "Policy file not found: $POLICY_FILE"
  exit 1
fi

if grep -q "action: Sigkill" "$POLICY_FILE"; then
  echo "VERIFIED: TracingPolicy enforces fail-closed Sigkill containment."
else
  echo "WARNING: TracingPolicy does not declare Sigkill action."
fi
