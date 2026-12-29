"""Unit tests for KMSFederationSelector."""

from src.kms_federation import KMSFederationSelector


def test_kms_failover_selects_secondary():
    providers = [
        {"name": "aws-kms-us", "region": "us-east-1", "priority": 1, "healthy": False, "fips_validated": True, "latency_ms": 40},
        {"name": "gcp-kms-eu", "region": "europe-west1", "priority": 2, "healthy": True, "fips_validated": True, "latency_ms": 85},
    ]
    res = KMSFederationSelector.select_provider(providers)
    assert res["available"] is True
    assert res["selected_provider"] == "gcp-kms-eu"
    assert res["failover_triggered"] is True


def test_kms_none_available():
    providers = [{"name": "non-fips", "priority": 1, "healthy": True, "fips_validated": False, "latency_ms": 10}]
    res = KMSFederationSelector.select_provider(providers)
    assert res["available"] is False
