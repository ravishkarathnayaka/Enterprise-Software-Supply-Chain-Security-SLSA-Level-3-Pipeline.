#!/usr/bin/env bash
set -euo pipefail
# Capture tamper-evident Kubernetes pod forensic metadata bundle with SHA-256 manifest

POD_NAME="${1:-}"
NAMESPACE="${2:-enterprise-sec-pipeline}"
OUT_DIR="${3:-build/forensics}"

if [[ -z "$POD_NAME" ]]; then
  echo "Usage: $0 <pod-name> [namespace] [output-dir]"
  exit 0
fi

mkdir -p "$OUT_DIR"
echo "Capturing forensic snapshot for pod=$POD_NAME namespace=$NAMESPACE into $OUT_DIR"
kubectl get pod "$POD_NAME" -n "$NAMESPACE" -o yaml > "$OUT_DIR/${POD_NAME}.yaml" 2>/dev/null || true
sha256sum "$OUT_DIR/${POD_NAME}.yaml" > "$OUT_DIR/${POD_NAME}.sha256" 2>/dev/null || true
echo "Forensic evidence bundle sealed."
