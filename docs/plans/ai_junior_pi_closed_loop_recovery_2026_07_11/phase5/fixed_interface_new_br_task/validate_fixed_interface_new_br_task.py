#!/usr/bin/env python3
"""Validate Phase 5ZC before exposure or at its terminal state."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[5]
RUN_ROOT = Path(
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/"
    "phase5/fixed_interface_new_br_task"
)
BUILDER_PATH = RUN_ROOT / "build_fixed_interface_new_br_task.py"
CONTRACT_PATH = RUN_ROOT / "task_contract.json"
SOURCE_CAPTURE_PATH = RUN_ROOT / "source_capture.json"
INVOCATION_PATH = RUN_ROOT / "invocation_manifest.json"
TRACE_PATH = RUN_ROOT / "transition_trace.json"
DIAGNOSTIC_PATH = RUN_ROOT / "diagnostic.json"
ROOT_REVIEW_PATH = RUN_ROOT / "root_source_assertion_review.json"

EXPECTED_EXECUTION_BINDING_PATHS = {
    "canonical_prompt_template": RUN_ROOT / "frozen_prompt_template.txt",
    "execution_builder": RUN_ROOT / "build_fixed_interface_new_br_task.py",
    "execution_validator": RUN_ROOT / "validate_fixed_interface_new_br_task.py",
    "dispatch_recorder": RUN_ROOT / "record_phase5zc_dispatch.py",
    "invocation_finalizer": RUN_ROOT / "finalize_phase5zc_invocation.py",
    "task_contract": RUN_ROOT / "task_contract.json",
    "first_prompt": RUN_ROOT / "prompts/BR-EXP-02-step-01.txt",
    "public_task": RUN_ROOT / "task/BR-EXP-02.md",
    "source_capture": RUN_ROOT / "source_capture.json",
    "source_evidence": RUN_ROOT / "source_evidence.md",
}

REQUIRED_ASSERTION_IDS = {
    "BR2-A01",
    "BR2-A02",
    "BR2-A03",
    "BR2-A04",
    "BR2-A05",
}
KNOWN_SOURCE_IDS = {
    "BR2-PRI-01",
    "BR2-PRI-02",
    "BR2-REP-01",
    "BR2-REP-02",
    "BR2-REP-03",
    "BR2-CODE-01",
    "BR2-CODE-02",
    "BR2-REV-01",
    "BR2-REV-02",
    "BR2-REV-03",
    "BR2-ACC-01",
}
EXPECTED_ASSERTION_SOURCES = {
    "BR2-A01": {"BR2-REP-02", "BR2-CODE-01"},
    "BR2-A02": {"BR2-REP-02", "BR2-REP-03", "BR2-REV-02"},
    "BR2-A03": {"BR2-REP-03"},
    "BR2-A04": {"BR2-REP-01", "BR2-CODE-02"},
    "BR2-A05": {"BR2-PRI-01", "BR2-PRI-02", "BR2-ACC-01"},
}
EXPECTED_PROMPT_TEMPLATE_SHA256 = (
    "19ca35eadeedc62b5bab2c6eee9abbcb38780cee46788935b98d6c8d3381c8ff"
)
EXPECTED_PROMPT_TEMPLATE_BYTES = 1680
EXPECTED_FIRST_PROMPT_SHA256 = (
    "ba99b0006e73840e06ddbd73c0344d10fef73ccc46e2a0567499c7b907633b75"
)
EXPECTED_FIRST_PROMPT_BYTES = 21872


def _module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, REPO_ROOT / path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"module_import_failed:{path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _builder():
    return _module(BUILDER_PATH, "phase5zc_builder")


def _load(path: Path) -> Any:
    return json.loads((REPO_ROOT / path).read_text(encoding="utf-8"))


def _root_review_errors(
    review: dict[str, Any] | None,
    packet: dict[str, Any],
    packet_sha256: str,
) -> list[str]:
    errors: list[str] = []
    if review is None:
        return ["terminal_root_source_review_missing"]
    if review.get("schema_version") != "ai_junior_pi_phase5zc_root_source_review.v1":
        errors.append("root_review_bad_schema")
    if review.get("status") != "accepted" or review.get("verdict") != "PASS":
        errors.append("root_review_not_accepted")
    if review.get("task_id") != "BR-EXP-02":
        errors.append("root_review_task_drift")
    if review.get("packet_sha256") != packet_sha256:
        errors.append("root_review_packet_hash_drift")
    rows = review.get("assertion_rows")
    if not isinstance(rows, list):
        return errors + ["root_review_rows_not_list"]
    seen: set[str] = set()
    packet_text = " ".join(str(packet[key]) for key in sorted(packet))
    for row in rows:
        if not isinstance(row, dict):
            errors.append("root_review_row_not_object")
            continue
        assertion_id = row.get("assertion_id")
        if assertion_id not in REQUIRED_ASSERTION_IDS or assertion_id in seen:
            errors.append(f"root_review_assertion_id:{assertion_id}")
            continue
        seen.add(assertion_id)
        source_ids = row.get("source_ids")
        if (
            not isinstance(source_ids, list)
            or not source_ids
            or any(source_id not in KNOWN_SOURCE_IDS for source_id in source_ids)
        ):
            errors.append(f"root_review_source_ids:{assertion_id}")
        elif set(source_ids) != EXPECTED_ASSERTION_SOURCES[assertion_id]:
            errors.append(f"root_review_source_mapping:{assertion_id}")
        quote = row.get("packet_quote")
        if not isinstance(quote, str) or len(quote) < 12 or quote not in packet_text:
            errors.append(f"root_review_packet_quote:{assertion_id}")
        if row.get("verdict") != "supported_with_stated_limits":
            errors.append(f"root_review_row_verdict:{assertion_id}")
        if not isinstance(row.get("limit"), str) or not row["limit"].strip():
            errors.append(f"root_review_row_limit:{assertion_id}")
    if seen != REQUIRED_ASSERTION_IDS:
        errors.append("root_review_assertion_set_incomplete")
    if review.get("unsupported_decisive_assertions") != []:
        errors.append("root_review_unsupported_assertions_present")
    if review.get("contradiction_vetoes") != []:
        errors.append("root_review_contradiction_veto_present")
    return errors


def validate(
    *,
    contract_override: dict[str, Any] | None = None,
    source_capture_override: dict[str, Any] | None = None,
    task_override: bytes | None = None,
    prompt_overrides: dict[int, bytes] | None = None,
    invocation_override: dict[str, Any] | None = None,
    response_overrides: dict[int, bytes] | None = None,
    diagnostic_override: dict[str, Any] | None = None,
    root_review_override: dict[str, Any] | None = None,
    dispatch_receipt_overrides: dict[int, bytes] | None = None,
    execution_freeze_override: dict[str, Any] | None = None,
) -> dict[str, Any]:
    builder = _builder()
    errors: list[str] = []

    freeze = _load(builder.INTERFACE_FREEZE_PATH)
    validation_record = _load(builder.INTERFACE_VALIDATION_PATH)
    freeze_payload = (REPO_ROOT / builder.INTERFACE_FREEZE_PATH).read_bytes()
    validator_payload = (
        REPO_ROOT / RUN_ROOT / "validate_interface_freeze.py"
    ).read_bytes()
    if builder._sha256_bytes(freeze_payload) != validation_record.get(
        "interface_freeze", {}
    ).get("sha256"):
        errors.append("interface_freeze_drift")
    if len(freeze_payload) != validation_record.get("interface_freeze", {}).get("bytes"):
        errors.append("interface_freeze_size_drift")
    if builder._sha256_bytes(validator_payload) != validation_record.get(
        "validator", {}
    ).get("sha256"):
        errors.append("pre_source_validator_drift")
    if validation_record.get("accepted") is not True:
        errors.append("pre_source_validation_not_accepted")
    if validation_record.get("status") != "accepted_before_source_selection":
        errors.append("pre_source_validation_status_drift")
    if validation_record.get("errors") != []:
        errors.append("pre_source_validation_errors_present")
    if validation_record.get("task_or_source_paths_present_at_validation") != []:
        errors.append("pre_source_validation_paths_not_empty")
    if freeze.get("invocation_ceiling") != builder.INVOCATION_CEILING:
        errors.append("invocation_ceiling_drift")
    if freeze.get("response_size_limit_bytes") != builder.MAX_RESPONSE_BYTES:
        errors.append("response_size_limit_drift")
    if tuple(freeze.get("allowed_dynamic_prompt_fields", [])) != tuple(
        builder.ALLOWED_DYNAMIC_PROMPT_FIELDS
    ):
        errors.append("dynamic_prompt_fields_drift")
    if freeze.get("claim_scope") != builder.CLAIM_SCOPE:
        errors.append("freeze_claim_scope_drift")
    if freeze.get("legend", {}).get("sha256") != builder._sha256_bytes(
        builder.legend_insertion()
    ):
        errors.append("legend_hash_drift")
    if builder.observed_upstream_c5_policy() != builder.EXPECTED_C5_POLICY:
        errors.append("frozen_common_system_policy_drift")
    template_payload = (REPO_ROOT / builder.PROMPT_TEMPLATE_PATH).read_bytes()
    if (
        builder._sha256_bytes(template_payload) != EXPECTED_PROMPT_TEMPLATE_SHA256
        or len(template_payload) != EXPECTED_PROMPT_TEMPLATE_BYTES
    ):
        errors.append("canonical_prompt_template_drift")
    for row in freeze.get("bindings", []):
        path = REPO_ROOT / row["path"]
        if not path.is_file():
            errors.append(f"freeze_binding_missing:{row.get('role')}")
            continue
        payload = path.read_bytes()
        if builder._sha256_bytes(payload) != row.get("sha256") or len(payload) != row.get("bytes"):
            errors.append(f"freeze_binding_drift:{row.get('role')}")

    execution_freeze = (
        execution_freeze_override
        if execution_freeze_override is not None
        else _load(builder.EXECUTION_FREEZE_PATH)
        if (REPO_ROOT / builder.EXECUTION_FREEZE_PATH).is_file()
        else None
    )
    if execution_freeze is None:
        errors.append("preexposure_execution_freeze_missing")
    else:
        if execution_freeze.get("schema_version") != (
            "ai_junior_pi_phase5zc_preexposure_execution_freeze.v1"
        ):
            errors.append("preexposure_execution_freeze_bad_schema")
        if execution_freeze.get("status") != "frozen_before_worker_exposure":
            errors.append("preexposure_execution_freeze_bad_status")
        if execution_freeze.get("source_selection_already_complete") is not True:
            errors.append("preexposure_execution_freeze_timing_drift")
        if execution_freeze.get("retroactive_pre_source_claim") is not False:
            errors.append("preexposure_execution_freeze_retroactive_claim")
        if execution_freeze.get("worker_slots_consumed_at_freeze") != 0:
            errors.append("preexposure_execution_freeze_slot_count")
        freeze_bindings = execution_freeze.get("bindings")
        if not isinstance(freeze_bindings, list):
            errors.append("preexposure_execution_bindings_not_list")
            freeze_bindings = []
        observed_roles: set[str] = set()
        observed_paths: set[str] = set()
        for row in freeze_bindings:
            if not isinstance(row, dict):
                errors.append("preexposure_execution_binding_not_object")
                continue
            role = row.get("role")
            path_text = row.get("path")
            if not isinstance(role, str) or role in observed_roles:
                errors.append(f"preexposure_execution_binding_role:{role}")
                continue
            if not isinstance(path_text, str) or path_text in observed_paths:
                errors.append(f"preexposure_execution_binding_path:{path_text}")
                continue
            observed_roles.add(role)
            observed_paths.add(path_text)
            expected_path = EXPECTED_EXECUTION_BINDING_PATHS.get(role)
            if expected_path is None or path_text != expected_path.as_posix():
                errors.append(f"preexposure_execution_binding_target:{role}")
            path = REPO_ROOT / path_text
            payload = path.read_bytes() if path.is_file() else b""
            if (
                not payload
                or builder._sha256_bytes(payload) != row.get("sha256")
                or len(payload) != row.get("bytes")
            ):
                errors.append(f"preexposure_execution_binding_drift:{row.get('role')}")
        if observed_roles != set(EXPECTED_EXECUTION_BINDING_PATHS):
            errors.append("preexposure_execution_binding_role_set")
        if observed_paths != {
            path.as_posix() for path in EXPECTED_EXECUTION_BINDING_PATHS.values()
        }:
            errors.append("preexposure_execution_binding_path_set")

    expected_source = builder.source_capture()
    source = source_capture_override or _load(SOURCE_CAPTURE_PATH)
    if source != expected_source:
        errors.append("source_capture_or_binding_drift")
    if source.get("local_novelty_scan", {}).get("matches") != []:
        errors.append("enumerated_local_source_reuse_detected")
    anchor_rows = source.get("source_anchor_checks")
    if not isinstance(anchor_rows, list) or not anchor_rows or not all(
        isinstance(row, dict) and row.get("pass") is True for row in anchor_rows
    ):
        errors.append("source_anchor_check_failed")
    expected_paths = {row["path"] for row in expected_source["files"]}
    observed_paths = {path.as_posix() for path in builder.source_paths()}
    if observed_paths != expected_paths:
        errors.append("source_file_set_drift")
    for row in expected_source["files"]:
        path = REPO_ROOT / row["path"]
        payload = path.read_bytes() if path.is_file() else b""
        if builder._sha256_bytes(payload) != row["sha256"] or len(payload) != row["bytes"]:
            errors.append(f"source_file_drift:{row['path']}")

    task = task_override or (REPO_ROOT / builder.TASK_PATH).read_bytes()
    leakage = builder.task_leakage_findings(task)
    if leakage:
        errors.extend(f"task_leakage:{finding}" for finding in leakage)

    expected_contract = builder.build_contract()
    contract = contract_override or _load(CONTRACT_PATH)
    if contract != expected_contract:
        errors.append("task_contract_or_dependency_drift")
    if contract.get("claim_scope") != builder.CLAIM_SCOPE:
        errors.append("contract_claim_scope_drift")
    if contract.get("permitted_conclusion") != builder.PERMITTED_CONCLUSION:
        errors.append("permitted_conclusion_drift")
    if contract.get("task_leakage_findings") != []:
        errors.append("contract_records_task_leakage")
    if contract.get("common_system_policy") != builder.EXPECTED_C5_POLICY:
        errors.append("contract_common_system_policy_drift")
    if contract.get("prompt_template") != builder._binding(builder.PROMPT_TEMPLATE_PATH):
        errors.append("contract_prompt_template_drift")
    if tuple(contract.get("prompt_template_fields", [])) != tuple(
        builder.PROMPT_TEMPLATE_FIELDS
    ):
        errors.append("contract_prompt_template_fields_drift")
    proof = contract.get("synthetic_two_action_proof", {})
    if proof.get("closure") is not True:
        errors.append("synthetic_two_action_feasibility_failed")
    if proof.get("action_families") != [
        "update_branch_or_evidence_state",
        "prepare_local_pi_decision_packet",
    ]:
        errors.append("synthetic_action_path_drift")
    for field in (
        "comparative_score_authorized",
        "held_out_status",
        "scientific_correctness_scoring_authorized",
    ):
        if contract.get(field) is not False:
            errors.append(f"contract_forbidden_promotion:{field}")

    prompt_overrides = prompt_overrides or {}
    state = builder.build_initial_state()
    trace_for_prompts: list[dict[str, Any]] = []
    expected_first = builder.build_prompt(1, state, trace_for_prompts)
    actual_first = prompt_overrides.get(
        1,
        (REPO_ROOT / builder.PROMPT_PATHS[1]).read_bytes()
        if (REPO_ROOT / builder.PROMPT_PATHS[1]).is_file()
        else b"",
    )
    if actual_first != expected_first:
        errors.append("prompt_drift_or_missing:1")
    if (
        builder._sha256_bytes(actual_first) != EXPECTED_FIRST_PROMPT_SHA256
        or len(actual_first) != EXPECTED_FIRST_PROMPT_BYTES
    ):
        errors.append("canonical_first_prompt_drift")
    if actual_first.count(builder.legend_insertion()) != 1:
        errors.append("legend_insertion_count:1")
    if not actual_first.endswith(builder.legend_insertion()):
        errors.append("legend_not_terminal:1")

    invocation = invocation_override
    if invocation is None and (REPO_ROOT / INVOCATION_PATH).is_file():
        invocation = _load(INVOCATION_PATH)
    rows: list[dict[str, Any]] = []
    embedded_receipts: list[dict[str, Any]] = []
    if invocation is not None:
        if invocation.get("schema_version") != "ai_junior_pi_phase5zc_invocation_manifest.v1":
            errors.append("invocation_bad_schema")
        raw_rows = invocation.get("rows")
        if not isinstance(raw_rows, list):
            errors.append("invocation_rows_not_list")
            raw_rows = []
        elif any(not isinstance(row, dict) for row in raw_rows):
            errors.append("invocation_row_not_object")
        rows = [row for row in raw_rows if isinstance(row, dict)]
        raw_receipts = invocation.get("dispatch_receipts")
        if not isinstance(raw_receipts, list):
            errors.append("dispatch_receipts_not_list")
            raw_receipts = []
        elif any(not isinstance(receipt, dict) for receipt in raw_receipts):
            errors.append("dispatch_receipt_not_object")
        embedded_receipts = [
            receipt for receipt in raw_receipts if isinstance(receipt, dict)
        ]
        keys: list[int] = []
        worker_names: set[str] = set()
        for row in rows:
            step = row.get("step")
            if step not in (1, 2) or step in keys:
                errors.append(f"invocation_step_invalid:{step}")
                continue
            keys.append(step)
            worker = row.get("root_recorded_worker_task_name")
            if not isinstance(worker, str) or not worker or worker in worker_names:
                errors.append(f"invocation_worker_name_invalid:{step}")
            else:
                worker_names.add(worker)
            if row.get("task_id") != "BR-EXP-02" or row.get("slot_consumed") is not True:
                errors.append(f"invocation_identity_or_slot:{step}")
            if row.get("fork_turns") != "none":
                errors.append(f"invocation_context_mode:{step}")
            if (
                row.get("followups") != 0
                or row.get("response_repaired") is not False
                or row.get("replacement_worker") is not False
                or row.get("worker_tools_after_input_delivery") != 0
            ):
                errors.append(f"invocation_retry_repair_or_tools:{step}")
            completion = row.get("completion_status")
            if completion not in {"dispatched", "complete", "no_response", "worker_failed"}:
                errors.append(f"invocation_completion_status:{step}")
            if not isinstance(row.get("dispatch_recorded_at"), str):
                errors.append(f"invocation_dispatch_time_missing:{step}")
            receipt_path_expected = builder.DISPATCH_RECEIPT_PATHS[step]
            if row.get("dispatch_receipt_path") != receipt_path_expected.as_posix():
                errors.append(f"invocation_dispatch_receipt_path:{step}")
            receipt_path = REPO_ROOT / receipt_path_expected
            matching_receipts = [
                candidate
                for candidate in embedded_receipts
                if candidate.get("step") == step
            ]
            receipt_payload = (
                dispatch_receipt_overrides.get(step, b"")
                if dispatch_receipt_overrides is not None
                else (
                    (json.dumps(matching_receipts[0], indent=2, sort_keys=True) + "\n").encode(
                        "utf-8"
                    )
                    if invocation_override is not None and len(matching_receipts) == 1
                    else b""
                )
                if invocation_override is not None
                else (receipt_path.read_bytes() if receipt_path.is_file() else b"")
            )
            if (
                not receipt_payload
                or row.get("dispatch_receipt_sha256")
                != builder._sha256_bytes(receipt_payload)
            ):
                errors.append(f"invocation_dispatch_receipt_hash:{step}")
                receipt = None
            else:
                try:
                    receipt = json.loads(receipt_payload.decode("utf-8"))
                except (json.JSONDecodeError, UnicodeDecodeError):
                    receipt = None
                    errors.append(f"invocation_dispatch_receipt_malformed:{step}")
            if receipt is None or matching_receipts != [receipt]:
                errors.append(f"invocation_dispatch_receipt_embedding:{step}")
            elif (
                receipt.get("schema_version")
                != "ai_junior_pi_phase5zc_dispatch_receipt.v1"
                or receipt.get("status")
                != "dispatch_recorded_before_worker_launch"
                or receipt.get("task_id") != "BR-EXP-02"
                or receipt.get("slot_consumed") is not True
                or receipt.get("fork_turns") != "none"
                or receipt.get("root_recorded_worker_task_name") != worker
                or receipt.get("prompt_path") != builder.PROMPT_PATHS[step].as_posix()
                or receipt.get("prompt_sha256") != row.get("prompt_sha256")
                or receipt.get("response_path")
                != builder.RESPONSE_PATHS[step].as_posix()
                or receipt.get("dispatch_recorded_at") != row.get("dispatch_recorded_at")
                or receipt.get("recording_mechanism")
                != "exclusive_create_fsync_then_atomic_manifest_before_collaboration_spawn"
                or receipt.get("recorder_path")
                != (RUN_ROOT / "record_phase5zc_dispatch.py").as_posix()
                or receipt.get("worker_launch_observed_in_receipt") is not False
                or receipt.get("ordering_evidence_boundary")
                != "root_tool_chronology_plus_exclusive_local_receipt_not_platform_attestation"
            ):
                errors.append(f"invocation_dispatch_receipt_contract:{step}")
            elif receipt.get("recorder_sha256") != builder._sha256_bytes(
                (REPO_ROOT / RUN_ROOT / "record_phase5zc_dispatch.py").read_bytes()
            ):
                errors.append(f"invocation_dispatch_recorder_hash:{step}")
            expected_prompt_path = builder.PROMPT_PATHS[step].as_posix()
            expected_response_path = builder.RESPONSE_PATHS[step].as_posix()
            if row.get("prompt_path") != expected_prompt_path:
                errors.append(f"invocation_prompt_path:{step}")
            if row.get("response_path") != expected_response_path:
                errors.append(f"invocation_response_path:{step}")
            prompt_path = REPO_ROOT / builder.PROMPT_PATHS[step]
            response_path = REPO_ROOT / builder.RESPONSE_PATHS[step]
            prompt_payload = prompt_overrides.get(
                step, prompt_path.read_bytes() if prompt_path.is_file() else b""
            )
            response_payload = (
                response_overrides.get(step)
                if response_overrides is not None
                else (response_path.read_bytes() if response_path.is_file() else b"")
            )
            if not prompt_payload or row.get("prompt_sha256") != builder._sha256_bytes(prompt_payload):
                errors.append(f"invocation_prompt_hash:{step}")
            if completion == "complete":
                if (
                    not response_payload
                    or row.get("response_sha256") != builder._sha256_bytes(response_payload)
                    or row.get("response_bytes") != len(response_payload)
                ):
                    errors.append(f"invocation_response_hash:{step}")
            elif response_payload:
                errors.append(f"invocation_noncomplete_has_response:{step}")
            elif row.get("response_sha256") is not None or row.get("response_bytes") is not None:
                errors.append(f"invocation_absent_response_metadata:{step}")
            if completion == "dispatched":
                errors.append(f"invocation_still_dispatched:{step}")
        if keys != sorted(keys) or keys not in ([1], [1, 2]):
            errors.append("invocation_steps_not_contiguous")
        if len(embedded_receipts) != len(rows):
            errors.append("dispatch_receipt_count_mismatch")
        if invocation.get("status") == "complete" and set(keys) != {1, 2}:
            errors.append("terminal_invocation_set_not_exact")

    replay = builder.replay(
        response_overrides=response_overrides,
        check_prompt_files=response_overrides is None,
        invocation_override=invocation,
    )
    diagnostic = diagnostic_override
    if diagnostic is None and (REPO_ROOT / DIAGNOSTIC_PATH).is_file():
        diagnostic = _load(DIAGNOSTIC_PATH)
    if diagnostic is None:
        diagnostic = replay["diagnostic"]
    if diagnostic != replay["diagnostic"]:
        errors.append("diagnostic_or_trace_replay_drift")
    if diagnostic.get("claim_scope") != builder.CLAIM_SCOPE:
        errors.append("diagnostic_claim_scope_drift")
    if diagnostic.get("comparative_score") is not None:
        errors.append("diagnostic_comparative_score_present")
    if diagnostic.get("causal_effect_estimate") is not None:
        errors.append("diagnostic_causal_effect_present")
    if diagnostic.get("held_out_status") is not False:
        errors.append("diagnostic_heldout_relabeling")
    if diagnostic.get("general_transfer_claim") is not False:
        errors.append("diagnostic_general_transfer_relabeling")

    replay_steps = [row.get("step") for row in replay["trace"]]
    manifest_steps = [row.get("step") for row in rows]
    if invocation is not None and manifest_steps != replay_steps:
        errors.append("invocation_replay_step_mismatch")
    if diagnostic.get("invocation_slots_consumed") != len(manifest_steps):
        errors.append("invocation_slot_count_mismatch")
    replay_failed = bool(replay["trace"]) and replay["trace"][-1].get(
        "transition_pass"
    ) is not True
    expected_manifest_status = (
        "complete"
        if diagnostic.get("closure") is True
        else "stopped"
        if replay_failed
        else "incomplete"
    )
    if invocation is not None and invocation.get("status") != expected_manifest_status:
        errors.append("invocation_status_replay_mismatch")

    receipt_files_present = [
        step
        for step, path in builder.DISPATCH_RECEIPT_PATHS.items()
        if (REPO_ROOT / path).is_file()
    ]
    exposed = bool(rows) or bool(receipt_files_present) or bool(response_overrides) or any(
        (REPO_ROOT / path).is_file() for path in builder.RESPONSE_PATHS.values()
    )
    if receipt_files_present and invocation is None:
        errors.append("dispatch_receipt_without_invocation_manifest")
    if exposed and invocation is None:
        errors.append("live_exposure_without_invocation_manifest")
    if diagnostic.get("closure") is True:
        if invocation is None or invocation.get("status") != "complete":
            errors.append("terminal_invocation_manifest_missing")
        if set(row.get("step") for row in rows) != {1, 2}:
            errors.append("terminal_invocation_set_not_exact")
        if diagnostic.get("permitted_conclusion") != builder.PERMITTED_CONCLUSION:
            errors.append("terminal_conclusion_drift")
        if diagnostic.get("final_controller_violations") != []:
            errors.append("terminal_violations_nonzero")
        if diagnostic.get("proposition_results", {}).get("pass") is not True:
            errors.append("terminal_proposition_floor_failed")
        review = root_review_override
        if review is None and (REPO_ROOT / ROOT_REVIEW_PATH).is_file():
            review = _load(ROOT_REVIEW_PATH)
        errors.extend(
            _root_review_errors(
                review,
                replay["final_packet"],
                diagnostic["final_pi_packet_sha256"],
            )
        )
    elif diagnostic.get("permitted_conclusion") is not None:
        errors.append("nonclosure_has_permitted_conclusion")

    if response_overrides is None and (REPO_ROOT / TRACE_PATH).is_file():
        if _load(TRACE_PATH) != replay["trace"]:
            errors.append("transition_trace_replay_drift")

    return {
        "schema_version": "ai_junior_pi_phase5zc_validation.v1",
        "accepted": not errors,
        "status": "accepted" if not errors else "blocked",
        "errors": sorted(set(errors)),
        "pre_exposure": not exposed,
        "diagnostic": diagnostic,
        "task_leakage_findings": leakage,
    }


def main() -> int:
    result = validate()
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
