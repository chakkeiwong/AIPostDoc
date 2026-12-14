from __future__ import annotations

from dataclasses import asdict, dataclass, field
from enum import StrEnum
from pathlib import Path
from typing import Any, Iterable


SCHEMA_VERSION = "dynaremcp.scholarly_harness.v1"


class NodeKind(StrEnum):
    DOCUMENT = "document"
    PART = "part"
    SECTION = "section"
    SUBSECTION = "subsection"
    EQUATION = "equation"


class ArgumentUnitState(StrEnum):
    INDEXED = "indexed"
    BASELINE_RENDER_REQUIRED = "baseline_render_required"
    FRONTIER_DIAGNOSIS_REQUIRED = "frontier_diagnosis_required"
    RENDERED_DIAGNOSIS_RECORDED = "rendered_diagnosis_recorded"
    PROPOSAL_READY = "proposal_ready"
    PROPOSAL_VALIDATED = "proposal_validated"
    EDIT_RECORDED = "edit_recorded"
    FRESH_RENDER_REQUIRED = "fresh_render_required"
    RENDERED_READBACK_REQUIRED = "rendered_readback_required"
    LOCAL_REGRESSION_REQUIRED = "local_regression_required"
    FRESH_SEMANTIC_VERIFICATION_REQUIRED = "fresh_semantic_verification_required"
    PARENT_CONTRIBUTION_REQUIRED = "parent_contribution_required"
    UNIT_ACCEPTED = "unit_accepted"


class EquationState(StrEnum):
    INDEXED = "indexed"
    CLASSIFIED = "classified"
    PURPOSE_AND_INTEGRITY_RECORDED = "purpose_and_integrity_recorded"
    RENDERED_EXPOSITION_TESTED = "rendered_exposition_tested"
    SECTION_CONTRIBUTION_VERIFIED = "section_contribution_verified"


class PartState(StrEnum):
    INDEXED = "indexed"
    OBLIGATION_FROZEN = "obligation_frozen"
    ALL_REQUIRED_CHILDREN_VERIFIED = "all_required_children_verified"
    CONTINUOUS_PART_READ_CURRENT = "continuous_part_read_current"
    DOCUMENT_CONTRIBUTION_VERIFIED = "document_contribution_verified"


class DocumentState(StrEnum):
    INDEXED = "indexed"
    SPINE_AND_MOTIVATION_FROZEN = "spine_and_motivation_frozen"
    ALL_REQUIRED_PARTS_VERIFIED = "all_required_parts_verified"
    CUMULATIVE_CROSS_PART_REGRESSIONS_CURRENT = "cumulative_cross_part_regressions_current"
    COMPLETE_DOCUMENT_READ_CURRENT = "complete_document_read_current"
    GLOBAL_COMPARISON_CURRENT = "global_comparison_current"
    INDEPENDENT_READER_COMPLETE = "independent_reader_complete"
    PI_VERDICT_RECORDED = "pi_verdict_recorded"


ARGUMENT_UNIT_TRANSITIONS: dict[ArgumentUnitState, ArgumentUnitState] = {
    ArgumentUnitState.INDEXED: ArgumentUnitState.BASELINE_RENDER_REQUIRED,
    ArgumentUnitState.BASELINE_RENDER_REQUIRED: ArgumentUnitState.FRONTIER_DIAGNOSIS_REQUIRED,
    ArgumentUnitState.FRONTIER_DIAGNOSIS_REQUIRED: ArgumentUnitState.RENDERED_DIAGNOSIS_RECORDED,
    ArgumentUnitState.RENDERED_DIAGNOSIS_RECORDED: ArgumentUnitState.PROPOSAL_READY,
    ArgumentUnitState.PROPOSAL_READY: ArgumentUnitState.PROPOSAL_VALIDATED,
    ArgumentUnitState.PROPOSAL_VALIDATED: ArgumentUnitState.EDIT_RECORDED,
    ArgumentUnitState.EDIT_RECORDED: ArgumentUnitState.FRESH_RENDER_REQUIRED,
    ArgumentUnitState.FRESH_RENDER_REQUIRED: ArgumentUnitState.RENDERED_READBACK_REQUIRED,
    ArgumentUnitState.RENDERED_READBACK_REQUIRED: ArgumentUnitState.LOCAL_REGRESSION_REQUIRED,
    ArgumentUnitState.LOCAL_REGRESSION_REQUIRED: ArgumentUnitState.FRESH_SEMANTIC_VERIFICATION_REQUIRED,
    ArgumentUnitState.FRESH_SEMANTIC_VERIFICATION_REQUIRED: ArgumentUnitState.PARENT_CONTRIBUTION_REQUIRED,
    ArgumentUnitState.PARENT_CONTRIBUTION_REQUIRED: ArgumentUnitState.UNIT_ACCEPTED,
}


@dataclass(frozen=True)
class PageSpan:
    start: int
    end: int

    def __post_init__(self) -> None:
        if self.start < 1 or self.end < self.start:
            raise ValueError("page span must use positive inclusive bounds")

    def pages(self) -> list[int]:
        return list(range(self.start, self.end + 1))


@dataclass(frozen=True)
class DocumentNode:
    node_id: str
    kind: NodeKind
    title: str
    ordinal: int
    parent_id: str | None
    source_path: str
    start_line: int
    end_line: int
    source_hash: str
    label: str | None = None
    page_span: PageSpan | None = None
    metadata: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["kind"] = self.kind.value
        return payload


@dataclass(frozen=True)
class DocumentIndex:
    entry_path: str
    source_hash: str
    nodes: tuple[DocumentNode, ...]
    source_files: tuple[str, ...]
    warnings: tuple[str, ...] = ()
    schema_version: str = SCHEMA_VERSION

    def node(self, node_id: str) -> DocumentNode:
        for node in self.nodes:
            if node.node_id == node_id:
                return node
        raise KeyError(node_id)

    def children(self, parent_id: str, kinds: Iterable[NodeKind] | None = None) -> list[DocumentNode]:
        allowed = set(kinds) if kinds is not None else None
        return [
            node
            for node in self.nodes
            if node.parent_id == parent_id and (allowed is None or node.kind in allowed)
        ]

    def ordered(self, kind: NodeKind | None = None) -> list[DocumentNode]:
        nodes = self.nodes if kind is None else tuple(node for node in self.nodes if node.kind == kind)
        return sorted(nodes, key=lambda node: node.ordinal)

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "entry_path": self.entry_path,
            "source_hash": self.source_hash,
            "source_files": list(self.source_files),
            "warnings": list(self.warnings),
            "nodes": [node.to_dict() for node in self.nodes],
        }


@dataclass(frozen=True)
class DocumentContract:
    reader: str
    purpose: str
    motivation: str
    answer_target: str
    framework_payoff: str
    claim_boundary: str
    no_build_boundary: str

    def validate(self) -> list[str]:
        errors: list[str] = []
        for name, value in asdict(self).items():
            if not isinstance(value, str) or not value.strip():
                errors.append(f"document contract field {name} must be non-empty")
        return errors


@dataclass(frozen=True)
class ValidationResult:
    accepted: bool
    errors: tuple[str, ...] = ()
    warnings: tuple[str, ...] = ()
    details: dict[str, Any] = field(default_factory=dict)

    @property
    def status(self) -> str:
        return "accepted" if self.accepted else "blocked"

    def to_dict(self) -> dict[str, Any]:
        return {
            "accepted": self.accepted,
            "status": self.status,
            "errors": list(self.errors),
            "warnings": list(self.warnings),
            "details": self.details,
        }


def ensure_relative_to(path: Path, root: Path) -> str:
    return str(path.resolve().relative_to(root.resolve()))

