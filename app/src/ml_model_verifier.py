"""AI/ML Model Artifact Format and Digest Verifier.

Enforces safe tensor serialization and constant-time SHA-256 weight integrity.
"""

import hmac
from typing import Any, Dict, Set

ALLOWED_EXTENSIONS: Set[str] = {".safetensors", ".onnx"}
BLOCKED_EXTENSIONS: Set[str] = {".pkl", ".pickle", ".pt", ".pth", ".ckpt"}


class MLModelVerifier:
    """Validates ML model file formats and cryptographic weight digests."""

    @classmethod
    def verify_model(
        cls,
        filename: str,
        expected_sha256: str,
        actual_sha256: str,
    ) -> Dict[str, Any]:
        lower_name = filename.strip().lower()
        for bad_ext in BLOCKED_EXTENSIONS:
            if lower_name.endswith(bad_ext):
                return {
                    "verified": False,
                    "format_safe": False,
                    "digest_match": False,
                    "reason": f"Prohibited unsafe serialization format: {bad_ext}",
                }

        format_safe = any(lower_name.endswith(ext) for ext in ALLOWED_EXTENSIONS)
        if not format_safe:
            return {
                "verified": False,
                "format_safe": False,
                "digest_match": False,
                "reason": "Model file must use approved .safetensors or .onnx format",
            }

        digest_ok = (
            len(expected_sha256) == 64
            and hmac.compare_digest(expected_sha256.lower(), actual_sha256.lower())
        )
        return {
            "verified": format_safe and digest_ok,
            "format_safe": format_safe,
            "digest_match": digest_ok,
            "filename": filename,
        }


ml_model_verifier = MLModelVerifier()
