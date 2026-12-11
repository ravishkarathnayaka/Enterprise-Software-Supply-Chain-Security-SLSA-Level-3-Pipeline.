"""Post-Quantum Cryptography (PQC) Readiness Evaluator.

Evaluates cryptographic algorithms against NIST FIPS 203/204/205 standards.
"""

from typing import Any, Dict, List, Set

PQC_APPROVED: Set[str] = {
    "ML-KEM-768",
    "ML-KEM-1024",
    "ML-DSA-65",
    "ML-DSA-87",
    "SLH-DSA-SHA2-128s",
    "X25519MLKEM768",
    "AES-256-GCM",
    "SHA-384",
    "SHA3-256",
}

DEPRECATED_ALGORITHMS: Set[str] = {
    "MD5",
    "SHA-1",
    "DES",
    "3DES",
    "RC4",
    "RSA-1024",
}


class PQCReadinessEvaluator:
    """Assesses quantum-resistance posture for declared algorithms."""

    @classmethod
    def assess_algorithms(cls, algorithms: List[str]) -> Dict[str, Any]:
        quantum_safe = [a for a in algorithms if a in PQC_APPROVED]
        deprecated = [a for a in algorithms if a in DEPRECATED_ALGORITHMS]
        transitional = [
            a
            for a in algorithms
            if a not in PQC_APPROVED and a not in DEPRECATED_ALGORITHMS
        ]
        total = len(algorithms)
        readiness_pct = (
            round((len(quantum_safe) / total) * 100.0, 2) if total > 0 else 0.0
        )
        return {
            "total_evaluated": total,
            "quantum_safe_count": len(quantum_safe),
            "deprecated_count": len(deprecated),
            "transitional_count": len(transitional),
            "deprecated_algorithms": deprecated,
            "pqc_readiness_percent": readiness_pct,
            "compliant": len(deprecated) == 0,
        }


pqc_evaluator = PQCReadinessEvaluator()
