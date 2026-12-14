from __future__ import annotations

from pathlib import Path
from typing import Any

from aipostdoc.audit_replicate_profiles import GENERIC_PROFILE_ID

from aipostdoc.audit.legacy.constants import (
    AUDIT_REPLICATE_RESUME_SCHEMA_VERSION,
    AUDIT_REPLICATE_STATUS_SCHEMA_VERSION,
    BGS_GATES,
    GENERIC_FRONTIER_NODE_ID,
    POST_GATE_FRONTIERS,
)


def inspect_audit_replicate_status(
    run_dir: Path,
    *,
    _ignore_scheduler_transaction: bool = False,
    _allow_incomplete_scheduler_operation: bool = False,
    _pending_close_manifest: str | None = None,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.frontier_projection import _required_nonclaims_for_identity, _resolve_authority_identity
    from aipostdoc.audit.legacy.scheduler import inspect_audit_replicate_frontier_status
    from aipostdoc.audit.legacy.storage import _dedupe_errors, _read_json
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    identity, identity_errors = _resolve_authority_identity(run_dir)
    validation = validate_audit_replicate_run(
        run_dir,
        _ignore_scheduler_transaction=_ignore_scheduler_transaction,
        _allow_incomplete_scheduler_operation=_allow_incomplete_scheduler_operation,
        _pending_close_manifest=_pending_close_manifest,
    )
    read_errors: list[str] = []
    state = _read_json(run_dir / "controller_state.json", read_errors)
    frontier_status = inspect_audit_replicate_frontier_status(
        run_dir,
        _skip_validation=True,
        _ignore_scheduler_transaction=_ignore_scheduler_transaction,
    )
    is_generic = identity is not None and identity.profile.profile_id == GENERIC_PROFILE_ID
    if is_generic:
        transition = _generic_gate_transition_report(state, frontier_status)
    else:
        gate_payload = _read_json(run_dir / "bgs_backtest_gates.json", read_errors)
        transition = _gate_transition_report(state, gate_payload)

    errors = _dedupe_errors(
        identity_errors
        + validation["errors"]
        + read_errors
        + transition["errors"]
        + frontier_status["errors"]
    )
    accepted = validation["accepted"] and transition["accepted"] and frontier_status["accepted"] and not read_errors
    effective_active_phase = state.get("active_phase")
    effective_current_gate = state.get("current_gate")
    effective_next_frontier = state.get("next_frontier")
    if is_generic:
        next_node = frontier_status.get("next_frontier_node")
        effective_next_frontier = (
            next_node.get("node_id") if isinstance(next_node, dict) else None
        )
        if transition["summary"]["all_gates_accepted"]:
            effective_active_phase = "target_neutral_intake_and_scope_complete"
    effective_state = {**state, "next_frontier": effective_next_frontier}
    return {
        "schema_version": AUDIT_REPLICATE_STATUS_SCHEMA_VERSION,
        "operation": "inspect_audit_replicate_status",
        "artifact": str(run_dir),
        "profile_id": identity.profile.profile_id if identity is not None else None,
        "profile_resolution_mode": identity.resolution_mode if identity is not None else None,
        "paper_id": identity.paper_id if identity is not None else state.get("paper_id"),
        "paper_title": identity.paper_title if identity is not None else state.get("paper_title"),
        "status": "accepted" if accepted else "blocked",
        "accepted": accepted,
        "active_phase": effective_active_phase,
        "current_gate": effective_current_gate,
        "next_frontier": effective_next_frontier,
        "expected_verdict": state.get("expected_verdict"),
        "gate_summary": transition["summary"],
        "frontier_summary": frontier_status["summary"],
        "next_frontier_node": frontier_status["next_frontier_node"],
        "resume_recommendation": _resume_recommendation(
            accepted,
            validation,
            transition,
            effective_state,
        ),
        "errors": errors,
        "validation_errors": validation["errors"],
        "transition_errors": transition["errors"],
        "nonclaims": state.get("nonclaims", []),
        "nonclaim_boundary": _required_nonclaims_for_identity(identity),
    }



def resume_audit_replicate_run(run_dir: Path) -> dict[str, Any]:
    status_payload = inspect_audit_replicate_status(run_dir)
    accepted = status_payload["accepted"]
    return {
        "schema_version": AUDIT_REPLICATE_RESUME_SCHEMA_VERSION,
        "operation": "resume_audit_replicate_run",
        "artifact": str(run_dir),
        "profile_id": status_payload.get("profile_id"),
        "paper_id": status_payload.get("paper_id"),
        "paper_title": status_payload.get("paper_title"),
        "status": "accepted" if accepted else "blocked",
        "accepted": accepted,
        "active_phase": status_payload.get("active_phase"),
        "current_gate": status_payload.get("current_gate"),
        "next_frontier": status_payload.get("next_frontier"),
        "next_frontier_node": status_payload.get("next_frontier_node"),
        "resume_action": (
            "continue_from_next_frontier"
            if accepted and status_payload.get("next_frontier")
            else (
                "attempt_stop_or_await_authorized_frontier_evolution"
                if accepted
                else "repair_before_resume"
            )
        ),
        "resume_recommendation": status_payload["resume_recommendation"],
        "gate_summary": status_payload["gate_summary"],
        "errors": status_payload["errors"],
        "nonclaim_boundary": status_payload["nonclaim_boundary"],
    }



def _generic_gate_transition_report(
    state: dict[str, Any],
    frontier_status: dict[str, Any],
) -> dict[str, Any]:
    errors: list[str] = []
    if state.get("current_gate") != "intake_and_scope_gate":
        errors.append("generic_controller_state_current_gate_mismatch")
    if state.get("accepted_scientific_gates") != []:
        errors.append("generic_controller_state_scientific_gates_must_be_empty")
    closed_node_ids = frontier_status.get("summary", {}).get("closed_node_ids", [])
    gate_accepted = GENERIC_FRONTIER_NODE_ID in closed_node_ids
    gate_status = "accepted" if gate_accepted else "pending"
    return {
        "accepted": not errors,
        "errors": errors,
        "summary": {
            "current_gate": "intake_and_scope_gate",
            "gate_count": 1,
            "accepted_gate_count": 1 if gate_accepted else 0,
            "blocked_gate_count": 0,
            "pending_gate_count": 0 if gate_accepted else 1,
            "missing_gate_count": 0,
            "all_gates_accepted": gate_accepted,
            "ordered_gates": [
                {"gate_id": "intake_and_scope_gate", "status": gate_status}
            ],
            "accepted_scientific_gate_count": 0,
        },
    }



def _gate_transition_report(state: dict[str, Any], payload: dict[str, Any]) -> dict[str, Any]:
    errors: list[str] = []
    gates = payload.get("gates")
    if not isinstance(gates, list):
        errors.append("transition_gates_missing_or_not_list")
        return _gate_transition_payload(errors, [], None)

    gate_ids = [gate_id for gate_id, _title in BGS_GATES]
    records = [gate for gate in gates if isinstance(gate, dict)]
    by_id = {gate.get("gate_id"): gate for gate in records}
    ordered_statuses: list[dict[str, Any]] = []

    for gate_id in gate_ids:
        gate = by_id.get(gate_id)
        if gate is None:
            errors.append(f"transition_missing_gate:{gate_id}")
            ordered_statuses.append({"gate_id": gate_id, "status": "missing"})
            continue
        status = gate.get("status")
        if status not in {"accepted", "blocked", "pending"}:
            errors.append(f"transition_bad_gate_status:{gate_id}:{status}")
        ordered_statuses.append({"gate_id": gate_id, "status": status})

    unknown_ids = sorted(gate_id for gate_id in by_id if gate_id not in gate_ids)
    for gate_id in unknown_ids:
        errors.append(f"transition_unknown_gate_record:{gate_id}")

    seen_unaccepted = False
    for item in ordered_statuses:
        status = item["status"]
        if status != "accepted":
            seen_unaccepted = True
        elif seen_unaccepted:
            errors.append(f"noncontiguous_accepted_gate:{item['gate_id']}")

    current_gate = state.get("current_gate")
    expected_current_gate = _expected_current_gate_id(ordered_statuses)
    if not isinstance(current_gate, str):
        errors.append("controller_state_current_gate_missing_or_not_string")
    elif current_gate not in gate_ids:
        errors.append(f"controller_state_current_gate_unknown:{current_gate}")
    else:
        gate_record = by_id.get(current_gate)
        gate_status = gate_record.get("status") if isinstance(gate_record, dict) else None
        if gate_status not in {"accepted", "blocked", "pending"}:
            errors.append(f"controller_state_current_gate_status_invalid:{current_gate}:{gate_status}")
        if expected_current_gate is not None and current_gate != expected_current_gate:
            errors.append(f"controller_state_current_gate_expected:{expected_current_gate}:actual:{current_gate}")
        if gate_status != "accepted" and state.get("next_frontier") in POST_GATE_FRONTIERS:
            errors.append(f"controller_state_next_frontier_premature_for_gate:{current_gate}")
        if (
            expected_current_gate == BGS_GATES[-1][0]
            and all(item["status"] == "accepted" for item in ordered_statuses)
            and state.get("next_frontier") not in POST_GATE_FRONTIERS
        ):
            errors.append("controller_state_next_frontier_missing_post_gate_frontier_after_all_gates_accepted")

    return _gate_transition_payload(errors, ordered_statuses, current_gate)



def _gate_transition_payload(
    errors: list[str],
    ordered_statuses: list[dict[str, Any]],
    current_gate: str | None,
) -> dict[str, Any]:
    accepted_count = sum(1 for item in ordered_statuses if item.get("status") == "accepted")
    blocked_count = sum(1 for item in ordered_statuses if item.get("status") == "blocked")
    pending_count = sum(1 for item in ordered_statuses if item.get("status") == "pending")
    missing_count = sum(1 for item in ordered_statuses if item.get("status") == "missing")
    return {
        "accepted": not errors,
        "errors": errors,
        "summary": {
            "current_gate": current_gate,
            "gate_count": len(BGS_GATES),
            "accepted_gate_count": accepted_count,
            "blocked_gate_count": blocked_count,
            "pending_gate_count": pending_count,
            "missing_gate_count": missing_count,
            "all_gates_accepted": accepted_count == len(BGS_GATES),
            "ordered_gates": ordered_statuses,
        },
    }



def _expected_current_gate_id(ordered_statuses: list[dict[str, Any]]) -> str | None:
    for item in ordered_statuses:
        if item.get("status") != "accepted":
            return item["gate_id"]
    if ordered_statuses:
        return ordered_statuses[-1]["gate_id"]
    return None



def _resume_recommendation(
    accepted: bool,
    validation: dict[str, Any],
    transition: dict[str, Any],
    state: dict[str, Any],
) -> str:
    if accepted:
        summary = transition["summary"]
        if summary["all_gates_accepted"]:
            next_frontier = state.get("next_frontier")
            if isinstance(next_frontier, str) and next_frontier:
                return f"resume_allowed_at_next_frontier_{next_frontier}"
            return "attempt_stop_or_await_authorized_frontier_evolution"
        return "resume_allowed_after_current_gate_review"
    if validation["errors"]:
        return "repair_run_directory_validation_errors_before_resume"
    return "repair_gate_transition_errors_before_resume"



__all__ = (
    "inspect_audit_replicate_status",
    "resume_audit_replicate_run",
    "_generic_gate_transition_report",
    "_gate_transition_report",
    "_gate_transition_payload",
    "_expected_current_gate_id",
    "_resume_recommendation",
)
