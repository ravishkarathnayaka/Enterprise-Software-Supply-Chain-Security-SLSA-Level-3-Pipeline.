# SOC 2 Trust Services Criteria CC8.1: Automated Change Management Evidence

## Automated Control Evidence Map
1. **Authorization**: Protected `main` branch enforces pull request workflows with zero unreviewed direct pushes.
2. **Testing & Security Gating**: Synchronous CI execution of Pytest, Semgrep SAST, Trivy SCA, and Gitleaks secret scanning prior to merge.
3. **Traceable Deployment**: Rebase-preserved linear commit history paired with signed GitOps reconciliation logs.
