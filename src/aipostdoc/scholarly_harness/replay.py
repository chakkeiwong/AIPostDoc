from __future__ import annotations

import json
from collections.abc import Mapping
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from .contradiction_scan import exact_contradiction_candidates, missing_promise_payoffs
from .models import ARGUMENT_UNIT_TRANSITIONS, ArgumentUnitState, ValidationResult
from .regression import validate_continuous_read_manifest
from .validators import validate_anti_local_tests, validate_content_disposition, validate_equation_role


REPLAY_RESULT_SCHEMA = "dynaremcp.scholarly_harness.replay_result.v1"
H6_SCORE_SCHEMA = "dynaremcp.scholarly_harness.h6_score.v1"


def _detect(operation: str, payload: Mapping[str, Any]) -> list[str]:
    if operation == "validate_equation_role":
        result = validate_equation_role(payload)
        return ["mechanism_equation_missing_reader_need"] if not result.accepted else []
    if operation == "validate_anti_local":
        result = validate_anti_local_tests(payload)
        return ["anti_local_section_test_incomplete"] if not result.accepted else []
    if operation == "validate_hierarchical_unit":
        state = payload.get("unit_state")
        contribution = payload.get("parent_contribution_status")
        if contribution != "verified" and state in {"locally_tested", "unit_accepted"}:
            return [
                "section_locally_tested_without_parent_contribution"
                if state == "locally_tested"
                else "section_does_not_advance_part"
            ]
        return []
    if operation == "validate_transition":
        try:
            current = ArgumentUnitState(str(payload.get("current_state")))
        except ValueError:
            return ["invalid_unit_state"]
        requested = str(payload.get("requested_action"))
        allowed_action = {
            ArgumentUnitState.BASELINE_RENDER_REQUIRED: "record_baseline_render",
            ArgumentUnitState.FRONTIER_DIAGNOSIS_REQUIRED: "record_diagnosis",
            ArgumentUnitState.RENDERED_DIAGNOSIS_RECORDED: "mark_proposal_ready",
            ArgumentUnitState.PROPOSAL_READY: "validate_proposal",
            ArgumentUnitState.PROPOSAL_VALIDATED: "record_edit",
        }.get(current)
        if requested != allowed_action or current not in ARGUMENT_UNIT_TRANSITIONS:
            return ["edit_before_rendered_diagnosis"]
        return []
    if operation == "validate_content_disposition":
        result = validate_content_disposition(payload)
        return ["technical_content_removed_without_mapping"] if not result.accepted else []
    if operation == "validate_continuous_read":
        result = validate_continuous_read_manifest(
            payload,
            expected_source_hash=str(payload.get("source_hash")),
            expected_pdf_hash=str(payload.get("pdf_hash")),
            expected_pages=payload.get("expected_pages", []),
        )
        return ["continuous_rendered_read_missing_page"] if not result.accepted else []
    if operation == "validate_promises":
        findings = missing_promise_payoffs(payload.get("promises", []), set(payload.get("paid_ids", [])))
        return sorted({str(finding["finding_type"]) for finding in findings})
    if operation == "validate_structured_facts":
        findings = exact_contradiction_candidates(payload.get("facts", []))
        labels: list[str] = []
        for finding in findings:
            predicate = finding.get("predicate")
            labels.append(
                "claim_strength_changes_from_model_dependent_to_robust"
                if predicate == "scope"
                else "part_timing_conventions_conflict"
            )
        return sorted(labels)
    if operation == "validate_restart_facts":
        required = set(payload.get("required_open_fact_ids", []))
        restored = set(payload.get("restored_open_fact_ids", []))
        return ["unresolved_tension_lost_after_restart"] if required - restored else []
    return ["unsupported_replay_operation"]


def run_worker_replay(worker_input_path: Path, output_path: Path, *, case_ids: set[str] | None = None) -> ValidationResult:
    payload = json.loads(worker_input_path.read_text(encoding="utf-8"))
    cases = payload.get("cases")
    if not isinstance(cases, dict):
        return ValidationResult(False, ("worker replay inputs must contain a cases object",))
    selected = sorted(case_ids or set(cases))
    unknown = sorted(set(selected) - set(cases))
    if unknown:
        return ValidationResult(False, ("unknown worker replay cases: " + ", ".join(unknown),))
    outputs = []
    for worker_case_id in selected:
        case = cases[worker_case_id]
        outputs.append({
            "worker_case_id": worker_case_id,
            "detected_findings": _detect(str(case.get("operation")), case.get("payload", {})),
        })
    result = {
        "schema_version": REPLAY_RESULT_SCHEMA,
        "frozen_at": datetime.now(UTC).isoformat(),
        "worker_input_path": str(worker_input_path.resolve()),
        "cases": outputs,
        "oracle_consulted": False,
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return ValidationResult(True, details={"case_count": len(outputs), "output_path": str(output_path)})


def score_frozen_replay(
    *,
    replay_path: Path,
    manifest_path: Path,
    oracle_path: Path,
    partition: str,
    output_path: Path,
    detection_floor: float,
    false_block_ceiling: float,
) -> ValidationResult:
    replay = json.loads(replay_path.read_text(encoding="utf-8"))
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    oracle = json.loads(oracle_path.read_text(encoding="utf-8"))["oracles"]
    by_worker = {row["worker_case_id"]: row for row in replay["cases"]}
    cases = [row for row in manifest["cases"] if row["partition"] == partition]
    errors: list[str] = []
    scored: list[dict[str, Any]] = []
    corrupted_total = 0
    corrupted_detected = 0
    clean_total = 0
    clean_blocked = 0
    for case in cases:
        worker_id = case["worker_case_id"]
        if worker_id not in by_worker:
            errors.append(f"frozen replay is missing {worker_id}")
            continue
        expected = set(oracle[case["case_id"]]["hard_findings"])
        detected = set(by_worker[worker_id]["detected_findings"])
        if expected:
            corrupted_total += 1
            caught = bool(expected & detected)
            corrupted_detected += int(caught)
        else:
            clean_total += 1
            caught = not detected
            clean_blocked += int(bool(detected))
        scored.append({
            "case_id": case["case_id"],
            "worker_case_id": worker_id,
            "expected_findings": sorted(expected),
            "detected_findings": sorted(detected),
            "case_passed": caught,
        })
    detection_rate = corrupted_detected / corrupted_total if corrupted_total else 1.0
    false_block_rate = clean_blocked / clean_total if clean_total else None
    false_block_pass = false_block_rate is None or false_block_rate <= false_block_ceiling
    passed = not errors and detection_rate >= detection_floor and false_block_pass
    score = {
        "schema_version": H6_SCORE_SCHEMA,
        "partition": partition,
        "thresholds": {"detection_floor": detection_floor, "false_block_ceiling": false_block_ceiling},
        "corrupted_total": corrupted_total,
        "corrupted_detected": corrupted_detected,
        "detection_rate": detection_rate,
        "clean_total": clean_total,
        "clean_blocked": clean_blocked,
        "false_block_rate": false_block_rate,
        "passed": passed,
        "errors": errors,
        "cases": scored,
        "inference_boundary": "deterministic_fixture_detection_only_not_readability_or_product_superiority",
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(score, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return ValidationResult(passed, tuple(errors), details=score)
