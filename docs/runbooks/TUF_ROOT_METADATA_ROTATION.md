# Operational Runbook: TUF Root Metadata Version Bump & Chained Rotation

## Overview
TUF mandates chained root rotation: version $N+1$ of `root.json` must be signed by both the threshold of keys in version $N$ and the threshold of keys in version $N+1$.

## Execution Procedure
1. Convene M-of-N HSM custodians and generate replacement key pair inside air-gapped enclave.
2. Author `root.v(N+1).json` incrementing version integer and updating `expires` timestamp.
3. Sign `root.v(N+1).json` with both version $N$ and version $N+1$ quorums.
4. Publish updated metadata bundle and verify client update path with `scripts/verify_tuf_metadata.py`.
