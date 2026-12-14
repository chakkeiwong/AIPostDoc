from __future__ import annotations

from dataclasses import asdict, dataclass
from enum import StrEnum
from pathlib import PurePosixPath
from typing import Any, Mapping


class AuditContractError(ValueError):
    """Raised when a target-neutral controller contract is invalid."""


class WorkflowStage(StrEnum):
    INTAKE = "intake"
    CORPUS_READY = "corpus_ready"
    FOUNDATION_READY = "foundation_ready"
    CANDIDATES_READY = "candidates_ready"
    EXECUTION_READY = "execution_ready"
    VALIDATED = "validated"
    RECONSTRUCTION_DECIDED = "reconstruction_decided"
    REPORT_READY = "report_ready"
    CLOSED = "closed"


WORKFLOW_ORDER = tuple(WorkflowStage)


class ScientificOutcome(StrEnum):
    EXACT_REPLICATION = "exact_replication"
    PARTIAL_REPLICATION = "partial_replication"
    BEST_AVAILABLE_RECONSTRUCTION = "best_available_reconstruction"
    TRUE_BLOCKED_WITH_RECONSTRUCTION = "true_blocked_with_reconstruction"
    NO_DEFENSIBLE_RECONSTRUCTION = "no_defensible_reconstruction"


class FailureClass(StrEnum):
    ENGINEERING_FAILURE = "engineering_failure"
    RUNTIME_INDETERMINATE = "runtime_indeterminate"
    NUMERICAL_VETO = "numerical_veto"
    EVIDENCE_INSUFFICIENT = "evidence_insufficient"
    REPAIRABLE_SCIENTIFIC_FAILURE = "repairable_scientific_failure"
    TRUE_SCIENTIFIC_BLOCKER = "true_scientific_blocker"
    BEST_AVAILABLE_RECONSTRUCTION = "best_available_reconstruction"


class EvidenceClass(StrEnum):
    INPUT_SOURCE = "input_source"
    REVIEWED_EXISTING_EVIDENCE = "reviewed_existing_evidence"
    FRESH_COMPUTATION = "fresh_computation"
    DIAGNOSTIC_ONLY = "diagnostic_only"
    BLOCKER_EVIDENCE = "blocker_evidence"
    READER_REPORT = "reader_report"


@dataclass(frozen=True)
class ArtifactRecord:
    artifact_id: str
    role: str
    path: str
    sha256: str
    size_bytes: int
    producer: str
    input_artifact_ids: tuple[str, ...]
    evidence_class: EvidenceClass
    validator_ids: tuple[str, ...]
    claims_supported: tuple[str, ...]
    claims_forbidden: tuple[str, ...]

    schema_version = "audit_artifact_record.v1"

    def __post_init__(self) -> None:
        for label, value in (
            ("artifact_id", self.artifact_id),
            ("role", self.role),
            ("path", self.path),
            ("sha256", self.sha256),
            ("producer", self.producer),
        ):
            if not isinstance(value, str) or not value.strip():
                raise AuditContractError(f"{label}_must_be_nonempty")
        path = PurePosixPath(self.path)
        if path.is_absolute() or ".." in path.parts:
            raise AuditContractError("artifact_path_must_be_run_relative")
        if len(self.sha256) != 64 or any(ch not in "0123456789abcdef" for ch in self.sha256):
            raise AuditContractError("artifact_sha256_invalid")
        if self.size_bytes < 0:
            raise AuditContractError("artifact_size_negative")
        if len(set(self.input_artifact_ids)) != len(self.input_artifact_ids):
            raise AuditContractError("artifact_input_ids_not_unique")

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["schema_version"] = self.schema_version
        payload["evidence_class"] = self.evidence_class.value
        for key in (
            "input_artifact_ids",
            "validator_ids",
            "claims_supported",
            "claims_forbidden",
        ):
            payload[key] = list(payload[key])
        return payload

    @classmethod
    def from_dict(cls, value: Mapping[str, Any]) -> "ArtifactRecord":
        if value.get("schema_version") != cls.schema_version:
            raise AuditContractError("artifact_record_bad_schema")
        return cls(
            artifact_id=str(value["artifact_id"]),
            role=str(value["role"]),
            path=str(value["path"]),
            sha256=str(value["sha256"]),
            size_bytes=int(value["size_bytes"]),
            producer=str(value["producer"]),
            input_artifact_ids=tuple(value["input_artifact_ids"]),
            evidence_class=EvidenceClass(value["evidence_class"]),
            validator_ids=tuple(value["validator_ids"]),
            claims_supported=tuple(value["claims_supported"]),
            claims_forbidden=tuple(value["claims_forbidden"]),
        )
