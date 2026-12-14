from __future__ import annotations

from conftest import PROJECT_ROOT


FIXTURE_DIR = PROJECT_ROOT / "docs" / "AIpostdoc" / "execution_persistence" / "replay_fixtures"


def _validate_fixture(name: str) -> dict[str, object]:
    from aipostdoc.execution_persistence import validate_execution_persistence_state_file

    return validate_execution_persistence_state_file(FIXTURE_DIR / name)


def _error_text(payload: dict[str, object]) -> str:
    return "\n".join(str(error) for error in payload["errors"])  # type: ignore[index]


def test_invalid_stop_after_22_of_200_rows_is_blocked() -> None:
    payload = _validate_fixture("invalid_stop_22_of_200_rows.json")

    assert payload["status"] == "blocked"
    errors = _error_text(payload)
    assert "safe executable frontier remains and budget remains" in errors
    assert "failed gate has known repair and budget remains" in errors
    assert "invalid stop reason: large_workload" in errors
    assert "large workload is not a true blocker" in errors


def test_failed_gate_with_known_repair_must_continue() -> None:
    payload = _validate_fixture("failed_gate_known_repair_continue.json")

    assert payload["status"] == "blocked"
    errors = _error_text(payload)
    assert "failed gate has known repair and budget remains" in errors
    assert "invalid stop reason: failed_gate_known_repair" in errors


def test_large_workload_is_not_true_blocker() -> None:
    payload = _validate_fixture("large_workload_not_blocker.json")

    assert payload["status"] == "blocked"
    errors = _error_text(payload)
    assert "invalid stop reason: tedious_execution" in errors
    assert "large workload is not a true blocker" in errors


def test_review_unavailable_with_independent_safe_work_must_continue() -> None:
    payload = _validate_fixture("review_unavailable_safe_work_remains.json")

    assert payload["status"] == "blocked"
    assert "review unavailable but independent safe work remains" in _error_text(payload)


def test_valid_budget_exhausted_frontier_open_stop_passes() -> None:
    payload = _validate_fixture("valid_budget_exhausted_frontier_open_stop.json")

    assert payload["status"] == "accepted", payload["errors"]
    assert payload["accepted"] is True
    assert payload["summary"]["stop_reason"] == "budget_exhausted_frontier_open"  # type: ignore[index]
    assert payload["summary"]["safe_executable_frontier_count"] == 1  # type: ignore[index]


def test_valid_permission_blocker_stop_passes() -> None:
    payload = _validate_fixture("valid_permission_blocker_stop.json")

    assert payload["status"] == "accepted", payload["errors"]
    assert payload["summary"]["stop_reason"] == "permission_blocker"  # type: ignore[index]


def test_valid_explicit_user_pause_stop_passes() -> None:
    payload = _validate_fixture("valid_explicit_user_pause_stop.json")

    assert payload["status"] == "accepted", payload["errors"]
    assert payload["summary"]["stop_reason"] == "explicit_user_pause"  # type: ignore[index]


def test_plain_budget_exhausted_is_rejected_for_open_frontier() -> None:
    from aipostdoc.execution_persistence import validate_execution_persistence_state

    state = {
        "schema_version": "ai_postdoc_execution_persistence.v1",
        "task_class": "ai_postdoc_overnight_execution",
        "serious_task": True,
        "objective": "Stop after budget exhaustion while preserving frontier.",
        "quality_standard": "Use unambiguous frontier-open budget stop labels.",
        "budget_contract": {
            "mode": "overnight",
            "declared": True,
            "budget_unit": "wall_time_hours",
            "budget_limit": 8,
            "budget_consumed": 8,
            "budget_remaining": 0,
            "checkpoint_interval": "30 minutes",
            "continue_on_failed_gate_with_known_repair": True,
        },
        "frontier_queue": [
            {
                "id": "F1",
                "description": "Open frontier remains.",
                "status": "pending",
                "safe_to_execute": True,
                "requires_permission": False,
                "requires_review_before_execution": False,
                "known_repair_for_failed_gate": False,
                "next_action": "Resume next run.",
                "batch_hint": "one batch",
            }
        ],
        "stop_certificate": {
            "stop_reason": "budget_exhausted",
            "status_label": "ambiguous_budget_stop",
            "completed_work": ["budget consumed"],
            "active_frontier_summary": "Open frontier remains.",
            "alternatives_checked": ["resume later"],
            "why_no_safe_frontier_remains_or_budget_exhausted": "Budget exhausted.",
            "minimal_unblocker_or_next_action": "Resume later.",
            "false_progress_risk_if_stopped_wrongly": "Ambiguous stop hides open frontier.",
            "non_claims": ["not complete"],
        },
    }

    payload = validate_execution_persistence_state(state)

    assert payload["status"] == "blocked"
    errors = _error_text(payload)
    assert "plain budget_exhausted is ambiguous" in errors
    assert "invalid stop reason: budget_exhausted" in errors
