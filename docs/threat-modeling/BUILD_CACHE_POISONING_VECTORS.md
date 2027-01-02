# Threat Model: Shared CI/CD Build Cache Poisoning Across Pull Requests

## Attack Vector
An untrusted pull request writes malicious compiled bytecode or poisoned wheel artifacts into a shared CI build cache later consumed by a protected `main` release workflow.

## Countermeasures
- **Strict Cache Scope Isolation**: Feature branch PRs have read-only access to `main` caches and cannot write to release cache namespaces.
- **Content-Addressable Integrity**: Release builds verify cryptographic hashes of cached inputs or execute cold hermetic builds with cache disabled.
