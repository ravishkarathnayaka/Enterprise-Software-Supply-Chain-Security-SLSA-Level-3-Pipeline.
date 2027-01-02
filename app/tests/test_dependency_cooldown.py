"""Unit tests for DependencyCooldownGate."""

from src.dependency_cooldown import DependencyCooldownGate


def test_cooldown_blocks_fresh_release():
    res = DependencyCooldownGate.evaluate_package("newpkg", hours_since_publish=12)
    assert res["allowed"] is False


def test_cooldown_allows_dual_reviewed_security_patch():
    res = DependencyCooldownGate.evaluate_package(
        "openssl-py",
        hours_since_publish=2,
        is_security_patch=True,
        dual_reviewed=True,
    )
    assert res["allowed"] is True
