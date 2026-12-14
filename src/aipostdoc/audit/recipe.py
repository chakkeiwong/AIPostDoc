from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
from typing import Any, Mapping

from aipostdoc.audit.contracts import EvidenceContract
from aipostdoc.audit.domain import AuditContractError, EvidenceClass
from aipostdoc.audit.store import canonical_json_bytes, sha256_file


PAPER_METADATA_SCHEMA = "audit_paper_metadata.v1"
RESEARCH_RECIPE_SCHEMA = "audit_research_recipe.v2"
LEGACY_RESEARCH_RECIPE_SCHEMA = "audit_research_recipe.v1"
MANIFEST_PLUGIN_ID = "manifest-recipe-v1"
RECIPE_FILENAME = "audit_recipe.json"
SHA256_RE = re.compile(r"[0-9a-f]{64}")
ID_RE = re.compile(r"[a-z0-9][a-z0-9._-]{1,127}")
FINDING_ID_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{1,127}")
POINTER_OPERATORS = frozenset({"eq", "ne", "le", "lt", "ge", "gt", "abs_le", "exists"})
CONTROLLER_VETO_IDS = frozenset({"runtime_failed", "runtime_timeout", "runtime_not_executed"})
MISSION_GATE_IDS = (
    "intake_and_scope_gate",
    "durable_corpus_gate",
    "foundation_derivation_gate",
    "equation_notation_assumption_inventory_gate",
    "code_data_inventory_gate",
    "candidate_tree_gate",
    "executable_model_gate",
    "cross_implementation_alignment_gate",
    "synthetic_validation_gate",
    "figure_table_appendix_replication_gate",
    "best_available_reconstruction_gate",
    "final_report_and_code_package_gate",
    "reviewer_readback_gate",
)
MANIFEST_REQUIRED_ARTIFACT_ROLES = frozenset(
    {
        "paper_metadata_snapshot",
        "research_recipe_snapshot",
        "corpus_inventory",
        "foundation_receipt",
        "candidate_registry",
        "runtime_receipt",
        "validation_result",
        "reconstruction_decision",
        "mission_gate_coverage",
        "reader_report_markdown",
        "reader_report_pdf",
        "code_package_manifest",
        "code_package_validation",
        "reviewer_readback_result",
        "manifest_close_receipt",
    }
)
FOUNDATION_GATE_ROLE_REQUIREMENTS = {
    "foundation_derivation_gate": {"technical_reading", "source_derivation"},
    "equation_notation_assumption_inventory_gate": {
        "equation_inventory",
        "notation_inventory",
        "assumption_inventory",
    },
    "code_data_inventory_gate": {"code_data_inventory"},
    "cross_implementation_alignment_gate": {"implementation_alignment"},
    "figure_table_appendix_replication_gate": {"target_surface_inventory"},
    "reviewer_readback_gate": {"reviewer_readback"},
}
STRUCTURED_FOUNDATION_ROLE_FIELDS = {
    "equation_inventory": "equations",
    "notation_inventory": "symbols",
    "assumption_inventory": "assumptions",
    "code_data_inventory": "routes",
    "implementation_alignment": "alignments",
    "target_surface_inventory": "surfaces",
    "reviewer_readback": "findings",
    "scientific_findings": "findings",
    "semantic_audit_packets": "packets",
    "same_object_evidence": "objects",
    "not_applicable_certificate": "certificates",
}


def load_json_object(path: Path, *, label: str) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise AuditContractError(f"{label}_missing:{path}") from exc
    except json.JSONDecodeError as exc:
        raise AuditContractError(f"{label}_invalid_json:{exc}") from exc
    if not isinstance(value, dict):
        raise AuditContractError(f"{label}_must_be_object")
    return value


def safe_relative_path(value: Any, *, label: str) -> Path:
    if not isinstance(value, str) or not value:
        raise AuditContractError(f"{label}_path_missing")
    pure = PurePosixPath(value)
    if pure.is_absolute() or ".." in pure.parts or not pure.parts:
        raise AuditContractError(f"{label}_path_not_relative:{value}")
    if any(part in {"", "."} for part in pure.parts):
        raise AuditContractError(f"{label}_path_not_normalized:{value}")
    return Path(*pure.parts)


def resolve_regular_file(root: Path, value: Any, *, label: str) -> Path:
    relative = safe_relative_path(value, label=label)
    candidate = root / relative
    try:
        resolved = candidate.resolve(strict=True)
    except FileNotFoundError as exc:
        raise AuditContractError(f"{label}_file_missing:{relative.as_posix()}") from exc
    try:
        resolved.relative_to(root.resolve(strict=True))
    except ValueError as exc:
        raise AuditContractError(f"{label}_path_escapes_root:{relative.as_posix()}") from exc
    if not resolved.is_file() or candidate.is_symlink():
        raise AuditContractError(f"{label}_not_regular_file:{relative.as_posix()}")
    return resolved


def require_sha256(value: Any, *, label: str) -> str:
    if not isinstance(value, str) or SHA256_RE.fullmatch(value) is None:
        raise AuditContractError(f"{label}_sha256_invalid")
    return value


def require_id(value: Any, *, label: str) -> str:
    if not isinstance(value, str) or ID_RE.fullmatch(value) is None:
        raise AuditContractError(f"{label}_id_invalid")
    return value


def require_nonempty_string(value: Any, *, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise AuditContractError(f"{label}_must_be_nonempty")
    return value.strip()


def require_string_list(value: Any, *, label: str, allow_empty: bool = False) -> tuple[str, ...]:
    if not isinstance(value, list) or (not value and not allow_empty):
        raise AuditContractError(f"{label}_must_be_nonempty_list")
    if any(not isinstance(item, str) or not item.strip() for item in value):
        raise AuditContractError(f"{label}_contains_invalid_string")
    values = tuple(item.strip() for item in value)
    if len(values) != len(set(values)):
        raise AuditContractError(f"{label}_must_be_unique")
    return values


@dataclass(frozen=True)
class PaperMetadata:
    paper_id: str
    title: str
    authors: tuple[str, ...]
    year: int
    stable_identifiers: tuple[str, ...]
    primary_source_ids: tuple[str, ...]

    @classmethod
    def from_path(cls, path: Path) -> "PaperMetadata":
        return cls.from_dict(load_json_object(path, label="paper_metadata"))

    @classmethod
    def from_dict(cls, value: Mapping[str, Any]) -> "PaperMetadata":
        if value.get("schema_version") != PAPER_METADATA_SCHEMA:
            raise AuditContractError("paper_metadata_bad_schema")
        year = value.get("year")
        if not isinstance(year, int) or year < 1000 or year > 3000:
            raise AuditContractError("paper_metadata_year_invalid")
        return cls(
            paper_id=require_id(value.get("paper_id"), label="paper"),
            title=require_nonempty_string(value.get("title"), label="paper_title"),
            authors=require_string_list(value.get("authors"), label="paper_authors"),
            year=year,
            stable_identifiers=require_string_list(
                value.get("stable_identifiers"),
                label="paper_stable_identifiers",
                allow_empty=True,
            ),
            primary_source_ids=tuple(
                require_id(item, label="primary_source")
                for item in require_string_list(
                    value.get("primary_source_ids"), label="paper_primary_source_ids"
                )
            ),
        )


@dataclass(frozen=True)
class DeclaredFile:
    object_id: str
    path: str
    sha256: str
    role: str
    source_ids: tuple[str, ...] = ()
    evidence_class: EvidenceClass = EvidenceClass.INPUT_SOURCE

    def resolve(self, corpus_root: Path, *, label: str) -> Path:
        path = resolve_regular_file(corpus_root, self.path, label=label)
        if sha256_file(path) != self.sha256:
            raise AuditContractError(f"{label}_sha256_mismatch:{self.object_id}")
        return path


@dataclass(frozen=True)
class CandidateDefinition:
    candidate_id: str
    label: str
    description: str
    source_ids: tuple[str, ...]
    artifacts: tuple[DeclaredFile, ...]


@dataclass(frozen=True)
class RuntimeOutput:
    role: str
    path: str
    evidence_class: EvidenceClass


@dataclass(frozen=True)
class RuntimeDefinition:
    mode: str
    script: str | None
    script_sha256: str | None
    arguments: tuple[str, ...]
    timeout_seconds: int
    cpu_only: bool
    environment: Mapping[str, str]
    outputs: tuple[RuntimeOutput, ...]
    certificate_path: str | None

    @property
    def replay_safe(self) -> bool:
        return self.mode == "no_run"


@dataclass(frozen=True)
class ValidationCheck:
    check_id: str
    pointer: str
    operator: str
    expected: Any
    veto: bool
    tolerance: float | None


@dataclass(frozen=True)
class ValidationDefinition:
    document: str
    checks: tuple[ValidationCheck, ...]
    primary_check_ids: tuple[str, ...]
    same_object_check_ids: tuple[str, ...]
    same_object_evidence_ids: tuple[str, ...]


@dataclass(frozen=True)
class RankingDefinition:
    mode: str
    document: str | None
    score_pointer_template: str | None
    direction: str


@dataclass(frozen=True)
class ReportDefinition:
    title: str
    summary: str
    limitations: tuple[str, ...]
    code_paths: tuple[str, ...]
    replay_mode: str
    replay_entry_point: str | None
    replay_arguments: tuple[str, ...]
    replay_outputs: tuple[str, ...]
    replay_timeout_seconds: int
    environment_contract: Mapping[str, Any]
    blocker_overturning_evidence: tuple[str, ...]


@dataclass(frozen=True)
class GateCoverage:
    gate_id: str
    status: str
    evidence_ids: tuple[str, ...]
    rationale: str


@dataclass(frozen=True)
class RunManifestDefinition:
    data_version: str
    random_seeds: tuple[int, ...] | str
    plan_file: str
    result_file: str


class ResearchRecipe:
    def __init__(self, value: Mapping[str, Any], corpus_root: Path) -> None:
        self.value = dict(value)
        self.corpus_root = corpus_root.resolve(strict=True)
        if value.get("schema_version") == LEGACY_RESEARCH_RECIPE_SCHEMA:
            raise AuditContractError("research_recipe_v1_historical_migration_required")
        if value.get("schema_version") != RESEARCH_RECIPE_SCHEMA:
            raise AuditContractError("research_recipe_bad_schema")
        self.paper_id = require_id(value.get("paper_id"), label="recipe_paper")
        contract_value = value.get("evidence_contract")
        if not isinstance(contract_value, Mapping):
            raise AuditContractError("research_recipe_evidence_contract_missing")
        self.evidence_contract = EvidenceContract.from_dict(contract_value)
        if self.evidence_contract.completion_outcome is not None:
            raise AuditContractError("research_recipe_manifest_outcome_must_be_controller_derived")
        self.sources = self._parse_sources(value.get("sources"))
        self.foundation_artifacts = self._parse_foundation(value.get("foundation_artifacts"))
        self.candidates = self._parse_candidates(value.get("candidates"))
        self.runtime = self._parse_runtime(value.get("runtime"))
        self.validation = self._parse_validation(value.get("validation"))
        self.ranking = self._parse_ranking(value.get("ranking"))
        self.report = self._parse_report(value.get("report"))
        self.gate_coverage = self._parse_gate_coverage(value.get("gate_coverage"))
        self.run_manifest = self._parse_run_manifest(value.get("run_manifest"))
        self._validate_cross_references()

    @classmethod
    def from_corpus(cls, corpus_root: Path) -> "ResearchRecipe":
        root = corpus_root.resolve(strict=True)
        return cls(load_json_object(root / RECIPE_FILENAME, label="research_recipe"), root)

    @property
    def sha256(self) -> str:
        return hashlib.sha256(canonical_json_bytes(self.value)).hexdigest()

    def _parse_sources(self, value: Any) -> tuple[DeclaredFile, ...]:
        if not isinstance(value, list) or not value:
            raise AuditContractError("research_recipe_sources_missing")
        rows = tuple(self._parse_file(row, prefix="source", source_ids=()) for row in value)
        self._require_unique((row.object_id for row in rows), "source_id")
        return rows

    def _parse_foundation(self, value: Any) -> tuple[DeclaredFile, ...]:
        if not isinstance(value, list) or not value:
            raise AuditContractError("research_recipe_foundation_missing")
        rows = tuple(self._parse_file(row, prefix="foundation") for row in value)
        self._require_unique((row.object_id for row in rows), "foundation_id")
        return rows

    def _parse_candidates(self, value: Any) -> tuple[CandidateDefinition, ...]:
        if not isinstance(value, list) or not value:
            raise AuditContractError("research_recipe_candidates_missing")
        rows: list[CandidateDefinition] = []
        for index, raw in enumerate(value):
            if not isinstance(raw, Mapping):
                raise AuditContractError(f"candidate_not_object:{index}")
            candidate_id = require_id(raw.get("candidate_id"), label="candidate")
            artifacts_value = raw.get("artifacts")
            if not isinstance(artifacts_value, list):
                raise AuditContractError(f"candidate_artifacts_not_list:{candidate_id}")
            artifacts = tuple(
                self._parse_file(item, prefix=f"candidate_{candidate_id}")
                for item in artifacts_value
            )
            rows.append(
                CandidateDefinition(
                    candidate_id=candidate_id,
                    label=require_nonempty_string(raw.get("label"), label="candidate_label"),
                    description=require_nonempty_string(
                        raw.get("description"), label="candidate_description"
                    ),
                    source_ids=tuple(
                        require_id(item, label="candidate_source")
                        for item in require_string_list(
                            raw.get("source_ids"), label="candidate_source_ids"
                        )
                    ),
                    artifacts=artifacts,
                )
            )
        result = tuple(rows)
        self._require_unique((row.candidate_id for row in result), "candidate_id")
        return result

    def _parse_file(
        self,
        raw: Any,
        *,
        prefix: str,
        source_ids: tuple[str, ...] | None = None,
    ) -> DeclaredFile:
        if not isinstance(raw, Mapping):
            raise AuditContractError(f"{prefix}_file_not_object")
        object_id = require_id(
            raw.get("source_id" if prefix == "source" else "artifact_id"),
            label=prefix,
        )
        path = safe_relative_path(raw.get("path"), label=prefix).as_posix()
        sha256 = require_sha256(raw.get("sha256"), label=prefix)
        role = require_nonempty_string(raw.get("role"), label=f"{prefix}_role")
        if source_ids is None:
            source_ids = tuple(
                require_id(item, label=f"{prefix}_source")
                for item in require_string_list(
                    raw.get("source_ids"), label=f"{prefix}_source_ids"
                )
            )
        evidence_value = raw.get("evidence_class", EvidenceClass.INPUT_SOURCE.value)
        try:
            evidence_class = EvidenceClass(evidence_value)
        except ValueError as exc:
            raise AuditContractError(f"{prefix}_evidence_class_invalid") from exc
        return DeclaredFile(object_id, path, sha256, role, source_ids, evidence_class)

    def _parse_runtime(self, value: Any) -> RuntimeDefinition:
        if not isinstance(value, Mapping):
            raise AuditContractError("research_recipe_runtime_missing")
        mode = value.get("mode")
        if mode not in {"command", "no_run"}:
            raise AuditContractError("research_recipe_runtime_mode_invalid")
        cpu_only = value.get("cpu_only")
        if cpu_only is not True:
            raise AuditContractError("research_recipe_runtime_must_be_cpu_only")
        timeout = value.get("timeout_seconds")
        if not isinstance(timeout, int) or timeout < 1 or timeout > 900:
            raise AuditContractError("research_recipe_runtime_timeout_invalid")
        environment_value = value.get("environment", {})
        if not isinstance(environment_value, Mapping) or any(
            not isinstance(key, str) or not isinstance(item, str)
            for key, item in environment_value.items()
        ):
            raise AuditContractError("research_recipe_runtime_environment_invalid")
        outputs_value = value.get("outputs", [])
        if not isinstance(outputs_value, list):
            raise AuditContractError("research_recipe_runtime_outputs_not_list")
        outputs: list[RuntimeOutput] = []
        for index, raw in enumerate(outputs_value):
            if not isinstance(raw, Mapping):
                raise AuditContractError(f"runtime_output_not_object:{index}")
            try:
                evidence_class = EvidenceClass(raw.get("evidence_class"))
            except ValueError as exc:
                raise AuditContractError(f"runtime_output_evidence_class_invalid:{index}") from exc
            if evidence_class not in {EvidenceClass.FRESH_COMPUTATION, EvidenceClass.BLOCKER_EVIDENCE}:
                raise AuditContractError(f"runtime_output_evidence_class_forbidden:{index}")
            outputs.append(
                RuntimeOutput(
                    role=require_nonempty_string(raw.get("role"), label="runtime_output_role"),
                    path=safe_relative_path(raw.get("path"), label="runtime_output").as_posix(),
                    evidence_class=evidence_class,
                )
            )
        certificate_path = value.get("certificate_path")
        arguments_value = value.get("arguments", [])
        if mode == "command":
            if value.get("trust_class") != "locally_authored":
                raise AuditContractError("command_runtime_not_locally_authored")
            script = safe_relative_path(value.get("script"), label="runtime_script").as_posix()
            script_sha256 = require_sha256(
                value.get("script_sha256"), label="runtime_script"
            )
            arguments = require_string_list(
                arguments_value, label="runtime_arguments", allow_empty=True
            )
            allowed_placeholders = {"{runtime_dir}", "{corpus_root}"}
            for argument in arguments:
                unknown = {
                    match.group(0)
                    for match in re.finditer(r"\{[^{}]+\}", argument)
                    if match.group(0) not in allowed_placeholders
                }
                if unknown:
                    raise AuditContractError("runtime_argument_placeholder_invalid")
            if not outputs:
                raise AuditContractError("research_recipe_runtime_outputs_missing")
            if certificate_path is not None:
                raise AuditContractError("command_runtime_has_no_run_certificate")
        else:
            if arguments_value not in ([], None):
                raise AuditContractError("no_run_runtime_has_arguments")
            if value.get("script") is not None or value.get("script_sha256") is not None:
                raise AuditContractError("no_run_runtime_has_script")
            script = None
            script_sha256 = None
            arguments = ()
            certificate_path = safe_relative_path(
                certificate_path, label="no_run_certificate"
            ).as_posix()
            if outputs:
                raise AuditContractError("no_run_runtime_has_outputs")
        return RuntimeDefinition(
            mode=mode,
            script=script,
            script_sha256=script_sha256,
            arguments=arguments,
            timeout_seconds=timeout,
            cpu_only=cpu_only,
            environment=dict(environment_value),
            outputs=tuple(outputs),
            certificate_path=certificate_path,
        )

    def _parse_validation(self, value: Any) -> ValidationDefinition:
        if not isinstance(value, Mapping):
            raise AuditContractError("research_recipe_validation_missing")
        document = safe_relative_path(value.get("document"), label="validation_document").as_posix()
        checks_value = value.get("checks")
        if not isinstance(checks_value, list) or (
            not checks_value and self.runtime.mode != "no_run"
        ):
            raise AuditContractError("research_recipe_validation_checks_missing")
        checks: list[ValidationCheck] = []
        for index, raw in enumerate(checks_value):
            if not isinstance(raw, Mapping):
                raise AuditContractError(f"validation_check_not_object:{index}")
            pointer = raw.get("pointer")
            if not isinstance(pointer, str) or not pointer.startswith("/"):
                raise AuditContractError(f"validation_check_pointer_invalid:{index}")
            operator = raw.get("operator")
            if operator not in POINTER_OPERATORS:
                raise AuditContractError(f"validation_check_operator_invalid:{index}")
            tolerance = raw.get("tolerance")
            if tolerance is not None and (
                not isinstance(tolerance, (int, float)) or tolerance < 0
            ):
                raise AuditContractError(f"validation_check_tolerance_invalid:{index}")
            checks.append(
                ValidationCheck(
                    check_id=require_id(raw.get("check_id"), label="validation_check"),
                    pointer=pointer,
                    operator=operator,
                    expected=raw.get("expected"),
                    veto=raw.get("veto") is True,
                    tolerance=None if tolerance is None else float(tolerance),
                )
            )
        result = tuple(checks)
        self._require_unique((row.check_id for row in result), "validation_check_id")
        if self.runtime.mode != "no_run" and not any(row.veto for row in result):
            raise AuditContractError("research_recipe_validation_veto_missing")
        primary_check_ids = tuple(
            require_id(item, label="primary_check")
            for item in require_string_list(
                value.get("primary_check_ids", []),
                label="validation_primary_check_ids",
                allow_empty=self.runtime.mode == "no_run",
            )
        )
        same_object_check_ids = tuple(
            require_id(item, label="same_object_check")
            for item in require_string_list(
                value.get("same_object_check_ids", []),
                label="validation_same_object_check_ids",
                allow_empty=True,
            )
        )
        same_object_evidence_ids = tuple(
            require_id(item, label="same_object_evidence")
            for item in require_string_list(
                value.get("same_object_evidence_ids", []),
                label="validation_same_object_evidence_ids",
                allow_empty=True,
            )
        )
        check_ids = {row.check_id for row in result}
        if not set(primary_check_ids) <= check_ids:
            raise AuditContractError("validation_primary_check_unknown")
        if not set(same_object_check_ids) <= check_ids:
            raise AuditContractError("validation_same_object_check_unknown")
        if set(primary_check_ids) & set(same_object_check_ids):
            raise AuditContractError("validation_same_object_checks_must_be_distinct")
        return ValidationDefinition(
            document,
            result,
            primary_check_ids,
            same_object_check_ids,
            same_object_evidence_ids,
        )

    def _parse_ranking(self, value: Any) -> RankingDefinition:
        if not isinstance(value, Mapping):
            raise AuditContractError("research_recipe_ranking_missing")
        mode = value.get("mode", "runtime_metric")
        if mode not in {"runtime_metric", "declared_order"}:
            raise AuditContractError("ranking_mode_invalid")
        direction = value.get("direction")
        if direction not in {"minimize", "maximize"}:
            raise AuditContractError("ranking_direction_invalid")
        if mode == "runtime_metric":
            document = safe_relative_path(
                value.get("document"), label="ranking_document"
            ).as_posix()
            template = require_nonempty_string(
                value.get("score_pointer_template"), label="ranking_score_pointer_template"
            )
            if "{candidate_id}" not in template or not template.startswith("/"):
                raise AuditContractError("ranking_score_pointer_template_invalid")
        else:
            document = None
            template = None
        if self.runtime.mode == "no_run" and mode != "declared_order":
            raise AuditContractError("no_run_ranking_must_use_declared_order")
        return RankingDefinition(mode, document, template, direction)

    def _parse_report(self, value: Any) -> ReportDefinition:
        if not isinstance(value, Mapping):
            raise AuditContractError("research_recipe_report_missing")
        code_paths = tuple(
            safe_relative_path(item, label="report_code").as_posix()
            for item in require_string_list(value.get("code_paths"), label="report_code_paths")
        )
        replay = value.get("replay")
        if not isinstance(replay, Mapping):
            raise AuditContractError("research_recipe_report_replay_missing")
        replay_mode = replay.get("mode")
        if replay_mode not in {"command", "no_run"}:
            raise AuditContractError("report_replay_mode_invalid")
        replay_timeout = replay.get("timeout_seconds", 60)
        if not isinstance(replay_timeout, int) or replay_timeout < 1 or replay_timeout > 900:
            raise AuditContractError("report_replay_timeout_invalid")
        if replay_mode == "command":
            replay_entry_point = safe_relative_path(
                replay.get("entry_point"), label="report_replay_entry_point"
            ).as_posix()
            if replay_entry_point not in code_paths:
                raise AuditContractError("report_replay_entry_point_not_packaged")
            replay_arguments = require_string_list(
                replay.get("arguments", []), label="report_replay_arguments", allow_empty=True
            )
            for argument in replay_arguments:
                if "{" in argument and argument != "{package_output}":
                    raise AuditContractError("report_replay_argument_placeholder_invalid")
            replay_outputs = tuple(
                safe_relative_path(item, label="report_replay_output").as_posix()
                for item in require_string_list(
                    replay.get("outputs"), label="report_replay_outputs"
                )
            )
        else:
            replay_entry_point = None
            replay_arguments = ()
            replay_outputs = ()
        environment_contract = value.get("environment_contract")
        if not isinstance(environment_contract, Mapping):
            raise AuditContractError("research_recipe_report_environment_contract_missing")
        python_version = require_nonempty_string(
            environment_contract.get("python_version"),
            label="report_environment_python_version",
        )
        dependencies = require_string_list(
            environment_contract.get("dependencies"),
            label="report_environment_dependencies",
            allow_empty=True,
        )
        cpu_only = environment_contract.get("cpu_only")
        if cpu_only is not True:
            raise AuditContractError("report_environment_must_be_cpu_only")
        return ReportDefinition(
            title=require_nonempty_string(value.get("title"), label="report_title"),
            summary=require_nonempty_string(value.get("summary"), label="report_summary"),
            limitations=require_string_list(
                value.get("limitations"), label="report_limitations"
            ),
            code_paths=code_paths,
            replay_mode=replay_mode,
            replay_entry_point=replay_entry_point,
            replay_arguments=replay_arguments,
            replay_outputs=replay_outputs,
            replay_timeout_seconds=replay_timeout,
            environment_contract={
                "python_version": python_version,
                "dependencies": dependencies,
                "cpu_only": True,
            },
            blocker_overturning_evidence=require_string_list(
                value.get("blocker_overturning_evidence"),
                label="report_blocker_overturning_evidence",
            ),
        )

    def _parse_gate_coverage(self, value: Any) -> tuple[GateCoverage, ...]:
        if not isinstance(value, list):
            raise AuditContractError("research_recipe_gate_coverage_missing")
        rows: list[GateCoverage] = []
        for index, raw in enumerate(value):
            if not isinstance(raw, Mapping):
                raise AuditContractError(f"gate_coverage_not_object:{index}")
            gate_id = require_nonempty_string(raw.get("gate_id"), label="gate_coverage_gate")
            if gate_id not in MISSION_GATE_IDS:
                raise AuditContractError(f"gate_coverage_unknown_gate:{gate_id}")
            status = raw.get("status")
            if status not in {"applicable", "not_applicable"}:
                raise AuditContractError(f"gate_coverage_status_invalid:{gate_id}")
            evidence_ids = tuple(
                require_id(item, label="gate_evidence")
                for item in require_string_list(
                    raw.get("evidence_ids"),
                    label="gate_coverage_evidence_ids",
                )
            )
            rationale = require_nonempty_string(
                raw.get("rationale"), label="gate_coverage_rationale"
            )
            rows.append(GateCoverage(gate_id, status, evidence_ids, rationale))
        if tuple(row.gate_id for row in rows) != MISSION_GATE_IDS:
            raise AuditContractError("gate_coverage_order_or_inventory_invalid")
        return tuple(rows)

    def _parse_run_manifest(self, value: Any) -> RunManifestDefinition:
        if not isinstance(value, Mapping):
            raise AuditContractError("research_recipe_run_manifest_missing")
        seeds_value = value.get("random_seeds")
        if isinstance(seeds_value, str):
            random_seeds: tuple[int, ...] | str = require_nonempty_string(
                seeds_value, label="run_manifest_random_seeds"
            )
        elif isinstance(seeds_value, list) and seeds_value and all(
            isinstance(item, int) and item >= 0 for item in seeds_value
        ):
            if len(seeds_value) != len(set(seeds_value)):
                raise AuditContractError("run_manifest_random_seeds_duplicate")
            random_seeds = tuple(seeds_value)
        else:
            raise AuditContractError("run_manifest_random_seeds_invalid")
        return RunManifestDefinition(
            data_version=require_nonempty_string(
                value.get("data_version"), label="run_manifest_data_version"
            ),
            random_seeds=random_seeds,
            plan_file=safe_relative_path(
                value.get("plan_file"), label="run_manifest_plan"
            ).as_posix(),
            result_file=safe_relative_path(
                value.get("result_file"), label="run_manifest_result"
            ).as_posix(),
        )

    def _validate_cross_references(self) -> None:
        source_ids = {row.object_id for row in self.sources}
        if not source_ids:
            raise AuditContractError("research_recipe_source_inventory_empty")
        for row in self.sources:
            row.resolve(self.corpus_root, label="source")
        for row in self.foundation_artifacts:
            if not set(row.source_ids) <= source_ids:
                raise AuditContractError(f"foundation_unknown_source:{row.object_id}")
            path = row.resolve(self.corpus_root, label="foundation")
            self._validate_foundation_semantics(row, path)
        foundation_by_id = {row.object_id: row for row in self.foundation_artifacts}
        if not set(self.validation.same_object_evidence_ids) <= set(foundation_by_id):
            raise AuditContractError("validation_same_object_evidence_unknown")
        if any(
            foundation_by_id[evidence_id].role != "same_object_evidence"
            for evidence_id in self.validation.same_object_evidence_ids
        ):
            raise AuditContractError("validation_same_object_evidence_role_invalid")
        if bool(self.validation.same_object_check_ids) != bool(
            self.validation.same_object_evidence_ids
        ):
            raise AuditContractError("validation_same_object_contract_incomplete")
        for candidate in self.candidates:
            if not set(candidate.source_ids) <= source_ids:
                raise AuditContractError(f"candidate_unknown_source:{candidate.candidate_id}")
            for artifact in candidate.artifacts:
                if artifact.source_ids and not set(artifact.source_ids) <= source_ids:
                    raise AuditContractError(
                        f"candidate_artifact_unknown_source:{candidate.candidate_id}"
                    )
                artifact.resolve(self.corpus_root, label="candidate_artifact")
        if self.runtime.mode == "no_run":
            resolve_regular_file(
                self.corpus_root,
                self.runtime.certificate_path,
                label="no_run_certificate",
            )
        else:
            script = resolve_regular_file(
                self.corpus_root, self.runtime.script, label="runtime_script"
            )
            if script.suffix != ".py":
                raise AuditContractError("runtime_script_must_be_python")
            if sha256_file(script) != self.runtime.script_sha256:
                raise AuditContractError("runtime_script_sha256_mismatch")
        for code_path in self.report.code_paths:
            resolve_regular_file(self.corpus_root, code_path, label="report_code")
        if self.runtime.mode == "command" and self.report.replay_mode == "command":
            runtime_output_paths = {row.path for row in self.runtime.outputs}
            if set(self.report.replay_outputs) != runtime_output_paths:
                raise AuditContractError("report_replay_runtime_output_binding_mismatch")
        check_ids = {row.check_id for row in self.validation.checks}
        veto_check_ids = {row.check_id for row in self.validation.checks if row.veto}
        explanatory_check_ids = check_ids - veto_check_ids
        required_controller_vetoes = (
            {"runtime_not_executed"}
            if self.runtime.mode == "no_run"
            else {"runtime_failed", "runtime_timeout"}
        )
        declared_vetoes = set(self.evidence_contract.veto_diagnostics)
        if declared_vetoes != veto_check_ids | required_controller_vetoes:
            raise AuditContractError("evidence_contract_veto_binding_mismatch")
        if set(self.evidence_contract.explanatory_diagnostics) != explanatory_check_ids:
            raise AuditContractError("evidence_contract_explanatory_binding_mismatch")
        if set(self.evidence_contract.artifact_roles) != MANIFEST_REQUIRED_ARTIFACT_ROLES:
            raise AuditContractError("evidence_contract_artifact_role_binding_mismatch")
        declared_ids = {
            *(row.object_id for row in self.sources),
            *(row.object_id for row in self.foundation_artifacts),
            *(candidate.candidate_id for candidate in self.candidates),
            *(artifact.object_id for candidate in self.candidates for artifact in candidate.artifacts),
            *(row.check_id for row in self.validation.checks),
            *(row.role for row in self.runtime.outputs),
            *(Path(path).name for path in self.report.code_paths),
            *({"no_run_certificate"} if self.runtime.mode == "no_run" else set()),
        }
        for row in self.gate_coverage:
            if not set(row.evidence_ids) <= declared_ids:
                raise AuditContractError(f"gate_coverage_unknown_evidence:{row.gate_id}")
            if row.status == "not_applicable":
                certificate_ids = {
                    artifact.object_id
                    for artifact in self.foundation_artifacts
                    if artifact.role == "not_applicable_certificate"
                }
                if self.runtime.mode == "no_run":
                    certificate_ids.add("no_run_certificate")
                if not set(row.evidence_ids) & certificate_ids:
                    raise AuditContractError(
                        f"gate_coverage_not_applicable_certificate_missing:{row.gate_id}"
                    )
        foundation_roles = {row.role for row in self.foundation_artifacts}
        coverage = {row.gate_id: row for row in self.gate_coverage}
        for gate_id, required_roles in FOUNDATION_GATE_ROLE_REQUIREMENTS.items():
            row = coverage[gate_id]
            if row.status == "applicable" and not required_roles <= foundation_roles:
                missing = ",".join(sorted(required_roles - foundation_roles))
                raise AuditContractError(f"gate_coverage_missing_semantic_roles:{gate_id}:{missing}")
        if coverage["executable_model_gate"].status == "applicable" and self.runtime.mode != "command":
            raise AuditContractError("executable_model_gate_requires_command_runtime")
        if coverage["synthetic_validation_gate"].status == "applicable" and not self.validation.checks:
            raise AuditContractError("synthetic_validation_gate_requires_checks")

    @staticmethod
    def _require_unique(values: Any, label: str) -> None:
        rows = tuple(values)
        if len(rows) != len(set(rows)):
            raise AuditContractError(f"research_recipe_{label}_duplicate")

    @staticmethod
    def _validate_foundation_semantics(row: DeclaredFile, path: Path) -> None:
        if row.role in {"technical_reading", "source_derivation"}:
            if len(path.read_text(encoding="utf-8").strip()) < 20:
                raise AuditContractError(f"foundation_semantic_payload_too_thin:{row.role}")
            return
        required_field = STRUCTURED_FOUNDATION_ROLE_FIELDS.get(row.role)
        if required_field is None:
            return
        value = load_json_object(path, label=f"foundation_{row.role}")
        rows = value.get(required_field)
        if not isinstance(rows, list) or not rows:
            raise AuditContractError(
                f"foundation_semantic_payload_missing:{row.role}:{required_field}"
            )
        if row.role == "same_object_evidence":
            required = {"object_id", "source_location", "identity_basis"}
            for item in rows:
                if not isinstance(item, Mapping) or any(
                    not isinstance(item.get(field), str) or not item[field].strip()
                    for field in required
                ):
                    raise AuditContractError("foundation_same_object_evidence_invalid")
        if row.role == "scientific_findings":
            if value.get("schema_version") != "audit_scientific_findings.v1":
                raise AuditContractError("foundation_scientific_findings_bad_schema")
            allowed_severity = {"critical", "high", "medium", "low"}
            allowed_verdicts = {
                "correct",
                "wrong relative to target",
                "unsupported",
                "not checked",
            }
            seen_ids: set[str] = set()
            for index, item in enumerate(rows):
                if not isinstance(item, Mapping):
                    raise AuditContractError(
                        f"foundation_scientific_finding_not_object:{index}"
                    )
                finding_id_value = item.get("finding_id")
                if (
                    not isinstance(finding_id_value, str)
                    or FINDING_ID_RE.fullmatch(finding_id_value) is None
                ):
                    raise AuditContractError("scientific_finding_id_invalid")
                finding_id = finding_id_value
                if finding_id in seen_ids:
                    raise AuditContractError(
                        f"foundation_scientific_finding_duplicate:{finding_id}"
                    )
                seen_ids.add(finding_id)
                if item.get("severity") not in allowed_severity:
                    raise AuditContractError(
                        f"foundation_scientific_finding_severity_invalid:{finding_id}"
                    )
                if item.get("verdict") not in allowed_verdicts:
                    raise AuditContractError(
                        f"foundation_scientific_finding_verdict_invalid:{finding_id}"
                    )
                for field in (
                    "source_anchor",
                    "claimed_target",
                    "computed_quantity",
                    "consequence",
                    "discriminating_check",
                    "nonclaim_boundary",
                ):
                    if not isinstance(item.get(field), str) or not item[field].strip():
                        raise AuditContractError(
                            f"foundation_scientific_finding_field_missing:{finding_id}:{field}"
                        )
        if row.role == "semantic_audit_packets":
            if value.get("schema_version") != "audit_semantic_audit_packets.v1":
                raise AuditContractError("foundation_semantic_packets_bad_schema")
            allowed_kinds = {
                "parameter",
                "protocol",
                "dependency",
                "output_assembly",
                "temporal",
                "assumption",
            }
            allowed_statuses = {"mismatch", "match", "unsupported", "not_checked"}
            allowed_evidence = {
                "diagnostic_only",
                "fresh_computation",
                "backend_certificate",
            }
            seen_ids: set[str] = set()
            for index, item in enumerate(rows):
                if not isinstance(item, Mapping):
                    raise AuditContractError(
                        f"foundation_semantic_packet_not_object:{index}"
                    )
                packet_id = item.get("packet_id")
                if (
                    not isinstance(packet_id, str)
                    or FINDING_ID_RE.fullmatch(packet_id) is None
                ):
                    raise AuditContractError("semantic_packet_id_invalid")
                if packet_id in seen_ids:
                    raise AuditContractError(
                        f"semantic_packet_duplicate:{packet_id}"
                    )
                seen_ids.add(packet_id)
                if item.get("kind") not in allowed_kinds:
                    raise AuditContractError(
                        f"semantic_packet_kind_invalid:{packet_id}"
                    )
                if item.get("status") not in allowed_statuses:
                    raise AuditContractError(
                        f"semantic_packet_status_invalid:{packet_id}"
                    )
                if item.get("evidence_class") not in allowed_evidence:
                    raise AuditContractError(
                        f"semantic_packet_evidence_invalid:{packet_id}"
                    )
                for field in (
                    "source_anchor",
                    "code_anchor",
                    "claimed_target",
                    "computed_quantity",
                    "diagnostic",
                    "nonclaim_boundary",
                ):
                    if not isinstance(item.get(field), str) or not item[field].strip():
                        raise AuditContractError(
                            f"semantic_packet_field_missing:{packet_id}:{field}"
                        )
                witness_checks = item.get("witness_checks", [])
                if not isinstance(witness_checks, list):
                    raise AuditContractError(
                        f"semantic_packet_witness_checks_invalid:{packet_id}"
                    )
                for witness_index, witness in enumerate(witness_checks):
                    if not isinstance(witness, Mapping):
                        raise AuditContractError(
                            f"semantic_packet_witness_not_object:{packet_id}:{witness_index}"
                        )
                    require_id(
                        witness.get("witness_id"),
                        label=f"semantic_packet_witness:{packet_id}",
                    )
                    safe_relative_path(
                        witness.get("path"),
                        label=f"semantic_packet_witness:{packet_id}",
                    )
                    start_line = witness.get("start_line")
                    end_line = witness.get("end_line")
                    if (
                        not isinstance(start_line, int)
                        or not isinstance(end_line, int)
                        or start_line < 1
                        or end_line < start_line
                    ):
                        raise AuditContractError(
                            f"semantic_packet_witness_lines_invalid:{packet_id}"
                        )
                    required_literals = witness.get("required_literals", [])
                    forbidden_literals = witness.get("forbidden_literals", [])
                    for name, values in (
                        ("required", required_literals),
                        ("forbidden", forbidden_literals),
                    ):
                        if not isinstance(values, list) or any(
                            not isinstance(value, str) or not value
                            for value in values
                        ):
                            raise AuditContractError(
                                f"semantic_packet_witness_{name}_invalid:{packet_id}"
                            )
                    if not required_literals and not forbidden_literals:
                        raise AuditContractError(
                            f"semantic_packet_witness_empty:{packet_id}"
                        )
        if row.role == "reviewer_readback" and value.get("status") not in {
            "accepted",
            "accepted_with_limits",
        }:
            raise AuditContractError("foundation_reviewer_readback_not_accepted")


def load_paper_and_recipe(
    paper_path: Path,
    corpus_root: Path,
) -> tuple[PaperMetadata, ResearchRecipe]:
    paper = PaperMetadata.from_path(paper_path.resolve(strict=True))
    recipe = ResearchRecipe.from_corpus(corpus_root)
    if paper.paper_id != recipe.paper_id:
        raise AuditContractError("paper_recipe_identity_mismatch")
    source_ids = {row.object_id for row in recipe.sources}
    if not set(paper.primary_source_ids) <= source_ids:
        raise AuditContractError("paper_primary_source_not_in_recipe")
    return paper, recipe
