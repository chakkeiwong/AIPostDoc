from __future__ import annotations

import hashlib
from pathlib import Path
import shutil
from typing import Any


from aipostdoc.audit.legacy.constants import (
    AUDIT_REPLICATE_FRONTIER_NODE_SCHEMA_VERSION,
    AUDIT_REPLICATE_FRONTIER_TRANSITION_TRANSACTION_SCHEMA_VERSION,
    AUDIT_REPLICATE_STOP_CHECK_SCHEMA_VERSION,
    BGS_PAPER_ID,
    BGS_REQUIRED_NONCLAIMS,
    V39_FRONTIER_TRANSITION_TRANSACTION_DIRNAME,
)


def check_audit_replicate_stop(
    run_dir: Path,
    *,
    endpoint_status: str,
    safe_frontier_status: str,
    senior_pi_boundary_status: str,
    budget_frontier_status: str,
    next_safe_node_or_true_blocker: str,
    stop_note: str | None = None,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _frontier_mutation_lock
    try:
        with _frontier_mutation_lock(run_dir):
            return _check_audit_replicate_stop_locked(
                run_dir,
                endpoint_status=endpoint_status,
                safe_frontier_status=safe_frontier_status,
                senior_pi_boundary_status=senior_pi_boundary_status,
                budget_frontier_status=budget_frontier_status,
                next_safe_node_or_true_blocker=next_safe_node_or_true_blocker,
                stop_note=stop_note,
            )
    except OSError as exc:
        return {
            "schema_version": AUDIT_REPLICATE_STOP_CHECK_SCHEMA_VERSION,
            "operation": "check_audit_replicate_stop",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": [f"frontier_mutation_lock_failed:{exc}"],
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }



def _check_audit_replicate_stop_locked(
    run_dir: Path,
    *,
    endpoint_status: str,
    safe_frontier_status: str,
    senior_pi_boundary_status: str,
    budget_frontier_status: str,
    next_safe_node_or_true_blocker: str,
    stop_note: str | None = None,
    _scheduler_operation_id: str | None = None,
    _ignore_scheduler_transaction: bool = False,
    _allow_incomplete_scheduler_operation: bool = False,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.artifacts import _stop_check_payload
    from aipostdoc.audit.legacy.frontier_projection import _frontier_stop_cross_check_errors, _required_nonclaims_for_identity, _resolve_authority_identity
    from aipostdoc.audit.legacy.scheduler import inspect_audit_replicate_frontier_status
    from aipostdoc.audit.legacy.scientific_validation import _validate_stop_check_row
    from aipostdoc.audit.legacy.status import inspect_audit_replicate_status
    from aipostdoc.audit.legacy.storage import _dedupe_errors, _read_jsonl, _write_jsonl
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    identity, identity_errors = _resolve_authority_identity(run_dir)
    status_payload = inspect_audit_replicate_status(
        run_dir,
        _ignore_scheduler_transaction=_ignore_scheduler_transaction,
        _allow_incomplete_scheduler_operation=_allow_incomplete_scheduler_operation,
    )
    if identity_errors or not status_payload["accepted"]:
        return {
            "schema_version": AUDIT_REPLICATE_STOP_CHECK_SCHEMA_VERSION,
            "operation": "check_audit_replicate_stop",
            "artifact": str(run_dir),
            "profile_id": identity.profile.profile_id if identity is not None else None,
            "paper_id": identity.paper_id if identity is not None else None,
            "status": "blocked",
            "accepted": False,
            "errors": _dedupe_errors(identity_errors + status_payload["errors"]),
            "nonclaim_boundary": _required_nonclaims_for_identity(identity),
        }

    frontier_status = inspect_audit_replicate_frontier_status(
        run_dir,
        _skip_validation=True,
        _ignore_scheduler_transaction=_ignore_scheduler_transaction,
    )
    if not frontier_status["accepted"]:
        return {
            "schema_version": AUDIT_REPLICATE_STOP_CHECK_SCHEMA_VERSION,
            "operation": "check_audit_replicate_stop",
            "artifact": str(run_dir),
            "profile_id": identity.profile.profile_id if identity is not None else None,
            "paper_id": identity.paper_id if identity is not None else None,
            "status": "blocked",
            "accepted": False,
            "errors": frontier_status["errors"],
            "nonclaim_boundary": _required_nonclaims_for_identity(identity),
        }
    frontier_summary = frontier_status["summary"]
    effective_safe_frontier_status = frontier_summary["safe_frontier_status"]
    effective_senior_pi_boundary_status = frontier_summary["senior_PI_boundary_status"]
    ledger_cross_check_errors = _frontier_stop_cross_check_errors(
        declared_safe_frontier_status=safe_frontier_status,
        ledger_safe_frontier_status=effective_safe_frontier_status,
        declared_senior_pi_boundary_status=senior_pi_boundary_status,
        ledger_senior_pi_boundary_status=effective_senior_pi_boundary_status,
    )
    record = _stop_check_payload(
        endpoint_status=endpoint_status,
        safe_frontier_status=effective_safe_frontier_status,
        senior_pi_boundary_status=effective_senior_pi_boundary_status,
        budget_frontier_status=budget_frontier_status,
        next_safe_node_or_true_blocker=next_safe_node_or_true_blocker,
        stop_note=stop_note,
        declared_safe_frontier_status=safe_frontier_status,
        ledger_safe_frontier_status=effective_safe_frontier_status,
        declared_senior_pi_boundary_status=senior_pi_boundary_status,
        ledger_senior_pi_boundary_status=effective_senior_pi_boundary_status,
        frontier_ledger_open_safe_node_ids=frontier_summary["open_safe_node_ids"],
        frontier_ledger_open_protected_node_ids=frontier_summary["open_protected_node_ids"],
        frontier_ledger_true_blocker_node_ids=frontier_summary["true_blocker_node_ids"],
        ledger_cross_check_errors=ledger_cross_check_errors,
        scheduler_operation_id=_scheduler_operation_id,
        identity=identity,
    )
    errors: list[str] = []
    _validate_stop_check_row(
        record,
        1,
        errors,
        expected_paper_id=identity.paper_id if identity is not None else BGS_PAPER_ID,
        required_nonclaims=_required_nonclaims_for_identity(identity),
    )
    if errors:
        return {
            "schema_version": AUDIT_REPLICATE_STOP_CHECK_SCHEMA_VERSION,
            "operation": "check_audit_replicate_stop",
            "artifact": str(run_dir),
            "profile_id": identity.profile.profile_id if identity is not None else None,
            "paper_id": identity.paper_id if identity is not None else None,
            "status": "blocked",
            "accepted": False,
            "errors": errors,
            "nonclaim_boundary": _required_nonclaims_for_identity(identity),
        }

    path = run_dir / "stop_checks.jsonl"
    existing_errors: list[str] = []
    existing = _read_jsonl(path, existing_errors)
    if existing_errors:
        return {
            "schema_version": AUDIT_REPLICATE_STOP_CHECK_SCHEMA_VERSION,
            "operation": "check_audit_replicate_stop",
            "artifact": str(run_dir),
            "profile_id": identity.profile.profile_id if identity is not None else None,
            "paper_id": identity.paper_id if identity is not None else None,
            "status": "blocked",
            "accepted": False,
            "errors": existing_errors,
            "nonclaim_boundary": _required_nonclaims_for_identity(identity),
        }
    _write_jsonl(path, existing + [record])

    validation = validate_audit_replicate_run(
        run_dir,
        _ignore_scheduler_transaction=_ignore_scheduler_transaction,
        _allow_incomplete_scheduler_operation=_allow_incomplete_scheduler_operation,
    )
    accepted = validation["accepted"] and record["stop_verdict"] == "accepted"
    errors = list(validation["errors"])
    if record["stop_verdict"] != "accepted":
        errors.append("invalid_stop_no_valid_condition")
    return {
        "schema_version": AUDIT_REPLICATE_STOP_CHECK_SCHEMA_VERSION,
        "operation": "check_audit_replicate_stop",
        "artifact": str(run_dir),
        "profile_id": identity.profile.profile_id if identity is not None else None,
        "paper_id": identity.paper_id if identity is not None else None,
        "status": "accepted" if accepted else "blocked",
        "accepted": accepted,
        "stop_check_path": str(path),
        "stop_check_count": len(existing) + 1,
        "stop_verdict": record["stop_verdict"],
        "valid_stop_condition": record["valid_stop_condition"],
        "invalid_stop_conditions": record["invalid_stop_conditions"],
        "next_safe_node_or_true_blocker": next_safe_node_or_true_blocker,
        "frontier_summary": frontier_summary,
        "ledger_cross_check_errors": ledger_cross_check_errors,
        "validation": validation,
        "errors": _dedupe_errors(errors),
        "nonclaim_boundary": _required_nonclaims_for_identity(identity),
    }



def write_frontier_node(
    run_dir: Path,
    *,
    node_id: str,
    node_type: str,
    status: str,
    priority: int,
    target_phase: str,
    claim_class: str,
    description: str,
    source_or_reason: str,
    required_artifact: str,
    close_condition: str,
    next_action: str,
    protected_action: str,
    nonclaim_boundary: str,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.frontier_projection import _required_nonclaims_for_identity, _resolve_authority_identity
    identity, _ = _resolve_authority_identity(run_dir)
    return {
        "schema_version": AUDIT_REPLICATE_FRONTIER_NODE_SCHEMA_VERSION,
        "operation": "write_frontier_node",
        "artifact": str(run_dir),
        "profile_id": identity.profile.profile_id if identity is not None else None,
        "paper_id": identity.paper_id if identity is not None else BGS_PAPER_ID,
        "status": "blocked",
        "accepted": False,
        "frontier_node_path": str(run_dir / "frontier_node_ledger.jsonl"),
        "node_id": node_id,
        "node_type": node_type,
        "node_status": status,
        "errors": ["frontier_definition_changes_require_reviewed_protocol"],
        "nonclaim_boundary": _required_nonclaims_for_identity(identity),
    }



def close_audit_replicate_frontier_node(
    run_dir: Path,
    *,
    node_id: str,
    evidence_manifest: str,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.frontier_projection import _frontier_close_result
    from aipostdoc.audit.legacy.storage import _frontier_mutation_lock
    try:
        with _frontier_mutation_lock(run_dir):
            return _close_audit_replicate_frontier_node_locked(
                run_dir,
                node_id=node_id,
                evidence_manifest=evidence_manifest,
            )
    except OSError as exc:
        return _frontier_close_result(
            run_dir,
            node_id=node_id,
            evidence_manifest=evidence_manifest,
            errors=[f"frontier_mutation_lock_failed:{exc}"],
        )



def _preflight_frontier_close_evidence(
    run_dir: Path,
    *,
    node_id: str | None,
    evidence_manifest: str,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.frontier_projection import _effective_frontier_projection, _validate_frontier_close_manifest
    from aipostdoc.audit.legacy.scheduler import _frontier_node_by_id, _next_frontier_node
    from aipostdoc.audit.legacy.storage import _dedupe_errors
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    validation = validate_audit_replicate_run(
        run_dir,
        _pending_close_manifest=evidence_manifest,
    )
    if not validation["accepted"]:
        return {"accepted": False, "errors": validation["errors"]}
    projection = _effective_frontier_projection(
        run_dir,
        _pending_close_manifest=evidence_manifest,
    )
    effective_node_id = node_id
    if not effective_node_id:
        next_node = _next_frontier_node(projection["records"])
        effective_node_id = (
            str(next_node.get("node_id")) if isinstance(next_node, dict) else ""
        )
    definition = _frontier_node_by_id(
        projection["definitions"],
        str(effective_node_id or ""),
    )
    errors = list(projection["errors"])
    if not effective_node_id:
        errors.append("frontier_close_node_id_required")
    if definition is None:
        errors.append(f"frontier_close_unknown_node:{effective_node_id or 'none'}")
    elif definition.get("node_type") != "safe_local":
        errors.append(f"frontier_close_node_not_safe_local:{effective_node_id}")
    if definition is not None and not errors:
        evidence = _validate_frontier_close_manifest(
            run_dir,
            manifest_relative_path=evidence_manifest,
            node=definition,
        )
        errors.extend(evidence["errors"])
    return {"accepted": not errors, "errors": _dedupe_errors(errors)}



def _close_audit_replicate_frontier_node_locked(
    run_dir: Path,
    *,
    node_id: str,
    evidence_manifest: str,
    _scheduler_operation_id: str | None = None,
    _ignore_scheduler_transaction: bool = False,
    _allow_incomplete_scheduler_operation: bool = False,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.frontier_projection import _effective_frontier_projection, _frontier_close_result, _frontier_transition_payload, _required_nonclaims_for_identity, _resolve_authority_identity, _validate_frontier_close_manifest, _validate_frontier_transition_row
    from aipostdoc.audit.legacy.scheduler import _frontier_node_by_id
    from aipostdoc.audit.legacy.storage import _atomic_write_bytes, _dedupe_errors, _jsonl_bytes, _read_jsonl, _validate_frontier_authority_file_types
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    identity, identity_errors = _resolve_authority_identity(
        run_dir,
        pending_close_manifest=evidence_manifest,
    )
    authority_errors: list[str] = []
    _validate_frontier_authority_file_types(run_dir, authority_errors)
    authority_errors.extend(identity_errors)
    if authority_errors:
        return _frontier_close_result(
            run_dir,
            node_id=node_id,
            evidence_manifest=evidence_manifest,
            errors=authority_errors,
        )
    transaction_dir = run_dir / V39_FRONTIER_TRANSITION_TRANSACTION_DIRNAME
    if transaction_dir.exists() or transaction_dir.is_symlink():
        recovery = _recover_frontier_transition_transaction(
            run_dir,
            transaction_dir,
            node_id=node_id,
            evidence_manifest=evidence_manifest,
            _ignore_scheduler_transaction=_ignore_scheduler_transaction,
            _allow_incomplete_scheduler_operation=_allow_incomplete_scheduler_operation,
        )
        if recovery is not None:
            return recovery
    validation = validate_audit_replicate_run(
        run_dir,
        _ignore_scheduler_transaction=_ignore_scheduler_transaction,
        _allow_incomplete_scheduler_operation=_allow_incomplete_scheduler_operation,
        _pending_close_manifest=evidence_manifest,
    )
    if not validation["accepted"]:
        return _frontier_close_result(
            run_dir,
            node_id=node_id,
            evidence_manifest=evidence_manifest,
            errors=validation["errors"],
        )

    projection = _effective_frontier_projection(
        run_dir,
        _ignore_scheduler_transaction=_ignore_scheduler_transaction,
        _pending_close_manifest=evidence_manifest,
    )
    node = _frontier_node_by_id(projection["records"], node_id)
    definition = _frontier_node_by_id(projection["definitions"], node_id)
    errors = list(projection["errors"])
    if not node_id:
        errors.append("frontier_close_node_id_required")
    if definition is None or node is None:
        errors.append(f"frontier_close_unknown_node:{node_id or 'none'}")
    elif definition.get("node_type") != "safe_local":
        errors.append(f"frontier_close_node_not_safe_local:{node_id}")
    elif node.get("status") == "closed":
        errors.append(f"frontier_close_node_already_effectively_closed:{node_id}")
    elif node.get("status") not in {"open", "blocked", "legacy_unverified_closed"}:
        errors.append(f"frontier_close_bad_prior_effective_status:{node_id}:{node.get('status')}")

    anchor = projection["anchor"]
    evidence: dict[str, Any] = {}
    if definition is not None and not errors:
        evidence = _validate_frontier_close_manifest(
            run_dir,
            manifest_relative_path=evidence_manifest,
            node=definition,
        )
        errors.extend(evidence["errors"])

    transition_path = run_dir / "frontier_transition_ledger.jsonl"
    transition_errors: list[str] = []
    existing = _read_jsonl(transition_path, transition_errors)
    errors.extend(transition_errors)
    if errors or definition is None or node is None:
        return _frontier_close_result(
            run_dir,
            node_id=node_id,
            evidence_manifest=evidence_manifest,
            errors=_dedupe_errors(errors),
        )

    transition = _frontier_transition_payload(
        transition_index=len(existing) + 1,
        node=definition,
        anchor=anchor,
        evidence=evidence,
        prior_effective_status=str(node["status"]),
        scheduler_operation_id=_scheduler_operation_id,
        identity=identity,
    )
    row_errors: list[str] = []
    _validate_frontier_transition_row(
        transition,
        len(existing) + 1,
        row_errors,
        expected_paper_id=identity.paper_id if identity is not None else BGS_PAPER_ID,
        required_nonclaims=_required_nonclaims_for_identity(identity),
    )
    if row_errors:
        return _frontier_close_result(
            run_dir,
            node_id=node_id,
            evidence_manifest=evidence_manifest,
            errors=row_errors,
        )

    transition_before_bytes = transition_path.read_bytes()
    transition_after_bytes = _jsonl_bytes(existing + [transition])
    try:
        _prepare_frontier_transition_transaction(
            run_dir,
            transaction_dir,
            before_bytes=transition_before_bytes,
            after_bytes=transition_after_bytes,
            transition=transition,
        )
    except OSError as exc:
        cleanup_error = _try_remove_frontier_transition_transaction(transaction_dir)
        error_list = [f"frontier_transition_transaction_staging_failed:{exc}"]
        if cleanup_error is not None:
            error_list.extend([cleanup_error, "frontier_transition_recovery_required"])
        return _frontier_close_result(
            run_dir,
            node_id=node_id,
            evidence_manifest=evidence_manifest,
            errors=error_list,
        )
    try:
        _atomic_write_bytes(transition_path, transition_after_bytes)
    except OSError as exc:
        write_error = f"frontier_transition_atomic_replace_failed:{exc}"
        try:
            current_bytes = transition_path.read_bytes()
        except OSError as read_exc:
            return _frontier_close_result(
                run_dir,
                node_id=node_id,
                evidence_manifest=evidence_manifest,
                errors=[
                    write_error,
                    f"frontier_transition_recovery_read_failed:{read_exc}",
                    "frontier_transition_recovery_required",
                ],
            )
        if current_bytes == transition_after_bytes:
            try:
                _atomic_write_bytes(transition_path, transition_before_bytes)
            except OSError as rollback_exc:
                return _frontier_close_result(
                    run_dir,
                    node_id=node_id,
                    evidence_manifest=evidence_manifest,
                    errors=[
                        write_error,
                        f"frontier_transition_rollback_failed:{rollback_exc}",
                        "frontier_transition_recovery_required",
                    ],
                )
            current_bytes = transition_path.read_bytes()
        if current_bytes != transition_before_bytes:
            return _frontier_close_result(
                run_dir,
                node_id=node_id,
                evidence_manifest=evidence_manifest,
                errors=[
                    write_error,
                    "frontier_transition_recovery_state_unrecognized",
                    "frontier_transition_recovery_required",
                ],
            )
        cleanup_error = _try_remove_frontier_transition_transaction(transaction_dir)
        if cleanup_error is None:
            return _frontier_close_result(
                run_dir,
                node_id=node_id,
                evidence_manifest=evidence_manifest,
                errors=[write_error],
            )
        return _frontier_close_result(
            run_dir,
            node_id=node_id,
            evidence_manifest=evidence_manifest,
            errors=[write_error, cleanup_error, "frontier_transition_recovery_required"],
        )
    post_projection = _effective_frontier_projection(
        run_dir,
        _ignore_recovery_transaction=True,
        _ignore_scheduler_transaction=_ignore_scheduler_transaction,
    )
    post_node = _frontier_node_by_id(post_projection["records"], node_id)
    post_validation = validate_audit_replicate_run(
        run_dir,
        _ignore_transition_transaction=True,
        _ignore_scheduler_transaction=_ignore_scheduler_transaction,
        _allow_incomplete_scheduler_operation=_allow_incomplete_scheduler_operation,
        _pending_close_manifest=evidence_manifest,
    )
    post_errors = _dedupe_errors(post_projection["errors"] + post_validation["errors"])
    committed_errors: list[str] = []
    committed_rows = _read_jsonl(transition_path, committed_errors)
    post_errors.extend(committed_errors)
    exact_transition_committed = bool(committed_rows) and committed_rows[-1] == transition
    if not exact_transition_committed:
        post_errors.append("frontier_close_exact_transition_not_committed")
    accepted = (
        not post_errors
        and post_node is not None
        and post_node.get("status") == "closed"
        and exact_transition_committed
    )
    if not accepted and not post_errors:
        post_errors.append("frontier_close_transition_did_not_produce_effective_closure")
    if accepted:
        cleanup_error = _try_remove_frontier_transition_transaction(transaction_dir)
        if cleanup_error is not None:
            accepted = False
            post_errors.extend([cleanup_error, "frontier_transition_recovery_required"])
    return _frontier_close_result(
        run_dir,
        node_id=node_id,
        evidence_manifest=evidence_manifest,
        errors=post_errors,
        transition=transition,
        validation=post_validation,
        accepted=accepted,
    )



def _prepare_frontier_transition_transaction(
    run_dir: Path,
    transaction_dir: Path,
    *,
    before_bytes: bytes,
    after_bytes: bytes,
    transition: dict[str, Any],
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _atomic_write_bytes, _fsync_directory, _json_bytes
    transaction_dir.mkdir(mode=0o700)
    if transaction_dir.is_symlink():
        raise OSError("frontier_transition_transaction_directory_must_not_be_symlink")
    original_dir = transaction_dir / "original"
    staged_dir = transaction_dir / "staged"
    original_dir.mkdir(mode=0o700)
    staged_dir.mkdir(mode=0o700)
    _atomic_write_bytes(original_dir / "frontier_transition_ledger.jsonl", before_bytes)
    _atomic_write_bytes(staged_dir / "frontier_transition_ledger.jsonl", after_bytes)
    transaction = {
        "schema_version": AUDIT_REPLICATE_FRONTIER_TRANSITION_TRANSACTION_SCHEMA_VERSION,
        "transaction_id": str(transition["transition_id"]),
        "target": "frontier_transition_ledger.jsonl",
        "before_size_bytes": len(before_bytes),
        "before_sha256": hashlib.sha256(before_bytes).hexdigest(),
        "after_size_bytes": len(after_bytes),
        "after_sha256": hashlib.sha256(after_bytes).hexdigest(),
        "transition": transition,
        "recovery_policy": "complete_exact_prepared_transition_else_block",
        "artifact_mode": "durable_transition_journal_not_frontier_authority",
    }
    _atomic_write_bytes(transaction_dir / "transaction.json", _json_bytes(transaction))
    _fsync_directory(transaction_dir)
    _fsync_directory(run_dir)
    return transaction



def _validate_frontier_transition_transaction(
    run_dir: Path,
    transaction_dir: Path,
    transaction: dict[str, Any],
    errors: list[str],
    *,
    expected_scheduler_operation_id: str | None = None,
) -> None:
    from aipostdoc.audit.legacy.frontier_projection import _frontier_projection_from_payloads, _frontier_transition_payload, _required_nonclaims_for_identity, _resolve_authority_identity, _validate_frontier_close_manifest, _validate_frontier_transition_row
    from aipostdoc.audit.legacy.scheduler import _frontier_node_by_id
    from aipostdoc.audit.legacy.storage import _authority_path_is_safe, _jsonl_bytes, _parse_jsonl_bytes, _read_json, _read_jsonl
    identity, identity_errors = _resolve_authority_identity(run_dir)
    errors.extend(identity_errors)
    if transaction_dir.is_symlink() or not transaction_dir.is_dir():
        errors.append("frontier_transition_transaction_directory_must_be_regular")
        return
    for dirname in ("original", "staged"):
        path = transaction_dir / dirname
        if path.is_symlink() or not path.is_dir():
            errors.append(f"frontier_transition_transaction_{dirname}_directory_must_be_regular")
    if transaction.get("schema_version") != AUDIT_REPLICATE_FRONTIER_TRANSITION_TRANSACTION_SCHEMA_VERSION:
        errors.append("frontier_transition_transaction_bad_schema_version")
    if set(transaction) != {
        "schema_version",
        "transaction_id",
        "target",
        "before_size_bytes",
        "before_sha256",
        "after_size_bytes",
        "after_sha256",
        "transition",
        "recovery_policy",
        "artifact_mode",
    }:
        errors.append("frontier_transition_transaction_field_set_mismatch")
    if transaction.get("recovery_policy") != "complete_exact_prepared_transition_else_block":
        errors.append("frontier_transition_transaction_bad_recovery_policy")
    if transaction.get("artifact_mode") != "durable_transition_journal_not_frontier_authority":
        errors.append("frontier_transition_transaction_bad_artifact_mode")
    transition = transaction.get("transition")
    if not isinstance(transition, dict):
        errors.append("frontier_transition_transaction_transition_must_be_object")
        return
    if transaction.get("transaction_id") != transition.get("transition_id"):
        errors.append("frontier_transition_transaction_id_mismatch")
    transition_operation_id = transition.get("scheduler_operation_id")
    if expected_scheduler_operation_id is None:
        if transition_operation_id is not None:
            errors.append("frontier_transition_transaction_unexpected_scheduler_operation_id")
    elif transition_operation_id != expected_scheduler_operation_id:
        errors.append("frontier_transition_transaction_scheduler_operation_id_mismatch")
    if transaction.get("target") != "frontier_transition_ledger.jsonl":
        errors.append("frontier_transition_transaction_bad_target")
    original_path = transaction_dir / "original" / "frontier_transition_ledger.jsonl"
    staged_path = transaction_dir / "staged" / "frontier_transition_ledger.jsonl"
    for path, prefix in ((original_path, "before"), (staged_path, "after")):
        if path.is_symlink() or not path.is_file():
            errors.append(f"frontier_transition_transaction_{prefix}_must_be_regular_file")
            continue
        data = path.read_bytes()
        if len(data) != transaction.get(f"{prefix}_size_bytes"):
            errors.append(f"frontier_transition_transaction_{prefix}_size_mismatch")
        if hashlib.sha256(data).hexdigest() != transaction.get(f"{prefix}_sha256"):
            errors.append(f"frontier_transition_transaction_{prefix}_sha256_mismatch")
    if errors:
        return
    before_bytes = original_path.read_bytes()
    after_bytes = staged_path.read_bytes()
    before_errors: list[str] = []
    before_rows = _parse_jsonl_bytes(before_bytes, original_path.name, before_errors)
    errors.extend(f"frontier_transition_transaction_{error}" for error in before_errors)
    if after_bytes != _jsonl_bytes(before_rows + [transition]):
        errors.append("frontier_transition_transaction_noncanonical_staged_ledger")
    row_errors: list[str] = []
    _validate_frontier_transition_row(
        transition,
        len(before_rows) + 1,
        row_errors,
        expected_paper_id=identity.paper_id if identity is not None else BGS_PAPER_ID,
        required_nonclaims=_required_nonclaims_for_identity(identity),
    )
    errors.extend(f"frontier_transition_transaction_{error}" for error in row_errors)
    if not errors:
        semantic_errors: list[str] = []
        definitions = _read_jsonl(
            run_dir / "frontier_node_ledger.jsonl",
            semantic_errors,
        )
        anchor = _read_json(run_dir / "frontier_definition_anchor.json", semantic_errors)
        migrations = _read_jsonl(
            run_dir / "frontier_migration_ledger.jsonl",
            semantic_errors,
        )
        projection = _frontier_projection_from_payloads(
            run_dir,
            definitions,
            anchor,
            before_rows,
            migrations,
        )
        semantic_errors.extend(projection["errors"])
        definition = _frontier_node_by_id(
            projection["definitions"],
            str(transition.get("node_id") or ""),
        )
        node = _frontier_node_by_id(
            projection["records"],
            str(transition.get("node_id") or ""),
        )
        if definition is None or node is None:
            semantic_errors.append("frontier_transition_transaction_unknown_node")
        elif definition.get("node_type") != "safe_local":
            semantic_errors.append("frontier_transition_transaction_node_not_safe_local")
        elif node.get("status") not in {"open", "blocked", "legacy_unverified_closed"}:
            semantic_errors.append("frontier_transition_transaction_bad_prior_effective_status")
        else:
            evidence = _validate_frontier_close_manifest(
                run_dir,
                manifest_relative_path=str(transition.get("manifest_path") or ""),
                node=definition,
            )
            semantic_errors.extend(evidence["errors"])
            if not semantic_errors:
                expected_transition = _frontier_transition_payload(
                    transition_index=len(before_rows) + 1,
                    node=definition,
                    anchor=anchor,
                    evidence=evidence,
                    prior_effective_status=str(node["status"]),
                    scheduler_operation_id=expected_scheduler_operation_id,
                    identity=identity,
                )
                if transition != expected_transition:
                    semantic_errors.append(
                        "frontier_transition_transaction_noncanonical_transition_payload"
                    )
        errors.extend(semantic_errors)
    live_path = run_dir / "frontier_transition_ledger.jsonl"
    if not _authority_path_is_safe(live_path):
        errors.append("frontier_transition_transaction_live_target_must_be_regular_file")
    else:
        live_digest = hashlib.sha256(live_path.read_bytes()).hexdigest()
        if live_digest not in {transaction.get("before_sha256"), transaction.get("after_sha256")}:
            errors.append("frontier_transition_transaction_unrecognized_live_bytes")



def _recover_frontier_transition_transaction(
    run_dir: Path,
    transaction_dir: Path,
    *,
    node_id: str,
    evidence_manifest: str,
    _ignore_scheduler_transaction: bool = False,
    _allow_incomplete_scheduler_operation: bool = False,
    _scheduler_operation_id: str | None = None,
) -> dict[str, Any] | None:
    from aipostdoc.audit.legacy.frontier_projection import _frontier_close_result
    from aipostdoc.audit.legacy.storage import _atomic_write_bytes, _dedupe_errors, _read_json, _read_jsonl
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    transaction_errors: list[str] = []
    transaction_path = transaction_dir / "transaction.json"
    if not transaction_path.exists() and not transaction_path.is_symlink():
        transaction_errors.extend(
            _incomplete_frontier_transition_preparation_errors(
                run_dir,
                transaction_dir,
                _ignore_scheduler_transaction=_ignore_scheduler_transaction,
                _allow_incomplete_scheduler_operation=_allow_incomplete_scheduler_operation,
                _pending_close_manifest=evidence_manifest,
            )
        )
        if not transaction_errors:
            cleanup_error = _try_remove_frontier_transition_transaction(transaction_dir)
            if cleanup_error is None:
                return None
            transaction_errors.append(cleanup_error)
    elif transaction_path.is_symlink() or not transaction_path.is_file():
        transaction_errors.append("frontier_transition_transaction_manifest_must_be_regular_file")
        transaction: dict[str, Any] = {}
    else:
        transaction = _read_json(transaction_path, transaction_errors)
    if not transaction_path.exists() and not transaction_path.is_symlink():
        transaction = {}
    _validate_frontier_transition_transaction(
        run_dir,
        transaction_dir,
        transaction,
        transaction_errors,
        expected_scheduler_operation_id=_scheduler_operation_id,
    )
    transition = transaction.get("transition") if isinstance(transaction.get("transition"), dict) else None
    if transaction_errors or transition is None:
        return _frontier_close_result(
            run_dir,
            node_id=node_id,
            evidence_manifest=evidence_manifest,
            errors=_dedupe_errors(transaction_errors + ["frontier_transition_recovery_required"]),
        )
    staged_path = transaction_dir / "staged" / "frontier_transition_ledger.jsonl"
    try:
        _atomic_write_bytes(run_dir / "frontier_transition_ledger.jsonl", staged_path.read_bytes())
        post_validation = validate_audit_replicate_run(
            run_dir,
            _ignore_transition_transaction=True,
            _ignore_scheduler_transaction=_ignore_scheduler_transaction,
            _allow_incomplete_scheduler_operation=_allow_incomplete_scheduler_operation,
            _pending_close_manifest=str(transition.get("manifest_path") or evidence_manifest),
        )
        committed_errors: list[str] = []
        committed = _read_jsonl(run_dir / "frontier_transition_ledger.jsonl", committed_errors)
        if committed_errors or not committed or committed[-1] != transition:
            raise RuntimeError("recovered_exact_transition_not_committed")
        if not post_validation["accepted"]:
            raise RuntimeError("post_transition_recovery_validation_failed:" + ",".join(post_validation["errors"]))
        _remove_frontier_transition_transaction(transaction_dir)
    except Exception as exc:
        return _frontier_close_result(
            run_dir,
            node_id=str(transition.get("node_id") or node_id),
            evidence_manifest=str(transition.get("manifest_path") or evidence_manifest),
            errors=[f"frontier_transition_recovery_failed:{exc}", "frontier_transition_recovery_required"],
            transition=transition,
        )
    return _frontier_close_result(
        run_dir,
        node_id=str(transition.get("node_id") or node_id),
        evidence_manifest=str(transition.get("manifest_path") or evidence_manifest),
        errors=[],
        transition=transition,
        validation=post_validation,
        accepted=True,
    )



def _incomplete_frontier_transition_preparation_errors(
    run_dir: Path,
    transaction_dir: Path,
    *,
    _ignore_scheduler_transaction: bool = False,
    _allow_incomplete_scheduler_operation: bool = False,
    _pending_close_manifest: str | None = None,
) -> list[str]:
    from aipostdoc.audit.legacy.storage import _authority_path_is_safe, _dedupe_errors
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    errors = _partial_transaction_tree_errors(
        transaction_dir,
        target_names=("frontier_transition_ledger.jsonl",),
        label="frontier_transition_transaction",
    )
    live_path = run_dir / "frontier_transition_ledger.jsonl"
    validation = validate_audit_replicate_run(
        run_dir,
        _ignore_transition_transaction=True,
        _ignore_scheduler_transaction=_ignore_scheduler_transaction,
        _allow_incomplete_scheduler_operation=_allow_incomplete_scheduler_operation,
        _pending_close_manifest=_pending_close_manifest,
    )
    if not validation["accepted"]:
        errors.extend(
            f"frontier_transition_incomplete_preparation_live_validation:{error}"
            for error in validation["errors"]
        )
    if not _authority_path_is_safe(live_path):
        errors.append("frontier_transition_incomplete_preparation_live_ledger_must_be_regular")
        return _dedupe_errors(errors)
    original_path = transaction_dir / "original" / "frontier_transition_ledger.jsonl"
    staged_path = transaction_dir / "staged" / "frontier_transition_ledger.jsonl"
    if original_path.exists() or original_path.is_symlink():
        if not _authority_path_is_safe(original_path):
            errors.append("frontier_transition_incomplete_preparation_original_must_be_regular")
        elif original_path.read_bytes() != live_path.read_bytes():
            errors.append("frontier_transition_incomplete_preparation_live_ledger_changed")
    if staged_path.exists() or staged_path.is_symlink():
        if not _authority_path_is_safe(staged_path):
            errors.append("frontier_transition_incomplete_preparation_staged_must_be_regular")
        if not _authority_path_is_safe(original_path):
            errors.append("frontier_transition_incomplete_preparation_staged_without_original")
    return _dedupe_errors(errors)



def _partial_transaction_tree_errors(
    transaction_dir: Path,
    *,
    target_names: tuple[str, ...],
    label: str,
) -> list[str]:
    from aipostdoc.audit.legacy.storage import _dedupe_errors
    errors: list[str] = []
    if transaction_dir.is_symlink() or not transaction_dir.is_dir():
        return [f"{label}_directory_must_be_regular"]
    allowed_root_directories = {"original", "staged"}
    for entry in transaction_dir.iterdir():
        if entry.name in allowed_root_directories:
            if entry.is_symlink() or not entry.is_dir():
                errors.append(f"{label}_{entry.name}_directory_must_be_regular")
            continue
        if _is_expected_atomic_temp_name(entry.name, "transaction.json"):
            if entry.is_symlink() or not entry.is_file():
                errors.append(f"{label}_manifest_temp_must_be_regular")
            continue
        errors.append(f"{label}_unexpected_partial_entry:{entry.name}")
    for dirname in allowed_root_directories:
        directory = transaction_dir / dirname
        if not directory.exists() or directory.is_symlink() or not directory.is_dir():
            continue
        for entry in directory.iterdir():
            exact_target = entry.name in target_names
            temporary_target = any(
                _is_expected_atomic_temp_name(entry.name, target_name)
                for target_name in target_names
            )
            if not exact_target and not temporary_target:
                errors.append(f"{label}_unexpected_partial_{dirname}_entry:{entry.name}")
            elif entry.is_symlink() or not entry.is_file():
                errors.append(f"{label}_partial_{dirname}_entry_must_be_regular:{entry.name}")
    return _dedupe_errors(errors)



def _is_expected_atomic_temp_name(name: str, target_name: str) -> bool:
    return name.startswith(f".{target_name}.") and name.endswith(".tmp")



def _remove_frontier_transition_transaction(transaction_dir: Path) -> None:
    from aipostdoc.audit.legacy.storage import _fsync_directory
    if not transaction_dir.exists():
        return
    parent = transaction_dir.parent
    shutil.rmtree(transaction_dir)
    _fsync_directory(parent)



def _try_remove_frontier_transition_transaction(transaction_dir: Path) -> str | None:
    try:
        _remove_frontier_transition_transaction(transaction_dir)
    except OSError as exc:
        return f"frontier_transition_transaction_cleanup_failed:{exc}"
    return None



__all__ = (
    "check_audit_replicate_stop",
    "_check_audit_replicate_stop_locked",
    "write_frontier_node",
    "close_audit_replicate_frontier_node",
    "_preflight_frontier_close_evidence",
    "_close_audit_replicate_frontier_node_locked",
    "_prepare_frontier_transition_transaction",
    "_validate_frontier_transition_transaction",
    "_recover_frontier_transition_transaction",
    "_incomplete_frontier_transition_preparation_errors",
    "_partial_transaction_tree_errors",
    "_is_expected_atomic_temp_name",
    "_remove_frontier_transition_transaction",
    "_try_remove_frontier_transition_transaction",
)
