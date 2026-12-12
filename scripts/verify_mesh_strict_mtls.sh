#!/usr/bin/env bash
set -euo pipefail
# Verify Istio PeerAuthentication manifest enforces STRICT mTLS mode

MANIFEST="${1:-kubernetes/manifests/istio-peer-authentication-strict.yaml}"
if [[ ! -f "$MANIFEST" ]]; then
  echo "Manifest not found: $MANIFEST"
  exit 1
fi

if grep -q "mode: STRICT" "$MANIFEST"; then
  echo "VERIFIED: Service Mesh PeerAuthentication enforces STRICT mTLS."
  exit 0
else
  echo "FAILURE: PeerAuthentication does not enforce STRICT mTLS."
  exit 1
fi
