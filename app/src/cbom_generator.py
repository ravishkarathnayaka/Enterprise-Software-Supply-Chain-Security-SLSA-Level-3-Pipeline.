"""CycloneDX 1.6 Cryptography Bill of Materials (CBOM) Builder.

Generates machine-readable inventory of active cryptographic assets.
"""

from typing import Any, Dict, List


class CBOMGenerator:
    """Builds CycloneDX 1.6 compliant cryptographic component manifests."""

    @staticmethod
    def generate_service_cbom(service_name: str = "enterprise-supply-chain-api") -> Dict[str, Any]:
        assets: List[Dict[str, Any]] = [
            {
                "type": "cryptographic-asset",
                "name": "SHA-256",
                "cryptoProperties": {
                    "assetType": "algorithm",
                    "algorithmProperties": {
                        "primitive": "hash",
                        "classicalSecurityLevel": 128,
                    },
                },
            },
            {
                "type": "cryptographic-asset",
                "name": "ML-DSA-65",
                "cryptoProperties": {
                    "assetType": "algorithm",
                    "algorithmProperties": {
                        "primitive": "signature",
                        "nistQuantumSecurityLevel": 3,
                    },
                },
            },
            {
                "type": "cryptographic-asset",
                "name": "TLS-1.3",
                "cryptoProperties": {
                    "assetType": "protocol",
                    "protocolProperties": {
                        "type": "tls",
                        "version": "1.3",
                    },
                },
            },
        ]
        return {
            "bomFormat": "CycloneDX",
            "specVersion": "1.6",
            "metadata": {"component": {"name": service_name}},
            "components": assets,
            "asset_count": len(assets),
        }


cbom_generator = CBOMGenerator()
