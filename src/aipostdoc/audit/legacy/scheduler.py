from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

from aipostdoc.audit_replicate_profiles import ResolvedRunIdentity

from aipostdoc.audit.legacy.constants import (
    AUDIT_REPLICATE_FRONTIER_STATUS_SCHEMA_VERSION,
    AUDIT_REPLICATE_SCHEDULER_HEARTBEAT_SCHEMA_VERSION,
    AUDIT_REPLICATE_SCHEDULER_OPERATION_TRANSACTION_SCHEMA_VERSION,
    AUDIT_REPLICATE_SCHEDULER_PROGRESS_SCHEMA_VERSION,
    AUDIT_REPLICATE_SCHEDULER_RUN_SCHEMA_VERSION,
    AUDIT_REPLICATE_STOP_CHECK_SCHEMA_VERSION,
    BGS_PAPER_ID,
    BGS_REQUIRED_NONCLAIMS,
    SCHEDULER_RUN_MODES,
    STOP_BUDGET_FRONTIER_STATUSES,
    STOP_ENDPOINT_STATUSES,
    V39_FRONTIER_TRANSITION_TRANSACTION_DIRNAME,
    V39_SCHEDULER_OPERATION_TRANSACTION_FILENAME,
)


def inspect_audit_replicate_frontier_status(
    run_dir: Path,
    *,
    _skip_validation: bool = False,
    _ignore_scheduler_transaction: bool = False,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.frontier_projection import _effective_frontier_projection, _required_nonclaims_for_identity, _resolve_authority_identity
    from aipostdoc.audit.legacy.storage import _dedupe_errors
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    identity, identity_errors = _resolve_authority_identity(run_dir)
    projection = _effective_frontier_projection(
        run_dir,
        _ignore_scheduler_transaction=_ignore_scheduler_transaction,
    )
    validation_errors: list[str] = []
    if not _skip_validation:
        validation = validate_audit_replicate_run(
            run_dir,
            _ignore_scheduler_transaction=_ignore_scheduler_transaction,
        )
        validation_errors = validation["errors"]
    records = projection["records"]
    summary = _frontier_summary(records)
    errors = _dedupe_errors(identity_errors + projection["errors"] + validation_errors)
    accepted = not errors
    return {
        "schema_version": AUDIT_REPLICATE_FRONTIER_STATUS_SCHEMA_VERSION,
        "operation": "inspect_audit_replicate_frontier_status",
        "artifact": str(run_dir),
        "profile_id": identity.profile.profile_id if identity is not None else None,
        "paper_id": identity.paper_id if identity is not None else None,
        "status": "accepted" if accepted else "blocked",
        "accepted": accepted,
        "frontier_node_path": str(run_dir / "frontier_node_ledger.jsonl"),
        "frontier_transition_path": str(run_dir / "frontier_transition_ledger.jsonl"),
        "frontier_anchor_path": str(run_dir / "frontier_definition_anchor.json"),
        "summary": summary,
        "next_frontier_node": _next_frontier_node(records),
        "scheduler_verdict": _scheduler_verdict(summary),
        "errors": errors,
        "nonclaim_boundary": _required_nonclaims_for_identity(identity),
    }



def inspect_audit_replicate_scheduler_next(run_dir: Path) -> dict[str, Any]:
    frontier_status = inspect_audit_replicate_frontier_status(run_dir)
    summary = frontier_status["summary"]
    next_node = frontier_status["next_frontier_node"]
    return {
        "schema_version": AUDIT_REPLICATE_FRONTIER_STATUS_SCHEMA_VERSION,
        "operation": "inspect_audit_replicate_scheduler_next",
        "artifact": str(run_dir),
        "profile_id": frontier_status.get("profile_id"),
        "paper_id": frontier_status.get("paper_id"),
        "status": frontier_status["status"],
        "accepted": frontier_status["accepted"],
        "scheduler_verdict": frontier_status["scheduler_verdict"],
        "next_frontier_node": next_node,
        "safe_frontier_status": summary["safe_frontier_status"],
        "senior_PI_boundary_status": summary["senior_PI_boundary_status"],
        "true_blocker_status": summary["true_blocker_status"],
        "required_next_action": _scheduler_required_next_action(summary, next_node),
        "errors": frontier_status["errors"],
        "nonclaim_boundary": frontier_status["nonclaim_boundary"],
    }



def run_audit_replicate_scheduler_once(
    run_dir: Path,
    *,
    mode: str,
    endpoint_status: str = "endpoint_open",
    budget_frontier_status: str = "budget_frontier_not_reached",
    selected_node_id: str | None = None,
    evidence_manifest: str | None = None,
    stop_note: str | None = None,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _frontier_mutation_lock
    try:
        with _frontier_mutation_lock(run_dir):
            return _run_audit_replicate_scheduler_once_locked(
                run_dir,
                mode=mode,
                endpoint_status=endpoint_status,
                budget_frontier_status=budget_frontier_status,
                selected_node_id=selected_node_id,
                evidence_manifest=evidence_manifest,
                stop_note=stop_note,
            )
    except OSError as exc:
        return _scheduler_run_blocked(
            run_dir,
            mode=mode,
            selected_node_id=selected_node_id,
            errors=[f"frontier_mutation_lock_failed:{exc}"],
        )



def _run_audit_replicate_scheduler_once_locked(
    run_dir: Path,
    *,
    mode: str,
    endpoint_status: str = "endpoint_open",
    budget_frontier_status: str = "budget_frontier_not_reached",
    selected_node_id: str | None = None,
    evidence_manifest: str | None = None,
    stop_note: str | None = None,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.frontier import _preflight_frontier_close_evidence
    from aipostdoc.audit.legacy.status import inspect_audit_replicate_status
    transaction_path = run_dir / V39_SCHEDULER_OPERATION_TRANSACTION_FILENAME
    if transaction_path.exists() or transaction_path.is_symlink():
        return _recover_scheduler_operation_transaction(run_dir, transaction_path)
    if mode not in SCHEDULER_RUN_MODES:
        return _scheduler_run_blocked(
            run_dir,
            mode=mode,
            selected_node_id=selected_node_id,
            errors=[f"bad_scheduler_run_mode:{mode}"],
        )
    if endpoint_status not in STOP_ENDPOINT_STATUSES:
        return _scheduler_run_blocked(
            run_dir,
            mode=mode,
            selected_node_id=selected_node_id,
            errors=[f"bad_endpoint_status:{endpoint_status}"],
        )
    if budget_frontier_status not in STOP_BUDGET_FRONTIER_STATUSES:
        return _scheduler_run_blocked(
            run_dir,
            mode=mode,
            selected_node_id=selected_node_id,
            errors=[f"bad_budget_frontier_status:{budget_frontier_status}"],
        )

    if mode == "close_selected_node" and evidence_manifest:
        preflight = _preflight_frontier_close_evidence(
            run_dir,
            node_id=selected_node_id,
            evidence_manifest=evidence_manifest,
        )
        if not preflight["accepted"]:
            return _scheduler_run_blocked(
                run_dir,
                mode=mode,
                selected_node_id=selected_node_id,
                errors=preflight["errors"],
            )
    status_payload = inspect_audit_replicate_status(
        run_dir,
        _pending_close_manifest=(
            evidence_manifest if mode == "close_selected_node" and evidence_manifest else None
        ),
    )
    if not status_payload["accepted"]:
        return _scheduler_run_blocked(
            run_dir,
            mode=mode,
            selected_node_id=selected_node_id,
            errors=status_payload["errors"],
        )

    frontier_status = inspect_audit_replicate_frontier_status(run_dir, _skip_validation=True)
    summary = frontier_status["summary"]
    next_node = frontier_status["next_frontier_node"]
    scheduler_operation_id = _next_scheduler_operation_id(run_dir)
    heartbeat = _scheduler_heartbeat_payload(
        run_dir=run_dir,
        mode=mode,
        selected_node_id=selected_node_id,
        frontier_summary=summary,
        next_node=next_node,
        scheduler_operation_id=scheduler_operation_id,
    )
    invocation = {
        "mode": mode,
        "endpoint_status": endpoint_status,
        "budget_frontier_status": budget_frontier_status,
        "selected_node_id": selected_node_id,
        "evidence_manifest": evidence_manifest,
        "stop_note": stop_note,
    }
    transaction = _prepare_scheduler_operation_transaction(
        run_dir,
        transaction_path,
        scheduler_operation_id=scheduler_operation_id,
        invocation=invocation,
        heartbeat=heartbeat,
    )
    return _execute_prepared_scheduler_operation(run_dir, transaction_path, transaction)



def _execute_prepared_scheduler_operation(
    run_dir: Path,
    transaction_path: Path,
    transaction: dict[str, Any],
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.frontier import _check_audit_replicate_stop_locked, _close_audit_replicate_frontier_node_locked
    from aipostdoc.audit.legacy.storage import _dedupe_errors
    operation_id = str(transaction["scheduler_operation_id"])
    invocation = transaction["invocation"]
    mode = str(invocation["mode"])
    selected_node_id = invocation.get("selected_node_id")
    heartbeat = transaction["heartbeat"]
    _append_scheduler_heartbeat(run_dir, heartbeat)

    frontier_status = inspect_audit_replicate_frontier_status(
        run_dir,
        _skip_validation=True,
        _ignore_scheduler_transaction=True,
    )
    summary = frontier_status["summary"]
    next_node = frontier_status["next_frontier_node"]
    stop_result: dict[str, Any] | None = None

    if not frontier_status["accepted"]:
        errors = list(frontier_status["errors"])
        outcome = _scheduler_outcome(
            selected_node_id=selected_node_id,
            verdict="blocked_invalid_stop",
            accepted=False,
            frontier_status=frontier_status,
            stop_result=None,
            errors=errors,
            progress_note="Scheduler could not read a valid frontier ledger.",
        )
    elif mode == "continue_once":
        if next_node is None:
            outcome = _scheduler_outcome(
                selected_node_id=selected_node_id,
                verdict="blocked_invalid_stop",
                accepted=False,
                frontier_status=frontier_status,
                stop_result=None,
                errors=["no_open_safe_node_for_continue_once"],
                progress_note="No open safe node remains; run attempt_stop with ledger-derived status.",
            )
        elif next_node.get("node_type") == "protected_boundary":
            outcome = _scheduler_outcome(
                selected_node_id=str(next_node.get("node_id") or selected_node_id or ""),
                verdict="blocked_protected_boundary",
                accepted=False,
                frontier_status=frontier_status,
                stop_result=None,
                errors=["next_node_requires_senior_PI_authorization"],
                progress_note="The next node is protected; local scheduler did not cross the boundary.",
            )
        elif next_node.get("node_type") != "safe_local":
            outcome = _scheduler_outcome(
                selected_node_id=str(next_node.get("node_id") or selected_node_id or ""),
                verdict="blocked_invalid_stop",
                accepted=False,
                frontier_status=frontier_status,
                stop_result=None,
                errors=["next_node_is_not_safe_local"],
                progress_note="The next node is not a safe local continuation target.",
            )
        else:
            outcome = _scheduler_outcome(
                selected_node_id=str(next_node["node_id"]),
                verdict="continued_safe_local_node",
                accepted=True,
                frontier_status=frontier_status,
                stop_result=None,
                errors=[],
                progress_note="Selected the highest-priority safe local node for continued work.",
            )
    elif mode == "close_selected_node":
        node_id = selected_node_id or (str(next_node["node_id"]) if next_node else "")
        evidence_manifest = invocation.get("evidence_manifest")
        if not evidence_manifest:
            outcome = _scheduler_outcome(
                selected_node_id=node_id,
                verdict="blocked_invalid_stop",
                accepted=False,
                frontier_status=frontier_status,
                stop_result=None,
                errors=["evidence_manifest_required_for_frontier_close"],
                progress_note="Scheduler refused evidence-free frontier closure.",
            )
        else:
            close_result = _close_audit_replicate_frontier_node_locked(
                run_dir,
                node_id=node_id,
                evidence_manifest=str(evidence_manifest),
                _scheduler_operation_id=operation_id,
                _ignore_scheduler_transaction=True,
                _allow_incomplete_scheduler_operation=True,
            )
            updated_frontier_status = inspect_audit_replicate_frontier_status(
                run_dir,
                _skip_validation=True,
                _ignore_scheduler_transaction=True,
            )
            outcome = _scheduler_outcome(
                selected_node_id=node_id,
                verdict="closed_safe_local_node" if close_result["accepted"] else "blocked_invalid_stop",
                accepted=bool(close_result["accepted"]),
                frontier_status=updated_frontier_status,
                stop_result=None,
                errors=_dedupe_errors(close_result["errors"] + updated_frontier_status["errors"]),
                progress_note=(
                    "Closed one safe local frontier node through validated evidence."
                    if close_result["accepted"]
                    else "Scheduler refused frontier closure because its evidence gate failed."
                ),
            )
    else:
        stop_target = _scheduler_stop_target(summary, next_node)
        stop_result = _check_audit_replicate_stop_locked(
            run_dir,
            endpoint_status=str(invocation["endpoint_status"]),
            safe_frontier_status=summary["safe_frontier_status"],
            senior_pi_boundary_status=summary["senior_PI_boundary_status"],
            budget_frontier_status=str(invocation["budget_frontier_status"]),
            next_safe_node_or_true_blocker=stop_target,
            stop_note=invocation.get("stop_note")
            or "scheduler-run attempt_stop with ledger-derived frontier status",
            _scheduler_operation_id=operation_id,
            _ignore_scheduler_transaction=True,
            _allow_incomplete_scheduler_operation=True,
        )
        outcome = _scheduler_outcome(
            selected_node_id=selected_node_id or stop_target,
            verdict=_scheduler_stop_verdict(stop_result),
            accepted=bool(stop_result["accepted"]),
            frontier_status=inspect_audit_replicate_frontier_status(
                run_dir,
                _skip_validation=True,
                _ignore_scheduler_transaction=True,
            ),
            stop_result=stop_result,
            errors=stop_result["errors"],
            progress_note=(
                "Ran stop-check through scheduler-run using ledger-derived safe and protected boundary statuses."
            ),
        )
    return _complete_scheduler_operation(run_dir, transaction_path, transaction, outcome)



def _scheduler_outcome(
    *,
    selected_node_id: str | None,
    verdict: str,
    accepted: bool,
    frontier_status: dict[str, Any],
    stop_result: dict[str, Any] | None,
    errors: list[str],
    progress_note: str,
) -> dict[str, Any]:
    return {
        "selected_node_id": selected_node_id,
        "verdict": verdict,
        "accepted": accepted,
        "frontier_status": frontier_status,
        "stop_result": stop_result,
        "errors": errors,
        "progress_note": progress_note,
    }



def _next_scheduler_operation_id(run_dir: Path) -> str:
    from aipostdoc.audit.legacy.storage import _read_jsonl
    counts = []
    for filename in ("scheduler_heartbeat.jsonl", "scheduler_progress_ledger.jsonl"):
        read_errors: list[str] = []
        counts.append(len(_read_jsonl(run_dir / filename, read_errors)))
    return f"scheduler_operation_{max(counts) + 1:04d}"



def _prepare_scheduler_operation_transaction(
    run_dir: Path,
    transaction_path: Path,
    *,
    scheduler_operation_id: str,
    invocation: dict[str, Any],
    heartbeat: dict[str, Any],
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _atomic_write_bytes, _fsync_directory, _json_bytes
    if transaction_path.exists() or transaction_path.is_symlink():
        raise OSError("scheduler_operation_transaction_already_exists")
    transaction = {
        "schema_version": AUDIT_REPLICATE_SCHEDULER_OPERATION_TRANSACTION_SCHEMA_VERSION,
        "stage": "prepared",
        "scheduler_operation_id": scheduler_operation_id,
        "invocation": invocation,
        "heartbeat": heartbeat,
        "pre_state": _scheduler_operation_state_commitments(run_dir),
        "artifact_mode": "durable_scheduler_operation_journal_not_frontier_authority",
    }
    _atomic_write_bytes(transaction_path, _json_bytes(transaction))
    _fsync_directory(run_dir)
    return transaction



def _scheduler_operation_state_commitments(run_dir: Path) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _parse_jsonl_bytes
    commitments: dict[str, Any] = {}
    for filename in (
        "scheduler_heartbeat.jsonl",
        "scheduler_progress_ledger.jsonl",
        "frontier_transition_ledger.jsonl",
        "stop_checks.jsonl",
    ):
        path = run_dir / filename
        data = path.read_bytes()
        parse_errors: list[str] = []
        rows = _parse_jsonl_bytes(data, filename, parse_errors)
        if parse_errors:
            raise OSError("scheduler_operation_pre_state_invalid:" + ",".join(parse_errors))
        commitments[filename] = {
            "size_bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "row_count": len(rows),
        }
    return commitments



def _scheduler_operation_state_commitments_from_rows(
    rows_by_filename: dict[str, list[dict[str, Any]]],
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _jsonl_bytes
    commitments: dict[str, Any] = {}
    for filename, rows in rows_by_filename.items():
        data = _jsonl_bytes(rows)
        commitments[filename] = {
            "size_bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "row_count": len(rows),
        }
    return commitments



def _complete_scheduler_operation(
    run_dir: Path,
    transaction_path: Path,
    transaction: dict[str, Any],
    outcome: dict[str, Any],
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _atomic_write_bytes, _fsync_directory, _json_bytes
    operation_id = str(transaction["scheduler_operation_id"])
    invocation = transaction["invocation"]
    progress = _scheduler_progress_payload(
        run_dir=run_dir,
        mode=str(invocation["mode"]),
        selected_node_id=outcome["selected_node_id"],
        verdict=str(outcome["verdict"]),
        accepted=bool(outcome["accepted"]),
        frontier_status=outcome["frontier_status"],
        stop_result=outcome["stop_result"],
        progress_note=str(outcome["progress_note"]),
        scheduler_operation_id=operation_id,
    )
    transaction = {
        **transaction,
        "stage": "action_completed",
        "outcome": outcome,
        "progress": progress,
        "post_action_state": _scheduler_operation_state_commitments(run_dir),
    }
    _atomic_write_bytes(transaction_path, _json_bytes(transaction))
    _fsync_directory(run_dir)
    return _finalize_scheduler_operation(run_dir, transaction_path, transaction)



def _finalize_scheduler_operation(
    run_dir: Path,
    transaction_path: Path,
    transaction: dict[str, Any],
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.frontier_projection import _required_nonclaims_for_identity, _resolve_authority_identity
    from aipostdoc.audit.legacy.storage import _dedupe_errors, _read_jsonl
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    identity, identity_errors = _resolve_authority_identity(run_dir)
    operation_id = str(transaction["scheduler_operation_id"])
    invocation = transaction["invocation"]
    outcome = transaction["outcome"]
    progress = transaction["progress"]
    _append_exact_jsonl_row(
        run_dir / "scheduler_progress_ledger.jsonl",
        progress,
        id_field="scheduler_operation_id",
        row_label="scheduler_progress",
    )
    validation = validate_audit_replicate_run(
        run_dir,
        _ignore_scheduler_transaction=True,
    )
    final_errors = _dedupe_errors(identity_errors + outcome["errors"] + validation["errors"])
    final_accepted = bool(outcome["accepted"]) and validation["accepted"] and not final_errors
    result = {
        "schema_version": AUDIT_REPLICATE_SCHEDULER_RUN_SCHEMA_VERSION,
        "operation": "run_audit_replicate_scheduler_once",
        "artifact": str(run_dir),
        "profile_id": identity.profile.profile_id if identity is not None else None,
        "paper_id": identity.paper_id if identity is not None else None,
        "status": "accepted" if final_accepted else "blocked",
        "accepted": final_accepted,
        "mode": invocation["mode"],
        "selected_node_id": outcome["selected_node_id"] or "no_selected_node",
        "verdict": outcome["verdict"],
        "scheduler_operation_id": operation_id,
        "progress_path": str(run_dir / "scheduler_progress_ledger.jsonl"),
        "progress_count": len(_read_jsonl(run_dir / "scheduler_progress_ledger.jsonl", [])),
        "heartbeat_path": str(run_dir / "scheduler_heartbeat.jsonl"),
        "frontier_summary": outcome["frontier_status"]["summary"],
        "next_frontier_node": outcome["frontier_status"]["next_frontier_node"],
        "stop_result": outcome["stop_result"],
        "validation": validation,
        "errors": final_errors,
        "nonclaim_boundary": _required_nonclaims_for_identity(identity),
    }
    _remove_scheduler_operation_transaction(transaction_path)
    return result



def _recover_scheduler_operation_transaction(
    run_dir: Path,
    transaction_path: Path,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.frontier import _recover_frontier_transition_transaction
    from aipostdoc.audit.legacy.storage import _atomic_write_bytes, _dedupe_errors, _jsonl_bytes, _read_json, _read_jsonl
    errors: list[str] = []
    if transaction_path.is_symlink() or not transaction_path.is_file():
        errors.append("scheduler_operation_transaction_must_be_regular_file")
        transaction: dict[str, Any] = {}
    else:
        transaction = _read_json(transaction_path, errors)
    invocation = transaction.get("invocation") if isinstance(transaction.get("invocation"), dict) else {}
    transition_transaction_dir = run_dir / V39_FRONTIER_TRANSITION_TRANSACTION_DIRNAME
    pending_transition_transaction = (
        transition_transaction_dir.exists() or transition_transaction_dir.is_symlink()
    )
    if not errors:
        _validate_scheduler_operation_transaction(
            run_dir,
            transaction,
            errors,
            _ignore_transition_transaction=pending_transition_transaction,
        )
    if errors:
        return _scheduler_run_blocked(
            run_dir,
            mode=str(invocation.get("mode") or "recovery"),
            selected_node_id=invocation.get("selected_node_id"),
            errors=_dedupe_errors(errors + ["scheduler_operation_recovery_required"]),
        )
    if (
        invocation.get("mode") == "close_selected_node"
        and pending_transition_transaction
    ):
        binding_errors: list[str] = []
        _validate_scheduler_transition_recovery_binding(
            run_dir,
            transition_transaction_dir,
            transaction,
            binding_errors,
        )
        if binding_errors:
            return _scheduler_run_blocked(
                run_dir,
                mode=str(invocation["mode"]),
                selected_node_id=invocation.get("selected_node_id"),
                errors=_dedupe_errors(
                    binding_errors + ["scheduler_operation_recovery_required"]
                ),
            )
        inner = _recover_frontier_transition_transaction(
            run_dir,
            transition_transaction_dir,
            node_id=str(invocation.get("selected_node_id") or ""),
            evidence_manifest=str(invocation.get("evidence_manifest") or ""),
            _ignore_scheduler_transaction=True,
            _allow_incomplete_scheduler_operation=True,
            _scheduler_operation_id=str(transaction["scheduler_operation_id"]),
        )
        if inner is not None and not inner.get("accepted"):
            return _scheduler_run_blocked(
                run_dir,
                mode=str(invocation.get("mode") or "recovery"),
                selected_node_id=invocation.get("selected_node_id"),
                errors=_dedupe_errors(
                    list(inner.get("errors", [])) + ["scheduler_operation_recovery_required"]
                ),
            )
        errors = []
        _validate_scheduler_operation_transaction(run_dir, transaction, errors)
    if errors:
        return _scheduler_run_blocked(
            run_dir,
            mode=str(invocation.get("mode") or "recovery"),
            selected_node_id=invocation.get("selected_node_id"),
            errors=_dedupe_errors(errors + ["scheduler_operation_recovery_required"]),
        )
    if transaction["stage"] == "prepared":
        operation_id = str(transaction["scheduler_operation_id"])
        correlated_transitions = _correlated_scheduler_rows(
            run_dir / "frontier_transition_ledger.jsonl", operation_id
        )
        correlated_stops = _correlated_scheduler_rows(run_dir / "stop_checks.jsonl", operation_id)
        if not correlated_transitions and not correlated_stops:
            pre_heartbeat = transaction["pre_state"]["scheduler_heartbeat.jsonl"]
            heartbeat_path = run_dir / "scheduler_heartbeat.jsonl"
            current_rows = _read_jsonl(heartbeat_path, [])
            current_rows = [
                row for row in current_rows if row.get("scheduler_operation_id") != operation_id
            ]
            restored = _jsonl_bytes(current_rows)
            if len(restored) != pre_heartbeat["size_bytes"] or hashlib.sha256(restored).hexdigest() != pre_heartbeat[
                "sha256"
            ]:
                return _scheduler_run_blocked(
                    run_dir,
                    mode=str(invocation["mode"]),
                    selected_node_id=invocation.get("selected_node_id"),
                    errors=[
                        "scheduler_operation_prepared_state_mismatch",
                        "scheduler_operation_recovery_required",
                    ],
                )
            _atomic_write_bytes(heartbeat_path, restored)
            return _execute_prepared_scheduler_operation(run_dir, transaction_path, transaction)
        outcome = _recover_scheduler_outcome_from_correlated_action(
            run_dir,
            transaction,
            correlated_transitions,
            correlated_stops,
        )
        if outcome is None:
            return _scheduler_run_blocked(
                run_dir,
                mode=str(invocation["mode"]),
                selected_node_id=invocation.get("selected_node_id"),
                errors=[
                    "scheduler_operation_correlated_action_ambiguous",
                    "scheduler_operation_recovery_required",
                ],
            )
        return _complete_scheduler_operation(run_dir, transaction_path, transaction, outcome)
    return _finalize_scheduler_operation(run_dir, transaction_path, transaction)



def _validate_scheduler_transition_recovery_binding(
    run_dir: Path,
    transition_transaction_dir: Path,
    scheduler_transaction: dict[str, Any],
    errors: list[str],
) -> None:
    from aipostdoc.audit.legacy.frontier import _incomplete_frontier_transition_preparation_errors, _validate_frontier_transition_transaction
    from aipostdoc.audit.legacy.storage import _read_json
    transition_transaction_path = transition_transaction_dir / "transaction.json"
    if not transition_transaction_path.exists() and not transition_transaction_path.is_symlink():
        errors.extend(
            _incomplete_frontier_transition_preparation_errors(
                run_dir,
                transition_transaction_dir,
                _ignore_scheduler_transaction=True,
                _allow_incomplete_scheduler_operation=True,
                _pending_close_manifest=(
                    scheduler_transaction.get("invocation", {}).get("evidence_manifest")
                    if isinstance(scheduler_transaction.get("invocation"), dict)
                    else None
                ),
            )
        )
        return
    if transition_transaction_path.is_symlink() or not transition_transaction_path.is_file():
        errors.append("frontier_transition_transaction_manifest_must_be_regular_file")
        return
    transition_transaction = _read_json(transition_transaction_path, errors)
    _validate_frontier_transition_transaction(
        run_dir,
        transition_transaction_dir,
        transition_transaction,
        errors,
        expected_scheduler_operation_id=str(
            scheduler_transaction["scheduler_operation_id"]
        ),
    )
    if errors:
        return
    if scheduler_transaction.get("stage") != "prepared":
        errors.append("scheduler_operation_inner_transition_requires_prepared_outer_stage")
        return
    invocation = scheduler_transaction["invocation"]
    transition = transition_transaction["transition"]
    operation_id = scheduler_transaction["scheduler_operation_id"]
    expected_node_id = invocation.get("selected_node_id") or scheduler_transaction[
        "heartbeat"
    ].get("next_node_id")
    if transition.get("scheduler_operation_id") != operation_id:
        errors.append("scheduler_operation_inner_transition_operation_id_mismatch")
    if transition.get("node_id") != expected_node_id:
        errors.append("scheduler_operation_inner_transition_node_mismatch")
    if transition.get("manifest_path") != invocation.get("evidence_manifest"):
        errors.append("scheduler_operation_inner_transition_manifest_mismatch")
    pre_transition = scheduler_transaction["pre_state"]["frontier_transition_ledger.jsonl"]
    if (
        transition_transaction.get("before_size_bytes") != pre_transition["size_bytes"]
        or transition_transaction.get("before_sha256") != pre_transition["sha256"]
    ):
        errors.append("scheduler_operation_inner_transition_pre_state_mismatch")



def _recover_scheduler_outcome_from_correlated_action(
    run_dir: Path,
    transaction: dict[str, Any],
    transitions: list[dict[str, Any]],
    stop_checks: list[dict[str, Any]],
) -> dict[str, Any] | None:
    outcome, errors = _canonical_scheduler_outcome(
        run_dir,
        transaction,
        correlated_transitions=transitions,
        correlated_stops=stop_checks,
    )
    return None if errors else outcome



def _canonical_scheduler_outcome(
    run_dir: Path,
    transaction: dict[str, Any],
    *,
    correlated_transitions: list[dict[str, Any]],
    correlated_stops: list[dict[str, Any]],
) -> tuple[dict[str, Any] | None, list[str]]:
    from aipostdoc.audit.legacy.artifacts import _stop_check_payload
    from aipostdoc.audit.legacy.frontier_projection import _frontier_projection_from_payloads, _frontier_transition_payload, _required_nonclaims_for_identity, _resolve_authority_identity, _validate_frontier_close_manifest
    from aipostdoc.audit.legacy.storage import _dedupe_errors, _read_json, _read_jsonl
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    operation_id = str(transaction["scheduler_operation_id"])
    invocation = transaction["invocation"]
    mode = str(invocation["mode"])
    errors: list[str] = []
    identity, identity_errors = _resolve_authority_identity(run_dir)
    errors.extend(identity_errors)
    prior_rows = _scheduler_operation_prior_rows(run_dir, operation_id)
    definition_errors: list[str] = []
    definitions = _read_jsonl(run_dir / "frontier_node_ledger.jsonl", definition_errors)
    anchor = _read_json(run_dir / "frontier_definition_anchor.json", definition_errors)
    migrations = _read_jsonl(run_dir / "frontier_migration_ledger.jsonl", definition_errors)
    pre_projection = _frontier_projection_from_payloads(
        run_dir,
        definitions,
        anchor,
        prior_rows["frontier_transition_ledger.jsonl"],
        migrations,
    )
    errors.extend(definition_errors + pre_projection["errors"])
    if errors:
        return None, _dedupe_errors(errors)
    pre_summary = _frontier_summary(pre_projection["records"])
    pre_next_node = _next_frontier_node(pre_projection["records"])
    frontier_status = inspect_audit_replicate_frontier_status(
        run_dir,
        _skip_validation=True,
        _ignore_scheduler_transaction=True,
    )
    if not frontier_status["accepted"]:
        return None, ["scheduler_operation_canonical_frontier_invalid"] + list(
            frontier_status["errors"]
        )

    if mode == "continue_once":
        if correlated_transitions or correlated_stops:
            errors.append("scheduler_operation_continue_has_unexpected_action_row")
        if pre_next_node is None:
            outcome = _scheduler_outcome(
                selected_node_id=invocation.get("selected_node_id"),
                verdict="blocked_invalid_stop",
                accepted=False,
                frontier_status=frontier_status,
                stop_result=None,
                errors=["no_open_safe_node_for_continue_once"],
                progress_note="No open safe node remains; run attempt_stop with ledger-derived status.",
            )
        elif pre_next_node.get("node_type") == "protected_boundary":
            outcome = _scheduler_outcome(
                selected_node_id=str(
                    pre_next_node.get("node_id") or invocation.get("selected_node_id") or ""
                ),
                verdict="blocked_protected_boundary",
                accepted=False,
                frontier_status=frontier_status,
                stop_result=None,
                errors=["next_node_requires_senior_PI_authorization"],
                progress_note="The next node is protected; local scheduler did not cross the boundary.",
            )
        elif pre_next_node.get("node_type") != "safe_local":
            outcome = _scheduler_outcome(
                selected_node_id=str(
                    pre_next_node.get("node_id") or invocation.get("selected_node_id") or ""
                ),
                verdict="blocked_invalid_stop",
                accepted=False,
                frontier_status=frontier_status,
                stop_result=None,
                errors=["next_node_is_not_safe_local"],
                progress_note="The next node is not a safe local continuation target.",
            )
        else:
            outcome = _scheduler_outcome(
                selected_node_id=str(pre_next_node["node_id"]),
                verdict="continued_safe_local_node",
                accepted=True,
                frontier_status=frontier_status,
                stop_result=None,
                errors=[],
                progress_note="Selected the highest-priority safe local node for continued work.",
            )
        return outcome, _dedupe_errors(errors)

    if mode == "close_selected_node":
        if correlated_stops:
            errors.append("scheduler_operation_close_has_unexpected_stop_row")
        node_id = invocation.get("selected_node_id") or (
            str(pre_next_node["node_id"]) if pre_next_node else ""
        )
        close_errors: list[str] = []
        evidence_manifest = invocation.get("evidence_manifest")
        definition = _frontier_node_by_id(definitions, str(node_id))
        node = _frontier_node_by_id(pre_projection["records"], str(node_id))
        evidence: dict[str, Any] = {}
        if not evidence_manifest:
            close_errors.append("evidence_manifest_required_for_frontier_close")
        else:
            if not node_id:
                close_errors.append("frontier_close_node_id_required")
            if definition is None or node is None:
                close_errors.append(f"frontier_close_unknown_node:{node_id or 'none'}")
            elif definition.get("node_type") != "safe_local":
                close_errors.append(f"frontier_close_node_not_safe_local:{node_id}")
            elif node.get("status") == "closed":
                close_errors.append(f"frontier_close_node_already_effectively_closed:{node_id}")
            elif node.get("status") not in {"open", "blocked", "legacy_unverified_closed"}:
                close_errors.append(
                    f"frontier_close_bad_prior_effective_status:{node_id}:{node.get('status')}"
                )
            if definition is not None and not close_errors:
                evidence = _validate_frontier_close_manifest(
                    run_dir,
                    manifest_relative_path=str(evidence_manifest),
                    node=definition,
                )
                close_errors.extend(evidence["errors"])
        if not close_errors and definition is not None and node is not None:
            expected_transition = _frontier_transition_payload(
                transition_index=len(prior_rows["frontier_transition_ledger.jsonl"]) + 1,
                node=definition,
                anchor=anchor,
                evidence=evidence,
                prior_effective_status=str(node["status"]),
                scheduler_operation_id=operation_id,
                identity=identity,
            )
            if correlated_transitions != [expected_transition]:
                errors.append("scheduler_operation_close_transition_mismatch")
            accepted = not errors
            outcome = _scheduler_outcome(
                selected_node_id=str(node_id),
                verdict="closed_safe_local_node" if accepted else "blocked_invalid_stop",
                accepted=accepted,
                frontier_status=frontier_status,
                stop_result=None,
                errors=[] if accepted else ["scheduler_operation_close_transition_mismatch"],
                progress_note=(
                    "Closed one safe local frontier node through validated evidence."
                    if accepted
                    else "Scheduler refused frontier closure because its evidence gate failed."
                ),
            )
        else:
            if correlated_transitions:
                errors.append("scheduler_operation_rejected_close_has_transition")
            outcome = _scheduler_outcome(
                selected_node_id=str(node_id),
                verdict="blocked_invalid_stop",
                accepted=False,
                frontier_status=frontier_status,
                stop_result=None,
                errors=_dedupe_errors(close_errors),
                progress_note=(
                    "Scheduler refused evidence-free frontier closure."
                    if not evidence_manifest
                    else "Scheduler refused frontier closure because its evidence gate failed."
                ),
            )
        return outcome, _dedupe_errors(errors)

    if correlated_transitions:
        errors.append("scheduler_operation_stop_has_unexpected_transition_row")
    stop_target = _scheduler_stop_target(pre_summary, pre_next_node)
    expected_stop = _stop_check_payload(
        endpoint_status=str(invocation["endpoint_status"]),
        safe_frontier_status=pre_summary["safe_frontier_status"],
        senior_pi_boundary_status=pre_summary["senior_PI_boundary_status"],
        budget_frontier_status=str(invocation["budget_frontier_status"]),
        next_safe_node_or_true_blocker=stop_target,
        stop_note=invocation.get("stop_note")
        or "scheduler-run attempt_stop with ledger-derived frontier status",
        declared_safe_frontier_status=pre_summary["safe_frontier_status"],
        ledger_safe_frontier_status=pre_summary["safe_frontier_status"],
        declared_senior_pi_boundary_status=pre_summary["senior_PI_boundary_status"],
        ledger_senior_pi_boundary_status=pre_summary["senior_PI_boundary_status"],
        frontier_ledger_open_safe_node_ids=pre_summary["open_safe_node_ids"],
        frontier_ledger_open_protected_node_ids=pre_summary["open_protected_node_ids"],
        frontier_ledger_true_blocker_node_ids=pre_summary["true_blocker_node_ids"],
        ledger_cross_check_errors=[],
        scheduler_operation_id=operation_id,
        identity=identity,
    )
    if correlated_stops != [expected_stop]:
        errors.append("scheduler_operation_stop_row_mismatch")
    validation = validate_audit_replicate_run(
        run_dir,
        _ignore_scheduler_transaction=True,
        _allow_incomplete_scheduler_operation=True,
    )
    stop_accepted = validation["accepted"] and expected_stop["stop_verdict"] == "accepted"
    stop_errors = list(validation["errors"])
    if expected_stop["stop_verdict"] != "accepted":
        stop_errors.append("invalid_stop_no_valid_condition")
    stop_result = {
        "schema_version": AUDIT_REPLICATE_STOP_CHECK_SCHEMA_VERSION,
        "operation": "check_audit_replicate_stop",
        "artifact": str(run_dir),
        "profile_id": identity.profile.profile_id if identity is not None else None,
        "paper_id": identity.paper_id if identity is not None else None,
        "status": "accepted" if stop_accepted else "blocked",
        "accepted": stop_accepted,
        "stop_check_path": str(run_dir / "stop_checks.jsonl"),
        "stop_check_count": transaction["pre_state"]["stop_checks.jsonl"]["row_count"] + 1,
        "stop_verdict": expected_stop["stop_verdict"],
        "valid_stop_condition": expected_stop["valid_stop_condition"],
        "invalid_stop_conditions": expected_stop["invalid_stop_conditions"],
        "next_safe_node_or_true_blocker": stop_target,
        "frontier_summary": pre_summary,
        "ledger_cross_check_errors": [],
        "validation": validation,
        "errors": _dedupe_errors(stop_errors),
        "nonclaim_boundary": _required_nonclaims_for_identity(identity),
    }
    outcome = _scheduler_outcome(
        selected_node_id=invocation.get("selected_node_id") or stop_target,
        verdict=_scheduler_stop_verdict(stop_result),
        accepted=bool(stop_result["accepted"]),
        frontier_status=frontier_status,
        stop_result=stop_result,
        errors=stop_result["errors"],
        progress_note=(
            "Ran stop-check through scheduler-run using ledger-derived safe and protected boundary statuses."
        ),
    )
    return outcome, _dedupe_errors(errors)



def _scheduler_operation_prior_rows(
    run_dir: Path,
    operation_id: str,
) -> dict[str, list[dict[str, Any]]]:
    from aipostdoc.audit.legacy.storage import _read_jsonl
    return {
        filename: [
            row
            for row in _read_jsonl(run_dir / filename, [])
            if row.get("scheduler_operation_id") != operation_id
        ]
        for filename in (
            "scheduler_heartbeat.jsonl",
            "scheduler_progress_ledger.jsonl",
            "frontier_transition_ledger.jsonl",
            "stop_checks.jsonl",
        )
    }



def _validate_completed_scheduler_operation(
    run_dir: Path,
    transaction: dict[str, Any],
    errors: list[str],
) -> None:
    from aipostdoc.audit.legacy.frontier_projection import _resolve_authority_identity
    operation_id = str(transaction["scheduler_operation_id"])
    identity, identity_errors = _resolve_authority_identity(run_dir)
    errors.extend(identity_errors)
    heartbeats = _correlated_scheduler_rows(run_dir / "scheduler_heartbeat.jsonl", operation_id)
    progress_rows = _correlated_scheduler_rows(
        run_dir / "scheduler_progress_ledger.jsonl", operation_id
    )
    transitions = _correlated_scheduler_rows(
        run_dir / "frontier_transition_ledger.jsonl", operation_id
    )
    stop_checks = _correlated_scheduler_rows(run_dir / "stop_checks.jsonl", operation_id)
    if heartbeats != [transaction["heartbeat"]]:
        errors.append("scheduler_operation_transaction_live_heartbeat_mismatch")
    if len(progress_rows) > 1:
        errors.append("scheduler_operation_transaction_live_progress_count_mismatch")
    canonical_outcome, replay_errors = _canonical_scheduler_outcome(
        run_dir,
        transaction,
        correlated_transitions=transitions,
        correlated_stops=stop_checks,
    )
    errors.extend(replay_errors)
    if canonical_outcome is None:
        return
    if transaction["outcome"] != canonical_outcome:
        errors.append("scheduler_operation_transaction_noncanonical_outcome")
    prior_rows = _scheduler_operation_prior_rows(run_dir, operation_id)
    expected_progress = _scheduler_progress_payload_from_rows(
        progress_rows=prior_rows["scheduler_progress_ledger.jsonl"],
        mode=str(transaction["invocation"]["mode"]),
        selected_node_id=canonical_outcome["selected_node_id"],
        verdict=str(canonical_outcome["verdict"]),
        accepted=bool(canonical_outcome["accepted"]),
        frontier_status=canonical_outcome["frontier_status"],
        stop_result=canonical_outcome["stop_result"],
        progress_note=str(canonical_outcome["progress_note"]),
        scheduler_operation_id=operation_id,
        identity=identity,
    )
    if transaction["progress"] != expected_progress:
        errors.append("scheduler_operation_transaction_noncanonical_progress")
    if progress_rows and progress_rows != [expected_progress]:
        errors.append("scheduler_operation_transaction_live_progress_mismatch")
    post_rows = {filename: list(rows) for filename, rows in prior_rows.items()}
    post_rows["scheduler_heartbeat.jsonl"].append(transaction["heartbeat"])
    post_rows["frontier_transition_ledger.jsonl"].extend(transitions)
    post_rows["stop_checks.jsonl"].extend(stop_checks)
    expected_post_state = _scheduler_operation_state_commitments_from_rows(post_rows)
    if transaction["post_action_state"] != expected_post_state:
        errors.append("scheduler_operation_transaction_post_action_state_mismatch")



def _validate_scheduler_operation_transaction(
    run_dir: Path,
    transaction: dict[str, Any],
    errors: list[str],
    *,
    _ignore_transition_transaction: bool = False,
) -> None:
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    if transaction.get("schema_version") != AUDIT_REPLICATE_SCHEDULER_OPERATION_TRANSACTION_SCHEMA_VERSION:
        errors.append("scheduler_operation_transaction_bad_schema_version")
    if transaction.get("stage") not in {"prepared", "action_completed"}:
        errors.append("scheduler_operation_transaction_bad_stage")
    operation_id = transaction.get("scheduler_operation_id")
    if not isinstance(operation_id, str) or not operation_id.startswith("scheduler_operation_"):
        errors.append("scheduler_operation_transaction_bad_operation_id")
    expected_keys = {
        "schema_version",
        "stage",
        "scheduler_operation_id",
        "invocation",
        "heartbeat",
        "pre_state",
        "artifact_mode",
    }
    if transaction.get("stage") == "action_completed":
        expected_keys.update({"outcome", "progress", "post_action_state"})
    if set(transaction) != expected_keys:
        errors.append("scheduler_operation_transaction_field_set_mismatch")
    invocation = transaction.get("invocation")
    heartbeat = transaction.get("heartbeat")
    pre_state = transaction.get("pre_state")
    if not isinstance(invocation, dict) or invocation.get("mode") not in SCHEDULER_RUN_MODES:
        errors.append("scheduler_operation_transaction_bad_invocation")
    elif set(invocation) != {
        "mode",
        "endpoint_status",
        "budget_frontier_status",
        "selected_node_id",
        "evidence_manifest",
        "stop_note",
    }:
        errors.append("scheduler_operation_transaction_invocation_field_set_mismatch")
    elif invocation.get("endpoint_status") not in STOP_ENDPOINT_STATUSES:
        errors.append("scheduler_operation_transaction_bad_endpoint_status")
    elif invocation.get("budget_frontier_status") not in STOP_BUDGET_FRONTIER_STATUSES:
        errors.append("scheduler_operation_transaction_bad_budget_frontier_status")
    else:
        for field in ("selected_node_id", "evidence_manifest", "stop_note"):
            value = invocation.get(field)
            if value is not None and not isinstance(value, str):
                errors.append(f"scheduler_operation_transaction_bad_invocation_{field}")
    if not isinstance(heartbeat, dict) or heartbeat.get("scheduler_operation_id") != operation_id:
        errors.append("scheduler_operation_transaction_heartbeat_mismatch")
    if not isinstance(pre_state, dict):
        errors.append("scheduler_operation_transaction_pre_state_must_be_object")
    if transaction.get("artifact_mode") != "durable_scheduler_operation_journal_not_frontier_authority":
        errors.append("scheduler_operation_transaction_bad_artifact_mode")
    if transaction.get("stage") == "action_completed":
        outcome = transaction.get("outcome")
        progress = transaction.get("progress")
        post_state = transaction.get("post_action_state")
        if not isinstance(outcome, dict) or not isinstance(progress, dict) or not isinstance(post_state, dict):
            errors.append("scheduler_operation_transaction_action_completion_payload_missing")
        elif progress.get("scheduler_operation_id") != operation_id:
            errors.append("scheduler_operation_transaction_progress_mismatch")
    if errors:
        return
    _validate_scheduler_operation_pre_state(run_dir, transaction, errors)
    if errors:
        return
    if transaction["stage"] == "prepared":
        live_heartbeats = _correlated_scheduler_rows(
            run_dir / "scheduler_heartbeat.jsonl",
            str(transaction["scheduler_operation_id"]),
        )
        if live_heartbeats not in ([], [transaction["heartbeat"]]):
            errors.append("scheduler_operation_transaction_live_heartbeat_mismatch")
            return
    validation = validate_audit_replicate_run(
        run_dir,
        _ignore_transition_transaction=_ignore_transition_transaction,
        _ignore_scheduler_transaction=True,
        _allow_incomplete_scheduler_operation=True,
        _pending_close_manifest=(
            invocation.get("evidence_manifest")
            if isinstance(invocation, dict) and invocation.get("mode") == "close_selected_node"
            else None
        ),
    )
    if not validation["accepted"]:
        errors.extend(
            f"scheduler_operation_transaction_live_validation:{error}"
            for error in validation["errors"]
        )
        return
    if transaction["stage"] == "action_completed":
        _validate_completed_scheduler_operation(run_dir, transaction, errors)



def _validate_scheduler_operation_pre_state(
    run_dir: Path,
    transaction: dict[str, Any],
    errors: list[str],
) -> None:
    from aipostdoc.audit.legacy.frontier_projection import _frontier_projection_from_payloads, _resolve_authority_identity
    from aipostdoc.audit.legacy.storage import _is_sha256, _jsonl_bytes, _read_json, _read_jsonl
    pre_state = transaction["pre_state"]
    required_files = (
        "scheduler_heartbeat.jsonl",
        "scheduler_progress_ledger.jsonl",
        "frontier_transition_ledger.jsonl",
        "stop_checks.jsonl",
    )
    if set(pre_state) != set(required_files):
        errors.append("scheduler_operation_transaction_pre_state_file_set_mismatch")
        return
    for filename in required_files:
        commitment = pre_state.get(filename)
        if not isinstance(commitment, dict) or set(commitment) != {
            "size_bytes",
            "sha256",
            "row_count",
        }:
            errors.append(f"scheduler_operation_transaction_bad_pre_state_commitment:{filename}")
            continue
        if not _is_sha256(commitment.get("sha256")):
            errors.append(f"scheduler_operation_transaction_bad_pre_state_sha256:{filename}")
        for field in ("size_bytes", "row_count"):
            value = commitment.get(field)
            if not isinstance(value, int) or isinstance(value, bool) or value < 0:
                errors.append(f"scheduler_operation_transaction_bad_pre_state_{field}:{filename}")
    if errors:
        return
    operation_index = pre_state["scheduler_progress_ledger.jsonl"]["row_count"] + 1
    expected_operation_id = f"scheduler_operation_{operation_index:04d}"
    if transaction["scheduler_operation_id"] != expected_operation_id:
        errors.append("scheduler_operation_transaction_noncanonical_operation_id")
    operation_id = transaction["scheduler_operation_id"]
    prior_rows: dict[str, list[dict[str, Any]]] = {}
    for filename in required_files:
        rows = _read_jsonl(run_dir / filename, [])
        prior_rows[filename] = [
            row for row in rows if row.get("scheduler_operation_id") != operation_id
        ]
        prior_bytes = _jsonl_bytes(prior_rows[filename])
        commitment = pre_state[filename]
        if (
            len(prior_bytes) != commitment["size_bytes"]
            or hashlib.sha256(prior_bytes).hexdigest() != commitment["sha256"]
            or len(prior_rows[filename]) != commitment["row_count"]
        ):
            errors.append(f"scheduler_operation_transaction_pre_state_mismatch:{filename}")
    if errors:
        return
    prior_heartbeats = prior_rows["scheduler_heartbeat.jsonl"]
    heartbeat_commitment = pre_state["scheduler_heartbeat.jsonl"]
    if heartbeat_commitment["row_count"] != pre_state["scheduler_progress_ledger.jsonl"]["row_count"]:
        errors.append("scheduler_operation_transaction_pre_state_audit_row_count_mismatch")
        return
    invocation = transaction["invocation"]
    identity, identity_errors = _resolve_authority_identity(run_dir)
    errors.extend(identity_errors)
    definition_errors: list[str] = []
    definitions = _read_jsonl(run_dir / "frontier_node_ledger.jsonl", definition_errors)
    anchor = _read_json(run_dir / "frontier_definition_anchor.json", definition_errors)
    migrations = _read_jsonl(run_dir / "frontier_migration_ledger.jsonl", definition_errors)
    projection = _frontier_projection_from_payloads(
        run_dir,
        definitions,
        anchor,
        prior_rows["frontier_transition_ledger.jsonl"],
        migrations,
    )
    errors.extend(definition_errors + projection["errors"])
    if errors:
        return
    summary = _frontier_summary(projection["records"])
    next_node = _next_frontier_node(projection["records"])
    expected_heartbeat = _scheduler_heartbeat_payload_from_rows(
        heartbeat_rows=prior_heartbeats,
        mode=str(invocation["mode"]),
        selected_node_id=invocation.get("selected_node_id"),
        frontier_summary=summary,
        next_node=next_node,
        scheduler_operation_id=expected_operation_id,
        identity=identity,
    )
    if transaction["heartbeat"] != expected_heartbeat:
        errors.append("scheduler_operation_transaction_noncanonical_heartbeat")



def _append_exact_jsonl_row(
    path: Path,
    row: dict[str, Any],
    *,
    id_field: str,
    row_label: str,
) -> None:
    from aipostdoc.audit.legacy.storage import _read_jsonl, _write_jsonl
    read_errors: list[str] = []
    existing = _read_jsonl(path, read_errors)
    if read_errors:
        raise OSError(f"{row_label}_ledger_unreadable:" + ",".join(read_errors))
    matches = [existing_row for existing_row in existing if existing_row.get(id_field) == row.get(id_field)]
    if matches:
        if len(matches) != 1 or matches[0] != row:
            raise OSError(f"{row_label}_correlated_row_conflict")
        return
    _write_jsonl(path, existing + [row])



def _correlated_scheduler_rows(path: Path, operation_id: str) -> list[dict[str, Any]]:
    from aipostdoc.audit.legacy.storage import _read_jsonl
    return [
        row
        for row in _read_jsonl(path, [])
        if row.get("scheduler_operation_id") == operation_id
    ]



def _remove_scheduler_operation_transaction(transaction_path: Path) -> None:
    from aipostdoc.audit.legacy.storage import _fsync_directory
    transaction_path.unlink()
    _fsync_directory(transaction_path.parent)



def _frontier_summary(records: list[dict[str, Any]]) -> dict[str, Any]:
    open_safe = _open_frontier_nodes(records, node_types={"safe_local"})
    open_protected = _open_frontier_nodes(records, node_types={"protected_boundary"})
    true_blockers = [
        record
        for record in records
        if record.get("node_type") == "true_blocker"
        and record.get("status") in {"open", "blocked", "legacy_unverified_closed"}
    ]
    closed = [record for record in records if record.get("status") == "closed"]
    legacy_unverified = [record for record in records if record.get("status") == "legacy_unverified_closed"]
    blocked = [record for record in records if record.get("status") == "blocked"]
    return {
        "frontier_node_count": len(records),
        "open_safe_count": len(open_safe),
        "open_protected_count": len(open_protected),
        "true_blocker_count": len(true_blockers),
        "closed_count": len(closed),
        "blocked_count": len(blocked),
        "legacy_unverified_closed_count": len(legacy_unverified),
        "open_safe_node_ids": _node_ids(open_safe),
        "open_protected_node_ids": _node_ids(open_protected),
        "true_blocker_node_ids": _node_ids(true_blockers),
        "closed_node_ids": _node_ids(closed),
        "legacy_unverified_closed_node_ids": _node_ids(legacy_unverified),
        "safe_frontier_status": "safe_frontier_open"
        if open_safe
        else "all_safe_source_backed_nodes_closed",
        "senior_PI_boundary_status": "real_senior_PI_decision_boundary_appeared"
        if open_protected
        else "no_senior_PI_boundary",
        "true_blocker_status": "true_blocker_present" if true_blockers else "no_true_blocker_recorded",
    }



def _next_frontier_node(records: list[dict[str, Any]]) -> dict[str, Any] | None:
    candidates = [
        record
        for record in records
        if record.get("node_type") in {"safe_local", "protected_boundary"}
        and record.get("status") in {"open", "blocked", "legacy_unverified_closed"}
    ]
    if not candidates:
        candidates = [
            record
            for record in records
            if record.get("node_type") == "true_blocker"
            and record.get("status") in {"open", "blocked", "legacy_unverified_closed"}
        ]
    if not candidates:
        return None
    candidates.sort(key=lambda record: (int(record.get("priority", 999999)), str(record.get("node_id", ""))))
    return candidates[0]



def _open_frontier_nodes(records: list[dict[str, Any]], *, node_types: set[str]) -> list[dict[str, Any]]:
    return [
        record
        for record in records
        if record.get("node_type") in node_types
        and record.get("status") in {"open", "blocked", "legacy_unverified_closed"}
    ]



def _node_ids(records: list[dict[str, Any]]) -> list[str]:
    return [
        record["node_id"]
        for record in records
        if isinstance(record.get("node_id"), str) and record.get("node_id")
    ]



def _scheduler_verdict(summary: dict[str, Any]) -> str:
    if summary["open_safe_count"] > 0:
        return "continue_safe_local_frontier"
    if summary["open_protected_count"] > 0:
        return "stop_for_senior_PI_boundary"
    if summary["true_blocker_count"] > 0:
        return "stop_on_true_blocker_certificate"
    return "safe_frontier_closed"



def _scheduler_required_next_action(summary: dict[str, Any], next_node: dict[str, Any] | None) -> str:
    if next_node is None:
        return "No open frontier node remains; run stop-check with ledger-derived status before closing."
    if next_node.get("node_type") == "protected_boundary":
        return "Senior PI approval is required before crossing the protected boundary."
    if next_node.get("node_type") == "true_blocker":
        return "Write or cite the true-blocker certificate and preserve the next falsifier or unblocker."
    return str(next_node.get("next_action") or "Continue the highest-priority safe local frontier node.")



def _frontier_node_by_id(records: list[dict[str, Any]], node_id: str) -> dict[str, Any] | None:
    for record in records:
        if record.get("node_id") == node_id:
            return record
    return None



def _scheduler_stop_target(summary: dict[str, Any], next_node: dict[str, Any] | None) -> str:
    if next_node and isinstance(next_node.get("node_id"), str) and next_node.get("node_id"):
        return str(next_node["node_id"])
    if summary["open_safe_node_ids"]:
        return str(summary["open_safe_node_ids"][0])
    if summary["open_protected_node_ids"]:
        return str(summary["open_protected_node_ids"][0])
    if summary["true_blocker_node_ids"]:
        return str(summary["true_blocker_node_ids"][0])
    return "safe_frontier_closed_by_ledger"



def _scheduler_stop_verdict(stop_result: dict[str, Any]) -> str:
    valid_condition = stop_result.get("valid_stop_condition")
    if stop_result.get("accepted") and valid_condition == "declared_budget_frontier_reached_with_state_preserved":
        return "accepted_budget_frontier_phase_close"
    if stop_result.get("accepted") and valid_condition == "real_senior_PI_decision_boundary_appeared":
        return "accepted_senior_pi_boundary"
    if stop_result.get("accepted") and valid_condition == "all_safe_source_backed_nodes_closed":
        return "accepted_safe_frontier_closed"
    return "blocked_invalid_stop"



def _append_scheduler_heartbeat(run_dir: Path, record: dict[str, Any]) -> None:
    _append_exact_jsonl_row(
        run_dir / "scheduler_heartbeat.jsonl",
        record,
        id_field="scheduler_operation_id",
        row_label="scheduler_heartbeat",
    )



def _scheduler_heartbeat_payload(
    *,
    run_dir: Path,
    mode: str,
    selected_node_id: str | None,
    frontier_summary: dict[str, Any],
    next_node: dict[str, Any] | None,
    scheduler_operation_id: str | None = None,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.frontier_projection import _resolve_authority_identity
    from aipostdoc.audit.legacy.storage import _read_jsonl
    identity, identity_errors = _resolve_authority_identity(run_dir)
    if identity_errors:
        identity = None
    existing_errors: list[str] = []
    existing = _read_jsonl(run_dir / "scheduler_heartbeat.jsonl", existing_errors)
    return _scheduler_heartbeat_payload_from_rows(
        heartbeat_rows=existing,
        mode=mode,
        selected_node_id=selected_node_id,
        frontier_summary=frontier_summary,
        next_node=next_node,
        scheduler_operation_id=scheduler_operation_id,
        identity=identity,
    )



def _scheduler_heartbeat_payload_from_rows(
    *,
    heartbeat_rows: list[dict[str, Any]],
    mode: str,
    selected_node_id: str | None,
    frontier_summary: dict[str, Any],
    next_node: dict[str, Any] | None,
    scheduler_operation_id: str | None,
    identity: ResolvedRunIdentity | None = None,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.frontier_projection import _required_nonclaims_for_identity
    heartbeat_id = f"scheduler_heartbeat_{len(heartbeat_rows) + 1:04d}"
    return {
        "schema_version": AUDIT_REPLICATE_SCHEDULER_HEARTBEAT_SCHEMA_VERSION,
        "paper_id": identity.paper_id if identity is not None else BGS_PAPER_ID,
        "heartbeat_id": heartbeat_id,
        "scheduler_operation_id": scheduler_operation_id or heartbeat_id.replace(
            "scheduler_heartbeat_", "scheduler_operation_"
        ),
        "mode": mode,
        "selected_node_id": selected_node_id or "",
        "next_node_id": str(next_node.get("node_id") or "") if next_node else "",
        "safe_frontier_status": frontier_summary["safe_frontier_status"],
        "senior_PI_boundary_status": frontier_summary["senior_PI_boundary_status"],
        "open_safe_node_ids": frontier_summary["open_safe_node_ids"],
        "open_protected_node_ids": frontier_summary["open_protected_node_ids"],
        "true_blocker_node_ids": frontier_summary["true_blocker_node_ids"],
        "true_blocker_status": frontier_summary["true_blocker_status"],
        "artifact_mode": "local_scheduler_heartbeat_not_worker_execution",
        "nonclaim_boundary": _required_nonclaims_for_identity(identity),
    }



def _scheduler_progress_payload(
    *,
    run_dir: Path,
    mode: str,
    selected_node_id: str | None,
    verdict: str,
    accepted: bool,
    frontier_status: dict[str, Any],
    stop_result: dict[str, Any] | None,
    progress_note: str,
    scheduler_operation_id: str | None = None,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.frontier_projection import _resolve_authority_identity
    from aipostdoc.audit.legacy.storage import _read_jsonl
    identity, identity_errors = _resolve_authority_identity(run_dir)
    if identity_errors:
        identity = None
    existing_errors: list[str] = []
    existing = _read_jsonl(run_dir / "scheduler_progress_ledger.jsonl", existing_errors)
    return _scheduler_progress_payload_from_rows(
        progress_rows=existing,
        mode=mode,
        selected_node_id=selected_node_id,
        verdict=verdict,
        accepted=accepted,
        frontier_status=frontier_status,
        stop_result=stop_result,
        progress_note=progress_note,
        scheduler_operation_id=scheduler_operation_id,
        identity=identity,
    )



def _scheduler_progress_payload_from_rows(
    *,
    progress_rows: list[dict[str, Any]],
    mode: str,
    selected_node_id: str | None,
    verdict: str,
    accepted: bool,
    frontier_status: dict[str, Any],
    stop_result: dict[str, Any] | None,
    progress_note: str,
    scheduler_operation_id: str | None = None,
    identity: ResolvedRunIdentity | None = None,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.frontier_projection import _required_nonclaims_for_identity
    event_id = f"scheduler_event_{len(progress_rows) + 1:04d}"
    summary = frontier_status["summary"]
    return {
        "schema_version": AUDIT_REPLICATE_SCHEDULER_PROGRESS_SCHEMA_VERSION,
        "paper_id": identity.paper_id if identity is not None else BGS_PAPER_ID,
        "event_id": event_id,
        "scheduler_operation_id": scheduler_operation_id or event_id.replace(
            "scheduler_event_", "scheduler_operation_"
        ),
        "mode": mode,
        "selected_node_id": selected_node_id or "no_selected_node",
        "verdict": verdict,
        "accepted": accepted,
        "safe_frontier_status": summary["safe_frontier_status"],
        "senior_PI_boundary_status": summary["senior_PI_boundary_status"],
        "true_blocker_status": summary["true_blocker_status"],
        "open_safe_node_ids": summary["open_safe_node_ids"],
        "open_protected_node_ids": summary["open_protected_node_ids"],
        "true_blocker_node_ids": summary["true_blocker_node_ids"],
        "stop_verdict": str(stop_result.get("stop_verdict") or "not_run") if stop_result else "not_run",
        "valid_stop_condition": str(stop_result.get("valid_stop_condition") or "not_applicable")
        if stop_result
        else "not_applicable",
        "stop_check_path": str(stop_result.get("stop_check_path") or "") if stop_result else "",
        "progress_note": progress_note,
        "artifact_mode": "local_scheduler_progress_record_not_worker_execution",
        "nonclaim_boundary": _required_nonclaims_for_identity(identity),
    }



def _scheduler_run_blocked(
    run_dir: Path,
    *,
    mode: str,
    selected_node_id: str | None,
    errors: list[str],
) -> dict[str, Any]:
    return {
        "schema_version": AUDIT_REPLICATE_SCHEDULER_RUN_SCHEMA_VERSION,
        "operation": "run_audit_replicate_scheduler_once",
        "artifact": str(run_dir),
        "paper_id": BGS_PAPER_ID,
        "status": "blocked",
        "accepted": False,
        "mode": mode,
        "selected_node_id": selected_node_id or "",
        "verdict": "blocked_invalid_stop",
        "progress_path": str(run_dir / "scheduler_progress_ledger.jsonl"),
        "heartbeat_path": str(run_dir / "scheduler_heartbeat.jsonl"),
        "errors": errors,
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def _record_scheduler_run_result(
    run_dir: Path,
    *,
    mode: str,
    selected_node_id: str | None,
    verdict: str,
    accepted: bool,
    frontier_status: dict[str, Any],
    stop_result: dict[str, Any] | None,
    errors: list[str],
    progress_note: str,
    scheduler_operation_id: str | None = None,
    _ignore_scheduler_transaction: bool = False,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.scheduler_validation import _validate_scheduler_progress_row
    from aipostdoc.audit.legacy.storage import _dedupe_errors, _read_jsonl, _write_jsonl
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    progress = _scheduler_progress_payload(
        run_dir=run_dir,
        mode=mode,
        selected_node_id=selected_node_id,
        verdict=verdict,
        accepted=accepted,
        frontier_status=frontier_status,
        stop_result=stop_result,
        progress_note=progress_note,
        scheduler_operation_id=scheduler_operation_id,
    )
    row_errors: list[str] = []
    _validate_scheduler_progress_row(progress, 1, row_errors)
    if row_errors:
        return _scheduler_run_blocked(
            run_dir,
            mode=mode,
            selected_node_id=selected_node_id,
            errors=row_errors,
        )

    progress_path = run_dir / "scheduler_progress_ledger.jsonl"
    existing_errors: list[str] = []
    existing = _read_jsonl(progress_path, existing_errors)
    if existing_errors:
        return _scheduler_run_blocked(
            run_dir,
            mode=mode,
            selected_node_id=selected_node_id,
            errors=existing_errors,
        )
    _write_jsonl(progress_path, existing + [progress])

    validation = validate_audit_replicate_run(
        run_dir,
        _ignore_scheduler_transaction=_ignore_scheduler_transaction,
    )
    final_errors = _dedupe_errors(errors + validation["errors"])
    final_accepted = accepted and validation["accepted"] and not final_errors
    return {
        "schema_version": AUDIT_REPLICATE_SCHEDULER_RUN_SCHEMA_VERSION,
        "operation": "run_audit_replicate_scheduler_once",
        "artifact": str(run_dir),
        "paper_id": BGS_PAPER_ID,
        "status": "accepted" if final_accepted else "blocked",
        "accepted": final_accepted,
        "mode": mode,
        "selected_node_id": selected_node_id or "no_selected_node",
        "verdict": verdict,
        "progress_path": str(progress_path),
        "progress_count": len(existing) + 1,
        "heartbeat_path": str(run_dir / "scheduler_heartbeat.jsonl"),
        "frontier_summary": frontier_status["summary"],
        "next_frontier_node": frontier_status["next_frontier_node"],
        "stop_result": stop_result,
        "validation": validation,
        "errors": final_errors,
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



__all__ = (
    "inspect_audit_replicate_frontier_status",
    "inspect_audit_replicate_scheduler_next",
    "run_audit_replicate_scheduler_once",
    "_run_audit_replicate_scheduler_once_locked",
    "_execute_prepared_scheduler_operation",
    "_scheduler_outcome",
    "_next_scheduler_operation_id",
    "_prepare_scheduler_operation_transaction",
    "_scheduler_operation_state_commitments",
    "_scheduler_operation_state_commitments_from_rows",
    "_complete_scheduler_operation",
    "_finalize_scheduler_operation",
    "_recover_scheduler_operation_transaction",
    "_validate_scheduler_transition_recovery_binding",
    "_recover_scheduler_outcome_from_correlated_action",
    "_canonical_scheduler_outcome",
    "_scheduler_operation_prior_rows",
    "_validate_completed_scheduler_operation",
    "_validate_scheduler_operation_transaction",
    "_validate_scheduler_operation_pre_state",
    "_append_exact_jsonl_row",
    "_correlated_scheduler_rows",
    "_remove_scheduler_operation_transaction",
    "_frontier_summary",
    "_next_frontier_node",
    "_open_frontier_nodes",
    "_node_ids",
    "_scheduler_verdict",
    "_scheduler_required_next_action",
    "_frontier_node_by_id",
    "_scheduler_stop_target",
    "_scheduler_stop_verdict",
    "_append_scheduler_heartbeat",
    "_scheduler_heartbeat_payload",
    "_scheduler_heartbeat_payload_from_rows",
    "_scheduler_progress_payload",
    "_scheduler_progress_payload_from_rows",
    "_scheduler_run_blocked",
    "_record_scheduler_run_result",
)
