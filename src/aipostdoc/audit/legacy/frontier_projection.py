from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from aipostdoc.audit_replicate_profiles import GENERIC_PROFILE_ID, ResolvedRunIdentity, resolve_run_profile

from aipostdoc.audit.legacy.constants import (
    AUDIT_REPLICATE_FRONTIER_ANCHOR_SCHEMA_VERSION,
    AUDIT_REPLICATE_FRONTIER_CLOSE_EVIDENCE_SCHEMA_VERSION,
    AUDIT_REPLICATE_FRONTIER_CLOSE_GATE_SCHEMA_VERSION,
    AUDIT_REPLICATE_FRONTIER_CLOSE_MANIFEST_SCHEMA_VERSION,
    AUDIT_REPLICATE_FRONTIER_CLOSE_RESULT_SCHEMA_VERSION,
    AUDIT_REPLICATE_FRONTIER_MIGRATION_COMMITMENT_SCHEMA_VERSION,
    AUDIT_REPLICATE_FRONTIER_MIGRATION_SCHEMA_VERSION,
    AUDIT_REPLICATE_FRONTIER_NODE_SCHEMA_VERSION,
    AUDIT_REPLICATE_FRONTIER_TRANSITION_SCHEMA_VERSION,
    BGS_PAPER_ID,
    BGS_REQUIRED_NONCLAIMS,
    V39_FRONTIER_CLOSE_GATE_ID,
    V39_FRONTIER_EVIDENCE_PATH,
    V39_FRONTIER_MIGRATION_TRANSACTION_DIRNAME,
    V39_FRONTIER_NODE_ID,
    V39_FRONTIER_TRANSITION_TRANSACTION_DIRNAME,
    V39_SCHEDULER_OPERATION_TRANSACTION_FILENAME,
)


def _frontier_node_records() -> list[dict[str, Any]]:
    return [
        _frontier_node_payload(
            node_id="v37_frontier_scheduler_ledger_implementation",
            node_type="safe_local",
            status="open",
            priority=10,
            target_phase="controller_autonomy_productization",
            claim_class="local_controller_mechanism",
            description=(
                "Implement a frontier ledger and scheduler inspection surface so open safe work "
                "is durable controller state rather than a sentence in a plan."
            ),
            source_or_reason="V36 invalid-stop regression and V37 skeptical plan audit.",
            required_artifact="frontier_node_ledger.jsonl plus stop-check regression tests",
            close_condition="Focused tests show open safe nodes block premature stop attempts.",
            next_action="Implement and validate the ledger-derived stop-check cross-check.",
            protected_action="",
            nonclaim_boundary="not_product_ready_audit_replicate_automation",
            close_gate=_v39_seed_close_gate(),
        )
    ]



def _frontier_node_payload(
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
    close_gate: dict[str, Any] | None = None,
) -> dict[str, Any]:
    if node_type == "protected_boundary":
        stop_effect = "counts_as_senior_pi_boundary"
    elif node_type == "true_blocker":
        stop_effect = "counts_as_true_blocker"
    elif status == "closed":
        stop_effect = "counts_as_closed"
    else:
        stop_effect = "counts_as_safe_work"
    return {
        "schema_version": AUDIT_REPLICATE_FRONTIER_NODE_SCHEMA_VERSION,
        "paper_id": BGS_PAPER_ID,
        "node_id": node_id,
        "node_type": node_type,
        "status": status,
        "priority": priority,
        "target_phase": target_phase,
        "claim_class": claim_class,
        "description": description,
        "source_or_reason": source_or_reason,
        "required_artifact": required_artifact,
        "close_condition": close_condition,
        "next_action": next_action,
        "protected_action": protected_action,
        "close_gate": close_gate,
        "stop_effect": stop_effect,
        "artifact_mode": "local_frontier_node_record_not_live_scheduler",
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS) + [nonclaim_boundary],
    }



def _v39_seed_close_gate() -> dict[str, Any]:
    required_fields = [
        "schema_version",
        "node_id",
        "close_gate_id",
        "focused_tests_passed",
        "evidence_free_close_rejected",
        "direct_status_edit_rejected",
        "authority_consumers_agree",
        "nonclaim_boundary",
    ]
    expected_fields = {
        "schema_version": AUDIT_REPLICATE_FRONTIER_CLOSE_EVIDENCE_SCHEMA_VERSION,
        "node_id": V39_FRONTIER_NODE_ID,
        "close_gate_id": V39_FRONTIER_CLOSE_GATE_ID,
        "focused_tests_passed": True,
        "evidence_free_close_rejected": True,
        "direct_status_edit_rejected": True,
        "authority_consumers_agree": True,
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }
    return {
        "schema_version": AUDIT_REPLICATE_FRONTIER_CLOSE_GATE_SCHEMA_VERSION,
        "gate_id": V39_FRONTIER_CLOSE_GATE_ID,
        "node_id": V39_FRONTIER_NODE_ID,
        "required_artifacts": [
            {
                "role": "frontier_scheduler_ledger_close_evidence",
                "path": V39_FRONTIER_EVIDENCE_PATH,
                "validators": [
                    {"validator_id": "nonempty_file", "inputs": {}},
                    {
                        "validator_id": "json_object_required_fields",
                        "inputs": {"required_fields": required_fields},
                    },
                    {
                        "validator_id": "json_fields_equal",
                        "inputs": {"expected_fields": expected_fields},
                    },
                    {
                        "validator_id": "json_object_exact_fields",
                        "inputs": {"expected_fields": expected_fields},
                    },
                ],
            }
        ],
        "acceptance_conditions": [
            "manifest_matches_node_and_gate",
            "required_artifact_role_and_path_match",
            "controller_recomputes_size_sha256_and_all_validators",
            "all_controller_validator_results_accept",
        ],
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def _required_nonclaims_for_identity(
    identity: ResolvedRunIdentity | None,
) -> list[str]:
    if identity is not None and identity.profile.profile_id == GENERIC_PROFILE_ID:
        return list(identity.profile.required_nonclaims)
    return list(BGS_REQUIRED_NONCLAIMS)



def _reviewed_frontier_definitions(
    identity: ResolvedRunIdentity | None,
) -> list[dict[str, Any]]:
    from aipostdoc.audit.legacy.initialization import _generic_frontier_node_records
    if identity is not None and identity.profile.profile_id == GENERIC_PROFILE_ID:
        return _generic_frontier_node_records(identity)
    return _frontier_node_records()



def _resolve_authority_identity(
    run_dir: Path,
    *,
    pending_close_manifest: str | None = None,
) -> tuple[ResolvedRunIdentity | None, list[str]]:
    try:
        return resolve_run_profile(
            run_dir,
            pending_close_manifest=pending_close_manifest,
        ), []
    except ValueError as exc:
        return None, [str(exc)]



def _frontier_definition_anchor_payload(
    records: list[dict[str, Any]],
    *,
    origin: str = "fresh_v39_initialization",
    migration_commitment: dict[str, Any] | None = None,
    identity: ResolvedRunIdentity | None = None,
    state_machine: dict[str, Any] | None = None,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.scientific_artifacts import _state_machine_payload
    from aipostdoc.audit.legacy.storage import _canonical_sha256, _json_bytes
    node_bindings = []
    for record in records:
        gate = record.get("close_gate")
        node_bindings.append(
            {
                "node_id": record.get("node_id"),
                "node_definition_sha256": _canonical_sha256(record),
                "close_gate_id": gate.get("gate_id") if isinstance(gate, dict) else None,
                "close_gate_sha256": _canonical_sha256(gate) if isinstance(gate, dict) else None,
            }
        )
    anchor = {
        "schema_version": AUDIT_REPLICATE_FRONTIER_ANCHOR_SCHEMA_VERSION,
        "paper_id": identity.paper_id if identity is not None else BGS_PAPER_ID,
        "definition_schema_version": AUDIT_REPLICATE_FRONTIER_NODE_SCHEMA_VERSION,
        "origin": origin,
        "node_count": len(records),
        "ordered_node_ids": [record.get("node_id") for record in records],
        "node_bindings": node_bindings,
        "state_machine_sha256": hashlib.sha256(
            _json_bytes(state_machine or _state_machine_payload())
        ).hexdigest(),
        "artifact_mode": "frontier_definition_integrity_anchor_not_transition_evidence",
        "nonclaim_boundary": _required_nonclaims_for_identity(identity),
    }
    if identity is not None:
        anchor["profile_binding"] = identity.binding()
    if migration_commitment is not None:
        anchor["migration_commitment"] = migration_commitment
    return {**anchor, "anchor_sha256": _canonical_sha256(anchor)}



def _known_v38_seed_frontier_node(*, status: str = "open") -> dict[str, Any]:
    record = dict(_frontier_node_records()[0])
    record.pop("close_gate", None)
    record["status"] = status
    record["stop_effect"] = "counts_as_closed" if status == "closed" else "counts_as_safe_work"
    return record



def _matches_known_v38_frontier_node(record: dict[str, Any]) -> bool:
    status = record.get("status")
    return status in {"open", "closed"} and record == _known_v38_seed_frontier_node(status=str(status))



def _validate_legacy_frontier_nodes(records: list[dict[str, Any]], errors: list[str]) -> None:
    from aipostdoc.audit.legacy.scheduler_validation import _validate_frontier_node_row
    seen: set[str] = set()
    for index, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            errors.append(f"frontier_node_{index}_row_must_be_object")
            continue
        if "close_gate" in record:
            errors.append(f"legacy_frontier_node_{index}_must_not_have_close_gate")
        _validate_frontier_node_row(record, index, errors, require_close_gate=False)
        node_id = record.get("node_id")
        if isinstance(node_id, str):
            if node_id in seen:
                errors.append(f"duplicate_frontier_node_id:{node_id}")
            seen.add(node_id)



def _validate_frontier_authority(
    run_dir: Path,
    frontier_nodes: list[dict[str, Any]],
    frontier_anchor: dict[str, Any],
    frontier_transitions: list[dict[str, Any]],
    frontier_migrations: list[dict[str, Any]],
    errors: list[str],
    *,
    identity: ResolvedRunIdentity | None = None,
    expected_definitions: list[dict[str, Any]] | None = None,
    state_machine: dict[str, Any] | None = None,
) -> None:
    projection = _frontier_projection_from_payloads(
        run_dir,
        frontier_nodes,
        frontier_anchor,
        frontier_transitions,
        frontier_migrations,
        identity=identity,
        expected_definitions=expected_definitions,
        state_machine=state_machine,
    )
    errors.extend(projection["errors"])



def _effective_frontier_projection(
    run_dir: Path,
    *,
    _ignore_recovery_transaction: bool = False,
    _ignore_scheduler_transaction: bool = False,
    _pending_close_manifest: str | None = None,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _authority_path_is_safe, _dedupe_errors, _read_json, _read_jsonl, _validate_frontier_authority_file_types
    identity, identity_errors = _resolve_authority_identity(
        run_dir,
        pending_close_manifest=_pending_close_manifest,
    )
    authority_errors: list[str] = []
    _validate_frontier_authority_file_types(run_dir, authority_errors)
    authority_errors.extend(identity_errors)
    if authority_errors:
        definition_path = run_dir / "frontier_node_ledger.jsonl"
        definitions: list[dict[str, Any]] = []
        read_errors: list[str] = []
        if _authority_path_is_safe(definition_path):
            definitions = _read_jsonl(definition_path, read_errors)
        expected = _reviewed_frontier_definitions(identity)
        return {
            "definitions": definitions,
            "anchor": {},
            "transitions": [],
            "migrations": [],
            "records": _conservative_invalid_frontier_records(expected, definitions),
            "legacy_projection": False,
            "errors": _dedupe_errors(authority_errors + read_errors),
        }
    recovery_errors = []
    if (
        not _ignore_recovery_transaction
        and (run_dir / V39_FRONTIER_MIGRATION_TRANSACTION_DIRNAME).exists()
    ):
        recovery_errors.append("frontier_migration_recovery_required")
    if (
        not _ignore_recovery_transaction
        and (run_dir / V39_FRONTIER_TRANSITION_TRANSACTION_DIRNAME).exists()
    ):
        recovery_errors.append("frontier_transition_recovery_required")
    if (
        not _ignore_scheduler_transaction
        and (run_dir / V39_SCHEDULER_OPERATION_TRANSACTION_FILENAME).exists()
    ):
        recovery_errors.append("scheduler_operation_recovery_required")
    if recovery_errors:
        read_errors: list[str] = []
        definitions = _read_jsonl(run_dir / "frontier_node_ledger.jsonl", read_errors)
        expected = _reviewed_frontier_definitions(identity)
        return {
            "definitions": definitions,
            "anchor": {},
            "transitions": [],
            "migrations": [],
            "records": _conservative_invalid_frontier_records(expected, definitions),
            "legacy_projection": False,
            "errors": _dedupe_errors(recovery_errors + read_errors),
        }
    read_errors: list[str] = []
    definitions = _read_jsonl(run_dir / "frontier_node_ledger.jsonl", read_errors)
    anchor = _read_json(run_dir / "frontier_definition_anchor.json", read_errors)
    transitions = _read_jsonl(run_dir / "frontier_transition_ledger.jsonl", read_errors)
    migrations = _read_jsonl(run_dir / "frontier_migration_ledger.jsonl", read_errors)
    state_machine = _read_json(run_dir / "controller_state_machine.json", read_errors)
    projection = _frontier_projection_from_payloads(
        run_dir,
        definitions,
        anchor,
        transitions,
        migrations,
        identity=identity,
        expected_definitions=(
            _reviewed_frontier_definitions(identity)
            if anchor.get("profile_binding") is not None
            else None
        ),
        state_machine=state_machine,
    )
    if read_errors and not projection["legacy_projection"]:
        expected = _expected_v39_definitions(
            origin=anchor.get("origin"),
            migrations=migrations,
            identity=identity,
        )
        projection["records"] = _conservative_invalid_frontier_records(expected, definitions)
    projection["errors"] = _dedupe_errors(read_errors + projection["errors"])
    return projection



def _frontier_projection_from_payloads(
    run_dir: Path,
    definitions: list[dict[str, Any]],
    anchor: dict[str, Any],
    transitions: list[dict[str, Any]],
    migrations: list[dict[str, Any]],
    *,
    identity: ResolvedRunIdentity | None = None,
    expected_definitions: list[dict[str, Any]] | None = None,
    state_machine: dict[str, Any] | None = None,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.scientific_validation import _validate_frontier_nodes
    from aipostdoc.audit.legacy.storage import _authority_path_is_safe, _dedupe_errors, _read_json
    if identity is None:
        resolved_identity, _identity_errors = _resolve_authority_identity(run_dir)
        identity = resolved_identity
    if state_machine is None:
        state_machine_errors: list[str] = []
        state_machine = _read_json(run_dir / "controller_state_machine.json", state_machine_errors)
    authority_paths = (
        run_dir / "frontier_definition_anchor.json",
        run_dir / "frontier_transition_ledger.jsonl",
        run_dir / "frontier_migration_ledger.jsonl",
    )
    is_legacy = (
        not all(path.exists() for path in authority_paths)
        or any(not isinstance(record.get("close_gate"), dict) for record in definitions)
    )
    if is_legacy:
        errors: list[str] = ["migration_required_pre_v39_frontier"]
        _validate_legacy_frontier_nodes(definitions, errors)
        records = [_frontier_effective_base_record(record) for record in definitions]
        return {
            "definitions": definitions,
            "anchor": anchor,
            "transitions": transitions,
            "migrations": migrations,
            "records": records,
            "legacy_projection": True,
            "errors": _dedupe_errors(errors),
        }

    errors = []
    expected_paper_id = identity.paper_id if identity is not None else BGS_PAPER_ID
    required_nonclaims = _required_nonclaims_for_identity(identity)
    _validate_frontier_nodes(
        definitions,
        errors,
        expected_paper_id=expected_paper_id,
        required_nonclaims=required_nonclaims,
    )
    _validate_frontier_migrations(migrations, definitions, anchor, errors)

    origin = anchor.get("origin")
    reviewed_definitions = expected_definitions or _expected_v39_definitions(
        origin=origin,
        migrations=migrations,
        identity=identity,
    )
    if definitions != reviewed_definitions:
        errors.append("frontier_definitions_do_not_match_reviewed_v39_protocol")
    migration_commitment = anchor.get("migration_commitment")
    live_anchor = _frontier_definition_anchor_payload(
        definitions,
        origin=str(origin),
        migration_commitment=(migration_commitment if isinstance(migration_commitment, dict) else None),
        identity=identity if anchor.get("profile_binding") is not None else None,
        state_machine=state_machine,
    )
    if anchor != live_anchor:
        errors.append("frontier_definition_anchor_mismatch")
    state_machine_path = run_dir / "controller_state_machine.json"
    if _authority_path_is_safe(state_machine_path):
        if hashlib.sha256(state_machine_path.read_bytes()).hexdigest() != anchor.get(
            "state_machine_sha256"
        ):
            errors.append("frontier_state_machine_hash_mismatch")
    else:
        errors.append("frontier_state_machine_must_be_regular_file")

    records = [_frontier_effective_base_record(record) for record in definitions]
    if not errors:
        _replay_frontier_transitions(
            run_dir,
            definitions,
            anchor,
            transitions,
            records,
            errors,
            identity=identity,
        )
        if errors:
            records = _conservative_invalid_frontier_records(reviewed_definitions, definitions)
    else:
        records = _conservative_invalid_frontier_records(reviewed_definitions, definitions)
        static_transition_errors: list[str] = []
        _validate_frontier_transition_rows(
            transitions,
            static_transition_errors,
            expected_paper_id=expected_paper_id,
            required_nonclaims=required_nonclaims,
        )
        errors.extend(static_transition_errors)
    return {
        "definitions": definitions,
        "anchor": anchor,
        "transitions": transitions,
        "migrations": migrations,
        "records": records,
        "legacy_projection": False,
        "errors": _dedupe_errors(errors),
    }



def _conservative_invalid_frontier_records(
    expected_definitions: list[dict[str, Any]],
    live_definitions: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    live_by_id = {
        definition.get("node_id"): definition
        for definition in live_definitions
        if isinstance(definition.get("node_id"), str)
    }
    for definition in expected_definitions + live_definitions:
        node_id = definition.get("node_id")
        if isinstance(node_id, str) and node_id in seen_ids:
            continue
        record = _frontier_effective_base_record(definition)
        if record.get("node_type") == "safe_local":
            live = live_by_id.get(node_id)
            raw_closed = isinstance(live, dict) and live.get("status") == "closed"
            record["status"] = (
                "legacy_unverified_closed"
                if raw_closed
                else "open"
            )
            record["stop_effect"] = "counts_as_safe_work"
        records.append(record)
        if isinstance(node_id, str):
            seen_ids.add(node_id)
    return records



def _expected_v39_definitions(
    *,
    origin: Any,
    migrations: list[dict[str, Any]],
    identity: ResolvedRunIdentity | None = None,
) -> list[dict[str, Any]]:
    records = _reviewed_frontier_definitions(identity)
    if origin == "pre_v39_migration" and len(migrations) == 1:
        prior_status = migrations[0].get("prior_claimed_status")
        if prior_status in {"open", "closed"}:
            records[0]["status"] = prior_status
            records[0]["stop_effect"] = (
                "counts_as_closed" if prior_status == "closed" else "counts_as_safe_work"
            )
    return records



def _frontier_effective_base_record(record: dict[str, Any]) -> dict[str, Any]:
    effective = dict(record)
    if effective.get("status") == "closed":
        effective["status"] = "legacy_unverified_closed"
        effective["stop_effect"] = "counts_as_safe_work"
    return effective



def _validate_frontier_migrations(
    migrations: list[dict[str, Any]],
    definitions: list[dict[str, Any]],
    anchor: dict[str, Any],
    errors: list[str],
) -> None:
    from aipostdoc.audit.legacy.scientific_artifacts import _state_machine_payload
    from aipostdoc.audit.legacy.storage import _canonical_sha256, _is_sha256, _json_bytes, _jsonl_bytes
    from aipostdoc.audit.legacy.validation import _validate_nonclaims
    origin = anchor.get("origin")
    if origin not in {"fresh_v39_initialization", "pre_v39_migration"}:
        errors.append(f"frontier_anchor_bad_origin:{origin}")
    if origin == "fresh_v39_initialization" and migrations:
        errors.append("fresh_v39_frontier_must_not_have_migration_records")
    if origin == "pre_v39_migration" and len(migrations) != 1:
        errors.append("pre_v39_migration_origin_requires_exactly_one_migration_record")
    if len(migrations) > 1:
        errors.append("duplicate_or_conflicting_frontier_migration_records")
    commitment = anchor.get("migration_commitment")
    if origin == "pre_v39_migration":
        _validate_frontier_migration_commitment(commitment, errors)
    elif commitment is not None:
        errors.append("fresh_v39_frontier_must_not_have_migration_commitment")
    for index, record in enumerate(migrations, start=1):
        label = f"frontier_migration_{index}"
        if record.get("schema_version") != AUDIT_REPLICATE_FRONTIER_MIGRATION_SCHEMA_VERSION:
            errors.append(f"{label}_bad_schema_version")
        if record.get("paper_id") != BGS_PAPER_ID:
            errors.append(f"{label}_paper_id_must_be_BGS")
        if record.get("migration_id") != f"frontier_migration_v39_{index:04d}":
            errors.append(f"{label}_bad_migration_id")
        if record.get("source_frontier_version") != "pre_v39_v38_known_seed":
            errors.append(f"{label}_bad_source_frontier_version")
        if record.get("target_frontier_version") != "v39_evidence_bound_transitions":
            errors.append(f"{label}_bad_target_frontier_version")
        if record.get("node_id") != V39_FRONTIER_NODE_ID:
            errors.append(f"{label}_bad_node_id")
        prior_status = record.get("prior_claimed_status")
        if prior_status not in {"open", "closed"}:
            errors.append(f"{label}_bad_prior_claimed_status:{prior_status}")
        expected_effective = "legacy_unverified_closed" if prior_status == "closed" else prior_status
        if record.get("effective_status_after_migration") != expected_effective:
            errors.append(f"{label}_effective_status_mismatch")
        if prior_status in {"open", "closed"}:
            expected_pre_hash = hashlib.sha256(
                _jsonl_bytes([_known_v38_seed_frontier_node(status=str(prior_status))])
            ).hexdigest()
            if record.get("pre_definition_ledger_sha256") != expected_pre_hash:
                errors.append(f"{label}_pre_definition_ledger_hash_mismatch")
        for field in (
            "pre_definition_ledger_sha256",
            "post_definition_ledger_sha256",
            "post_definition_anchor_sha256",
            "post_transition_ledger_sha256",
            "historical_stop_check_prefix_sha256",
            "historical_scheduler_progress_prefix_sha256",
            "historical_scheduler_heartbeat_prefix_sha256",
            "migration_commitment_sha256",
            "post_state_machine_sha256",
        ):
            if not _is_sha256(record.get(field)):
                errors.append(f"{label}_{field}_must_be_sha256")
        for field in (
            "historical_stop_check_prefix_row_count",
            "historical_stop_check_prefix_size_bytes",
            "historical_scheduler_progress_prefix_row_count",
            "historical_scheduler_progress_prefix_size_bytes",
            "historical_scheduler_heartbeat_prefix_row_count",
            "historical_scheduler_heartbeat_prefix_size_bytes",
        ):
            value = record.get(field)
            if not isinstance(value, int) or isinstance(value, bool) or value < 0:
                errors.append(f"{label}_{field}_must_be_nonnegative_int")
        if definitions and record.get("post_definition_ledger_sha256") != hashlib.sha256(
            _jsonl_bytes(definitions)
        ).hexdigest():
            errors.append(f"{label}_post_definition_ledger_hash_mismatch")
        if record.get("post_definition_anchor_sha256") != anchor.get("anchor_sha256"):
            errors.append(f"{label}_post_definition_anchor_hash_mismatch")
        if record.get("post_transition_ledger_sha256") != hashlib.sha256(b"").hexdigest():
            errors.append(f"{label}_post_transition_ledger_hash_mismatch")
        if isinstance(commitment, dict):
            commitment_fields = (
                "source_frontier_version",
                "target_frontier_version",
                "prior_claimed_status",
                "pre_definition_ledger_sha256",
                "historical_stop_check_prefix_row_count",
                "historical_stop_check_prefix_size_bytes",
                "historical_stop_check_prefix_sha256",
                "historical_scheduler_progress_prefix_row_count",
                "historical_scheduler_progress_prefix_size_bytes",
                "historical_scheduler_progress_prefix_sha256",
                "historical_scheduler_heartbeat_prefix_row_count",
                "historical_scheduler_heartbeat_prefix_size_bytes",
                "historical_scheduler_heartbeat_prefix_sha256",
            )
            if any(record.get(field) != commitment.get(field) for field in commitment_fields):
                errors.append(f"{label}_migration_commitment_mismatch")
            if record.get("migration_commitment_sha256") != _canonical_sha256(commitment):
                errors.append(f"{label}_migration_commitment_hash_mismatch")
        if record.get("post_state_machine_sha256") != hashlib.sha256(
            _json_bytes(_state_machine_payload())
        ).hexdigest():
            errors.append(f"{label}_post_state_machine_hash_mismatch")
        if record.get("invented_closure_evidence") is not False:
            errors.append(f"{label}_invented_closure_evidence_must_be_false")
        if record.get("migration_boundary") != "typed_gate_and_integrity_metadata_only_no_legacy_closure_promoted":
            errors.append(f"{label}_bad_migration_boundary")
        if record.get("artifact_mode") != "local_frontier_schema_migration_not_evidence_of_closure":
            errors.append(f"{label}_bad_artifact_mode")
        _validate_nonclaims(record.get("nonclaim_boundary"), f"{label}.nonclaim_boundary", errors)



def _validate_frontier_migration_commitment(commitment: Any, errors: list[str]) -> None:
    from aipostdoc.audit.legacy.storage import _is_sha256
    if not isinstance(commitment, dict):
        errors.append("frontier_anchor_migration_commitment_must_be_object")
        return
    if commitment.get("schema_version") != AUDIT_REPLICATE_FRONTIER_MIGRATION_COMMITMENT_SCHEMA_VERSION:
        errors.append("frontier_anchor_migration_commitment_bad_schema_version")
    if commitment.get("source_frontier_version") != "pre_v39_v38_known_seed":
        errors.append("frontier_anchor_migration_commitment_bad_source_version")
    if commitment.get("target_frontier_version") != "v39_evidence_bound_transitions":
        errors.append("frontier_anchor_migration_commitment_bad_target_version")
    if commitment.get("prior_claimed_status") not in {"open", "closed"}:
        errors.append("frontier_anchor_migration_commitment_bad_prior_status")
    for field in (
        "pre_definition_ledger_sha256",
        "historical_stop_check_prefix_sha256",
        "historical_scheduler_progress_prefix_sha256",
        "historical_scheduler_heartbeat_prefix_sha256",
    ):
        if not _is_sha256(commitment.get(field)):
            errors.append(f"frontier_anchor_migration_commitment_{field}_must_be_sha256")
    for field in (
        "historical_stop_check_prefix_row_count",
        "historical_stop_check_prefix_size_bytes",
        "historical_scheduler_progress_prefix_row_count",
        "historical_scheduler_progress_prefix_size_bytes",
        "historical_scheduler_heartbeat_prefix_row_count",
        "historical_scheduler_heartbeat_prefix_size_bytes",
    ):
        value = commitment.get(field)
        if not isinstance(value, int) or isinstance(value, bool) or value < 0:
            errors.append(f"frontier_anchor_migration_commitment_{field}_must_be_nonnegative_int")



def _historical_v38_prefix_counts(
    anchor: dict[str, Any],
    migrations: list[dict[str, Any]],
) -> tuple[int, int, int]:
    if anchor.get("origin") != "pre_v39_migration" or len(migrations) != 1:
        return 0, 0, 0
    commitment = anchor.get("migration_commitment")
    if not isinstance(commitment, dict):
        return 0, 0, 0
    stop_count = commitment.get("historical_stop_check_prefix_row_count")
    scheduler_count = commitment.get("historical_scheduler_progress_prefix_row_count")
    heartbeat_count = commitment.get("historical_scheduler_heartbeat_prefix_row_count")
    return (
        stop_count if isinstance(stop_count, int) and not isinstance(stop_count, bool) and stop_count >= 0 else 0,
        scheduler_count
        if isinstance(scheduler_count, int) and not isinstance(scheduler_count, bool) and scheduler_count >= 0
        else 0,
        heartbeat_count
        if isinstance(heartbeat_count, int)
        and not isinstance(heartbeat_count, bool)
        and heartbeat_count >= 0
        else 0,
    )



def _validate_historical_v38_ledger_prefixes(
    run_dir: Path,
    anchor: dict[str, Any],
    migrations: list[dict[str, Any]],
    stop_checks: list[dict[str, Any]],
    scheduler_progress: list[dict[str, Any]],
    scheduler_heartbeats: list[dict[str, Any]],
    errors: list[str],
) -> None:
    if len(migrations) != 1:
        return
    commitment = anchor.get("migration_commitment")
    if not isinstance(commitment, dict):
        errors.append("frontier_anchor_migration_commitment_must_be_object")
        return
    _validate_bound_jsonl_prefix(
        run_dir / "stop_checks.jsonl",
        records=stop_checks,
        row_count=commitment.get("historical_stop_check_prefix_row_count"),
        size_bytes=commitment.get("historical_stop_check_prefix_size_bytes"),
        expected_sha256=commitment.get("historical_stop_check_prefix_sha256"),
        label="historical_stop_check_prefix",
        errors=errors,
    )
    _validate_bound_jsonl_prefix(
        run_dir / "scheduler_heartbeat.jsonl",
        records=scheduler_heartbeats,
        row_count=commitment.get("historical_scheduler_heartbeat_prefix_row_count"),
        size_bytes=commitment.get("historical_scheduler_heartbeat_prefix_size_bytes"),
        expected_sha256=commitment.get("historical_scheduler_heartbeat_prefix_sha256"),
        label="historical_scheduler_heartbeat_prefix",
        errors=errors,
    )
    _validate_bound_jsonl_prefix(
        run_dir / "scheduler_progress_ledger.jsonl",
        records=scheduler_progress,
        row_count=commitment.get("historical_scheduler_progress_prefix_row_count"),
        size_bytes=commitment.get("historical_scheduler_progress_prefix_size_bytes"),
        expected_sha256=commitment.get("historical_scheduler_progress_prefix_sha256"),
        label="historical_scheduler_progress_prefix",
        errors=errors,
    )



def _validate_bound_jsonl_prefix(
    path: Path,
    *,
    records: list[dict[str, Any]],
    row_count: Any,
    size_bytes: Any,
    expected_sha256: Any,
    label: str,
    errors: list[str],
) -> None:
    from aipostdoc.audit.legacy.storage import _is_sha256, _parse_jsonl_bytes
    if (
        not isinstance(row_count, int)
        or isinstance(row_count, bool)
        or row_count < 0
        or not isinstance(size_bytes, int)
        or isinstance(size_bytes, bool)
        or size_bytes < 0
        or not _is_sha256(expected_sha256)
    ):
        return
    try:
        data = path.read_bytes()
    except OSError as exc:
        errors.append(f"{label}_unreadable:{exc}")
        return
    if size_bytes > len(data):
        errors.append(f"{label}_size_exceeds_ledger")
        return
    prefix = data[:size_bytes]
    if hashlib.sha256(prefix).hexdigest() != expected_sha256:
        errors.append(f"{label}_sha256_mismatch")
    prefix_errors: list[str] = []
    prefix_rows = _parse_jsonl_bytes(prefix, path.name, prefix_errors)
    errors.extend(f"{label}_{error}" for error in prefix_errors)
    if len(prefix_rows) != row_count:
        errors.append(f"{label}_row_count_mismatch")
    if prefix_rows != records[:row_count]:
        errors.append(f"{label}_parsed_rows_mismatch")
    if size_bytes and not prefix.endswith(b"\n"):
        errors.append(f"{label}_must_end_at_jsonl_row_boundary")
    if len(records) < row_count:
        errors.append(f"{label}_ledger_shorter_than_bound_prefix")



def _validate_frontier_transition_rows(
    records: list[dict[str, Any]],
    errors: list[str],
    *,
    expected_paper_id: str = BGS_PAPER_ID,
    required_nonclaims: tuple[str, ...] | list[str] = BGS_REQUIRED_NONCLAIMS,
) -> None:
    seen_ids: set[str] = set()
    seen_nodes: set[str] = set()
    for index, record in enumerate(records, start=1):
        _validate_frontier_transition_row(
            record,
            index,
            errors,
            expected_paper_id=expected_paper_id,
            required_nonclaims=required_nonclaims,
        )
        transition_id = record.get("transition_id")
        node_id = record.get("node_id")
        if isinstance(transition_id, str):
            if transition_id in seen_ids:
                errors.append(f"duplicate_frontier_transition_id:{transition_id}")
            seen_ids.add(transition_id)
        if isinstance(node_id, str):
            if node_id in seen_nodes:
                errors.append(f"conflicting_duplicate_frontier_transition_for_node:{node_id}")
            seen_nodes.add(node_id)



def _validate_frontier_transition_row(
    record: dict[str, Any],
    index: int,
    errors: list[str],
    *,
    expected_paper_id: str = BGS_PAPER_ID,
    required_nonclaims: tuple[str, ...] | list[str] = BGS_REQUIRED_NONCLAIMS,
) -> None:
    from aipostdoc.audit.legacy.scheduler_validation import _validate_scheduler_operation_id
    from aipostdoc.audit.legacy.storage import _is_sha256
    from aipostdoc.audit.legacy.validation import _validate_required_nonclaims
    label = f"frontier_transition_{index}"
    if not isinstance(record, dict):
        errors.append(f"{label}_row_must_be_object")
        return
    if record.get("schema_version") != AUDIT_REPLICATE_FRONTIER_TRANSITION_SCHEMA_VERSION:
        errors.append(f"{label}_bad_schema_version")
    if record.get("paper_id") != expected_paper_id:
        errors.append(f"{label}_paper_id_mismatch")
    expected_fields = {
        "schema_version",
        "paper_id",
        "transition_id",
        "transition_index",
        "transition_type",
        "node_id",
        "close_gate_id",
        "node_definition_sha256",
        "close_gate_sha256",
        "definition_anchor_sha256",
        "manifest_path",
        "manifest_sha256",
        "manifest_size_bytes",
        "artifact_results",
        "prior_effective_status",
        "resulting_effective_status",
        "acceptance_reason",
        "artifact_mode",
        "nonclaim_boundary",
    }
    if "scheduler_operation_id" in record:
        expected_fields.add("scheduler_operation_id")
    if set(record) != expected_fields:
        errors.append(f"{label}_field_set_mismatch")
    _validate_scheduler_operation_id(
        record,
        label,
        errors,
        required=False,
        expected_id=None,
    )
    if record.get("transition_id") != f"frontier_transition_{index:04d}":
        errors.append(f"{label}_out_of_order_or_bad_transition_id")
    if record.get("transition_index") != index:
        errors.append(f"{label}_out_of_order_transition_index")
    if record.get("transition_type") != "close_with_validated_evidence":
        errors.append(f"{label}_bad_transition_type")
    for field in (
        "node_id",
        "close_gate_id",
        "manifest_path",
        "prior_effective_status",
        "resulting_effective_status",
        "acceptance_reason",
    ):
        if not isinstance(record.get(field), str) or not record.get(field):
            errors.append(f"{label}_{field}_must_be_nonempty_string")
    for field in (
        "node_definition_sha256",
        "close_gate_sha256",
        "definition_anchor_sha256",
        "manifest_sha256",
    ):
        if not _is_sha256(record.get(field)):
            errors.append(f"{label}_{field}_must_be_sha256")
    if not isinstance(record.get("manifest_size_bytes"), int) or isinstance(
        record.get("manifest_size_bytes"), bool
    ) or record.get("manifest_size_bytes", 0) <= 0:
        errors.append(f"{label}_manifest_size_bytes_must_be_positive_int")
    if not isinstance(record.get("artifact_results"), list) or not record.get("artifact_results"):
        errors.append(f"{label}_artifact_results_must_be_nonempty_list")
    if record.get("resulting_effective_status") != "closed":
        errors.append(f"{label}_resulting_effective_status_must_be_closed")
    if record.get("acceptance_reason") != "all_node_bound_close_evidence_validated_by_controller":
        errors.append(f"{label}_bad_acceptance_reason")
    if record.get("artifact_mode") != "append_only_evidence_bound_frontier_transition":
        errors.append(f"{label}_bad_artifact_mode")
    _validate_required_nonclaims(
        record.get("nonclaim_boundary"),
        required_nonclaims,
        f"{label}.nonclaim_boundary",
        errors,
    )



def _replay_frontier_transitions(
    run_dir: Path,
    definitions: list[dict[str, Any]],
    anchor: dict[str, Any],
    transitions: list[dict[str, Any]],
    records: list[dict[str, Any]],
    errors: list[str],
    *,
    identity: ResolvedRunIdentity | None = None,
) -> None:
    from aipostdoc.audit.legacy.scheduler import _frontier_node_by_id
    from aipostdoc.audit.legacy.storage import _canonical_sha256
    static_errors: list[str] = []
    _validate_frontier_transition_rows(
        transitions,
        static_errors,
        expected_paper_id=identity.paper_id if identity is not None else BGS_PAPER_ID,
        required_nonclaims=_required_nonclaims_for_identity(identity),
    )
    errors.extend(static_errors)
    seen_nodes: set[str] = set()
    for index, transition in enumerate(transitions, start=1):
        row_errors: list[str] = []
        node_id = transition.get("node_id")
        definition = _frontier_node_by_id(definitions, str(node_id))
        effective = _frontier_node_by_id(records, str(node_id))
        if definition is None or effective is None:
            row_errors.append(f"frontier_transition_{index}_unknown_node:{node_id}")
        elif definition.get("node_type") != "safe_local":
            row_errors.append(f"frontier_transition_{index}_node_not_safe_local:{node_id}")
        elif node_id in seen_nodes:
            row_errors.append(f"conflicting_duplicate_frontier_transition_for_node:{node_id}")
        else:
            gate = definition.get("close_gate")
            if transition.get("close_gate_id") != gate.get("gate_id"):
                row_errors.append(f"frontier_transition_{index}_close_gate_id_mismatch")
            if transition.get("node_definition_sha256") != _canonical_sha256(definition):
                row_errors.append(f"frontier_transition_{index}_node_definition_hash_mismatch")
            if transition.get("close_gate_sha256") != _canonical_sha256(gate):
                row_errors.append(f"frontier_transition_{index}_close_gate_hash_mismatch")
            if transition.get("definition_anchor_sha256") != anchor.get("anchor_sha256"):
                row_errors.append(f"frontier_transition_{index}_definition_anchor_hash_mismatch")
            if transition.get("prior_effective_status") != effective.get("status"):
                row_errors.append(f"frontier_transition_{index}_prior_effective_status_mismatch")
            evidence = _validate_frontier_close_manifest(
                run_dir,
                manifest_relative_path=str(transition.get("manifest_path") or ""),
                node=definition,
            )
            row_errors.extend(evidence["errors"])
            if transition.get("manifest_sha256") != evidence.get("manifest_sha256"):
                row_errors.append(f"frontier_transition_{index}_manifest_hash_mismatch")
            if transition.get("manifest_size_bytes") != evidence.get("manifest_size_bytes"):
                row_errors.append(f"frontier_transition_{index}_manifest_size_mismatch")
            if transition.get("artifact_results") != evidence.get("artifact_results"):
                row_errors.append(f"frontier_transition_{index}_artifact_results_mismatch")
        if not row_errors and effective is not None:
            effective["status"] = "closed"
            effective["stop_effect"] = "counts_as_closed"
            effective["effective_transition_id"] = transition["transition_id"]
            seen_nodes.add(str(node_id))
        errors.extend(row_errors)



def _validate_frontier_close_manifest(
    run_dir: Path,
    *,
    manifest_relative_path: str,
    node: dict[str, Any],
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _dedupe_errors, _is_sha256
    from aipostdoc.audit.legacy.validation import _validate_required_nonclaims
    errors: list[str] = []
    manifest_path = _resolve_run_relative_file(
        run_dir,
        manifest_relative_path,
        label="frontier_close_manifest",
        errors=errors,
    )
    if manifest_path is None:
        return {
            "accepted": False,
            "errors": _dedupe_errors(errors),
            "manifest_path": manifest_relative_path,
            "artifact_results": [],
        }
    manifest_bytes = manifest_path.read_bytes()
    manifest_sha256 = hashlib.sha256(manifest_bytes).hexdigest()
    manifest_size_bytes = len(manifest_bytes)
    try:
        manifest = json.loads(manifest_bytes.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        errors.append(f"frontier_close_manifest_invalid_json:{exc}")
        manifest = {}
    if not isinstance(manifest, dict):
        errors.append("frontier_close_manifest_must_be_json_object")
        manifest = {}

    gate = node.get("close_gate") if isinstance(node.get("close_gate"), dict) else {}
    exact_manifest_fields = {
        "schema_version",
        "manifest_id",
        "node_id",
        "close_gate_id",
        "artifacts",
        "nonclaim_boundary",
    }
    if set(manifest) != exact_manifest_fields:
        errors.append("frontier_close_manifest_fields_mismatch")
    if manifest.get("schema_version") != AUDIT_REPLICATE_FRONTIER_CLOSE_MANIFEST_SCHEMA_VERSION:
        errors.append("frontier_close_manifest_bad_schema_version")
    if not isinstance(manifest.get("manifest_id"), str) or not manifest.get("manifest_id"):
        errors.append("frontier_close_manifest_id_must_be_nonempty_string")
    if manifest.get("node_id") != node.get("node_id"):
        errors.append("frontier_close_manifest_node_id_mismatch")
    if manifest.get("close_gate_id") != gate.get("gate_id"):
        errors.append("frontier_close_manifest_close_gate_id_mismatch")
    node_nonclaims = node.get("nonclaim_boundary")
    required_nonclaims = (
        node_nonclaims
        if isinstance(node_nonclaims, list)
        else list(BGS_REQUIRED_NONCLAIMS)
    )
    _validate_required_nonclaims(
        manifest.get("nonclaim_boundary"),
        required_nonclaims,
        "frontier_close_manifest.nonclaim_boundary",
        errors,
    )

    artifacts = manifest.get("artifacts")
    if not isinstance(artifacts, list):
        errors.append("frontier_close_manifest_artifacts_must_be_list")
        artifacts = []
    required_artifacts = gate.get("required_artifacts") if isinstance(gate.get("required_artifacts"), list) else []
    if len(artifacts) != len(required_artifacts):
        errors.append("frontier_close_manifest_artifact_count_mismatch")
    artifact_results: list[dict[str, Any]] = []
    for index, required in enumerate(required_artifacts, start=1):
        artifact = artifacts[index - 1] if index <= len(artifacts) and isinstance(artifacts[index - 1], dict) else {}
        label = f"frontier_close_artifact_{index}"
        if set(artifact) != {
            "role",
            "path",
            "expected_size_bytes",
            "expected_sha256",
            "validators",
        }:
            errors.append(f"{label}_fields_mismatch")
        if artifact.get("role") != required.get("role"):
            errors.append(f"{label}_role_mismatch")
        if artifact.get("path") != required.get("path"):
            errors.append(f"{label}_path_mismatch")
        if artifact.get("validators") != required.get("validators"):
            errors.append(f"{label}_validators_mismatch")
        expected_size = artifact.get("expected_size_bytes")
        if not isinstance(expected_size, int) or isinstance(expected_size, bool) or expected_size <= 0:
            errors.append(f"{label}_expected_size_bytes_must_be_positive_int")
        expected_sha256 = artifact.get("expected_sha256")
        if not _is_sha256(expected_sha256):
            errors.append(f"{label}_expected_sha256_must_be_sha256")
        artifact_path = _resolve_run_relative_file(
            run_dir,
            str(artifact.get("path") or ""),
            label=label,
            errors=errors,
        )
        if artifact_path is None:
            continue
        artifact_bytes = artifact_path.read_bytes()
        actual_size = len(artifact_bytes)
        actual_sha256 = hashlib.sha256(artifact_bytes).hexdigest()
        if expected_size != actual_size:
            errors.append(f"{label}_size_mismatch")
        if expected_sha256 != actual_sha256:
            errors.append(f"{label}_sha256_mismatch")
        validator_results = _run_frontier_artifact_validators(
            artifact_bytes,
            required.get("validators"),
            label=label,
        )
        for result in validator_results:
            errors.extend(result["errors"])
        artifact_results.append(
            {
                "role": artifact.get("role"),
                "path": artifact.get("path"),
                "size_bytes": actual_size,
                "sha256": actual_sha256,
                "validator_results": validator_results,
            }
        )
    return {
        "accepted": not errors,
        "errors": _dedupe_errors(errors),
        "manifest": manifest,
        "manifest_path": manifest_relative_path,
        "manifest_sha256": manifest_sha256,
        "manifest_size_bytes": manifest_size_bytes,
        "artifact_results": artifact_results,
    }



def _resolve_run_relative_file(
    run_dir: Path,
    relative_path: str,
    *,
    label: str,
    errors: list[str],
) -> Path | None:
    if not isinstance(relative_path, str) or not relative_path:
        errors.append(f"{label}_path_must_be_nonempty_string")
        return None
    path = Path(relative_path)
    if path.is_absolute():
        errors.append(f"{label}_absolute_path_forbidden")
        return None
    if "\\" in relative_path or any(part == ".." for part in path.parts):
        errors.append(f"{label}_path_traversal_forbidden")
        return None
    run_root = run_dir.resolve()
    candidate = run_dir / path
    resolved = candidate.resolve(strict=False)
    try:
        resolved.relative_to(run_root)
    except ValueError:
        errors.append(f"{label}_resolved_path_escapes_run")
        return None
    if not candidate.exists():
        errors.append(f"{label}_missing_file")
        return None
    if not candidate.is_file():
        errors.append(f"{label}_must_be_file")
        return None
    if candidate.stat().st_size <= 0:
        errors.append(f"{label}_file_must_be_nonempty")
        return None
    return candidate



def _run_frontier_artifact_validators(
    artifact_bytes: bytes,
    validators: Any,
    *,
    label: str,
) -> list[dict[str, Any]]:
    if not isinstance(validators, list):
        return [
            {
                "validator_id": "invalid_validator_list",
                "inputs": {},
                "accepted": False,
                "errors": [f"{label}_validators_must_be_list"],
            }
        ]
    results = []
    for index, validator in enumerate(validators, start=1):
        validator_errors: list[str] = []
        if not isinstance(validator, dict):
            results.append(
                {
                    "validator_id": "invalid_validator_record",
                    "inputs": {},
                    "accepted": False,
                    "errors": [f"{label}_validator_{index}_must_be_object"],
                }
            )
            continue
        validator_id = validator.get("validator_id")
        inputs = validator.get("inputs")
        if not isinstance(inputs, dict):
            validator_errors.append(f"{label}_validator_{index}_inputs_must_be_object")
            inputs = {}
        parsed: Any = None
        if validator_id == "nonempty_file":
            if inputs:
                validator_errors.append(f"{label}_validator_{index}_unsupported_inputs")
            if not artifact_bytes:
                validator_errors.append(f"{label}_validator_{index}_empty_file")
        elif validator_id in {
            "json_object_required_fields",
            "json_fields_equal",
            "json_object_exact_fields",
        }:
            try:
                parsed = json.loads(artifact_bytes.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError) as exc:
                validator_errors.append(f"{label}_validator_{index}_invalid_json:{exc}")
                parsed = {}
            if not isinstance(parsed, dict):
                validator_errors.append(f"{label}_validator_{index}_json_must_be_object")
                parsed = {}
            if validator_id == "json_object_required_fields":
                if set(inputs) != {"required_fields"} or not isinstance(inputs.get("required_fields"), list):
                    validator_errors.append(f"{label}_validator_{index}_unsupported_inputs")
                else:
                    for field in inputs["required_fields"]:
                        if not isinstance(field, str) or field not in parsed:
                            validator_errors.append(f"{label}_validator_{index}_missing_json_field:{field}")
            elif validator_id == "json_fields_equal":
                if set(inputs) != {"expected_fields"} or not isinstance(inputs.get("expected_fields"), dict):
                    validator_errors.append(f"{label}_validator_{index}_unsupported_inputs")
                else:
                    for field, expected in inputs["expected_fields"].items():
                        if parsed.get(field) != expected:
                            validator_errors.append(f"{label}_validator_{index}_json_field_mismatch:{field}")
            else:
                if set(inputs) != {"expected_fields"} or not isinstance(inputs.get("expected_fields"), dict):
                    validator_errors.append(f"{label}_validator_{index}_unsupported_inputs")
                elif parsed != inputs["expected_fields"]:
                    validator_errors.append(
                        f"{label}_validator_{index}_json_object_exact_fields_mismatch"
                    )
        else:
            validator_errors.append(f"{label}_unknown_validator:{validator_id}")
        results.append(
            {
                "validator_id": validator_id,
                "inputs": inputs,
                "accepted": not validator_errors,
                "errors": validator_errors,
            }
        )
    return results



def _frontier_transition_payload(
    *,
    transition_index: int,
    node: dict[str, Any],
    anchor: dict[str, Any],
    evidence: dict[str, Any],
    prior_effective_status: str,
    scheduler_operation_id: str | None = None,
    identity: ResolvedRunIdentity | None = None,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _canonical_sha256
    gate = node["close_gate"]
    payload = {
        "schema_version": AUDIT_REPLICATE_FRONTIER_TRANSITION_SCHEMA_VERSION,
        "paper_id": identity.paper_id if identity is not None else BGS_PAPER_ID,
        "transition_id": f"frontier_transition_{transition_index:04d}",
        "transition_index": transition_index,
        "transition_type": "close_with_validated_evidence",
        "node_id": node["node_id"],
        "close_gate_id": gate["gate_id"],
        "node_definition_sha256": _canonical_sha256(node),
        "close_gate_sha256": _canonical_sha256(gate),
        "definition_anchor_sha256": anchor["anchor_sha256"],
        "manifest_path": evidence["manifest_path"],
        "manifest_sha256": evidence["manifest_sha256"],
        "manifest_size_bytes": evidence["manifest_size_bytes"],
        "artifact_results": evidence["artifact_results"],
        "prior_effective_status": prior_effective_status,
        "resulting_effective_status": "closed",
        "acceptance_reason": "all_node_bound_close_evidence_validated_by_controller",
        "artifact_mode": "append_only_evidence_bound_frontier_transition",
        "nonclaim_boundary": _required_nonclaims_for_identity(identity),
    }
    if scheduler_operation_id is not None:
        payload["scheduler_operation_id"] = scheduler_operation_id
    return payload



def _frontier_close_result(
    run_dir: Path,
    *,
    node_id: str,
    evidence_manifest: str,
    errors: list[str],
    transition: dict[str, Any] | None = None,
    validation: dict[str, Any] | None = None,
    accepted: bool = False,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _dedupe_errors
    identity, _identity_errors = _resolve_authority_identity(run_dir)
    return {
        "schema_version": AUDIT_REPLICATE_FRONTIER_CLOSE_RESULT_SCHEMA_VERSION,
        "operation": "close_audit_replicate_frontier_node",
        "artifact": str(run_dir),
        "profile_id": identity.profile.profile_id if identity is not None else None,
        "paper_id": identity.paper_id if identity is not None else None,
        "status": "accepted" if accepted else "blocked",
        "accepted": accepted,
        "node_id": node_id,
        "evidence_manifest": evidence_manifest,
        "transition_path": str(run_dir / "frontier_transition_ledger.jsonl"),
        "transition": transition,
        "validation": validation,
        "errors": _dedupe_errors(errors),
        "nonclaim_boundary": _required_nonclaims_for_identity(identity),
    }



def _frontier_stop_cross_check_errors(
    *,
    declared_safe_frontier_status: str,
    ledger_safe_frontier_status: str,
    declared_senior_pi_boundary_status: str,
    ledger_senior_pi_boundary_status: str,
) -> list[str]:
    errors: list[str] = []
    if declared_safe_frontier_status != ledger_safe_frontier_status:
        errors.append("declared_safe_frontier_status_contradicts_frontier_ledger")
    if declared_senior_pi_boundary_status != ledger_senior_pi_boundary_status:
        errors.append("declared_senior_PI_boundary_status_contradicts_frontier_ledger")
    return errors



def _objective_delta_failures(
    *,
    changed_body_sections: list[str],
    changed_sidecar_artifacts: list[str],
    metadata_only_change: bool,
    named_reader_gap: str,
    body_change_summary: str,
    validator_or_test_surface: str,
    regression_fixture: str,
    not_padding_rationale: str,
    rendered_readback_status: str,
) -> list[str]:
    failures: list[str] = []
    if metadata_only_change:
        failures.append("metadata_only_change")
    if not changed_body_sections:
        if changed_sidecar_artifacts:
            failures.append("sidecar_only_change")
        else:
            failures.append("no_body_sections_changed")
    if not named_reader_gap:
        failures.append("missing_named_reader_gap")
    if not body_change_summary:
        failures.append("missing_body_change_summary")
    elif _looks_like_design_slogan(body_change_summary):
        failures.append("design_slogan_without_mechanism")
    if not validator_or_test_surface:
        failures.append("missing_validator_or_test_surface")
    if not regression_fixture:
        failures.append("missing_regression_fixture")
    if not not_padding_rationale:
        failures.append("missing_not_padding_rationale")
    elif _looks_like_padding_rationale(not_padding_rationale):
        failures.append("padding_or_artifact_count_rationale")
    if rendered_readback_status not in {
        "rendered_readback_passed",
        "rendered_readback_passed_with_limits",
        "rendered_readback_pending_but_body_delta_inspected",
    }:
        failures.append("rendered_readback_not_passed_or_pending_with_inspection")
    return failures



def _looks_like_design_slogan(text: str) -> bool:
    lowered = text.lower()
    slogan_phrases = (
        "add a validator",
        "use a validator",
        "make it robust",
        "improve governance",
        "ensure quality",
        "be more autonomous",
    )
    mechanism_tokens = (
        "json",
        "field",
        "state",
        "verdict",
        "fixture",
        "test",
        "algorithm",
        "input",
        "output",
        "pseudocode",
    )
    return any(phrase in lowered for phrase in slogan_phrases) and not any(
        token in lowered for token in mechanism_tokens
    )



def _looks_like_padding_rationale(text: str) -> bool:
    lowered = text.lower()
    padding_phrases = (
        "more pages",
        "more files",
        "page count",
        "word count",
        "artifact count",
        "compiled pdf",
        "build passed",
    )
    substance_tokens = (
        "reader",
        "gap",
        "failure",
        "derivation",
        "mechanism",
        "case",
        "counterfactual",
        "validator",
        "fixture",
    )
    return any(phrase in lowered for phrase in padding_phrases) and not any(
        token in lowered for token in substance_tokens
    )



def _valid_stop_condition(
    *,
    endpoint_status: str,
    safe_frontier_status: str,
    senior_pi_boundary_status: str,
    budget_frontier_status: str,
) -> str | None:
    if endpoint_status == "declared_endpoint_passed":
        return None
    if safe_frontier_status == "all_safe_source_backed_nodes_closed":
        return "all_safe_source_backed_nodes_closed"
    if senior_pi_boundary_status == "real_senior_PI_decision_boundary_appeared":
        return "real_senior_PI_decision_boundary_appeared"
    if budget_frontier_status == "declared_budget_frontier_reached_with_state_preserved":
        return "declared_budget_frontier_reached_with_state_preserved"
    return None



def _invalid_stop_conditions(
    *,
    endpoint_status: str,
    safe_frontier_status: str,
    senior_pi_boundary_status: str,
    budget_frontier_status: str,
    ledger_cross_check_errors: list[str] | None = None,
) -> list[str]:
    invalid_conditions: list[str] = []
    if ledger_cross_check_errors:
        invalid_conditions.extend(ledger_cross_check_errors)
    if endpoint_status == "declared_endpoint_passed":
        invalid_conditions.append("endpoint_passage_requires_validated_endpoint_evidence")
        return invalid_conditions
    if endpoint_status == "endpoint_open" and safe_frontier_status == "safe_frontier_open":
        invalid_conditions.append("local_artifact_completed_but_endpoint_open")
    if endpoint_status == "endpoint_open" and senior_pi_boundary_status == "no_senior_PI_boundary":
        invalid_conditions.append("plan_patched_but_execution_obligation_open")
    if (
        endpoint_status == "endpoint_open"
        and safe_frontier_status == "safe_frontier_open"
        and budget_frontier_status == "budget_frontier_not_reached"
    ):
        invalid_conditions.append("single_diagnostic_passed_but_safe_frontier_remains")
    if budget_frontier_status == "declared_budget_frontier_reached_without_state_preserved":
        invalid_conditions.append("budget_frontier_reached_without_state_preserved")
    return invalid_conditions



def _legacy_v38_valid_stop_condition(
    *,
    endpoint_status: str,
    safe_frontier_status: str,
    senior_pi_boundary_status: str,
    budget_frontier_status: str,
) -> str | None:
    if endpoint_status == "declared_endpoint_passed":
        return "declared_endpoint_passed"
    if safe_frontier_status == "all_safe_source_backed_nodes_closed":
        return "all_safe_source_backed_nodes_closed"
    if senior_pi_boundary_status == "real_senior_PI_decision_boundary_appeared":
        return "real_senior_PI_decision_boundary_appeared"
    if budget_frontier_status == "declared_budget_frontier_reached_with_state_preserved":
        return "declared_budget_frontier_reached_with_state_preserved"
    return None



def _legacy_v38_invalid_stop_conditions(
    *,
    endpoint_status: str,
    safe_frontier_status: str,
    senior_pi_boundary_status: str,
    budget_frontier_status: str,
    ledger_cross_check_errors: list[str] | None = None,
) -> list[str]:
    invalid_conditions: list[str] = []
    if ledger_cross_check_errors:
        invalid_conditions.extend(ledger_cross_check_errors)
    if endpoint_status == "endpoint_open" and safe_frontier_status == "safe_frontier_open":
        invalid_conditions.append("local_artifact_completed_but_endpoint_open")
    if endpoint_status == "endpoint_open" and senior_pi_boundary_status == "no_senior_PI_boundary":
        invalid_conditions.append("plan_patched_but_execution_obligation_open")
    if (
        endpoint_status == "endpoint_open"
        and safe_frontier_status == "safe_frontier_open"
        and budget_frontier_status == "budget_frontier_not_reached"
    ):
        invalid_conditions.append("single_diagnostic_passed_but_safe_frontier_remains")
    if budget_frontier_status == "declared_budget_frontier_reached_without_state_preserved":
        invalid_conditions.append("budget_frontier_reached_without_state_preserved")
    return invalid_conditions



__all__ = (
    "_frontier_node_records",
    "_frontier_node_payload",
    "_v39_seed_close_gate",
    "_required_nonclaims_for_identity",
    "_reviewed_frontier_definitions",
    "_resolve_authority_identity",
    "_frontier_definition_anchor_payload",
    "_known_v38_seed_frontier_node",
    "_matches_known_v38_frontier_node",
    "_validate_legacy_frontier_nodes",
    "_validate_frontier_authority",
    "_effective_frontier_projection",
    "_frontier_projection_from_payloads",
    "_conservative_invalid_frontier_records",
    "_expected_v39_definitions",
    "_frontier_effective_base_record",
    "_validate_frontier_migrations",
    "_validate_frontier_migration_commitment",
    "_historical_v38_prefix_counts",
    "_validate_historical_v38_ledger_prefixes",
    "_validate_bound_jsonl_prefix",
    "_validate_frontier_transition_rows",
    "_validate_frontier_transition_row",
    "_replay_frontier_transitions",
    "_validate_frontier_close_manifest",
    "_resolve_run_relative_file",
    "_run_frontier_artifact_validators",
    "_frontier_transition_payload",
    "_frontier_close_result",
    "_frontier_stop_cross_check_errors",
    "_objective_delta_failures",
    "_looks_like_design_slogan",
    "_looks_like_padding_rationale",
    "_valid_stop_condition",
    "_invalid_stop_conditions",
    "_legacy_v38_valid_stop_condition",
    "_legacy_v38_invalid_stop_conditions",
)
