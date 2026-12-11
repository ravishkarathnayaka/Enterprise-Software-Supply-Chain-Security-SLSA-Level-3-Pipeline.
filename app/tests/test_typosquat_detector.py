"""Unit tests for TyposquatDetector."""

from src.typosquat_detector import TyposquatDetector


def test_typosquat_detects_lookalike():
    res = TyposquatDetector.check_dependencies(["fastapi", "reqeusts", "pydantlc"])
    assert res["safe"] is False
    assert res["suspicious_count"] == 2


def test_typosquat_allows_legitimate():
    res = TyposquatDetector.check_dependencies(["fastapi", "pydantic", "uvicorn"])
    assert res["safe"] is True
    assert res["suspicious_count"] == 0
