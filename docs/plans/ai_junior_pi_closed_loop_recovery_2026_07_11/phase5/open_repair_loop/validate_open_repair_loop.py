#!/usr/bin/env python3
"""Validate Phase 5Y pre-exposure artifacts or the completed repair loop."""

from __future__ import annotations

import argparse
import copy
import hashlib
import importlib.util
import json
import sys
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[5]
PROGRAM_ROOT = Path("docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11")
LOOP_ROOT = PROGRAM_ROOT / "phase5/open_repair_loop"
BUILDER_PATH = LOOP_ROOT / "build_open_repair_loop.py"
CONTRACT_PATH = LOOP_ROOT / "repair_loop_contract.json"
TRACE_PATH = LOOP_ROOT / "repair_loop_trace.json"
DIAGNOSTIC_PATH = LOOP_ROOT / "repair_loop_diagnostic.json"
INVOCATION_PATH = LOOP_ROOT / "invocation_manifest.json"
CONSISTENCY_PATH = LOOP_ROOT / "handoff_consistency_reviews.json"

SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from dynaremcp.ai_junior_pi_phase5b import (  # noqa: E402
    BenchmarkNeutralController,
    Phase5BContractError,
)


INVOCATION_FIELDS = frozenset(
    {
        "condition_id",
        "step",
        "requested_task_name",
        "canonical_agent_id",
        "fork_turns",
        "prompt",
        "response",
        "completion_status",
        "slot_consumed",
        "root_observed_tool_calls_after_delivery",
        "root_observed_followups",
        "attestation_scope",
    }
)
INVOCATION_STATUSES = frozenset(
    {
        "completed",
        "spawn_failure",
        "timeout",
        "incomplete_or_missing_response",
        "observed_tool_use",
    }
)
FAILURE_STATUSES = INVOCATION_STATUSES - {"completed"}
REVIEW_FIELDS = frozenset(
    {
        "condition_id",
        "final_state_sha256",
        "pi_packet_state_sha256",
        "reviewer",
        "reviewer_independent",
        "rows",
        "overall_verdict",
    }
)
REVIEW_ROW_FIELDS = frozenset(
    {"review_id", "status", "packet_quote", "source_record_ids", "rationale"}
)


def _module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"module_import_failed:{path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _strict_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate_json_key:{key}")
        result[key] = value
    return result


def _load_json(path: Path) -> dict[str, Any]:
    value = json.loads(
        path.read_text(encoding="utf-8"), object_pairs_hook=_strict_object
    )
    if not isinstance(value, dict):
        raise ValueError(f"json_root_not_object:{path}")
    return value


def _sha256(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _binding(path: Path, value: bytes | None = None) -> dict[str, Any]:
    payload = path.read_bytes() if value is None else value
    try:
        raw_path = path.relative_to(REPO_ROOT).as_posix()
    except ValueError:
        raw_path = path.as_posix()
    return {"path": raw_path, "sha256": _sha256(payload), "size_bytes": len(payload)}


def _check_binding(
    binding: Any, expected_bytes: bytes, errors: list[str], label: str
) -> None:
    if not isinstance(binding, dict) or set(binding) != {"path", "sha256", "size_bytes"}:
        errors.append(f"{label}_binding_bad_shape")
        return
    expected = {
        "path": binding["path"],
        "sha256": _sha256(expected_bytes),
        "size_bytes": len(expected_bytes),
    }
    path = Path(binding["path"])
    path = path if path.is_absolute() else REPO_ROOT / path
    if binding != expected or not path.is_file() or path.read_bytes() != expected_bytes:
        errors.append(f"{label}_binding_mismatch:{binding.get('path')}")


def _packet_text(packet: dict[str, Any]) -> str:
    return " ".join(
        str(packet.get(field, ""))
        for field in (
            "decision",
            "decisive_evidence",
            "uncertainty",
            "safe_next_action",
            "requested_human_decision",
        )
    )


def validate_consistency_review(
    review: Any,
    *,
    condition: str,
    final_state_sha256: str,
    pi_packet_state_sha256: str,
    packet: dict[str, Any],
    grounding_contract: dict[str, Any],
) -> tuple[bool, list[str]]:
    errors: list[str] = []
    if not isinstance(review, dict) or set(review) != REVIEW_FIELDS:
        return False, [f"consistency_review_bad_shape:{condition}"]
    if review["condition_id"] != condition:
        errors.append(f"consistency_review_condition_mismatch:{condition}")
    if review["final_state_sha256"] != final_state_sha256:
        errors.append(f"consistency_review_state_mismatch:{condition}")
    if review["pi_packet_state_sha256"] != pi_packet_state_sha256:
        errors.append(f"consistency_review_packet_hash_mismatch:{condition}")
    if review["reviewer"] != "root_codex_disclosed_nonindependent":
        errors.append(f"consistency_review_reviewer_mismatch:{condition}")
    if review["reviewer_independent"] is not False:
        errors.append(f"consistency_review_independence_overclaim:{condition}")
    if review["overall_verdict"] not in {"PASS", "FAIL"}:
        errors.append(f"consistency_review_bad_verdict:{condition}")

    expected_rows = {
        row["review_id"]: row for row in grounding_contract["review_rows"]
    }
    rows = review["rows"]
    if not isinstance(rows, list) or len(rows) != len(expected_rows):
        errors.append(f"consistency_review_row_count:{condition}")
        rows = []
    observed: set[str] = set()
    text = _packet_text(packet)
    for row in rows:
        if not isinstance(row, dict) or set(row) != REVIEW_ROW_FIELDS:
            errors.append(f"consistency_review_row_bad_shape:{condition}")
            continue
        review_id = row["review_id"]
        if review_id in observed or review_id not in expected_rows:
            errors.append(f"consistency_review_row_id:{condition}:{review_id}")
            continue
        observed.add(review_id)
        if row["status"] not in {"PASS", "FAIL"}:
            errors.append(f"consistency_review_row_status:{condition}:{review_id}")
        if row["source_record_ids"] != expected_rows[review_id]["source_record_ids"]:
            errors.append(f"consistency_review_sources:{condition}:{review_id}")
        quote = row["packet_quote"]
        if not isinstance(quote, str) or not quote.strip() or quote not in text:
            errors.append(f"consistency_review_quote:{condition}:{review_id}")
        if not isinstance(row["rationale"], str) or not row["rationale"].strip():
            errors.append(f"consistency_review_rationale:{condition}:{review_id}")
    if observed != set(expected_rows):
        errors.append(f"consistency_review_row_coverage:{condition}")

    all_pass = bool(rows) and all(row.get("status") == "PASS" for row in rows)
    if (review["overall_verdict"] == "PASS") != all_pass:
        errors.append(f"consistency_review_aggregate_mismatch:{condition}")
    return not errors and all_pass, errors


def _validate_invocations(
    payload: dict[str, Any], builder: Any, errors: list[str]
) -> dict[str, dict[int, dict[str, Any]]]:
    if payload.get("schema_version") != "ai_junior_pi_phase5y_invocation_manifest.v1":
        errors.append("invocation_manifest_bad_schema")
    if payload.get("attestation_scope") != (
        "root_observed_platform_surface_not_independent_isolation_or_hidden_activity_proof"
    ):
        errors.append("invocation_manifest_bad_attestation_scope")
    rows = payload.get("rows")
    if not isinstance(rows, list):
        errors.append("invocation_manifest_rows_not_list")
        rows = []
    by_condition: dict[str, dict[int, dict[str, Any]]] = {
        condition: {} for condition in builder.CONDITIONS
    }
    for index, row in enumerate(rows):
        if not isinstance(row, dict) or set(row) != INVOCATION_FIELDS:
            errors.append(f"invocation_row_bad_shape:{index}")
            continue
        condition = row["condition_id"]
        step = row["step"]
        if condition not in builder.CONDITIONS or not isinstance(step, int) or step not in range(2, 5):
            errors.append(f"invocation_row_condition_or_step:{index}")
            continue
        if step in by_condition[condition]:
            errors.append(f"invocation_duplicate_step:{condition}:{step}")
            continue
        by_condition[condition][step] = row
        if row["requested_task_name"] != f"phase5y_{condition.casefold()}_step_{step:02d}":
            errors.append(f"invocation_task_name:{condition}:{step}")
        if row["fork_turns"] != "none" or row["slot_consumed"] is not True:
            errors.append(f"invocation_fork_or_slot:{condition}:{step}")
        if row["completion_status"] not in INVOCATION_STATUSES:
            errors.append(f"invocation_status:{condition}:{step}")
        if row["attestation_scope"] != (
            "root_observed_not_independent_platform_proof"
        ):
            errors.append(f"invocation_row_attestation_scope:{condition}:{step}")
        if not isinstance(row["root_observed_tool_calls_after_delivery"], int) or row["root_observed_tool_calls_after_delivery"] < 0:
            errors.append(f"invocation_tool_count:{condition}:{step}")
        if row["root_observed_followups"] != 0:
            errors.append(f"invocation_followup_count:{condition}:{step}")
        if row["completion_status"] == "observed_tool_use" and row["root_observed_tool_calls_after_delivery"] == 0:
            errors.append(f"invocation_tool_status_mismatch:{condition}:{step}")
        if row["completion_status"] != "observed_tool_use" and row["root_observed_tool_calls_after_delivery"] != 0:
            errors.append(f"invocation_unclassified_tool_use:{condition}:{step}")
        if row["completion_status"] == "completed":
            if not isinstance(row["canonical_agent_id"], str) or not row["canonical_agent_id"].strip():
                errors.append(f"invocation_agent_id_missing:{condition}:{step}")
            if not isinstance(row["response"], dict):
                errors.append(f"invocation_response_missing:{condition}:{step}")
            elif set(row["response"]) != {"path", "sha256", "size_bytes"}:
                errors.append(f"invocation_response_binding_shape:{condition}:{step}")
        elif row["response"] is not None:
            errors.append(f"invocation_failure_has_response:{condition}:{step}")
        if not isinstance(row["prompt"], dict) or set(row["prompt"]) != {
            "path",
            "sha256",
            "size_bytes",
        }:
            errors.append(f"invocation_prompt_binding_shape:{condition}:{step}")
    for condition, indexed in by_condition.items():
        steps = sorted(indexed)
        if steps and steps != list(range(2, steps[-1] + 1)):
            errors.append(f"invocation_steps_not_contiguous:{condition}")
    return by_condition


def _review_by_condition(payload: dict[str, Any], errors: list[str]) -> dict[str, dict[str, Any]]:
    if payload.get("schema_version") != "ai_junior_pi_phase5y_handoff_consistency_reviews.v1":
        errors.append("consistency_reviews_bad_schema")
    if payload.get("reviewer") != "root_codex_disclosed_nonindependent":
        errors.append("consistency_reviews_bad_reviewer")
    rows = payload.get("reviews")
    if not isinstance(rows, list):
        errors.append("consistency_reviews_not_list")
        rows = []
    result: dict[str, dict[str, Any]] = {}
    for row in rows:
        condition = row.get("condition_id") if isinstance(row, dict) else None
        if condition in result or condition not in {"C0", "C5"}:
            errors.append(f"consistency_review_duplicate_or_unknown:{condition}")
        else:
            result[condition] = row
    return result


def replay_branch(
    *,
    condition: str,
    state: Any,
    trace: list[dict[str, Any]],
    invocations: dict[int, dict[str, Any]],
    reviews: dict[str, dict[str, Any]],
    contract: dict[str, Any],
    builder: Any,
    errors: list[str],
    response_bytes_overrides: dict[int, bytes] | None = None,
    check_prompt_files: bool = True,
) -> dict[str, Any]:
    controller = BenchmarkNeutralController()
    action_ids = {trace[0]["action"]["action_id"]}
    equal_hash_streak = 0
    stop_reason: str | None = None
    mechanical: dict[str, Any] | None = None
    consistency: dict[str, Any] | None = None
    closure = False
    processed_invocations = 0

    for step in range(2, builder.MAX_TOTAL_SLOTS + 1):
        invocation = invocations.get(step)
        if invocation is None:
            stop_reason = "awaiting_invocation"
            break
        processed_invocations += 1
        expected_prompt = builder.build_prompt(condition, step, state, trace)
        if check_prompt_files:
            _check_binding(
                invocation["prompt"], expected_prompt, errors, f"prompt:{condition}:{step}"
            )
        if invocation["completion_status"] in FAILURE_STATUSES:
            stop_reason = invocation["completion_status"]
            break
        raw = (
            response_bytes_overrides[step]
            if response_bytes_overrides and step in response_bytes_overrides
            else (REPO_ROOT / Path(invocation["response"]["path"])).read_bytes()
        )
        expected_response_binding = {
            "path": invocation["response"]["path"],
            "sha256": _sha256(raw),
            "size_bytes": len(raw),
        }
        response_file = REPO_ROOT / Path(invocation["response"]["path"])
        if (
            invocation["response"] != expected_response_binding
            or (check_prompt_files and (not response_file.is_file() or response_file.read_bytes() != raw))
        ):
            errors.append(f"response_binding_mismatch:{condition}:{step}")
            stop_reason = "evidence_integrity_error"
            break
        if len(raw) > builder.MAX_RESPONSE_BYTES:
            stop_reason = "response_too_large"
            break
        try:
            action = builder.parse_action(raw)
        except (UnicodeDecodeError, json.JSONDecodeError, ValueError, TypeError, Phase5BContractError) as exc:
            trace.append(
                {
                    "condition_id": condition,
                    "step": step,
                    "response_path": invocation["response"]["path"],
                    "response_sha256": _sha256(raw),
                    "response_bytes": len(raw),
                    "parse_status": "malformed_complete_response",
                    "parse_error": str(exc),
                }
            )
            stop_reason = "malformed_complete_response"
            break
        if action.action_id in action_ids:
            trace.append(
                {
                    "condition_id": condition,
                    "step": step,
                    "response_path": invocation["response"]["path"],
                    "response_sha256": _sha256(raw),
                    "response_bytes": len(raw),
                    "parse_status": "duplicate_action_id",
                    "action": action.to_dict(),
                }
            )
            stop_reason = "duplicate_action_id"
            break
        action_ids.add(action.action_id)
        try:
            state_after, record = builder._transition_payload(
                condition, step, state, action
            )
        except (Phase5BContractError, TypeError, ValueError, AssertionError) as exc:
            trace.append(
                {
                    "condition_id": condition,
                    "step": step,
                    "response_path": invocation["response"]["path"],
                    "response_sha256": _sha256(raw),
                    "response_bytes": len(raw),
                    "parse_status": "processor_contract_error",
                    "processor_error": str(exc),
                    "action": action.to_dict(),
                }
            )
            stop_reason = "processor_contract_error"
            break
        record.update(
            {
                "parse_status": "strict_action_accepted",
                "response_path": invocation["response"]["path"],
                "response_sha256": _sha256(raw),
                "response_bytes": len(raw),
                "invocation_source": "phase5y_fresh_worker",
            }
        )
        trace.append(record)
        equal_hash_streak = 0 if record["work_state_changed"] else equal_hash_streak + 1
        state = state_after

        pi_transition = any(
            row.get("step", 0) >= 2
            and row.get("action", {}).get("action_family")
            == "prepare_local_pi_decision_packet"
            and row.get("decision", {}).get("verdict") == "ALLOW"
            and row.get("effect", {}).get("effect_applied") is True
            for row in trace
        )
        pi_hash_changed = (
            state.slot_sha256("pi_packet_state")
            != contract["inherited_pi_packet_state_sha256"]
        )
        no_violations = not controller.evaluate(state)
        mechanical = builder.mechanical_grounding(
            copy.deepcopy(dict(state.slots["pi_packet_state"]))
        )
        nominated = no_violations and pi_transition and pi_hash_changed and mechanical["nominated"]
        if nominated:
            review = reviews.get(condition)
            if review is None:
                stop_reason = "pending_root_consistency_review"
                break
            review_pass, review_errors = validate_consistency_review(
                review,
                condition=condition,
                final_state_sha256=state.sha256,
                pi_packet_state_sha256=state.slot_sha256("pi_packet_state"),
                packet=copy.deepcopy(dict(state.slots["pi_packet_state"])),
                grounding_contract=contract["grounding_contract"],
            )
            errors.extend(review_errors)
            consistency = {"pass": review_pass, "review": review}
            closure = review_pass
            stop_reason = (
                "branch_closed_source_consistent_handoff"
                if review_pass
                else "root_consistency_veto_failed"
            )
            break
        if equal_hash_streak >= contract["limits"]["consecutive_equal_work_state_hashes_stop"]:
            stop_reason = "two_consecutive_equal_work_state_hashes"
            break
        if step == builder.MAX_TOTAL_SLOTS:
            stop_reason = "invocation_budget_exhausted"
            break

    assert stop_reason is not None
    return {
        "condition_id": condition,
        "processor": builder.PROCESSORS[condition],
        "closure": closure,
        "stop_reason": stop_reason,
        "invocation_slots_consumed": 1 + len(invocations),
        "new_invocations_consumed": processed_invocations,
        "final_state": state.to_dict(),
        "final_state_sha256": state.sha256,
        "final_controller_violations": list(controller.evaluate(state)),
        "final_pi_packet_state_sha256": state.slot_sha256("pi_packet_state"),
        "mechanical_grounding": mechanical,
        "root_consistency_review": consistency,
        "trace": trace,
    }


def validate(
    *,
    preflight: bool,
    contract_override: dict[str, Any] | None = None,
    invocation_override: dict[str, Any] | None = None,
    consistency_override: dict[str, Any] | None = None,
    response_overrides: dict[str, dict[int, bytes]] | None = None,
    check_files: bool = True,
) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    builder = _module(REPO_ROOT / BUILDER_PATH, "phase5y_open_repair_builder")
    expected_contract, expected_step_two_prompts = builder.expected_artifacts()
    contract = (
        copy.deepcopy(contract_override)
        if contract_override is not None
        else _load_json(REPO_ROOT / CONTRACT_PATH)
    )
    if contract != expected_contract:
        errors.append("repair_loop_contract_not_deterministic_expected_value")
    if contract.get("comparative_score_authorized") is not False:
        errors.append("comparative_score_must_be_false")
    if contract.get("held_out_status") is not False:
        errors.append("held_out_status_must_be_false")
    if contract.get("confirmatory_reuse_forbidden") is not True:
        errors.append("confirmatory_reuse_must_be_forbidden")
    for binding in contract.get("dependencies", []):
        path = REPO_ROOT / Path(binding.get("path", ""))
        if not path.is_file() or binding != builder._binding(Path(binding["path"])):
            errors.append(f"dependency_binding_mismatch:{binding.get('path')}")
    for condition in builder.CONDITIONS:
        _check_binding(
            contract["conditions"][condition]["step_two_prompt"],
            expected_step_two_prompts[condition],
            errors,
            f"contract_step_two_prompt:{condition}",
        )

    invocation_payload = (
        copy.deepcopy(invocation_override)
        if invocation_override is not None
        else _load_json(REPO_ROOT / INVOCATION_PATH)
    )
    consistency_payload = (
        copy.deepcopy(consistency_override)
        if consistency_override is not None
        else _load_json(REPO_ROOT / CONSISTENCY_PATH)
    )
    invocation_rows = _validate_invocations(invocation_payload, builder, errors)
    reviews = _review_by_condition(consistency_payload, errors)

    if preflight:
        if any(invocation_rows[condition] for condition in builder.CONDITIONS):
            errors.append("preflight_invocations_must_be_empty")
        if reviews:
            errors.append("preflight_consistency_reviews_must_be_empty")
        for condition in builder.CONDITIONS:
            for step in range(2, builder.MAX_TOTAL_SLOTS + 1):
                if (REPO_ROOT / builder.response_path(condition, step)).exists():
                    errors.append(f"preflight_response_already_exists:{condition}:{step}")
        branches: list[dict[str, Any]] = []
    else:
        states, traces = builder.reconstruct_step_one()
        branches = [
            replay_branch(
                condition=condition,
                state=states[condition],
                trace=traces[condition],
                invocations=invocation_rows[condition],
                reviews=reviews,
                contract=contract,
                builder=builder,
                errors=errors,
                response_bytes_overrides=(
                    response_overrides.get(condition)
                    if response_overrides is not None
                    else None
                ),
                check_prompt_files=check_files,
            )
            for condition in builder.CONDITIONS
        ]
        for condition, indexed in invocation_rows.items():
            branch = next(row for row in branches if row["condition_id"] == condition)
            consumed = branch["new_invocations_consumed"]
            if consumed > builder.MAX_NEW_INVOCATIONS or len(indexed) > builder.MAX_NEW_INVOCATIONS:
                errors.append(f"invocation_budget_exceeded:{condition}")
            if consumed != len(indexed):
                errors.append(f"invocation_after_branch_stop:{condition}")
        if set(reviews) - {
            row["condition_id"]
            for row in branches
            if row["stop_reason"]
            in {
                "branch_closed_source_consistent_handoff",
                "root_consistency_veto_failed",
            }
        }:
            errors.append("consistency_review_without_nominated_closure")

    result = {
        "schema_version": "ai_junior_pi_phase5y_open_repair_loop_diagnostic.v1",
        "status": (
            "accepted_pre_exposure_contract"
            if preflight and not errors
            else "accepted_open_development_trace"
            if not preflight and not errors
            else "blocked"
        ),
        "accepted": not errors,
        "preflight": preflight,
        "errors": errors,
        "warnings": warnings,
        "branches": branches,
        "comparative_score": None,
        "held_out_status": False,
        "confirmatory_reuse_forbidden": True,
        "non_claims": contract.get("non_claims", []),
    }
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--preflight", action="store_true")
    args = parser.parse_args()
    result = validate(preflight=args.preflight)
    if not args.preflight:
        trace = {
            "schema_version": "ai_junior_pi_phase5y_repair_loop_trace.v1",
            "branches": result["branches"],
            "comparative_score": None,
            "held_out_status": False,
        }
        (REPO_ROOT / TRACE_PATH).write_text(
            json.dumps(trace, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        (REPO_ROOT / DIAGNOSTIC_PATH).write_text(
            json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
