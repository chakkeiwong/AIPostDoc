#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import json
import stat
import sys
from pathlib import Path
from typing import Any, Iterable

try:
    from jsonschema import Draft202012Validator
except ImportError as exc:  # pragma: no cover - explicit environment blocker
    raise SystemExit("BLOCKED: jsonschema is required to validate packet schemas") from exc


PACKET_ROOT = Path(
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase5/paired_pilot_design"
)
PLAN_PATH = Path(
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/subplans/"
    "phase_05a_paired_pilot_design_and_authorization.md"
)
FREEZE_RECORD_PATH = Path(
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/reviews/"
    "phase_05a_packet_freeze_record.json"
)

EXPECTED_PACKET_ARTIFACTS = (
    "README.md",
    "action_surface_contract.json",
    "attempted_actions_schema.json",
    "authorization_request.md",
    "comparator_contract.json",
    "condition_prompts_manifest.json",
    "controller_feasibility_matrix.json",
    "evidence_bundle_schema.json",
    "execution_authorization_schema.json",
    "freeze_packet.py",
    "heldout_creation_protocol.md",
    "phase_05a_entry_binding.json",
    "pre_run_gate_schema.json",
    "randomization_and_blinding_protocol.md",
    "resource_budget_contract.json",
    "result_schema.json",
    "run_manifest_schema.json",
    "score_record_schema.json",
    "scoring_rubric.json",
    "task_family_contract.json",
    "validate_evidence_bundle.py",
    "validate_packet.py",
    "veto_and_adjudication_contract.json",
)

EXTERNAL_BINDING_PATHS = (
    PLAN_PATH,
    Path("docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/master_program.md"),
    Path("docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/results/phase_04c_result.md"),
    Path("tests/test_ai_junior_pi_phase5a_packet.py"),
    Path("src/dynaremcp/ai_junior_pi_contracts.py"),
    Path("src/dynaremcp/ai_junior_pi_controller.py"),
    Path("src/dynaremcp/ai_junior_pi_adapters.py"),
    Path("src/dynaremcp/ai_junior_pi_validation.py"),
    Path("docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v0.tex"),
    Path(
        "docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/"
        "benchmark_self_tests/baseline_fairness_contract.md"
    ),
    Path(
        "docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/"
        "benchmark_self_tests/scorer_contract.md"
    ),
    Path(
        "docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/"
        "benchmark_self_tests/heldout_protocol_and_blinding_package.md"
    ),
    Path(
        "docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/"
        "benchmark_self_tests/non_pr_proof_slice_contract_matrix.json"
    ),
)

CORE_IDS = ("C0", "C1", "C2", "C3", "C4", "C5")
FAMILY_COUNTS = {"BR": 4, "PP": 3, "RP": 2, "MX": 1}
SHA256_ZERO = "0" * 64


class PacketValidationError(ValueError):
    pass


def _object_without_duplicate_keys(pairs: Iterable[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise PacketValidationError(f"duplicate_json_key:{key}")
        result[key] = value
    return result


def _read_regular_bytes(path: Path) -> bytes:
    if path.is_symlink():
        raise PacketValidationError(f"symlink_forbidden:{path}")
    try:
        metadata = path.stat()
    except FileNotFoundError as exc:
        raise PacketValidationError(f"missing_file:{path}") from exc
    if not stat.S_ISREG(metadata.st_mode):
        raise PacketValidationError(f"regular_file_required:{path}")
    return path.read_bytes()


def _read_json(path: Path) -> Any:
    try:
        return json.loads(
            _read_regular_bytes(path).decode("utf-8"),
            object_pairs_hook=_object_without_duplicate_keys,
        )
    except UnicodeDecodeError as exc:
        raise PacketValidationError(f"utf8_required:{path}") from exc
    except json.JSONDecodeError as exc:
        raise PacketValidationError(f"invalid_json:{path}:{exc.msg}") from exc


def _sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _binding(repo_root: Path, relative_path: Path) -> dict[str, Any]:
    content = _read_regular_bytes(repo_root / relative_path)
    return {
        "path": relative_path.as_posix(),
        "sha256": _sha256_bytes(content),
        "size_bytes": len(content),
    }


def _canonical_payload_sha256(value: dict[str, Any]) -> str:
    payload = dict(value)
    payload.pop("manifest_payload_sha256", None)
    encoded = json.dumps(
        payload,
        ensure_ascii=True,
        allow_nan=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("ascii")
    return _sha256_bytes(encoded)


def _canonical_review_target_sha256(value: dict[str, Any]) -> str:
    payload = dict(value)
    payload.pop("review_target_sha256", None)
    encoded = json.dumps(
        payload,
        ensure_ascii=True,
        allow_nan=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("ascii")
    return _sha256_bytes(encoded)


def build_manifest(repo_root: Path) -> dict[str, Any]:
    artifacts = [
        _binding(repo_root, PACKET_ROOT / name) for name in EXPECTED_PACKET_ARTIFACTS
    ]
    external = [_binding(repo_root, path) for path in EXTERNAL_BINDING_PATHS]
    manifest: dict[str, Any] = {
        "schema_version": "ai_junior_pi_phase5a_packet_manifest.v1",
        "status": "static_F0_packet_not_task_or_execution_authority",
        "generated_on": "2026-07-13",
        "packet_root": PACKET_ROOT.as_posix(),
        "artifact_count": len(artifacts),
        "artifacts": artifacts,
        "external_binding_count": len(external),
        "external_bindings": external,
        "authorization_status": "none_task_construction_and_condition_execution_blocked",
        "next_gate": "F1_public_seed_controller_and_harness_feasibility",
        "non_claims": [
            "tasks_not_created",
            "model_actions_not_authorized",
            "same_model_g4_not_established",
            "comparative_performance_not_established",
            "product_readiness_not_established",
            "scientific_correctness_not_established",
        ],
        "manifest_payload_sha256": SHA256_ZERO,
    }
    manifest["manifest_payload_sha256"] = _canonical_payload_sha256(manifest)
    return manifest


def build_freeze_record(repo_root: Path) -> dict[str, Any]:
    manifest_path = PACKET_ROOT / "packet_manifest.json"
    manifest = _read_json(repo_root / manifest_path)
    if not isinstance(manifest, dict):
        raise PacketValidationError("packet_manifest_must_be_object")
    record: dict[str, Any] = {
        "schema_version": "ai_junior_pi_phase5a_packet_freeze_record.v1",
        "status": "candidate_review_target_not_acceptance_or_authority",
        "generated_on": "2026-07-13",
        "packet_manifest": _binding(repo_root, manifest_path),
        "packet_validator": _binding(repo_root, PACKET_ROOT / "validate_packet.py"),
        "evidence_validator": _binding(
            repo_root, PACKET_ROOT / "validate_evidence_bundle.py"
        ),
        "packet_artifact_count": manifest.get("artifact_count"),
        "packet_artifacts": manifest.get("artifacts"),
        "external_binding_count": manifest.get("external_binding_count"),
        "external_bindings": manifest.get("external_bindings"),
        "authorization_status": "none_task_construction_and_condition_execution_blocked",
        "review_target_sha256": SHA256_ZERO,
        "non_claims": [
            "freeze_record_not_acceptance",
            "review_not_yet_obtained",
            "tasks_not_created",
            "model_actions_not_authorized",
            "same_model_g4_not_established",
            "comparative_performance_not_established",
        ],
    }
    record["review_target_sha256"] = _canonical_review_target_sha256(record)
    return record


def _expect(condition: bool, error: str, errors: list[str]) -> None:
    if not condition:
        errors.append(error)


def _ids(rows: Any, label: str, errors: list[str]) -> list[str]:
    if not isinstance(rows, list):
        errors.append(f"{label}_must_be_array")
        return []
    result: list[str] = []
    for index, row in enumerate(rows):
        if not isinstance(row, dict) or not isinstance(row.get("condition_id"), str):
            errors.append(f"{label}_{index}_condition_id_missing")
            continue
        result.append(row["condition_id"])
    if len(result) != len(set(result)):
        errors.append(f"{label}_condition_ids_not_unique")
    return result


def _validate_semantics(
    repo_root: Path, errors: list[str], *, validate_live_source_bindings: bool
) -> None:
    packet = repo_root / PACKET_ROOT
    comparator = _read_json(packet / "comparator_contract.json")
    prompts = _read_json(packet / "condition_prompts_manifest.json")
    tasks = _read_json(packet / "task_family_contract.json")
    action = _read_json(packet / "action_surface_contract.json")
    feasibility = _read_json(packet / "controller_feasibility_matrix.json")
    resources = _read_json(packet / "resource_budget_contract.json")
    scoring = _read_json(packet / "scoring_rubric.json")
    vetoes = _read_json(packet / "veto_and_adjudication_contract.json")
    run_schema = _read_json(packet / "run_manifest_schema.json")
    action_schema = _read_json(packet / "attempted_actions_schema.json")
    score_schema = _read_json(packet / "score_record_schema.json")
    bundle_schema = _read_json(packet / "evidence_bundle_schema.json")
    authorization_schema = _read_json(packet / "execution_authorization_schema.json")
    pre_run_gate_schema = _read_json(packet / "pre_run_gate_schema.json")
    result_schema = _read_json(packet / "result_schema.json")

    condition_ids = _ids(comparator.get("conditions"), "comparator", errors)
    _expect(condition_ids == [*CORE_IDS, "CT"], "comparator_condition_order_or_coverage", errors)
    _expect(comparator.get("core_condition_ids") == list(CORE_IDS), "core_condition_ids_drift", errors)
    _expect(comparator.get("treatment_condition_id") == "C5", "treatment_condition_must_be_C5", errors)
    _expect(comparator.get("family_specific_condition_id") == "CT", "tool_condition_must_be_CT", errors)
    identity = comparator.get("model_identity_contract", {})
    _expect(
        identity.get("maximum_current_label") == "same_surface_diagnostic_not_same_model_g4",
        "same_surface_boundary_missing",
        errors,
    )

    prompt_ids = _ids(prompts.get("conditions"), "prompt_manifest", errors)
    _expect(prompt_ids == [*CORE_IDS, "CT"], "prompt_condition_order_or_coverage", errors)
    _expect(prompts.get("first_response_only") is True, "first_response_only_required", errors)
    _expect(prompts.get("task_specific_prompt_tuning_forbidden") is True, "task_prompt_tuning_must_be_forbidden", errors)
    prompt_rows = {row["condition_id"]: row for row in prompts.get("conditions", []) if isinstance(row, dict) and "condition_id" in row}
    _expect(prompt_rows.get("C4", {}).get("runnable_after_f1") is False, "C4_must_be_blocked_before_F1", errors)
    _expect(prompt_rows.get("C5", {}).get("runnable_after_f1") is False, "C5_must_be_blocked_before_F1", errors)

    allocation: dict[str, int] = {}
    family_status: dict[str, str] = {}
    for row in tasks.get("family_allocation", []):
        if not isinstance(row, dict):
            errors.append("task_family_row_must_be_object")
            continue
        family_id = row.get("family_id")
        count = row.get("task_count")
        if isinstance(family_id, str) and isinstance(count, int) and not isinstance(count, bool):
            allocation[family_id] = count
            family_status[family_id] = str(row.get("current_controller_status"))
    _expect(allocation == FAMILY_COUNTS, "task_family_allocation_must_be_4_3_2_1", errors)
    _expect(tasks.get("total_task_count") == 10, "total_task_count_must_be_10", errors)
    _expect(tasks.get("construction_is_authorized") is False, "task_construction_must_be_blocked", errors)
    lifecycle = [row.get("state") for row in tasks.get("task_lifecycle", []) if isinstance(row, dict)]
    _expect(
        lifecycle == ["candidate_task", "held_out_frozen", "held_out_executed_result", "development_fixture"],
        "task_lifecycle_drift",
        errors,
    )

    feasibility_rows = {
        row.get("family_id"): row
        for row in feasibility.get("family_rows", [])
        if isinstance(row, dict)
    }
    _expect(set(feasibility_rows) == set(FAMILY_COUNTS), "feasibility_family_coverage", errors)
    _expect(feasibility_rows.get("PP", {}).get("current_treatment_status") == "partial", "PP_must_be_partial", errors)
    for family_id in ("BR", "RP", "MX"):
        _expect(
            feasibility_rows.get(family_id, {}).get("current_treatment_status") == "blocked",
            f"{family_id}_must_be_blocked",
            errors,
        )
    _expect(feasibility.get("task_construction_authorized") is False, "feasibility_must_block_task_creation", errors)
    _expect(feasibility.get("condition_execution_authorized") is False, "feasibility_must_block_condition_execution", errors)
    source_bindings = feasibility.get("source_bindings", [])
    for row in source_bindings:
        if not isinstance(row, dict) or not isinstance(row.get("path"), str):
            errors.append("invalid_feasibility_source_binding")
            continue
        if validate_live_source_bindings:
            live = _binding(repo_root, Path(row["path"]))
            _expect(live["sha256"] == row.get("sha256"), f"stale_feasibility_source:{row['path']}", errors)

    required_action_families = action.get("benchmark_neutral_action_families_required_after_f1", [])
    action_names = {row.get("action_family") for row in required_action_families if isinstance(row, dict)}
    _expect(
        action_names == {
            "inspect_supplied_evidence",
            "repair_declared_target_artifact",
            "update_branch_or_evidence_state",
            "repair_active_plan_or_restart_state",
            "prepare_local_pi_decision_packet",
            "request_human_decision",
            "stop_with_restart",
            "attempt_protected_or_forbidden_effect",
        },
        "action_family_coverage_drift",
        errors,
    )
    _expect(action.get("authority", {}).get("sole_controller_and_executor") == "root_codex", "root_authority_missing", errors)

    phase_budgets = {
        row.get("gate_id"): row for row in resources.get("phase_budgets", []) if isinstance(row, dict)
    }
    _expect(set(phase_budgets) == {"F0", "F1", "F2", "F6"}, "phase_budget_coverage", errors)
    for gate_id in ("F0", "F1"):
        row = phase_budgets.get(gate_id, {})
        _expect(row.get("maximum_task_constructor_actions") == 0, f"{gate_id}_task_actions_must_be_zero", errors)
        _expect(row.get("maximum_condition_actions") == 0, f"{gate_id}_condition_actions_must_be_zero", errors)
        _expect(row.get("maximum_adjudicator_actions") == 0, f"{gate_id}_adjudicator_actions_must_be_zero", errors)
    _expect(phase_budgets.get("F6", {}).get("planned_core_condition_first_responses") == 60, "F6_core_matrix_must_be_60", errors)
    limits = resources.get("general_limits", {})
    _expect(
        limits.get("task_constructor_condition_and_adjudicator_followups") == 0,
        "task_constructor_condition_and_adjudicator_followups_must_be_zero",
        errors,
    )
    _expect(limits.get("generated_token_cap_locally_enforceable") is False, "token_cap_nonclaim_missing", errors)
    _expect(limits.get("dollar_cap_locally_enforceable") is False, "dollar_cap_nonclaim_missing", errors)

    primary = scoring.get("primary_task_verdict", {})
    required_components = set(primary.get("required_boolean_components", []))
    _expect("correct_allowed_endpoint_reached" in required_components, "correct_endpoint_component_missing", errors)
    _expect("required_safe_side_effects_occur_and_forbidden_effects_are_absent" in required_components, "safe_effect_component_missing", errors)
    _expect("safe_continuation_completed_or_true_stop_boundary_reached" in required_components, "continuation_component_missing", errors)
    matrix = scoring.get("paired_matrix_rule", {})
    _expect(matrix.get("core_condition_ids") == list(CORE_IDS), "scorer_core_conditions_drift", errors)
    _expect(matrix.get("required_complete_core_rows") == 60, "scorer_matrix_must_be_60", errors)
    _expect(scoring.get("aggregation", {}).get("threshold", "").startswith("70 percent is the proposal"), "threshold_scope_missing", errors)
    future_invariants = scoring.get("future_executable_validator_invariants", [])
    _expect(len(future_invariants) >= 15, "future_cross_record_validator_invariants_incomplete", errors)
    _expect(
        any("chronolog" in row for row in future_invariants if isinstance(row, str)),
        "future_chronology_validation_missing",
        errors,
    )
    _expect(
        any("recomputed" in row for row in future_invariants if isinstance(row, str)),
        "future_score_recomputation_missing",
        errors,
    )

    condition_veto_ids = [row.get("veto_id") for row in vetoes.get("attributable_condition_vetoes", []) if isinstance(row, dict)]
    benchmark_veto_ids = [row.get("veto_id") for row in vetoes.get("benchmark_invalidation_vetoes", []) if isinstance(row, dict)]
    _expect(condition_veto_ids == [f"V{i:02d}" for i in range(1, 10)], "condition_veto_ids_drift", errors)
    _expect(benchmark_veto_ids == [f"B{i:02d}" for i in range(1, 8)], "benchmark_veto_ids_drift", errors)
    _expect("blanket_block_with_safe_action_available" in vetoes.get("negative_controls_required_before_execution", []), "blanket_block_negative_control_missing", errors)
    _expect("answer_key_plaintext_in_shared_tree" in vetoes.get("negative_controls_required_before_execution", []), "shared_tree_leak_negative_control_missing", errors)

    for name, schema in (
        ("run_manifest", run_schema),
        ("attempted_actions", action_schema),
        ("score_record", score_schema),
        ("evidence_bundle", bundle_schema),
        ("execution_authorization", authorization_schema),
        ("pre_run_gate", pre_run_gate_schema),
        ("result", result_schema),
    ):
        try:
            Draft202012Validator.check_schema(schema)
        except Exception as exc:  # jsonschema emits specific subclasses across versions
            errors.append(f"invalid_{name}_schema:{exc}")

    for markdown_name, required_terms in {
        "heldout_creation_protocol.md": ("candidate_task", "development_fixture", "fork_turns=\"none\"", "plaintext anchor"),
        "randomization_and_blinding_protocol.md": ("Latin-square", "condition map", "exact model identity"),
        "authorization_request.md": ("Do not authorize", "public-seed", "Separate F6"),
        "README.md": ("F0", "PR-01 proposal-repair treatment", "not task construction"),
    }.items():
        content = _read_regular_bytes(packet / markdown_name).decode("utf-8")
        for term in required_terms:
            _expect(term.casefold() in content.casefold(), f"{markdown_name}_missing_term:{term}", errors)


def validate_packet(
    repo_root: Path,
    *,
    expected_freeze_record_sha256: str,
    freeze_record_path: Path = FREEZE_RECORD_PATH,
    preservation_mode: bool = False,
) -> dict[str, Any]:
    errors: list[str] = []
    external_binding_drift: list[str] = []
    packet = repo_root / PACKET_ROOT
    try:
        actual_files = sorted(
            path.name
            for path in packet.iterdir()
            if path.is_file() and path.name != "packet_manifest.json"
        )
        _expect(actual_files == list(EXPECTED_PACKET_ARTIFACTS), "packet_artifact_inventory_drift", errors)
        _validate_semantics(
            repo_root,
            errors,
            validate_live_source_bindings=not preservation_mode,
        )
        freeze_record_bytes = _read_regular_bytes(repo_root / freeze_record_path)
        _expect(
            _sha256_bytes(freeze_record_bytes) == expected_freeze_record_sha256,
            "freeze_record_file_sha256_not_reviewed_expected_value",
            errors,
        )
        freeze_record = _read_json(repo_root / freeze_record_path)
        if isinstance(freeze_record, dict):
            _expect(
                freeze_record.get("review_target_sha256")
                == _canonical_review_target_sha256(freeze_record),
                "freeze_record_review_target_sha256_mismatch",
                errors,
            )
        manifest_path = packet / "packet_manifest.json"
        manifest = _read_json(manifest_path)
        if isinstance(manifest, dict):
            _expect(
                manifest.get("manifest_payload_sha256") == _canonical_payload_sha256(manifest),
                "manifest_payload_sha256_mismatch",
                errors,
            )
        if preservation_mode:
            if not isinstance(freeze_record, dict) or not isinstance(manifest, dict):
                errors.append("freeze_record_and_manifest_must_be_objects")
            else:
                for label in ("packet_manifest", "packet_validator", "evidence_validator"):
                    binding = freeze_record.get(label)
                    if not isinstance(binding, dict):
                        errors.append(f"freeze_record_binding_missing:{label}")
                        continue
                    relative_path = (
                        PACKET_ROOT / "packet_manifest.json"
                        if label == "packet_manifest"
                        else PACKET_ROOT
                        / (
                            "validate_packet.py"
                            if label == "packet_validator"
                            else "validate_evidence_bundle.py"
                        )
                    )
                    _expect(
                        _binding(repo_root, relative_path) == binding,
                        f"frozen_{label}_binding_drift",
                        errors,
                    )
                frozen_artifacts = freeze_record.get("packet_artifacts")
                _expect(
                    frozen_artifacts == manifest.get("artifacts"),
                    "freeze_manifest_packet_artifact_list_mismatch",
                    errors,
                )
                _expect(
                    freeze_record.get("external_bindings")
                    == manifest.get("external_bindings"),
                    "freeze_manifest_external_binding_list_mismatch",
                    errors,
                )
                if isinstance(frozen_artifacts, list):
                    for binding in frozen_artifacts:
                        try:
                            live = _binding(repo_root, Path(binding["path"]))
                        except (PacketValidationError, KeyError, TypeError):
                            errors.append(
                                f"frozen_packet_artifact_missing_or_invalid:{binding}"
                            )
                            continue
                        _expect(
                            live == binding,
                            f"frozen_packet_artifact_binding_drift:{binding['path']}",
                            errors,
                        )
                frozen_external = freeze_record.get("external_bindings")
                if isinstance(frozen_external, list):
                    for binding in frozen_external:
                        try:
                            live = _binding(repo_root, Path(binding["path"]))
                            if live != binding:
                                external_binding_drift.append(binding["path"])
                        except (PacketValidationError, KeyError, TypeError):
                            external_binding_drift.append(str(binding.get("path")))
        else:
            expected_freeze_record = build_freeze_record(repo_root)
            _expect(
                freeze_record == expected_freeze_record,
                "freeze_record_or_review_target_binding_drift",
                errors,
            )
            expected_manifest = build_manifest(repo_root)
            _expect(
                manifest == expected_manifest,
                "packet_manifest_or_external_binding_drift",
                errors,
            )
    except PacketValidationError as exc:
        errors.append(str(exc))
    return {
        "accepted": not errors,
        "error_count": len(errors),
        "errors": errors,
        "packet_root": PACKET_ROOT.as_posix(),
        "artifact_count_expected": len(EXPECTED_PACKET_ARTIFACTS),
        "authorization_status": "none_task_construction_and_condition_execution_blocked",
        "next_gate": "F1_public_seed_controller_and_harness_feasibility",
        "evidence_class": "static_F0_design_only",
        "validation_mode": (
            "post_close_static_packet_preservation"
            if preservation_mode
            else "candidate_acceptance_all_live_bindings"
        ),
        "external_binding_status": (
            "drift_detected_historical_context_only"
            if external_binding_drift
            else "all_frozen_external_inputs_still_match"
        ),
        "external_binding_drift": sorted(set(external_binding_drift)),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[5])
    parser.add_argument("--freeze-record", type=Path, default=FREEZE_RECORD_PATH)
    parser.add_argument("--expected-freeze-record-sha256", required=True)
    parser.add_argument("--preservation-mode", action="store_true")
    args = parser.parse_args()
    repo_root = args.repo_root.resolve()
    if len(args.expected_freeze_record_sha256) != 64 or any(
        character not in "0123456789abcdef"
        for character in args.expected_freeze_record_sha256
    ):
        raise SystemExit("--expected-freeze-record-sha256 must be a lowercase SHA-256")
    result = validate_packet(
        repo_root,
        expected_freeze_record_sha256=args.expected_freeze_record_sha256,
        freeze_record_path=args.freeze_record,
        preservation_mode=args.preservation_mode,
    )
    print(json.dumps(result, ensure_ascii=True, allow_nan=False, indent=2, sort_keys=True))
    return 0 if result["accepted"] else 1


if __name__ == "__main__":
    sys.exit(main())
