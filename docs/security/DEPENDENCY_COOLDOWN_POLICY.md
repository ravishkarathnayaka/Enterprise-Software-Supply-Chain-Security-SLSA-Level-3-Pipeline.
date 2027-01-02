# Package Release Cool-Down & Malicious Update Quarantine Standard

## Policy Rules
- **Standard Feature/Patch Releases**: Minimum 72-hour cool-down period after public registry publication before ingestion into enterprise lockfiles.
- **Emergency Security Patches**: Exempt from cool-down only when accompanied by verified CVE advisory, maintainer GPG signature, and dual-reviewer diff inspection.
- **Freshly Created Packages**: Packages younger than 30 days require formal Architecture Security Board approval.
