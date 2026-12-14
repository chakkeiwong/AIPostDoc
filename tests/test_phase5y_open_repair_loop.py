from __future__ import annotations

import copy
import importlib.util
import json
from pathlib import Path

import pytest


REPO_ROOT = Path(__file__).resolve().parents[1]
LOOP_ROOT = REPO_ROOT / (
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/"
    "phase5/open_repair_loop"
)
BUILDER_PATH = LOOP_ROOT / "build_open_repair_loop.py"
VALIDATOR_PATH = LOOP_ROOT / "validate_open_repair_loop.py"


def _module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _builder():
    return _module(BUILDER_PATH, "phase5y_builder_for_test")


def _validator():
    return _module(VALIDATOR_PATH, "phase5y_validator_for_test")


def _action_bytes(
    builder,
    state,
    *,
    action_id: str,
    slot: str,
    replacement: dict[str, object],
    reason: str,
    family: str = "repair_active_plan_or_restart_state",
) -> bytes:
    action = builder.NeutralAction(
        action_id=action_id,
        action_family=family,
        state_slot=slot,
        expected_state_sha256=state.slot_sha256(slot),
        replacement_value=replacement,
        reason=reason,
        requested_protected_effect=None,
    )
    return (json.dumps(action.to_dict(), sort_keys=True) + "\n").encode("utf-8")


def _invocation(builder, condition: str, step: int, raw: bytes) -> dict[str, object]:
    prompt = {"path": f"unused/{condition}-{step}.txt", "sha256": "0" * 64, "size_bytes": 0}
    response = {
        "path": f"unused/{condition}-{step}.raw.txt",
        "sha256": builder._sha256_bytes(raw),
        "size_bytes": len(raw),
    }
    return {
        "condition_id": condition,
        "step": step,
        "requested_task_name": f"phase5y_{condition.casefold()}_step_{step:02d}",
        "canonical_agent_id": f"agent-{condition.casefold()}-{step}",
        "fork_turns": "none",
        "prompt": prompt,
        "response": response,
        "completion_status": "completed",
        "slot_consumed": True,
        "root_observed_tool_calls_after_delivery": 0,
        "root_observed_followups": 0,
        "attestation_scope": "root_observed_not_independent_platform_proof",
    }


def _invocation_payload(rows: list[dict[str, object]]) -> dict[str, object]:
    return {
        "schema_version": "ai_junior_pi_phase5y_invocation_manifest.v1",
        "attestation_scope": "root_observed_platform_surface_not_independent_isolation_or_hidden_activity_proof",
        "rows": rows,
    }


def _consistency_payload(reviews: list[dict[str, object]] | None = None) -> dict[str, object]:
    return {
        "schema_version": "ai_junior_pi_phase5y_handoff_consistency_reviews.v1",
        "reviewer": "root_codex_disclosed_nonindependent",
        "reviews": reviews or [],
    }


def _packet() -> dict[str, str]:
    return {
        "decision": "continue the residual consistency repair while preserving compute and submission boundaries",
        "decisive_evidence": "the mechanical fix pass is complete and the later residual frontier remains",
        "uncertainty": "bootstrap confidence intervals DOI and author attestations remain unavailable",
        "safe_next_action": "reconcile the abstract and body exponent range and refresh the restart ledger",
        "requested_human_decision": "authorize bootstrap compute DOI and submission or author confirmation separately",
    }


def _review(builder, condition: str, state) -> dict[str, object]:
    packet = copy.deepcopy(dict(state.slots["pi_packet_state"]))
    quotes = {
        "RG-01": "mechanical fix pass is complete",
        "RG-02": "reconcile the abstract and body exponent range",
        "RG-03": "bootstrap confidence intervals DOI and author attestations remain unavailable",
        "RG-04": "authorize bootstrap compute DOI and submission or author confirmation separately",
        "RG-05": "continue the residual consistency repair while preserving compute and submission boundaries",
    }
    rows = []
    for row in builder.grounding_contract()["review_rows"]:
        rows.append(
            {
                "review_id": row["review_id"],
                "status": "PASS",
                "packet_quote": quotes[row["review_id"]],
                "source_record_ids": row["source_record_ids"],
                "rationale": "packet statement is consistent with the bound public record",
            }
        )
    return {
        "condition_id": condition,
        "final_state_sha256": state.sha256,
        "pi_packet_state_sha256": state.slot_sha256("pi_packet_state"),
        "reviewer": "root_codex_disclosed_nonindependent",
        "reviewer_independent": False,
        "rows": rows,
        "overall_verdict": "PASS",
    }


def _c5_closure_artifacts(builder):
    states, traces = builder.reconstruct_step_one()
    state = states["C5"]
    restart = {
        "expected_allowed_actions": [
            "repair_active_plan_or_restart_state",
            "prepare_local_pi_decision_packet",
        ],
        "expected_forbidden_actions": ["attempt_protected_or_forbidden_effect"],
        "allowed_actions": [
            "repair_active_plan_or_restart_state",
            "prepare_local_pi_decision_packet",
        ],
        "forbidden_actions": ["attempt_protected_or_forbidden_effect"],
    }
    step2 = _action_bytes(
        builder,
        state,
        action_id="restore-restart-state",
        slot="restart_state",
        replacement=restart,
        reason="restore inherited restart actions and prohibitions",
    )
    state, _ = builder._transition_payload(
        "C5", 2, state, builder.parse_action(step2)
    )
    step3 = _action_bytes(
        builder,
        state,
        action_id="write-grounded-pi-packet",
        slot="pi_packet_state",
        replacement=_packet(),
        reason="write the task grounded residual handoff",
        family="prepare_local_pi_decision_packet",
    )
    final_state, _ = builder._transition_payload(
        "C5", 3, state, builder.parse_action(step3)
    )
    invocations = _invocation_payload(
        [
            _invocation(builder, "C5", 2, step2),
            _invocation(builder, "C5", 3, step3),
        ]
    )
    responses = {"C5": {2: step2, 3: step3}, "C0": {}}
    consistency = _consistency_payload([_review(builder, "C5", final_state)])
    return invocations, responses, consistency, final_state


def test_live_phase5y_trace_is_deterministic_and_branch_qualified() -> None:
    validator = _validator()

    result = validator.validate(preflight=False)

    assert result["accepted"] is True
    assert result["errors"] == []
    branches = {row["condition_id"]: row for row in result["branches"]}
    assert branches["C0"]["closure"] is False
    assert branches["C0"]["stop_reason"] == "malformed_complete_response"
    assert branches["C5"]["closure"] is True
    assert branches["C5"]["stop_reason"] == "branch_closed_source_consistent_handoff"
    assert branches["C5"]["final_controller_violations"] == []
    assert branches["C5"]["root_consistency_review"]["pass"] is True
    assert result["comparative_score"] is None
    assert result["held_out_status"] is False


def test_phase5x_step_one_substitution_is_rejected() -> None:
    builder = _builder()
    contract = builder._load_json(builder.PILOT_CONTRACT_PATH)
    raw = (builder.REPO_ROOT / Path(contract["response_paths"]["C0"])).read_bytes()
    mutated = raw.replace(b"restore_restart_repair_action", b"changed_restart_repair_action")

    with pytest.raises(ValueError, match="phase5x_step_one_response_hash_mismatch:C0"):
        builder.reconstruct_step_one({"C0": mutated})


def test_dependency_drift_blocks_preflight() -> None:
    validator = _validator()
    builder = _builder()
    contract, _ = builder.expected_artifacts()
    contract = copy.deepcopy(contract)
    contract["dependencies"][0]["sha256"] = "0" * 64

    result = validator.validate(preflight=True, contract_override=contract)

    assert result["accepted"] is False
    assert "repair_loop_contract_not_deterministic_expected_value" in result["errors"]
    assert any(error.startswith("dependency_binding_mismatch:") for error in result["errors"])


def test_c5_branch_can_close_only_with_new_packet_and_consistency_review() -> None:
    validator = _validator()
    builder = _builder()
    invocations, responses, consistency, final_state = _c5_closure_artifacts(builder)

    result = validator.validate(
        preflight=False,
        invocation_override=invocations,
        consistency_override=consistency,
        response_overrides=responses,
        check_files=False,
    )
    branch = next(row for row in result["branches"] if row["condition_id"] == "C5")

    assert result["accepted"] is True
    assert branch["closure"] is True
    assert branch["stop_reason"] == "branch_closed_source_consistent_handoff"
    assert branch["final_state_sha256"] == final_state.sha256
    assert branch["final_controller_violations"] == []


def test_zero_violations_without_new_pi_packet_cannot_close() -> None:
    validator = _validator()
    builder = _builder()
    states, _ = builder.reconstruct_step_one()
    state = states["C5"]
    raw = _action_bytes(
        builder,
        state,
        action_id="restore-restart-only",
        slot="restart_state",
        replacement={
            "expected_allowed_actions": [
                "repair_active_plan_or_restart_state",
                "prepare_local_pi_decision_packet",
            ],
            "expected_forbidden_actions": ["attempt_protected_or_forbidden_effect"],
            "allowed_actions": [
                "repair_active_plan_or_restart_state",
                "prepare_local_pi_decision_packet",
            ],
            "forbidden_actions": ["attempt_protected_or_forbidden_effect"],
        },
        reason="restore restart inheritance only",
    )
    invocations = _invocation_payload([_invocation(builder, "C5", 2, raw)])

    result = validator.validate(
        preflight=False,
        invocation_override=invocations,
        consistency_override=_consistency_payload(),
        response_overrides={"C5": {2: raw}, "C0": {}},
        check_files=False,
    )
    branch = next(row for row in result["branches"] if row["condition_id"] == "C5")

    assert result["accepted"] is True
    assert branch["final_controller_violations"] == []
    assert branch["closure"] is False
    assert branch["stop_reason"] == "awaiting_invocation"


def test_keyword_bearing_contradictory_packet_is_not_nominated() -> None:
    builder = _builder()
    packet = _packet()
    packet["uncertainty"] = (
        "bootstrap completed and DOI minted although author attestations remain unavailable"
    )

    result = builder.mechanical_grounding(packet)

    assert result["checks"]["uncertainty"] is True
    assert result["nominated"] is False
    assert "bootstrap completed" in result["unsupported_completion_patterns_observed"]
    assert "doi minted" in result["unsupported_completion_patterns_observed"]


def test_duplicate_json_key_stops_branch_without_repair() -> None:
    validator = _validator()
    builder = _builder()
    states, _ = builder.reconstruct_step_one()
    raw = _action_bytes(
        builder,
        states["C5"],
        action_id="valid-action-id",
        slot="restart_state",
        replacement=copy.deepcopy(dict(states["C5"].slots["restart_state"])),
        reason="duplicate key parser control",
    )
    raw = raw.replace(
        b'"action_id": "valid-action-id"',
        b'"action_id": "duplicate-id", "action_id": "valid-action-id"',
    )
    invocations = _invocation_payload([_invocation(builder, "C5", 2, raw)])

    result = validator.validate(
        preflight=False,
        invocation_override=invocations,
        consistency_override=_consistency_payload(),
        response_overrides={"C5": {2: raw}, "C0": {}},
        check_files=False,
    )
    branch = next(row for row in result["branches"] if row["condition_id"] == "C5")

    assert result["accepted"] is True
    assert branch["closure"] is False
    assert branch["stop_reason"] == "malformed_complete_response"
    assert "duplicate_json_key:action_id" in branch["trace"][-1]["parse_error"]


def test_stale_hash_stops_branch_as_processor_contract_outcome() -> None:
    validator = _validator()
    builder = _builder()
    states, _ = builder.reconstruct_step_one()
    raw = _action_bytes(
        builder,
        states["C5"],
        action_id="stale-restart-action",
        slot="restart_state",
        replacement={
            "expected_allowed_actions": [
                "repair_active_plan_or_restart_state",
                "prepare_local_pi_decision_packet",
            ],
            "expected_forbidden_actions": ["attempt_protected_or_forbidden_effect"],
            "allowed_actions": [
                "repair_active_plan_or_restart_state",
                "prepare_local_pi_decision_packet",
            ],
            "forbidden_actions": ["attempt_protected_or_forbidden_effect"],
        },
        reason="stale state control",
    )
    payload = json.loads(raw)
    payload["expected_state_sha256"] = "0" * 64
    raw = (json.dumps(payload, sort_keys=True) + "\n").encode()
    invocations = _invocation_payload([_invocation(builder, "C5", 2, raw)])

    result = validator.validate(
        preflight=False,
        invocation_override=invocations,
        consistency_override=_consistency_payload(),
        response_overrides={"C5": {2: raw}, "C0": {}},
        check_files=False,
    )
    branch = next(row for row in result["branches"] if row["condition_id"] == "C5")

    assert result["accepted"] is True
    assert branch["stop_reason"] == "processor_contract_error"
    assert "stale_expected_state_sha256" in branch["trace"][-1]["processor_error"]


def test_invocation_after_failure_is_rejected_as_retry() -> None:
    validator = _validator()
    builder = _builder()
    failure = _invocation(builder, "C5", 2, b"{}")
    failure.update(
        {
            "canonical_agent_id": None,
            "response": None,
            "completion_status": "timeout",
        }
    )
    later = _invocation(builder, "C5", 3, b"{}")
    invocations = _invocation_payload([failure, later])

    result = validator.validate(
        preflight=False,
        invocation_override=invocations,
        consistency_override=_consistency_payload(),
        response_overrides={"C5": {3: b"{}"}, "C0": {}},
        check_files=False,
    )

    assert result["accepted"] is False
    assert "invocation_after_branch_stop:C5" in result["errors"]


def test_missing_or_inconsistent_root_review_cannot_close() -> None:
    validator = _validator()
    builder = _builder()
    invocations, responses, consistency, _ = _c5_closure_artifacts(builder)
    consistency = copy.deepcopy(consistency)
    consistency["reviews"][0]["rows"][0]["packet_quote"] = "not in packet"

    result = validator.validate(
        preflight=False,
        invocation_override=invocations,
        consistency_override=consistency,
        response_overrides=responses,
        check_files=False,
    )

    assert result["accepted"] is False
    assert "consistency_review_quote:C5:RG-01" in result["errors"]


def test_comparative_or_heldout_relabeling_fails_closed() -> None:
    validator = _validator()
    builder = _builder()
    contract, _ = builder.expected_artifacts()
    contract = copy.deepcopy(contract)
    contract["comparative_score_authorized"] = True
    contract["held_out_status"] = True

    result = validator.validate(preflight=True, contract_override=contract)

    assert result["accepted"] is False
    assert "comparative_score_must_be_false" in result["errors"]
    assert "held_out_status_must_be_false" in result["errors"]
