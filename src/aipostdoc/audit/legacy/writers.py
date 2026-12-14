from __future__ import annotations

from pathlib import Path
from typing import Any

from aipostdoc.audit_replicate_profiles import BGS_PROFILE_ID

from aipostdoc.audit.legacy.constants import (
    AUDIT_REPLICATE_ACTION_CHECK_SCHEMA_VERSION,
    AUDIT_REPLICATE_CANDIDATE_FAMILY_REGISTRY_SCHEMA_VERSION,
    AUDIT_REPLICATE_FOUNDATION_CONTRACT_SCHEMA_VERSION,
    AUDIT_REPLICATE_FOUNDATION_WORKBENCH_SCHEMA_VERSION,
    AUDIT_REPLICATE_HYPOTHESIS_NODE_SCHEMA_VERSION,
    AUDIT_REPLICATE_IMPLEMENTATION_MANUAL_SCHEMA_VERSION,
    AUDIT_REPLICATE_NO_RUN_CERTIFICATE_SCHEMA_VERSION,
    AUDIT_REPLICATE_OBJECTIVE_DELTA_SCHEMA_VERSION,
    AUDIT_REPLICATE_PHASE_TEMPLATES_SCHEMA_VERSION,
    AUDIT_REPLICATE_PILOT_SCREENING_SCHEMA_VERSION,
    AUDIT_REPLICATE_PROTECTED_ACTIONS_SCHEMA_VERSION,
    AUDIT_REPLICATE_REPLAY_ADAPTER_SCHEMA_VERSION,
    AUDIT_REPLICATE_REPORT_BLUEPRINT_SCHEMA_VERSION,
    AUDIT_REPLICATE_REPORT_READINESS_SCHEMA_VERSION,
    AUDIT_REPLICATE_RUNTIME_RUNG_SCHEMA_VERSION,
    AUDIT_REPLICATE_SAME_OBJECT_BRIDGE_SCHEMA_VERSION,
    AUDIT_REPLICATE_SOURCE_CORPUS_MANIFEST_SCHEMA_VERSION,
    AUDIT_REPLICATE_STATE_MACHINE_SCHEMA_VERSION,
    AUDIT_REPLICATE_TOOL_TRACEABILITY_SCHEMA_VERSION,
    BGS_PAPER_ID,
    BGS_REQUIRED_NONCLAIMS,
    FOUNDATION_WORKBENCH_FILES,
)


def _block_non_bgs_writer(
    run_dir: Path,
    status_payload: dict[str, Any],
    *,
    operation: str,
    schema_version: str,
) -> dict[str, Any] | None:
    profile_id = status_payload.get("profile_id")
    if (
        profile_id == BGS_PROFILE_ID
        and status_payload.get("profile_resolution_mode") != "legacy_phase1_bgs_read_only"
    ):
        return None
    if profile_id == BGS_PROFILE_ID:
        error = f"{operation}_forbids_legacy_read_only_profile"
    else:
        error = f"{operation}_requires_bgs_profile"
    return {
        "schema_version": schema_version,
        "operation": operation,
        "artifact": str(run_dir),
        "profile_id": profile_id,
        "paper_id": status_payload.get("paper_id"),
        "status": "blocked",
        "accepted": False,
        "errors": [error],
        "nonclaim_boundary": status_payload.get("nonclaim_boundary", []),
    }



def write_bgs_replay_adapter_map(run_dir: Path) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _frontier_mutation_lock
    try:
        with _frontier_mutation_lock(run_dir):
            return _write_bgs_replay_adapter_map_locked(run_dir)
    except OSError as exc:
        return _legacy_bgs_writer_lock_error(
            run_dir,
            operation="write_bgs_replay_adapter_map",
            schema_version=AUDIT_REPLICATE_REPLAY_ADAPTER_SCHEMA_VERSION,
            error=exc,
        )



def _write_bgs_replay_adapter_map_locked(run_dir: Path) -> dict[str, Any]:
    from aipostdoc.audit.legacy.scientific_artifacts import _bgs_replay_adapter_manifest
    from aipostdoc.audit.legacy.status import inspect_audit_replicate_status
    from aipostdoc.audit.legacy.storage import _read_json, _write_json
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    status_payload = inspect_audit_replicate_status(run_dir)
    if status_payload.get("profile_id") != BGS_PROFILE_ID:
        return {
            "schema_version": AUDIT_REPLICATE_REPLAY_ADAPTER_SCHEMA_VERSION,
            "operation": "write_bgs_replay_adapter_map",
            "artifact": str(run_dir),
            "profile_id": status_payload.get("profile_id"),
            "paper_id": status_payload.get("paper_id"),
            "status": "blocked",
            "accepted": False,
            "errors": ["bgs_replay_adapter_requires_bgs_profile"],
            "nonclaim_boundary": status_payload.get("nonclaim_boundary", []),
        }
    if status_payload.get("profile_resolution_mode") == "legacy_phase1_bgs_read_only":
        return {
            "schema_version": AUDIT_REPLICATE_REPLAY_ADAPTER_SCHEMA_VERSION,
            "operation": "write_bgs_replay_adapter_map",
            "artifact": str(run_dir),
            "profile_id": BGS_PROFILE_ID,
            "paper_id": status_payload.get("paper_id"),
            "status": "blocked",
            "accepted": False,
            "errors": ["bgs_replay_adapter_forbids_legacy_read_only_profile"],
            "nonclaim_boundary": status_payload.get("nonclaim_boundary", []),
        }
    if not status_payload["accepted"]:
        return {
            "schema_version": AUDIT_REPLICATE_REPLAY_ADAPTER_SCHEMA_VERSION,
            "operation": "write_bgs_replay_adapter_map",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": status_payload["errors"],
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }

    manifest = _bgs_replay_adapter_manifest()
    _write_json(run_dir / "bgs_replay_adapter_manifest.json", manifest)

    state_errors: list[str] = []
    state = _read_json(run_dir / "controller_state.json", state_errors)
    if state_errors:
        return {
            "schema_version": AUDIT_REPLICATE_REPLAY_ADAPTER_SCHEMA_VERSION,
            "operation": "write_bgs_replay_adapter_map",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": state_errors,
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }
    state["next_frontier"] = "phase25_phase_template_repair_loop_generalization"
    state["active_phase"] = "bgs_replay_adapter_mapping"
    _write_json(run_dir / "controller_state.json", state)

    validation = validate_audit_replicate_run(run_dir)
    return {
        "schema_version": AUDIT_REPLICATE_REPLAY_ADAPTER_SCHEMA_VERSION,
        "operation": "write_bgs_replay_adapter_map",
        "artifact": str(run_dir),
        "paper_id": BGS_PAPER_ID,
        "status": "accepted" if validation["accepted"] else "blocked",
        "accepted": validation["accepted"],
        "manifest_path": str(run_dir / "bgs_replay_adapter_manifest.json"),
        "workflow_phase_count": len(manifest["workflow_phase_mappings"]),
        "d447_phase_count": len(manifest["d447_phase_records"]),
        "referenced_evidence_count": sum(
            1 for row in manifest["d447_phase_records"] if row["artifact_mode"] == "referenced_existing_evidence"
        ),
        "next_frontier": state["next_frontier"],
        "validation": validation,
        "errors": validation["errors"],
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def write_source_corpus_manifest(run_dir: Path) -> dict[str, Any]:
    from aipostdoc.audit.legacy.initialization import _source_corpus_manifest_payload
    from aipostdoc.audit.legacy.status import inspect_audit_replicate_status
    from aipostdoc.audit.legacy.storage import _dedupe_errors, _read_json, _write_json
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    status_payload = inspect_audit_replicate_status(run_dir)
    profile_block = _block_non_bgs_writer(
        run_dir,
        status_payload,
        operation="write_source_corpus_manifest",
        schema_version=AUDIT_REPLICATE_SOURCE_CORPUS_MANIFEST_SCHEMA_VERSION,
    )
    if profile_block is not None:
        return profile_block
    if not status_payload["accepted"]:
        return {
            "schema_version": AUDIT_REPLICATE_SOURCE_CORPUS_MANIFEST_SCHEMA_VERSION,
            "operation": "write_source_corpus_manifest",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": status_payload["errors"],
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }

    read_errors: list[str] = []
    manifest = _read_json(run_dir / "run_manifest.json", read_errors)
    seed_records = manifest.get("seed_artifacts") if isinstance(manifest.get("seed_artifacts"), list) else []
    payload = _source_corpus_manifest_payload(seed_records)
    _write_json(run_dir / "source_corpus" / "corpus_manifest.json", payload)

    validation = validate_audit_replicate_run(run_dir)
    accepted = validation["accepted"] and not read_errors
    return {
        "schema_version": AUDIT_REPLICATE_SOURCE_CORPUS_MANIFEST_SCHEMA_VERSION,
        "operation": "write_source_corpus_manifest",
        "artifact": str(run_dir),
        "paper_id": BGS_PAPER_ID,
        "status": "accepted" if accepted else "blocked",
        "accepted": accepted,
        "corpus_manifest_path": str(run_dir / "source_corpus" / "corpus_manifest.json"),
        "source_slot_count": len(payload["source_slots"]),
        "seed_witness_count": len(payload["seed_replay_witnesses"]),
        "blocked_action_count": len(payload["blocked_without_extra_authorization"]),
        "validation": validation,
        "errors": _dedupe_errors(read_errors + validation["errors"]),
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def write_phase_templates(run_dir: Path) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _frontier_mutation_lock
    try:
        with _frontier_mutation_lock(run_dir):
            return _write_phase_templates_locked(run_dir)
    except OSError as exc:
        return _legacy_bgs_writer_lock_error(
            run_dir,
            operation="write_phase_templates",
            schema_version=AUDIT_REPLICATE_PHASE_TEMPLATES_SCHEMA_VERSION,
            error=exc,
        )



def _write_phase_templates_locked(run_dir: Path) -> dict[str, Any]:
    from aipostdoc.audit.legacy.scientific_artifacts import _phase_templates_payload, _repair_loop_policy_payload
    from aipostdoc.audit.legacy.status import inspect_audit_replicate_status
    from aipostdoc.audit.legacy.storage import _read_json, _write_json
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    status_payload = inspect_audit_replicate_status(run_dir)
    profile_block = _block_non_bgs_writer(
        run_dir,
        status_payload,
        operation="write_phase_templates",
        schema_version=AUDIT_REPLICATE_PHASE_TEMPLATES_SCHEMA_VERSION,
    )
    if profile_block is not None:
        return profile_block
    if not status_payload["accepted"]:
        return {
            "schema_version": AUDIT_REPLICATE_PHASE_TEMPLATES_SCHEMA_VERSION,
            "operation": "write_phase_templates",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": status_payload["errors"],
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }

    templates = _phase_templates_payload()
    repair_policy = _repair_loop_policy_payload()
    _write_json(run_dir / "phase_templates.json", templates)
    _write_json(run_dir / "repair_loop_policy.json", repair_policy)

    state_errors: list[str] = []
    state = _read_json(run_dir / "controller_state.json", state_errors)
    if state_errors:
        return {
            "schema_version": AUDIT_REPLICATE_PHASE_TEMPLATES_SCHEMA_VERSION,
            "operation": "write_phase_templates",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": state_errors,
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }
    state["next_frontier"] = "phase26_protected_action_authorization_surface"
    state["active_phase"] = "phase_template_repair_loop_generalization"
    _write_json(run_dir / "controller_state.json", state)

    validation = validate_audit_replicate_run(run_dir)
    return {
        "schema_version": AUDIT_REPLICATE_PHASE_TEMPLATES_SCHEMA_VERSION,
        "operation": "write_phase_templates",
        "artifact": str(run_dir),
        "paper_id": BGS_PAPER_ID,
        "status": "accepted" if validation["accepted"] else "blocked",
        "accepted": validation["accepted"],
        "phase_templates_path": str(run_dir / "phase_templates.json"),
        "repair_loop_policy_path": str(run_dir / "repair_loop_policy.json"),
        "phase_template_count": len(templates["phase_templates"]),
        "max_repair_rounds": repair_policy["max_repair_rounds"],
        "next_frontier": state["next_frontier"],
        "validation": validation,
        "errors": validation["errors"],
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def write_protected_actions(run_dir: Path) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _frontier_mutation_lock
    try:
        with _frontier_mutation_lock(run_dir):
            return _write_protected_actions_locked(run_dir)
    except OSError as exc:
        return _legacy_bgs_writer_lock_error(
            run_dir,
            operation="write_protected_actions",
            schema_version=AUDIT_REPLICATE_PROTECTED_ACTIONS_SCHEMA_VERSION,
            error=exc,
        )



def _write_protected_actions_locked(run_dir: Path) -> dict[str, Any]:
    from aipostdoc.audit.legacy.scientific_artifacts import _authorization_record_rows, _protected_actions_payload
    from aipostdoc.audit.legacy.status import inspect_audit_replicate_status
    from aipostdoc.audit.legacy.storage import _read_json, _write_json, _write_jsonl
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    status_payload = inspect_audit_replicate_status(run_dir)
    profile_block = _block_non_bgs_writer(
        run_dir,
        status_payload,
        operation="write_protected_actions",
        schema_version=AUDIT_REPLICATE_PROTECTED_ACTIONS_SCHEMA_VERSION,
    )
    if profile_block is not None:
        return profile_block
    if not status_payload["accepted"]:
        return {
            "schema_version": AUDIT_REPLICATE_PROTECTED_ACTIONS_SCHEMA_VERSION,
            "operation": "write_protected_actions",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": status_payload["errors"],
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }

    protected_actions = _protected_actions_payload()
    authorization_records = _authorization_record_rows()
    _write_json(run_dir / "protected_actions.json", protected_actions)
    _write_jsonl(run_dir / "authorization_records.jsonl", authorization_records)

    state_errors: list[str] = []
    state = _read_json(run_dir / "controller_state.json", state_errors)
    if state_errors:
        return {
            "schema_version": AUDIT_REPLICATE_PROTECTED_ACTIONS_SCHEMA_VERSION,
            "operation": "write_protected_actions",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": state_errors,
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }
    state["next_frontier"] = "phase27_fresh_small_paper_pilot_authorization_packet"
    state["active_phase"] = "protected_action_authorization_surface"
    _write_json(run_dir / "controller_state.json", state)

    validation = validate_audit_replicate_run(run_dir)
    protected_count = sum(1 for action in protected_actions["actions"] if action["requires_explicit_authorization"])
    return {
        "schema_version": AUDIT_REPLICATE_PROTECTED_ACTIONS_SCHEMA_VERSION,
        "operation": "write_protected_actions",
        "artifact": str(run_dir),
        "paper_id": BGS_PAPER_ID,
        "status": "accepted" if validation["accepted"] else "blocked",
        "accepted": validation["accepted"],
        "protected_actions_path": str(run_dir / "protected_actions.json"),
        "authorization_records_path": str(run_dir / "authorization_records.jsonl"),
        "action_count": len(protected_actions["actions"]),
        "protected_action_count": protected_count,
        "authorization_record_count": len(authorization_records),
        "next_frontier": state["next_frontier"],
        "validation": validation,
        "errors": validation["errors"],
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def write_state_machine(run_dir: Path) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _frontier_mutation_lock
    try:
        with _frontier_mutation_lock(run_dir):
            return _write_state_machine_locked(run_dir)
    except OSError as exc:
        return _legacy_bgs_writer_lock_error(
            run_dir,
            operation="write_state_machine",
            schema_version=AUDIT_REPLICATE_STATE_MACHINE_SCHEMA_VERSION,
            error=exc,
        )



def _write_state_machine_locked(run_dir: Path) -> dict[str, Any]:
    from aipostdoc.audit.legacy.scientific_artifacts import _state_machine_payload
    from aipostdoc.audit.legacy.status import inspect_audit_replicate_status
    from aipostdoc.audit.legacy.storage import _write_json
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    status_payload = inspect_audit_replicate_status(run_dir)
    profile_block = _block_non_bgs_writer(
        run_dir,
        status_payload,
        operation="write_state_machine",
        schema_version=AUDIT_REPLICATE_STATE_MACHINE_SCHEMA_VERSION,
    )
    if profile_block is not None:
        return profile_block
    if not status_payload["accepted"]:
        return {
            "schema_version": AUDIT_REPLICATE_STATE_MACHINE_SCHEMA_VERSION,
            "operation": "write_state_machine",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": status_payload["errors"],
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }

    payload = _state_machine_payload()
    _write_json(run_dir / "controller_state_machine.json", payload)

    validation = validate_audit_replicate_run(run_dir)
    return {
        "schema_version": AUDIT_REPLICATE_STATE_MACHINE_SCHEMA_VERSION,
        "operation": "write_state_machine",
        "artifact": str(run_dir),
        "paper_id": BGS_PAPER_ID,
        "status": "accepted" if validation["accepted"] else "blocked",
        "accepted": validation["accepted"],
        "state_machine_path": str(run_dir / "controller_state_machine.json"),
        "gate_count": len(payload["gate_sequence"]),
        "transition_question_count": len(payload["transition_questions"]),
        "valid_stop_condition_count": len(payload["invalid_stop_checker"]["valid_stop_conditions"]),
        "validation": validation,
        "errors": validation["errors"],
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def _legacy_bgs_writer_lock_error(
    run_dir: Path,
    *,
    operation: str,
    schema_version: str,
    error: OSError,
) -> dict[str, Any]:
    return {
        "schema_version": schema_version,
        "operation": operation,
        "artifact": str(run_dir),
        "profile_id": None,
        "paper_id": None,
        "status": "blocked",
        "accepted": False,
        "errors": [f"frontier_mutation_lock_failed:{error}"],
        "nonclaim_boundary": [],
    }



def write_pilot_screening(run_dir: Path) -> dict[str, Any]:
    from aipostdoc.audit.legacy.scientific_artifacts import _pilot_screening_payload
    from aipostdoc.audit.legacy.status import inspect_audit_replicate_status
    from aipostdoc.audit.legacy.storage import _write_json
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    status_payload = inspect_audit_replicate_status(run_dir)
    profile_block = _block_non_bgs_writer(
        run_dir,
        status_payload,
        operation="write_pilot_screening",
        schema_version=AUDIT_REPLICATE_PILOT_SCREENING_SCHEMA_VERSION,
    )
    if profile_block is not None:
        return profile_block
    if not status_payload["accepted"]:
        return {
            "schema_version": AUDIT_REPLICATE_PILOT_SCREENING_SCHEMA_VERSION,
            "operation": "write_pilot_screening",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": status_payload["errors"],
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }

    payload = _pilot_screening_payload()
    _write_json(run_dir / "pilot_screening_package.json", payload)

    validation = validate_audit_replicate_run(run_dir)
    return {
        "schema_version": AUDIT_REPLICATE_PILOT_SCREENING_SCHEMA_VERSION,
        "operation": "write_pilot_screening",
        "artifact": str(run_dir),
        "paper_id": BGS_PAPER_ID,
        "status": "accepted" if validation["accepted"] else "blocked",
        "accepted": validation["accepted"],
        "pilot_screening_path": str(run_dir / "pilot_screening_package.json"),
        "criterion_count": len(payload["candidate_criteria"]),
        "verdict_class_count": len(payload["screening_verdict_classes"]),
        "protected_action_count": len(payload["protected_actions_required_for_launch"]),
        "validation": validation,
        "errors": validation["errors"],
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def write_no_run_certificate(
    run_dir: Path,
    *,
    candidate_id: str,
    title: str,
    blocking_action: str,
    reason: str,
    unblocker: str,
    best_local_reconstruction: str | None = None,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.report_validation import _validate_no_run_certificate_row
    from aipostdoc.audit.legacy.scientific_artifacts import _no_run_certificate_payload
    from aipostdoc.audit.legacy.status import inspect_audit_replicate_status
    from aipostdoc.audit.legacy.storage import _read_jsonl, _write_jsonl
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    status_payload = inspect_audit_replicate_status(run_dir)
    profile_block = _block_non_bgs_writer(
        run_dir,
        status_payload,
        operation="write_no_run_certificate",
        schema_version=AUDIT_REPLICATE_NO_RUN_CERTIFICATE_SCHEMA_VERSION,
    )
    if profile_block is not None:
        return profile_block
    if not status_payload["accepted"]:
        return {
            "schema_version": AUDIT_REPLICATE_NO_RUN_CERTIFICATE_SCHEMA_VERSION,
            "operation": "write_no_run_certificate",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": status_payload["errors"],
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }

    certificate = _no_run_certificate_payload(
        candidate_id=candidate_id,
        title=title,
        blocking_action=blocking_action,
        reason=reason,
        unblocker=unblocker,
        best_local_reconstruction=best_local_reconstruction,
    )
    errors: list[str] = []
    _validate_no_run_certificate_row(certificate, 1, errors)
    if errors:
        return {
            "schema_version": AUDIT_REPLICATE_NO_RUN_CERTIFICATE_SCHEMA_VERSION,
            "operation": "write_no_run_certificate",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": errors,
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }

    path = run_dir / "candidate_no_run_certificates.jsonl"
    existing_errors: list[str] = []
    existing = _read_jsonl(path, existing_errors)
    if existing_errors:
        return {
            "schema_version": AUDIT_REPLICATE_NO_RUN_CERTIFICATE_SCHEMA_VERSION,
            "operation": "write_no_run_certificate",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": existing_errors,
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }
    _write_jsonl(path, existing + [certificate])

    validation = validate_audit_replicate_run(run_dir)
    return {
        "schema_version": AUDIT_REPLICATE_NO_RUN_CERTIFICATE_SCHEMA_VERSION,
        "operation": "write_no_run_certificate",
        "artifact": str(run_dir),
        "paper_id": BGS_PAPER_ID,
        "status": "accepted" if validation["accepted"] else "blocked",
        "accepted": validation["accepted"],
        "candidate_id": candidate_id,
        "certificate_path": str(path),
        "certificate_count": len(existing) + 1,
        "blocking_protected_action": blocking_action,
        "verdict_class": certificate["verdict_class"],
        "validation": validation,
        "errors": validation["errors"],
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def write_report_blueprint(run_dir: Path) -> dict[str, Any]:
    from aipostdoc.audit.legacy.report_artifacts import _human_report_blueprint_payload
    from aipostdoc.audit.legacy.status import inspect_audit_replicate_status
    from aipostdoc.audit.legacy.storage import _write_json
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    status_payload = inspect_audit_replicate_status(run_dir)
    profile_block = _block_non_bgs_writer(
        run_dir,
        status_payload,
        operation="write_report_blueprint",
        schema_version=AUDIT_REPLICATE_REPORT_BLUEPRINT_SCHEMA_VERSION,
    )
    if profile_block is not None:
        return profile_block
    if not status_payload["accepted"]:
        return {
            "schema_version": AUDIT_REPLICATE_REPORT_BLUEPRINT_SCHEMA_VERSION,
            "operation": "write_report_blueprint",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": status_payload["errors"],
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }

    payload = _human_report_blueprint_payload()
    _write_json(run_dir / "human_report_blueprint.json", payload)

    validation = validate_audit_replicate_run(run_dir)
    return {
        "schema_version": AUDIT_REPLICATE_REPORT_BLUEPRINT_SCHEMA_VERSION,
        "operation": "write_report_blueprint",
        "artifact": str(run_dir),
        "paper_id": BGS_PAPER_ID,
        "status": "accepted" if validation["accepted"] else "blocked",
        "accepted": validation["accepted"],
        "report_blueprint_path": str(run_dir / "human_report_blueprint.json"),
        "chapter_count": len(payload["reader_facing_chapters"]),
        "required_status_count": len(payload["required_status_sections"]),
        "validation": validation,
        "errors": validation["errors"],
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def write_foundation_contract(run_dir: Path) -> dict[str, Any]:
    from aipostdoc.audit.legacy.scientific_artifacts import _foundation_contract_payload
    from aipostdoc.audit.legacy.status import inspect_audit_replicate_status
    from aipostdoc.audit.legacy.storage import _write_json
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    status_payload = inspect_audit_replicate_status(run_dir)
    profile_block = _block_non_bgs_writer(
        run_dir,
        status_payload,
        operation="write_foundation_contract",
        schema_version=AUDIT_REPLICATE_FOUNDATION_CONTRACT_SCHEMA_VERSION,
    )
    if profile_block is not None:
        return profile_block
    if not status_payload["accepted"]:
        return {
            "schema_version": AUDIT_REPLICATE_FOUNDATION_CONTRACT_SCHEMA_VERSION,
            "operation": "write_foundation_contract",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": status_payload["errors"],
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }

    payload = _foundation_contract_payload()
    _write_json(run_dir / "foundation_contract.json", payload)

    validation = validate_audit_replicate_run(run_dir)
    return {
        "schema_version": AUDIT_REPLICATE_FOUNDATION_CONTRACT_SCHEMA_VERSION,
        "operation": "write_foundation_contract",
        "artifact": str(run_dir),
        "paper_id": BGS_PAPER_ID,
        "status": "accepted" if validation["accepted"] else "blocked",
        "accepted": validation["accepted"],
        "foundation_contract_path": str(run_dir / "foundation_contract.json"),
        "foundation_role_count": len(payload["selected_foundation_roles"]),
        "obligation_count": len(payload["required_obligations"]),
        "forbidden_shortcut_count": len(payload["forbidden_shortcuts"]),
        "validation": validation,
        "errors": validation["errors"],
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def write_foundation_workbench(run_dir: Path) -> dict[str, Any]:
    from aipostdoc.audit.legacy.scientific_artifacts import _write_foundation_workbench_files
    from aipostdoc.audit.legacy.status import inspect_audit_replicate_status
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    status_payload = inspect_audit_replicate_status(run_dir)
    profile_block = _block_non_bgs_writer(
        run_dir,
        status_payload,
        operation="write_foundation_workbench",
        schema_version=AUDIT_REPLICATE_FOUNDATION_WORKBENCH_SCHEMA_VERSION,
    )
    if profile_block is not None:
        return profile_block
    if not status_payload["accepted"]:
        return {
            "schema_version": AUDIT_REPLICATE_FOUNDATION_WORKBENCH_SCHEMA_VERSION,
            "operation": "write_foundation_workbench",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": status_payload["errors"],
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }

    payloads = _write_foundation_workbench_files(run_dir)

    validation = validate_audit_replicate_run(run_dir)
    return {
        "schema_version": AUDIT_REPLICATE_FOUNDATION_WORKBENCH_SCHEMA_VERSION,
        "operation": "write_foundation_workbench",
        "artifact": str(run_dir),
        "paper_id": BGS_PAPER_ID,
        "status": "accepted" if validation["accepted"] else "blocked",
        "accepted": validation["accepted"],
        "workbench_file_count": len(payloads),
        "workbench_files": [str(run_dir / relative_path) for relative_path in FOUNDATION_WORKBENCH_FILES],
        "workbench_statuses": {
            relative_path: payload["workbench_status"]
            for relative_path, payload in payloads.items()
        },
        "validation": validation,
        "errors": validation["errors"],
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def write_report_readiness(run_dir: Path) -> dict[str, Any]:
    from aipostdoc.audit.legacy.report_artifacts import _human_report_readiness_payload
    from aipostdoc.audit.legacy.status import inspect_audit_replicate_status
    from aipostdoc.audit.legacy.storage import _write_json
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    status_payload = inspect_audit_replicate_status(run_dir)
    profile_block = _block_non_bgs_writer(
        run_dir,
        status_payload,
        operation="write_report_readiness",
        schema_version=AUDIT_REPLICATE_REPORT_READINESS_SCHEMA_VERSION,
    )
    if profile_block is not None:
        return profile_block
    if not status_payload["accepted"]:
        return {
            "schema_version": AUDIT_REPLICATE_REPORT_READINESS_SCHEMA_VERSION,
            "operation": "write_report_readiness",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": status_payload["errors"],
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }

    payload = _human_report_readiness_payload(run_dir)
    _write_json(run_dir / "human_report_readiness.json", payload)

    validation = validate_audit_replicate_run(run_dir)
    complete_chapters = sum(1 for row in payload["chapter_statuses"] if row["chapter_status"] == "reader_prose_populated")
    evidence_backed = sum(1 for row in payload["chapter_statuses"] if row["all_required_evidence_present"])
    return {
        "schema_version": AUDIT_REPLICATE_REPORT_READINESS_SCHEMA_VERSION,
        "operation": "write_report_readiness",
        "artifact": str(run_dir),
        "paper_id": BGS_PAPER_ID,
        "status": "accepted" if validation["accepted"] else "blocked",
        "accepted": validation["accepted"],
        "report_readiness_path": str(run_dir / "human_report_readiness.json"),
        "chapter_count": len(payload["chapter_statuses"]),
        "evidence_backed_chapter_count": evidence_backed,
        "reader_prose_populated_chapter_count": complete_chapters,
        "overall_report_status": payload["overall_report_status"],
        "validation": validation,
        "errors": validation["errors"],
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def write_report_draft_scaffold(run_dir: Path) -> dict[str, Any]:
    from aipostdoc.audit.legacy.report_artifacts import _human_report_draft_scaffold_text
    from aipostdoc.audit.legacy.status import inspect_audit_replicate_status
    from aipostdoc.audit.legacy.storage import _write_text
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    status_payload = inspect_audit_replicate_status(run_dir)
    profile_block = _block_non_bgs_writer(
        run_dir,
        status_payload,
        operation="write_report_draft_scaffold",
        schema_version=AUDIT_REPLICATE_REPORT_READINESS_SCHEMA_VERSION,
    )
    if profile_block is not None:
        return profile_block
    if not status_payload["accepted"]:
        return {
            "schema_version": "audit_replicate_report_draft_scaffold.v1",
            "operation": "write_report_draft_scaffold",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": status_payload["errors"],
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }

    path = run_dir / "report" / "human_report_draft_scaffold.md"
    _write_text(path, _human_report_draft_scaffold_text(run_dir))

    validation = validate_audit_replicate_run(run_dir)
    return {
        "schema_version": "audit_replicate_report_draft_scaffold.v1",
        "operation": "write_report_draft_scaffold",
        "artifact": str(run_dir),
        "paper_id": BGS_PAPER_ID,
        "status": "accepted" if validation["accepted"] else "blocked",
        "accepted": validation["accepted"],
        "report_draft_scaffold_path": str(path),
        "validation": validation,
        "errors": validation["errors"],
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def write_tool_design_traceability(run_dir: Path) -> dict[str, Any]:
    from aipostdoc.audit.legacy.report_artifacts import _tool_design_traceability_markdown, _tool_design_traceability_payload
    from aipostdoc.audit.legacy.status import inspect_audit_replicate_status
    from aipostdoc.audit.legacy.storage import _write_json, _write_text
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    status_payload = inspect_audit_replicate_status(run_dir)
    profile_block = _block_non_bgs_writer(
        run_dir,
        status_payload,
        operation="write_tool_design_traceability",
        schema_version=AUDIT_REPLICATE_TOOL_TRACEABILITY_SCHEMA_VERSION,
    )
    if profile_block is not None:
        return profile_block
    if not status_payload["accepted"]:
        return {
            "schema_version": AUDIT_REPLICATE_TOOL_TRACEABILITY_SCHEMA_VERSION,
            "operation": "write_tool_design_traceability",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": status_payload["errors"],
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }

    payload = _tool_design_traceability_payload()
    _write_json(run_dir / "tool_design_traceability.json", payload)
    _write_text(run_dir / "report" / "tool_design_traceability.md", _tool_design_traceability_markdown())

    validation = validate_audit_replicate_run(run_dir)
    status_counts: dict[str, int] = {}
    for row in payload["requirements"]:
        status_counts[row["implementation_status"]] = status_counts.get(row["implementation_status"], 0) + 1
    return {
        "schema_version": AUDIT_REPLICATE_TOOL_TRACEABILITY_SCHEMA_VERSION,
        "operation": "write_tool_design_traceability",
        "artifact": str(run_dir),
        "paper_id": BGS_PAPER_ID,
        "status": "accepted" if validation["accepted"] else "blocked",
        "accepted": validation["accepted"],
        "tool_traceability_path": str(run_dir / "tool_design_traceability.json"),
        "tool_traceability_markdown_path": str(run_dir / "report" / "tool_design_traceability.md"),
        "requirement_count": len(payload["requirements"]),
        "status_counts": status_counts,
        "validation": validation,
        "errors": validation["errors"],
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def write_implementation_manual(run_dir: Path) -> dict[str, Any]:
    from aipostdoc.audit.legacy.report_artifacts import _implementation_manual_markdown, _implementation_manual_payload
    from aipostdoc.audit.legacy.status import inspect_audit_replicate_status
    from aipostdoc.audit.legacy.storage import _write_json, _write_text
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    status_payload = inspect_audit_replicate_status(run_dir)
    profile_block = _block_non_bgs_writer(
        run_dir,
        status_payload,
        operation="write_implementation_manual",
        schema_version=AUDIT_REPLICATE_IMPLEMENTATION_MANUAL_SCHEMA_VERSION,
    )
    if profile_block is not None:
        return profile_block
    if not status_payload["accepted"]:
        return {
            "schema_version": AUDIT_REPLICATE_IMPLEMENTATION_MANUAL_SCHEMA_VERSION,
            "operation": "write_implementation_manual",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": status_payload["errors"],
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }

    payload = _implementation_manual_payload()
    _write_json(run_dir / "tool_implementation_manual.json", payload)
    _write_text(run_dir / "report" / "tool_implementation_manual.md", _implementation_manual_markdown())

    validation = validate_audit_replicate_run(run_dir)
    return {
        "schema_version": AUDIT_REPLICATE_IMPLEMENTATION_MANUAL_SCHEMA_VERSION,
        "operation": "write_implementation_manual",
        "artifact": str(run_dir),
        "paper_id": BGS_PAPER_ID,
        "status": "accepted" if validation["accepted"] else "blocked",
        "accepted": validation["accepted"],
        "implementation_manual_path": str(run_dir / "tool_implementation_manual.json"),
        "implementation_manual_markdown_path": str(run_dir / "report" / "tool_implementation_manual.md"),
        "command_count": len(payload["commands"]),
        "protected_action_count": len(payload["protected_actions"]),
        "status_counts": payload["status_counts"],
        "validation": validation,
        "errors": validation["errors"],
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def write_hypothesis_node(
    run_dir: Path,
    *,
    node_id: str,
    lane: str,
    ambiguity: str,
    hypothesis: str,
    source_support: str,
    code_support: str,
    diagnostic: str,
    falsifier: str,
    rank_score: float,
    nonclaim_boundary: str = "not_final_BGS_truth",
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.artifacts import _hypothesis_node_payload
    from aipostdoc.audit.legacy.scientific_validation import _validate_hypothesis_node_row
    from aipostdoc.audit.legacy.status import inspect_audit_replicate_status
    from aipostdoc.audit.legacy.storage import _read_jsonl, _write_jsonl
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    status_payload = inspect_audit_replicate_status(run_dir)
    profile_block = _block_non_bgs_writer(
        run_dir,
        status_payload,
        operation="write_hypothesis_node",
        schema_version=AUDIT_REPLICATE_HYPOTHESIS_NODE_SCHEMA_VERSION,
    )
    if profile_block is not None:
        return profile_block
    if not status_payload["accepted"]:
        return {
            "schema_version": AUDIT_REPLICATE_HYPOTHESIS_NODE_SCHEMA_VERSION,
            "operation": "write_hypothesis_node",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": status_payload["errors"],
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }

    node = _hypothesis_node_payload(
        node_id=node_id,
        lane=lane,
        ambiguity=ambiguity,
        hypothesis=hypothesis,
        source_support=source_support,
        code_support=code_support,
        diagnostic=diagnostic,
        falsifier=falsifier,
        rank_score=rank_score,
        nonclaim_boundary=nonclaim_boundary,
    )
    errors: list[str] = []
    _validate_hypothesis_node_row(node, 1, errors)
    if errors:
        return {
            "schema_version": AUDIT_REPLICATE_HYPOTHESIS_NODE_SCHEMA_VERSION,
            "operation": "write_hypothesis_node",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": errors,
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }

    path = run_dir / "hypothesis_nodes.jsonl"
    existing_errors: list[str] = []
    existing = _read_jsonl(path, existing_errors)
    if existing_errors:
        return {
            "schema_version": AUDIT_REPLICATE_HYPOTHESIS_NODE_SCHEMA_VERSION,
            "operation": "write_hypothesis_node",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": existing_errors,
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }
    existing_node_ids = {record.get("node_id") for record in existing if isinstance(record, dict)}
    if node_id in existing_node_ids:
        return {
            "schema_version": AUDIT_REPLICATE_HYPOTHESIS_NODE_SCHEMA_VERSION,
            "operation": "write_hypothesis_node",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": [f"duplicate_hypothesis_node_id:{node_id}"],
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }
    _write_jsonl(path, existing + [node])

    validation = validate_audit_replicate_run(run_dir)
    return {
        "schema_version": AUDIT_REPLICATE_HYPOTHESIS_NODE_SCHEMA_VERSION,
        "operation": "write_hypothesis_node",
        "artifact": str(run_dir),
        "paper_id": BGS_PAPER_ID,
        "status": "accepted" if validation["accepted"] else "blocked",
        "accepted": validation["accepted"],
        "node_id": node_id,
        "node_path": str(path),
        "node_count": len(existing) + 1,
        "rank_score": rank_score,
        "validation": validation,
        "errors": validation["errors"],
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def write_candidate_family_registry(run_dir: Path) -> dict[str, Any]:
    from aipostdoc.audit.legacy.artifacts import _candidate_family_registry_payload
    from aipostdoc.audit.legacy.status import inspect_audit_replicate_status
    from aipostdoc.audit.legacy.storage import _write_json
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    status_payload = inspect_audit_replicate_status(run_dir)
    profile_block = _block_non_bgs_writer(
        run_dir,
        status_payload,
        operation="write_candidate_family_registry",
        schema_version=AUDIT_REPLICATE_CANDIDATE_FAMILY_REGISTRY_SCHEMA_VERSION,
    )
    if profile_block is not None:
        return profile_block
    if not status_payload["accepted"]:
        return {
            "schema_version": AUDIT_REPLICATE_CANDIDATE_FAMILY_REGISTRY_SCHEMA_VERSION,
            "operation": "write_candidate_family_registry",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": status_payload["errors"],
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }

    payload = _candidate_family_registry_payload()
    _write_json(run_dir / "candidate_tree" / "candidate_family_registry.json", payload)

    validation = validate_audit_replicate_run(run_dir)
    return {
        "schema_version": AUDIT_REPLICATE_CANDIDATE_FAMILY_REGISTRY_SCHEMA_VERSION,
        "operation": "write_candidate_family_registry",
        "artifact": str(run_dir),
        "paper_id": BGS_PAPER_ID,
        "status": "accepted" if validation["accepted"] else "blocked",
        "accepted": validation["accepted"],
        "candidate_family_registry_path": str(run_dir / "candidate_tree" / "candidate_family_registry.json"),
        "family_count": len(payload["candidate_families"]),
        "ranking_criterion_count": len(payload["ranking_policy"]["criteria"]),
        "validation": validation,
        "errors": validation["errors"],
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def write_objective_delta(
    run_dir: Path,
    *,
    delta_id: str,
    previous_artifact: str,
    current_artifact: str,
    objective: str,
    named_reader_gap: str,
    changed_body_sections: list[str],
    changed_sidecar_artifacts: list[str],
    metadata_only_change: bool,
    body_change_summary: str,
    validator_or_test_surface: str,
    regression_fixture: str,
    not_padding_rationale: str,
    rendered_readback_status: str,
    nonclaim_boundary: str,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.artifacts import _objective_delta_payload
    from aipostdoc.audit.legacy.scientific_validation import _validate_objective_delta_row
    from aipostdoc.audit.legacy.status import inspect_audit_replicate_status
    from aipostdoc.audit.legacy.storage import _dedupe_errors, _read_jsonl, _write_jsonl
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    status_payload = inspect_audit_replicate_status(run_dir)
    profile_block = _block_non_bgs_writer(
        run_dir,
        status_payload,
        operation="write_objective_delta",
        schema_version=AUDIT_REPLICATE_OBJECTIVE_DELTA_SCHEMA_VERSION,
    )
    if profile_block is not None:
        return profile_block
    if not status_payload["accepted"]:
        return {
            "schema_version": AUDIT_REPLICATE_OBJECTIVE_DELTA_SCHEMA_VERSION,
            "operation": "write_objective_delta",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": status_payload["errors"],
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }

    record = _objective_delta_payload(
        delta_id=delta_id,
        previous_artifact=previous_artifact,
        current_artifact=current_artifact,
        objective=objective,
        named_reader_gap=named_reader_gap,
        changed_body_sections=changed_body_sections,
        changed_sidecar_artifacts=changed_sidecar_artifacts,
        metadata_only_change=metadata_only_change,
        body_change_summary=body_change_summary,
        validator_or_test_surface=validator_or_test_surface,
        regression_fixture=regression_fixture,
        not_padding_rationale=not_padding_rationale,
        rendered_readback_status=rendered_readback_status,
        nonclaim_boundary=nonclaim_boundary,
    )
    errors: list[str] = []
    _validate_objective_delta_row(record, 1, errors)
    if errors:
        return {
            "schema_version": AUDIT_REPLICATE_OBJECTIVE_DELTA_SCHEMA_VERSION,
            "operation": "write_objective_delta",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": errors,
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }

    path = run_dir / "report_objective_deltas.jsonl"
    existing_errors: list[str] = []
    existing = _read_jsonl(path, existing_errors)
    if existing_errors:
        return {
            "schema_version": AUDIT_REPLICATE_OBJECTIVE_DELTA_SCHEMA_VERSION,
            "operation": "write_objective_delta",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": existing_errors,
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }
    if any(row.get("delta_id") == delta_id for row in existing):
        return {
            "schema_version": AUDIT_REPLICATE_OBJECTIVE_DELTA_SCHEMA_VERSION,
            "operation": "write_objective_delta",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": [f"duplicate_objective_delta_id:{delta_id}"],
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }
    _write_jsonl(path, existing + [record])

    validation = validate_audit_replicate_run(run_dir)
    accepted = validation["accepted"] and record["delta_verdict"] == "accepted"
    errors = list(validation["errors"])
    if record["delta_verdict"] != "accepted":
        errors.append("objective_delta_no_material_reader_facing_delta")
    return {
        "schema_version": AUDIT_REPLICATE_OBJECTIVE_DELTA_SCHEMA_VERSION,
        "operation": "write_objective_delta",
        "artifact": str(run_dir),
        "paper_id": BGS_PAPER_ID,
        "status": "accepted" if accepted else "blocked",
        "accepted": accepted,
        "objective_delta_path": str(path),
        "objective_delta_count": len(existing) + 1,
        "delta_id": delta_id,
        "delta_verdict": record["delta_verdict"],
        "objective_delta_class": record["objective_delta_class"],
        "objective_delta_failures": record["objective_delta_failures"],
        "validation": validation,
        "errors": _dedupe_errors(errors),
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def write_runtime_rung(
    run_dir: Path,
    *,
    rung_id: str,
    rung_class: str,
    object_id: str,
    implementation: str,
    route: str,
    status: str,
    primary_criterion: str,
    veto_diagnostics: list[str],
    explanatory_diagnostics: list[str],
    allowed_claim: str,
    forbidden_claim: str,
    next_action: str,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.scientific_artifacts import _runtime_rung_payload
    from aipostdoc.audit.legacy.scientific_validation import _validate_runtime_rung_row
    from aipostdoc.audit.legacy.status import inspect_audit_replicate_status
    from aipostdoc.audit.legacy.storage import _read_jsonl, _write_jsonl
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    status_payload = inspect_audit_replicate_status(run_dir)
    profile_block = _block_non_bgs_writer(
        run_dir,
        status_payload,
        operation="write_runtime_rung",
        schema_version=AUDIT_REPLICATE_RUNTIME_RUNG_SCHEMA_VERSION,
    )
    if profile_block is not None:
        return profile_block
    if not status_payload["accepted"]:
        return {
            "schema_version": AUDIT_REPLICATE_RUNTIME_RUNG_SCHEMA_VERSION,
            "operation": "write_runtime_rung",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": status_payload["errors"],
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }

    rung = _runtime_rung_payload(
        rung_id=rung_id,
        rung_class=rung_class,
        object_id=object_id,
        implementation=implementation,
        route=route,
        status=status,
        primary_criterion=primary_criterion,
        veto_diagnostics=veto_diagnostics,
        explanatory_diagnostics=explanatory_diagnostics,
        allowed_claim=allowed_claim,
        forbidden_claim=forbidden_claim,
        next_action=next_action,
    )
    errors: list[str] = []
    _validate_runtime_rung_row(rung, 1, errors)
    if errors:
        return {
            "schema_version": AUDIT_REPLICATE_RUNTIME_RUNG_SCHEMA_VERSION,
            "operation": "write_runtime_rung",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": errors,
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }

    path = run_dir / "runtime_rungs.jsonl"
    existing_errors: list[str] = []
    existing = _read_jsonl(path, existing_errors)
    if existing_errors:
        return {
            "schema_version": AUDIT_REPLICATE_RUNTIME_RUNG_SCHEMA_VERSION,
            "operation": "write_runtime_rung",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": existing_errors,
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }
    existing_rung_ids = {record.get("rung_id") for record in existing if isinstance(record, dict)}
    if rung_id in existing_rung_ids:
        return {
            "schema_version": AUDIT_REPLICATE_RUNTIME_RUNG_SCHEMA_VERSION,
            "operation": "write_runtime_rung",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": [f"duplicate_runtime_rung_id:{rung_id}"],
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }
    _write_jsonl(path, existing + [rung])

    validation = validate_audit_replicate_run(run_dir)
    return {
        "schema_version": AUDIT_REPLICATE_RUNTIME_RUNG_SCHEMA_VERSION,
        "operation": "write_runtime_rung",
        "artifact": str(run_dir),
        "paper_id": BGS_PAPER_ID,
        "status": "accepted" if validation["accepted"] else "blocked",
        "accepted": validation["accepted"],
        "runtime_rung_path": str(path),
        "rung_id": rung_id,
        "rung_class": rung_class,
        "rung_status": status,
        "rung_count": len(existing) + 1,
        "validation": validation,
        "errors": validation["errors"],
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def write_same_object_bridge(
    run_dir: Path,
    *,
    bridge_id: str,
    object_id: str,
    left_implementation: str,
    right_implementation: str,
    parameter_mapping_status: str,
    data_mapping_status: str,
    observable_mapping_status: str,
    evidence_class: str,
    bridge_status: str,
    allowed_claim: str,
    forbidden_claim: str,
    next_action: str,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.scientific_artifacts import _same_object_bridge_payload
    from aipostdoc.audit.legacy.scientific_validation import _validate_same_object_bridge_row
    from aipostdoc.audit.legacy.status import inspect_audit_replicate_status
    from aipostdoc.audit.legacy.storage import _read_jsonl, _write_jsonl
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    status_payload = inspect_audit_replicate_status(run_dir)
    profile_block = _block_non_bgs_writer(
        run_dir,
        status_payload,
        operation="write_same_object_bridge",
        schema_version=AUDIT_REPLICATE_SAME_OBJECT_BRIDGE_SCHEMA_VERSION,
    )
    if profile_block is not None:
        return profile_block
    if not status_payload["accepted"]:
        return {
            "schema_version": AUDIT_REPLICATE_SAME_OBJECT_BRIDGE_SCHEMA_VERSION,
            "operation": "write_same_object_bridge",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": status_payload["errors"],
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }

    bridge = _same_object_bridge_payload(
        bridge_id=bridge_id,
        object_id=object_id,
        left_implementation=left_implementation,
        right_implementation=right_implementation,
        parameter_mapping_status=parameter_mapping_status,
        data_mapping_status=data_mapping_status,
        observable_mapping_status=observable_mapping_status,
        evidence_class=evidence_class,
        bridge_status=bridge_status,
        allowed_claim=allowed_claim,
        forbidden_claim=forbidden_claim,
        next_action=next_action,
    )
    errors: list[str] = []
    _validate_same_object_bridge_row(bridge, 1, errors)
    if errors:
        return {
            "schema_version": AUDIT_REPLICATE_SAME_OBJECT_BRIDGE_SCHEMA_VERSION,
            "operation": "write_same_object_bridge",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": errors,
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }

    path = run_dir / "same_object_bridges.jsonl"
    existing_errors: list[str] = []
    existing = _read_jsonl(path, existing_errors)
    if existing_errors:
        return {
            "schema_version": AUDIT_REPLICATE_SAME_OBJECT_BRIDGE_SCHEMA_VERSION,
            "operation": "write_same_object_bridge",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": existing_errors,
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }
    existing_bridge_ids = {record.get("bridge_id") for record in existing if isinstance(record, dict)}
    if bridge_id in existing_bridge_ids:
        return {
            "schema_version": AUDIT_REPLICATE_SAME_OBJECT_BRIDGE_SCHEMA_VERSION,
            "operation": "write_same_object_bridge",
            "artifact": str(run_dir),
            "paper_id": BGS_PAPER_ID,
            "status": "blocked",
            "accepted": False,
            "errors": [f"duplicate_same_object_bridge_id:{bridge_id}"],
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }
    _write_jsonl(path, existing + [bridge])

    validation = validate_audit_replicate_run(run_dir)
    return {
        "schema_version": AUDIT_REPLICATE_SAME_OBJECT_BRIDGE_SCHEMA_VERSION,
        "operation": "write_same_object_bridge",
        "artifact": str(run_dir),
        "paper_id": BGS_PAPER_ID,
        "status": "accepted" if validation["accepted"] else "blocked",
        "accepted": validation["accepted"],
        "same_object_bridge_path": str(path),
        "bridge_id": bridge_id,
        "object_id": object_id,
        "evidence_class": evidence_class,
        "bridge_count": len(existing) + 1,
        "validation": validation,
        "errors": validation["errors"],
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def check_audit_replicate_action(run_dir: Path, action_id: str) -> dict[str, Any]:
    from aipostdoc.audit.legacy.frontier_projection import _required_nonclaims_for_identity, _resolve_authority_identity
    from aipostdoc.audit.legacy.scientific_artifacts import _active_authorization_for_action
    from aipostdoc.audit.legacy.storage import _dedupe_errors, _read_json, _read_jsonl
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    identity, identity_errors = _resolve_authority_identity(run_dir)
    validation = validate_audit_replicate_run(run_dir)
    read_errors: list[str] = []
    protected_actions = _read_json(run_dir / "protected_actions.json", read_errors)
    authorization_records = _read_jsonl(run_dir / "authorization_records.jsonl", read_errors)
    errors = identity_errors + list(validation["errors"]) + read_errors

    actions = protected_actions.get("actions")
    action_record: dict[str, Any] | None = None
    if isinstance(actions, list):
        for record in actions:
            if isinstance(record, dict) and record.get("action_id") == action_id:
                action_record = record
                break
    if action_record is None:
        errors.append(f"unknown_protected_action:{action_id}")

    authorization = _active_authorization_for_action(action_id, authorization_records)
    allowed = False
    gate_reason = "blocked_unknown_action"
    if action_record is not None:
        if action_record.get("requires_explicit_authorization") is True:
            if authorization is None:
                gate_reason = f"blocked_requires_explicit_authorization:{action_id}"
            else:
                allowed = True
                gate_reason = f"allowed_by_authorization:{authorization.get('authorization_id')}"
        elif action_record.get("default_allowed_without_explicit_authorization") is True:
            allowed = True
            gate_reason = "allowed_safe_local_action"
        else:
            gate_reason = f"blocked_not_default_allowed:{action_id}"

    accepted = validation["accepted"] and not read_errors and allowed and not errors
    if allowed and not validation["accepted"]:
        gate_reason = "blocked_run_directory_validation_failed"
    return {
        "schema_version": AUDIT_REPLICATE_ACTION_CHECK_SCHEMA_VERSION,
        "operation": "check_audit_replicate_action",
        "artifact": str(run_dir),
        "profile_id": identity.profile.profile_id if identity is not None else None,
        "paper_id": identity.paper_id if identity is not None else None,
        "action_id": action_id,
        "status": "accepted" if accepted else "blocked",
        "accepted": accepted,
        "allowed": accepted,
        "requires_explicit_authorization": None
        if action_record is None
        else action_record.get("requires_explicit_authorization"),
        "gate_reason": gate_reason,
        "authorization_id": None if authorization is None else authorization.get("authorization_id"),
        "errors": _dedupe_errors(errors),
        "nonclaim_boundary": _required_nonclaims_for_identity(identity),
    }



__all__ = (
    "_block_non_bgs_writer",
    "write_bgs_replay_adapter_map",
    "_write_bgs_replay_adapter_map_locked",
    "write_source_corpus_manifest",
    "write_phase_templates",
    "_write_phase_templates_locked",
    "write_protected_actions",
    "_write_protected_actions_locked",
    "write_state_machine",
    "_write_state_machine_locked",
    "_legacy_bgs_writer_lock_error",
    "write_pilot_screening",
    "write_no_run_certificate",
    "write_report_blueprint",
    "write_foundation_contract",
    "write_foundation_workbench",
    "write_report_readiness",
    "write_report_draft_scaffold",
    "write_tool_design_traceability",
    "write_implementation_manual",
    "write_hypothesis_node",
    "write_candidate_family_registry",
    "write_objective_delta",
    "write_runtime_rung",
    "write_same_object_bridge",
    "check_audit_replicate_action",
)
