"""Unit tests for GitOpsReconciliationVerifier."""

from src.gitops_verifier import GitOpsReconciliationVerifier


def test_gitops_sync_approved():
    payload = {
        "commit_signed": True,
        "target_ref": "refs/heads/main",
        "self_heal_enabled": True,
        "commit_sha": "abc1234",
    }
    res = GitOpsReconciliationVerifier.verify_sync(payload)
    assert res["approved"] is True
    assert res["error_count"] == 0


def test_gitops_sync_rejects_unsigned():
    payload = {"commit_signed": False, "target_ref": "dev", "self_heal_enabled": False}
    res = GitOpsReconciliationVerifier.verify_sync(payload)
    assert res["approved"] is False
    assert res["error_count"] == 3
