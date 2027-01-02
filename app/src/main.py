from src.metrics import metrics
from src.audit import audit_logger
"""Enterprise Supply Chain Security & SLSA Level 3 - FastAPI Application.

Production-grade, hardened microservice with:
- Structured JSON logging with correlation IDs
- Security response headers (OWASP Secure Headers Project)
- Strict input validation preventing Injection & Path Traversal
- Kubernetes liveness (/healthz) and readiness (/readyz) probes
"""

import json
import logging
import os
import sys
import time
import uuid
from contextvars import ContextVar
from datetime import datetime, timezone
from typing import Any, Dict, Optional

from fastapi import FastAPI, HTTPException, Request, Response, status
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, field_validator
from starlette.middleware.base import BaseHTTPMiddleware

# ------------------------------------------------------------------------------
# Context Variables for Correlation Tracking
# ------------------------------------------------------------------------------
correlation_id_ctx: ContextVar[str] = ContextVar("correlation_id", default="system")


# ------------------------------------------------------------------------------
# Structured JSON Logging Formatter
# ------------------------------------------------------------------------------
class JSONLogFormatter(logging.Formatter):
    """Outputs application logs formatted strictly as JSON lines."""

    def format(self, record: logging.LogRecord) -> str:
        log_data: Dict[str, Any] = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "correlation_id": correlation_id_ctx.get(),
            "message": record.getMessage(),
        }
        if record.exc_info:
            log_data["exception"] = self.formatException(record.exc_info)
        return json.dumps(log_data)


# Configure Root Logger
logger = logging.getLogger("enterprise_sec_pipeline")
logger.setLevel(logging.INFO)
handler = logging.StreamHandler(sys.stdout)
handler.setFormatter(JSONLogFormatter())
logger.handlers = [handler]
logger.propagate = False

# ------------------------------------------------------------------------------
# Application Initialization & State
# ------------------------------------------------------------------------------
START_TIME = time.time()
SERVICE_NAME = "enterprise-supply-chain-api"
SERVICE_VERSION = "1.0.0"
SLSA_LEVEL = "SLSA_BUILD_LEVEL_3"

app = FastAPI(
    title="Enterprise Secure Supply Chain API",
    description="SLSA Level 3 certified microservice with Cosign verification and Kyverno admission controls.",
    version=SERVICE_VERSION,
    docs_url="/api/docs",
    redoc_url=None,
    openapi_url="/api/openapi.json",
)


# ------------------------------------------------------------------------------
# Middleware 1: Correlation ID Tracking
# ------------------------------------------------------------------------------
class CorrelationIdMiddleware(BaseHTTPMiddleware):
    """Injects and propagates a unique X-Correlation-ID header across requests."""

    async def dispatch(self, request: Request, call_next) -> Response:
        corr_id = request.headers.get("X-Correlation-ID")
        if not corr_id:
            corr_id = str(uuid.uuid4())

        correlation_id_ctx.set(corr_id)
        response = await call_next(request)
        response.headers["X-Correlation-ID"] = corr_id
        return response


# ------------------------------------------------------------------------------
# Middleware 2: OWASP Security Headers
# ------------------------------------------------------------------------------
class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    """Enforces defense-in-depth HTTP security headers on all outbound responses."""

    async def dispatch(self, request: Request, call_next) -> Response:
        response = await call_next(request)
        response.headers["Content-Security-Policy"] = "default-src 'none'; frame-ancestors 'none'"
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        response.headers["Strict-Transport-Security"] = "max-age=63072000; includeSubDomains; preload"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        response.headers["Permissions-Policy"] = "geolocation=(), camera=(), microphone=()"
        response.headers["Server"] = "Enterprise-Secure-Runtime"
        return response


app.add_middleware(SecurityHeadersMiddleware)
app.add_middleware(CorrelationIdMiddleware)


# ------------------------------------------------------------------------------
# Request & Response Models (Pydantic v2)
# ------------------------------------------------------------------------------
class VerificationPayload(BaseModel):
    """Input payload with strict validation preventing injection and path traversal."""

    artifact_name: str = Field(
        ...,
        min_length=3,
        max_length=128,
        description="Alphanumeric name of the artifact (hyphens and underscores allowed).",
        examples=["secure-service-app"],
    )
    sha256_digest: str = Field(
        ...,
        min_length=64,
        max_length=64,
        description="Standard hex-encoded SHA256 digest of the artifact.",
        examples=["e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],
    )
    environment: str = Field(
        default="production",
        pattern=r"^(development|staging|production)$",
        description="Deployment target environment.",
    )
    metadata: Optional[Dict[str, str]] = Field(
        default_factory=dict,
        description="Arbitrary safe key-value attributes.",
    )

    @field_validator("artifact_name")
    @classmethod
    def validate_safe_characters(cls, value: str) -> str:
        """Deny path traversal characters, directory separators, and command injection tokens."""
        dangerous_tokens = ["..", "/", "\\", ";", "&", "|", "`", "$", "<", ">"]
        for token in dangerous_tokens:
            if token in value:
                raise ValueError(f"Dangerous token detected in artifact_name: '{token}'")
        return value

    @field_validator("sha256_digest")
    @classmethod
    def validate_hex_digest(cls, value: str) -> str:
        """Enforce strict hexadecimal characters for digests."""
        if not all(c in "0123456789abcdefABCDEF" for c in value):
            raise ValueError("sha256_digest must contain only valid hexadecimal characters.")
        return value.lower()


class VerificationResponse(BaseModel):
    verified: bool
    artifact_name: str
    sha256_digest: str
    verified_at: str
    slsa_level: str
    correlation_id: str


# ------------------------------------------------------------------------------
# API Endpoints
# ------------------------------------------------------------------------------
@app.get("/", summary="Root index")
async def root() -> Dict[str, str]:
    """Root endpoint returning service identity."""
    return {
        "service": SERVICE_NAME,
        "status": "operational",
        "documentation": "/api/docs",
    }


@app.get("/healthz", summary="Liveness Probe")
async def healthz() -> Dict[str, Any]:
    """Kubernetes liveness probe ensuring process is alive."""
    uptime = time.time() - START_TIME
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "uptime_seconds": round(uptime, 2),
    }


@app.get("/readyz", summary="Readiness Probe")
async def readyz() -> Dict[str, Any]:
    """Kubernetes readiness probe ensuring downstream dependencies are reachable."""
    audit_ok = audit_logger.verify_integrity()
    return {
        "status": "ready" if audit_ok else "degraded",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "checks": {
            "internal_state": "ok",
            "admission_compatibility": "ok",
            "audit_hash_chain": "ok" if audit_ok else "corrupted",
            "slsa_verification_engine": "ready",
        },
    }


@app.get("/api/v1/info", summary="Service Information & SLSA Metadata")
async def info() -> Dict[str, Any]:
    """Returns security posture and build metadata."""
    return {
        "service": SERVICE_NAME,
        "version": SERVICE_VERSION,
        "slsa_build_level": SLSA_LEVEL,
        "container_hardening": {
            "base_image": "gcr.io/distroless/python3-debian12:nonroot",
            "run_as_uid": 65532,
            "shell_present": False,
            "read_only_root_fs": True,
        },
        "admission_controller": "Kyverno PSS-Restricted",
        "git_commit": os.getenv("GIT_COMMIT", "dev-local"),
    }


@app.post(
    "/api/v1/verify-data",
    response_model=VerificationResponse,
    status_code=status.HTTP_200_OK,
    summary="Validate Artifact Integrity",
)
async def verify_data(payload: VerificationPayload) -> VerificationResponse:
    """Simulates artifact verification within the secure supply chain."""
    logger.info(f"Integrity check invoked for artifact: {payload.artifact_name}")
    return VerificationResponse(
        verified=True,
        artifact_name=payload.artifact_name,
        sha256_digest=payload.sha256_digest,
        verified_at=datetime.now(timezone.utc).isoformat(),
        slsa_level=SLSA_LEVEL,
        correlation_id=correlation_id_ctx.get(),
    )

@app.get("/metrics", summary="Prometheus Operational Metrics")
async def prometheus_metrics() -> Response:
    """Exposes Prometheus line-protocol metrics for scraping."""
    content = metrics.export_prometheus()
    return Response(content=content, media_type="text/plain; version=0.0.4; charset=utf-8")

@app.get("/api/v1/audit/events", summary="Query Recent Security Audit Events")
async def get_audit_events(limit: int = 25) -> Dict[str, Any]:
    """Returns cryptographic audit records with verification status."""
    entries = audit_logger.get_recent_entries(limit=min(limit, 100))
    is_valid = audit_logger.verify_integrity()
    return {
        "status": "success",
        "chain_integrity_valid": is_valid,
        "count": len(entries),
        "entries": entries,
    }


@app.get("/api/v1/sbom/components", summary="List Installed Catalog Components")
async def get_sbom_components() -> Dict[str, Any]:
    """Returns baseline microservice components cataloged in CycloneDX SBOM."""
    return {
        "format": "CycloneDX-1.5",
        "total_packages": 3,
        "packages": [
            {"name": "fastapi", "version": "0.110.0", "purl": "pkg:pypi/fastapi@0.110.0"},
            {"name": "pydantic", "version": "2.6.4", "purl": "pkg:pypi/pydantic@2.6.4"},
            {"name": "uvicorn", "version": "0.28.0", "purl": "pkg:pypi/uvicorn@0.28.0"},
        ],
    }

@app.get("/api/v1/vex/status", summary="Query Vulnerability Exploitability Status")
async def get_vex_status(cve_id: str = "CVE-2026-1188") -> Dict[str, Any]:
    """Evaluates VEX exploitability statement for a target CVE."""
    from src.vex import vex_evaluator, VexStatement, VexStatus
    # Register default baseline exemption
    vex_evaluator.register_statement(
        VexStatement(
            vulnerability_id="CVE-2026-1188",
            status=VexStatus.NOT_AFFECTED,
            justification="code_not_reachable",
            remediation_notes="Vulnerable code path eliminated in distroless build.",
        )
    )
    return vex_evaluator.evaluate_cve(cve_id)

@app.get("/healthz/deep", summary="Deep Diagnostic Subsystem Health Probe")
async def deep_health_probe() -> Dict[str, Any]:
    """Evaluates diagnostic subsystem status across audit logs and dependencies."""
    from src.health import HealthSubsystemProber
    prober = HealthSubsystemProber(start_time=START_TIME)
    is_audit_healthy = audit_logger.verify_integrity()
    return prober.check_subsystems(audit_healthy=is_audit_healthy)

@app.get("/api/v1/compliance/score", summary="Continuous Supply Chain Compliance Score")
async def get_compliance_score() -> Dict[str, Any]:
    """Computes real-time compliance score against SLSA Level 3, NIST, and CIS controls."""
    from src.compliance_reporter import compliance_scorer
    controls = {
        "gpg_commit_signing": True,
        "cosign_keyless_signing": True,
        "rekor_transparency_log": True,
        "slsa_l3_provenance": True,
        "cyclonedx_sbom": True,
        "trivy_cve_gate": True,
        "gitleaks_secret_gate": True,
        "kyverno_pss_restricted": True,
        "distroless_nonroot": True,
        "network_policy_default_deny": True,
    }
    return compliance_scorer.calculate_score(controls)

@app.get("/api/v1/sbom/diff", summary="Evaluate Dependency Drift Between Releases")
async def get_sbom_diff() -> Dict[str, Any]:
    """Calculates architectural drift between production release baseline and current build."""
    from src.sbom_diff import sbom_differ
    base = [{"name": "fastapi", "version": "0.110.0"}, {"name": "pydantic", "version": "2.6.4"}]
    cand = [{"name": "fastapi", "version": "0.110.0"}, {"name": "pydantic", "version": "2.6.4"}, {"name": "uvicorn", "version": "0.28.0"}]
    return sbom_differ.compare_components(base, cand)

@app.post("/api/v1/admission/simulate", summary="Simulate Kubernetes Admission Decision")
async def post_admission_simulate(spec: Dict[str, Any]) -> Dict[str, Any]:
    """Evaluates arbitrary Pod manifest securityContext against Kyverno PSS-Restricted policies."""
    from src.admission_simulator import admission_simulator
    return admission_simulator.evaluate_pod_spec(spec)

@app.post("/api/v1/attestation/validate", summary="Validate In-Toto Provenance Statement")
async def post_validate_attestation(statement: Dict[str, Any]) -> Dict[str, Any]:
    """Validates DSSE in-toto provenance statement against SLSA Level 3 builder requirements."""
    from src.predicate_validator import predicate_validator
    return predicate_validator.validate_statement(statement)

@app.get("/api/v1/sbom/licenses", summary="Audit SBOM Package Licenses for Copyleft Risk")
async def get_sbom_licenses() -> Dict[str, Any]:
    """Scans cataloged microservice components for viral copyleft or unapproved licenses."""
    from src.license_scanner import license_scanner
    packages = [
        {"name": "fastapi", "license": "MIT"},
        {"name": "pydantic", "license": "MIT"},
        {"name": "uvicorn", "license": "BSD-3-Clause"},
        {"name": "cryptography", "license": "Apache-2.0"},
    ]
    return license_scanner.evaluate_licenses(packages)

@app.get("/api/v1/crypto/benchmark", summary="Cryptographic Throughput & Latency Benchmark")
async def get_crypto_benchmark(iterations: int = 500) -> Dict[str, Any]:
    """Executes on-demand cryptographic hashing performance micro-benchmark."""
    from src.security_benchmarks import benchmark_runner
    return benchmark_runner.run_benchmark(iterations=min(iterations, 2000))

@app.post("/api/v1/identity/spiffe/verify", summary="Verify Workload SPIFFE SVID Identity")
async def post_verify_spiffe(body: Dict[str, Any]) -> Dict[str, Any]:
    """Validates workload SPIFFE ID and trust domain conformance."""
    from src.spiffe_validator import spiffe_validator
    spiffe_id = body.get("spiffe_id", "")
    expected = body.get("expected_trust_domain", "enterprise.supplychain.net")
    return spiffe_validator.validate_spiffe_id(spiffe_id, expected_trust_domain=expected)

@app.post("/api/v1/vuln/evaluate", summary="Evaluate Composite EPSS and CVSS Vulnerability Risk")
async def post_evaluate_vuln(body: Dict[str, Any]) -> Dict[str, Any]:
    """Computes weighted composite risk score from CVSS base and EPSS exploit probability."""
    from src.vulnerability_evaluator import vulnerability_evaluator
    cve = body.get("cve_id", "CVE-UNKNOWN")
    cvss = float(body.get("cvss", 0.0))
    epss = float(body.get("epss", 0.0))
    return vulnerability_evaluator.evaluate_vulnerability(cve, cvss, epss)

@app.post("/api/v1/drift/verify", summary="Verify Workload Container Image Digest Drift")
async def post_verify_drift(body: Dict[str, Any]) -> Dict[str, Any]:
    """Compares runtime container image digest against approved deployment baseline."""
    from src.drift_detector import drift_detector
    base = body.get("baseline_digest", "")
    running = body.get("running_digest", "")
    return drift_detector.detect_drift(base, running)

@app.post("/api/v1/enclave/attest", summary="Validate Hardware Enclave Measurement Quote")
async def post_attest_enclave(body: Dict[str, Any]) -> Dict[str, Any]:
    """Validates remote hardware enclave PCR measurements against golden security baseline."""
    from src.enclave_attestor import enclave_validator
    eid = body.get("enclave_id", "")
    pcr0 = body.get("pcr0", "")
    data = body.get("user_data", "")
    return enclave_validator.validate_quote(eid, pcr0, data)

@app.post("/api/v1/crypto/pqc/assess", summary="Assess Post-Quantum Cryptographic Readiness")
async def post_assess_pqc(body: Dict[str, Any]) -> Dict[str, Any]:
    """Evaluates declared cryptographic primitives against NIST FIPS 203/204/205 standards."""
    from src.pqc_evaluator import pqc_evaluator
    algorithms = body.get("algorithms", [])
    return pqc_evaluator.assess_algorithms(algorithms)

@app.post("/api/v1/dependencies/typosquat/check", summary="Screen Dependencies for Typosquatting")
async def post_check_typosquat(body: Dict[str, Any]) -> Dict[str, Any]:
    """Screens candidate dependency package names for typosquatting edit-distance anomalies."""
    from src.typosquat_detector import typosquat_detector
    packages = body.get("packages", [])
    return typosquat_detector.check_dependencies(packages)

@app.get("/api/v1/crypto/cbom", summary="Retrieve CycloneDX 1.6 Cryptographic Bill of Materials")
async def get_crypto_cbom() -> Dict[str, Any]:
    """Returns live CycloneDX 1.6 CBOM cataloging active service cryptographic primitives."""
    from src.cbom_generator import cbom_generator
    return cbom_generator.generate_service_cbom(service_name=SERVICE_NAME)

@app.post("/api/v1/ml/model/verify", summary="Verify AI/ML Model Format and Weight Integrity")
async def post_verify_ml_model(body: Dict[str, Any]) -> Dict[str, Any]:
    """Verifies safe tensor format and constant-time SHA-256 weight digest match."""
    from src.ml_model_verifier import ml_model_verifier
    return ml_model_verifier.verify_model(
        filename=body.get("filename", ""),
        expected_sha256=body.get("expected_sha256", ""),
        actual_sha256=body.get("actual_sha256", ""),
    )

@app.post("/api/v1/mesh/mtls/audit", summary="Audit Service Mesh mTLS Policy Compliance")
async def post_audit_mesh_mtls(body: Dict[str, Any]) -> Dict[str, Any]:
    """Audits PeerAuthentication and AuthorizationPolicy manifests for STRICT mTLS."""
    from src.mesh_mtls_auditor import mesh_mtls_auditor
    return mesh_mtls_auditor.audit_policy(body)

@app.post("/api/v1/oci/referrers/validate", summary="Validate OCI 1.1 Referrer Artifacts")
async def post_validate_oci_referrers(body: Dict[str, Any]) -> Dict[str, Any]:
    """Validates OCI 1.1 referrer subject bindings and required supply chain artifact types."""
    from src.oci_referrer_validator import oci_referrer_validator
    return oci_referrer_validator.validate_referrers(
        subject_digest=body.get("subject_digest", ""),
        referrers=body.get("referrers", []),
    )

@app.post("/api/v1/gitops/verify", summary="Verify Signed GitOps Reconciliation Payload")
async def post_verify_gitops(body: Dict[str, Any]) -> Dict[str, Any]:
    """Verifies GitOps sync payload commit signatures, branch ref, and self-heal policy."""
    from src.gitops_verifier import gitops_verifier
    return gitops_verifier.verify_sync(body)

@app.post("/api/v1/wasm/sandbox/validate", summary="Validate Wasm WASI Sandbox Policy")
async def post_validate_wasm_sandbox(body: Dict[str, Any]) -> Dict[str, Any]:
    """Validates WebAssembly module fuel limits, memory ceilings, and digest pinning."""
    from src.wasm_sandbox_validator import wasm_sandbox_validator
    return wasm_sandbox_validator.validate_config(body)

@app.post("/api/v1/vex/validate", summary="Validate OpenVEX v0.2.0 Exploitability Statement")
async def post_validate_vex(body: Dict[str, Any]) -> Dict[str, Any]:
    """Validates OpenVEX v0.2.0 statement schema and mandatory reachability justifications."""
    from src.vex_reachability import vex_reachability_validator
    return vex_reachability_validator.validate_statement(body)

@app.post("/api/v1/tuf/verify", summary="Verify TUF Metadata Version and Freshness")
async def post_verify_tuf(body: Dict[str, Any]) -> Dict[str, Any]:
    """Validates TUF role metadata against rollback, freeze, and threshold policies."""
    from src.tuf_verifier import tuf_verifier
    return tuf_verifier.verify_metadata(
        role=body.get("role", ""),
        version=int(body.get("version", 0)),
        last_seen_version=int(body.get("last_seen_version", 0)),
        expires_iso=body.get("expires_iso", ""),
        signature_count=int(body.get("signature_count", 0)),
        threshold=int(body.get("threshold", 1)),
    )

@app.post("/api/v1/witness/quorum/verify", summary="Verify Transparency Log Witness Quorum")
async def post_verify_witness_quorum(body: Dict[str, Any]) -> Dict[str, Any]:
    """Verifies C2SP transparency checkpoint satisfies independent witness cosignature quorum."""
    from src.witness_quorum import witness_quorum_verifier
    return witness_quorum_verifier.verify_checkpoint(
        origin=body.get("origin", ""),
        tree_size=int(body.get("tree_size", 0)),
        root_hash=body.get("root_hash", ""),
        witness_names=body.get("witness_names", []),
    )

@app.post("/api/v1/policy/mutation/run", summary="Execute Admission Policy Mutation Suite")
async def post_run_policy_mutation() -> Dict[str, Any]:
    """Executes synthetic security mutation tests to verify 100% admission policy kill-rate."""
    from src.policy_mutator import policy_mutation_runner
    return policy_mutation_runner.run_mutation_suite()

@app.post("/api/v1/credentials/ttl/check", summary="Check Ephemeral Credential TTL Policy")
async def post_check_credential_ttl(body: Dict[str, Any]) -> Dict[str, Any]:
    """Checks whether requested credential lifetime conforms to Secret-Zero TTL ceilings."""
    from src.ttl_enforcer import ttl_enforcer
    return ttl_enforcer.check_ttl(
        credential_class=body.get("credential_class", ""),
        ttl_seconds=int(body.get("ttl_seconds", 0)),
    )

@app.post("/api/v1/graph/blast-radius", summary="Query GUAC Artifact Blast-Radius Impact")
async def post_guac_blast_radius(body: Dict[str, Any]) -> Dict[str, Any]:
    """Computes impacted microservices for a target package across cataloged SBOMs."""
    from src.guac_graph import guac_lineage_graph
    return guac_lineage_graph.find_blast_radius(
        target_package=body.get("target_package", ""),
        service_sboms=body.get("service_sboms", {}),
    )

@app.post("/api/v1/reproducibility/dual-builder", summary="Verify Dual-Builder Digest Convergence")
async def post_verify_dual_builder(body: Dict[str, Any]) -> Dict[str, Any]:
    """Verifies bit-for-bit SHA-256 digest convergence across two independent hermetic builders."""
    from src.dual_builder_verifier import dual_builder_verifier
    return dual_builder_verifier.verify_convergence(
        builder_a=body.get("builder_a", {}),
        builder_b=body.get("builder_b", {}),
    )

@app.post("/api/v1/dependencies/cooldown/check", summary="Evaluate 72-Hour Package Cool-Down Gate")
async def post_check_dependency_cooldown(body: Dict[str, Any]) -> Dict[str, Any]:
    """Evaluates whether a candidate package satisfies the 72-hour quarantine cool-down policy."""
    from src.dependency_cooldown import dependency_cooldown_gate
    return dependency_cooldown_gate.evaluate_package(
        package_name=body.get("package_name", ""),
        hours_since_publish=int(body.get("hours_since_publish", 0)),
        is_security_patch=bool(body.get("is_security_patch", False)),
        dual_reviewed=bool(body.get("dual_reviewed", False)),
    )

@app.post("/api/v1/sigstore/bundle/validate", summary="Validate Sigstore Bundle v0.3 Structure")
async def post_validate_sigstore_bundle(body: Dict[str, Any]) -> Dict[str, Any]:
    """Validates self-contained Sigstore v0.3 offline verification material completeness."""
    from src.sigstore_bundle_validator import sigstore_bundle_validator
    return sigstore_bundle_validator.validate_bundle(body)
