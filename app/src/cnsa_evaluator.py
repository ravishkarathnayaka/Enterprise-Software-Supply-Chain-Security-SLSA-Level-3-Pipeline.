"""NSA CNSA 2.0 Cryptographic Suite Conformance Evaluator.

Validates active cipher, signature, key-exchange, and hash algorithms against CNSA 2.0.
"""

from typing import Any, Dict, List

CNSA_2_0_REQUIREMENTS: Dict[str, set] = {
    "symmetric": {"AES-256-GCM"},
    "hash": {"SHA-384", "SHA-512", "SHA3-384"},
    "signature": {"ML-DSA-87", "SLH-DSA-SHA2-256s", "LMS", "XMSS"},
    "kem": {"ML-KEM-1024", "X25519MLKEM1024"},
}


class CNSA2Evaluator:
    """Evaluates declared cryptographic suite against NSA CNSA 2.0 mandates."""

    @classmethod
    def evaluate_suite(cls, suite: Dict[str, str]) -> Dict[str, Any]:
        non_compliant: List[str] = []
        for category, approved_set in CNSA_2_0_REQUIREMENTS.items():
            chosen = suite.get(category, "")
            if chosen not in approved_set:
                non_compliant.append(f"{category}: '{chosen or 'MISSING'}'")
        return {
            "cnsa_2_0_compliant": len(non_compliant) == 0,
            "non_compliant_count": len(non_compliant),
            "non_compliant_categories": non_compliant,
        }


cnsa_evaluator = CNSA2Evaluator()
