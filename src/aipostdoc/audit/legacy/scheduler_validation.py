from __future__ import annotations

from pathlib import Path
from typing import Any


from aipostdoc.audit.legacy.constants import (
    AUDIT_REPLICATE_FRONTIER_CLOSE_GATE_SCHEMA_VERSION,
    AUDIT_REPLICATE_FRONTIER_NODE_SCHEMA_VERSION,
    AUDIT_REPLICATE_SCHEDULER_HEARTBEAT_SCHEMA_VERSION,
    AUDIT_REPLICATE_SCHEDULER_PROGRESS_SCHEMA_VERSION,
    BGS_BACKTEST_STATUS,
    BGS_PAPER_ID,
    BGS_REQUIRED_NONCLAIMS,
    FRONTIER_NODE_STATUSES,
    FRONTIER_NODE_TYPES,
    FRONTIER_STOP_EFFECTS,
    SCHEDULER_RUN_MODES,
    SCHEDULER_RUN_VERDICTS,
    STOP_SAFE_FRONTIER_STATUSES,
    STOP_SENIOR_PI_BOUNDARY_STATUSES,
)


def _validate_scheduler_progress(
    records: list[dict[str, Any]],
    errors: list[str],
    *,
    historical_v38_prefix_count: int = 0,
    expected_paper_id: str = BGS_PAPER_ID,
    required_nonclaims: tuple[str, ...] | list[str] = BGS_REQUIRED_NONCLAIMS,
) -> None:
    seen: set[str] = set()
    for index, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            errors.append(f"scheduler_progress_{index}_row_must_be_object")
            continue
        _validate_scheduler_progress_row(
            record,
            index,
            errors,
            allow_legacy_v38_endpoint=index <= historical_v38_prefix_count,
            require_scheduler_operation_id=index > historical_v38_prefix_count,
            expected_paper_id=expected_paper_id,
            required_nonclaims=required_nonclaims,
        )
        event_id = record.get("event_id")
        if isinstance(event_id, str):
            if event_id in seen:
                errors.append(f"duplicate_scheduler_progress_event_id:{event_id}")
            seen.add(event_id)



def _validate_scheduler_progress_row(
    record: dict[str, Any],
    index: int,
    errors: list[str],
    *,
    allow_legacy_v38_endpoint: bool = False,
    require_scheduler_operation_id: bool = False,
    expected_paper_id: str = BGS_PAPER_ID,
    required_nonclaims: tuple[str, ...] | list[str] = BGS_REQUIRED_NONCLAIMS,
) -> None:
    from aipostdoc.audit.legacy.validation import _validate_required_nonclaims
    label = f"scheduler_progress_{index}"
    if require_scheduler_operation_id:
        expected_fields = {
            "schema_version",
            "paper_id",
            "event_id",
            "scheduler_operation_id",
            "mode",
            "selected_node_id",
            "verdict",
            "accepted",
            "safe_frontier_status",
            "senior_PI_boundary_status",
            "true_blocker_status",
            "open_safe_node_ids",
            "open_protected_node_ids",
            "true_blocker_node_ids",
            "stop_verdict",
            "valid_stop_condition",
            "stop_check_path",
            "progress_note",
            "artifact_mode",
            "nonclaim_boundary",
        }
        if set(record) != expected_fields:
            errors.append(f"{label}_field_set_mismatch")
    if record.get("schema_version") != AUDIT_REPLICATE_SCHEDULER_PROGRESS_SCHEMA_VERSION:
        errors.append(f"{label}_bad_schema_version")
    if record.get("paper_id") != expected_paper_id:
        errors.append(f"{label}_paper_id_mismatch")
    for field in (
        "event_id",
        "mode",
        "selected_node_id",
        "safe_frontier_status",
        "senior_PI_boundary_status",
        "true_blocker_status",
        "stop_verdict",
        "valid_stop_condition",
        "progress_note",
    ):
        value = record.get(field)
        if not isinstance(value, str) or not value.strip():
            errors.append(f"{label}_{field}_must_be_nonempty_string")
    _validate_scheduler_operation_id(
        record,
        label,
        errors,
        required=require_scheduler_operation_id,
        expected_id=f"scheduler_operation_{index:04d}" if require_scheduler_operation_id else None,
    )
    if record.get("mode") not in SCHEDULER_RUN_MODES:
        errors.append(f"{label}_bad_mode:{record.get('mode')}")
    allowed_verdicts = set(SCHEDULER_RUN_VERDICTS)
    if allow_legacy_v38_endpoint:
        allowed_verdicts.add("accepted_endpoint_passed")
    if record.get("verdict") not in allowed_verdicts:
        errors.append(f"{label}_bad_verdict:{record.get('verdict')}")
    if not isinstance(record.get("accepted"), bool):
        errors.append(f"{label}_accepted_must_be_bool")
    if record.get("safe_frontier_status") not in STOP_SAFE_FRONTIER_STATUSES:
        errors.append(f"{label}_bad_safe_frontier_status:{record.get('safe_frontier_status')}")
    if record.get("senior_PI_boundary_status") not in STOP_SENIOR_PI_BOUNDARY_STATUSES:
        errors.append(f"{label}_bad_senior_PI_boundary_status:{record.get('senior_PI_boundary_status')}")
    if record.get("true_blocker_status") not in {"true_blocker_present", "no_true_blocker_recorded"}:
        errors.append(f"{label}_bad_true_blocker_status:{record.get('true_blocker_status')}")
    for field in ("open_safe_node_ids", "open_protected_node_ids", "true_blocker_node_ids"):
        value = record.get(field)
        if not isinstance(value, list):
            errors.append(f"{label}_{field}_must_be_list")
        elif any(not isinstance(item, str) or not item for item in value):
            errors.append(f"{label}_{field}_items_must_be_nonempty_strings")
    if record.get("accepted") is False and not str(record.get("verdict", "")).startswith("blocked_"):
        errors.append(f"{label}_rejected_progress_requires_blocked_verdict")
    if record.get("verdict") == "continued_safe_local_node" and not record.get("open_safe_node_ids"):
        errors.append(f"{label}_continued_safe_local_without_open_safe_node")
    if record.get("artifact_mode") != "local_scheduler_progress_record_not_worker_execution":
        errors.append(f"{label}_bad_artifact_mode")
    _validate_required_nonclaims(
        record.get("nonclaim_boundary"),
        required_nonclaims,
        f"{label}.nonclaim_boundary",
        errors,
    )



def _validate_scheduler_heartbeats(
    records: list[dict[str, Any]],
    errors: list[str],
    *,
    historical_v38_prefix_count: int = 0,
    expected_paper_id: str = BGS_PAPER_ID,
    required_nonclaims: tuple[str, ...] | list[str] = BGS_REQUIRED_NONCLAIMS,
) -> None:
    seen: set[str] = set()
    for index, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            errors.append(f"scheduler_heartbeat_{index}_row_must_be_object")
            continue
        _validate_scheduler_heartbeat_row(
            record,
            index,
            errors,
            require_scheduler_operation_id=index > historical_v38_prefix_count,
            expected_paper_id=expected_paper_id,
            required_nonclaims=required_nonclaims,
        )
        heartbeat_id = record.get("heartbeat_id")
        if isinstance(heartbeat_id, str):
            if heartbeat_id in seen:
                errors.append(f"duplicate_scheduler_heartbeat_id:{heartbeat_id}")
            seen.add(heartbeat_id)



def _validate_scheduler_heartbeat_row(
    record: dict[str, Any],
    index: int,
    errors: list[str],
    *,
    require_scheduler_operation_id: bool = False,
    expected_paper_id: str = BGS_PAPER_ID,
    required_nonclaims: tuple[str, ...] | list[str] = BGS_REQUIRED_NONCLAIMS,
) -> None:
    from aipostdoc.audit.legacy.validation import _validate_required_nonclaims
    label = f"scheduler_heartbeat_{index}"
    if require_scheduler_operation_id:
        expected_fields = {
            "schema_version",
            "paper_id",
            "heartbeat_id",
            "scheduler_operation_id",
            "mode",
            "selected_node_id",
            "next_node_id",
            "safe_frontier_status",
            "senior_PI_boundary_status",
            "open_safe_node_ids",
            "open_protected_node_ids",
            "true_blocker_node_ids",
            "true_blocker_status",
            "artifact_mode",
            "nonclaim_boundary",
        }
        if set(record) != expected_fields:
            errors.append(f"{label}_field_set_mismatch")
    if record.get("schema_version") != AUDIT_REPLICATE_SCHEDULER_HEARTBEAT_SCHEMA_VERSION:
        errors.append(f"{label}_bad_schema_version")
    if record.get("paper_id") != expected_paper_id:
        errors.append(f"{label}_paper_id_mismatch")
    for field in (
        "heartbeat_id",
        "mode",
        "selected_node_id",
        "next_node_id",
        "safe_frontier_status",
        "senior_PI_boundary_status",
    ):
        value = record.get(field)
        if not isinstance(value, str):
            errors.append(f"{label}_{field}_must_be_string")
    if not record.get("heartbeat_id"):
        errors.append(f"{label}_heartbeat_id_must_be_nonempty_string")
    _validate_scheduler_operation_id(
        record,
        label,
        errors,
        required=require_scheduler_operation_id,
        expected_id=f"scheduler_operation_{index:04d}" if require_scheduler_operation_id else None,
    )
    if record.get("mode") not in SCHEDULER_RUN_MODES:
        errors.append(f"{label}_bad_mode:{record.get('mode')}")
    if record.get("safe_frontier_status") not in STOP_SAFE_FRONTIER_STATUSES:
        errors.append(f"{label}_bad_safe_frontier_status:{record.get('safe_frontier_status')}")
    if record.get("senior_PI_boundary_status") not in STOP_SENIOR_PI_BOUNDARY_STATUSES:
        errors.append(f"{label}_bad_senior_PI_boundary_status:{record.get('senior_PI_boundary_status')}")
    list_fields = ["open_safe_node_ids", "open_protected_node_ids"]
    if require_scheduler_operation_id:
        list_fields.append("true_blocker_node_ids")
    for field in list_fields:
        value = record.get(field)
        if not isinstance(value, list):
            errors.append(f"{label}_{field}_must_be_list")
        elif any(not isinstance(item, str) or not item for item in value):
            errors.append(f"{label}_{field}_items_must_be_nonempty_strings")
    if require_scheduler_operation_id:
        if record.get("true_blocker_status") not in {
            "true_blocker_present",
            "no_true_blocker_recorded",
        }:
            errors.append(f"{label}_bad_true_blocker_status:{record.get('true_blocker_status')}")
        expected_true_blocker_status = (
            "true_blocker_present"
            if record.get("true_blocker_node_ids")
            else "no_true_blocker_recorded"
        )
        if record.get("true_blocker_status") != expected_true_blocker_status:
            errors.append(f"{label}_true_blocker_status_mismatch")
    if record.get("artifact_mode") != "local_scheduler_heartbeat_not_worker_execution":
        errors.append(f"{label}_bad_artifact_mode")
    _validate_required_nonclaims(
        record.get("nonclaim_boundary"),
        required_nonclaims,
        f"{label}.nonclaim_boundary",
        errors,
    )



def _validate_scheduler_operation_correlations(
    run_dir: Path,
    heartbeats: list[dict[str, Any]],
    progress: list[dict[str, Any]],
    transitions: list[dict[str, Any]],
    stop_checks: list[dict[str, Any]],
    definitions: list[dict[str, Any]],
    anchor: dict[str, Any],
    migrations: list[dict[str, Any]],
    errors: list[str],
) -> None:
    heartbeat_by_id = _rows_by_scheduler_operation_id(heartbeats)
    progress_by_id = _rows_by_scheduler_operation_id(progress)
    transition_by_id = _rows_by_scheduler_operation_id(transitions)
    stop_by_id = _rows_by_scheduler_operation_id(stop_checks)
    operation_ids = set(heartbeat_by_id) | set(progress_by_id) | set(transition_by_id) | set(stop_by_id)
    for operation_id in sorted(operation_ids):
        heartbeat_rows = heartbeat_by_id.get(operation_id, [])
        progress_rows = progress_by_id.get(operation_id, [])
        transition_rows = transition_by_id.get(operation_id, [])
        stop_rows = stop_by_id.get(operation_id, [])
        if len(heartbeat_rows) != 1:
            errors.append(f"scheduler_operation_heartbeat_count_mismatch:{operation_id}")
        if len(progress_rows) != 1:
            errors.append(f"scheduler_operation_progress_count_mismatch:{operation_id}")
            continue
        row = progress_rows[0]
        heartbeat = heartbeat_rows[0] if len(heartbeat_rows) == 1 else None
        if heartbeat is not None:
            _validate_scheduler_heartbeat_progress_correlation(
                operation_id,
                heartbeat,
                row,
                errors,
            )
        if row.get("mode") == "close_selected_node" and row.get("accepted") is True:
            if len(transition_rows) != 1:
                errors.append(f"scheduler_operation_transition_count_mismatch:{operation_id}")
            elif transition_rows[0].get("node_id") != row.get("selected_node_id"):
                errors.append(f"scheduler_operation_transition_node_mismatch:{operation_id}")
            else:
                _validate_scheduler_close_frontier_snapshots(
                    run_dir,
                    operation_id,
                    heartbeat,
                    row,
                    transition_rows[0],
                    transitions,
                    definitions,
                    anchor,
                    migrations,
                    errors,
                )
            if row.get("verdict") != "closed_safe_local_node":
                errors.append(f"scheduler_operation_close_verdict_mismatch:{operation_id}")
        elif transition_rows:
            errors.append(f"scheduler_operation_unexpected_transition:{operation_id}")
        elif row.get("mode") == "close_selected_node" and (
            row.get("accepted") is not False or row.get("verdict") != "blocked_invalid_stop"
        ):
            errors.append(f"scheduler_operation_rejected_close_verdict_mismatch:{operation_id}")
        if row.get("mode") == "attempt_stop":
            if len(stop_rows) != 1:
                errors.append(f"scheduler_operation_stop_count_mismatch:{operation_id}")
            else:
                _validate_scheduler_stop_progress_correlation(
                    run_dir,
                    operation_id,
                    heartbeat,
                    row,
                    stop_rows[0],
                    errors,
                )
        elif stop_rows:
            errors.append(f"scheduler_operation_unexpected_stop:{operation_id}")
        elif (
            row.get("stop_verdict") != "not_run"
            or row.get("valid_stop_condition") != "not_applicable"
            or row.get("stop_check_path") != ""
        ):
            errors.append(f"scheduler_operation_unexpected_progress_stop_fields:{operation_id}")



def _validate_scheduler_heartbeat_progress_correlation(
    operation_id: str,
    heartbeat: dict[str, Any],
    progress: dict[str, Any],
    errors: list[str],
) -> None:
    mode = progress.get("mode")
    if heartbeat.get("mode") != mode:
        errors.append(f"scheduler_operation_mode_mismatch:{operation_id}")
    selected = str(heartbeat.get("selected_node_id") or "")
    next_node = str(heartbeat.get("next_node_id") or "")
    if heartbeat.get("open_safe_node_ids"):
        allowed_next_nodes = heartbeat["open_safe_node_ids"]
    elif heartbeat.get("open_protected_node_ids"):
        allowed_next_nodes = heartbeat["open_protected_node_ids"]
    else:
        allowed_next_nodes = heartbeat.get("true_blocker_node_ids") or []
    if allowed_next_nodes:
        if next_node not in allowed_next_nodes:
            errors.append(f"scheduler_operation_next_node_mismatch:{operation_id}")
    elif next_node:
        errors.append(f"scheduler_operation_unexpected_next_node:{operation_id}")
    if mode == "close_selected_node":
        expected_selected = selected or next_node or "no_selected_node"
    elif mode == "continue_once":
        expected_selected = next_node or selected or "no_selected_node"
    else:
        expected_selected = selected
    if expected_selected and progress.get("selected_node_id") != expected_selected:
        errors.append(f"scheduler_operation_selected_node_mismatch:{operation_id}")
    if mode == "continue_once":
        if heartbeat.get("open_safe_node_ids"):
            expected_accepted = True
            expected_verdict = "continued_safe_local_node"
        elif heartbeat.get("open_protected_node_ids"):
            expected_accepted = False
            expected_verdict = "blocked_protected_boundary"
        else:
            expected_accepted = False
            expected_verdict = "blocked_invalid_stop"
        if progress.get("accepted") != expected_accepted:
            errors.append(f"scheduler_operation_continue_acceptance_mismatch:{operation_id}")
        if progress.get("verdict") != expected_verdict:
            errors.append(f"scheduler_operation_continue_verdict_mismatch:{operation_id}")
    no_frontier_mutation = mode in {"continue_once", "attempt_stop"} or (
        mode == "close_selected_node" and progress.get("accepted") is False
    )
    if no_frontier_mutation:
        pairs = (
            ("safe_frontier_status", "safe_frontier_status"),
            ("senior_PI_boundary_status", "senior_PI_boundary_status"),
            ("open_safe_node_ids", "open_safe_node_ids"),
            ("open_protected_node_ids", "open_protected_node_ids"),
            ("true_blocker_node_ids", "true_blocker_node_ids"),
            ("true_blocker_status", "true_blocker_status"),
        )
        for heartbeat_field, progress_field in pairs:
            if heartbeat.get(heartbeat_field) != progress.get(progress_field):
                errors.append(
                    f"scheduler_operation_frontier_snapshot_mismatch:{operation_id}:{progress_field}"
                )



def _validate_scheduler_stop_progress_correlation(
    run_dir: Path,
    operation_id: str,
    heartbeat: dict[str, Any] | None,
    progress: dict[str, Any],
    stop: dict[str, Any],
    errors: list[str],
) -> None:
    from aipostdoc.audit.legacy.scheduler import _scheduler_stop_verdict
    expected_accepted = stop.get("stop_verdict") == "accepted"
    expected_verdict = _scheduler_stop_verdict(
        {
            "accepted": expected_accepted,
            "valid_stop_condition": stop.get("valid_stop_condition"),
        }
    )
    if progress.get("accepted") != expected_accepted:
        errors.append(f"scheduler_operation_stop_acceptance_mismatch:{operation_id}")
    if progress.get("verdict") != expected_verdict:
        errors.append(f"scheduler_operation_stop_verdict_mismatch:{operation_id}")
    if progress.get("stop_verdict") != stop.get("stop_verdict"):
        errors.append(f"scheduler_operation_stop_record_verdict_mismatch:{operation_id}")
    if progress.get("valid_stop_condition") != str(
        stop.get("valid_stop_condition") or "not_applicable"
    ):
        errors.append(f"scheduler_operation_stop_condition_mismatch:{operation_id}")
    if progress.get("stop_check_path") != str(run_dir / "stop_checks.jsonl"):
        errors.append(f"scheduler_operation_stop_check_path_mismatch:{operation_id}")
    if progress.get("safe_frontier_status") != stop.get("ledger_safe_frontier_status"):
        errors.append(f"scheduler_operation_stop_safe_frontier_mismatch:{operation_id}")
    if progress.get("senior_PI_boundary_status") != stop.get(
        "ledger_senior_PI_boundary_status"
    ):
        errors.append(f"scheduler_operation_stop_senior_boundary_mismatch:{operation_id}")
    if progress.get("open_safe_node_ids") != stop.get("frontier_ledger_open_safe_node_ids"):
        errors.append(f"scheduler_operation_stop_open_safe_nodes_mismatch:{operation_id}")
    if progress.get("open_protected_node_ids") != stop.get(
        "frontier_ledger_open_protected_node_ids"
    ):
        errors.append(f"scheduler_operation_stop_open_protected_nodes_mismatch:{operation_id}")
    if progress.get("true_blocker_node_ids") != stop.get("frontier_ledger_true_blocker_node_ids"):
        errors.append(f"scheduler_operation_stop_true_blockers_mismatch:{operation_id}")
    expected_true_blocker_status = (
        "true_blocker_present"
        if stop.get("frontier_ledger_true_blocker_node_ids")
        else "no_true_blocker_recorded"
    )
    if progress.get("true_blocker_status") != expected_true_blocker_status:
        errors.append(f"scheduler_operation_stop_true_blocker_status_mismatch:{operation_id}")
    if heartbeat is not None:
        expected_stop_target = str(
            heartbeat.get("next_node_id") or "safe_frontier_closed_by_ledger"
        )
        if stop.get("next_safe_node_or_true_blocker") != expected_stop_target:
            errors.append(f"scheduler_operation_stop_target_mismatch:{operation_id}")
        expected_selected = str(
            heartbeat.get("selected_node_id")
            or stop.get("next_safe_node_or_true_blocker")
            or "no_selected_node"
        )
        if progress.get("selected_node_id") != expected_selected:
            errors.append(f"scheduler_operation_stop_selected_node_mismatch:{operation_id}")



def _validate_scheduler_close_frontier_snapshots(
    run_dir: Path,
    operation_id: str,
    heartbeat: dict[str, Any] | None,
    progress: dict[str, Any],
    transition: dict[str, Any],
    transitions: list[dict[str, Any]],
    definitions: list[dict[str, Any]],
    anchor: dict[str, Any],
    migrations: list[dict[str, Any]],
    errors: list[str],
) -> None:
    from aipostdoc.audit.legacy.frontier_projection import _frontier_projection_from_payloads
    from aipostdoc.audit.legacy.scheduler import _frontier_summary
    if heartbeat is None:
        return
    try:
        transition_position = transitions.index(transition)
    except ValueError:
        errors.append(f"scheduler_operation_transition_missing_from_ledger:{operation_id}")
        return
    pre_projection = _frontier_projection_from_payloads(
        run_dir,
        definitions,
        anchor,
        transitions[:transition_position],
        migrations,
    )
    post_projection = _frontier_projection_from_payloads(
        run_dir,
        definitions,
        anchor,
        transitions[: transition_position + 1],
        migrations,
    )
    if pre_projection["errors"]:
        errors.extend(
            f"scheduler_operation_pre_close_projection:{error}"
            for error in pre_projection["errors"]
        )
        return
    if post_projection["errors"]:
        errors.extend(
            f"scheduler_operation_post_close_projection:{error}"
            for error in post_projection["errors"]
        )
        return
    pre_summary = _frontier_summary(pre_projection["records"])
    post_summary = _frontier_summary(post_projection["records"])
    heartbeat_pairs = (
        ("safe_frontier_status", "safe_frontier_status"),
        ("senior_PI_boundary_status", "senior_PI_boundary_status"),
        ("open_safe_node_ids", "open_safe_node_ids"),
        ("open_protected_node_ids", "open_protected_node_ids"),
    )
    for heartbeat_field, summary_field in heartbeat_pairs:
        if heartbeat.get(heartbeat_field) != pre_summary[summary_field]:
            errors.append(
                f"scheduler_operation_pre_close_snapshot_mismatch:{operation_id}:{summary_field}"
            )
    progress_fields = (
        "safe_frontier_status",
        "senior_PI_boundary_status",
        "true_blocker_status",
        "open_safe_node_ids",
        "open_protected_node_ids",
        "true_blocker_node_ids",
    )
    for field in progress_fields:
        if progress.get(field) != post_summary[field]:
            errors.append(
                f"scheduler_operation_post_close_snapshot_mismatch:{operation_id}:{field}"
            )



def _rows_by_scheduler_operation_id(
    rows: list[dict[str, Any]],
) -> dict[str, list[dict[str, Any]]]:
    by_id: dict[str, list[dict[str, Any]]] = {}
    for row in rows:
        operation_id = row.get("scheduler_operation_id")
        if isinstance(operation_id, str) and operation_id:
            by_id.setdefault(operation_id, []).append(row)
    return by_id



def _validate_scheduler_operation_id(
    record: dict[str, Any],
    label: str,
    errors: list[str],
    *,
    required: bool,
    expected_id: str | None,
) -> None:
    if "scheduler_operation_id" not in record:
        if required:
            errors.append(f"{label}_scheduler_operation_id_required")
        return
    operation_id = record.get("scheduler_operation_id")
    if not isinstance(operation_id, str) or not operation_id.startswith("scheduler_operation_"):
        errors.append(f"{label}_scheduler_operation_id_must_be_canonical")
    elif expected_id is not None and operation_id != expected_id:
        errors.append(f"{label}_scheduler_operation_id_out_of_order")



def _validate_frontier_node_row(
    record: dict[str, Any],
    index: int,
    errors: list[str],
    *,
    require_close_gate: bool = True,
    expected_paper_id: str = BGS_PAPER_ID,
    required_nonclaims: tuple[str, ...] | list[str] = BGS_REQUIRED_NONCLAIMS,
) -> None:
    from aipostdoc.audit.legacy.frontier_projection import _frontier_node_payload
    from aipostdoc.audit.legacy.validation import _validate_required_nonclaims
    label = f"frontier_node_{index}"
    if record.get("schema_version") != AUDIT_REPLICATE_FRONTIER_NODE_SCHEMA_VERSION:
        errors.append(f"{label}_bad_schema_version")
    if record.get("paper_id") != expected_paper_id:
        errors.append(f"{label}_paper_id_mismatch")
    for field in (
        "node_id",
        "target_phase",
        "claim_class",
        "description",
        "source_or_reason",
        "required_artifact",
        "close_condition",
        "next_action",
    ):
        value = record.get(field)
        if not isinstance(value, str) or not value.strip():
            errors.append(f"{label}_{field}_must_be_nonempty_string")
    node_type = record.get("node_type")
    if node_type not in FRONTIER_NODE_TYPES:
        errors.append(f"{label}_bad_node_type:{node_type}")
    status = record.get("status")
    if status not in FRONTIER_NODE_STATUSES:
        errors.append(f"{label}_bad_status:{status}")
    priority = record.get("priority")
    if not isinstance(priority, int) or isinstance(priority, bool) or priority < 0:
        errors.append(f"{label}_priority_must_be_nonnegative_int")
    stop_effect = record.get("stop_effect")
    if stop_effect not in FRONTIER_STOP_EFFECTS:
        errors.append(f"{label}_bad_stop_effect:{stop_effect}")
    expected_stop_effect = _frontier_node_payload(
        node_id=str(record.get("node_id") or "placeholder"),
        node_type=str(node_type),
        status=str(status),
        priority=0,
        target_phase="placeholder",
        claim_class="placeholder",
        description="placeholder",
        source_or_reason="placeholder",
        required_artifact="placeholder",
        close_condition="placeholder",
        next_action="placeholder",
        protected_action=str(record.get("protected_action") or ""),
        nonclaim_boundary="not_final_BGS_truth",
    )["stop_effect"]
    if stop_effect != expected_stop_effect:
        errors.append(f"{label}_stop_effect_mismatch")
    protected_action = record.get("protected_action")
    if protected_action is not None and not isinstance(protected_action, str):
        errors.append(f"{label}_protected_action_must_be_string")
    if node_type == "protected_boundary" and not protected_action:
        errors.append(f"{label}_protected_boundary_missing_protected_action")
    close_gate = record.get("close_gate")
    if require_close_gate:
        if not isinstance(close_gate, dict):
            errors.append(f"{label}_close_gate_must_be_object")
        else:
            _validate_frontier_close_gate(
                close_gate,
                str(record.get("node_id") or ""),
                label,
                errors,
                required_nonclaims=required_nonclaims,
            )
    if record.get("artifact_mode") != "local_frontier_node_record_not_live_scheduler":
        errors.append(f"{label}_bad_artifact_mode")
    _validate_required_nonclaims(
        record.get("nonclaim_boundary"),
        required_nonclaims,
        f"{label}.nonclaim_boundary",
        errors,
    )



def _validate_frontier_close_gate(
    gate: dict[str, Any],
    node_id: str,
    label: str,
    errors: list[str],
    *,
    required_nonclaims: tuple[str, ...] | list[str] = BGS_REQUIRED_NONCLAIMS,
) -> None:
    from aipostdoc.audit.legacy.validation import _validate_required_nonclaims
    gate_label = f"{label}_close_gate"
    if gate.get("schema_version") != AUDIT_REPLICATE_FRONTIER_CLOSE_GATE_SCHEMA_VERSION:
        errors.append(f"{gate_label}_bad_schema_version")
    if not isinstance(gate.get("gate_id"), str) or not gate.get("gate_id"):
        errors.append(f"{gate_label}_gate_id_must_be_nonempty_string")
    if gate.get("node_id") != node_id:
        errors.append(f"{gate_label}_node_id_mismatch")
    required_artifacts = gate.get("required_artifacts")
    if not isinstance(required_artifacts, list) or not required_artifacts:
        errors.append(f"{gate_label}_required_artifacts_must_be_nonempty_list")
        required_artifacts = []
    seen_roles: set[str] = set()
    seen_paths: set[str] = set()
    for index, artifact in enumerate(required_artifacts, start=1):
        artifact_label = f"{gate_label}_artifact_{index}"
        if not isinstance(artifact, dict):
            errors.append(f"{artifact_label}_must_be_object")
            continue
        role = artifact.get("role")
        path = artifact.get("path")
        if not isinstance(role, str) or not role:
            errors.append(f"{artifact_label}_role_must_be_nonempty_string")
        elif role in seen_roles:
            errors.append(f"{gate_label}_duplicate_role:{role}")
        else:
            seen_roles.add(role)
        if not isinstance(path, str) or not path:
            errors.append(f"{artifact_label}_path_must_be_nonempty_string")
        elif Path(path).is_absolute() or "\\" in path or any(part == ".." for part in Path(path).parts):
            errors.append(f"{artifact_label}_path_must_be_safe_run_relative")
        elif path in seen_paths:
            errors.append(f"{gate_label}_duplicate_path:{path}")
        else:
            seen_paths.add(path)
        validators = artifact.get("validators")
        if not isinstance(validators, list) or not validators:
            errors.append(f"{artifact_label}_validators_must_be_nonempty_list")
        else:
            for validator_index, validator in enumerate(validators, start=1):
                if not isinstance(validator, dict):
                    errors.append(f"{artifact_label}_validator_{validator_index}_must_be_object")
                    continue
                if validator.get("validator_id") not in {
                    "nonempty_file",
                    "json_object_required_fields",
                    "json_fields_equal",
                    "json_object_exact_fields",
                }:
                    errors.append(
                        f"{artifact_label}_unknown_validator:{validator.get('validator_id')}"
                    )
                if not isinstance(validator.get("inputs"), dict):
                    errors.append(f"{artifact_label}_validator_{validator_index}_inputs_must_be_object")
    conditions = gate.get("acceptance_conditions")
    if not isinstance(conditions, list) or not conditions:
        errors.append(f"{gate_label}_acceptance_conditions_must_be_nonempty_list")
    _validate_required_nonclaims(
        gate.get("nonclaim_boundary"),
        required_nonclaims,
        f"{gate_label}.nonclaim_boundary",
        errors,
    )



def _validate_blockers(records: list[dict[str, Any]], errors: list[str]) -> None:
    blocker_ids = {record.get("blocker_id") for record in records}
    for blocker_id in ("full_BGS_surface_authority", "appendix_I_L_exact_same_object"):
        if blocker_id not in blocker_ids:
            errors.append(f"missing_blocker_certificate:{blocker_id}")



def _validate_best_reconstructions(records: list[dict[str, Any]], errors: list[str]) -> None:
    verdicts = {record.get("verdict_id") for record in records}
    if "bgs_restricted_forensic_reconstruction" not in verdicts:
        errors.append("missing_best_reconstruction_verdict")



def _validate_report_gate(report_gate: dict[str, Any], errors: list[str]) -> None:
    from aipostdoc.audit.legacy.validation import _validate_nonclaims
    if report_gate.get("positive_verdict") != BGS_BACKTEST_STATUS:
        errors.append("report_gate_positive_verdict_mismatch")
    _validate_nonclaims(report_gate.get("nonclaims"), "report_gate.nonclaims", errors)
    for field in (
        "object_surface_table_present",
        "code_package_paths_present",
        "figure_table_status_present",
        "appendix_lane_status_present",
        "blocker_table_present",
        "falsifier_table_present",
    ):
        if report_gate.get(field) is not True:
            errors.append(f"report_gate_{field}_must_be_true")



__all__ = (
    "_validate_scheduler_progress",
    "_validate_scheduler_progress_row",
    "_validate_scheduler_heartbeats",
    "_validate_scheduler_heartbeat_row",
    "_validate_scheduler_operation_correlations",
    "_validate_scheduler_heartbeat_progress_correlation",
    "_validate_scheduler_stop_progress_correlation",
    "_validate_scheduler_close_frontier_snapshots",
    "_rows_by_scheduler_operation_id",
    "_validate_scheduler_operation_id",
    "_validate_frontier_node_row",
    "_validate_frontier_close_gate",
    "_validate_blockers",
    "_validate_best_reconstructions",
    "_validate_report_gate",
)
