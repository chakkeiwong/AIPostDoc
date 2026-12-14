from __future__ import annotations

import hashlib
import json
import math
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import textwrap
from typing import Any, Mapping

from aipostdoc.audit.contracts import ProducedArtifact, StageRequest, StageResult
from aipostdoc.audit.domain import (
    AuditContractError,
    EvidenceClass,
    FailureClass,
    ScientificOutcome,
    WorkflowStage,
)
from aipostdoc.audit.recipe import (
    ResearchRecipe,
    ValidationCheck,
    load_json_object,
    resolve_regular_file,
)
from aipostdoc.audit.store import AuditRunStore, canonical_json_bytes, sha256_file
from aipostdoc.audit.semantic_packets import evaluate_semantic_packets


def _write_json(path: Path, value: Mapping[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(canonical_json_bytes(dict(value)))


def _write_text(path: Path, value: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(value.rstrip() + "\n", encoding="utf-8")


def _workspace(request: StageRequest, name: str) -> Path:
    root = Path(request.run_root).resolve(strict=True) / "workspace" / request.stage.value
    root.mkdir(parents=True, exist_ok=True)
    return root / name


def _artifact(
    path: Path,
    *,
    role: str,
    evidence_class: EvidenceClass,
    validator_ids: tuple[str, ...],
    supported: tuple[str, ...] = (),
    forbidden: tuple[str, ...] = (),
) -> ProducedArtifact:
    return ProducedArtifact(
        role=role,
        source_path=str(path),
        evidence_class=evidence_class,
        validator_ids=validator_ids,
        claims_supported=supported,
        claims_forbidden=forbidden,
    )


def _accepted(
    request: StageRequest,
    *,
    adapter_id: str,
    artifacts: tuple[ProducedArtifact, ...],
    diagnostics: Mapping[str, Any],
    uncertainty: tuple[str, ...] = (),
    next_action: str,
) -> StageResult:
    if not artifacts:
        raise AuditContractError("manifest_adapter_accepted_without_artifacts")
    return StageResult(
        request_id=request.request_id,
        adapter_id=adapter_id,
        stage=request.stage,
        status="accepted",
        artifacts=artifacts,
        diagnostics=dict(diagnostics),
        vetoes=(),
        uncertainty=uncertainty,
        nonclaims=request.evidence_contract.nonclaims,
        next_action=next_action,
    )


class ManifestAdapter:
    replay_safe = True

    def __init__(self, recipe: ResearchRecipe) -> None:
        self.recipe = recipe

    def _assert_request(self, request: StageRequest, expected: WorkflowStage) -> None:
        if request.stage != expected:
            raise AuditContractError("manifest_adapter_stage_mismatch")
        if request.paper_id != self.recipe.paper_id:
            raise AuditContractError("manifest_adapter_paper_mismatch")
        if request.evidence_contract.to_dict() != self.recipe.evidence_contract.to_dict():
            raise AuditContractError("manifest_adapter_evidence_contract_mismatch")


class ManifestIntakeAdapter(ManifestAdapter):
    adapter_id = "manifest_intake_v1"

    def execute(self, request: StageRequest) -> StageResult:
        self._assert_request(request, WorkflowStage.INTAKE)
        paper_snapshot = Path(request.run_root) / "inputs" / "paper.json"
        recipe_snapshot = Path(request.run_root) / "inputs" / "audit_recipe.json"
        if not paper_snapshot.is_file() or not recipe_snapshot.is_file():
            raise AuditContractError("manifest_intake_snapshots_missing")
        receipt = _workspace(request, "intake_receipt.json")
        _write_json(
            receipt,
            {
                "schema_version": "audit_manifest_intake_receipt.v1",
                "paper_id": request.paper_id,
                "paper_title": request.paper_title,
                "paper_sha256": sha256_file(paper_snapshot),
                "recipe_sha256": sha256_file(recipe_snapshot),
                "source_count": len(self.recipe.sources),
                "candidate_count": len(self.recipe.candidates),
                "runtime_mode": self.recipe.runtime.mode,
                "evidence_contract": request.evidence_contract.to_dict(),
            },
        )
        artifacts = [
            _artifact(
                paper_snapshot,
                role="paper_metadata_snapshot",
                evidence_class=EvidenceClass.INPUT_SOURCE,
                validator_ids=("paper_metadata_v1",),
                forbidden=("paper_correctness",),
            ),
            _artifact(
                recipe_snapshot,
                role="research_recipe_snapshot",
                evidence_class=EvidenceClass.INPUT_SOURCE,
                validator_ids=("research_recipe_v2",),
                forbidden=("scientific_truth",),
            ),
            _artifact(
                receipt,
                role="intake_receipt",
                evidence_class=EvidenceClass.DIAGNOSTIC_ONLY,
                validator_ids=("manifest_intake_v1",),
            ),
        ]
        repair_root = Path(request.run_root) / "inputs" / "repair_parent"
        if repair_root.is_dir():
            for name in ("manifest.json", "state.json", "events.jsonl", "artifacts.jsonl"):
                artifacts.append(
                    _artifact(
                        repair_root / name,
                        role=f"repair_parent_{Path(name).stem}_snapshot",
                        evidence_class=EvidenceClass.BLOCKER_EVIDENCE,
                        validator_ids=("manifest_repair_parent_snapshot_v1",),
                    )
                )
        reviewed_root = Path(request.run_root) / "inputs" / "reviewed_candidate"
        if reviewed_root.is_dir():
            reviewed_rows = (
                (
                    reviewed_root / "reviewed_recipe_candidate.json",
                    "reviewed_recipe_candidate_snapshot",
                    EvidenceClass.REVIEWED_EXISTING_EVIDENCE,
                ),
                (
                    reviewed_root / "manifest.json",
                    "reviewed_recipe_candidate_manifest",
                    EvidenceClass.DIAGNOSTIC_ONLY,
                ),
                (
                    reviewed_root / "static_validation.json",
                    "reviewed_recipe_static_validation",
                    EvidenceClass.DIAGNOSTIC_ONLY,
                ),
                (
                    reviewed_root / "inputs" / "review.json",
                    "declared_scientific_review_snapshot",
                    EvidenceClass.REVIEWED_EXISTING_EVIDENCE,
                ),
                (
                    reviewed_root / "inputs" / "draft_manifest.json",
                    "l2_draft_manifest_snapshot",
                    EvidenceClass.DIAGNOSTIC_ONLY,
                ),
                (
                    reviewed_root / "inputs" / "draft_state.json",
                    "l2_draft_state_snapshot",
                    EvidenceClass.DIAGNOSTIC_ONLY,
                ),
            )
            for path, role, evidence_class in reviewed_rows:
                artifacts.append(
                    _artifact(
                        path,
                        role=role,
                        evidence_class=evidence_class,
                        validator_ids=("reviewed_recipe_candidate_v1",),
                        forbidden=("universal_scientific_correctness", "automatic_l3"),
                    )
                )
        return _accepted(
            request,
            adapter_id=self.adapter_id,
            artifacts=tuple(artifacts),
            diagnostics={"source_count": len(self.recipe.sources)},
            next_action="prepare_corpus",
        )


class ManifestCorpusAdapter(ManifestAdapter):
    adapter_id = "manifest_corpus_v1"

    def execute(self, request: StageRequest) -> StageResult:
        self._assert_request(request, WorkflowStage.CORPUS_READY)
        artifacts: list[ProducedArtifact] = []
        inventory: list[dict[str, Any]] = []
        for source in self.recipe.sources:
            path = source.resolve(self.recipe.corpus_root, label="source")
            inventory.append(
                {
                    "source_id": source.object_id,
                    "path": source.path,
                    "sha256": source.sha256,
                    "role": source.role,
                }
            )
            artifacts.append(
                _artifact(
                    path,
                    role=f"source:{source.object_id}:{source.role}",
                    evidence_class=EvidenceClass.INPUT_SOURCE,
                    validator_ids=("declared_source_sha256_v1",),
                    forbidden=("source_claims_beyond_declared_role",),
                )
            )
        manifest = _workspace(request, "corpus_inventory.json")
        _write_json(
            manifest,
            {
                "schema_version": "audit_corpus_inventory.v1",
                "paper_id": request.paper_id,
                "sources": inventory,
                "accepted": True,
            },
        )
        artifacts.append(
            _artifact(
                manifest,
                role="corpus_inventory",
                evidence_class=EvidenceClass.DIAGNOSTIC_ONLY,
                validator_ids=("corpus_inventory_v1",),
            )
        )
        return _accepted(
            request,
            adapter_id=self.adapter_id,
            artifacts=tuple(artifacts),
            diagnostics={"source_count": len(inventory)},
            next_action="validate_foundation",
        )


class ManifestFoundationAdapter(ManifestAdapter):
    adapter_id = "manifest_foundation_v1"

    def execute(self, request: StageRequest) -> StageResult:
        self._assert_request(request, WorkflowStage.FOUNDATION_READY)
        artifacts: list[ProducedArtifact] = []
        rows: list[dict[str, Any]] = []
        for declared in self.recipe.foundation_artifacts:
            path = declared.resolve(self.recipe.corpus_root, label="foundation")
            rows.append(
                {
                    "artifact_id": declared.object_id,
                    "role": declared.role,
                    "source_ids": list(declared.source_ids),
                    "sha256": declared.sha256,
                }
            )
            artifacts.append(
                _artifact(
                    path,
                    role=f"foundation:{declared.object_id}:{declared.role}",
                    evidence_class=declared.evidence_class,
                    validator_ids=("foundation_source_binding_v1",),
                    forbidden=("derivation_correctness_beyond_declared_evidence",),
                )
            )
        receipt = _workspace(request, "foundation_receipt.json")
        _write_json(
            receipt,
            {
                "schema_version": "audit_foundation_receipt.v1",
                "paper_id": request.paper_id,
                "accepted": True,
                "artifacts": rows,
            },
        )
        artifacts.append(
            _artifact(
                receipt,
                role="foundation_receipt",
                evidence_class=EvidenceClass.DIAGNOSTIC_ONLY,
                validator_ids=("foundation_source_binding_v1",),
            )
        )
        return _accepted(
            request,
            adapter_id=self.adapter_id,
            artifacts=tuple(artifacts),
            diagnostics={"foundation_artifact_count": len(rows)},
            next_action="prepare_candidates",
        )


class ManifestCandidatesAdapter(ManifestAdapter):
    adapter_id = "manifest_candidates_v1"

    def execute(self, request: StageRequest) -> StageResult:
        self._assert_request(request, WorkflowStage.CANDIDATES_READY)
        artifacts: list[ProducedArtifact] = []
        rows: list[dict[str, Any]] = []
        for candidate in self.recipe.candidates:
            candidate_artifacts: list[dict[str, Any]] = []
            for declared in candidate.artifacts:
                path = declared.resolve(self.recipe.corpus_root, label="candidate_artifact")
                candidate_artifacts.append(
                    {
                        "artifact_id": declared.object_id,
                        "role": declared.role,
                        "sha256": declared.sha256,
                    }
                )
                artifacts.append(
                    _artifact(
                        path,
                        role=(
                            f"candidate:{candidate.candidate_id}:"
                            f"{declared.object_id}:{declared.role}"
                        ),
                        evidence_class=declared.evidence_class,
                        validator_ids=("candidate_source_binding_v1",),
                        forbidden=("candidate_correctness", "candidate_promotion"),
                    )
                )
            rows.append(
                {
                    "candidate_id": candidate.candidate_id,
                    "label": candidate.label,
                    "description": candidate.description,
                    "source_ids": list(candidate.source_ids),
                    "artifacts": candidate_artifacts,
                }
            )
        registry = _workspace(request, "candidate_registry.json")
        _write_json(
            registry,
            {
                "schema_version": "audit_candidate_registry.v1",
                "paper_id": request.paper_id,
                "candidate_count": len(rows),
                "candidates": rows,
            },
        )
        artifacts.append(
            _artifact(
                registry,
                role="candidate_registry",
                evidence_class=EvidenceClass.DIAGNOSTIC_ONLY,
                validator_ids=("candidate_registry_v1",),
                forbidden=("candidate_promotion",),
            )
        )
        return _accepted(
            request,
            adapter_id=self.adapter_id,
            artifacts=tuple(artifacts),
            diagnostics={"candidate_count": len(rows)},
            uncertainty=("candidate_ranking_not_yet_evaluated",),
            next_action="execute_declared_runtime",
        )


class ManifestRuntimeAdapter(ManifestAdapter):
    adapter_id = "manifest_runtime_v1"

    def __init__(self, recipe: ResearchRecipe) -> None:
        super().__init__(recipe)
        self.replay_safe = recipe.runtime.replay_safe

    def execute(self, request: StageRequest) -> StageResult:
        self._assert_request(request, WorkflowStage.EXECUTION_READY)
        if self.recipe.runtime.mode == "no_run":
            certificate = resolve_regular_file(
                self.recipe.corpus_root,
                self.recipe.runtime.certificate_path,
                label="no_run_certificate",
            )
            blocker_evidence = _load_no_run_classification(
                certificate,
                candidate_ids={candidate.candidate_id for candidate in self.recipe.candidates},
            )
            runtime_dir = Path(request.run_root) / "workspace" / "runtime"
            runtime_dir.mkdir(parents=True, exist_ok=True)
            receipt = runtime_dir / "runtime_receipt.json"
            _write_json(
                receipt,
                {
                    "schema_version": "audit_runtime_receipt.v1",
                    "mode": "no_run",
                    "certificate_sha256": sha256_file(certificate),
                    "process_count": 0,
                    "accepted": False,
                    "vetoes": ["runtime_not_executed"],
                    **blocker_evidence,
                },
            )
            return StageResult(
                request_id=request.request_id,
                adapter_id=self.adapter_id,
                stage=request.stage,
                status=(
                    "scientific_blocker"
                    if blocker_evidence["failure_class"]
                    == FailureClass.TRUE_SCIENTIFIC_BLOCKER.value
                    else "diagnostic_failure"
                ),
                artifacts=(
                    _artifact(
                        certificate,
                        role="no_run_certificate",
                        evidence_class=EvidenceClass.BLOCKER_EVIDENCE,
                        validator_ids=("no_run_certificate_v1",),
                        forbidden=("runtime_executed",),
                    ),
                    _artifact(
                        receipt,
                        role="runtime_receipt",
                        evidence_class=EvidenceClass.DIAGNOSTIC_ONLY,
                        validator_ids=("manifest_runtime_v1",),
                    ),
                ),
                diagnostics={
                    "mode": "no_run",
                    "process_count": 0,
                    "failure_class": blocker_evidence["failure_class"],
                },
                vetoes=("runtime_not_executed",),
                uncertainty=("runtime_not_executed",),
                nonclaims=request.evidence_contract.nonclaims,
                next_action="validate_no_run_evidence",
            )

        runtime_dir = Path(request.run_root) / "workspace" / "runtime"
        runtime_dir.mkdir(parents=True, exist_ok=True)
        if any(runtime_dir.iterdir()):
            raise FileExistsError("manifest_runtime_directory_must_be_empty")
        script = resolve_regular_file(
            self.recipe.corpus_root, self.recipe.runtime.script, label="runtime_script"
        )
        if sha256_file(script) != self.recipe.runtime.script_sha256:
            raise AuditContractError("runtime_script_sha256_mismatch")
        replacements = {
            "{runtime_dir}": str(runtime_dir),
            "{corpus_root}": str(self.recipe.corpus_root),
        }
        arguments = tuple(
            _replace_placeholders(argument, replacements)
            for argument in self.recipe.runtime.arguments
        )
        argv = (sys.executable, str(script), *arguments)
        environment = os.environ.copy()
        environment.update(self.recipe.runtime.environment)
        if self.recipe.runtime.cpu_only:
            environment["CUDA_VISIBLE_DEVICES"] = "-1"
        try:
            completed = subprocess.run(
                argv,
                cwd=self.recipe.corpus_root,
                env=environment,
                capture_output=True,
                text=True,
                timeout=self.recipe.runtime.timeout_seconds,
                check=False,
            )
        except subprocess.TimeoutExpired as exc:
            completed = None
            captured_stdout = exc.stdout or ""
            captured_stderr = exc.stderr or ""
        else:
            captured_stdout = completed.stdout
            captured_stderr = completed.stderr
        stdout_path = runtime_dir / "process_stdout.txt"
        stderr_path = runtime_dir / "process_stderr.txt"
        _write_text(stdout_path, captured_stdout)
        _write_text(stderr_path, captured_stderr)
        receipt = runtime_dir / "runtime_receipt.json"
        output_rows: list[dict[str, Any]] = []
        output_artifacts: list[ProducedArtifact] = []
        runtime_veto = None
        if completed is None:
            runtime_veto = "runtime_timeout"
            returncode = None
        else:
            returncode = completed.returncode
            if completed.returncode != 0:
                runtime_veto = "runtime_failed"
        if runtime_veto is not None:
            _write_json(
                receipt,
                {
                    "schema_version": "audit_runtime_receipt.v1",
                    "mode": "command",
                    "accepted": False,
                    "argv": list(argv),
                    "returncode": returncode,
                    "cpu_only": True,
                    "timeout_seconds": self.recipe.runtime.timeout_seconds,
                    "vetoes": [runtime_veto],
                    "failure_class": FailureClass.ENGINEERING_FAILURE.value,
                },
            )
            return StageResult(
                request_id=request.request_id,
                adapter_id=self.adapter_id,
                stage=request.stage,
                status="diagnostic_failure",
                artifacts=(
                    _artifact(
                        receipt,
                        role="runtime_receipt",
                        evidence_class=EvidenceClass.BLOCKER_EVIDENCE,
                        validator_ids=("manifest_runtime_failure_v1",),
                    ),
                    _artifact(
                        stdout_path,
                        role="runtime_stdout",
                        evidence_class=EvidenceClass.DIAGNOSTIC_ONLY,
                        validator_ids=("manifest_runtime_v1",),
                    ),
                    _artifact(
                        stderr_path,
                        role="runtime_stderr",
                        evidence_class=EvidenceClass.DIAGNOSTIC_ONLY,
                        validator_ids=("manifest_runtime_v1",),
                    ),
                ),
                diagnostics={
                    "mode": "command",
                    "returncode": returncode,
                    "failure_class": FailureClass.ENGINEERING_FAILURE.value,
                },
                vetoes=(runtime_veto,),
                uncertainty=("runtime_outputs_unavailable",),
                nonclaims=request.evidence_contract.nonclaims,
                next_action="construct_blocker_reconstruction",
            )
        for output in self.recipe.runtime.outputs:
            path = resolve_regular_file(runtime_dir, output.path, label="runtime_output")
            output_rows.append(
                {"role": output.role, "path": output.path, "sha256": sha256_file(path)}
            )
            output_artifacts.append(
                _artifact(
                    path,
                    role=f"runtime:{output.role}",
                    evidence_class=output.evidence_class,
                    validator_ids=("manifest_runtime_output_v1",),
                    forbidden=("scientific_validity_before_veto_checks",),
                )
            )
        _write_json(
            receipt,
            {
                "schema_version": "audit_runtime_receipt.v1",
                "mode": "command",
                "accepted": True,
                "argv": list(argv),
                "returncode": completed.returncode,
                "timeout_seconds": self.recipe.runtime.timeout_seconds,
                "cpu_only": True,
                "cuda_visible_devices": "-1",
                "outputs": output_rows,
                "vetoes": [],
            },
        )
        output_artifacts.extend(
            (
                _artifact(
                    receipt,
                    role="runtime_receipt",
                    evidence_class=EvidenceClass.DIAGNOSTIC_ONLY,
                    validator_ids=("manifest_runtime_v1",),
                ),
                _artifact(
                    stdout_path,
                    role="runtime_stdout",
                    evidence_class=EvidenceClass.DIAGNOSTIC_ONLY,
                    validator_ids=("manifest_runtime_v1",),
                ),
                _artifact(
                    stderr_path,
                    role="runtime_stderr",
                    evidence_class=EvidenceClass.DIAGNOSTIC_ONLY,
                    validator_ids=("manifest_runtime_v1",),
                ),
            )
        )
        return _accepted(
            request,
            adapter_id=self.adapter_id,
            artifacts=tuple(output_artifacts),
            diagnostics={
                "mode": "command",
                "returncode": completed.returncode,
                "output_count": len(output_rows),
                "cpu_only": True,
            },
            next_action="apply_numerical_vetoes",
        )


class ManifestValidationAdapter(ManifestAdapter):
    adapter_id = "manifest_validation_v1"

    def execute(self, request: StageRequest) -> StageResult:
        self._assert_request(request, WorkflowStage.VALIDATED)
        runtime_dir = Path(request.run_root) / "workspace" / "runtime"
        store = AuditRunStore(Path(request.run_root))
        runtime = _find_role_payload(store, "runtime_receipt")
        runtime_vetoes = tuple(runtime.get("vetoes", ()))
        if runtime_vetoes:
            receipt = _workspace(request, "validation_result.json")
            _write_json(
                receipt,
                {
                    "schema_version": "audit_validation_result.v2",
                    "accepted": False,
                    "primary_criterion_passed": False,
                    "same_object_evidence_passed": False,
                    "checks": [],
                    "vetoes": list(runtime_vetoes),
                    "runtime_mode": runtime.get("mode", "command"),
                    "failure_class": runtime.get(
                        "failure_class", FailureClass.ENGINEERING_FAILURE.value
                    ),
                },
            )
            return StageResult(
                request_id=request.request_id,
                adapter_id=self.adapter_id,
                stage=request.stage,
                status=(
                    "scientific_blocker"
                    if runtime.get("failure_class")
                    == FailureClass.TRUE_SCIENTIFIC_BLOCKER.value
                    else "diagnostic_failure"
                ),
                artifacts=(
                    _artifact(
                        receipt,
                        role="validation_result",
                        evidence_class=EvidenceClass.BLOCKER_EVIDENCE,
                        validator_ids=("manifest_runtime_blocker_v1",),
                    ),
                ),
                diagnostics={"check_count": 0, "veto_count": len(runtime_vetoes)},
                vetoes=runtime_vetoes,
                uncertainty=("runtime_validation_not_available",),
                nonclaims=request.evidence_contract.nonclaims,
                next_action="rank_best_available_candidates",
            )
        document_path = resolve_regular_file(
            runtime_dir, self.recipe.validation.document, label="validation_document"
        )
        document = _load_json_document(document_path, "validation_document")
        rows: list[dict[str, Any]] = []
        vetoes: list[str] = []
        for check in self.recipe.validation.checks:
            passed, observed = evaluate_check(document, check)
            rows.append(
                {
                    "check_id": check.check_id,
                    "pointer": check.pointer,
                    "operator": check.operator,
                    "expected": check.expected,
                    "observed": observed,
                    "veto": check.veto,
                    "passed": passed,
                }
            )
            if check.veto and not passed:
                vetoes.append(check.check_id)
        passed_by_id = {row["check_id"]: row["passed"] for row in rows}
        veto_check_ids = {
            check.check_id for check in self.recipe.validation.checks if check.veto
        }
        explanatory_check_ids = [
            check.check_id
            for check in self.recipe.validation.checks
            if check.check_id not in veto_check_ids
        ]
        primary_passed = all(
            passed_by_id[check_id] for check_id in self.recipe.validation.primary_check_ids
        )
        same_object_passed, same_object_comparisons = _evaluate_same_object_targets(
            self.recipe,
            document,
            passed_by_id,
        )
        receipt = _workspace(request, "validation_result.json")
        _write_json(
            receipt,
            {
                "schema_version": "audit_validation_result.v2",
                "accepted": not vetoes,
                "primary_criterion_passed": primary_passed,
                "same_object_evidence_passed": same_object_passed,
                "primary_check_ids": list(self.recipe.validation.primary_check_ids),
                "same_object_check_ids": list(self.recipe.validation.same_object_check_ids),
                "same_object_evidence_ids": list(
                    self.recipe.validation.same_object_evidence_ids
                ),
                "same_object_comparisons": same_object_comparisons,
                "same_object_validator": "controller_target_comparator_v1",
                "explanatory_check_ids": explanatory_check_ids,
                "document_sha256": sha256_file(document_path),
                "checks": rows,
                "vetoes": vetoes,
                "failure_class": (
                    FailureClass.NUMERICAL_VETO.value if vetoes else None
                ),
            },
        )
        if vetoes:
            return StageResult(
                request_id=request.request_id,
                adapter_id=self.adapter_id,
                stage=request.stage,
                status="diagnostic_failure",
                artifacts=(
                    _artifact(
                        receipt,
                        role="validation_result",
                        evidence_class=EvidenceClass.BLOCKER_EVIDENCE,
                        validator_ids=("manifest_json_veto_v1",),
                    ),
                ),
                diagnostics={"check_count": len(rows), "veto_count": len(vetoes)},
                vetoes=tuple(vetoes),
                uncertainty=(),
                nonclaims=request.evidence_contract.nonclaims,
                next_action="repair_failed_vetoes",
            )
        return _accepted(
            request,
            adapter_id=self.adapter_id,
            artifacts=(
                _artifact(
                    receipt,
                    role="validation_result",
                    evidence_class=EvidenceClass.FRESH_COMPUTATION,
                    validator_ids=("manifest_json_veto_v1",),
                    supported=("declared_validation_checks_passed",),
                    forbidden=("scientific_truth_beyond_declared_checks",),
                ),
            ),
            diagnostics={"check_count": len(rows), "veto_count": 0},
            next_action="rank_reconstruction_candidates",
        )


class ManifestReconstructionAdapter(ManifestAdapter):
    adapter_id = "manifest_reconstruction_v1"

    def execute(self, request: StageRequest) -> StageResult:
        self._assert_request(request, WorkflowStage.RECONSTRUCTION_DECIDED)
        store = AuditRunStore(Path(request.run_root))
        validation = _find_role_payload(store, "validation_result")
        runtime = _find_role_payload(store, "runtime_receipt")
        scores: list[tuple[str, float]] = []
        document_path: Path | None = None
        failure_class = validation.get("failure_class")
        ranking_status = "computed_from_runtime_metric"
        if validation["vetoes"]:
            ordered: list[tuple[str, float]] = []
            winner = None
            if failure_class == FailureClass.TRUE_SCIENTIFIC_BLOCKER.value:
                winner = runtime.get("best_available_candidate")
                if winner not in {candidate.candidate_id for candidate in self.recipe.candidates}:
                    raise AuditContractError("true_blocker_best_candidate_invalid")
                ranking_status = "reviewed_blocker_selection"
            else:
                ranking_status = "withheld_due_failed_diagnostics"
        elif self.recipe.ranking.mode == "declared_order":
            scores = [
                (candidate.candidate_id, float(index))
                for index, candidate in enumerate(self.recipe.candidates)
            ]
            ordered = scores
            winner = ordered[0][0]
            ranking_status = "declared_order_baseline_only"
        else:
            runtime_dir = Path(request.run_root) / "workspace" / "runtime"
            document_path = resolve_regular_file(
                runtime_dir, self.recipe.ranking.document, label="ranking_document"
            )
            document = _load_json_document(document_path, "ranking_document")
            for candidate in self.recipe.candidates:
                pointer = self.recipe.ranking.score_pointer_template.format(
                    candidate_id=candidate.candidate_id
                )
                observed = json_pointer(document, pointer)
                if not isinstance(observed, (int, float)) or not math.isfinite(float(observed)):
                    raise AuditContractError(
                        f"candidate_score_not_finite:{candidate.candidate_id}"
                    )
                scores.append((candidate.candidate_id, float(observed)))
            reverse = self.recipe.ranking.direction == "maximize"
            ordered = sorted(scores, key=lambda item: (item[1], item[0]), reverse=reverse)
            winner = ordered[0][0]
        if failure_class == FailureClass.TRUE_SCIENTIFIC_BLOCKER.value:
            outcome = ScientificOutcome.TRUE_BLOCKED_WITH_RECONSTRUCTION
        elif validation["vetoes"]:
            outcome = ScientificOutcome.NO_DEFENSIBLE_RECONSTRUCTION
        elif validation["primary_criterion_passed"] and validation["same_object_evidence_passed"]:
            outcome = ScientificOutcome.EXACT_REPLICATION
        elif validation["primary_criterion_passed"] and runtime.get("mode") == "command":
            outcome = ScientificOutcome.PARTIAL_REPLICATION
        else:
            outcome = ScientificOutcome.BEST_AVAILABLE_RECONSTRUCTION
        receipt = _workspace(request, "reconstruction_decision.json")
        _write_json(
            receipt,
            {
                "schema_version": "audit_reconstruction_decision.v1",
                "derived_outcome": outcome.value,
                "primary_criterion_passed": validation["primary_criterion_passed"],
                "same_object_evidence_passed": validation["same_object_evidence_passed"],
                "vetoes": list(validation["vetoes"]),
                "failure_class": failure_class,
                "direction": self.recipe.ranking.direction,
                "winner": winner,
                "ranking_status": ranking_status,
                "ranking": [
                    {"rank": index, "candidate_id": item[0], "score": item[1]}
                    for index, item in enumerate(ordered, start=1)
                ],
                "source_document_sha256": (
                    None if document_path is None else sha256_file(document_path)
                ),
            },
        )
        artifacts = [
            _artifact(
                receipt,
                role="reconstruction_decision",
                evidence_class=EvidenceClass.FRESH_COMPUTATION,
                validator_ids=("manifest_candidate_ranking_v2",),
                supported=("controller_derived_candidate_ranking_and_outcome",),
                forbidden=("final_scientific_truth",),
            )
        ]
        if failure_class == FailureClass.TRUE_SCIENTIFIC_BLOCKER.value:
            blocker = _workspace(request, "blocker_certificate.json")
            _write_json(
                blocker,
                {
                    "schema_version": "audit_true_blocker_certificate.v1",
                    "paper_id": request.paper_id,
                    "derived_outcome": outcome.value,
                    "vetoes": list(validation["vetoes"]),
                    "best_available_candidate": winner,
                    "overturning_evidence": runtime["overturning_evidence"],
                    "blocker": runtime["blocker"],
                    "review_status": runtime["review_status"],
                    "nonclaims": list(request.evidence_contract.nonclaims),
                    "accepted": True,
                },
            )
            artifacts.append(
                _artifact(
                    blocker,
                    role="blocker_certificate",
                    evidence_class=EvidenceClass.BLOCKER_EVIDENCE,
                    validator_ids=("audit_true_blocker_certificate_v1",),
                    supported=("true_blocker_with_best_reconstruction",),
                    forbidden=("absence_of_private_evidence", "paper_error"),
                )
            )
        return _accepted(
            request,
            adapter_id=self.adapter_id,
            artifacts=tuple(artifacts),
            diagnostics={"candidate_count": len(ordered), "winner": winner},
            uncertainty=(
                ("ranking_withheld_due_failed_diagnostics",)
                if validation["vetoes"]
                and failure_class != FailureClass.TRUE_SCIENTIFIC_BLOCKER.value
                else ("ranking_is_conditional_on_declared_candidates_and_metric",)
            ),
            next_action="assemble_reader_report",
        )


class ManifestReportAdapter(ManifestAdapter):
    adapter_id = "manifest_report_v1"

    def execute(self, request: StageRequest) -> StageResult:
        self._assert_request(request, WorkflowStage.REPORT_READY)
        store = AuditRunStore(Path(request.run_root))
        reconstruction = _find_role_payload(store, "reconstruction_decision")
        validation = _find_role_payload(store, "validation_result")
        runtime = _find_role_payload(store, "runtime_receipt")
        selected_candidate = reconstruction["winner"] or "withheld_due_failed_diagnostics"
        true_blocker = (
            reconstruction.get("failure_class")
            == FailureClass.TRUE_SCIENTIFIC_BLOCKER.value
        )
        report_dir = Path(request.run_root) / "report"
        report_dir.mkdir(parents=True, exist_ok=True)
        markdown = report_dir / "reader_report.md"
        pdf = report_dir / "reader_report.pdf"
        package_manifest = report_dir / "code_package_manifest.json"
        gate_coverage = report_dir / "mission_gate_coverage.json"
        readback = report_dir / "reviewer_readback_result.json"
        findings_report = report_dir / "scientific_findings.json"
        semantic_packets_report = report_dir / "semantic_audit_packets_result.json"
        declared_findings = _find_declared_foundation_payload(
            self.recipe, "scientific_findings"
        )
        finding_rows = declared_findings.get("findings", [])
        finding_ids = [str(row["finding_id"]) for row in finding_rows]
        findings_sha256 = None
        findings_source_path = _find_declared_foundation_path(
            self.recipe, "scientific_findings"
        )
        if findings_source_path is not None:
            findings_sha256 = sha256_file(findings_source_path)
            _write_json(findings_report, declared_findings)
        declared_semantic_packets = _find_declared_foundation_payload(
            self.recipe, "semantic_audit_packets", empty_field="packets"
        )
        semantic_packet_rows = declared_semantic_packets.get("packets", [])
        semantic_packet_result: dict[str, Any] | None = None
        if semantic_packet_rows:
            semantic_packet_result = evaluate_semantic_packets(
                declared_semantic_packets, corpus_root=self.recipe.corpus_root
            )
            if not semantic_packet_result["accepted"]:
                raise AuditContractError("semantic_audit_packets_evaluation_failed")
            _write_json(semantic_packets_report, semantic_packet_result)
        lines = [
            f"# {self.recipe.report.title}",
            "",
            f"Paper: **{request.paper_title}** (`{request.paper_id}`)",
            "",
            "## Question",
            "",
            request.evidence_contract.question,
            "",
            "## Result",
            "",
            self.recipe.report.summary,
            "",
            f"Scientific outcome: `{reconstruction['derived_outcome']}`",
            f"Selected candidate: `{selected_candidate}`",
            f"Declared validation vetoes: `{len(validation['vetoes'])}`",
            "",
            "## Candidate Ranking",
            "",
            "| Rank | Candidate | Score |",
            "| --- | --- | ---: |",
        ]
        lines.extend(
            f"| {row['rank']} | `{row['candidate_id']}` | {row['score']:.12g} |"
            for row in reconstruction["ranking"]
        )
        lines.extend(("", "## Limitations", ""))
        lines.extend(f"- {item}" for item in self.recipe.report.limitations)
        if finding_rows:
            lines.extend(("", "## Scientific Findings", ""))
            if findings_sha256 is not None:
                lines.append(f"Finding ledger SHA-256: `{findings_sha256}`")
                lines.append("")
            lines.extend(
                (
                    "| ID | Severity | Verdict | Source anchor | Consequence |",
                    "| --- | --- | --- | --- | --- |",
                )
            )
            for finding in finding_rows:
                lines.append(
                    f"| `{finding['finding_id']}` | `{finding['severity']}` | "
                    f"`{finding['verdict']}` | {finding['source_anchor']} | "
                    f"{finding['consequence']} |"
                )
            for finding in finding_rows:
                lines.extend(
                    (
                        "",
                        f"### {finding['finding_id']}",
                        "",
                        f"- Severity: `{finding['severity']}`",
                        f"- Verdict: `{finding['verdict']}`",
                        f"- Source anchor: {finding['source_anchor']}",
                        f"- Claimed target: {finding['claimed_target']}",
                        f"- Computed quantity: {finding['computed_quantity']}",
                        f"- Consequence: {finding['consequence']}",
                        f"- Discriminating check: {finding['discriminating_check']}",
                        f"- Nonclaim boundary: {finding['nonclaim_boundary']}",
                    )
                )
        if semantic_packet_result is not None:
            lines.extend(("", "## Semantic Audit Packets", ""))
            lines.extend(
                (
                    "| Packet | Kind | Status | Checked | Witnesses | Missing terms |",
                    "| --- | --- | --- | --- | ---: | --- |",
                )
            )
            for packet in semantic_packet_result["packets"]:
                missing = ", ".join(packet["missing_terms"]) or "none"
                lines.append(
                    f"| `{packet['packet_id']}` | `{packet['kind']}` | "
                    f"`{packet['status']}` | `{packet['checked']}` | "
                    f"`{len(packet['witnesses'])}` | {missing} |"
                )
        if true_blocker:
            lines.extend(("", "## True Scientific Blocker", ""))
            lines.append(f"- Blocker: {runtime['blocker']}")
            lines.append(f"- Runtime process count: `{runtime.get('process_count', 0)}`")
            lines.extend(f"- Veto: `{item}`" for item in validation["vetoes"])
            lines.extend(("", "Overturning evidence:", ""))
            lines.extend(f"- {item}" for item in runtime["overturning_evidence"])
        elif validation["vetoes"]:
            lines.extend(("", "## Failed Diagnostics", ""))
            lines.append(
                f"- Failure class: `{reconstruction.get('failure_class')}`"
            )
            lines.extend(f"- Veto: `{item}`" for item in validation["vetoes"])
            lines.append("- Candidate ranking was withheld; this is not proof of scientific impossibility.")
        lines.extend(("", "## Nonclaims", ""))
        lines.extend(f"- `{item}`" for item in request.evidence_contract.nonclaims)
        lines.append("")
        package_root = report_dir / "code_package"
        package_root.mkdir(parents=True, exist_ok=True)
        code_rows: list[dict[str, Any]] = []
        package_artifacts: list[ProducedArtifact] = []
        for code_path in self.recipe.report.code_paths:
            path = resolve_regular_file(self.recipe.corpus_root, code_path, label="report_code")
            packaged = package_root / code_path
            packaged.parent.mkdir(parents=True, exist_ok=True)
            packaged.write_bytes(path.read_bytes())
            code_rows.append(
                {"path": code_path, "sha256": sha256_file(packaged), "size_bytes": packaged.stat().st_size}
            )
            package_artifacts.append(
                _artifact(
                    packaged,
                    role=f"code_package_file:{code_path}",
                    evidence_class=EvidenceClass.READER_REPORT,
                    validator_ids=("manifest_code_package_copy_v1",),
                )
            )
        package_validation = report_dir / "code_package_validation.json"
        replay = self.recipe.report
        replay_result: dict[str, Any]
        if validation["vetoes"]:
            replay_result = {
                "mode": replay.replay_mode,
                "accepted": True,
                "replay_status": (
                    "not_executed_due_true_scientific_blocker"
                    if true_blocker
                    else "not_executed_due_failed_diagnostics"
                ),
                "outputs": {},
            }
        elif replay.replay_mode == "command":
            with tempfile.TemporaryDirectory(prefix="audit-package-replay-") as output:
                replacements = {"{package_output}": output}
                arguments = [
                    _replace_placeholders(argument, replacements)
                    for argument in replay.replay_arguments
                ]
                completed = subprocess.run(
                    (sys.executable, str(package_root / replay.replay_entry_point), *arguments),
                    cwd=package_root,
                    env={**os.environ, "CUDA_VISIBLE_DEVICES": "-1", "PYTHONDONTWRITEBYTECODE": "1"},
                    capture_output=True,
                    text=True,
                    timeout=replay.replay_timeout_seconds,
                    check=False,
                )
                observed_outputs = {
                    path: sha256_file(resolve_regular_file(Path(output), path, label="package_replay_output"))
                    for path in replay.replay_outputs
                } if completed.returncode == 0 else {}
                expected_outputs = {
                    row["path"]: row["sha256"] for row in runtime.get("outputs", ())
                }
                outputs_match = observed_outputs == expected_outputs
                replay_result = {
                    "mode": "command",
                    "accepted": completed.returncode == 0 and outputs_match,
                    "replay_status": "passed" if completed.returncode == 0 and outputs_match else "failed",
                    "returncode": completed.returncode,
                    "outputs": observed_outputs,
                    "expected_outputs": expected_outputs,
                }
        else:
            replay_result = {
                "mode": "no_run",
                "accepted": True,
                "replay_status": "not_applicable",
                "outputs": {},
            }
        _write_json(
            package_validation,
            {"schema_version": "audit_code_package_validation.v1", **replay_result},
        )
        if not replay_result["accepted"]:
            raise AuditContractError("code_package_replay_failed")
        evaluated_gates = _evaluate_mission_gates(
            self.recipe,
            runtime=runtime,
            validation=validation,
            reconstruction=reconstruction,
            package_validation=replay_result,
        )
        lines.extend(("", "## Mission Gate Results", ""))
        lines.extend(("| Gate | Status | Evidence basis |", "| --- | --- | --- |"))
        lines.extend(
            f"| `{row['gate_id']}` | `{row['status']}` | {row['evaluation_reason']} |"
            for row in evaluated_gates
        )
        lines.extend(("", "## Validation Diagnostics", ""))
        lines.extend(
            (
                "| Check | Passed | Veto | Observed | Expected |",
                "| --- | --- | --- | --- | --- |",
            )
        )
        lines.extend(
            f"| `{row['check_id']}` | `{row['passed']}` | `{row['veto']}` | "
            f"`{row['observed']}` | `{row['expected']}` |"
            for row in validation.get("checks", [])
        )
        lines.extend(("", "## Same-Object Comparisons", ""))
        if validation.get("same_object_comparisons"):
            lines.extend(
                (
                    "| Object | Status | Observed | Target | Tolerance | Independent review |",
                    "| --- | --- | ---: | ---: | ---: | --- |",
                )
            )
            for row in validation["same_object_comparisons"]:
                lines.append(
                    f"| `{row.get('object_id', row.get('evidence_id'))}` | "
                    f"`{'passed' if row.get('passed') else row.get('status', 'failed')}` | "
                    f"`{row.get('observed', 'N/A')}` | `{row.get('target', 'N/A')}` | "
                    f"`{row.get('tolerance', 'N/A')}` | "
                    f"`{row.get('independent_review_bound', False)}` |"
                )
        else:
            lines.append("No independently bound same-object comparison was available.")
        _write_text(markdown, "\n".join(lines))
        write_minimal_pdf(pdf, lines)
        declared_summary_outcomes = _declared_summary_outcomes(
            self.recipe.report.summary
        )
        conflicting_outcomes = sorted(
            declared_summary_outcomes - {reconstruction["derived_outcome"]}
        )
        readback_checks = {
            "markdown_has_result": "## Result" in markdown.read_text(encoding="utf-8"),
            "markdown_has_limitations": "## Limitations" in markdown.read_text(encoding="utf-8"),
            "markdown_has_nonclaims": "## Nonclaims" in markdown.read_text(encoding="utf-8"),
            "markdown_has_gate_results": "## Mission Gate Results" in markdown.read_text(encoding="utf-8"),
            "markdown_has_diagnostics": "## Validation Diagnostics" in markdown.read_text(encoding="utf-8"),
            "derived_outcome_visible": reconstruction["derived_outcome"] in markdown.read_text(encoding="utf-8"),
            "selected_candidate_visible": selected_candidate in markdown.read_text(encoding="utf-8"),
            "pdf_header_valid": pdf.read_bytes().startswith(b"%PDF-1.4"),
            "pdf_has_no_markdown_bold_markers": b"**" not in pdf.read_bytes(),
            "summary_has_no_conflicting_outcome": not conflicting_outcomes,
            "scientific_findings_visible": all(
                finding_id in markdown.read_text(encoding="utf-8")
                for finding_id in finding_ids
            ),
            "scientific_findings_hash_visible": (
                findings_sha256 is None
                or findings_sha256 in markdown.read_text(encoding="utf-8")
            ),
            "scientific_findings_pdf_visible": all(
                finding_id.encode("utf-8") in pdf.read_bytes()
                for finding_id in finding_ids
            ),
            "scientific_finding_details_visible": all(
                all(str(finding[field]) in markdown.read_text(encoding="utf-8") for field in (
                    "source_anchor",
                    "claimed_target",
                    "computed_quantity",
                    "consequence",
                    "discriminating_check",
                    "nonclaim_boundary",
                ))
                for finding in finding_rows
            ),
        }
        _write_json(
            readback,
            {
                "schema_version": "audit_reviewer_readback_result.v1",
                "review_class": "automated_structural_readback",
                "independent_scientific_review": False,
                "accepted": all(readback_checks.values()),
                "checks": readback_checks,
                "conflicting_outcomes": conflicting_outcomes,
                "scientific_findings": {
                    "ids": finding_ids,
                    "source_sha256": findings_sha256,
                    "report_sha256": (
                        sha256_file(findings_report)
                        if findings_report.is_file()
                        else None
                    ),
                },
            },
        )
        if not all(readback_checks.values()):
            raise AuditContractError("reader_report_readback_failed")
        _write_json(
            gate_coverage,
            {
                "schema_version": "audit_mission_gate_coverage.v1",
                "paper_id": request.paper_id,
                "gate_count": len(self.recipe.gate_coverage),
                "gates": evaluated_gates,
                "accepted": all(
                    row["status"] in {"accepted", "not_applicable"}
                    for row in evaluated_gates
                ),
            },
        )
        _write_json(
            package_manifest,
            {
                "schema_version": "audit_code_package_manifest.v1",
                "paper_id": request.paper_id,
                "recipe_sha256": self.recipe.sha256,
                "reader_report_sha256": sha256_file(markdown),
                "reader_pdf_sha256": sha256_file(pdf),
                "code": code_rows,
                "package_root": "code_package",
                "environment_contract": dict(replay.environment_contract),
                "replay": {
                    "mode": replay.replay_mode,
                    "entry_point": replay.replay_entry_point,
                    "arguments": list(replay.replay_arguments),
                    "outputs": list(replay.replay_outputs),
                    "validation_sha256": sha256_file(package_validation),
                },
                "nonclaims": list(request.evidence_contract.nonclaims),
            },
        )
        return _accepted(
            request,
            adapter_id=self.adapter_id,
            artifacts=(
                _artifact(
                    markdown,
                    role="reader_report_markdown",
                    evidence_class=EvidenceClass.READER_REPORT,
                    validator_ids=("manifest_reader_report_v1",),
                ),
                _artifact(
                    pdf,
                    role="reader_report_pdf",
                    evidence_class=EvidenceClass.READER_REPORT,
                    validator_ids=("wrapped_text_pdf_v1",),
                ),
                _artifact(
                    package_manifest,
                    role="code_package_manifest",
                    evidence_class=EvidenceClass.READER_REPORT,
                    validator_ids=("manifest_code_package_v1",),
                ),
                _artifact(
                    package_validation,
                    role="code_package_validation",
                    evidence_class=EvidenceClass.READER_REPORT,
                    validator_ids=("manifest_code_package_replay_v1",),
                ),
                _artifact(
                    gate_coverage,
                    role="mission_gate_coverage",
                    evidence_class=EvidenceClass.READER_REPORT,
                    validator_ids=("audit_mission_gate_coverage_v1",),
                ),
                _artifact(
                    readback,
                    role="reviewer_readback_result",
                    evidence_class=EvidenceClass.READER_REPORT,
                    validator_ids=("audit_reviewer_readback_v1",),
                ),
                *(() if not findings_report.is_file() else (
                    _artifact(
                        findings_report,
                        role="scientific_findings_report",
                        evidence_class=EvidenceClass.READER_REPORT,
                        validator_ids=("audit_scientific_findings_report_v1",),
                    ),
                )),
                *(() if not semantic_packets_report.is_file() else (
                    _artifact(
                        semantic_packets_report,
                        role="semantic_audit_packets_result",
                        evidence_class=EvidenceClass.DIAGNOSTIC_ONLY,
                        validator_ids=("audit_semantic_packets_result_v1",),
                        forbidden=("semantic_correctness_from_term_matching",),
                    ),
                )),
                *package_artifacts,
            ),
            diagnostics={"report_page_class": "bounded_reader_report", "code_count": len(code_rows)},
            next_action="close_manifest_run",
        )


class ManifestCloseAdapter(ManifestAdapter):
    adapter_id = "manifest_close_v1"

    def execute(self, request: StageRequest) -> StageResult:
        self._assert_request(request, WorkflowStage.CLOSED)
        store = AuditRunStore(Path(request.run_root))
        roles = [row.role for row in store.artifacts()]
        required_prefixes = tuple(
            sorted(set(request.evidence_contract.artifact_roles) - {"manifest_close_receipt"})
        )
        missing = [role for role in required_prefixes if role not in roles]
        reconstruction = _find_role_payload(store, "reconstruction_decision")
        if (
            reconstruction["derived_outcome"]
            == ScientificOutcome.TRUE_BLOCKED_WITH_RECONSTRUCTION.value
            and "blocker_certificate" not in roles
        ):
            missing.append("blocker_certificate")
        if missing:
            raise AuditContractError("manifest_close_missing_roles:" + ",".join(missing))
        receipt = _workspace(request, "close_receipt.json")
        _write_json(
            receipt,
            {
                "schema_version": "audit_manifest_close_receipt.v1",
                "paper_id": request.paper_id,
                "outcome": reconstruction["derived_outcome"],
                "artifact_count_before_close": len(roles),
                "required_roles": list(required_prefixes),
                "accepted": True,
                "nonclaims": list(request.evidence_contract.nonclaims),
            },
        )
        return _accepted(
            request,
            adapter_id=self.adapter_id,
            artifacts=(
                _artifact(
                    receipt,
                    role="manifest_close_receipt",
                    evidence_class=EvidenceClass.DIAGNOSTIC_ONLY,
                    validator_ids=("manifest_close_v1",),
                    forbidden=("universal_replication", "product_readiness"),
                ),
            ),
            diagnostics={"preclose_artifact_count": len(roles)},
            next_action="none",
        )


def adapter_for_stage(recipe: ResearchRecipe, stage: WorkflowStage) -> ManifestAdapter:
    adapter_type = {
        WorkflowStage.INTAKE: ManifestIntakeAdapter,
        WorkflowStage.CORPUS_READY: ManifestCorpusAdapter,
        WorkflowStage.FOUNDATION_READY: ManifestFoundationAdapter,
        WorkflowStage.CANDIDATES_READY: ManifestCandidatesAdapter,
        WorkflowStage.EXECUTION_READY: ManifestRuntimeAdapter,
        WorkflowStage.VALIDATED: ManifestValidationAdapter,
        WorkflowStage.RECONSTRUCTION_DECIDED: ManifestReconstructionAdapter,
        WorkflowStage.REPORT_READY: ManifestReportAdapter,
        WorkflowStage.CLOSED: ManifestCloseAdapter,
    }[stage]
    return adapter_type(recipe)


def json_pointer(document: Any, pointer: str) -> Any:
    if pointer == "":
        return document
    if not pointer.startswith("/"):
        raise AuditContractError("json_pointer_invalid")
    current = document
    for encoded in pointer[1:].split("/"):
        token = encoded.replace("~1", "/").replace("~0", "~")
        if isinstance(current, Mapping):
            if token not in current:
                raise AuditContractError(f"json_pointer_missing:{pointer}")
            current = current[token]
        elif isinstance(current, list):
            try:
                index = int(token)
            except ValueError as exc:
                raise AuditContractError(f"json_pointer_bad_index:{pointer}") from exc
            if index < 0 or index >= len(current):
                raise AuditContractError(f"json_pointer_index_missing:{pointer}")
            current = current[index]
        else:
            raise AuditContractError(f"json_pointer_not_container:{pointer}")
    return current


def evaluate_check(document: Any, check: ValidationCheck) -> tuple[bool, Any]:
    if check.operator == "exists":
        try:
            observed = json_pointer(document, check.pointer)
        except AuditContractError:
            return (check.expected is False, None)
        return (check.expected is not False, observed)
    observed = json_pointer(document, check.pointer)
    expected = check.expected
    if check.operator in {"le", "lt", "ge", "gt", "abs_le"}:
        if not isinstance(observed, (int, float)) or not isinstance(expected, (int, float)):
            raise AuditContractError(f"validation_numeric_type_mismatch:{check.check_id}")
        observed_number = float(observed)
        expected_number = float(expected)
        if not math.isfinite(observed_number) or not math.isfinite(expected_number):
            return False, observed
        if check.operator == "le":
            return observed_number <= expected_number, observed
        if check.operator == "lt":
            return observed_number < expected_number, observed
        if check.operator == "ge":
            return observed_number >= expected_number, observed
        if check.operator == "gt":
            return observed_number > expected_number, observed
        return abs(observed_number) <= expected_number, observed
    if check.operator == "eq":
        if check.tolerance is not None and isinstance(observed, (int, float)) and isinstance(expected, (int, float)):
            return abs(float(observed) - float(expected)) <= check.tolerance, observed
        return observed == expected, observed
    if check.operator == "ne":
        return observed != expected, observed
    raise AuditContractError(f"validation_operator_unreachable:{check.operator}")


def write_minimal_pdf(path: Path, lines: list[str]) -> None:
    printable = _pdf_text_lines(lines)
    pages = [printable[index : index + 54] for index in range(0, len(printable), 54)]
    if not pages:
        pages = [[""]]
    font_id = 3 + 2 * len(pages)
    page_ids = [3 + 2 * index for index in range(len(pages))]
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        (
            b"<< /Type /Pages /Kids ["
            + b" ".join(f"{page_id} 0 R".encode("ascii") for page_id in page_ids)
            + f"] /Count {len(pages)} >>".encode("ascii")
        ),
    ]
    for page_id, page in zip(page_ids, pages):
        content_id = page_id + 1
        commands = ["BT", "/F1 9 Tf", "50 752 Td"]
        for index, line in enumerate(page):
            escaped = (
                line.replace("\\", "\\\\")
                .replace("(", "\\(")
                .replace(")", "\\)")
                .encode("ascii", "replace")
                .decode("ascii")
            )
            if index:
                commands.append("0 -12 Td")
            commands.append(f"({escaped}) Tj")
        commands.append("ET")
        stream = "\n".join(commands).encode("ascii")
        objects.extend(
            (
                (
                    f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] "
                    f"/Resources << /Font << /F1 {font_id} 0 R >> >> "
                    f"/Contents {content_id} 0 R >>"
                ).encode("ascii"),
                b"<< /Length "
                + str(len(stream)).encode("ascii")
                + b" >>\nstream\n"
                + stream
                + b"\nendstream",
            )
        )
    objects.append(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>")
    payload = bytearray(b"%PDF-1.4\n")
    offsets = [0]
    for index, obj in enumerate(objects, start=1):
        offsets.append(len(payload))
        payload.extend(f"{index} 0 obj\n".encode("ascii"))
        payload.extend(obj)
        payload.extend(b"\nendobj\n")
    xref = len(payload)
    payload.extend(f"xref\n0 {len(objects) + 1}\n".encode("ascii"))
    payload.extend(b"0000000000 65535 f \n")
    for offset in offsets[1:]:
        payload.extend(f"{offset:010d} 00000 n \n".encode("ascii"))
    payload.extend(
        (
            f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\n"
            f"startxref\n{xref}\n%%EOF\n"
        ).encode("ascii")
    )
    path.write_bytes(bytes(payload))


def _pdf_text_lines(lines: list[str], *, width: int = 88) -> list[str]:
    rendered: list[str] = []
    translation = str.maketrans({"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-"})
    for raw in lines:
        line = raw.translate(translation).strip()
        if line.startswith("#"):
            line = line.lstrip("#").strip()
        line = line.replace("**", "").replace("`", "")
        if not line:
            if rendered and rendered[-1] != "":
                rendered.append("")
            continue
        indent = "- " if line.startswith("- ") else ""
        content = line[2:] if indent else line
        wrapped = textwrap.wrap(
            content,
            width=max(20, width - len(indent)),
            break_long_words=False,
            break_on_hyphens=False,
        ) or [""]
        rendered.extend(
            (indent if index == 0 else "  ") + value
            for index, value in enumerate(wrapped)
        )
    while rendered and rendered[-1] == "":
        rendered.pop()
    return rendered


def _load_no_run_classification(
    path: Path, *, candidate_ids: set[str]
) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return {"failure_class": FailureClass.EVIDENCE_INSUFFICIENT.value}
    if not isinstance(value, Mapping) or value.get("schema_version") != (
        "audit_true_scientific_blocker_evidence.v1"
    ):
        return {"failure_class": FailureClass.EVIDENCE_INSUFFICIENT.value}
    required_strings = ("blocker", "review_status", "best_available_candidate")
    if any(not isinstance(value.get(key), str) or not value[key].strip() for key in required_strings):
        raise AuditContractError("true_blocker_evidence_field_missing")
    if value["review_status"] not in {"accepted", "accepted_with_limits"}:
        raise AuditContractError("true_blocker_evidence_not_reviewed")
    if value["best_available_candidate"] not in candidate_ids:
        raise AuditContractError("true_blocker_best_candidate_invalid")
    overturning = value.get("overturning_evidence")
    if not isinstance(overturning, list) or not overturning or any(
        not isinstance(item, str) or not item.strip() for item in overturning
    ):
        raise AuditContractError("true_blocker_overturning_evidence_missing")
    return {
        "failure_class": FailureClass.TRUE_SCIENTIFIC_BLOCKER.value,
        "blocker": value["blocker"].strip(),
        "review_status": value["review_status"],
        "best_available_candidate": value["best_available_candidate"],
        "overturning_evidence": [item.strip() for item in overturning],
    }


def _evaluate_same_object_targets(
    recipe: ResearchRecipe,
    runtime_document: Mapping[str, Any],
    passed_by_id: Mapping[str, bool],
) -> tuple[bool, list[dict[str, Any]]]:
    if not recipe.validation.same_object_evidence_ids:
        return False, []
    foundation = {row.object_id: row for row in recipe.foundation_artifacts}
    source_hashes = {row.sha256 for row in recipe.sources}
    comparisons: list[dict[str, Any]] = []
    all_passed = bool(recipe.validation.same_object_check_ids) and all(
        passed_by_id[check_id]
        for check_id in recipe.validation.same_object_check_ids
    )
    required = {
        "object_id",
        "source_location",
        "identity_basis",
        "target_source_sha256",
        "data_identity",
        "transformation_identity",
        "observed_pointer",
        "target_value",
        "target_value_sha256",
        "tolerance",
        "tolerance_justification",
        "review_evidence_id",
        "review_status",
    }
    for evidence_id in recipe.validation.same_object_evidence_ids:
        declared = foundation[evidence_id]
        value = load_json_object(
            declared.resolve(recipe.corpus_root, label="same_object_evidence"),
            label="same_object_evidence",
        )
        for item in value.get("objects", []):
            missing = sorted(required - set(item)) if isinstance(item, Mapping) else sorted(required)
            if missing:
                comparisons.append(
                    {
                        "evidence_id": evidence_id,
                        "status": "insufficient_identity_contract",
                        "missing_fields": missing,
                        "passed": False,
                    }
                )
                all_passed = False
                continue
            target_hash = hashlib.sha256(
                canonical_json_bytes({"target_value": item["target_value"]})
            ).hexdigest()
            source_bound = item["target_source_sha256"] in source_hashes
            hash_bound = item["target_value_sha256"] == target_hash
            reviewed = item["review_status"] in {"accepted", "accepted_with_limits"}
            review_evidence_id = item["review_evidence_id"]
            review_artifact = foundation.get(review_evidence_id)
            review_payload: Mapping[str, Any] = {}
            if review_artifact is not None and review_artifact.role == "reviewer_readback":
                review_payload = load_json_object(
                    review_artifact.resolve(recipe.corpus_root, label="same_object_review"),
                    label="same_object_review",
                )
            independent_review = bool(
                review_payload.get("review_class") == "independent_scientific_review"
                and item["object_id"] in review_payload.get("reviewed_object_ids", [])
                and review_payload.get("status") == item["review_status"]
            )
            identities_present = all(
                isinstance(item[key], str) and bool(item[key].strip())
                for key in (
                    "data_identity",
                    "transformation_identity",
                    "tolerance_justification",
                    "review_evidence_id",
                )
            )
            tolerance = item["tolerance"]
            if not isinstance(tolerance, (int, float)) or tolerance < 0:
                raise AuditContractError("same_object_tolerance_invalid")
            observed = json_pointer(runtime_document, item["observed_pointer"])
            target = item["target_value"]
            if isinstance(observed, (int, float)) and isinstance(target, (int, float)):
                comparison_passed = abs(float(observed) - float(target)) <= float(tolerance)
            else:
                comparison_passed = tolerance == 0 and observed == target
            passed = bool(
                source_bound
                and hash_bound
                and reviewed
                and independent_review
                and identities_present
                and comparison_passed
            )
            comparisons.append(
                {
                    "evidence_id": evidence_id,
                    "object_id": item["object_id"],
                    "source_location": item["source_location"],
                    "observed_pointer": item["observed_pointer"],
                    "observed": observed,
                    "target": target,
                    "tolerance": tolerance,
                    "source_bound": source_bound,
                    "target_hash_bound": hash_bound,
                    "review_status": item["review_status"],
                    "review_evidence_id": review_evidence_id,
                    "independent_review_bound": independent_review,
                    "validator_provenance": "controller_target_comparator_v1",
                    "passed": passed,
                }
            )
            all_passed = all_passed and passed
    return bool(comparisons) and all_passed, comparisons


def _evaluate_mission_gates(
    recipe: ResearchRecipe,
    *,
    runtime: Mapping[str, Any],
    validation: Mapping[str, Any],
    reconstruction: Mapping[str, Any],
    package_validation: Mapping[str, Any],
) -> list[dict[str, Any]]:
    foundation_by_role: dict[str, Mapping[str, Any]] = {}
    for declared in recipe.foundation_artifacts:
        if declared.role in {
            "equation_inventory",
            "notation_inventory",
            "assumption_inventory",
            "code_data_inventory",
            "implementation_alignment",
            "target_surface_inventory",
            "reviewer_readback",
        }:
            foundation_by_role[declared.role] = load_json_object(
                declared.resolve(recipe.corpus_root, label=f"gate_{declared.role}"),
                label=f"gate_{declared.role}",
            )

    targets = foundation_by_role.get("target_surface_inventory", {}).get("surfaces", [])
    target_statuses = [str(row.get("status", "")).lower() for row in targets]
    reconstructed_targets = [
        status
        for status in target_statuses
        if status.startswith(("reconstructed", "replicated", "accepted", "complete"))
    ]
    target_gate_status = (
        "blocked"
        if not targets
        else "accepted"
        if len(reconstructed_targets) == len(targets)
        else "partial"
        if reconstructed_targets
        else "blocked"
    )

    routes = foundation_by_role.get("code_data_inventory", {}).get("routes", [])
    route_statuses = [str(row.get("status", "")).lower() for row in routes]
    code_data_status = (
        "blocked"
        if not routes
        else "accepted"
        if all(status in {"available", "accepted", "complete"} for status in route_statuses)
        else "partial"
    )
    alignments = foundation_by_role.get("implementation_alignment", {}).get(
        "alignments", []
    )
    alignment_status = (
        "blocked"
        if not alignments
        else "accepted"
        if all(str(row.get("status", "")).lower() == "aligned" for row in alignments)
        else "partial"
    )
    review = foundation_by_role.get("reviewer_readback", {})
    review_status = (
        "accepted"
        if review.get("review_class") == "independent_scientific_review"
        and review.get("status") in {"accepted", "accepted_with_limits"}
        else "partial"
        if review
        else "blocked"
    )
    runtime_failure = runtime.get("failure_class")
    executable_status = (
        "not_applicable"
        if runtime.get("mode") == "no_run"
        else "accepted"
        if runtime.get("accepted") is True
        else "failed"
        if runtime_failure == FailureClass.ENGINEERING_FAILURE.value
        else "blocked"
    )
    synthetic_status = (
        "not_applicable"
        if runtime.get("mode") == "no_run"
        else "failed"
        if validation.get("vetoes")
        else "accepted"
    )
    ranking_status = (
        "accepted"
        if reconstruction.get("winner")
        and reconstruction.get("ranking_status") != "declared_order_baseline_only"
        else "partial"
        if reconstruction.get("winner")
        else "failed"
    )
    computed = {
        "intake_and_scope_gate": ("accepted", "Paper and recipe identities were validated and snapshotted."),
        "durable_corpus_gate": ("accepted", "All declared sources were hash-validated and copied into the run."),
        "foundation_derivation_gate": ("accepted", "Required technical-reading and source-derivation artifacts were validated."),
        "equation_notation_assumption_inventory_gate": ("accepted", "Structured equation, notation, and assumption inventories are nonempty."),
        "code_data_inventory_gate": (code_data_status, "Code/data route statuses were aggregated from the inventory."),
        "candidate_tree_gate": ("accepted", "Candidate definitions and source bindings were validated."),
        "executable_model_gate": (executable_status, "Runtime receipt and failure classification control this gate."),
        "cross_implementation_alignment_gate": (alignment_status, "Every declared equation-to-code alignment row was evaluated."),
        "synthetic_validation_gate": (synthetic_status, "Runtime and numerical veto results control this gate."),
        "figure_table_appendix_replication_gate": (target_gate_status, "Target-surface reconstruction statuses were aggregated conservatively."),
        "best_available_reconstruction_gate": (ranking_status, "A winner requires a valid runtime metric or reviewed blocker selection."),
        "final_report_and_code_package_gate": (
            "accepted" if package_validation.get("accepted") else "failed",
            "Standalone package replay or declared no-run package validation controls this gate.",
        ),
        "reviewer_readback_gate": (review_status, "Only an explicitly independent scientific review can accept this gate."),
    }
    rows: list[dict[str, Any]] = []
    for declared in recipe.gate_coverage:
        status, reason = computed[declared.gate_id]
        if declared.status == "not_applicable" and status in {"blocked", "not_applicable"}:
            status = "not_applicable"
        rows.append(
            {
                "gate_id": declared.gate_id,
                "declared_applicability": declared.status,
                "status": status,
                "evidence_ids": list(declared.evidence_ids),
                "rationale": declared.rationale,
                "evaluation_reason": reason,
                "evaluator": "audit_gate_evaluator_v1",
            }
        )
    return rows


def _replace_placeholders(value: str, replacements: Mapping[str, str]) -> str:
    result = value
    for placeholder, replacement in replacements.items():
        result = result.replace(placeholder, replacement)
    return result


def _load_json_document(path: Path, label: str) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise AuditContractError(f"{label}_invalid_json:{exc}") from exc
    if not isinstance(value, dict):
        raise AuditContractError(f"{label}_not_object")
    return value


def _find_role_payload(store: AuditRunStore, role: str) -> dict[str, Any]:
    matches = [row for row in store.artifacts() if row.role == role]
    if len(matches) != 1:
        raise AuditContractError(f"manifest_report_role_count:{role}:{len(matches)}")
    return _load_json_document(store.root / matches[0].path, role)


def _find_declared_foundation_path(
    recipe: ResearchRecipe, role: str
) -> Path | None:
    matches = [
        row.resolve(recipe.corpus_root, label=f"foundation_{role}")
        for row in recipe.foundation_artifacts
        if row.role == role
    ]
    if len(matches) > 1:
        raise AuditContractError(f"foundation_role_count:{role}:{len(matches)}")
    return matches[0] if matches else None


def _find_declared_foundation_payload(
    recipe: ResearchRecipe, role: str, *, empty_field: str = "findings"
) -> dict[str, Any]:
    path = _find_declared_foundation_path(recipe, role)
    if path is None:
        return {empty_field: []}
    return _load_json_document(path, f"foundation_{role}")


def _declared_summary_outcomes(summary: str) -> set[str]:
    normalized = summary.lower().replace("-", "_")
    declarations: set[str] = set()
    for match in re.finditer(
        r"(?:scientific\s+)?outcome\s*(?:is|=|:)\s*`?([a-z_ ]+)", normalized
    ):
        value = match.group(1).strip().replace(" ", "_")
        for outcome in ScientificOutcome:
            if value.startswith(outcome.value):
                declarations.add(outcome.value)
    return declarations
