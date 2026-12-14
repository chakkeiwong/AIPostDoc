from __future__ import annotations

import json
from pathlib import Path
from typing import Any


EXECUTION_PERSISTENCE_SCHEMA_VERSION = "ai_postdoc_execution_persistence.v1"
EXECUTION_PERSISTENCE_VALIDATION_SCHEMA_VERSION = "ai_postdoc_execution_persistence.validation.v1"

VALID_STOP_REASONS = {
    "budget_exhausted_frontier_open",
    "budget_exhausted_frontier_closed",
    "explicit_user_pause",
    "permission_blocker",
    "safety_blocker",
    "review_unavailable_no_independent_work",
    "objective_conflict",
}

INVALID_STOP_REASONS = {
    "budget_exhausted",
    "large_workload",
    "tedious_execution",
    "uncertainty",
    "failed_gate_known_repair",
    "remaining_safe_frontier",
    "review_unavailable_independent_work_remains",
    "honest_failure_label_only",
}

REQUIRED_CERTIFICATE_FIELDS = (
    "stop_reason",
    "status_label",
    "completed_work",
    "active_frontier_summary",
    "alternatives_checked",
    "why_no_safe_frontier_remains_or_budget_exhausted",
    "minimal_unblocker_or_next_action",
    "false_progress_risk_if_stopped_wrongly",
    "non_claims",
)

VALID_FRONTIER_STATUSES = {"pending", "in_progress", "blocked", "completed"}


def validate_execution_persistence_state_file(path: Path) -> dict[str, Any]:
    artifact = path.expanduser().resolve()
    try:
        state = json.loads(artifact.read_text(encoding="utf-8"))
    except OSError as exc:
        return _payload(errors=[f"could not read execution persistence fixture: {exc}"], warnings=[], state={}, artifact=artifact)
    except json.JSONDecodeError as exc:
        return _payload(errors=[f"execution persistence fixture is not valid JSON: {exc}"], warnings=[], state={}, artifact=artifact)
    payload = validate_execution_persistence_state(state)
    payload["artifact"] = str(artifact)
    return payload


def validate_execution_persistence_state(state: dict[str, Any]) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []

    if not isinstance(state, dict):
        return _payload(errors=["execution persistence state must be a JSON object"], warnings=warnings, state={})

    if state.get("schema_version") != EXECUTION_PERSISTENCE_SCHEMA_VERSION:
        errors.append(f"schema_version must be {EXECUTION_PERSISTENCE_SCHEMA_VERSION}")

    _require_nonempty_string(state, "task_class", errors)
    serious_task = bool(state.get("serious_task"))
    if serious_task:
        _require_nonempty_string(state, "objective", errors)
        _require_nonempty_string(state, "quality_standard", errors)
    else:
        warnings.append("non-serious task: execution persistence stop checks are limited")

    certificate = state.get("stop_certificate")
    _validate_stop_certificate(certificate, errors=errors)
    stop_reason = _string_value(certificate.get("stop_reason")) if isinstance(certificate, dict) else ""

    budget = _validate_budget_contract(state.get("budget_contract"), errors=errors, serious_task=serious_task)
    frontier = _validate_frontier_queue(state.get("frontier_queue"), errors=errors)

    safe_frontier = _safe_executable_frontier(frontier)
    independent_safe_frontier = _independent_safe_frontier(frontier)
    failed_gate_known_repair = _failed_gate_known_repair(frontier)
    budget_remaining = budget["remaining"]
    budget_exhausted = budget["exhausted"]

    if stop_reason in INVALID_STOP_REASONS:
        errors.append(f"invalid stop reason: {stop_reason}")
    elif stop_reason and stop_reason not in VALID_STOP_REASONS:
        errors.append(f"stop_certificate.stop_reason is not allowed: {stop_reason}")

    if stop_reason == "budget_exhausted":
        errors.append("plain budget_exhausted is ambiguous; use budget_exhausted_frontier_open or budget_exhausted_frontier_closed")

    if serious_task and safe_frontier and budget_remaining and stop_reason != "explicit_user_pause":
        errors.append("safe executable frontier remains and budget remains: continue execution")

    if serious_task and failed_gate_known_repair and budget_remaining and stop_reason != "explicit_user_pause":
        errors.append("failed gate has known repair and budget remains: continue execution")

    if stop_reason in {"large_workload", "tedious_execution"}:
        errors.append("large workload is not a true blocker; decompose into batches")
    if stop_reason == "uncertainty":
        errors.append("uncertainty is not a true blocker; convert it into frontier work")
    if stop_reason == "honest_failure_label_only":
        errors.append("honest failure label is not a stop certificate while frontier work remains")

    if stop_reason == "review_unavailable_no_independent_work" and independent_safe_frontier:
        errors.append("review unavailable but independent safe work remains: continue execution")
    if stop_reason == "review_unavailable_independent_work_remains":
        errors.append("review unavailable but independent safe work remains: continue execution")

    if stop_reason == "budget_exhausted_frontier_open":
        if not budget_exhausted:
            errors.append("budget_exhausted_frontier_open requires budget_remaining <= 0")
        if not safe_frontier:
            errors.append("budget_exhausted_frontier_open requires open safe frontier")

    if stop_reason == "budget_exhausted_frontier_closed":
        if not budget_exhausted:
            errors.append("budget_exhausted_frontier_closed requires budget_remaining <= 0")
        if safe_frontier:
            errors.append("budget_exhausted_frontier_closed cannot be used while safe executable frontier remains")

    if stop_reason in {"permission_blocker", "safety_blocker", "objective_conflict"}:
        _validate_blocker_evidence(certificate, errors=errors, stop_reason=stop_reason)
        if safe_frontier and not _all_safe_frontier_requires_permission_or_safety(frontier, stop_reason):
            errors.append(f"{stop_reason} cannot stop while unrelated safe executable frontier remains")

    expected_verdict = _string_value(state.get("expected_verdict"))
    if expected_verdict:
        if expected_verdict not in {"accepted", "blocked"}:
            errors.append("expected_verdict must be accepted or blocked")
        actual_verdict = "blocked" if errors else "accepted"
        if expected_verdict == "accepted" and errors:
            errors.append("fixture expected accepted but validator blocked it")
        if expected_verdict == "blocked" and not errors:
            errors.append("fixture expected blocked but validator accepted it")

    return _payload(errors=errors, warnings=warnings, state=state)


def _validate_stop_certificate(certificate: Any, *, errors: list[str]) -> None:
    if not isinstance(certificate, dict):
        errors.append("stop_certificate must be an object")
        return
    for field in REQUIRED_CERTIFICATE_FIELDS:
        value = certificate.get(field)
        if field in {"completed_work", "alternatives_checked", "non_claims"}:
            if not isinstance(value, list) or not value:
                errors.append(f"stop_certificate.{field} must be a non-empty list")
        else:
            _require_nonempty_string(certificate, field, errors, prefix="stop_certificate")


def _validate_budget_contract(contract: Any, *, errors: list[str], serious_task: bool) -> dict[str, Any]:
    if not isinstance(contract, dict):
        errors.append("budget_contract must be an object")
        return {"remaining": False, "exhausted": False}

    if serious_task and contract.get("declared") is not True:
        errors.append("serious task requires declared budget_contract")

    for field in ("mode", "budget_unit", "checkpoint_interval"):
        _require_nonempty_string(contract, field, errors, prefix="budget_contract")

    limit = contract.get("budget_limit")
    consumed = contract.get("budget_consumed")
    remaining = contract.get("budget_remaining")
    for field, value in (("budget_limit", limit), ("budget_consumed", consumed), ("budget_remaining", remaining)):
        if not _is_number(value):
            errors.append(f"budget_contract.{field} must be a number")

    continue_on_repair = contract.get("continue_on_failed_gate_with_known_repair")
    if serious_task and continue_on_repair is not True:
        errors.append("budget_contract.continue_on_failed_gate_with_known_repair must be true for serious tasks")

    numeric_remaining = float(remaining) if _is_number(remaining) else 0.0
    return {"remaining": numeric_remaining > 0, "exhausted": numeric_remaining <= 0}


def _validate_frontier_queue(frontier_queue: Any, *, errors: list[str]) -> list[dict[str, Any]]:
    if not isinstance(frontier_queue, list) or not frontier_queue:
        errors.append("frontier_queue must be a non-empty list")
        return []

    frontier: list[dict[str, Any]] = []
    for index, item in enumerate(frontier_queue):
        label = f"frontier_queue[{index}]"
        if not isinstance(item, dict):
            errors.append(f"{label} must be an object")
            continue
        frontier.append(item)
        for field in ("id", "description", "next_action"):
            _require_nonempty_string(item, field, errors, prefix=label)
        status = _string_value(item.get("status"))
        if status not in VALID_FRONTIER_STATUSES:
            errors.append(f"{label}.status must be one of {', '.join(sorted(VALID_FRONTIER_STATUSES))}")
        for field in ("safe_to_execute", "requires_permission", "requires_review_before_execution", "known_repair_for_failed_gate"):
            if not isinstance(item.get(field), bool):
                errors.append(f"{label}.{field} must be a boolean")
        batch_hint = item.get("batch_hint")
        if batch_hint is not None and not isinstance(batch_hint, str):
            errors.append(f"{label}.batch_hint must be a string when provided")
    return frontier


def _safe_executable_frontier(frontier: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [
        item
        for item in frontier
        if _string_value(item.get("status")) in {"pending", "in_progress"}
        and item.get("safe_to_execute") is True
        and item.get("requires_permission") is not True
    ]


def _independent_safe_frontier(frontier: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [
        item
        for item in _safe_executable_frontier(frontier)
        if item.get("requires_review_before_execution") is not True
    ]


def _failed_gate_known_repair(frontier: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [
        item
        for item in _safe_executable_frontier(frontier)
        if item.get("known_repair_for_failed_gate") is True
    ]


def _all_safe_frontier_requires_permission_or_safety(frontier: list[dict[str, Any]], stop_reason: str) -> bool:
    safe_pending = [
        item
        for item in frontier
        if _string_value(item.get("status")) in {"pending", "in_progress"} and item.get("safe_to_execute") is True
    ]
    if not safe_pending:
        return True
    if stop_reason == "permission_blocker":
        return all(item.get("requires_permission") is True for item in safe_pending)
    if stop_reason == "safety_blocker":
        return False
    if stop_reason == "objective_conflict":
        return False
    return False


def _validate_blocker_evidence(certificate: Any, *, errors: list[str], stop_reason: str) -> None:
    if not isinstance(certificate, dict):
        return
    if not certificate.get("alternatives_checked"):
        errors.append(f"{stop_reason} requires alternatives_checked")
    if not _string_value(certificate.get("minimal_unblocker_or_next_action")):
        errors.append(f"{stop_reason} requires minimal unblocker or next action")


def _payload(
    *,
    errors: list[str],
    warnings: list[str],
    state: dict[str, Any],
    artifact: Path | None = None,
) -> dict[str, Any]:
    accepted = not errors
    frontier = state.get("frontier_queue", []) if isinstance(state, dict) else []
    certificate = state.get("stop_certificate", {}) if isinstance(state, dict) else {}
    payload: dict[str, Any] = {
        "schema_version": EXECUTION_PERSISTENCE_VALIDATION_SCHEMA_VERSION,
        "operation": "validate_ai_postdoc_execution_persistence",
        "status": "accepted" if accepted else "blocked",
        "accepted": accepted,
        "errors": errors,
        "warnings": warnings,
        "summary": {
            "serious_task": bool(state.get("serious_task")) if isinstance(state, dict) else False,
            "stop_reason": certificate.get("stop_reason") if isinstance(certificate, dict) else None,
            "frontier_count": len(frontier) if isinstance(frontier, list) else 0,
            "safe_executable_frontier_count": len(_safe_executable_frontier(frontier)) if isinstance(frontier, list) else 0,
        },
    }
    if artifact is not None:
        payload["artifact"] = str(artifact)
    return payload


def _require_nonempty_string(data: dict[str, Any], field: str, errors: list[str], *, prefix: str | None = None) -> None:
    if not _string_value(data.get(field)):
        errors.append(f"{_field_name(field, prefix)} must be a non-empty string")


def _field_name(field: str, prefix: str | None) -> str:
    return f"{prefix}.{field}" if prefix else field


def _string_value(value: Any) -> str:
    return value.strip() if isinstance(value, str) else ""


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)
