from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from aipostdoc.audit.adapters import ReviewedEvidenceAdapter
from aipostdoc.audit.contracts import EvidenceContract, StageRequest, StageResult
from aipostdoc.audit.domain import AuditContractError, EvidenceClass, WorkflowStage


class CompactPackageAdapter(ReviewedEvidenceAdapter):
    """Replay a promoted review witness without requiring ignored raw outputs."""

    def __init__(
        self,
        *,
        adapter_id: str,
        stage: WorkflowStage,
        witness_path: Path,
        expected_witness_sha256: str,
        expected_plugin_id: str,
        nonclaims: tuple[str, ...],
    ) -> None:
        self.witness_path = witness_path
        self.expected_witness_sha256 = expected_witness_sha256
        self.expected_plugin_id = expected_plugin_id
        super().__init__(
            adapter_id=adapter_id,
            stage=stage,
            sources={"compact_review_witness": witness_path},
            diagnostics={"compact_review_witness": "pending"},
            nonclaims=nonclaims,
            evidence_class=EvidenceClass.REVIEWED_EXISTING_EVIDENCE,
        )

    def execute(self, request: StageRequest) -> StageResult:
        observed_witness_sha256 = hashlib.sha256(self.witness_path.read_bytes()).hexdigest()
        if observed_witness_sha256 != self.expected_witness_sha256:
            raise AuditContractError("compact_review_witness_hash_mismatch")
        witness = json.loads(self.witness_path.read_text(encoding="utf-8"))
        _validate_compact_witness(witness, expected_plugin_id=self.expected_plugin_id)
        promotion = witness["promotion_validation"]
        package = witness["reviewed_package"]
        self.diagnostics = {
            "package_id": package["package_id"],
            "package_scientific_status": package["scientific_status"],
            "independent_material_review_status": package[
                "independent_material_review_status"
            ],
            "source_manifest_file_count": len(witness["source_manifest_rows"]),
            "generation_time_source_validation_passed": promotion[
                "source_validation_passed_with_declared_drift"
            ],
            "generation_time_exact_hash_match_count": promotion[
                "exact_hash_match_count"
            ],
            "generation_time_explanatory_drift": promotion[
                "explanatory_non_scientific_drift"
            ],
            "current_raw_package_revalidation_performed": False,
            "replay_class": "promoted_review_record_no_fresh_scientific_execution",
        }
        return super().execute(request)


class ReviewedPackagePlugin:
    def __init__(
        self,
        *,
        plugin_id: str,
        paper_id: str,
        paper_title: str,
        witness_path: Path,
        witness_sha256: str,
        nonclaims: tuple[str, ...],
        evidence_contract: EvidenceContract,
    ) -> None:
        self.plugin_id = plugin_id
        self.paper_id = paper_id
        self.paper_title = paper_title
        self.witness_path = witness_path
        self.witness_sha256 = witness_sha256
        self.nonclaims = nonclaims
        self.evidence_contract = evidence_contract

    def adapter_for(self, stage: WorkflowStage) -> CompactPackageAdapter:
        return CompactPackageAdapter(
            adapter_id=f"{self.plugin_id}-{stage.value}-v1",
            stage=stage,
            witness_path=self.witness_path,
            expected_witness_sha256=self.witness_sha256,
            expected_plugin_id=self.plugin_id,
            nonclaims=self.nonclaims,
        )


def _validate_compact_witness(value: Any, *, expected_plugin_id: str) -> None:
    if not isinstance(value, dict) or value.get("schema_version") != (
        "audit_reviewed_package_witness.v1"
    ):
        raise AuditContractError("compact_review_witness_schema_mismatch")
    if value.get("case_plugin") != expected_plugin_id:
        raise AuditContractError("compact_review_witness_plugin_mismatch")
    scope = value.get("reproducibility_scope", {})
    if (
        scope.get("reviewed_record_replay_reproducible_from_bundle") is not True
        or scope.get("current_raw_package_revalidation_from_bundle") is not False
        or scope.get("fresh_scientific_execution") is not False
    ):
        raise AuditContractError("compact_review_witness_scope_mismatch")
    source_hashes = value.get("source_artifact_sha256", {})
    if set(source_hashes) != {"package_manifest.json", "package_validation.json"}:
        raise AuditContractError("compact_review_source_hash_inventory_mismatch")
    rows = value.get("source_manifest_rows")
    if not isinstance(rows, list) or not rows:
        raise AuditContractError("compact_review_manifest_rows_missing")
    for digest in [*source_hashes.values(), *(row.get("sha256") for row in rows)]:
        if (
            not isinstance(digest, str)
            or len(digest) != 64
            or any(character not in "0123456789abcdef" for character in digest)
        ):
            raise AuditContractError("compact_review_source_hash_invalid")
    promotion = value.get("promotion_validation", {})
    if (
        promotion.get("stored_validation_accepted") is not True
        or promotion.get("stored_validation_errors") != []
        or promotion.get("source_validation_passed_with_declared_drift") is not True
        or promotion.get("exact_hash_match_count")
        != promotion.get("source_file_count")
        - len(promotion.get("explanatory_non_scientific_drift", ()))
    ):
        raise AuditContractError("compact_review_promotion_not_accepted")
    package = value.get("reviewed_package", {})
    if not package.get("package_id") or not package.get("scientific_status"):
        raise AuditContractError("compact_review_package_identity_missing")
    nonclaims = value.get("nonclaims")
    if not isinstance(nonclaims, list) or not nonclaims:
        raise AuditContractError("compact_review_nonclaims_missing")
