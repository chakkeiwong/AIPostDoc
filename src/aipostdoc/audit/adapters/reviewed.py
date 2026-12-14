from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
from typing import Any, Mapping

from aipostdoc.audit.contracts import ProducedArtifact, StageRequest, StageResult
from aipostdoc.audit.domain import AuditContractError, EvidenceClass, WorkflowStage
from aipostdoc.audit.store import canonical_json_bytes


class ReviewedEvidenceAdapter:
    """Emit a deterministic stage receipt for frozen reviewed evidence."""

    replay_safe = True

    def __init__(
        self,
        *,
        adapter_id: str,
        stage: WorkflowStage,
        sources: Mapping[str, Path],
        diagnostics: Mapping[str, Any],
        nonclaims: tuple[str, ...],
        evidence_class: EvidenceClass = EvidenceClass.REVIEWED_EXISTING_EVIDENCE,
    ) -> None:
        self.adapter_id = adapter_id
        self.stage = stage
        self.sources = dict(sources)
        self.diagnostics = dict(diagnostics)
        self.nonclaims = nonclaims
        self.evidence_class = evidence_class

    def execute(self, request: StageRequest) -> StageResult:
        if request.stage != self.stage:
            raise AuditContractError("reviewed_adapter_stage_mismatch")
        source_records: list[dict[str, Any]] = []
        for role, path in sorted(self.sources.items()):
            resolved = path.resolve(strict=True)
            if not resolved.is_file() or resolved.is_symlink():
                raise AuditContractError(f"reviewed_source_not_regular:{role}")
            source_records.append(
                {
                    "role": role,
                    "path": str(resolved),
                    "sha256": hashlib.sha256(resolved.read_bytes()).hexdigest(),
                    "size_bytes": resolved.stat().st_size,
                }
            )
        receipt = {
            "schema_version": "audit_reviewed_stage_receipt.v1",
            "request_id": request.request_id,
            "run_id": request.run_id,
            "paper_id": request.paper_id,
            "stage": request.stage.value,
            "adapter_id": self.adapter_id,
            "evidence_class": self.evidence_class.value,
            "sources": source_records,
            "diagnostics": self.diagnostics,
            "nonclaims": list(self.nonclaims),
            "non_authoritative": True,
        }
        output = Path(request.run_root) / "workspace" / f"{self.stage.value}_receipt.json"
        temporary = output.with_name(f".{output.name}.tmp")
        temporary.write_bytes(canonical_json_bytes(receipt))
        os.replace(temporary, output)
        return StageResult(
            request_id=request.request_id,
            adapter_id=self.adapter_id,
            stage=request.stage,
            status="accepted",
            artifacts=(
                ProducedArtifact(
                    role=f"{request.stage.value}_reviewed_receipt",
                    source_path=str(output),
                    evidence_class=self.evidence_class,
                    validator_ids=("reviewed_evidence_source_hashes_v1",),
                    claims_forbidden=self.nonclaims,
                ),
            ),
            diagnostics=self.diagnostics,
            vetoes=(),
            uncertainty=(),
            nonclaims=self.nonclaims,
            next_action="execute_next_stage",
        )
