"""Tamper-Evident Pod Forensic Evidence Bundle Builder.

Generates deterministic SHA-256 sealed forensic metadata snapshots for WORM archiving.
"""

import hashlib
import json
from typing import Any, Dict


class ForensicSnapshotBuilder:
    """Seals Kubernetes incident telemetry into hash-verified forensic records."""

    @staticmethod
    def build_snapshot(
        pod_name: str,
        namespace: str,
        image_digest: str,
        trigger_rule: str,
    ) -> Dict[str, Any]:
        evidence = {
            "pod_name": pod_name,
            "namespace": namespace,
            "image_digest": image_digest,
            "trigger_rule": trigger_rule,
        }
        canonical = json.dumps(evidence, sort_keys=True).encode("utf-8")
        seal_sha256 = hashlib.sha256(canonical).hexdigest()
        return {
            "evidence": evidence,
            "seal_sha256": seal_sha256,
            "worm_ready": True,
        }


forensic_snapshot_builder = ForensicSnapshotBuilder()
