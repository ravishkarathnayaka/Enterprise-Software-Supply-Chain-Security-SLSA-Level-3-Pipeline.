"""Unit tests for PQCReadinessEvaluator."""

from src.pqc_evaluator import PQCReadinessEvaluator


def test_pqc_all_quantum_safe():
    res = PQCReadinessEvaluator.assess_algorithms(
        ["ML-KEM-768", "ML-DSA-65", "AES-256-GCM", "SHA-384"]
    )
    assert res["compliant"] is True
    assert res["pqc_readiness_percent"] == 100.0
    assert res["deprecated_count"] == 0


def test_pqc_flags_deprecated():
    res = PQCReadinessEvaluator.assess_algorithms(["MD5", "ML-DSA-65"])
    assert res["compliant"] is False
    assert "MD5" in res["deprecated_algorithms"]
    assert res["pqc_readiness_percent"] == 50.0
