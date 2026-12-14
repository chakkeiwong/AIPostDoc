from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any, Mapping

from aipostdoc.audit.domain import AuditContractError, EvidenceClass, ScientificOutcome, WorkflowStage


@dataclass(frozen=True)
class EvidenceContract:
    question: str
    baseline: str
    primary_criterion: str
    veto_diagnostics: tuple[str, ...]
    explanatory_diagnostics: tuple[str, ...]
    nonclaims: tuple[str, ...]
    artifact_roles: tuple[str, ...]
    completion_outcome: ScientificOutcome | None = None

    schema_version = "audit_evidence_contract.v1"

    def __post_init__(self) -> None:
        for label, value in (
            ("question", self.question),
            ("baseline", self.baseline),
            ("primary_criterion", self.primary_criterion),
        ):
            if not value.strip():
                raise AuditContractError(f"{label}_must_be_nonempty")
        if not self.veto_diagnostics:
            raise AuditContractError("veto_diagnostics_must_be_nonempty")
        if not self.nonclaims:
            raise AuditContractError("nonclaims_must_be_nonempty")
        for label, values in (
            ("veto_diagnostics", self.veto_diagnostics),
            ("explanatory_diagnostics", self.explanatory_diagnostics),
            ("nonclaims", self.nonclaims),
            ("artifact_roles", self.artifact_roles),
        ):
            if len(set(values)) != len(values):
                raise AuditContractError(f"{label}_must_be_unique")

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["schema_version"] = self.schema_version
        for key in (
            "veto_diagnostics",
            "explanatory_diagnostics",
            "nonclaims",
            "artifact_roles",
        ):
            payload[key] = list(payload[key])
        payload["completion_outcome"] = (
            None if self.completion_outcome is None else self.completion_outcome.value
        )
        return payload

    @classmethod
    def from_dict(cls, value: Mapping[str, Any]) -> "EvidenceContract":
        if value.get("schema_version") != cls.schema_version:
            raise AuditContractError("evidence_contract_bad_schema")
        return cls(
            question=str(value["question"]),
            baseline=str(value["baseline"]),
            primary_criterion=str(value["primary_criterion"]),
            veto_diagnostics=tuple(value["veto_diagnostics"]),
            explanatory_diagnostics=tuple(value["explanatory_diagnostics"]),
            nonclaims=tuple(value["nonclaims"]),
            artifact_roles=tuple(value["artifact_roles"]),
            completion_outcome=(
                None
                if value.get("completion_outcome") is None
                else ScientificOutcome(value["completion_outcome"])
            ),
        )


@dataclass(frozen=True)
class StageRequest:
    request_id: str
    run_id: str
    paper_id: str
    paper_title: str
    stage: WorkflowStage
    run_root: str
    input_artifact_ids: tuple[str, ...]
    evidence_contract: EvidenceContract
    context: Mapping[str, Any] = field(default_factory=dict)

    schema_version = "audit_stage_request.v1"

    def __post_init__(self) -> None:
        for label, value in (
            ("request_id", self.request_id),
            ("run_id", self.run_id),
            ("paper_id", self.paper_id),
            ("paper_title", self.paper_title),
            ("run_root", self.run_root),
        ):
            if not value.strip():
                raise AuditContractError(f"{label}_must_be_nonempty")

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "request_id": self.request_id,
            "run_id": self.run_id,
            "paper_id": self.paper_id,
            "paper_title": self.paper_title,
            "stage": self.stage.value,
            "run_root": self.run_root,
            "input_artifact_ids": list(self.input_artifact_ids),
            "evidence_contract": self.evidence_contract.to_dict(),
            "context": dict(self.context),
        }

    @classmethod
    def from_dict(cls, value: Mapping[str, Any]) -> "StageRequest":
        if value.get("schema_version") != cls.schema_version:
            raise AuditContractError("stage_request_bad_schema")
        return cls(
            request_id=str(value["request_id"]),
            run_id=str(value["run_id"]),
            paper_id=str(value["paper_id"]),
            paper_title=str(value["paper_title"]),
            stage=WorkflowStage(value["stage"]),
            run_root=str(value["run_root"]),
            input_artifact_ids=tuple(value["input_artifact_ids"]),
            evidence_contract=EvidenceContract.from_dict(value["evidence_contract"]),
            context=dict(value.get("context", {})),
        )


@dataclass(frozen=True)
class ProducedArtifact:
    role: str
    source_path: str
    evidence_class: EvidenceClass
    validator_ids: tuple[str, ...] = ()
    claims_supported: tuple[str, ...] = ()
    claims_forbidden: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not self.role.strip() or not self.source_path.strip():
            raise AuditContractError("produced_artifact_identity_missing")

    def to_dict(self) -> dict[str, Any]:
        return {
            "role": self.role,
            "source_path": self.source_path,
            "evidence_class": self.evidence_class.value,
            "validator_ids": list(self.validator_ids),
            "claims_supported": list(self.claims_supported),
            "claims_forbidden": list(self.claims_forbidden),
        }

    @classmethod
    def from_dict(cls, value: Mapping[str, Any]) -> "ProducedArtifact":
        return cls(
            role=str(value["role"]),
            source_path=str(value["source_path"]),
            evidence_class=EvidenceClass(value["evidence_class"]),
            validator_ids=tuple(value.get("validator_ids", ())),
            claims_supported=tuple(value.get("claims_supported", ())),
            claims_forbidden=tuple(value.get("claims_forbidden", ())),
        )


@dataclass(frozen=True)
class StageResult:
    request_id: str
    adapter_id: str
    stage: WorkflowStage
    status: str
    artifacts: tuple[ProducedArtifact, ...]
    diagnostics: Mapping[str, Any]
    vetoes: tuple[str, ...]
    uncertainty: tuple[str, ...]
    nonclaims: tuple[str, ...]
    next_action: str

    schema_version = "audit_stage_result.v1"
    allowed_statuses = frozenset(
        {
            "accepted",
            "diagnostic_failure",
            "scientific_blocker",
            "blocked",
            "indeterminate",
        }
    )

    def __post_init__(self) -> None:
        if self.status not in self.allowed_statuses:
            raise AuditContractError("stage_result_bad_status")
        if not self.request_id.strip() or not self.adapter_id.strip():
            raise AuditContractError("stage_result_identity_missing")
        if not self.next_action.strip():
            raise AuditContractError("stage_result_next_action_missing")
        if self.status == "accepted" and self.vetoes:
            raise AuditContractError("accepted_stage_result_has_vetoes")
        if self.status == "scientific_blocker" and not self.vetoes:
            raise AuditContractError("scientific_blocker_without_vetoes")
        if self.status == "diagnostic_failure" and not self.vetoes:
            raise AuditContractError("diagnostic_failure_without_vetoes")

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "request_id": self.request_id,
            "adapter_id": self.adapter_id,
            "stage": self.stage.value,
            "status": self.status,
            "artifacts": [
                {
                    **artifact.to_dict(),
                }
                for artifact in self.artifacts
            ],
            "diagnostics": dict(self.diagnostics),
            "vetoes": list(self.vetoes),
            "uncertainty": list(self.uncertainty),
            "nonclaims": list(self.nonclaims),
            "next_action": self.next_action,
        }

    @classmethod
    def from_dict(cls, value: Mapping[str, Any]) -> "StageResult":
        forbidden = {"outcome", "claim_authority", "promotion_decision"} & set(value)
        if forbidden:
            raise AuditContractError(
                "adapter_result_contains_authority_fields:" + ",".join(sorted(forbidden))
            )
        if value.get("schema_version") != cls.schema_version:
            raise AuditContractError("stage_result_bad_schema")
        return cls(
            request_id=str(value["request_id"]),
            adapter_id=str(value["adapter_id"]),
            stage=WorkflowStage(value["stage"]),
            status=str(value["status"]),
            artifacts=tuple(
                ProducedArtifact.from_dict(row) for row in value.get("artifacts", ())
            ),
            diagnostics=dict(value.get("diagnostics", {})),
            vetoes=tuple(value.get("vetoes", ())),
            uncertainty=tuple(value.get("uncertainty", ())),
            nonclaims=tuple(value.get("nonclaims", ())),
            next_action=str(value["next_action"]),
        )
