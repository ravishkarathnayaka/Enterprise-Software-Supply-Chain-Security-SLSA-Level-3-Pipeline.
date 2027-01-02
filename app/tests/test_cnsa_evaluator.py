"""Unit tests for CNSA2Evaluator."""

from src.cnsa_evaluator import CNSA2Evaluator


def test_cnsa_2_0_compliant_suite():
    suite = {
        "symmetric": "AES-256-GCM",
        "hash": "SHA-384",
        "signature": "ML-DSA-87",
        "kem": "ML-KEM-1024",
    }
    res = CNSA2Evaluator.evaluate_suite(suite)
    assert res["cnsa_2_0_compliant"] is True
    assert res["non_compliant_count"] == 0


def test_cnsa_2_0_rejects_classical_only():
    suite = {"symmetric": "AES-128-CBC", "hash": "SHA-256"}
    res = CNSA2Evaluator.evaluate_suite(suite)
    assert res["cnsa_2_0_compliant"] is False
    assert res["non_compliant_count"] == 4
