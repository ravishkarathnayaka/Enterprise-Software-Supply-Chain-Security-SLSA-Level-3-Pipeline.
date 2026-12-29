"""Unit tests for BuildTypeCatalog."""

from src.buildtype_catalog import BuildTypeCatalog


def test_buildtype_approved_l4():
    res = BuildTypeCatalog.resolve_build_type(
        "https://enterprise.supplychain.net/buildtypes/hermetic-microvm/v1"
    )
    assert res["approved"] is True
    assert res["certified_level"] == "SLSA_BUILD_LEVEL_4"


def test_buildtype_untrusted():
    res = BuildTypeCatalog.resolve_build_type("https://rogue.example.com/custom")
    assert res["approved"] is False
    assert res["certified_level"] == "UNTRUSTED"
