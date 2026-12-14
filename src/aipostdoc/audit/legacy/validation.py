from __future__ import annotations

from pathlib import Path
import re
from typing import Any

from aipostdoc.audit_replicate_profiles import BGS_PROFILE_ID, GENERIC_PROFILE_ID, GENERIC_SCIENTIFIC_LEDGER_FILES, ResolvedRunIdentity, legacy_bgs_forbidden_addition_errors, resolve_run_profile, run_has_explicit_profile_marker, run_looks_like_legacy_bgs

from aipostdoc.audit.legacy.constants import (
    AUDIT_REPLICATE_CONTROLLER_STATE_SCHEMA_VERSION,
    AUDIT_REPLICATE_GENERIC_CONTROLLER_VERSION,
    AUDIT_REPLICATE_GENERIC_INTAKE_SCHEMA_VERSION,
    AUDIT_REPLICATE_RUN_MANIFEST_SCHEMA_VERSION,
    AUDIT_REPLICATE_SOURCE_CORPUS_MANIFEST_SCHEMA_VERSION,
    AUDIT_REPLICATE_VALIDATION_SCHEMA_VERSION,
    BGS_BACKTEST_STATUS,
    BGS_GATES,
    BGS_PAPER_ID,
    BGS_REQUIRED_NONCLAIMS,
    BGS_REQUIRED_SEED_ARTIFACTS,
    FOUNDATION_WORKBENCH_FILES,
    GENERIC_FORBIDDEN_CONTENT_PATTERNS,
    GENERIC_FORBIDDEN_SCHEMA_TOKENS,
    GENERIC_FRONTIER_NODE_ID,
    REQUIRED_TOP_LEVEL_FILES,
    REVIEWED_EVIDENCE_REPLAY_FILES,
    REVIEWED_EVIDENCE_REPLAY_MODE,
    REVIEWED_EVIDENCE_REQUEST_PATH,
    REVIEWED_EVIDENCE_TRANSACTION_FILENAME,
    RUN_DIRECTORIES,
    SOURCE_CORPUS_REQUIRED_SLOT_IDS,
    V39_FRONTIER_MIGRATION_TRANSACTION_DIRNAME,
    V39_FRONTIER_TRANSITION_TRANSACTION_DIRNAME,
    V39_SCHEDULER_OPERATION_TRANSACTION_FILENAME,
)


def validate_audit_replicate_run(
    run_dir: Path,
    *,
    _allow_legacy_frontier: bool = False,
    _ignore_migration_transaction: bool = False,
    _ignore_transition_transaction: bool = False,
    _ignore_scheduler_transaction: bool = False,
    _allow_incomplete_scheduler_operation: bool = False,
    _legacy_frontier_nodes_override: list[dict[str, Any]] | None = None,
    _pending_close_manifest: str | None = None,
    _ignore_reviewed_evidence_transaction: bool = False,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.initialization import _bgs_legacy_identity
    if not run_dir.exists() or not run_dir.is_dir():
        return _validation_payload(
            run_dir,
            ["run_dir_missing_or_not_directory"],
            [],
            identity=None,
        )
    profile_resolution_errors: list[str] = []
    try:
        identity = resolve_run_profile(
            run_dir,
            pending_close_manifest=_pending_close_manifest,
        )
    except ValueError as exc:
        missing_identity_files = [
            filename
            for filename in ("run_manifest.json", "controller_state.json")
            if not (run_dir / filename).exists()
        ]
        # Legacy migration diagnostics must still reach the exact Phase 1
        # validator when the run has the known BGS envelope but is partially
        # damaged in a way that validation is expected to report.
        if _allow_legacy_frontier and run_looks_like_legacy_bgs(run_dir):
            identity = _bgs_legacy_identity()
            profile_resolution_errors.append(str(exc))
        elif not run_has_explicit_profile_marker(run_dir) and run_looks_like_legacy_bgs(run_dir):
            identity = _bgs_legacy_identity()
            profile_resolution_errors.append(str(exc))
        else:
            structural_errors = []
            if "run_manifest.json" in missing_identity_files:
                structural_errors.append("run_manifest_bad_schema_version")
            if "controller_state.json" in missing_identity_files:
                structural_errors.append("controller_state_bad_schema_version")
            return _validation_payload(
                run_dir,
                [
                    *(f"missing_required_file:{filename}" for filename in missing_identity_files),
                    *structural_errors,
                    str(exc),
                ],
                [],
                identity=None,
            )

    if identity.profile.profile_id == GENERIC_PROFILE_ID:
        if _allow_legacy_frontier or _legacy_frontier_nodes_override is not None:
            return _validation_payload(
                run_dir,
                ["generic_profile_forbids_legacy_frontier_validation"],
                [],
                identity=identity,
            )
        return _validate_generic_audit_replicate_run(
            run_dir,
            identity=identity,
            _ignore_transition_transaction=_ignore_transition_transaction,
            _ignore_scheduler_transaction=_ignore_scheduler_transaction,
            _allow_incomplete_scheduler_operation=_allow_incomplete_scheduler_operation,
            _pending_close_manifest=_pending_close_manifest,
            _ignore_reviewed_evidence_transaction=_ignore_reviewed_evidence_transaction,
        )
    return _validate_bgs_audit_replicate_run(
        run_dir,
        identity=identity,
        _allow_legacy_frontier=_allow_legacy_frontier,
        _ignore_migration_transaction=_ignore_migration_transaction,
        _ignore_transition_transaction=_ignore_transition_transaction,
        _ignore_scheduler_transaction=_ignore_scheduler_transaction,
        _allow_incomplete_scheduler_operation=_allow_incomplete_scheduler_operation,
        _legacy_frontier_nodes_override=_legacy_frontier_nodes_override,
        _profile_resolution_errors=profile_resolution_errors,
    )



def _validate_generic_audit_replicate_run(
    run_dir: Path,
    *,
    identity: ResolvedRunIdentity,
    _ignore_transition_transaction: bool,
    _ignore_scheduler_transaction: bool,
    _allow_incomplete_scheduler_operation: bool,
    _pending_close_manifest: str | None,
    _ignore_reviewed_evidence_transaction: bool,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.frontier_projection import _validate_frontier_authority
    from aipostdoc.audit.legacy.initialization import _generic_evidence_contract_text, _generic_frontier_node_records, _generic_phase_ledger_text, _generic_state_machine_payload
    from aipostdoc.audit.legacy.reviewed_evidence import _validate_reviewed_evidence_replay_artifacts
    from aipostdoc.audit.legacy.scheduler_validation import _validate_scheduler_heartbeats, _validate_scheduler_operation_correlations, _validate_scheduler_progress
    from aipostdoc.audit.legacy.scientific_validation import _validate_stop_checks
    from aipostdoc.audit.legacy.storage import _read_json, _read_jsonl, _validate_frontier_authority_file_types
    errors: list[str] = []
    checked_files: list[str] = []
    profile = identity.profile

    _validate_frontier_authority_file_types(run_dir, errors)
    if not _ignore_transition_transaction and (
        run_dir / V39_FRONTIER_TRANSITION_TRANSACTION_DIRNAME
    ).exists():
        errors.append("frontier_transition_recovery_required")
    if not _ignore_scheduler_transaction and (
        run_dir / V39_SCHEDULER_OPERATION_TRANSACTION_FILENAME
    ).exists():
        errors.append("scheduler_operation_recovery_required")
    if (run_dir / V39_FRONTIER_MIGRATION_TRANSACTION_DIRNAME).exists():
        errors.append("generic_profile_forbids_frontier_migration_transaction")
    if (
        not _ignore_reviewed_evidence_transaction
        and (run_dir / REVIEWED_EVIDENCE_TRANSACTION_FILENAME).exists()
    ):
        errors.append("reviewed_evidence_replay_recovery_required")

    for dirname in profile.required_directories:
        if not (run_dir / dirname).is_dir():
            errors.append(f"missing_run_subdirectory:{dirname}")
    for relative_path in profile.required_files:
        path = run_dir / relative_path
        if not path.exists():
            errors.append(f"missing_required_file:{relative_path}")
        elif path.is_symlink() or not path.is_file():
            errors.append(f"required_file_must_be_regular:{relative_path}")
        else:
            checked_files.append(relative_path)
    for relative_path in profile.forbidden_inherited_files:
        if (run_dir / relative_path).exists() or (run_dir / relative_path).is_symlink():
            errors.append(f"generic_forbidden_inherited_file:{relative_path}")

    manifest = _read_json(run_dir / "run_manifest.json", errors)
    state = _read_json(run_dir / "controller_state.json", errors)
    intake = _read_json(run_dir / "source_corpus" / "intake_scaffold.json", errors)
    frontier_nodes = _read_jsonl(run_dir / "frontier_node_ledger.jsonl", errors)
    anchor = _read_json(run_dir / "frontier_definition_anchor.json", errors)
    transitions = _read_jsonl(run_dir / "frontier_transition_ledger.jsonl", errors)
    migrations = _read_jsonl(run_dir / "frontier_migration_ledger.jsonl", errors)
    scheduler_progress = _read_jsonl(run_dir / "scheduler_progress_ledger.jsonl", errors)
    scheduler_heartbeats = _read_jsonl(run_dir / "scheduler_heartbeat.jsonl", errors)
    stop_checks = _read_jsonl(run_dir / "stop_checks.jsonl", errors)
    protected_actions = _read_json(run_dir / "protected_actions.json", errors)
    authorization_records = _read_jsonl(run_dir / "authorization_records.jsonl", errors)
    state_machine = _read_json(run_dir / "controller_state_machine.json", errors)

    is_replay = manifest.get("mode") == REVIEWED_EVIDENCE_REPLAY_MODE
    replay_request = (
        _read_json(run_dir / REVIEWED_EVIDENCE_REQUEST_PATH, errors)
        if is_replay
        else None
    )
    _validate_generic_manifest(
        run_dir, manifest, identity, errors, replay_request=replay_request
    )
    _validate_generic_state(
        run_dir, state, identity, errors, replay_request=replay_request
    )
    _validate_generic_intake(intake, identity, errors)
    _validate_generic_protected_actions(protected_actions, identity, errors)
    if authorization_records:
        errors.append("generic_authorization_records_must_be_empty_at_initialization")
    if migrations:
        errors.append("generic_frontier_migration_ledger_must_be_empty")

    for relative_path in GENERIC_SCIENTIFIC_LEDGER_FILES:
        records = _read_jsonl(run_dir / relative_path, errors)
        if records:
            errors.append(f"generic_scientific_ledger_must_be_empty:{relative_path}")
    if is_replay and replay_request is not None:
        _validate_reviewed_evidence_replay_artifacts(
            run_dir, identity, replay_request, errors
        )

    expected_state_machine = _generic_state_machine_payload(identity)
    if state_machine != expected_state_machine:
        errors.append("generic_controller_state_machine_mismatch")
    _validate_frontier_authority(
        run_dir,
        frontier_nodes,
        anchor,
        transitions,
        migrations,
        errors,
        identity=identity,
        expected_definitions=_generic_frontier_node_records(identity),
        state_machine=state_machine,
    )
    _validate_stop_checks(
        stop_checks,
        errors,
        expected_paper_id=identity.paper_id,
        required_nonclaims=profile.required_nonclaims,
    )
    _validate_scheduler_progress(
        scheduler_progress,
        errors,
        expected_paper_id=identity.paper_id,
        required_nonclaims=profile.required_nonclaims,
    )
    _validate_scheduler_heartbeats(
        scheduler_heartbeats,
        errors,
        expected_paper_id=identity.paper_id,
        required_nonclaims=profile.required_nonclaims,
    )
    if not _allow_incomplete_scheduler_operation:
        _validate_scheduler_operation_correlations(
            run_dir,
            scheduler_heartbeats,
            scheduler_progress,
            transitions,
            stop_checks,
            frontier_nodes,
            anchor,
            migrations,
            errors,
        )

    expected_texts = {
        "evidence_contract.md": _generic_evidence_contract_text(identity),
        "phase_ledger.md": _generic_phase_ledger_text(identity),
    }
    for relative_path, expected_text in expected_texts.items():
        try:
            text = (run_dir / relative_path).read_text(encoding="utf-8")
        except OSError as exc:
            errors.append(f"generic_text_artifact_unreadable:{relative_path}:{exc}")
            continue
        if text != expected_text:
            errors.append(f"generic_text_artifact_mismatch:{relative_path}")

    _validate_generic_run_tree_boundaries(
        run_dir,
        errors,
        required_directories=profile.required_directories,
        required_files=profile.required_files,
        frontier_nodes=frontier_nodes,
        transitions=transitions,
        pending_close_manifest=_pending_close_manifest,
        ignore_transition_transaction=_ignore_transition_transaction,
        ignore_scheduler_transaction=_ignore_scheduler_transaction,
        replay_mode=is_replay,
        ignore_reviewed_evidence_transaction=_ignore_reviewed_evidence_transaction,
    )

    return _validation_payload(run_dir, errors, checked_files, identity=identity)



def _validate_generic_manifest(
    run_dir: Path,
    manifest: dict[str, Any],
    identity: ResolvedRunIdentity,
    errors: list[str],
    *,
    replay_request: dict[str, Any] | None = None,
) -> None:
    from aipostdoc.audit.legacy.initialization import _generic_run_manifest
    expected = _generic_run_manifest(run_dir, identity, replay_request=replay_request)
    if manifest != expected:
        errors.append("generic_run_manifest_mismatch")
    if manifest.get("schema_version") != AUDIT_REPLICATE_RUN_MANIFEST_SCHEMA_VERSION:
        errors.append("run_manifest_bad_schema_version")
    _validate_identity_fields(manifest, identity, "run_manifest", errors)
    if replay_request is None and manifest.get("mode") != "target_neutral_intake":
        errors.append("generic_run_manifest_bad_mode")
    if replay_request is not None and manifest.get("mode") != REVIEWED_EVIDENCE_REPLAY_MODE:
        errors.append("generic_run_manifest_bad_replay_mode")
    if manifest.get("controller_version") != AUDIT_REPLICATE_GENERIC_CONTROLLER_VERSION:
        errors.append("generic_run_manifest_bad_controller_version")
    if replay_request is None and manifest.get("intake_status") != "empty_target_neutral_scaffold":
        errors.append("generic_run_manifest_bad_intake_status")
    if replay_request is not None and manifest.get("intake_status") != "reviewed_evidence_replay_complete_with_limits":
        errors.append("generic_run_manifest_bad_replay_intake_status")
    for field in ("seed_artifacts", "accepted_scientific_gates"):
        if manifest.get(field) != []:
            errors.append(f"generic_run_manifest_{field}_must_be_empty")
    _validate_required_nonclaims(
        manifest.get("nonclaim_boundary"),
        identity.profile.required_nonclaims,
        "run_manifest.nonclaim_boundary",
        errors,
    )



def _validate_generic_state(
    run_dir: Path,
    state: dict[str, Any],
    identity: ResolvedRunIdentity,
    errors: list[str],
    *,
    replay_request: dict[str, Any] | None = None,
) -> None:
    from aipostdoc.audit.legacy.initialization import _generic_controller_state
    expected_state = _generic_controller_state(
        run_dir, identity, replay_request=replay_request
    )
    if state != expected_state:
        errors.append("generic_controller_state_mismatch")
    if state.get("schema_version") != AUDIT_REPLICATE_CONTROLLER_STATE_SCHEMA_VERSION:
        errors.append("controller_state_bad_schema_version")
    _validate_identity_fields(state, identity, "controller_state", errors)
    expected = {
        "status": "initialized_target_neutral_intake",
        "active_phase": "target_neutral_intake_and_scope",
        "current_gate": "intake_and_scope_gate",
        "next_frontier": GENERIC_FRONTIER_NODE_ID,
        "accepted_scientific_gates": [],
        "scientific_status": "no_scientific_evidence_at_initialization",
        "report_status": "not_started",
        "close_status": "not_closed",
    }
    if replay_request is not None:
        expected.update(
            {
                "status": "reviewed_evidence_replay_complete_with_limits",
                "active_phase": "reviewed_evidence_replay_complete",
                "current_gate": "reviewed_evidence_replay_close_gate",
                "next_frontier": None,
                "scientific_status": "not_established_by_replay",
                "report_status": "preexisting_report_bound_not_controller_authored",
                "close_status": "limited_replay_close",
            }
        )
    for field, value in expected.items():
        if state.get(field) != value:
            errors.append(f"generic_controller_state_{field}_mismatch")
    _validate_required_nonclaims(
        state.get("nonclaims"),
        identity.profile.required_nonclaims,
        "controller_state.nonclaims",
        errors,
    )



def _validate_generic_intake(
    intake: dict[str, Any],
    identity: ResolvedRunIdentity,
    errors: list[str],
) -> None:
    from aipostdoc.audit.legacy.initialization import _generic_intake_scaffold
    if intake.get("schema_version") != AUDIT_REPLICATE_GENERIC_INTAKE_SCHEMA_VERSION:
        errors.append("generic_intake_bad_schema_version")
    _validate_identity_fields(intake, identity, "generic_intake", errors)
    expected = _generic_intake_scaffold(identity)
    if intake != expected:
        errors.append("generic_intake_scaffold_mismatch")



def _validate_generic_protected_actions(
    payload: dict[str, Any],
    identity: ResolvedRunIdentity,
    errors: list[str],
) -> None:
    from aipostdoc.audit.legacy.initialization import _generic_protected_actions_payload
    _validate_identity_fields(payload, identity, "generic_protected_actions", errors)
    if payload != _generic_protected_actions_payload(identity):
        errors.append("generic_protected_actions_mismatch")



def _validate_identity_fields(
    payload: dict[str, Any],
    identity: ResolvedRunIdentity,
    label: str,
    errors: list[str],
) -> None:
    from aipostdoc.audit.legacy.initialization import _identity_fields
    for field, expected in _identity_fields(identity).items():
        if payload.get(field) != expected:
            errors.append(f"{label}_{field}_mismatch")



def _safe_run_relative_file_token(value: Any) -> str | None:
    if not isinstance(value, str) or not value or "\\" in value:
        return None
    path = Path(value)
    if path.is_absolute() or any(part in {"", ".", ".."} for part in path.parts):
        return None
    return str(path)



def _generic_allowed_run_files(
    *,
    required_files: tuple[str, ...],
    frontier_nodes: list[dict[str, Any]],
    transitions: list[dict[str, Any]],
    pending_close_manifest: str | None,
) -> set[str]:
    allowed = set(required_files)
    for transition in transitions:
        manifest_path = _safe_run_relative_file_token(transition.get("manifest_path"))
        if manifest_path is not None:
            allowed.add(manifest_path)
        artifact_results = transition.get("artifact_results")
        if isinstance(artifact_results, list):
            for result in artifact_results:
                if not isinstance(result, dict):
                    continue
                artifact_path = _safe_run_relative_file_token(result.get("path"))
                if artifact_path is not None:
                    allowed.add(artifact_path)
    pending_path = _safe_run_relative_file_token(pending_close_manifest)
    if pending_path is not None:
        allowed.add(pending_path)
        for node in frontier_nodes:
            gate = node.get("close_gate") if isinstance(node, dict) else None
            required_artifacts = gate.get("required_artifacts") if isinstance(gate, dict) else None
            if not isinstance(required_artifacts, list):
                continue
            for artifact in required_artifacts:
                if not isinstance(artifact, dict):
                    continue
                artifact_path = _safe_run_relative_file_token(artifact.get("path"))
                if artifact_path is not None:
                    allowed.add(artifact_path)
    return allowed



def _validate_generic_run_tree_boundaries(
    run_dir: Path,
    errors: list[str],
    *,
    required_directories: tuple[str, ...],
    required_files: tuple[str, ...],
    frontier_nodes: list[dict[str, Any]],
    transitions: list[dict[str, Any]],
    pending_close_manifest: str | None,
    ignore_transition_transaction: bool,
    ignore_scheduler_transaction: bool,
    replay_mode: bool = False,
    ignore_reviewed_evidence_transaction: bool = False,
) -> None:
    forbidden_path_tokens = (
        "bgs_backtest",
        "bgs_replay",
        "bgs_final",
        "d447",
    )
    allowed_files = _generic_allowed_run_files(
        required_files=required_files,
        frontier_nodes=frontier_nodes,
        transitions=transitions,
        pending_close_manifest=pending_close_manifest,
    )
    if replay_mode:
        allowed_files.update(REVIEWED_EVIDENCE_REPLAY_FILES)
    allowed_directories = {".", *required_directories}
    for relative_file in allowed_files:
        parent = Path(relative_file).parent
        while str(parent) != ".":
            allowed_directories.add(str(parent))
            parent = parent.parent
    for path in sorted(run_dir.rglob("*")):
        relative_path = str(path.relative_to(run_dir))
        parts = Path(relative_path).parts
        if ignore_transition_transaction and parts[0] == V39_FRONTIER_TRANSITION_TRANSACTION_DIRNAME:
            continue
        if ignore_scheduler_transaction and relative_path == V39_SCHEDULER_OPERATION_TRANSACTION_FILENAME:
            continue
        if ignore_reviewed_evidence_transaction and relative_path == REVIEWED_EVIDENCE_TRANSACTION_FILENAME:
            continue
        if path.is_symlink():
            errors.append(f"generic_run_tree_symlink_forbidden:{relative_path}")
            continue
        if path.is_dir():
            if relative_path not in allowed_directories:
                errors.append(f"generic_unexpected_directory:{relative_path}")
            continue
        if not path.is_file():
            errors.append(f"generic_run_tree_entry_must_be_regular:{relative_path}")
            continue
        if relative_path not in allowed_files:
            errors.append(f"generic_unexpected_file:{relative_path}")
        lowered_path = relative_path.lower()
        for token in forbidden_path_tokens:
            if token in lowered_path:
                errors.append(f"generic_target_specific_path_forbidden:{relative_path}:{token}")
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            errors.append(f"generic_run_file_must_be_utf8_text:{relative_path}:{exc}")
            continue
        lowered = text.lower()
        for pattern in GENERIC_FORBIDDEN_CONTENT_PATTERNS:
            if re.search(pattern, lowered):
                errors.append(f"generic_target_specific_content_forbidden:{relative_path}:{pattern}")
        for token in GENERIC_FORBIDDEN_SCHEMA_TOKENS:
            if token in lowered:
                errors.append(f"generic_worker_or_promotion_schema_forbidden:{relative_path}:{token}")



def _validate_bgs_audit_replicate_run(
    run_dir: Path,
    *,
    identity: ResolvedRunIdentity,
    _allow_legacy_frontier: bool = False,
    _ignore_migration_transaction: bool = False,
    _ignore_transition_transaction: bool = False,
    _ignore_scheduler_transaction: bool = False,
    _allow_incomplete_scheduler_operation: bool = False,
    _legacy_frontier_nodes_override: list[dict[str, Any]] | None = None,
    _profile_resolution_errors: list[str] | None = None,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.frontier_projection import _frontier_node_records, _historical_v38_prefix_counts, _validate_frontier_authority, _validate_historical_v38_ledger_prefixes, _validate_legacy_frontier_nodes
    from aipostdoc.audit.legacy.governance_validation import _validate_no_run_certificates, _validate_phase_templates, _validate_pilot_screening, _validate_protected_actions, _validate_repair_loop_policy, _validate_replay_adapter, _validate_state_machine
    from aipostdoc.audit.legacy.report_validation import _validate_implementation_manual, _validate_implementation_manual_markdown, _validate_report_blueprint, _validate_report_draft_scaffold, _validate_report_readiness, _validate_tool_design_traceability, _validate_tool_design_traceability_markdown
    from aipostdoc.audit.legacy.scheduler_validation import _validate_best_reconstructions, _validate_blockers, _validate_report_gate, _validate_scheduler_heartbeats, _validate_scheduler_operation_correlations, _validate_scheduler_progress
    from aipostdoc.audit.legacy.scientific_validation import _validate_candidate_family_registry, _validate_foundation_contract, _validate_foundation_workbench, _validate_hypothesis_nodes, _validate_objective_deltas, _validate_runtime_rungs, _validate_same_object_bridges, _validate_stop_checks
    from aipostdoc.audit.legacy.storage import _read_json, _read_jsonl, _validate_frontier_authority_file_types
    errors: list[str] = list(_profile_resolution_errors or [])
    checked_files: list[str] = []

    if not run_dir.exists() or not run_dir.is_dir():
        errors.append("run_dir_missing_or_not_directory")
        return _validation_payload(run_dir, errors, checked_files, identity=identity)

    _validate_frontier_authority_file_types(run_dir, errors)
    if identity.resolution_mode == "legacy_phase1_bgs_read_only":
        errors.extend(legacy_bgs_forbidden_addition_errors(run_dir))
    if errors:
        return _validation_payload(run_dir, errors, checked_files, identity=identity)

    if (
        not _ignore_migration_transaction
        and (run_dir / V39_FRONTIER_MIGRATION_TRANSACTION_DIRNAME).exists()
    ):
        errors.append("frontier_migration_recovery_required")
    if (
        not _ignore_transition_transaction
        and (run_dir / V39_FRONTIER_TRANSITION_TRANSACTION_DIRNAME).exists()
    ):
        errors.append("frontier_transition_recovery_required")
    if (
        not _ignore_scheduler_transaction
        and (run_dir / V39_SCHEDULER_OPERATION_TRANSACTION_FILENAME).exists()
    ):
        errors.append("scheduler_operation_recovery_required")

    for dirname in RUN_DIRECTORIES:
        if not (run_dir / dirname).is_dir():
            errors.append(f"missing_run_subdirectory:{dirname}")

    legacy_optional = {
        "frontier_definition_anchor.json",
        "frontier_transition_ledger.jsonl",
        "frontier_migration_ledger.jsonl",
    }
    for relative_path in REQUIRED_TOP_LEVEL_FILES:
        if _allow_legacy_frontier and relative_path in legacy_optional:
            continue
        path = run_dir / relative_path
        if not path.exists():
            errors.append(f"missing_required_file:{relative_path}")
        else:
            checked_files.append(relative_path)

    manifest = _read_json(run_dir / "run_manifest.json", errors)
    state = _read_json(run_dir / "controller_state.json", errors)
    report_gate = _read_json(run_dir / "report_gate.json", errors)
    gate_payload = _read_json(run_dir / "bgs_backtest_gates.json", errors)
    replay_adapter = _read_json(run_dir / "bgs_replay_adapter_manifest.json", errors)
    phase_templates = _read_json(run_dir / "phase_templates.json", errors)
    repair_loop_policy = _read_json(run_dir / "repair_loop_policy.json", errors)
    protected_actions = _read_json(run_dir / "protected_actions.json", errors)
    authorization_records = _read_jsonl(run_dir / "authorization_records.jsonl", errors)
    state_machine = _read_json(run_dir / "controller_state_machine.json", errors)
    pilot_screening = _read_json(run_dir / "pilot_screening_package.json", errors)
    no_run_certificates = _read_jsonl(run_dir / "candidate_no_run_certificates.jsonl", errors)
    report_blueprint = _read_json(run_dir / "human_report_blueprint.json", errors)
    report_readiness = _read_json(run_dir / "human_report_readiness.json", errors)
    tool_traceability = _read_json(run_dir / "tool_design_traceability.json", errors)
    implementation_manual = _read_json(run_dir / "tool_implementation_manual.json", errors)
    source_witnesses = _read_jsonl(run_dir / "source_witnesses.jsonl", errors)
    source_corpus_manifest = _read_json(run_dir / "source_corpus" / "corpus_manifest.json", errors)
    surfaces = _read_jsonl(run_dir / "object_surfaces.jsonl", errors)
    hypothesis_nodes = _read_jsonl(run_dir / "hypothesis_nodes.jsonl", errors)
    candidate_family_registry = _read_json(run_dir / "candidate_tree" / "candidate_family_registry.json", errors)
    runtime_rungs = _read_jsonl(run_dir / "runtime_rungs.jsonl", errors)
    same_object_bridges = _read_jsonl(run_dir / "same_object_bridges.jsonl", errors)
    objective_deltas = _read_jsonl(run_dir / "report_objective_deltas.jsonl", errors)
    frontier_nodes = (
        _read_jsonl(run_dir / "frontier_node_ledger.jsonl", errors)
        if _legacy_frontier_nodes_override is None
        else _legacy_frontier_nodes_override
    )
    if _allow_legacy_frontier:
        frontier_anchor: dict[str, Any] = {}
        frontier_transitions: list[dict[str, Any]] = []
        frontier_migrations: list[dict[str, Any]] = []
    else:
        frontier_anchor = _read_json(run_dir / "frontier_definition_anchor.json", errors)
        frontier_transitions = _read_jsonl(run_dir / "frontier_transition_ledger.jsonl", errors)
        frontier_migrations = _read_jsonl(run_dir / "frontier_migration_ledger.jsonl", errors)
    scheduler_progress = _read_jsonl(run_dir / "scheduler_progress_ledger.jsonl", errors)
    scheduler_heartbeats = _read_jsonl(run_dir / "scheduler_heartbeat.jsonl", errors)
    foundation_contract = _read_json(run_dir / "foundation_contract.json", errors)
    foundation_workbench = {
        relative_path: _read_json(run_dir / relative_path, errors)
        for relative_path in FOUNDATION_WORKBENCH_FILES
    }
    stop_checks = _read_jsonl(run_dir / "stop_checks.jsonl", errors)
    blockers = _read_jsonl(run_dir / "blocker_certificates.jsonl", errors)
    reconstructions = _read_jsonl(run_dir / "best_reconstruction_verdicts.jsonl", errors)

    close_record = (run_dir / "close_record.md").read_text(encoding="utf-8") if (run_dir / "close_record.md").exists() else ""
    report_scaffold = (
        (run_dir / "report" / "human_report_draft_scaffold.md").read_text(encoding="utf-8")
        if (run_dir / "report" / "human_report_draft_scaffold.md").exists()
        else ""
    )
    tool_traceability_text = (
        (run_dir / "report" / "tool_design_traceability.md").read_text(encoding="utf-8")
        if (run_dir / "report" / "tool_design_traceability.md").exists()
        else ""
    )
    implementation_manual_text = (
        (run_dir / "report" / "tool_implementation_manual.md").read_text(encoding="utf-8")
        if (run_dir / "report" / "tool_implementation_manual.md").exists()
        else ""
    )

    _validate_manifest(manifest, errors)
    _validate_state(state, errors)
    _validate_seed_artifacts(manifest, errors)
    _validate_source_witnesses(source_witnesses, manifest, errors)
    _validate_source_corpus_manifest(source_corpus_manifest, manifest, errors)
    _validate_nonclaims(manifest.get("nonclaim_boundary"), "run_manifest.nonclaim_boundary", errors)
    _validate_nonclaims(state.get("nonclaims"), "controller_state.nonclaims", errors)
    _validate_nonclaims(report_gate.get("nonclaims"), "report_gate.nonclaims", errors)
    for nonclaim in BGS_REQUIRED_NONCLAIMS:
        if nonclaim not in close_record:
            errors.append(f"close_record_missing_nonclaim:{nonclaim}")

    _validate_gates(gate_payload, errors)
    _validate_surfaces(surfaces, errors)
    _validate_hypothesis_nodes(hypothesis_nodes, errors)
    _validate_candidate_family_registry(candidate_family_registry, hypothesis_nodes, errors)
    _validate_runtime_rungs(runtime_rungs, errors)
    _validate_same_object_bridges(same_object_bridges, errors)
    _validate_objective_deltas(objective_deltas, errors)
    if _allow_legacy_frontier:
        _validate_legacy_frontier_nodes(frontier_nodes, errors)
    else:
        authority_identity = (
            identity if frontier_anchor.get("profile_binding") is not None else None
        )
        _validate_frontier_authority(
            run_dir,
            frontier_nodes,
            frontier_anchor,
            frontier_transitions,
            frontier_migrations,
            errors,
            identity=authority_identity,
            expected_definitions=(
                _frontier_node_records()
                if frontier_anchor.get("profile_binding") is not None
                else None
            ),
            state_machine=state_machine,
        )
    historical_stop_count, historical_scheduler_count, historical_heartbeat_count = (
        _historical_v38_prefix_counts(
        frontier_anchor,
        frontier_migrations,
        )
    )
    if _allow_legacy_frontier:
        historical_stop_count = len(stop_checks)
        historical_scheduler_count = len(scheduler_progress)
        historical_heartbeat_count = len(scheduler_heartbeats)
    elif frontier_anchor.get("origin") == "pre_v39_migration":
        _validate_historical_v38_ledger_prefixes(
            run_dir,
            frontier_anchor,
            frontier_migrations,
            stop_checks,
            scheduler_progress,
            scheduler_heartbeats,
            errors,
        )
    _validate_scheduler_progress(
        scheduler_progress,
        errors,
        historical_v38_prefix_count=historical_scheduler_count,
    )
    _validate_scheduler_heartbeats(
        scheduler_heartbeats,
        errors,
        historical_v38_prefix_count=historical_heartbeat_count,
    )
    _validate_foundation_contract(foundation_contract, errors)
    _validate_foundation_workbench(foundation_workbench, errors)
    _validate_stop_checks(
        stop_checks,
        errors,
        historical_v38_prefix_count=historical_stop_count,
    )
    if not _allow_incomplete_scheduler_operation:
        _validate_scheduler_operation_correlations(
            run_dir,
            scheduler_heartbeats,
            scheduler_progress,
            frontier_transitions,
            stop_checks,
            frontier_nodes,
            frontier_anchor,
            frontier_migrations,
            errors,
        )
    _validate_blockers(blockers, errors)
    _validate_best_reconstructions(reconstructions, errors)
    _validate_report_gate(report_gate, errors)
    _validate_replay_adapter(replay_adapter, errors)
    _validate_phase_templates(phase_templates, errors)
    _validate_repair_loop_policy(repair_loop_policy, errors)
    _validate_protected_actions(protected_actions, authorization_records, errors)
    _validate_state_machine(
        state_machine,
        errors,
        allow_legacy_endpoint_contract=_allow_legacy_frontier,
    )
    _validate_pilot_screening(pilot_screening, errors)
    _validate_no_run_certificates(no_run_certificates, errors)
    _validate_report_blueprint(report_blueprint, errors)
    _validate_report_readiness(report_readiness, errors)
    _validate_tool_design_traceability(tool_traceability, errors)
    _validate_implementation_manual(implementation_manual, errors)
    _validate_report_draft_scaffold(report_scaffold, errors)
    _validate_tool_design_traceability_markdown(tool_traceability_text, errors)
    _validate_implementation_manual_markdown(implementation_manual_text, errors)

    return _validation_payload(run_dir, errors, checked_files, identity=identity)



def _validation_payload(
    run_dir: Path,
    errors: list[str],
    checked_files: list[str],
    *,
    identity: ResolvedRunIdentity | None,
) -> dict[str, Any]:
    status = "accepted" if not errors else "blocked"
    profile_id = identity.profile.profile_id if identity is not None else None
    paper_id = identity.paper_id if identity is not None else None
    paper_title = identity.paper_title if identity is not None else None
    nonclaims = list(identity.profile.required_nonclaims) if identity is not None else []
    if profile_id == BGS_PROFILE_ID:
        nonclaims = list(BGS_REQUIRED_NONCLAIMS)
    return {
        "schema_version": AUDIT_REPLICATE_VALIDATION_SCHEMA_VERSION,
        "operation": "validate_audit_replicate_run",
        "artifact": str(run_dir),
        "profile_id": profile_id,
        "paper_id": paper_id,
        "paper_title": paper_title,
        "status": status,
        "accepted": status == "accepted",
        "errors": errors,
        "warnings": [],
        "summary": {
            "checked_file_count": len(checked_files),
            "checked_files": checked_files,
            "expected_verdict": BGS_BACKTEST_STATUS if profile_id == BGS_PROFILE_ID else None,
            "engineering_integrity": "accepted" if status == "accepted" else "blocked",
            "numerical_runtime_validity": "not_run",
            "scientific_interpretation": "not_established",
            "nonclaims_checked": nonclaims,
        },
    }



def _validate_manifest(manifest: dict[str, Any], errors: list[str]) -> None:
    if manifest.get("schema_version") != AUDIT_REPLICATE_RUN_MANIFEST_SCHEMA_VERSION:
        errors.append("run_manifest_bad_schema_version")
    if manifest.get("paper_id") != BGS_PAPER_ID:
        errors.append("run_manifest_paper_id_must_be_BGS")
    if manifest.get("mode") != "replay_backtest":
        errors.append("run_manifest_mode_must_be_replay_backtest")
    if manifest.get("expected_verdict") != BGS_BACKTEST_STATUS:
        errors.append("run_manifest_expected_verdict_mismatch")



def _validate_state(state: dict[str, Any], errors: list[str]) -> None:
    if state.get("schema_version") != AUDIT_REPLICATE_CONTROLLER_STATE_SCHEMA_VERSION:
        errors.append("controller_state_bad_schema_version")
    if state.get("paper_id") != BGS_PAPER_ID:
        errors.append("controller_state_paper_id_must_be_BGS")
    if state.get("expected_verdict") != BGS_BACKTEST_STATUS:
        errors.append("controller_state_expected_verdict_mismatch")



def _validate_seed_artifacts(manifest: dict[str, Any], errors: list[str]) -> None:
    records = manifest.get("seed_artifacts")
    if not isinstance(records, list):
        errors.append("run_manifest_seed_artifacts_must_be_list")
        return
    by_relative = {record.get("relative_path"): record for record in records if isinstance(record, dict)}
    for relative_path in BGS_REQUIRED_SEED_ARTIFACTS:
        record = by_relative.get(relative_path)
        if record is None:
            errors.append(f"missing_seed_artifact_record:{relative_path}")
            continue
        if not record.get("exists"):
            errors.append(f"missing_seed_artifact:{relative_path}")
        if record.get("artifact_mode") != "referenced":
            errors.append(f"seed_artifact_not_referenced:{relative_path}")
        _validate_local_provenance_fields(record, f"seed_artifact:{relative_path}", errors)



def _validate_source_witnesses(records: list[dict[str, Any]], manifest: dict[str, Any], errors: list[str]) -> None:
    seed_records = manifest.get("seed_artifacts")
    if not isinstance(seed_records, list):
        errors.append("source_witnesses_cannot_validate_without_seed_records")
        return
    seed_by_id = {record.get("artifact_id"): record for record in seed_records if isinstance(record, dict)}
    witness_by_id = {record.get("source_id"): record for record in records if isinstance(record, dict)}
    for artifact_id, seed_record in seed_by_id.items():
        witness = witness_by_id.get(artifact_id)
        if witness is None:
            errors.append(f"missing_source_witness_for_seed:{artifact_id}")
            continue
        for field in ("access_status", "hash_status", "sha256", "size_bytes"):
            if witness.get(field) != seed_record.get(field):
                errors.append(f"source_witness_{field}_mismatch:{artifact_id}")
        _validate_local_provenance_fields(witness, f"source_witness:{artifact_id}", errors)
    for source_id in witness_by_id:
        if source_id not in seed_by_id:
            errors.append(f"source_witness_unknown_seed_artifact:{source_id}")



def _validate_source_corpus_manifest(payload: dict[str, Any], manifest: dict[str, Any], errors: list[str]) -> None:
    if payload.get("schema_version") != AUDIT_REPLICATE_SOURCE_CORPUS_MANIFEST_SCHEMA_VERSION:
        errors.append("source_corpus_manifest_bad_schema_version")
    if payload.get("paper_id") != BGS_PAPER_ID:
        errors.append("source_corpus_manifest_paper_id_must_be_BGS")
    if payload.get("manifest_status") != "local_corpus_intake_scaffold_not_public_retrieval":
        errors.append("source_corpus_manifest_status_must_be_local_scaffold")
    if payload.get("artifact_mode") != "local_corpus_manifest_scaffold_not_source_capture":
        errors.append("source_corpus_manifest_bad_artifact_mode")
    if payload.get("source_witness_ledger") != "source_witnesses.jsonl":
        errors.append("source_corpus_manifest_missing_source_witness_ledger")
    _validate_nonclaims(payload.get("nonclaim_boundary"), "source_corpus_manifest.nonclaim_boundary", errors)

    seed_records = manifest.get("seed_artifacts")
    if not isinstance(seed_records, list):
        seed_records = []
    seed_ids = {
        record.get("artifact_id")
        for record in seed_records
        if isinstance(record, dict) and isinstance(record.get("artifact_id"), str)
    }
    witnesses = payload.get("seed_replay_witnesses")
    if not isinstance(witnesses, list):
        errors.append("source_corpus_manifest_seed_replay_witnesses_must_be_list")
        witnesses = []
    witness_ids = {
        witness.get("source_id")
        for witness in witnesses
        if isinstance(witness, dict) and isinstance(witness.get("source_id"), str)
    }
    for seed_id in seed_ids:
        if seed_id not in witness_ids:
            errors.append(f"source_corpus_manifest_missing_seed_witness:{seed_id}")
    for witness in witnesses:
        if not isinstance(witness, dict):
            errors.append("source_corpus_manifest_seed_witness_must_be_object")
            continue
        source_id = witness.get("source_id")
        if source_id not in seed_ids:
            errors.append(f"source_corpus_manifest_unknown_seed_witness:{source_id}")
        if witness.get("scope") != "BGS_D447_replay_seed_only":
            errors.append(f"source_corpus_manifest_seed_witness_bad_scope:{source_id}")
        does_not = witness.get("does_not_establish")
        if not isinstance(does_not, list):
            errors.append(f"source_corpus_manifest_seed_witness_does_not_establish_must_be_list:{source_id}")
            does_not = []
        for boundary in ("fresh_public_corpus_captured", "final_scientific_truth"):
            if boundary not in does_not:
                errors.append(f"source_corpus_manifest_seed_witness_missing_boundary:{source_id}:{boundary}")

    slots = payload.get("source_slots")
    if not isinstance(slots, list):
        errors.append("source_corpus_manifest_source_slots_must_be_list")
        slots = []
    slots_by_id = {
        slot.get("slot_id"): slot
        for slot in slots
        if isinstance(slot, dict) and isinstance(slot.get("slot_id"), str)
    }
    for slot_id in SOURCE_CORPUS_REQUIRED_SLOT_IDS:
        slot = slots_by_id.get(slot_id)
        if slot is None:
            errors.append(f"source_corpus_manifest_missing_slot:{slot_id}")
            continue
        if not isinstance(slot.get("description"), str) or not slot.get("description"):
            errors.append(f"source_corpus_manifest_slot_missing_description:{slot_id}")
        if not isinstance(slot.get("slot_status"), str) or not slot.get("slot_status"):
            errors.append(f"source_corpus_manifest_slot_missing_status:{slot_id}")
        if not isinstance(slot.get("required_evidence"), list) or not slot.get("required_evidence"):
            errors.append(f"source_corpus_manifest_slot_missing_required_evidence:{slot_id}")
        current_entries = slot.get("current_entries")
        if not isinstance(current_entries, list):
            errors.append(f"source_corpus_manifest_slot_current_entries_must_be_list:{slot_id}")
            current_entries = []
        if current_entries:
            errors.append(f"source_corpus_manifest_slot_must_remain_empty_without_retrieval:{slot_id}")
        if slot.get("claim_boundary") != "empty_slot_does_not_establish_source_capture_or_reading":
            errors.append(f"source_corpus_manifest_slot_bad_claim_boundary:{slot_id}")

    required_fields = payload.get("required_future_source_row_fields")
    if not isinstance(required_fields, list):
        errors.append("source_corpus_manifest_required_future_source_row_fields_must_be_list")
        required_fields = []
    for field in (
        "source_id",
        "stable_identifier_or_url",
        "local_path_or_access_record",
        "access_status",
        "hash_status",
        "role",
        "technical_sections_required",
        "limitations",
        "nonclaim_boundary",
    ):
        if field not in required_fields:
            errors.append(f"source_corpus_manifest_missing_required_future_field:{field}")

    blocked = payload.get("blocked_without_extra_authorization")
    if not isinstance(blocked, list):
        errors.append("source_corpus_manifest_blocked_without_authorization_must_be_list")
        blocked = []
    for action in ("bounded_public_retrieval", "run_dynare_runtime", "run_pydsge_runtime", "edit_source_model"):
        if action not in blocked:
            errors.append(f"source_corpus_manifest_missing_blocked_action:{action}")

    for text_field in ("allowed_claim", "forbidden_claim"):
        if not isinstance(payload.get(text_field), str) or not payload.get(text_field):
            errors.append(f"source_corpus_manifest_missing_{text_field}")
    forbidden_claim = payload.get("forbidden_claim")
    if isinstance(forbidden_claim, str):
        lowered = forbidden_claim.lower()
        for phrase in ("does not capture", "final scientific truth"):
            if phrase not in lowered:
                errors.append(f"source_corpus_manifest_forbidden_claim_missing_boundary:{phrase}")



def _validate_local_provenance_fields(record: dict[str, Any], label: str, errors: list[str]) -> None:
    exists = record.get("exists")
    if exists is None:
        exists = record.get("artifact_mode") == "referenced"
    if exists:
        if record.get("access_status") != "local_file_present":
            errors.append(f"{label}_access_status_must_be_local_file_present")
        if record.get("hash_status") != "sha256_computed":
            errors.append(f"{label}_hash_status_must_be_sha256_computed")
        sha256 = record.get("sha256")
        if not isinstance(sha256, str) or len(sha256) != 64 or not all(char in "0123456789abcdef" for char in sha256):
            errors.append(f"{label}_sha256_must_be_64_hex_chars")
        size_bytes = record.get("size_bytes")
        if not isinstance(size_bytes, int) or size_bytes <= 0:
            errors.append(f"{label}_size_bytes_must_be_positive_int")
    else:
        if record.get("access_status") != "local_file_missing":
            errors.append(f"{label}_access_status_must_be_local_file_missing")
        if record.get("hash_status") != "unavailable_missing":
            errors.append(f"{label}_hash_status_must_be_unavailable_missing")
        if record.get("sha256") is not None:
            errors.append(f"{label}_sha256_must_be_null_when_missing")
        if record.get("size_bytes") is not None:
            errors.append(f"{label}_size_bytes_must_be_null_when_missing")



def _validate_nonclaims(value: Any, label: str, errors: list[str]) -> None:
    _validate_required_nonclaims(value, BGS_REQUIRED_NONCLAIMS, label, errors)



def _validate_required_nonclaims(
    value: Any,
    required_nonclaims: tuple[str, ...] | list[str],
    label: str,
    errors: list[str],
) -> None:
    if not isinstance(value, list):
        errors.append(f"{label}_must_be_list")
        return
    for nonclaim in required_nonclaims:
        if nonclaim not in value:
            errors.append(f"{label}_missing:{nonclaim}")



def _validate_gates(payload: dict[str, Any], errors: list[str]) -> None:
    gates = payload.get("gates")
    if not isinstance(gates, list):
        errors.append("bgs_backtest_gates_missing_gates_list")
        return
    by_id = {gate.get("gate_id"): gate for gate in gates if isinstance(gate, dict)}
    for gate_id, _title in BGS_GATES:
        gate = by_id.get(gate_id)
        if gate is None:
            errors.append(f"missing_bgs_gate:{gate_id}")
            continue
        if gate.get("status") != "accepted":
            errors.append(f"bgs_gate_not_accepted:{gate_id}")



def _validate_surfaces(records: list[dict[str, Any]], errors: list[str]) -> None:
    restricted = [
        record
        for record in records
        if record.get("surface_name") == "active-lambda paper-shadow"
        and record.get("surface_status") == "restricted_surface_of_record"
    ]
    if not restricted:
        errors.append("missing_restricted_active_lambda_surface")
        return
    forbidden = restricted[0].get("forbidden_conclusions", [])
    if "final_full_BGS_model" not in forbidden:
        errors.append("restricted_surface_missing_final_full_BGS_forbidden_conclusion")



__all__ = (
    "validate_audit_replicate_run",
    "_validate_generic_audit_replicate_run",
    "_validate_generic_manifest",
    "_validate_generic_state",
    "_validate_generic_intake",
    "_validate_generic_protected_actions",
    "_validate_identity_fields",
    "_safe_run_relative_file_token",
    "_generic_allowed_run_files",
    "_validate_generic_run_tree_boundaries",
    "_validate_bgs_audit_replicate_run",
    "_validation_payload",
    "_validate_manifest",
    "_validate_state",
    "_validate_seed_artifacts",
    "_validate_source_witnesses",
    "_validate_source_corpus_manifest",
    "_validate_local_provenance_fields",
    "_validate_nonclaims",
    "_validate_required_nonclaims",
    "_validate_gates",
    "_validate_surfaces",
)
