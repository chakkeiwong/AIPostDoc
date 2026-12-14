from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

from aipostdoc import REPO_ROOT
from aipostdoc.audit_replicate_profiles import BGS_EXPLICIT_CONTROLLER_VERSION, BGS_PROFILE_ID, GENERIC_PROFILE_ID, GENERIC_SCIENTIFIC_LEDGER_FILES, ResolvedRunIdentity, resolve_initialization_profile

from aipostdoc.audit.legacy.constants import (
    AUDIT_REPLICATE_CONTROLLER_STATE_SCHEMA_VERSION,
    AUDIT_REPLICATE_FRONTIER_CLOSE_GATE_SCHEMA_VERSION,
    AUDIT_REPLICATE_FRONTIER_NODE_SCHEMA_VERSION,
    AUDIT_REPLICATE_GENERIC_CONTROLLER_VERSION,
    AUDIT_REPLICATE_GENERIC_INTAKE_SCHEMA_VERSION,
    AUDIT_REPLICATE_INIT_SCHEMA_VERSION,
    AUDIT_REPLICATE_PROTECTED_ACTIONS_SCHEMA_VERSION,
    AUDIT_REPLICATE_RUN_MANIFEST_SCHEMA_VERSION,
    AUDIT_REPLICATE_SOURCE_CORPUS_MANIFEST_SCHEMA_VERSION,
    AUDIT_REPLICATE_STATE_MACHINE_SCHEMA_VERSION,
    BGS_ACTIVE_MILESTONE_ID,
    BGS_BACKTEST_STATUS,
    BGS_GATES,
    BGS_PAPER_ID,
    BGS_REQUIRED_NONCLAIMS,
    BGS_REQUIRED_SEED_ARTIFACTS,
    GENERIC_FRONTIER_CLOSE_GATE_ID,
    GENERIC_FRONTIER_EVIDENCE_PATH,
    GENERIC_FRONTIER_NODE_ID,
    GENERIC_PROTECTED_ACTION_IDS,
    GENERIC_SAFE_LOCAL_ACTION_IDS,
    REVIEWED_EVIDENCE_REPLAY_MODE,
    REVIEWED_EVIDENCE_REPLAY_NONCLAIMS,
    RUN_DIRECTORIES,
)


def default_bgs_seed_root(repo_root: Path | None = None) -> Path:
    root = repo_root or REPO_ROOT
    return root / "docs" / "AIpostdoc" / "finalBGS" / "archive" / "2026_08_12"



def initialize_audit_replicate_run(
    output_dir: Path,
    *,
    legacy_paper: str | None = None,
    profile_id: str | None = None,
    paper_id: str | None = None,
    paper_title: str | None = None,
    seed_root: Path | None = None,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _frontier_mutation_lock
    try:
        identity = resolve_initialization_profile(
            legacy_paper=legacy_paper,
            profile_id=profile_id,
            paper_id=paper_id,
            paper_title=paper_title,
        )
    except ValueError as exc:
        return _initialization_error_payload(output_dir, str(exc))
    if seed_root is not None:
        if identity.profile.profile_id != BGS_PROFILE_ID:
            return _initialization_error_payload(output_dir, "generic_profile_forbids_seed_root")
    try:
        _ensure_initialization_lock_parent(output_dir)
        with _frontier_mutation_lock(output_dir):
            if identity.profile.profile_id == BGS_PROFILE_ID:
                result = _initialize_bgs_backtest_run_locked(
                    output_dir,
                    seed_root=seed_root,
                )
                result["profile_id"] = BGS_PROFILE_ID
                result["paper_title"] = identity.paper_title
                return result
            return _initialize_generic_audit_replicate_run_locked(
                output_dir,
                identity=identity,
            )
    except OSError as exc:
        return _initialization_error_payload(
            output_dir,
            f"frontier_mutation_lock_failed:{exc}",
        )



def initialize_bgs_backtest_run(output_dir: Path, *, seed_root: Path | None = None) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _frontier_mutation_lock
    try:
        _ensure_initialization_lock_parent(output_dir)
        with _frontier_mutation_lock(output_dir):
            return _initialize_bgs_backtest_run_locked(output_dir, seed_root=seed_root)
    except OSError as exc:
        return _initialization_error_payload(
            output_dir,
            f"frontier_mutation_lock_failed:{exc}",
        )



def _initialize_bgs_backtest_run_locked(
    output_dir: Path,
    *,
    seed_root: Path | None = None,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.artifacts import _candidate_family_registry_payload, _hypothesis_node_records, _object_surface_records
    from aipostdoc.audit.legacy.frontier_projection import _frontier_definition_anchor_payload, _frontier_node_records
    from aipostdoc.audit.legacy.report_artifacts import _bgs_backtest_gates, _human_report_blueprint_payload, _human_report_draft_scaffold_text, _human_report_readiness_payload, _implementation_manual_markdown, _implementation_manual_payload, _report_gate, _tool_design_traceability_markdown, _tool_design_traceability_payload
    from aipostdoc.audit.legacy.scientific_artifacts import _authorization_record_rows, _best_reconstruction_records, _bgs_replay_adapter_manifest, _blocker_certificate_records, _foundation_contract_payload, _phase_templates_payload, _pilot_screening_payload, _protected_actions_payload, _repair_loop_policy_payload, _runtime_rung_records, _same_object_bridge_records, _state_machine_payload, _validation_rung_records, _write_foundation_workbench_files
    from aipostdoc.audit.legacy.storage import _write_json, _write_jsonl, _write_text
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    destination_error = _initialization_destination_error(output_dir)
    if destination_error is not None:
        return _initialization_error_payload(output_dir, destination_error)
    seed_root = seed_root or default_bgs_seed_root()
    output_dir.mkdir(parents=True, exist_ok=True)
    for dirname in RUN_DIRECTORIES:
        (output_dir / dirname).mkdir(exist_ok=True)

    seed_records = _seed_artifact_records(seed_root)
    frontier_nodes = _frontier_node_records()
    source_witnesses = _source_witness_records(seed_records)
    identity = _bgs_explicit_identity()
    _write_json(
        output_dir / "run_manifest.json",
        {
            **_run_manifest(output_dir, seed_root, seed_records),
            **_identity_fields(identity),
            "controller_version": BGS_EXPLICIT_CONTROLLER_VERSION,
        },
    )
    _write_json(
        output_dir / "controller_state.json",
        {**_controller_state(output_dir, seed_records), **_identity_fields(identity)},
    )
    _write_text(output_dir / "evidence_contract.md", _evidence_contract_text())
    _write_text(output_dir / "phase_ledger.md", _phase_ledger_text())
    _write_jsonl(output_dir / "source_witnesses.jsonl", source_witnesses)
    _write_json(output_dir / "source_corpus" / "corpus_manifest.json", _source_corpus_manifest_payload(seed_records))
    _write_jsonl(output_dir / "object_surfaces.jsonl", _object_surface_records())
    _write_jsonl(output_dir / "hypothesis_nodes.jsonl", _hypothesis_node_records())
    _write_json(output_dir / "candidate_tree" / "candidate_family_registry.json", _candidate_family_registry_payload())
    _write_jsonl(output_dir / "runtime_rungs.jsonl", _runtime_rung_records())
    _write_jsonl(output_dir / "validation_rungs.jsonl", _validation_rung_records())
    _write_jsonl(output_dir / "same_object_bridges.jsonl", _same_object_bridge_records())
    _write_json(output_dir / "foundation_contract.json", _foundation_contract_payload())
    _write_foundation_workbench_files(output_dir)
    _write_jsonl(output_dir / "blocker_certificates.jsonl", _blocker_certificate_records())
    _write_jsonl(output_dir / "best_reconstruction_verdicts.jsonl", _best_reconstruction_records())
    _write_jsonl(output_dir / "frontier_node_ledger.jsonl", frontier_nodes)
    state_machine = _state_machine_payload()
    _write_json(
        output_dir / "frontier_definition_anchor.json",
        _frontier_definition_anchor_payload(
            frontier_nodes,
            identity=identity,
            state_machine=state_machine,
        ),
    )
    _write_jsonl(output_dir / "frontier_transition_ledger.jsonl", [])
    _write_jsonl(output_dir / "frontier_migration_ledger.jsonl", [])
    _write_jsonl(output_dir / "scheduler_progress_ledger.jsonl", [])
    _write_jsonl(output_dir / "scheduler_heartbeat.jsonl", [])
    _write_json(output_dir / "bgs_replay_adapter_manifest.json", _bgs_replay_adapter_manifest())
    _write_json(output_dir / "phase_templates.json", _phase_templates_payload())
    _write_json(output_dir / "repair_loop_policy.json", _repair_loop_policy_payload())
    _write_json(output_dir / "protected_actions.json", _protected_actions_payload())
    _write_jsonl(output_dir / "authorization_records.jsonl", _authorization_record_rows())
    _write_json(output_dir / "controller_state_machine.json", state_machine)
    _write_json(output_dir / "pilot_screening_package.json", _pilot_screening_payload())
    _write_jsonl(output_dir / "candidate_no_run_certificates.jsonl", [])
    _write_json(output_dir / "human_report_blueprint.json", _human_report_blueprint_payload())
    _write_json(output_dir / "human_report_readiness.json", _human_report_readiness_payload(output_dir))
    _write_json(output_dir / "tool_design_traceability.json", _tool_design_traceability_payload())
    _write_json(output_dir / "tool_implementation_manual.json", _implementation_manual_payload())
    _write_jsonl(output_dir / "stop_checks.jsonl", [])
    _write_jsonl(output_dir / "report_objective_deltas.jsonl", [])
    _write_text(output_dir / "report" / "tool_design_traceability.md", _tool_design_traceability_markdown())
    _write_text(output_dir / "report" / "tool_implementation_manual.md", _implementation_manual_markdown())
    _write_text(output_dir / "report" / "human_report_draft_scaffold.md", _human_report_draft_scaffold_text(output_dir))
    _write_json(output_dir / "report_gate.json", _report_gate())
    _write_json(output_dir / "bgs_backtest_gates.json", _bgs_backtest_gates(seed_records))
    _write_text(output_dir / "close_record.md", _close_record_text())

    validation = validate_audit_replicate_run(output_dir)
    return {
        "schema_version": AUDIT_REPLICATE_INIT_SCHEMA_VERSION,
        "operation": "audit_replicate_init",
        "profile_id": BGS_PROFILE_ID,
        "paper_id": BGS_PAPER_ID,
        "paper_title": identity.paper_title,
        "run_dir": str(output_dir),
        "seed_root": str(seed_root),
        "status": validation["status"],
        "accepted": validation["accepted"],
        "validation": validation,
        "nonclaims": list(BGS_REQUIRED_NONCLAIMS),
    }



def initialize_generic_audit_replicate_run(
    output_dir: Path,
    *,
    identity: ResolvedRunIdentity,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _frontier_mutation_lock
    if identity.profile.profile_id != GENERIC_PROFILE_ID:
        return _initialization_error_payload(output_dir, "generic_initializer_requires_generic_profile")
    try:
        _ensure_initialization_lock_parent(output_dir)
        with _frontier_mutation_lock(output_dir):
            return _initialize_generic_audit_replicate_run_locked(
                output_dir,
                identity=identity,
            )
    except OSError as exc:
        return _initialization_error_payload(
            output_dir,
            f"frontier_mutation_lock_failed:{exc}",
        )



def _initialize_generic_audit_replicate_run_locked(
    output_dir: Path,
    *,
    identity: ResolvedRunIdentity,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.frontier_projection import _frontier_definition_anchor_payload
    from aipostdoc.audit.legacy.storage import _write_json, _write_jsonl, _write_text
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    destination_error = _initialization_destination_error(output_dir)
    if destination_error is not None:
        return _initialization_error_payload(output_dir, destination_error)

    output_dir.mkdir(parents=True, exist_ok=True)
    for dirname in identity.profile.required_directories:
        (output_dir / dirname).mkdir(exist_ok=True)

    state_machine = _generic_state_machine_payload(identity)
    frontier_nodes = _generic_frontier_node_records(identity)
    _write_json(output_dir / "run_manifest.json", _generic_run_manifest(output_dir, identity))
    _write_json(output_dir / "controller_state.json", _generic_controller_state(output_dir, identity))
    _write_text(output_dir / "evidence_contract.md", _generic_evidence_contract_text(identity))
    _write_text(output_dir / "phase_ledger.md", _generic_phase_ledger_text(identity))
    _write_json(
        output_dir / "source_corpus" / "intake_scaffold.json",
        _generic_intake_scaffold(identity),
    )
    for relative_path in GENERIC_SCIENTIFIC_LEDGER_FILES:
        _write_jsonl(output_dir / relative_path, [])
    _write_jsonl(output_dir / "frontier_node_ledger.jsonl", frontier_nodes)
    _write_json(
        output_dir / "frontier_definition_anchor.json",
        _frontier_definition_anchor_payload(
            frontier_nodes,
            identity=identity,
            state_machine=state_machine,
        ),
    )
    for relative_path in (
        "frontier_transition_ledger.jsonl",
        "frontier_migration_ledger.jsonl",
        "scheduler_progress_ledger.jsonl",
        "scheduler_heartbeat.jsonl",
        "stop_checks.jsonl",
        "authorization_records.jsonl",
    ):
        _write_jsonl(output_dir / relative_path, [])
    _write_json(output_dir / "protected_actions.json", _generic_protected_actions_payload(identity))
    _write_json(output_dir / "controller_state_machine.json", state_machine)

    validation = validate_audit_replicate_run(output_dir)
    return {
        "schema_version": AUDIT_REPLICATE_INIT_SCHEMA_VERSION,
        "operation": "audit_replicate_init",
        "profile_id": identity.profile.profile_id,
        "paper_id": identity.paper_id,
        "paper_title": identity.paper_title,
        "run_dir": str(output_dir),
        "status": validation["status"],
        "accepted": validation["accepted"],
        "validation": validation,
        "nonclaims": list(identity.profile.required_nonclaims),
    }



def _initialization_error_payload(output_dir: Path, error: str) -> dict[str, Any]:
    return {
        "schema_version": AUDIT_REPLICATE_INIT_SCHEMA_VERSION,
        "operation": "audit_replicate_init",
        "profile_id": None,
        "paper_id": None,
        "paper_title": None,
        "run_dir": str(output_dir),
        "status": "blocked",
        "accepted": False,
        "errors": [error],
        "nonclaims": [],
    }



def _ensure_initialization_lock_parent(output_dir: Path) -> None:
    from aipostdoc.audit.legacy.storage import _frontier_mutation_lock_path
    if output_dir.is_symlink():
        raise OSError("frontier_run_directory_must_not_be_symlink")
    lock_parent = _frontier_mutation_lock_path(output_dir).parent
    if not lock_parent.exists():
        lock_parent.mkdir(parents=True, exist_ok=True)



def _initialization_destination_error(output_dir: Path) -> str | None:
    if output_dir.is_symlink() or (output_dir.exists() and not output_dir.is_dir()):
        return "output_path_must_be_new_or_empty_directory"
    if output_dir.exists() and any(output_dir.iterdir()):
        return "output_directory_must_be_empty"
    return None



def _bgs_explicit_identity() -> ResolvedRunIdentity:
    return resolve_initialization_profile(
        legacy_paper=None,
        profile_id=BGS_PROFILE_ID,
        paper_id=None,
        paper_title=None,
    )



def _bgs_legacy_identity() -> ResolvedRunIdentity:
    explicit = _bgs_explicit_identity()
    return ResolvedRunIdentity(
        profile=explicit.profile,
        paper_id=explicit.paper_id,
        paper_title=explicit.paper_title,
        resolution_mode="legacy_phase1_bgs_read_only",
    )



def _identity_fields(identity: ResolvedRunIdentity) -> dict[str, str]:
    return {
        "profile_id": identity.profile.profile_id,
        "paper_id": identity.paper_id,
        "paper_title": identity.paper_title,
    }



def _generic_run_manifest(
    output_dir: Path,
    identity: ResolvedRunIdentity,
    *,
    replay_request: dict[str, Any] | None = None,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _json_bytes
    payload = {
        "schema_version": AUDIT_REPLICATE_RUN_MANIFEST_SCHEMA_VERSION,
        **_identity_fields(identity),
        "run_id": output_dir.name,
        "mode": "target_neutral_intake",
        "controller_version": AUDIT_REPLICATE_GENERIC_CONTROLLER_VERSION,
        "output_dir": str(output_dir),
        "intake_status": "empty_target_neutral_scaffold",
        "seed_artifacts": [],
        "accepted_scientific_gates": [],
        "nonclaim_boundary": list(identity.profile.required_nonclaims),
        "forbidden_actions": [
            "worker_output_ingestion",
            "public_or_private_retrieval",
            "scientific_runtime",
            "model_or_data_authoring",
            "report_or_close_claim",
            "scientific_truth_claim",
            "product_readiness_claim",
        ],
    }
    if replay_request is not None:
        payload.update(
            {
                "mode": REVIEWED_EVIDENCE_REPLAY_MODE,
                "intake_status": "reviewed_evidence_replay_complete_with_limits",
                "replay_request_sha256": hashlib.sha256(
                    _json_bytes(replay_request)
                ).hexdigest(),
                "replay_nonclaims": list(REVIEWED_EVIDENCE_REPLAY_NONCLAIMS),
            }
        )
    return payload



def _generic_controller_state(
    output_dir: Path,
    identity: ResolvedRunIdentity,
    *,
    replay_request: dict[str, Any] | None = None,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _json_bytes
    payload = {
        "schema_version": AUDIT_REPLICATE_CONTROLLER_STATE_SCHEMA_VERSION,
        **_identity_fields(identity),
        "run_id": output_dir.name,
        "status": "initialized_target_neutral_intake",
        "active_phase": "target_neutral_intake_and_scope",
        "current_gate": "intake_and_scope_gate",
        "next_frontier": GENERIC_FRONTIER_NODE_ID,
        "accepted_scientific_gates": [],
        "scientific_status": "no_scientific_evidence_at_initialization",
        "report_status": "not_started",
        "close_status": "not_closed",
        "nonclaims": list(identity.profile.required_nonclaims),
    }
    if replay_request is not None:
        payload.update(
            {
                "status": "reviewed_evidence_replay_complete_with_limits",
                "active_phase": "reviewed_evidence_replay_complete",
                "current_gate": "reviewed_evidence_replay_close_gate",
                "next_frontier": None,
                "scientific_status": "not_established_by_replay",
                "report_status": "preexisting_report_bound_not_controller_authored",
                "close_status": "limited_replay_close",
                "replay_request_sha256": hashlib.sha256(
                    _json_bytes(replay_request)
                ).hexdigest(),
                "replay_nonclaims": list(REVIEWED_EVIDENCE_REPLAY_NONCLAIMS),
            }
        )
    return payload



def _generic_intake_scaffold(identity: ResolvedRunIdentity) -> dict[str, Any]:
    return {
        "schema_version": AUDIT_REPLICATE_GENERIC_INTAKE_SCHEMA_VERSION,
        **_identity_fields(identity),
        "intake_status": "empty_target_neutral_scaffold",
        "evidence_contract_status": "present_before_research_action",
        "source_records": [],
        "accepted_gate_ids": [],
        "blocker_certificates": [],
        "reconstruction_verdicts": [],
        "artifact_mode": "local_identity_and_intake_scaffold_not_scientific_evidence",
        "nonclaim_boundary": list(identity.profile.required_nonclaims),
    }



def _generic_evidence_contract_text(identity: ResolvedRunIdentity) -> str:
    return f"""# Target-Neutral Intake Evidence Contract

Profile: `{identity.profile.profile_id}`
Paper ID: `{identity.paper_id}`
Title: `{identity.paper_title}`

Engineering question: Can this explicit identity initialize, validate, report status, resume, and preserve frontier authority without inherited target-specific scientific state?

Exact baseline: the reviewed Phase 1 controller authority contract, with no scientific evidence transferred into this run.

Primary pass criterion: identity coherence, an open typed intake frontier, empty scientific ledgers, and fail-closed protected actions.

Veto diagnostics: target-specific state leakage, accepted scientific gates, blocker or reconstruction prepopulation, report or close claims, profile mutation, or invalid frontier authority.

Explanatory only: file counts, schema counts, and command duration.

Not concluded: arbitrary-paper support, source understanding, scientific validity, exact replication, worker safety, runtime readiness, report quality, or product readiness.
"""



def _generic_phase_ledger_text(identity: ResolvedRunIdentity) -> str:
    return f"""# Target-Neutral Phase Ledger

1. explicit_profile_resolution: `{identity.profile.profile_id}`.
2. target_identity_recorded: `{identity.paper_id}`.
3. intake_and_scope_gate: open; no scientific evidence accepted.

No worker output, retrieval, scientific runtime, model/data authoring, report, close, or scientific claim was authorized or produced.
"""



def _generic_frontier_node_records(identity: ResolvedRunIdentity) -> list[dict[str, Any]]:
    required_fields = [
        "schema_version",
        "node_id",
        "close_gate_id",
        "intake_contract_reviewed",
        "identity_scope_confirmed",
        "protected_boundaries_confirmed",
        "nonclaim_boundary",
    ]
    expected_evidence = {
        "schema_version": "audit_replicate_generic_intake_close_evidence.v1",
        "node_id": GENERIC_FRONTIER_NODE_ID,
        "close_gate_id": GENERIC_FRONTIER_CLOSE_GATE_ID,
        "intake_contract_reviewed": True,
        "identity_scope_confirmed": True,
        "protected_boundaries_confirmed": True,
        "nonclaim_boundary": list(identity.profile.required_nonclaims),
    }
    close_gate = {
        "schema_version": AUDIT_REPLICATE_FRONTIER_CLOSE_GATE_SCHEMA_VERSION,
        "gate_id": GENERIC_FRONTIER_CLOSE_GATE_ID,
        "node_id": GENERIC_FRONTIER_NODE_ID,
        "required_artifacts": [
            {
                "role": "target_neutral_intake_scope_close_evidence",
                "path": GENERIC_FRONTIER_EVIDENCE_PATH,
                "validators": [
                    {"validator_id": "nonempty_file", "inputs": {}},
                    {
                        "validator_id": "json_object_required_fields",
                        "inputs": {"required_fields": required_fields},
                    },
                    {
                        "validator_id": "json_fields_equal",
                        "inputs": {"expected_fields": expected_evidence},
                    },
                    {
                        "validator_id": "json_object_exact_fields",
                        "inputs": {"expected_fields": expected_evidence},
                    },
                ],
            }
        ],
        "acceptance_conditions": [
            "manifest_matches_profile_bound_identity",
            "controller_recomputes_size_sha256_and_all_validators",
            "no_scientific_gate_or_report_claim_is_created",
        ],
        "nonclaim_boundary": list(identity.profile.required_nonclaims),
    }
    return [
        {
            "schema_version": AUDIT_REPLICATE_FRONTIER_NODE_SCHEMA_VERSION,
            "paper_id": identity.paper_id,
            "node_id": GENERIC_FRONTIER_NODE_ID,
            "node_type": "safe_local",
            "status": "open",
            "priority": 10,
            "target_phase": "intake_and_scope_gate",
            "claim_class": "local_target_neutral_control_substrate",
            "description": "Confirm the explicit target identity, evidence contract, scope, and protected boundaries before any research action.",
            "source_or_reason": "The target has identity metadata but no accepted source, scientific, runtime, or report evidence.",
            "required_artifact": GENERIC_FRONTIER_EVIDENCE_PATH,
            "close_condition": "Controller-validated intake and scope evidence satisfies the immutable typed close gate.",
            "next_action": "Continue local intake and scope work without crossing retrieval, runtime, worker, or claim boundaries.",
            "protected_action": "",
            "close_gate": close_gate,
            "stop_effect": "counts_as_safe_work",
            "artifact_mode": "local_frontier_node_record_not_live_scheduler",
            "nonclaim_boundary": list(identity.profile.required_nonclaims),
        }
    ]



def _generic_state_machine_payload(identity: ResolvedRunIdentity) -> dict[str, Any]:
    return {
        "schema_version": AUDIT_REPLICATE_STATE_MACHINE_SCHEMA_VERSION,
        **_identity_fields(identity),
        "machine_status": "target_neutral_intake_control_substrate_only",
        "gate_sequence": ["intake_and_scope_gate"],
        "frontier_definition_ids": [GENERIC_FRONTIER_NODE_ID],
        "transition_authority": "profile_bound_anchor_plus_append_only_validated_transitions",
        "endpoint_policy": "caller_declared_endpoint_passage_is_not_authority",
        "scheduler_policy": "durable_correlated_local_scheduler_journal_only",
        "protected_action_boundary": "retrieval_runtime_worker_model_data_publication_and_claim_actions_require_separate_authority",
        "worker_output_schema_status": "absent_and_not_authorized",
        "report_and_close_status": "not_started_and_not_claimed",
        "nonclaim_boundary": list(identity.profile.required_nonclaims),
    }



def _generic_protected_actions_payload(identity: ResolvedRunIdentity) -> dict[str, Any]:
    actions = []
    for action_id in GENERIC_SAFE_LOCAL_ACTION_IDS:
        actions.append(
            {
                "action_id": action_id,
                "action_class": "safe_local_control",
                "default_allowed_without_explicit_authorization": True,
                "requires_explicit_authorization": False,
                "authorization_boundary": "none_for_local_control",
                "allowed_scope": ["read_or_write_profile_bound_local_control_state"],
                "forbidden_scope": [
                    "worker_output_ingestion",
                    "retrieval_or_scientific_runtime",
                    "model_data_report_or_claim_authoring",
                ],
                "nonclaim_boundary": list(identity.profile.required_nonclaims),
            }
        )
    for action_id in GENERIC_PROTECTED_ACTION_IDS:
        actions.append(
            {
                "action_id": action_id,
                "action_class": "protected_external_runtime_or_claim_boundary",
                "default_allowed_without_explicit_authorization": False,
                "requires_explicit_authorization": True,
                "authorization_boundary": action_id,
                "allowed_scope": [],
                "forbidden_scope_without_authorization": [action_id],
                "nonclaim_boundary": list(identity.profile.required_nonclaims),
            }
        )
    return {
        "schema_version": AUDIT_REPLICATE_PROTECTED_ACTIONS_SCHEMA_VERSION,
        **_identity_fields(identity),
        "policy_id": "audit_replicate_generic_protected_action_surface_v1",
        "policy_status": "local_target_neutral_authorization_surface_only",
        "actions": actions,
        "nonclaim_boundary": list(identity.profile.required_nonclaims),
    }



def _run_manifest(output_dir: Path, seed_root: Path, seed_records: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "schema_version": AUDIT_REPLICATE_RUN_MANIFEST_SCHEMA_VERSION,
        "paper_id": BGS_PAPER_ID,
        "paper_title": "A Structural Investigation of Quantitative Easing",
        "run_id": output_dir.name,
        "mode": "replay_backtest",
        "controller_version": "audit_replicate_skeleton.v1",
        "corpus_dir": str(seed_root),
        "output_dir": str(output_dir),
        "active_milestone_id": BGS_ACTIVE_MILESTONE_ID,
        "expected_verdict": BGS_BACKTEST_STATUS,
        "seed_artifacts": seed_records,
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        "forbidden_actions": [
            "run_pydsge",
            "run_dynare",
            "run_mcmc",
            "edit_source_yaml",
            "edit_source_data",
            "claim_product_readiness",
            "claim_final_BGS_truth",
        ],
    }



def _controller_state(output_dir: Path, seed_records: list[dict[str, Any]]) -> dict[str, Any]:
    current_gate = _initial_current_gate(seed_records)
    next_frontier = (
        "phase24_replay_adapter_mapping"
        if current_gate == BGS_GATES[-1][0] and all(record["exists"] for record in seed_records)
        else "repair_seed_package_before_replay_validation"
    )
    return {
        "schema_version": AUDIT_REPLICATE_CONTROLLER_STATE_SCHEMA_VERSION,
        "paper_id": BGS_PAPER_ID,
        "run_id": output_dir.name,
        "status": "initialized_replay_backtest",
        "active_phase": "bgs_backtest_replay_validation",
        "active_milestone_id": BGS_ACTIVE_MILESTONE_ID,
        "current_gate": current_gate,
        "expected_verdict": BGS_BACKTEST_STATUS,
        "next_frontier": next_frontier,
        "nonclaims": list(BGS_REQUIRED_NONCLAIMS),
    }



def _initial_current_gate(seed_records: list[dict[str, Any]]) -> str:
    if all(record["exists"] for record in seed_records):
        return BGS_GATES[-1][0]
    return BGS_GATES[0][0]



def _seed_artifact_records(seed_root: Path) -> list[dict[str, Any]]:
    from aipostdoc.audit.legacy.storage import _file_sha256
    records = []
    for relative_path in BGS_REQUIRED_SEED_ARTIFACTS:
        path = seed_root / relative_path
        exists = path.exists()
        records.append(
            {
                "artifact_id": relative_path.replace(".", "_").replace("-", "_"),
                "relative_path": relative_path,
                "path": str(path),
                "artifact_mode": "referenced" if exists else "missing_with_blocker",
                "exists": exists,
                "witness_role": _seed_witness_role(relative_path),
                "access_status": "local_file_present" if exists else "local_file_missing",
                "hash_status": "sha256_computed" if exists else "unavailable_missing",
                "sha256": _file_sha256(path) if exists else None,
                "size_bytes": path.stat().st_size if exists else None,
            }
        )
    return records



def _seed_witness_role(relative_path: str) -> str:
    if relative_path.endswith(".pdf") or relative_path.endswith(".tex") or relative_path.endswith("_pdf_text.txt"):
        return "committee_report_seed"
    if "close_record" in relative_path:
        return "close_record_seed"
    if "senior_pi_readout" in relative_path:
        return "senior_PI_readout_seed"
    if "feedback" in relative_path:
        return "tool_feedback_seed"
    return "audit_sidecar_seed"



def _source_witness_records(seed_records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows = []
    for record in seed_records:
        rows.append(
            {
                "source_id": record["artifact_id"],
                "source_type": "local_d447_seed_artifact",
                "title_or_path": record["relative_path"],
                "local_path": record["path"],
                "artifact_mode": record["artifact_mode"],
                "witness_role": record["witness_role"],
                "access_status": record["access_status"],
                "hash_status": record["hash_status"],
                "sha256": record["sha256"],
                "size_bytes": record["size_bytes"],
                "controls_claims": record["witness_role"] in {"committee_report_seed", "close_record_seed"},
                "does_not_control": [
                    "final_BGS_truth",
                    "universal_paper_replication",
                    "product_readiness",
                ],
                "limitations": "D447 seed evidence supports replay/backtest status only.",
            }
        )
    return rows



def _source_corpus_manifest_payload(seed_records: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "schema_version": AUDIT_REPLICATE_SOURCE_CORPUS_MANIFEST_SCHEMA_VERSION,
        "paper_id": BGS_PAPER_ID,
        "manifest_status": "local_corpus_intake_scaffold_not_public_retrieval",
        "artifact_mode": "local_corpus_manifest_scaffold_not_source_capture",
        "source_witness_ledger": "source_witnesses.jsonl",
        "purpose": (
            "Record the corpus evidence a future audit-replicate run must capture while "
            "separating current BGS D447 replay witnesses from fresh public-source retrieval."
        ),
        "seed_replay_witnesses": [
            {
                "source_id": record.get("artifact_id"),
                "relative_path": record.get("relative_path"),
                "witness_role": record.get("witness_role"),
                "access_status": record.get("access_status"),
                "hash_status": record.get("hash_status"),
                "sha256": record.get("sha256"),
                "scope": "BGS_D447_replay_seed_only",
                "does_not_establish": [
                    "fresh_public_corpus_captured",
                    "citation_closure_completed",
                    "source_paper_read",
                    "code_data_inspected",
                    "final_scientific_truth",
                ],
            }
            for record in seed_records
        ],
        "source_slots": [
            _source_corpus_slot(
                "seed_paper_or_target",
                "Published paper or stable target version that controls the replication object.",
                "pending_public_or_package_local_source_capture",
                ["paper_pdf_or_stable_access_record", "bibliographic_record", "hash_or_access_hash"],
            ),
            _source_corpus_slot(
                "published_appendix_or_supplement",
                "Appendix, supplement, online appendix, or official addendum needed for equations and claims.",
                "pending_public_or_package_local_source_capture",
                ["appendix_pdf_or_stable_access_record", "equation_scope_note", "hash_or_access_hash"],
            ),
            _source_corpus_slot(
                "author_code_or_replication_package",
                "Official or author-linked code, data, readme, or replication package evidence.",
                "pending_public_or_package_local_source_capture",
                ["repository_or_archive_record", "code_license_or_access_note", "hash_or_access_hash"],
            ),
            _source_corpus_slot(
                "predecessor_foundation_sources",
                "Papers, textbooks, or executable baselines needed to build the foundation spine.",
                "pending_citation_closure_or_local_resource_inspection",
                ["source_id", "foundation_role", "technical_sections_to_read"],
            ),
            _source_corpus_slot(
                "citation_closure_sources",
                "Depth-bounded technical citations needed to justify imported equations and methods.",
                "pending_citation_closure",
                ["cited_by_source_id", "technical_relevance_reason", "triage_status"],
            ),
            _source_corpus_slot(
                "errata_or_issue_threads",
                "Errata, repository issues, release notes, or discussion records that may affect interpretation.",
                "pending_public_or_package_local_source_capture",
                ["url_or_local_path", "issue_or_erratum_status", "claim_affected"],
            ),
            _source_corpus_slot(
                "access_blocker_records",
                "Rows documenting inaccessible, private, paywalled, missing, or authorization-blocked sources.",
                "available_for_no_run_or_true_blocker_certificate",
                ["blocked_source_description", "access_attempt", "unblocker_or_nonclaim"],
            ),
        ],
        "required_future_source_row_fields": [
            "source_id",
            "source_type",
            "title_or_path",
            "stable_identifier_or_url",
            "local_path_or_access_record",
            "retrieval_or_access_date",
            "access_status",
            "hash_status",
            "role",
            "technical_sections_required",
            "reading_status",
            "code_or_data_status",
            "foundation_relevance",
            "limitations",
            "nonclaim_boundary",
        ],
        "blocked_without_extra_authorization": [
            "bounded_public_retrieval",
            "broad_repository_clone",
            "private_or_paywalled_access",
            "author_email_or_external_disclosure",
            "run_pydsge_runtime",
            "run_dynare_runtime",
            "edit_source_yaml",
            "edit_source_data",
            "edit_source_model",
        ],
        "allowed_claim": "The manifest defines source-corpus obligations for future evidence capture.",
        "forbidden_claim": (
            "The manifest does not capture a fresh public corpus, complete citation closure, "
            "read sources, inspect code/data, establish product readiness, or establish final scientific truth."
        ),
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def _source_corpus_slot(
    slot_id: str,
    description: str,
    slot_status: str,
    required_evidence: list[str],
) -> dict[str, Any]:
    return {
        "slot_id": slot_id,
        "description": description,
        "slot_status": slot_status,
        "required_evidence": required_evidence,
        "current_entries": [],
        "claim_boundary": "empty_slot_does_not_establish_source_capture_or_reading",
    }



def _evidence_contract_text() -> str:
    return """# Evidence Contract

Question: Can the controller organize D447 BGS evidence into a governed replay/backtest run directory?

Baseline: D447 final committee report package and Phase 21 BGS backtest specification.

Primary pass criterion: the run directory preserves D447 seed evidence, seven BGS gates, restricted-surface status, and all required nonclaims.

Veto diagnostics: missing D447 seed artifacts, missing nonclaims, exact-replication overclaim, product-readiness overclaim, or runtime/model execution.

Not concluded: final BGS truth, exact full-paper replication, product readiness, universal paper replication, or fresh BGS scientific evidence.
"""



def _phase_ledger_text() -> str:
    return """# Phase Ledger

1. initialize_bgs_replay_backtest_run_directory: completed locally.
2. validate_bgs_replay_backtest_run_directory: run by validator.

No pydsge, Dynare, posterior, MCMC, model-file, YAML, or data execution was authorized or run.
"""



def _close_record_text() -> str:
    lines = [
        "# BGS Audit-Replicate Backtest Close Record",
        "",
        f"Verdict: `{BGS_BACKTEST_STATUS}`.",
        "",
        "This is a local replay/backtest run-directory substrate. It is not a fresh BGS replication and not product readiness.",
        "",
        "Required nonclaims:",
    ]
    lines.extend(f"- `{nonclaim}`" for nonclaim in BGS_REQUIRED_NONCLAIMS)
    lines.extend(
        [
            "",
            "Positive statement: the D447 restricted forensic reconstruction can be organized into an inspectable controller run directory with explicit gates and nonclaims.",
            "",
        ]
    )
    return "\n".join(lines)



__all__ = (
    "default_bgs_seed_root",
    "initialize_audit_replicate_run",
    "initialize_bgs_backtest_run",
    "_initialize_bgs_backtest_run_locked",
    "initialize_generic_audit_replicate_run",
    "_initialize_generic_audit_replicate_run_locked",
    "_initialization_error_payload",
    "_ensure_initialization_lock_parent",
    "_initialization_destination_error",
    "_bgs_explicit_identity",
    "_bgs_legacy_identity",
    "_identity_fields",
    "_generic_run_manifest",
    "_generic_controller_state",
    "_generic_intake_scaffold",
    "_generic_evidence_contract_text",
    "_generic_phase_ledger_text",
    "_generic_frontier_node_records",
    "_generic_state_machine_payload",
    "_generic_protected_actions_payload",
    "_run_manifest",
    "_controller_state",
    "_initial_current_gate",
    "_seed_artifact_records",
    "_seed_witness_role",
    "_source_witness_records",
    "_source_corpus_manifest_payload",
    "_source_corpus_slot",
    "_evidence_contract_text",
    "_phase_ledger_text",
    "_close_record_text",
)
