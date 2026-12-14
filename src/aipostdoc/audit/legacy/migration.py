from __future__ import annotations

import hashlib
from pathlib import Path
import shutil
from typing import Any

from aipostdoc.audit_replicate_profiles import GENERIC_PROFILE_ID, resolve_run_profile, run_looks_like_legacy_bgs

from aipostdoc.audit.legacy.constants import (
    AUDIT_REPLICATE_FRONTIER_MIGRATION_COMMITMENT_SCHEMA_VERSION,
    AUDIT_REPLICATE_FRONTIER_MIGRATION_RESULT_SCHEMA_VERSION,
    AUDIT_REPLICATE_FRONTIER_MIGRATION_SCHEMA_VERSION,
    AUDIT_REPLICATE_FRONTIER_MIGRATION_TRANSACTION_SCHEMA_VERSION,
    BGS_PAPER_ID,
    BGS_REQUIRED_NONCLAIMS,
    V39_FRONTIER_MIGRATION_TARGETS,
    V39_FRONTIER_MIGRATION_TRANSACTION_DIRNAME,
    V39_FRONTIER_NEW_MIGRATION_TARGETS,
    V39_FRONTIER_NODE_ID,
)


def migrate_audit_replicate_frontier_v39(run_dir: Path) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _frontier_mutation_lock
    if run_dir.exists() and run_dir.is_dir():
        try:
            identity = resolve_run_profile(run_dir)
        except ValueError as exc:
            transaction_dir = run_dir / V39_FRONTIER_MIGRATION_TRANSACTION_DIRNAME
            if transaction_dir.exists() or transaction_dir.is_symlink():
                identity = None
            else:
                return {
                    "schema_version": AUDIT_REPLICATE_FRONTIER_MIGRATION_RESULT_SCHEMA_VERSION,
                    "operation": "migrate_audit_replicate_frontier_v39",
                    "artifact": str(run_dir),
                    "paper_id": BGS_PAPER_ID if run_looks_like_legacy_bgs(run_dir) else None,
                    "profile_id": None,
                    "status": "blocked",
                    "accepted": False,
                    "migration_status": "blocked",
                    "writes_performed": False,
                    "errors": [str(exc)],
                    "nonclaim_boundary": [],
                }
        if identity is not None and identity.profile.profile_id == GENERIC_PROFILE_ID:
            return {
                "schema_version": AUDIT_REPLICATE_FRONTIER_MIGRATION_RESULT_SCHEMA_VERSION,
                "operation": "migrate_audit_replicate_frontier_v39",
                "artifact": str(run_dir),
                "paper_id": identity.paper_id,
                "profile_id": identity.profile.profile_id,
                "status": "blocked",
                "accepted": False,
                "migration_status": "blocked",
                "writes_performed": False,
                "errors": ["migrate_audit_replicate_frontier_v39_requires_bgs_profile"],
                "nonclaim_boundary": list(identity.profile.required_nonclaims),
            }
    try:
        with _frontier_mutation_lock(run_dir):
            return _migrate_audit_replicate_frontier_v39_locked(run_dir)
    except OSError as exc:
        return {
            "schema_version": AUDIT_REPLICATE_FRONTIER_MIGRATION_RESULT_SCHEMA_VERSION,
            "operation": "migrate_audit_replicate_frontier_v39",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "migration_status": "blocked",
            "writes_performed": False,
            "errors": [f"frontier_mutation_lock_failed:{exc}"],
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }



def _migrate_audit_replicate_frontier_v39_locked(run_dir: Path) -> dict[str, Any]:
    from aipostdoc.audit.legacy.frontier_projection import _matches_known_v38_frontier_node
    from aipostdoc.audit.legacy.storage import _dedupe_errors, _jsonl_bytes, _read_json, _read_jsonl, _validate_frontier_authority_file_types
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    operation = "migrate_audit_replicate_frontier_v39"
    result_base = {
        "schema_version": AUDIT_REPLICATE_FRONTIER_MIGRATION_RESULT_SCHEMA_VERSION,
        "operation": operation,
        "artifact": str(run_dir),
        "paper_id": BGS_PAPER_ID,
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }
    if not run_dir.exists() or not run_dir.is_dir():
        return {
            **result_base,
            "status": "blocked",
            "accepted": False,
            "migration_status": "blocked",
            "writes_performed": False,
            "errors": ["run_dir_missing_or_not_directory"],
        }

    authority_errors: list[str] = []
    _validate_frontier_authority_file_types(run_dir, authority_errors)
    if authority_errors:
        return {
            **result_base,
            "status": "blocked",
            "accepted": False,
            "migration_status": "blocked",
            "writes_performed": False,
            "errors": authority_errors,
        }

    transaction_dir = run_dir / V39_FRONTIER_MIGRATION_TRANSACTION_DIRNAME
    if transaction_dir.exists():
        recovery = _recover_frontier_migration_transaction(run_dir, transaction_dir, result_base)
        if recovery is not None:
            return recovery

    authority_paths = (
        run_dir / "frontier_definition_anchor.json",
        run_dir / "frontier_transition_ledger.jsonl",
        run_dir / "frontier_migration_ledger.jsonl",
    )
    node_errors: list[str] = []
    definitions = _read_jsonl(run_dir / "frontier_node_ledger.jsonl", node_errors)
    all_authority_files_exist = all(path.exists() for path in authority_paths)
    all_nodes_have_gates = bool(definitions) and all(isinstance(row.get("close_gate"), dict) for row in definitions)
    if all_authority_files_exist and all_nodes_have_gates:
        validation = validate_audit_replicate_run(run_dir)
        if validation["accepted"]:
            return {
                **result_base,
                "status": "accepted",
                "accepted": True,
                "migration_status": "already_migrated",
                "writes_performed": False,
                "errors": [],
                "validation": validation,
            }
        return {
            **result_base,
            "status": "blocked",
            "accepted": False,
            "migration_status": "blocked",
            "writes_performed": False,
            "errors": _dedupe_errors(["v39_frontier_present_but_invalid"] + validation["errors"]),
            "validation": validation,
        }

    if any(path.exists() for path in authority_paths) or any("close_gate" in row for row in definitions):
        return {
            **result_base,
            "status": "blocked",
            "accepted": False,
            "migration_status": "blocked",
            "writes_performed": False,
            "errors": _dedupe_errors(node_errors + ["ambiguous_mixed_pre_v39_frontier_state"]),
        }

    legacy_validation = validate_audit_replicate_run(run_dir, _allow_legacy_frontier=True)
    errors = list(node_errors) + list(legacy_validation["errors"])
    if len(definitions) != 1:
        errors.append("pre_v39_frontier_must_contain_exactly_one_known_seed_node")
    legacy_node = definitions[0] if len(definitions) == 1 else None
    if legacy_node is not None and not _matches_known_v38_frontier_node(legacy_node):
        errors.append("unknown_or_modified_pre_v39_frontier_definition")
    state_machine_errors: list[str] = []
    state_machine = _read_json(run_dir / "controller_state_machine.json", state_machine_errors)
    errors.extend(state_machine_errors)
    stop_contract = state_machine.get("invalid_stop_checker")
    if not isinstance(stop_contract, dict):
        errors.append("pre_v39_state_machine_missing_stop_contract")
    else:
        valid_stops = stop_contract.get("valid_stop_conditions")
        invalid_stops = stop_contract.get("invalid_stop_conditions")
        if not isinstance(valid_stops, list) or "declared_endpoint_passed" not in valid_stops:
            errors.append("pre_v39_state_machine_missing_legacy_endpoint_stop")
        if (
            isinstance(invalid_stops, list)
            and "endpoint_passage_requires_validated_endpoint_evidence" in invalid_stops
        ):
            errors.append("ambiguous_mixed_pre_v39_frontier_and_v39_endpoint_contract")
    if legacy_node is not None:
        expected_legacy_bytes = _jsonl_bytes([legacy_node])
        try:
            actual_legacy_bytes = (run_dir / "frontier_node_ledger.jsonl").read_bytes()
        except OSError as exc:
            errors.append(f"pre_v39_frontier_ledger_unreadable:{exc}")
        else:
            if actual_legacy_bytes != expected_legacy_bytes:
                errors.append("ambiguous_noncanonical_pre_v39_frontier_ledger_bytes")
    if errors or legacy_node is None:
        return {
            **result_base,
            "status": "blocked",
            "accepted": False,
            "migration_status": "blocked",
            "writes_performed": False,
            "errors": _dedupe_errors(errors),
            "legacy_validation": legacy_validation,
        }

    historical_stop_errors: list[str] = []
    historical_scheduler_errors: list[str] = []
    historical_stop_rows = _read_jsonl(run_dir / "stop_checks.jsonl", historical_stop_errors)
    historical_scheduler_rows = _read_jsonl(
        run_dir / "scheduler_progress_ledger.jsonl",
        historical_scheduler_errors,
    )
    historical_heartbeat_errors: list[str] = []
    historical_heartbeat_rows = _read_jsonl(
        run_dir / "scheduler_heartbeat.jsonl",
        historical_heartbeat_errors,
    )
    if historical_stop_errors or historical_scheduler_errors or historical_heartbeat_errors:
        return {
            **result_base,
            "status": "blocked",
            "accepted": False,
            "migration_status": "blocked",
            "writes_performed": False,
            "errors": _dedupe_errors(
                historical_stop_errors + historical_scheduler_errors + historical_heartbeat_errors
            ),
        }
    historical_stop_bytes = (run_dir / "stop_checks.jsonl").read_bytes()
    historical_scheduler_bytes = (run_dir / "scheduler_progress_ledger.jsonl").read_bytes()
    historical_heartbeat_bytes = (run_dir / "scheduler_heartbeat.jsonl").read_bytes()
    migration, staged_payloads = _frontier_migration_payloads(
        legacy_node,
        historical_stop_rows=historical_stop_rows,
        historical_stop_bytes=historical_stop_bytes,
        historical_scheduler_rows=historical_scheduler_rows,
        historical_scheduler_bytes=historical_scheduler_bytes,
        historical_heartbeat_rows=historical_heartbeat_rows,
        historical_heartbeat_bytes=historical_heartbeat_bytes,
    )
    try:
        transaction = _prepare_frontier_migration_transaction(
            run_dir,
            transaction_dir,
            staged_payloads,
        )
    except Exception as exc:
        cleanup_error = _try_remove_migration_transaction(transaction_dir)
        return {
            **result_base,
            "status": "blocked",
            "accepted": False,
            "migration_status": (
                "migration_staging_failed" if cleanup_error is None else "migration_recovery_required"
            ),
            "writes_performed": False,
            "errors": _dedupe_errors(
                [f"frontier_migration_staging_failed:{exc}"]
                + ([cleanup_error] if cleanup_error is not None else [])
            ),
        }
    try:
        _complete_frontier_migration_transaction(run_dir, transaction_dir, transaction)
        validation = validate_audit_replicate_run(run_dir, _ignore_migration_transaction=True)
        if not validation["accepted"]:
            raise RuntimeError("post_migration_validation_failed:" + ",".join(validation["errors"]))
    except Exception as exc:
        rollback_errors = _rollback_frontier_migration_transaction(run_dir, transaction_dir, transaction)
        if not rollback_errors:
            cleanup_error = _try_remove_migration_transaction(transaction_dir)
            if cleanup_error is not None:
                rollback_errors.append(cleanup_error)
        return {
            **result_base,
            "status": "blocked",
            "accepted": False,
            "migration_status": (
                "migration_commit_failed_rolled_back"
                if not rollback_errors
                else "migration_recovery_required"
            ),
            "writes_performed": False,
            "errors": _dedupe_errors(
                [f"frontier_migration_commit_failed:{exc}"] + rollback_errors
            ),
        }
    try:
        _remove_migration_transaction(transaction_dir)
    except OSError as exc:
        return {
            **result_base,
            "status": "blocked",
            "accepted": False,
            "migration_status": "migration_recovery_required",
            "writes_performed": True,
            "migration_record": migration,
            "validation": validation,
            "errors": [f"frontier_migration_transaction_cleanup_failed:{exc}"],
        }
    return {
        **result_base,
        "status": "accepted",
        "accepted": True,
        "migration_status": "migrated",
        "writes_performed": True,
        "migration_record": migration,
        "validation": validation,
        "errors": [],
    }



def _frontier_migration_payloads(
    legacy_node: dict[str, Any],
    *,
    historical_stop_rows: list[dict[str, Any]],
    historical_stop_bytes: bytes,
    historical_scheduler_rows: list[dict[str, Any]],
    historical_scheduler_bytes: bytes,
    historical_heartbeat_rows: list[dict[str, Any]],
    historical_heartbeat_bytes: bytes,
) -> tuple[dict[str, Any], dict[str, bytes]]:
    from aipostdoc.audit.legacy.frontier_projection import _frontier_definition_anchor_payload, _v39_seed_close_gate
    from aipostdoc.audit.legacy.scientific_artifacts import _state_machine_payload
    from aipostdoc.audit.legacy.storage import _canonical_sha256, _json_bytes, _jsonl_bytes
    pre_definition_bytes = _jsonl_bytes([legacy_node])
    migrated_node = dict(legacy_node)
    migrated_node["close_gate"] = _v39_seed_close_gate()
    migrated_definitions = [migrated_node]
    post_definition_bytes = _jsonl_bytes(migrated_definitions)
    transition_bytes = b""
    state_machine_bytes = _json_bytes(_state_machine_payload())
    migration_commitment = {
        "schema_version": AUDIT_REPLICATE_FRONTIER_MIGRATION_COMMITMENT_SCHEMA_VERSION,
        "source_frontier_version": "pre_v39_v38_known_seed",
        "target_frontier_version": "v39_evidence_bound_transitions",
        "prior_claimed_status": str(legacy_node["status"]),
        "pre_definition_ledger_sha256": hashlib.sha256(pre_definition_bytes).hexdigest(),
        "historical_stop_check_prefix_row_count": len(historical_stop_rows),
        "historical_stop_check_prefix_size_bytes": len(historical_stop_bytes),
        "historical_stop_check_prefix_sha256": hashlib.sha256(historical_stop_bytes).hexdigest(),
        "historical_scheduler_progress_prefix_row_count": len(historical_scheduler_rows),
        "historical_scheduler_progress_prefix_size_bytes": len(historical_scheduler_bytes),
        "historical_scheduler_progress_prefix_sha256": hashlib.sha256(
            historical_scheduler_bytes
        ).hexdigest(),
        "historical_scheduler_heartbeat_prefix_row_count": len(historical_heartbeat_rows),
        "historical_scheduler_heartbeat_prefix_size_bytes": len(historical_heartbeat_bytes),
        "historical_scheduler_heartbeat_prefix_sha256": hashlib.sha256(
            historical_heartbeat_bytes
        ).hexdigest(),
    }
    anchor = _frontier_definition_anchor_payload(
        migrated_definitions,
        origin="pre_v39_migration",
        migration_commitment=migration_commitment,
    )
    migration = {
        "schema_version": AUDIT_REPLICATE_FRONTIER_MIGRATION_SCHEMA_VERSION,
        "paper_id": BGS_PAPER_ID,
        "migration_id": "frontier_migration_v39_0001",
        "source_frontier_version": "pre_v39_v38_known_seed",
        "target_frontier_version": "v39_evidence_bound_transitions",
        "node_id": V39_FRONTIER_NODE_ID,
        "prior_claimed_status": str(legacy_node["status"]),
        "effective_status_after_migration": (
            "legacy_unverified_closed" if legacy_node["status"] == "closed" else str(legacy_node["status"])
        ),
        "pre_definition_ledger_sha256": hashlib.sha256(pre_definition_bytes).hexdigest(),
        "post_definition_ledger_sha256": hashlib.sha256(post_definition_bytes).hexdigest(),
        "post_definition_anchor_sha256": anchor["anchor_sha256"],
        "post_transition_ledger_sha256": hashlib.sha256(transition_bytes).hexdigest(),
        "historical_stop_check_prefix_row_count": len(historical_stop_rows),
        "historical_stop_check_prefix_size_bytes": len(historical_stop_bytes),
        "historical_stop_check_prefix_sha256": hashlib.sha256(historical_stop_bytes).hexdigest(),
        "historical_scheduler_progress_prefix_row_count": len(historical_scheduler_rows),
        "historical_scheduler_progress_prefix_size_bytes": len(historical_scheduler_bytes),
        "historical_scheduler_progress_prefix_sha256": hashlib.sha256(
            historical_scheduler_bytes
        ).hexdigest(),
        "historical_scheduler_heartbeat_prefix_row_count": len(historical_heartbeat_rows),
        "historical_scheduler_heartbeat_prefix_size_bytes": len(historical_heartbeat_bytes),
        "historical_scheduler_heartbeat_prefix_sha256": hashlib.sha256(
            historical_heartbeat_bytes
        ).hexdigest(),
        "migration_commitment_sha256": _canonical_sha256(migration_commitment),
        "post_state_machine_sha256": hashlib.sha256(state_machine_bytes).hexdigest(),
        "invented_closure_evidence": False,
        "migration_boundary": "typed_gate_and_integrity_metadata_only_no_legacy_closure_promoted",
        "artifact_mode": "local_frontier_schema_migration_not_evidence_of_closure",
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }
    return migration, {
        "frontier_node_ledger.jsonl": post_definition_bytes,
        "frontier_definition_anchor.json": _json_bytes(anchor),
        "frontier_transition_ledger.jsonl": transition_bytes,
        "frontier_migration_ledger.jsonl": _jsonl_bytes([migration]),
        "controller_state_machine.json": state_machine_bytes,
    }



def _prepare_frontier_migration_transaction(
    run_dir: Path,
    transaction_dir: Path,
    staged_payloads: dict[str, bytes],
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _atomic_write_bytes, _fsync_directory, _json_bytes
    transaction_dir.mkdir(mode=0o700)
    if transaction_dir.is_symlink():
        raise OSError("migration_transaction_directory_must_not_be_symlink")
    staged_dir = transaction_dir / "staged"
    original_dir = transaction_dir / "original"
    staged_dir.mkdir(mode=0o700)
    original_dir.mkdir(mode=0o700)
    targets: list[dict[str, Any]] = []
    for name in V39_FRONTIER_MIGRATION_TARGETS:
        if name not in staged_payloads:
            raise ValueError(f"missing_staged_migration_target:{name}")
        live_path = run_dir / name
        if live_path.is_symlink():
            raise OSError(f"migration_target_must_not_be_symlink:{name}")
        original_exists = live_path.exists()
        original_bytes = live_path.read_bytes() if original_exists else b""
        staged_bytes = staged_payloads[name]
        _atomic_write_bytes(staged_dir / name, staged_bytes)
        if original_exists:
            _atomic_write_bytes(original_dir / name, original_bytes)
        targets.append(
            {
                "name": name,
                "original_exists": original_exists,
                "original_size_bytes": len(original_bytes),
                "original_sha256": hashlib.sha256(original_bytes).hexdigest(),
                "staged_size_bytes": len(staged_bytes),
                "staged_sha256": hashlib.sha256(staged_bytes).hexdigest(),
            }
        )
    transaction = {
        "schema_version": AUDIT_REPLICATE_FRONTIER_MIGRATION_TRANSACTION_SCHEMA_VERSION,
        "transaction_id": "frontier_migration_v39_transaction_0001",
        "target_order": list(V39_FRONTIER_MIGRATION_TARGETS),
        "targets": targets,
        "recovery_policy": "complete_verified_old_or_new_targets_else_block",
        "artifact_mode": "durable_local_migration_transaction_not_frontier_authority",
    }
    _atomic_write_bytes(transaction_dir / "transaction.json", _json_bytes(transaction))
    _fsync_directory(transaction_dir)
    _fsync_directory(run_dir)
    return transaction



def _recover_frontier_migration_transaction(
    run_dir: Path,
    transaction_dir: Path,
    result_base: dict[str, Any],
) -> dict[str, Any] | None:
    from aipostdoc.audit.legacy.storage import _dedupe_errors, _read_json, _read_jsonl
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    if transaction_dir.is_symlink():
        return {
            **result_base,
            "status": "blocked",
            "accepted": False,
            "migration_status": "migration_recovery_required",
            "writes_performed": False,
            "errors": ["frontier_migration_transaction_directory_must_not_be_symlink"],
        }
    completed = _validated_completed_frontier_migration(run_dir)
    if completed is not None:
        validation, migration = completed
        cleanup_error = _try_remove_migration_transaction(transaction_dir)
        if cleanup_error is not None:
            return {
                **result_base,
                "status": "blocked",
                "accepted": False,
                "migration_status": "migration_recovery_required",
                "writes_performed": False,
                "errors": [cleanup_error],
            }
        return {
            **result_base,
            "status": "accepted",
            "accepted": True,
            "migration_status": "migrated_recovered",
            "writes_performed": False,
            "migration_record": migration,
            "validation": validation,
            "errors": [],
        }
    transaction_path = transaction_dir / "transaction.json"
    if transaction_path.is_symlink():
        return {
            **result_base,
            "status": "blocked",
            "accepted": False,
            "migration_status": "migration_recovery_required",
            "writes_performed": False,
            "errors": ["frontier_migration_transaction_manifest_must_be_regular_file"],
        }
    if not transaction_path.exists():
        preparation_errors = _incomplete_frontier_migration_preparation_errors(
            run_dir,
            transaction_dir,
        )
        if not preparation_errors:
            cleanup_error = _try_remove_migration_transaction(transaction_dir)
            if cleanup_error is not None:
                return {
                    **result_base,
                    "status": "blocked",
                    "accepted": False,
                    "migration_status": "migration_recovery_required",
                    "writes_performed": False,
                    "errors": [cleanup_error],
                }
            return None
        return {
            **result_base,
            "status": "blocked",
            "accepted": False,
            "migration_status": "migration_recovery_required",
            "writes_performed": False,
            "errors": _dedupe_errors(
                preparation_errors
                + ["frontier_migration_transaction_manifest_missing_with_unsafe_partial_state"]
            ),
        }
    if not transaction_path.is_file():
        return {
            **result_base,
            "status": "blocked",
            "accepted": False,
            "migration_status": "migration_recovery_required",
            "writes_performed": False,
            "errors": ["frontier_migration_transaction_manifest_must_be_regular_file"],
        }
    transaction_errors: list[str] = []
    transaction = _read_json(transaction_path, transaction_errors)
    _validate_frontier_migration_transaction(run_dir, transaction_dir, transaction, transaction_errors)
    if transaction_errors:
        return {
            **result_base,
            "status": "blocked",
            "accepted": False,
            "migration_status": "migration_recovery_required",
            "writes_performed": False,
            "errors": _dedupe_errors(transaction_errors),
        }
    try:
        _complete_frontier_migration_transaction(run_dir, transaction_dir, transaction)
        validation = validate_audit_replicate_run(run_dir, _ignore_migration_transaction=True)
        if not validation["accepted"]:
            raise RuntimeError("post_recovery_validation_failed:" + ",".join(validation["errors"]))
        migration_errors: list[str] = []
        migrations = _read_jsonl(run_dir / "frontier_migration_ledger.jsonl", migration_errors)
        if migration_errors or len(migrations) != 1:
            raise RuntimeError("recovered_migration_record_unreadable")
        _remove_migration_transaction(transaction_dir)
    except Exception as exc:
        return {
            **result_base,
            "status": "blocked",
            "accepted": False,
            "migration_status": "migration_recovery_required",
            "writes_performed": True,
            "errors": [f"frontier_migration_recovery_failed:{exc}"],
        }
    return {
        **result_base,
        "status": "accepted",
        "accepted": True,
        "migration_status": "migrated_recovered",
        "writes_performed": True,
        "migration_record": migrations[0],
        "validation": validation,
        "errors": [],
    }



def _incomplete_frontier_migration_preparation_errors(
    run_dir: Path,
    transaction_dir: Path,
) -> list[str]:
    from aipostdoc.audit.legacy.frontier import _is_expected_atomic_temp_name, _partial_transaction_tree_errors
    from aipostdoc.audit.legacy.frontier_projection import _matches_known_v38_frontier_node
    from aipostdoc.audit.legacy.scientific_artifacts import _legacy_v38_state_machine_payload
    from aipostdoc.audit.legacy.storage import _authority_path_is_safe, _dedupe_errors, _json_bytes, _jsonl_bytes, _read_json, _read_jsonl
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    errors = _partial_transaction_tree_errors(
        transaction_dir,
        target_names=V39_FRONTIER_MIGRATION_TARGETS,
        label="frontier_migration_transaction",
    )

    live_paths = {name: run_dir / name for name in V39_FRONTIER_MIGRATION_TARGETS}
    for name in V39_FRONTIER_NEW_MIGRATION_TARGETS:
        path = live_paths[name]
        if path.exists() or path.is_symlink():
            errors.append(f"frontier_migration_incomplete_preparation_unexpected_live_target:{name}")

    definition_path = live_paths["frontier_node_ledger.jsonl"]
    state_machine_path = live_paths["controller_state_machine.json"]
    if not _authority_path_is_safe(definition_path):
        errors.append("frontier_migration_incomplete_preparation_definition_must_be_regular")
        legacy_definitions: list[dict[str, Any]] = []
    else:
        definition_errors: list[str] = []
        legacy_definitions = _read_jsonl(definition_path, definition_errors)
        errors.extend(
            f"frontier_migration_incomplete_preparation_{error}"
            for error in definition_errors
        )
        if len(legacy_definitions) != 1 or not _matches_known_v38_frontier_node(
            legacy_definitions[0]
        ):
            errors.append("frontier_migration_incomplete_preparation_definition_not_canonical_v38")
        elif definition_path.read_bytes() != _jsonl_bytes(legacy_definitions):
            errors.append("frontier_migration_incomplete_preparation_definition_bytes_not_canonical")

    if not _authority_path_is_safe(state_machine_path):
        errors.append("frontier_migration_incomplete_preparation_state_machine_must_be_regular")
    else:
        state_machine_errors: list[str] = []
        legacy_state_machine = _read_json(state_machine_path, state_machine_errors)
        errors.extend(
            f"frontier_migration_incomplete_preparation_{error}"
            for error in state_machine_errors
        )
        if legacy_state_machine != _legacy_v38_state_machine_payload():
            errors.append("frontier_migration_incomplete_preparation_state_machine_not_canonical_v38")
        elif state_machine_path.read_bytes() != _json_bytes(legacy_state_machine):
            errors.append("frontier_migration_incomplete_preparation_state_machine_bytes_not_canonical")

    if not errors:
        legacy_validation = validate_audit_replicate_run(
            run_dir,
            _allow_legacy_frontier=True,
            _ignore_migration_transaction=True,
        )
        if not legacy_validation["accepted"]:
            errors.extend(
                f"frontier_migration_incomplete_preparation_live_validation:{error}"
                for error in legacy_validation["errors"]
            )

    original_dir = transaction_dir / "original"
    if original_dir.exists() and not original_dir.is_symlink() and original_dir.is_dir():
        for entry in original_dir.iterdir():
            for name in V39_FRONTIER_NEW_MIGRATION_TARGETS:
                if entry.name == name or _is_expected_atomic_temp_name(entry.name, name):
                    errors.append(
                        "frontier_migration_incomplete_preparation_unexpected_original_backup:"
                        f"{entry.name}"
                    )
                    break

    for name in ("frontier_node_ledger.jsonl", "controller_state_machine.json"):
        original_path = original_dir / name
        if not original_path.exists() and not original_path.is_symlink():
            continue
        if not _authority_path_is_safe(original_path):
            errors.append(
                f"frontier_migration_incomplete_preparation_original_must_be_regular:{name}"
            )
            continue
        live_path = live_paths[name]
        if not _authority_path_is_safe(live_path) or original_path.read_bytes() != live_path.read_bytes():
            errors.append(f"frontier_migration_incomplete_preparation_original_mismatch:{name}")

    return _dedupe_errors(errors)



def _validated_completed_frontier_migration(
    run_dir: Path,
) -> tuple[dict[str, Any], dict[str, Any]] | None:
    from aipostdoc.audit.legacy.storage import _read_jsonl
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    authority_paths = [run_dir / name for name in V39_FRONTIER_MIGRATION_TARGETS]
    if not all(path.exists() and not path.is_symlink() for path in authority_paths):
        return None
    node_errors: list[str] = []
    definitions = _read_jsonl(run_dir / "frontier_node_ledger.jsonl", node_errors)
    if node_errors or not definitions or not all(isinstance(row.get("close_gate"), dict) for row in definitions):
        return None
    validation = validate_audit_replicate_run(run_dir, _ignore_migration_transaction=True)
    migration_errors: list[str] = []
    migrations = _read_jsonl(run_dir / "frontier_migration_ledger.jsonl", migration_errors)
    if not validation["accepted"] or migration_errors or len(migrations) != 1:
        return None
    return validation, migrations[0]



def _validate_frontier_migration_transaction(
    run_dir: Path,
    transaction_dir: Path,
    transaction: dict[str, Any],
    errors: list[str],
) -> None:
    from aipostdoc.audit.legacy.storage import _is_sha256
    if transaction.get("schema_version") != AUDIT_REPLICATE_FRONTIER_MIGRATION_TRANSACTION_SCHEMA_VERSION:
        errors.append("frontier_migration_transaction_bad_schema_version")
    for dirname in ("original", "staged"):
        path = transaction_dir / dirname
        if path.is_symlink() or not path.is_dir():
            errors.append(f"frontier_migration_transaction_{dirname}_directory_must_be_regular")
    if transaction.get("transaction_id") != "frontier_migration_v39_transaction_0001":
        errors.append("frontier_migration_transaction_bad_id")
    if transaction.get("target_order") != list(V39_FRONTIER_MIGRATION_TARGETS):
        errors.append("frontier_migration_transaction_bad_target_order")
    targets = transaction.get("targets")
    if not isinstance(targets, list) or len(targets) != len(V39_FRONTIER_MIGRATION_TARGETS):
        errors.append("frontier_migration_transaction_bad_targets")
        return
    by_name = {
        row.get("name"): row
        for row in targets
        if isinstance(row, dict) and isinstance(row.get("name"), str)
    }
    if set(by_name) != set(V39_FRONTIER_MIGRATION_TARGETS):
        errors.append("frontier_migration_transaction_target_set_mismatch")
        return
    for name in V39_FRONTIER_MIGRATION_TARGETS:
        row = by_name[name]
        for prefix in ("original", "staged"):
            size = row.get(f"{prefix}_size_bytes")
            digest = row.get(f"{prefix}_sha256")
            if not isinstance(size, int) or isinstance(size, bool) or size < 0:
                errors.append(f"frontier_migration_transaction_{name}_{prefix}_size_invalid")
            if not _is_sha256(digest):
                errors.append(f"frontier_migration_transaction_{name}_{prefix}_sha256_invalid")
        original_exists = row.get("original_exists")
        if not isinstance(original_exists, bool):
            errors.append(f"frontier_migration_transaction_{name}_original_exists_invalid")
            continue
        staged_path = transaction_dir / "staged" / name
        _validate_transaction_file(staged_path, row, "staged", name, errors)
        if original_exists:
            _validate_transaction_file(transaction_dir / "original" / name, row, "original", name, errors)
        elif (transaction_dir / "original" / name).exists():
            errors.append(f"frontier_migration_transaction_unexpected_original_backup:{name}")
        live_path = run_dir / name
        if live_path.is_symlink():
            errors.append(f"frontier_migration_transaction_live_target_symlink:{name}")
            continue
        if live_path.exists():
            if not live_path.is_file():
                errors.append(f"frontier_migration_transaction_live_target_not_regular_file:{name}")
                continue
            live_bytes = live_path.read_bytes()
            live_digest = hashlib.sha256(live_bytes).hexdigest()
            allowed = {row.get("staged_sha256")}
            if original_exists:
                allowed.add(row.get("original_sha256"))
            if live_digest not in allowed:
                errors.append(f"frontier_migration_transaction_unrecognized_live_bytes:{name}")
        elif original_exists:
            errors.append(f"frontier_migration_transaction_missing_original_live_target:{name}")
    if errors:
        return
    _validate_frontier_migration_transaction_semantics(run_dir, transaction_dir, by_name, errors)



def _validate_frontier_migration_transaction_semantics(
    run_dir: Path,
    transaction_dir: Path,
    by_name: dict[str, dict[str, Any]],
    errors: list[str],
) -> None:
    from aipostdoc.audit.legacy.frontier_projection import _matches_known_v38_frontier_node
    from aipostdoc.audit.legacy.scheduler_validation import _validate_scheduler_heartbeats, _validate_scheduler_progress
    from aipostdoc.audit.legacy.scientific_artifacts import _legacy_v38_state_machine_payload
    from aipostdoc.audit.legacy.scientific_validation import _validate_stop_checks
    from aipostdoc.audit.legacy.storage import _json_bytes, _jsonl_bytes, _parse_jsonl_bytes, _read_json, _read_jsonl
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    definition_row = by_name["frontier_node_ledger.jsonl"]
    state_machine_row = by_name["controller_state_machine.json"]
    if definition_row.get("original_exists") is not True:
        errors.append("frontier_migration_transaction_definition_backup_required")
        return
    if state_machine_row.get("original_exists") is not True:
        errors.append("frontier_migration_transaction_state_machine_backup_required")
        return
    for name in V39_FRONTIER_NEW_MIGRATION_TARGETS:
        if by_name[name].get("original_exists") is not False:
            errors.append(f"frontier_migration_transaction_unexpected_pre_v39_authority_file:{name}")

    definition_backup = transaction_dir / "original" / "frontier_node_ledger.jsonl"
    definition_errors: list[str] = []
    legacy_definitions = _read_jsonl(definition_backup, definition_errors)
    if definition_errors:
        errors.extend(f"frontier_migration_transaction_{error}" for error in definition_errors)
        return
    if len(legacy_definitions) != 1 or not _matches_known_v38_frontier_node(legacy_definitions[0]):
        errors.append("frontier_migration_transaction_original_definition_not_canonical_v38")
        return
    if definition_backup.read_bytes() != _jsonl_bytes(legacy_definitions):
        errors.append("frontier_migration_transaction_original_definition_bytes_not_canonical")
        return

    state_machine_backup = transaction_dir / "original" / "controller_state_machine.json"
    state_machine_errors: list[str] = []
    legacy_state_machine = _read_json(state_machine_backup, state_machine_errors)
    errors.extend(f"frontier_migration_transaction_{error}" for error in state_machine_errors)
    if legacy_state_machine != _legacy_v38_state_machine_payload():
        errors.append("frontier_migration_transaction_original_state_machine_not_canonical_v38")
        return
    if state_machine_backup.read_bytes() != _json_bytes(legacy_state_machine):
        errors.append("frontier_migration_transaction_original_state_machine_bytes_not_canonical")
        return

    stop_errors: list[str] = []
    scheduler_errors: list[str] = []
    heartbeat_errors: list[str] = []
    historical_stop_bytes = (run_dir / "stop_checks.jsonl").read_bytes()
    historical_scheduler_bytes = (run_dir / "scheduler_progress_ledger.jsonl").read_bytes()
    historical_stop_rows = _parse_jsonl_bytes(historical_stop_bytes, "stop_checks.jsonl", stop_errors)
    historical_scheduler_rows = _parse_jsonl_bytes(
        historical_scheduler_bytes,
        "scheduler_progress_ledger.jsonl",
        scheduler_errors,
    )
    historical_heartbeat_bytes = (run_dir / "scheduler_heartbeat.jsonl").read_bytes()
    historical_heartbeat_rows = _parse_jsonl_bytes(
        historical_heartbeat_bytes,
        "scheduler_heartbeat.jsonl",
        heartbeat_errors,
    )
    errors.extend(stop_errors + scheduler_errors + heartbeat_errors)
    _validate_stop_checks(
        historical_stop_rows,
        errors,
        historical_v38_prefix_count=len(historical_stop_rows),
    )
    _validate_scheduler_progress(
        historical_scheduler_rows,
        errors,
        historical_v38_prefix_count=len(historical_scheduler_rows),
    )
    _validate_scheduler_heartbeats(
        historical_heartbeat_rows,
        errors,
        historical_v38_prefix_count=len(historical_heartbeat_rows),
    )
    if errors:
        return

    legacy_validation = validate_audit_replicate_run(
        run_dir,
        _allow_legacy_frontier=True,
        _ignore_migration_transaction=True,
        _legacy_frontier_nodes_override=legacy_definitions,
    )
    if not legacy_validation["accepted"]:
        errors.extend(
            f"frontier_migration_transaction_legacy_validation:{error}"
            for error in legacy_validation["errors"]
        )
        return

    _migration, expected_staged = _frontier_migration_payloads(
        legacy_definitions[0],
        historical_stop_rows=historical_stop_rows,
        historical_stop_bytes=historical_stop_bytes,
        historical_scheduler_rows=historical_scheduler_rows,
        historical_scheduler_bytes=historical_scheduler_bytes,
        historical_heartbeat_rows=historical_heartbeat_rows,
        historical_heartbeat_bytes=historical_heartbeat_bytes,
    )
    for name in V39_FRONTIER_MIGRATION_TARGETS:
        staged_path = transaction_dir / "staged" / name
        if staged_path.read_bytes() != expected_staged[name]:
            errors.append(f"frontier_migration_transaction_noncanonical_staged_payload:{name}")



def _validate_transaction_file(
    path: Path,
    row: dict[str, Any],
    prefix: str,
    name: str,
    errors: list[str],
) -> None:
    if path.is_symlink() or not path.is_file():
        errors.append(f"frontier_migration_transaction_{prefix}_must_be_regular_file:{name}")
        return
    try:
        data = path.read_bytes()
    except OSError as exc:
        errors.append(f"frontier_migration_transaction_{prefix}_unreadable:{name}:{exc}")
        return
    if len(data) != row.get(f"{prefix}_size_bytes"):
        errors.append(f"frontier_migration_transaction_{prefix}_size_mismatch:{name}")
    if hashlib.sha256(data).hexdigest() != row.get(f"{prefix}_sha256"):
        errors.append(f"frontier_migration_transaction_{prefix}_sha256_mismatch:{name}")



def _complete_frontier_migration_transaction(
    run_dir: Path,
    transaction_dir: Path,
    transaction: dict[str, Any],
) -> None:
    from aipostdoc.audit.legacy.storage import _file_sha256
    errors: list[str] = []
    _validate_frontier_migration_transaction(run_dir, transaction_dir, transaction, errors)
    if errors:
        raise RuntimeError("invalid_frontier_migration_transaction:" + ",".join(errors))
    by_name = {row["name"]: row for row in transaction["targets"]}
    for name in V39_FRONTIER_MIGRATION_TARGETS:
        row = by_name[name]
        live_path = run_dir / name
        if live_path.exists() and _file_sha256(live_path) == row["staged_sha256"]:
            continue
        _replace_migration_target(transaction_dir / "staged" / name, live_path)



def _replace_migration_target(staged_path: Path, live_path: Path) -> None:
    from aipostdoc.audit.legacy.storage import _atomic_write_bytes
    _atomic_write_bytes(live_path, staged_path.read_bytes())



def _rollback_frontier_migration_transaction(
    run_dir: Path,
    transaction_dir: Path,
    transaction: dict[str, Any],
) -> list[str]:
    from aipostdoc.audit.legacy.storage import _atomic_write_bytes, _dedupe_errors, _file_sha256, _fsync_directory
    errors: list[str] = []
    by_name = {
        row.get("name"): row
        for row in transaction.get("targets", [])
        if isinstance(row, dict) and isinstance(row.get("name"), str)
    }
    for name in reversed(V39_FRONTIER_MIGRATION_TARGETS):
        row = by_name.get(name)
        if row is None:
            errors.append(f"frontier_migration_rollback_missing_target:{name}")
            continue
        live_path = run_dir / name
        try:
            if row.get("original_exists") is True:
                _atomic_write_bytes(live_path, (transaction_dir / "original" / name).read_bytes())
            elif live_path.exists():
                live_path.unlink()
                _fsync_directory(run_dir)
        except OSError as exc:
            errors.append(f"frontier_migration_rollback_failed:{name}:{exc}")
    for name in V39_FRONTIER_MIGRATION_TARGETS:
        row = by_name.get(name)
        if row is None:
            continue
        live_path = run_dir / name
        if row.get("original_exists") is True:
            if not live_path.exists() or _file_sha256(live_path) != row.get("original_sha256"):
                errors.append(f"frontier_migration_rollback_verification_failed:{name}")
        elif live_path.exists():
            errors.append(f"frontier_migration_rollback_unexpected_live_target:{name}")
    return _dedupe_errors(errors)



def _remove_migration_transaction(transaction_dir: Path) -> None:
    from aipostdoc.audit.legacy.storage import _fsync_directory
    if not transaction_dir.exists():
        return
    parent = transaction_dir.parent
    shutil.rmtree(transaction_dir)
    _fsync_directory(parent)



def _try_remove_migration_transaction(transaction_dir: Path) -> str | None:
    try:
        _remove_migration_transaction(transaction_dir)
    except OSError as exc:
        return f"frontier_migration_transaction_cleanup_failed:{exc}"
    return None



__all__ = (
    "migrate_audit_replicate_frontier_v39",
    "_migrate_audit_replicate_frontier_v39_locked",
    "_frontier_migration_payloads",
    "_prepare_frontier_migration_transaction",
    "_recover_frontier_migration_transaction",
    "_incomplete_frontier_migration_preparation_errors",
    "_validated_completed_frontier_migration",
    "_validate_frontier_migration_transaction",
    "_validate_frontier_migration_transaction_semantics",
    "_validate_transaction_file",
    "_complete_frontier_migration_transaction",
    "_replace_migration_target",
    "_rollback_frontier_migration_transaction",
    "_remove_migration_transaction",
    "_try_remove_migration_transaction",
)
