# Independent Binary Transparency & Multi-Builder Reproducible Diffing

## Zero Single-Builder Trust
Before promoting a release artifact to production, two independent hermetic builders running on distinct hardware architectures and toolchains compile the identical git SHA and submit independent build attestations.

## Promotion Gate
- **Exact Digest Convergence**: Both independent builders must produce byte-identical SHA-256 digests.
- **Automated Diffoscope Triage**: Any digest discrepancy halts promotion and archives deterministic binary diffs for security engineering review.
