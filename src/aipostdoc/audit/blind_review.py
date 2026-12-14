from __future__ import annotations

"""Generic request, validation, and merge contracts for fresh source reviews."""

import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import platform
import re
import secrets
import subprocess
from typing import Any, Mapping

from aipostdoc.audit.domain import AuditContractError
from aipostdoc.audit.source_diagnostics import analyze_source_package
from aipostdoc.audit.store import canonical_json_bytes, sha256_file


LEGACY_REQUEST_SCHEMA = "audit_blind_review_request.v1"
LEGACY_DISCOVERY_SCHEMA = "audit_blind_discovery_result.v1"
LEGACY_RED_TEAM_SCHEMA = "audit_blind_red_team_result.v1"
REQUEST_SCHEMA = "audit_blind_review_request.v2"
DISCOVERY_SCHEMA = "audit_blind_discovery_result.v2"
RED_TEAM_SCHEMA = "audit_blind_red_team_result.v2"
MERGED_SCHEMA = "audit_blind_review_result.v1"
MANIFEST_SCHEMA = "audit_blind_corpus_manifest.v1"
MAX_WORKER_RESULT_BYTES = 5 * 1024 * 1024

COVERAGE_FAMILIES = (
    "claims_and_target_objects",
    "equations_objectives_and_derivatives",
    "assumptions_and_theorem_scope",
    "algorithm_control_flow_and_convergence",
    "state_timing_and_initialization",
    "parameters_defaults_and_experiment_protocol",
    "dependencies_and_environment",
    "data_artifacts_and_provenance",
    "statistics_and_output_assembly",
    "tests_exceptions_and_failure_paths",
    "documentation_and_entrypoints",
    "empirical_claims_and_uncertainty",
)

# Family rows alone can hide omitted defect mechanisms. Keep this matrix
# paper-neutral and stable so workers must account for each review surface.
COVERAGE_MECHANISMS = {
    "claims_and_target_objects": (
        "target_definition", "computed_object", "claim_scope"
    ),
    "equations_objectives_and_derivatives": (
        "objective_terms", "derivative_or_gradient", "normalization_or_aggregation"
    ),
    "assumptions_and_theorem_scope": (
        "assumption_inventory", "implementation_domain", "variant_scope"
    ),
    "algorithm_control_flow_and_convergence": (
        "control_flow", "termination_or_convergence", "batch_or_vectorized_path",
        "failure_path"
    ),
    "state_timing_and_initialization": (
        "initialization", "indexing_and_timing", "state_transport", "update_order"
    ),
    "parameters_defaults_and_experiment_protocol": (
        "defaults", "invocation_protocol", "seed_split_and_batch_policy",
        "result_binding"
    ),
    "dependencies_and_environment": (
        "dependency_versions", "environment_and_device", "import_api_compatibility"
    ),
    "data_artifacts_and_provenance": (
        "input_data_and_streams", "generated_artifacts", "provenance_and_manifests"
    ),
    "statistics_and_output_assembly": (
        "estimand_and_statistic", "output_assembly", "uncertainty_and_aggregation"
    ),
    "tests_exceptions_and_failure_paths": (
        "positive_tests", "negative_tests", "exception_and_failure_reporting"
    ),
    "documentation_and_entrypoints": (
        "entrypoint", "documentation_alignment", "reproduction_instructions"
    ),
    "empirical_claims_and_uncertainty": (
        "empirical_target", "comparison_and_baseline", "uncertainty_and_claim_scope"
    ),
}
_MECHANISM_TO_FAMILY = {
    mechanism: family
    for family, mechanisms in COVERAGE_MECHANISMS.items()
    for mechanism in mechanisms
}

_COVERAGE_STATUSES = {"checked", "not_applicable", "blocked"}
_SEVERITIES = {"critical", "high", "medium", "low", "info"}
_EVIDENCE_VERDICTS = {
    "source_proven": {
        "correct",
        "wrong_relative_to_stated_target",
        "unsupported",
        "heuristic_only",
    },
    "source_gap": {"unsupported", "not_checked"},
    "runtime_required": {"not_checked"},
    "mathematical_review_required": {"not_checked"},
}
_DISPOSITIONS = {"supported", "narrowed", "rejected"}
_ID_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{1,127}")
_CONTAMINATION_NAMES = {
    "answerkey",
    "expectedfindings",
    "groundtruth",
    "priorreview",
    "reviewresult",
    "reviewresults",
    "evaluationkey",
    "scoringkey",
}
_CONTAMINATION_ALWAYS_CONTEXTS = {
    "answerkey",
    "evaluation",
    "priorreview",
    "scoring",
}
_CONTAMINATION_CONTEXTS = _CONTAMINATION_ALWAYS_CONTEXTS | {"reference"}
_CONTAMINATION_PAYLOADS = {
    "answer",
    "answers",
    "answerkey",
    "expected",
    "expectedfindings",
    "finding",
    "findings",
    "groundtruth",
    "review",
    "reviewresult",
    "reviewresults",
}
_FINDING_REQUIRED_FIELDS = {
    "finding_id",
    "family",
    "title",
    "severity",
    "evidence_class",
    "verdict",
    "source_anchors",
    "claimed_target",
    "computed_quantity",
    "consequence",
    "discriminating_check",
    "nonclaim_boundary",
    "mechanism_ids",
}
_FINDING_ROLE_ANCHOR_FIELDS = {
    "target_source_anchors",
    "computed_source_anchors",
}
_FINDING_DERIVATION_FIELDS = {"derivation_question"}
_WORKER_RECEIPT_FIELDS = {
    "session_id",
    "worker_id",
    "model",
    "provider",
    "fresh_context",
    "inherited_transcript",
    "os_filesystem_isolation_enforced",
}
_TEXT_SUFFIXES = {
    ".c",
    ".cc",
    ".cpp",
    ".csv",
    ".do",
    ".h",
    ".hpp",
    ".jl",
    ".json",
    ".jsonl",
    ".m",
    ".md",
    ".mod",
    ".py",
    ".r",
    ".rst",
    ".sh",
    ".tex",
    ".txt",
    ".yaml",
    ".yml",
}


def prepare_blind_review(
    *, corpus_root: Path, root: Path, review_id: str | None = None
) -> dict[str, Any]:
    """Freeze a raw corpus and write bounded discovery/red-team requests."""

    corpus_root = _regular_directory(corpus_root, label="blind_corpus")
    root = root.expanduser().resolve()
    if root.exists():
        raise FileExistsError("blind_review_root_must_not_exist")
    if root == corpus_root or corpus_root in root.parents:
        raise AuditContractError("blind_review_output_must_be_outside_corpus")

    inventory = _inventory_corpus(corpus_root)
    contamination_hits = _contamination_hits(inventory)
    if contamination_hits:
        root.mkdir(parents=True)
        failure = {
            "schema_version": "audit_blind_review_preflight_result.v1",
            "accepted": False,
            "status": "contamination_veto",
            "contamination_hits": contamination_hits,
            "controller_worker_launch_count": 0,
            "ingested_worker_result_count": 0,
        }
        _write_json(root / "preflight_result.json", failure)
        return failure | {"root": str(root)}
    review_id = _require_id(
        review_id or f"blind-review-{secrets.token_hex(6)}", label="blind_review"
    )
    inventory_sha256 = hashlib.sha256(canonical_json_bytes(inventory)).hexdigest()
    manifest = {
        "schema_version": MANIFEST_SCHEMA,
        "review_id": review_id,
        "corpus_root": str(corpus_root),
        "inventory_sha256": inventory_sha256,
        "file_count": len(inventory),
        "files": inventory,
        "contamination_hits": [],
        "controller_worker_launch_count": 0,
        "source_boundary": "fresh_manifest_scoped_instruction_and_receipts",
        "os_filesystem_isolation_enforced": False,
        "network_isolation_enforced": False,
        "version_control_snapshot": {
            "git_commit": _git_commit(),
            "dirty_worktree_status": "not_checked",
        },
        "nonclaims": [
            "manifest_scope_is_not_hostile_worker_filesystem_isolation",
            "request_generation_is_not_scientific_review",
            "source_inventory_is_not_completeness_evidence",
        ],
    }
    discovery = _request_payload(
        review_id=review_id,
        role="discovery",
        corpus_root=corpus_root,
        inventory_sha256=inventory_sha256,
    )
    red_team = _request_payload(
        review_id=review_id,
        role="red_team",
        corpus_root=corpus_root,
        inventory_sha256=inventory_sha256,
    )
    request_sha256 = {
        "discovery": hashlib.sha256(canonical_json_bytes(discovery)).hexdigest(),
        "red_team": hashlib.sha256(canonical_json_bytes(red_team)).hexdigest(),
    }
    manifest["request_sha256"] = request_sha256
    run_manifest = {
        "schema_version": "audit_blind_review_run_manifest.v1",
        "review_id": review_id,
        "command": (
            "aipostdoc audit-replicate blind-review-prepare "
            f"--corpus {corpus_root} --out {root} --review-id {review_id}"
        ),
        "environment": {
            "python": platform.python_version(),
            "cpu_only": True,
            "cuda_visible_devices": os.environ.get("CUDA_VISIBLE_DEVICES"),
        },
        "git_commit": _git_commit(),
        "dirty_worktree_status": "not_checked",
        "corpus_inventory_sha256": inventory_sha256,
        "random_seeds": "N/A: source-only review request",
        "plan_file": (
            "docs/plans/"
            "audit_replicate_generic_blind_review_gap_closure_program_2026_07_19.md"
        ),
        "result_file": "results/merged_result.json",
        "controller_worker_launch_count": 0,
        "ingested_worker_result_count": 0,
        "author_code_execution": False,
        "request_sha256": request_sha256,
        "status": "prepared",
    }
    run_contract_sha256 = _run_contract_sha256(run_manifest)
    manifest["run_contract_sha256"] = run_contract_sha256
    run_manifest["run_contract_sha256"] = run_contract_sha256

    staging = root.with_name(f".{root.name}-prepare-{secrets.token_hex(6)}")
    try:
        staging.mkdir(parents=True)
        _write_json(staging / "corpus_manifest.json", manifest)
        _write_json(staging / "run_manifest.json", run_manifest)
        requests = staging / "requests"
        requests.mkdir()
        _write_json(requests / "discovery_request.json", discovery)
        _write_json(requests / "red_team_request.json", red_team)
        os.replace(staging, root)
    except Exception:
        if staging.exists():
            import shutil

            shutil.rmtree(staging)
        raise
    return {
        "schema_version": "audit_blind_review_prepare_result.v1",
        "accepted": True,
        "review_id": review_id,
        "root": str(root),
        "inventory_sha256": inventory_sha256,
        "file_count": len(inventory),
        "controller_worker_launch_count": 0,
        "ingested_worker_result_count": 0,
        "request_paths": {
            "discovery": str(root / "requests/discovery_request.json"),
            "red_team_template": str(root / "requests/red_team_request.json"),
            "red_team_bound": None,
        },
    }


def ingest_blind_review(
    *, root: Path, discovery_path: Path, red_team_path: Path
) -> dict[str, Any]:
    """Validate two fresh worker results, merge them, and render the ledger."""

    root = root.expanduser().resolve(strict=True)
    manifest = _read_json(root / "corpus_manifest.json", label="blind_manifest")
    if manifest.get("schema_version") != MANIFEST_SCHEMA:
        raise AuditContractError("blind_manifest_bad_schema")
    corpus_root = _regular_directory(Path(str(manifest.get("corpus_root"))), label="blind_corpus")
    current_inventory = _inventory_corpus(corpus_root)
    current_sha256 = hashlib.sha256(canonical_json_bytes(current_inventory)).hexdigest()
    if current_sha256 != manifest.get("inventory_sha256"):
        raise AuditContractError("blind_corpus_inventory_drift")

    discovery = _read_bounded_json(
        discovery_path.expanduser().resolve(strict=True), label="blind_discovery"
    )
    red_team = _read_bounded_json(
        red_team_path.expanduser().resolve(strict=True), label="blind_red_team"
    )
    allowed_paths = {str(row["path"]) for row in current_inventory}
    request_sha256 = _validate_request_bindings(root, manifest)
    discovery = _validate_discovery(
        discovery,
        review_id=str(manifest["review_id"]),
        inventory_sha256=current_sha256,
        allowed_paths=allowed_paths,
        corpus_root=corpus_root,
        request_sha256=request_sha256["discovery"],
    )
    bound_discovery = _bound_red_team_discovery(root, manifest)
    if discovery != bound_discovery:
        raise AuditContractError("blind_ingest_discovery_not_bound_object")
    red_team = _validate_red_team(
        red_team,
        review_id=str(manifest["review_id"]),
        inventory_sha256=current_sha256,
        allowed_paths=allowed_paths,
        corpus_root=corpus_root,
        discovery=discovery,
        request_sha256=_bound_red_team_request_sha256(root, manifest),
    )
    if (
        discovery["worker_receipt"]["session_id"]
        == red_team["worker_receipt"]["session_id"]
    ):
        raise AuditContractError("blind_worker_session_reused")
    merged = _merge(discovery, red_team, manifest=manifest)

    results = root / "results"
    if results.exists():
        _recover_completed_results(
            root,
            manifest=manifest,
            discovery=discovery,
            red_team=red_team,
            merged=merged,
            corpus_root=corpus_root,
            inventory=current_inventory,
        )
        validation = validate_blind_review(root)
        if not validation["accepted"]:
            raise AuditContractError("blind_review_existing_results_invalid")
        return _ingest_result(root, manifest, merged, validation=validation)
    staging = root / f".results-{secrets.token_hex(6)}"
    try:
        inputs = staging / "worker_inputs"
        inputs.mkdir(parents=True)
        _write_json(inputs / "discovery_result.json", discovery)
        _write_json(inputs / "red_team_result.json", red_team)
        diagnostics = _source_diagnostics(corpus_root, current_inventory)
        _write_json(staging / "source_diagnostics.json", diagnostics)
        _write_json(staging / "merged_result.json", merged)
        (staging / "reader_report.md").write_text(
            _render_report(merged, diagnostics), encoding="utf-8"
        )
        integrity = _integrity_manifest(staging)
        _write_json(staging / "integrity_manifest.json", integrity)
        os.replace(staging, results)
        completed_manifest = {
            **_read_json(root / "run_manifest.json", label="blind_run_manifest"),
            "status": "completed",
            "ingested_worker_result_count": 2,
            "completed_result_sha256": sha256_file(results / "merged_result.json"),
            "completed_report_sha256": sha256_file(results / "reader_report.md"),
            "completed_integrity_sha256": sha256_file(
                results / "integrity_manifest.json"
            ),
        }
        _write_json(root / "run_manifest.json", completed_manifest)
    except Exception:
        if staging.exists():
            import shutil

            shutil.rmtree(staging)
        raise
    return _ingest_result(
        root,
        manifest,
        merged,
        validation=validate_blind_review(root),
    )


def _ingest_result(
    root: Path,
    manifest: Mapping[str, Any],
    merged: Mapping[str, Any],
    *,
    validation: Mapping[str, Any],
) -> dict[str, Any]:
    return {
        "schema_version": "audit_blind_review_ingest_result.v1",
        "accepted": True,
        "review_id": manifest["review_id"],
        "root": str(root),
        "results_root": str(root / "results"),
        "finding_count": len(merged["findings"]),
        "rejected_count": len(merged["review_history"]["rejected"]),
        "narrowed_count": len(merged["review_history"]["narrowed"]),
        "added_count": len(merged["review_history"]["added"]),
        "controller_worker_launch_count": 0,
        "ingested_worker_result_count": 2,
        "scientific_success_claimed": False,
        "validation": dict(validation),
    }


def bind_blind_red_team(*, root: Path, discovery_path: Path) -> dict[str, Any]:
    """Bind validated discovery evidence into a self-contained red-team packet."""

    root = root.expanduser().resolve(strict=True)
    manifest = _read_json(root / "corpus_manifest.json", label="blind_manifest")
    corpus_root = _regular_directory(
        Path(str(manifest.get("corpus_root"))), label="blind_corpus"
    )
    inventory = _inventory_corpus(corpus_root)
    inventory_sha256 = hashlib.sha256(canonical_json_bytes(inventory)).hexdigest()
    if inventory_sha256 != manifest.get("inventory_sha256"):
        raise AuditContractError("blind_corpus_inventory_drift")
    request_sha256 = _validate_request_bindings(root, manifest)
    discovery = _validate_discovery(
        _read_bounded_json(
            discovery_path.expanduser().resolve(strict=True), label="blind_discovery"
        ),
        review_id=str(manifest["review_id"]),
        inventory_sha256=inventory_sha256,
        allowed_paths={str(row["path"]) for row in inventory},
        corpus_root=corpus_root,
        request_sha256=request_sha256["discovery"],
    )
    output = root / "requests/red_team_bound_request.json"
    if output.exists():
        existing = _read_json(output, label="blind_red_team_bound_request")
        if existing.get("discovery_result") != discovery:
            raise AuditContractError("blind_red_team_bound_discovery_mismatch")
        packet_sha256 = hashlib.sha256(canonical_json_bytes(existing)).hexdigest()
        declared_sha256 = manifest.get("red_team_bound_request_sha256")
        if declared_sha256 is None:
            manifest["red_team_bound_request_sha256"] = packet_sha256
            manifest["red_team_bound_discovery_sha256"] = existing.get(
                "discovery_result_sha256"
            )
            _write_json(root / "corpus_manifest.json", manifest)
        elif declared_sha256 != packet_sha256:
            raise AuditContractError("blind_red_team_bound_request_mismatch")
        run_manifest = _read_json(
            root / "run_manifest.json", label="blind_run_manifest"
        )
        if run_manifest.get("red_team_bound_request_sha256") not in {
            None,
            packet_sha256,
        }:
            raise AuditContractError("blind_run_manifest_red_team_binding_mismatch")
        completed = run_manifest.get("status") == "completed"
        run_manifest["red_team_bound_request_sha256"] = packet_sha256
        run_manifest["red_team_bound_discovery_sha256"] = existing.get(
            "discovery_result_sha256"
        )
        if not completed:
            run_manifest["status"] = "discovery_bound_for_red_team"
        _write_json(root / "run_manifest.json", run_manifest)
        return {
            "schema_version": "audit_blind_red_team_bind_result.v1",
            "accepted": True,
            "review_id": manifest["review_id"],
            "discovery_result_sha256": existing["discovery_result_sha256"],
            "red_team_bound_request_sha256": packet_sha256,
            "red_team_bound_request_path": str(output),
            "resumed": True,
            "completed_state_preserved": completed,
        }
    base = _read_json(
        root / "requests/red_team_request.json", label="blind_red_team_request"
    )
    packet = {
        **base,
        "discovery_result": discovery,
        "discovery_result_sha256": hashlib.sha256(
            canonical_json_bytes(discovery)
        ).hexdigest(),
        "discovery_result_rule": (
            "Disposition every discovery finding exactly once. Independently "
            "inspect every anchored source file and list it in inspected_paths."
        ),
    }
    packet_sha256 = hashlib.sha256(canonical_json_bytes(packet)).hexdigest()
    run_manifest = _read_json(root / "run_manifest.json", label="blind_run_manifest")
    updated_manifest = {
        **manifest,
        "red_team_bound_request_sha256": packet_sha256,
        "red_team_bound_discovery_sha256": packet["discovery_result_sha256"],
    }
    updated_run_manifest = {
        **run_manifest,
        "red_team_bound_request_sha256": packet_sha256,
        "red_team_bound_discovery_sha256": packet["discovery_result_sha256"],
        "status": "discovery_bound_for_red_team",
    }
    staging = root / f".bind-{secrets.token_hex(6)}"
    try:
        staging.mkdir()
        _write_json(staging / "red_team_bound_request.json", packet)
        _write_json(staging / "corpus_manifest.json", updated_manifest)
        _write_json(staging / "run_manifest.json", updated_run_manifest)
        os.replace(staging / "red_team_bound_request.json", output)
        os.replace(staging / "corpus_manifest.json", root / "corpus_manifest.json")
        os.replace(staging / "run_manifest.json", root / "run_manifest.json")
        staging.rmdir()
    except Exception:
        if staging.exists():
            import shutil

            shutil.rmtree(staging)
        raise
    return {
        "schema_version": "audit_blind_red_team_bind_result.v1",
        "accepted": True,
        "review_id": manifest["review_id"],
        "discovery_result_sha256": packet["discovery_result_sha256"],
        "red_team_bound_request_sha256": packet_sha256,
        "red_team_bound_request_path": str(output),
    }


def validate_blind_review(root: Path) -> dict[str, Any]:
    """Revalidate a completed blind-review directory and its rendered outputs."""

    root = root.expanduser().resolve()
    errors: list[str] = []
    try:
        manifest = _read_json(root / "corpus_manifest.json", label="blind_manifest")
        if manifest.get("schema_version") != MANIFEST_SCHEMA:
            errors.append("blind_manifest_bad_schema")
        corpus_root = _regular_directory(
            Path(str(manifest.get("corpus_root"))), label="blind_corpus"
        )
        inventory = _inventory_corpus(corpus_root)
        inventory_sha256 = hashlib.sha256(canonical_json_bytes(inventory)).hexdigest()
        if inventory_sha256 != manifest.get("inventory_sha256"):
            errors.append("blind_corpus_inventory_drift")
        allowed_paths = {str(row["path"]) for row in inventory}
        request_sha256 = _validate_request_bindings(root, manifest)
        results = root / "results"
        discovery = _read_bounded_json(
            results / "worker_inputs/discovery_result.json", label="blind_discovery"
        )
        red_team = _read_bounded_json(
            results / "worker_inputs/red_team_result.json", label="blind_red_team"
        )
        discovery = _validate_discovery(
            discovery,
            review_id=str(manifest["review_id"]),
            inventory_sha256=inventory_sha256,
            allowed_paths=allowed_paths,
            corpus_root=corpus_root,
            request_sha256=request_sha256["discovery"],
        )
        bound_discovery = _bound_red_team_discovery(root, manifest)
        if discovery != bound_discovery:
            errors.append("blind_ingest_discovery_not_bound_object")
        red_team = _validate_red_team(
            red_team,
            review_id=str(manifest["review_id"]),
            inventory_sha256=inventory_sha256,
            allowed_paths=allowed_paths,
            corpus_root=corpus_root,
            discovery=discovery,
            request_sha256=_bound_red_team_request_sha256(root, manifest),
        )
        if (
            discovery["worker_receipt"]["session_id"]
            == red_team["worker_receipt"]["session_id"]
        ):
            errors.append("blind_worker_session_reused")
        expected_merged = _merge(discovery, red_team, manifest=manifest)
        if _read_json(results / "merged_result.json", label="blind_merged") != expected_merged:
            errors.append("blind_merged_result_tamper")
        diagnostics = _source_diagnostics(corpus_root, inventory)
        if (
            _read_json(results / "source_diagnostics.json", label="blind_diagnostics")
            != diagnostics
        ):
            errors.append("blind_source_diagnostics_tamper")
        expected_report = _render_report(expected_merged, diagnostics)
        if (results / "reader_report.md").read_text(encoding="utf-8") != expected_report:
            errors.append("blind_reader_report_tamper")
        _validate_integrity_manifest(results)
        run_manifest = _read_json(root / "run_manifest.json", label="blind_run_manifest")
        expected_run_bindings = {
            "status": "completed",
            "ingested_worker_result_count": 2,
            "completed_result_sha256": sha256_file(results / "merged_result.json"),
            "completed_report_sha256": sha256_file(results / "reader_report.md"),
            "completed_integrity_sha256": sha256_file(
                results / "integrity_manifest.json"
            ),
        }
        for key, expected in expected_run_bindings.items():
            if run_manifest.get(key) != expected:
                errors.append(f"blind_run_manifest_binding_mismatch:{key}")
        if run_manifest.get("run_contract_sha256") != manifest.get(
            "run_contract_sha256"
        ):
            errors.append("blind_run_manifest_contract_binding_mismatch")
        elif _run_contract_sha256(run_manifest) != manifest.get(
            "run_contract_sha256"
        ):
            errors.append("blind_run_manifest_contract_tamper")
    except (AuditContractError, FileNotFoundError, json.JSONDecodeError, OSError) as exc:
        errors.append(str(exc))
    return {
        "schema_version": "audit_blind_review_validation.v1",
        "accepted": not errors,
        "root": str(root),
        "errors": sorted(set(errors)),
    }


def _request_payload(
    *, review_id: str, role: str, corpus_root: Path, inventory_sha256: str
) -> dict[str, Any]:
    if role == "discovery":
        task = (
            "Audit the supplied paper/code corpus for source-observable scientific, "
            "mathematical, implementation, protocol, dependency, artifact, and "
            "claim-scope issues. Do not execute author code."
        )
        required_output = DISCOVERY_SCHEMA
    else:
        task = (
            "Independently inspect the same corpus, then disposition every discovery "
            "finding as supported, narrowed, or rejected and search every coverage "
            "family for omissions. Do not execute author code."
        )
        required_output = RED_TEAM_SCHEMA
    return {
        "schema_version": REQUEST_SCHEMA,
        "review_id": review_id,
        "role": role,
        "task": task,
        "corpus_root": str(corpus_root),
        "corpus_inventory_sha256": inventory_sha256,
        "required_output_schema": required_output,
        "coverage_families": list(COVERAGE_FAMILIES),
        "coverage_mechanisms": {
            family: list(mechanisms)
            for family, mechanisms in COVERAGE_MECHANISMS.items()
        },
        "finding_evidence_classes": sorted(_EVIDENCE_VERDICTS),
        "verdict_matrix": {
            key: sorted(value) for key, value in _EVIDENCE_VERDICTS.items()
        },
        "source_receipt_rule": (
            "List every corpus-relative file opened in inspected_paths. Every "
            "finding anchor must use path:line or path:start-end and stay within "
            "the frozen manifest. A source_proven finding must also partition "
            "its anchors into non-empty target_source_anchors and "
            "computed_source_anchors, both subsets of source_anchors."
        ),
        "output_shape": (
            {
                "top_level_fields": [
                    "schema_version",
                    "review_id",
                    "role",
                    "corpus_inventory_sha256",
                    "request_sha256",
                    "worker_receipt",
                    "inspected_paths",
                    "coverage",
                    "mechanism_coverage",
                    "findings",
                ],
                "worker_receipt_fields": [
                    "session_id",
                    "worker_id",
                    "model",
                    "provider",
                    "fresh_context",
                    "inherited_transcript",
                    "os_filesystem_isolation_enforced",
                ],
                "finding_fields": [
                    "finding_id",
                    "family",
                    "title",
                    "severity",
                    "evidence_class",
                    "verdict",
                    "source_anchors",
                    "target_source_anchors",
                    "computed_source_anchors",
                    "claimed_target",
                    "computed_quantity",
                    "consequence",
                    "discriminating_check",
                    "nonclaim_boundary",
                    "mechanism_ids",
                ],
                "mathematical_review_required_extra_field": "derivation_question",
                "coverage_row_fields": ["family", "status", "reason"],
                "coverage_statuses": sorted(_COVERAGE_STATUSES),
                "mechanism_row_fields": [
                    "mechanism_id", "status", "reason", "source_anchors"
                ],
                "mechanism_coverage_shape": (
                    "flat list of every declared mechanism row; a family-keyed "
                    "object is also accepted and normalized"
                ),
                "mechanism_statuses": sorted(_COVERAGE_STATUSES),
            }
            if role == "discovery"
            else {
                "top_level_fields": [
                    "schema_version",
                    "review_id",
                    "role",
                    "corpus_inventory_sha256",
                    "request_sha256",
                    "discovery_result_sha256",
                    "worker_receipt",
                    "inspected_paths",
                    "omission_search",
                    "mechanism_coverage",
                    "dispositions",
                    "additions",
                ],
                "disposition_values": sorted(_DISPOSITIONS),
                "coverage_row_fields": ["family", "status", "reason"],
                "coverage_statuses": sorted(_COVERAGE_STATUSES),
                "mechanism_row_fields": [
                    "mechanism_id", "status", "reason", "source_anchors"
                ],
                "mechanism_coverage_shape": (
                    "flat list of every declared mechanism row; a family-keyed "
                    "object is also accepted and normalized"
                ),
                "mechanism_statuses": sorted(_COVERAGE_STATUSES),
                "disposition_fields": [
                    "finding_id",
                    "disposition",
                    "reason",
                    "replacement",
                ],
                "addition_fields": [
                    "finding_id",
                    "family",
                    "title",
                    "severity",
                    "evidence_class",
                    "verdict",
                    "source_anchors",
                    "target_source_anchors",
                    "computed_source_anchors",
                    "claimed_target",
                    "computed_quantity",
                    "consequence",
                    "discriminating_check",
                    "nonclaim_boundary",
                    "mechanism_ids",
                ],
                "replacement_rule": (
                    "replacement is a complete finding object only for narrowed; "
                    "otherwise it is null"
                ),
            }
        ),
        "fresh_context_rule": (
            "Use a fresh session with no inherited transcript. Inspect only the "
            "declared corpus. Do not read repository plans, prior reviews, expected "
            "findings, evaluation material, or another project's answer key."
        ),
        "scientific_rules": [
            "Separate the claimed target from the quantity actually computed or stated.",
            "Use runtime_required/not_checked for claims that need execution.",
            "Use mathematical_review_required/not_checked for unresolved derivations.",
            "A supplied-corpus gap does not prove that no private artifact exists.",
            "Coverage completion is not evidence that no defect was missed.",
        ],
        "nonclaims": [
            "fresh_session_is_not_hostile_worker_filesystem_isolation",
            "source_review_is_not_runtime_validation",
            "worker_agreement_is_not_mathematical_proof",
        ],
        "output_contract": (
            "Return one JSON object using required_output_schema. The object must "
            "be no larger than 5 MiB. For red_team, discovery_result_sha256 binds "
            "the exact canonical discovery object supplied for review."
        ),
    }


def _validate_discovery(
    value: Mapping[str, Any],
    *,
    review_id: str,
    inventory_sha256: str,
    allowed_paths: set[str],
    corpus_root: Path,
    request_sha256: str,
) -> dict[str, Any]:
    schema = value.get("schema_version")
    if schema not in {DISCOVERY_SCHEMA, LEGACY_DISCOVERY_SCHEMA}:
        raise AuditContractError("blind_discovery_bad_schema")
    if value.get("request_sha256") != request_sha256:
        raise AuditContractError("blind_discovery_request_binding_mismatch")
    inspected_paths = _validate_worker_receipt(
        value,
        role="discovery",
        review_id=review_id,
        inventory_sha256=inventory_sha256,
        allowed_paths=allowed_paths,
    )
    _validate_coverage(value.get("coverage"), label="blind_discovery_coverage")
    mechanism_coverage = None
    if schema == DISCOVERY_SCHEMA:
        mechanism_coverage = _validate_mechanism_coverage(
            value.get("mechanism_coverage"),
            allowed_paths=allowed_paths,
            inspected_paths=inspected_paths,
            corpus_root=corpus_root,
            label="blind_discovery_mechanism_coverage",
        )
    findings = _validate_findings(
        value.get("findings"),
        allowed_paths=allowed_paths,
        inspected_paths=inspected_paths,
        corpus_root=corpus_root,
        require_mechanisms=schema == DISCOVERY_SCHEMA,
    )
    result = dict(value)
    if mechanism_coverage is not None:
        result["mechanism_coverage"] = mechanism_coverage
    result["findings"] = findings
    return result


def _validate_red_team(
    value: Mapping[str, Any],
    *,
    review_id: str,
    inventory_sha256: str,
    allowed_paths: set[str],
    corpus_root: Path,
    discovery: Mapping[str, Any],
    request_sha256: str,
) -> dict[str, Any]:
    schema = value.get("schema_version")
    if schema not in {RED_TEAM_SCHEMA, LEGACY_RED_TEAM_SCHEMA}:
        raise AuditContractError("blind_red_team_bad_schema")
    if (discovery.get("schema_version") == DISCOVERY_SCHEMA) != (schema == RED_TEAM_SCHEMA):
        raise AuditContractError("blind_review_schema_generation_mismatch")
    if value.get("request_sha256") != request_sha256:
        raise AuditContractError("blind_red_team_request_binding_mismatch")
    if value.get("discovery_result_sha256") != hashlib.sha256(
        canonical_json_bytes(discovery)
    ).hexdigest():
        raise AuditContractError("blind_red_team_discovery_binding_mismatch")
    inspected_paths = _validate_worker_receipt(
        value,
        role="red_team",
        review_id=review_id,
        inventory_sha256=inventory_sha256,
        allowed_paths=allowed_paths,
    )
    _validate_coverage(value.get("omission_search"), label="blind_red_team_coverage")
    mechanism_coverage = None
    if schema == RED_TEAM_SCHEMA:
        mechanism_coverage = _validate_mechanism_coverage(
            value.get("mechanism_coverage"),
            allowed_paths=allowed_paths,
            inspected_paths=inspected_paths,
            corpus_root=corpus_root,
            label="blind_red_team_mechanism_coverage",
        )

    discovery_by_id = {row["finding_id"]: row for row in discovery["findings"]}
    discovery_anchor_paths = {
        anchor.rsplit(":", 1)[0]
        for row in discovery_by_id.values()
        for anchor in row["source_anchors"]
    }
    uninspected_discovery_paths = sorted(discovery_anchor_paths - inspected_paths)
    if uninspected_discovery_paths:
        raise AuditContractError(
            "blind_red_team_discovery_anchor_not_inspected:"
            + ",".join(uninspected_discovery_paths)
        )
    dispositions = value.get("dispositions")
    if not isinstance(dispositions, list):
        raise AuditContractError("blind_red_team_dispositions_missing")
    seen: set[str] = set()
    normalized_dispositions: list[dict[str, Any]] = []
    for index, raw in enumerate(dispositions):
        if not isinstance(raw, Mapping):
            raise AuditContractError(f"blind_red_team_disposition_not_object:{index}")
        finding_id = _require_id(raw.get("finding_id"), label="blind_disposition")
        if finding_id in seen:
            raise AuditContractError(f"blind_red_team_disposition_duplicate:{finding_id}")
        if finding_id not in discovery_by_id:
            raise AuditContractError(f"blind_red_team_disposition_unknown:{finding_id}")
        seen.add(finding_id)
        disposition = raw.get("disposition")
        if disposition not in _DISPOSITIONS:
            raise AuditContractError(f"blind_red_team_disposition_invalid:{finding_id}")
        reason = _nonempty(raw.get("reason"), label=f"blind_disposition_reason:{finding_id}")
        replacement = raw.get("replacement")
        if disposition == "narrowed":
            replacement = _validate_findings(
                [replacement],
                allowed_paths=allowed_paths,
                inspected_paths=inspected_paths,
                corpus_root=corpus_root,
                require_mechanisms=schema == RED_TEAM_SCHEMA,
            )[0]
            if replacement["finding_id"] != finding_id:
                raise AuditContractError(
                    f"blind_red_team_narrowed_id_mismatch:{finding_id}"
                )
        elif replacement is not None:
            raise AuditContractError(
                f"blind_red_team_unexpected_replacement:{finding_id}"
            )
        normalized_dispositions.append(
            {
                "finding_id": finding_id,
                "disposition": disposition,
                "reason": reason,
                "replacement": replacement,
            }
        )
    if seen != set(discovery_by_id):
        missing = sorted(set(discovery_by_id) - seen)
        raise AuditContractError(
            "blind_red_team_disposition_missing:" + ",".join(missing)
        )
    additions = _validate_findings(
        value.get("additions", []),
        allowed_paths=allowed_paths,
        inspected_paths=inspected_paths,
        corpus_root=corpus_root,
        allow_empty=True,
        require_mechanisms=schema == RED_TEAM_SCHEMA,
    )
    if set(discovery_by_id) & {row["finding_id"] for row in additions}:
        raise AuditContractError("blind_red_team_addition_id_collision")
    result = dict(value)
    if mechanism_coverage is not None:
        result["mechanism_coverage"] = mechanism_coverage
    result["dispositions"] = normalized_dispositions
    result["additions"] = additions
    return result


def _validate_worker_receipt(
    value: Mapping[str, Any],
    *,
    role: str,
    review_id: str,
    inventory_sha256: str,
    allowed_paths: set[str],
) -> set[str]:
    if value.get("review_id") != review_id or value.get("role") != role:
        raise AuditContractError(f"blind_{role}_identity_mismatch")
    if value.get("corpus_inventory_sha256") != inventory_sha256:
        raise AuditContractError(f"blind_{role}_inventory_binding_mismatch")
    receipt = value.get("worker_receipt")
    if not isinstance(receipt, Mapping):
        raise AuditContractError(f"blind_{role}_worker_receipt_missing")
    unexpected_receipt_fields = sorted(set(receipt) - _WORKER_RECEIPT_FIELDS)
    if unexpected_receipt_fields:
        raise AuditContractError(
            f"blind_{role}_worker_receipt_unexpected_fields:"
            + ",".join(unexpected_receipt_fields)
        )
    missing_receipt_fields = sorted(_WORKER_RECEIPT_FIELDS - set(receipt))
    if missing_receipt_fields:
        raise AuditContractError(
            f"blind_{role}_worker_receipt_missing_fields:"
            + ",".join(missing_receipt_fields)
        )
    _require_id(receipt.get("session_id"), label=f"blind_{role}_session")
    _nonempty(receipt.get("worker_id"), label=f"blind_{role}_worker")
    _nonempty(receipt.get("model"), label=f"blind_{role}_model")
    _nonempty(receipt.get("provider"), label=f"blind_{role}_provider")
    if receipt.get("fresh_context") is not True:
        raise AuditContractError(f"blind_{role}_fresh_context_not_declared")
    if receipt.get("inherited_transcript") not in {None, False}:
        raise AuditContractError(f"blind_{role}_inherited_transcript_present")
    if not isinstance(receipt.get("os_filesystem_isolation_enforced"), bool):
        raise AuditContractError(f"blind_{role}_os_isolation_status_missing")
    if receipt.get("os_filesystem_isolation_enforced") is not False:
        raise AuditContractError(f"blind_{role}_os_isolation_unverified")
    inspected = value.get("inspected_paths")
    if not isinstance(inspected, list) or not inspected:
        raise AuditContractError(f"blind_{role}_inspected_paths_missing")
    normalized = [_relative_path(item, label=f"blind_{role}_inspected") for item in inspected]
    if len(normalized) != len(set(normalized)):
        raise AuditContractError(f"blind_{role}_inspected_paths_duplicate")
    outside = sorted(set(normalized) - allowed_paths)
    if outside:
        raise AuditContractError(
            f"blind_{role}_undeclared_source_path:" + ",".join(outside)
        )
    return set(normalized)


def _validate_coverage(value: Any, *, label: str) -> None:
    if not isinstance(value, list):
        raise AuditContractError(f"{label}_missing")
    by_family: dict[str, Mapping[str, Any]] = {}
    for index, raw in enumerate(value):
        if not isinstance(raw, Mapping):
            raise AuditContractError(f"{label}_row_not_object:{index}")
        unexpected = sorted(set(raw) - {"family", "status", "reason"})
        if unexpected:
            raise AuditContractError(
                f"{label}_row_unexpected_fields:{index}:" + ",".join(unexpected)
            )
        family = raw.get("family")
        if family not in COVERAGE_FAMILIES or family in by_family:
            raise AuditContractError(f"{label}_family_invalid:{family}")
        status = raw.get("status")
        if status not in _COVERAGE_STATUSES:
            raise AuditContractError(f"{label}_status_invalid:{family}")
        reason = raw.get("reason")
        if status in {"not_applicable", "blocked"}:
            _nonempty(reason, label=f"{label}_reason:{family}")
        by_family[str(family)] = raw
    if set(by_family) != set(COVERAGE_FAMILIES):
        raise AuditContractError(f"{label}_incomplete")


def _validate_mechanism_coverage(
    value: Any,
    *,
    allowed_paths: set[str],
    inspected_paths: set[str],
    corpus_root: Path,
    label: str,
) -> dict[str, list[dict[str, Any]]]:
    if isinstance(value, list):
        grouped: dict[str, list[Any]] = {
            family: [] for family in COVERAGE_MECHANISMS
        }
        for index, row in enumerate(value):
            if not isinstance(row, Mapping):
                raise AuditContractError(f"{label}_row_not_object:flat:{index}")
            mechanism_id = str(row.get("mechanism_id"))
            family, _, bare_mechanism = mechanism_id.partition(".")
            if family not in COVERAGE_MECHANISMS:
                family = _MECHANISM_TO_FAMILY.get(mechanism_id)
                bare_mechanism = mechanism_id
            if family is None:
                raise AuditContractError(
                    f"{label}_mechanism_invalid:flat:{mechanism_id}"
                )
            normalized_row = dict(row)
            normalized_row["mechanism_id"] = bare_mechanism
            grouped[family].append(normalized_row)
        value = grouped
    if not isinstance(value, Mapping):
        raise AuditContractError(f"{label}_missing")
    if set(value) != set(COVERAGE_MECHANISMS):
        raise AuditContractError(f"{label}_families_incomplete")
    normalized: dict[str, list[dict[str, Any]]] = {}
    for family, expected in COVERAGE_MECHANISMS.items():
        rows = value.get(family)
        if not isinstance(rows, list):
            raise AuditContractError(f"{label}_rows_missing:{family}")
        seen: set[str] = set()
        family_rows: list[dict[str, Any]] = []
        for index, raw in enumerate(rows):
            if not isinstance(raw, Mapping):
                raise AuditContractError(f"{label}_row_not_object:{family}:{index}")
            if set(raw) != {"mechanism_id", "status", "reason", "source_anchors"}:
                raise AuditContractError(f"{label}_row_fields_invalid:{family}:{index}")
            mechanism = str(raw.get("mechanism_id"))
            if mechanism.startswith(family + "."):
                mechanism = mechanism[len(family) + 1:]
            if mechanism not in expected or mechanism in seen:
                raise AuditContractError(f"{label}_mechanism_invalid:{family}:{mechanism}")
            seen.add(str(mechanism))
            status = raw.get("status")
            if status not in _COVERAGE_STATUSES:
                raise AuditContractError(f"{label}_status_invalid:{family}:{mechanism}")
            reason = _nonempty(raw.get("reason"), label=f"{label}_reason:{family}:{mechanism}")
            anchors = raw.get("source_anchors")
            if not isinstance(anchors, list):
                raise AuditContractError(f"{label}_anchors_invalid:{family}:{mechanism}")
            if status == "checked" and not anchors:
                raise AuditContractError(f"{label}_checked_without_anchors:{family}:{mechanism}")
            normalized_anchors = [
                _validate_anchor(
                    anchor,
                    allowed_paths=allowed_paths,
                    corpus_root=corpus_root,
                    label=f"{family}:{mechanism}",
                )
                for anchor in anchors
            ]
            if len(normalized_anchors) != len(set(normalized_anchors)):
                raise AuditContractError(f"{label}_anchor_duplicate:{family}:{mechanism}")
            uninspected = sorted(
                {anchor.rsplit(":", 1)[0] for anchor in normalized_anchors}
                - inspected_paths
            )
            if uninspected:
                raise AuditContractError(
                    f"{label}_anchor_not_in_source_receipt:{family}:{mechanism}"
                )
            family_rows.append(
                {
                    "mechanism_id": mechanism,
                    "status": status,
                    "reason": reason,
                    "source_anchors": normalized_anchors,
                }
            )
        if seen != set(expected):
            raise AuditContractError(f"{label}_mechanisms_incomplete:{family}")
        normalized[family] = family_rows
    return normalized


def _validate_findings(
    value: Any,
    *,
    allowed_paths: set[str],
    inspected_paths: set[str],
    corpus_root: Path,
    allow_empty: bool = False,
    require_mechanisms: bool = True,
) -> list[dict[str, Any]]:
    if not isinstance(value, list):
        raise AuditContractError("blind_findings_missing")
    result: list[dict[str, Any]] = []
    seen: set[str] = set()
    for index, raw in enumerate(value):
        if not isinstance(raw, Mapping):
            raise AuditContractError(f"blind_finding_not_object:{index}")
        finding_id = _require_id(raw.get("finding_id"), label="blind_finding")
        if finding_id in seen:
            raise AuditContractError(f"blind_finding_duplicate:{finding_id}")
        seen.add(finding_id)
        family = raw.get("family")
        if family not in COVERAGE_FAMILIES:
            raise AuditContractError(f"blind_finding_family_invalid:{finding_id}")
        severity = raw.get("severity")
        if severity not in _SEVERITIES:
            raise AuditContractError(f"blind_finding_severity_invalid:{finding_id}")
        evidence_class = raw.get("evidence_class")
        verdict = raw.get("verdict")
        if verdict not in _EVIDENCE_VERDICTS.get(str(evidence_class), set()):
            raise AuditContractError(
                f"blind_finding_evidence_verdict_mismatch:{finding_id}"
            )
        required_fields = set(_FINDING_REQUIRED_FIELDS)
        if not require_mechanisms:
            required_fields.discard("mechanism_ids")
        allowed_fields = set(_FINDING_REQUIRED_FIELDS)
        if not require_mechanisms:
            allowed_fields.discard("mechanism_ids")
        if evidence_class == "source_proven" or (
            raw.get("target_source_anchors") is not None
            or raw.get("computed_source_anchors") is not None
        ):
            allowed_fields.update(_FINDING_ROLE_ANCHOR_FIELDS)
        if evidence_class == "mathematical_review_required":
            allowed_fields.update(_FINDING_DERIVATION_FIELDS)
        unexpected_fields = sorted(set(raw) - allowed_fields)
        if unexpected_fields:
            raise AuditContractError(
                f"blind_finding_unexpected_fields:{finding_id}:"
                + ",".join(unexpected_fields)
            )
        missing_fields = sorted(required_fields - set(raw))
        if missing_fields:
            raise AuditContractError(
                f"blind_finding_missing_fields:{finding_id}:"
                + ",".join(missing_fields)
            )
        if evidence_class == "mathematical_review_required":
            _nonempty(
                raw.get("derivation_question"),
                label=f"blind_finding_derivation_question:{finding_id}",
            )
        for field in (
            "title",
            "claimed_target",
            "computed_quantity",
            "consequence",
            "discriminating_check",
            "nonclaim_boundary",
        ):
            _nonempty(raw.get(field), label=f"blind_finding_{field}:{finding_id}")
        if require_mechanisms:
            mechanisms = raw.get("mechanism_ids")
            if not isinstance(mechanisms, list) or not mechanisms:
                raise AuditContractError(f"blind_finding_mechanisms_missing:{finding_id}")
            normalized_mechanisms: list[str] = []
            for mechanism in mechanisms:
                if not isinstance(mechanism, str):
                    normalized_mechanisms.append(mechanism)
                    continue
                qualified_family, separator, bare_mechanism = mechanism.partition(".")
                if separator and qualified_family in COVERAGE_MECHANISMS:
                    normalized_mechanisms.append(bare_mechanism)
                else:
                    normalized_mechanisms.append(mechanism)
            raw = dict(raw)
            raw["mechanism_ids"] = normalized_mechanisms
            mechanisms = normalized_mechanisms
            if any(
                not isinstance(mechanism, str)
                or mechanism not in _MECHANISM_TO_FAMILY
                for mechanism in mechanisms
            ):
                raise AuditContractError(f"blind_finding_mechanism_invalid:{finding_id}")
            if not set(mechanisms) & set(COVERAGE_MECHANISMS.get(str(family), ())):
                raise AuditContractError(
                    f"blind_finding_primary_family_mechanism_missing:{finding_id}"
                )
            if len(mechanisms) != len(set(mechanisms)):
                raise AuditContractError(f"blind_finding_mechanism_duplicate:{finding_id}")
        anchors = raw.get("source_anchors")
        if not isinstance(anchors, list) or not anchors:
            raise AuditContractError(f"blind_finding_anchors_missing:{finding_id}")
        normalized_anchors = [
            _validate_anchor(
                item,
                allowed_paths=allowed_paths,
                corpus_root=corpus_root,
                label=finding_id,
            )
            for item in anchors
        ]
        if len(normalized_anchors) != len(set(normalized_anchors)):
            raise AuditContractError(f"blind_finding_anchor_duplicate:{finding_id}")
        target_anchors = raw.get("target_source_anchors")
        computed_anchors = raw.get("computed_source_anchors")
        has_role_anchors = bool(target_anchors) or bool(computed_anchors)
        if evidence_class == "source_proven" or has_role_anchors:
            if not isinstance(target_anchors, list) or not target_anchors:
                raise AuditContractError(
                    f"blind_finding_target_anchors_missing:{finding_id}"
                )
            if not isinstance(computed_anchors, list) or not computed_anchors:
                raise AuditContractError(
                    f"blind_finding_computed_anchors_missing:{finding_id}"
                )
            normalized_target = [
                _validate_anchor(
                    item,
                    allowed_paths=allowed_paths,
                    corpus_root=corpus_root,
                    label=f"{finding_id}:target",
                )
                for item in target_anchors
            ]
            normalized_computed = [
                _validate_anchor(
                    item,
                    allowed_paths=allowed_paths,
                    corpus_root=corpus_root,
                    label=f"{finding_id}:computed",
                )
                for item in computed_anchors
            ]
            if not _anchor_spans_covered(normalized_target, normalized_anchors):
                raise AuditContractError(
                    f"blind_finding_target_anchors_not_in_sources:{finding_id}"
                )
            if not _anchor_spans_covered(normalized_computed, normalized_anchors):
                raise AuditContractError(
                    f"blind_finding_computed_anchors_not_in_sources:{finding_id}"
                )
        uninspected = sorted(
            {
                anchor.rsplit(":", 1)[0]
                for anchor in normalized_anchors
                if anchor.rsplit(":", 1)[0] not in inspected_paths
            }
        )
        if uninspected:
            raise AuditContractError(
                f"blind_finding_anchor_not_in_source_receipt:{finding_id}:"
                + ",".join(uninspected)
            )
        row = dict(raw)
        row["source_anchors"] = normalized_anchors
        if evidence_class == "source_proven" or has_role_anchors:
            row["target_source_anchors"] = normalized_target
            row["computed_source_anchors"] = normalized_computed
        result.append(row)
    return result


def _validate_anchor(
    value: Any, *, allowed_paths: set[str], corpus_root: Path, label: str
) -> str:
    if not isinstance(value, str) or ":" not in value:
        raise AuditContractError(f"blind_finding_anchor_invalid:{label}")
    path_text, line_text = value.rsplit(":", 1)
    path = _relative_path(path_text, label=f"blind_anchor:{label}")
    if path not in allowed_paths:
        raise AuditContractError(f"blind_finding_anchor_outside_manifest:{label}:{path}")
    match = re.fullmatch(r"([1-9][0-9]*)(?:-([1-9][0-9]*))?", line_text)
    if match is None:
        raise AuditContractError(f"blind_finding_anchor_line_invalid:{label}")
    start = int(match.group(1))
    end = int(match.group(2) or start)
    if end < start:
        raise AuditContractError(f"blind_finding_anchor_range_invalid:{label}")
    file_path = corpus_root / path
    if file_path.suffix.lower() not in _TEXT_SUFFIXES:
        raise AuditContractError(f"blind_finding_anchor_nontext_file:{label}:{path}")
    line_count = len(
        file_path.read_text(encoding="utf-8", errors="replace").splitlines()
    )
    if end > max(1, line_count):
        raise AuditContractError(f"blind_finding_anchor_line_out_of_range:{label}")
    return f"{path}:{start}" if start == end else f"{path}:{start}-{end}"


def _anchor_spans_covered(required: list[str], available: list[str]) -> bool:
    """Return whether each required path/range lies within an available span."""

    def parse(anchor: str) -> tuple[str, int, int]:
        path, line_text = anchor.rsplit(":", 1)
        bounds = line_text.split("-", 1)
        start = int(bounds[0])
        end = int(bounds[-1])
        return path, start, end

    available_spans = [parse(anchor) for anchor in available]
    return all(
        any(
            req_path == avail_path
            and avail_start <= req_start
            and req_end <= avail_end
            for avail_path, avail_start, avail_end in available_spans
        )
        for req_path, req_start, req_end in (parse(anchor) for anchor in required)
    )


def _merge(
    discovery: Mapping[str, Any], red_team: Mapping[str, Any], *, manifest: Mapping[str, Any]
) -> dict[str, Any]:
    by_id = {row["finding_id"]: row for row in discovery["findings"]}
    final: list[dict[str, Any]] = []
    narrowed: list[str] = []
    rejected: list[str] = []
    for disposition in red_team["dispositions"]:
        finding_id = disposition["finding_id"]
        if disposition["disposition"] == "supported":
            row = dict(by_id[finding_id])
            row["review_provenance"] = "discovery_supported_by_red_team"
            final.append(row)
        elif disposition["disposition"] == "narrowed":
            row = dict(disposition["replacement"])
            row["review_provenance"] = "discovery_narrowed_by_red_team"
            final.append(row)
            narrowed.append(finding_id)
        else:
            rejected.append(finding_id)
    additions: list[str] = []
    for addition in red_team["additions"]:
        row = dict(addition)
        row["review_provenance"] = "red_team_addition"
        final.append(row)
        additions.append(row["finding_id"])
    final.sort(key=lambda row: row["finding_id"])
    duplicate_candidates = _duplicate_candidates(final)
    return {
        "schema_version": MERGED_SCHEMA,
        "review_id": manifest["review_id"],
        "corpus_inventory_sha256": manifest["inventory_sha256"],
        "worker_sessions": {
            "discovery": discovery["worker_receipt"],
            "red_team": red_team["worker_receipt"],
        },
        "coverage": {
            "discovery": discovery["coverage"],
            "red_team_omission_search": red_team["omission_search"],
        },
        **(
            {
                "mechanism_coverage": {
                    "discovery": discovery["mechanism_coverage"],
                    "red_team_omission_search": red_team["mechanism_coverage"],
                }
            }
            if "mechanism_coverage" in discovery and "mechanism_coverage" in red_team
            else {}
        ),
        "findings": final,
        "review_history": {
            "dispositions": red_team["dispositions"],
            "narrowed": narrowed,
            "rejected": rejected,
            "added": additions,
            "rejected_originals": [by_id[finding_id] for finding_id in rejected],
            "duplicate_candidates": duplicate_candidates,
        },
        "engineering_status": "accepted",
        "scientific_completeness_status": "not_established",
        "nonclaims": [
            "coverage_completion_is_not_complete_defect_discovery",
            "worker_agreement_is_not_mathematical_proof",
            "source_review_is_not_runtime_or_numerical_validation",
            "single_corpus_result_is_not_universal_capability_evidence",
        ],
    }


def _duplicate_candidates(findings: list[dict[str, Any]]) -> list[dict[str, str]]:
    signatures: dict[str, str] = {}
    duplicates: list[dict[str, str]] = []
    for finding in findings:
        signature = "|".join(
            (
                str(finding["family"]),
                _normalized_text(str(finding["claimed_target"])),
                _normalized_text(str(finding["computed_quantity"])),
                "|".join(sorted(finding["source_anchors"])),
            )
        )
        prior = signatures.get(signature)
        if prior is not None:
            duplicates.append(
                {"left_id": prior, "right_id": str(finding["finding_id"])}
            )
        else:
            signatures[signature] = str(finding["finding_id"])
    return duplicates


def _normalized_text(value: str) -> str:
    return " ".join(re.findall(r"[a-z0-9]+", value.lower()))


def _source_diagnostics(
    corpus_root: Path, inventory: list[dict[str, Any]]
) -> dict[str, Any]:
    candidates: list[Path] = []
    for row in inventory:
        path = corpus_root / str(row["path"])
        if path.suffix.lower() == ".py":
            candidates.append(path.parent)
    if not candidates:
        return {
            "schema_version": "audit_blind_source_diagnostics.v1",
            "status": "not_applicable",
            "packages": [],
            "nonclaims": ["no_python_source_package_was_detected"],
        }
    roots: list[Path] = []
    for candidate in sorted(
        set(candidates), key=lambda item: (len(item.parts), item.as_posix())
    ):
        if not any(root == candidate or root in candidate.parents for root in roots):
            roots.append(candidate)
    packages = [analyze_source_package(root) for root in roots]
    return {
        "schema_version": "audit_blind_source_diagnostics.v1",
        "status": "accepted",
        "packages": packages,
        "nonclaims": [
            "static_diagnostics_are_explanatory_only",
            "package_root_inference_is_not_runtime_validation",
        ],
    }


def _render_report(merged: Mapping[str, Any], diagnostics: Mapping[str, Any]) -> str:
    lines = [
        "# Fresh Blind Source Audit",
        "",
        f"Review ID: `{merged['review_id']}`",
        "",
        "Engineering status: `accepted`",
        "Scientific completeness: `not_established`",
        "",
        "## Findings",
        "",
    ]
    if not merged["findings"]:
        lines.append("No final findings survived the two-pass review.")
    for finding in merged["findings"]:
        lines.extend(
            _render_finding_record(
                finding,
                heading=f"### {finding['finding_id']}: {finding['title']}",
                include_review_provenance=True,
            )
        )
    history = merged["review_history"]
    lines.extend(
        [
            "## Coverage",
            "",
            "| Family | Discovery | Red-team omission search |",
            "| --- | --- | --- |",
        ]
    )
    discovery_coverage = {
        row["family"]: row for row in merged["coverage"]["discovery"]
    }
    red_team_coverage = {
        row["family"]: row
        for row in merged["coverage"]["red_team_omission_search"]
    }
    for family in COVERAGE_FAMILIES:
        discovery_row = discovery_coverage[family]
        red_team_row = red_team_coverage[family]
        discovery_text = str(discovery_row["status"])
        red_team_text = str(red_team_row["status"])
        if discovery_row.get("reason"):
            discovery_text += f": {discovery_row['reason']}"
        if red_team_row.get("reason"):
            red_team_text += f": {red_team_row['reason']}"
        lines.append(
            f"| `{family}` | {discovery_text} | {red_team_text} |"
        )
    mechanism_coverage = merged.get("mechanism_coverage")
    if mechanism_coverage is not None:
        lines.extend(
            [
                "",
                "## Mechanism Coverage",
                "",
                "Mechanism rows are evidence accounting only; they do not establish "
                "complete defect discovery.",
                "",
                "| Family | Mechanism | Discovery | Red-team omission search |",
                "| --- | --- | --- | --- |",
            ]
        )
        discovery_mechanisms = mechanism_coverage["discovery"]
        red_team_mechanisms = mechanism_coverage["red_team_omission_search"]
        for family, mechanisms in COVERAGE_MECHANISMS.items():
            discovery_rows = {
                row["mechanism_id"]: row for row in discovery_mechanisms[family]
            }
            red_team_rows = {
                row["mechanism_id"]: row
                for row in red_team_mechanisms[family]
            }
            for mechanism in mechanisms:
                discovery_row = discovery_rows[mechanism]
                red_team_row = red_team_rows[mechanism]
                lines.append(
                    f"| `{family}` | `{mechanism}` | "
                    f"{discovery_row['status']}: {discovery_row['reason']} | "
                    f"{red_team_row['status']}: {red_team_row['reason']} |"
                )
    lines.extend(
        [
            "",
            "## Red-Team History",
            "",
            f"Narrowed discovery findings: `{len(history['narrowed'])}`",
            f"Rejected discovery findings: `{len(history['rejected'])}`",
            f"New red-team findings: `{len(history['added'])}`",
            "",
        ]
    )
    for disposition in history["dispositions"]:
        lines.extend(
            [
                f"- `{disposition['finding_id']}`: `{disposition['disposition']}` - "
                f"{disposition['reason']}",
            ]
        )
        if disposition.get("replacement") is not None:
            replacement = disposition["replacement"]
            lines.extend(
                _render_finding_record(
                    replacement,
                    heading=(
                        f"#### Replacement {replacement['finding_id']}: "
                        f"{replacement['title']}"
                    ),
                    include_review_provenance=False,
                )
            )
    if history["rejected_originals"]:
        lines.extend(["", "### Rejected Originals", ""])
        for finding in history["rejected_originals"]:
            lines.extend(
                _render_finding_record(
                    finding,
                    heading=f"#### {finding['finding_id']}: {finding['title']}",
                    include_review_provenance=False,
                )
            )
    if history["duplicate_candidates"]:
        lines.extend(["", "### Duplicate Candidates", ""])
        for row in history["duplicate_candidates"]:
            lines.append(
                f"- `{row['left_id']}` and `{row['right_id']}` share one "
                "target/quantity/anchor signature; unresolved, not merged."
            )
    lines.extend(
        [
            "",
            "## Worker Receipts",
            "",
            f"- Discovery: `{json.dumps(merged['worker_sessions']['discovery'], sort_keys=True)}`",
            f"- Red team: `{json.dumps(merged['worker_sessions']['red_team'], sort_keys=True)}`",
            "",
            "## Static Diagnostics",
            "",
            f"Diagnostic status: `{diagnostics['status']}`",
            "",
            "```json",
            json.dumps(diagnostics, indent=2, sort_keys=True),
            "```",
            "",
            "## Limits",
            "",
            *(f"- `{item}`" for item in merged["nonclaims"]),
            "",
        ]
    )
    return "\n".join(lines)


def _render_finding_record(
    finding: Mapping[str, Any], *, heading: str, include_review_provenance: bool
) -> list[str]:
    lines = [
        heading,
        "",
        f"- Family: `{finding['family']}`",
        f"- Severity: `{finding['severity']}`",
        f"- Evidence class: `{finding['evidence_class']}`",
        f"- Verdict: `{finding['verdict']}`",
        f"- Claimed target: {finding['claimed_target']}",
        f"- Computed or stated quantity: {finding['computed_quantity']}",
        f"- Consequence: {finding['consequence']}",
        f"- Smallest discriminating check: {finding['discriminating_check']}",
        f"- Nonclaim boundary: {finding['nonclaim_boundary']}",
    ]
    if include_review_provenance:
        lines.append(f"- Review provenance: `{finding['review_provenance']}`")
    if finding.get("derivation_question"):
        lines.append(f"- Derivation question: {finding['derivation_question']}")
    lines.extend(
        [
            "- Source anchors:",
            *(f"  - `{anchor}`" for anchor in finding["source_anchors"]),
        ]
    )
    if finding.get("target_source_anchors"):
        lines.extend(
            [
                "- Target source anchors:",
                *(
                    f"  - `{anchor}`"
                    for anchor in finding.get("target_source_anchors", [])
                ),
                "- Computed source anchors:",
                *(
                    f"  - `{anchor}`"
                    for anchor in finding.get("computed_source_anchors", [])
                ),
            ]
        )
    lines.append("")
    return lines


def _integrity_manifest(root: Path) -> dict[str, Any]:
    rows = []
    for path in sorted(root.rglob("*")):
        if path.is_file() and path.name != "integrity_manifest.json":
            rows.append(
                {
                    "path": path.relative_to(root).as_posix(),
                    "sha256": sha256_file(path),
                    "size_bytes": path.stat().st_size,
                }
            )
    return {
        "schema_version": "audit_blind_review_integrity.v1",
        "files": rows,
        "file_count": len(rows),
    }


def _validate_integrity_manifest(root: Path) -> None:
    manifest = _read_json(root / "integrity_manifest.json", label="blind_integrity")
    if manifest.get("schema_version") != "audit_blind_review_integrity.v1":
        raise AuditContractError("blind_integrity_bad_schema")
    expected = _integrity_manifest(root)
    if manifest != expected:
        raise AuditContractError("blind_integrity_mismatch")


def _validate_request_bindings(
    root: Path, manifest: Mapping[str, Any]
) -> dict[str, str]:
    declared = manifest.get("request_sha256")
    if not isinstance(declared, Mapping):
        raise AuditContractError("blind_manifest_request_bindings_missing")
    result: dict[str, str] = {}
    for role in ("discovery", "red_team"):
        path = root / "requests" / f"{role}_request.json"
        digest = sha256_file(path)
        if declared.get(role) != digest:
            raise AuditContractError(f"blind_request_binding_mismatch:{role}")
        result[role] = digest
    run_manifest = _read_json(root / "run_manifest.json", label="blind_run_manifest")
    if run_manifest.get("request_sha256") != dict(declared):
        raise AuditContractError("blind_run_manifest_request_bindings_mismatch")
    if run_manifest.get("corpus_inventory_sha256") != manifest.get(
        "inventory_sha256"
    ):
        raise AuditContractError("blind_run_manifest_inventory_binding_mismatch")
    if run_manifest.get("run_contract_sha256") != manifest.get(
        "run_contract_sha256"
    ):
        raise AuditContractError("blind_run_manifest_contract_binding_mismatch")
    if _run_contract_sha256(run_manifest) != manifest.get("run_contract_sha256"):
        raise AuditContractError("blind_run_manifest_contract_tamper")
    return result


def _bound_red_team_request_sha256(
    root: Path, manifest: Mapping[str, Any]
) -> str:
    expected = manifest.get("red_team_bound_request_sha256")
    if not isinstance(expected, str):
        raise AuditContractError("blind_red_team_bound_request_missing")
    actual = sha256_file(root / "requests/red_team_bound_request.json")
    if expected != actual:
        raise AuditContractError("blind_red_team_bound_request_mismatch")
    run_manifest = _read_json(root / "run_manifest.json", label="blind_run_manifest")
    if run_manifest.get("red_team_bound_request_sha256") != actual:
        raise AuditContractError("blind_run_manifest_red_team_binding_mismatch")
    return actual


def _bound_red_team_discovery(
    root: Path, manifest: Mapping[str, Any]
) -> dict[str, Any]:
    _bound_red_team_request_sha256(root, manifest)
    packet = _read_json(
        root / "requests/red_team_bound_request.json",
        label="blind_red_team_bound_request",
    )
    discovery = packet.get("discovery_result")
    if not isinstance(discovery, dict):
        raise AuditContractError("blind_red_team_bound_discovery_missing")
    digest = hashlib.sha256(canonical_json_bytes(discovery)).hexdigest()
    if packet.get("discovery_result_sha256") != digest:
        raise AuditContractError("blind_red_team_bound_discovery_hash_mismatch")
    if manifest.get("red_team_bound_discovery_sha256") != digest:
        raise AuditContractError("blind_manifest_bound_discovery_mismatch")
    run_manifest = _read_json(root / "run_manifest.json", label="blind_run_manifest")
    if run_manifest.get("red_team_bound_discovery_sha256") != digest:
        raise AuditContractError("blind_run_manifest_bound_discovery_mismatch")
    return discovery


_RUN_CONTRACT_FIELDS = (
    "schema_version",
    "review_id",
    "command",
    "environment",
    "git_commit",
    "dirty_worktree_status",
    "corpus_inventory_sha256",
    "random_seeds",
    "plan_file",
    "result_file",
    "controller_worker_launch_count",
    "ingested_worker_result_count",
    "author_code_execution",
    "request_sha256",
)


def _run_contract_sha256(run_manifest: Mapping[str, Any]) -> str:
    contract = {key: run_manifest.get(key) for key in _RUN_CONTRACT_FIELDS}
    contract["ingested_worker_result_count"] = 0
    return hashlib.sha256(canonical_json_bytes(contract)).hexdigest()


def _recover_completed_results(
    root: Path,
    *,
    manifest: Mapping[str, Any],
    discovery: Mapping[str, Any],
    red_team: Mapping[str, Any],
    merged: Mapping[str, Any],
    corpus_root: Path,
    inventory: list[dict[str, Any]],
) -> None:
    results = root / "results"
    existing_discovery = _read_json(
        results / "worker_inputs/discovery_result.json", label="blind_discovery"
    )
    existing_red_team = _read_json(
        results / "worker_inputs/red_team_result.json", label="blind_red_team"
    )
    if existing_discovery != discovery or existing_red_team != red_team:
        raise AuditContractError("blind_review_completed_input_mismatch")
    diagnostics = _source_diagnostics(corpus_root, inventory)
    if _read_json(results / "merged_result.json", label="blind_merged") != merged:
        raise AuditContractError("blind_merged_result_tamper")
    if _read_json(results / "source_diagnostics.json", label="blind_diagnostics") != diagnostics:
        raise AuditContractError("blind_source_diagnostics_tamper")
    if (results / "reader_report.md").read_text(encoding="utf-8") != _render_report(
        merged, diagnostics
    ):
        raise AuditContractError("blind_reader_report_tamper")
    _validate_integrity_manifest(results)
    run_manifest = _read_json(root / "run_manifest.json", label="blind_run_manifest")
    if _run_contract_sha256(run_manifest) != manifest.get("run_contract_sha256"):
        raise AuditContractError("blind_run_manifest_contract_tamper")
    completed_manifest = {
        **run_manifest,
        "status": "completed",
        "ingested_worker_result_count": 2,
        "completed_result_sha256": sha256_file(results / "merged_result.json"),
        "completed_report_sha256": sha256_file(results / "reader_report.md"),
        "completed_integrity_sha256": sha256_file(results / "integrity_manifest.json"),
    }
    _write_json(root / "run_manifest.json", completed_manifest)


def _inventory_corpus(corpus_root: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for current, dirnames, filenames in os.walk(corpus_root, followlinks=False):
        current_path = Path(current)
        for dirname in list(dirnames):
            candidate = current_path / dirname
            if dirname in {".git", ".pytest_cache", "__pycache__"}:
                dirnames.remove(dirname)
            elif candidate.is_symlink():
                raise AuditContractError(
                    f"blind_corpus_symlink_not_supported:{candidate.relative_to(corpus_root)}"
                )
        for filename in sorted(filenames):
            path = current_path / filename
            relative = path.relative_to(corpus_root).as_posix()
            if path.is_symlink() or not path.is_file():
                raise AuditContractError(f"blind_corpus_file_not_regular:{relative}")
            rows.append(
                {
                    "path": relative,
                    "sha256": sha256_file(path),
                    "size_bytes": path.stat().st_size,
                }
            )
    if not rows:
        raise AuditContractError("blind_corpus_empty")
    return sorted(rows, key=lambda row: row["path"])


def _contamination_hits(inventory: list[dict[str, Any]]) -> list[str]:
    hits: list[str] = []
    for row in inventory:
        relative = PurePosixPath(str(row["path"]))
        normalized_parts = [
            "".join(re.findall(r"[a-z0-9]+", part.lower()))
            for part in relative.parts
        ]
        normalized_stem = "".join(
            re.findall(r"[a-z0-9]+", relative.stem.lower())
        )
        context_parts = set(normalized_parts[:-1])
        always_context_hit = bool(context_parts & _CONTAMINATION_ALWAYS_CONTEXTS)
        context_hit = bool(context_parts & _CONTAMINATION_CONTEXTS)
        payload_hit = normalized_stem in _CONTAMINATION_PAYLOADS
        ledger_hit = any(
            part in {"reviewledger", "resultledger", "expectedfindings", "answerkey"}
            for part in [*normalized_parts[:-1], normalized_stem]
        )
        if (
            normalized_stem in _CONTAMINATION_NAMES
            or always_context_hit
            or (context_hit and (payload_hit or ledger_hit))
            or ledger_hit
        ):
            hits.append(relative.as_posix())
    return sorted(hits)


def _regular_directory(path: Path, *, label: str) -> Path:
    expanded = path.expanduser()
    if expanded.is_symlink():
        raise AuditContractError(f"{label}_must_be_regular_directory")
    resolved = expanded.resolve(strict=True)
    if not resolved.is_dir() or resolved.is_symlink():
        raise AuditContractError(f"{label}_must_be_regular_directory")
    return resolved


def _relative_path(value: Any, *, label: str) -> str:
    if not isinstance(value, str) or not value:
        raise AuditContractError(f"{label}_path_missing")
    pure = PurePosixPath(value)
    if pure.is_absolute() or ".." in pure.parts or any(part in {"", "."} for part in pure.parts):
        raise AuditContractError(f"{label}_path_invalid:{value}")
    return pure.as_posix()


def _require_id(value: Any, *, label: str) -> str:
    if not isinstance(value, str) or _ID_RE.fullmatch(value) is None:
        raise AuditContractError(f"{label}_id_invalid")
    return value


def _nonempty(value: Any, *, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise AuditContractError(f"{label}_must_be_nonempty")
    return value.strip()


def _read_json(path: Path, *, label: str) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise AuditContractError(f"{label}_missing") from exc
    except json.JSONDecodeError as exc:
        raise AuditContractError(f"{label}_invalid_json:{exc}") from exc
    if not isinstance(value, dict):
        raise AuditContractError(f"{label}_must_be_object")
    return value


def _read_bounded_json(path: Path, *, label: str) -> dict[str, Any]:
    if path.stat().st_size > MAX_WORKER_RESULT_BYTES:
        raise AuditContractError(f"{label}_output_too_large")
    return _read_json(path, label=label)


def _git_commit() -> str | None:
    try:
        result = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            check=False,
            capture_output=True,
            text=True,
            timeout=5,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    value = result.stdout.strip()
    return value if result.returncode == 0 and value else None


def _write_json(path: Path, value: Mapping[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(canonical_json_bytes(value))
