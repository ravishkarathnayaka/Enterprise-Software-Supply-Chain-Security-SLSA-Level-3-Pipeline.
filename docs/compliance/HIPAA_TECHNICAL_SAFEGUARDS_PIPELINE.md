# HIPAA Security Rule Technical Safeguards in CI/CD & Kubernetes

## Control Mapping (45 CFR § 164.312)
1. **Access Control (§ 164.312(a)(1))**: Least-privilege Kubernetes RBAC, SPIFFE workload identity, and disabled service account token automounting.
2. **Audit Controls (§ 164.312(b))**: Tamper-evident hash-chained application audit logging and immutable Kubernetes Audit Sink forwarding.
3. **Integrity (§ 164.312(c)(1))**: Cosign cryptographic artifact verification and etcd encryption at rest.
4. **Transmission Security (§ 164.312(e)(1))**: Enforced TLS 1.3 Ingress policies and mutual TLS east-west service mesh communication.
