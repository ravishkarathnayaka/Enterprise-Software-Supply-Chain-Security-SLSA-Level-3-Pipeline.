"""Unit tests for MerkleProofVerifier."""

from src.merkle_verifier import MerkleProofVerifier


def test_merkle_inclusion_valid():
    leaf_a = MerkleProofVerifier.hash_leaf(b"provenance-entry-1")
    leaf_b = MerkleProofVerifier.hash_leaf(b"provenance-entry-2")
    root = MerkleProofVerifier.hash_nodes(leaf_a, leaf_b)
    res = MerkleProofVerifier.verify_inclusion(
        leaf_hash=leaf_a,
        audit_path=[{"hash": leaf_b, "position": "right"}],
        expected_root=root,
    )
    assert res["verified"] is True
    assert res["depth"] == 1


def test_merkle_inclusion_tampered_root():
    leaf_a = MerkleProofVerifier.hash_leaf(b"entry")
    res = MerkleProofVerifier.verify_inclusion(
        leaf_hash=leaf_a,
        audit_path=[],
        expected_root="0" * 64,
    )
    assert res["verified"] is False
