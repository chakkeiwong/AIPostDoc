from __future__ import annotations

from typing import Any


from aipostdoc.audit.legacy.constants import (
    AUDIT_REPLICATE_PHASE_TEMPLATES_SCHEMA_VERSION,
    AUDIT_REPLICATE_PILOT_SCREENING_SCHEMA_VERSION,
    AUDIT_REPLICATE_PROTECTED_ACTIONS_SCHEMA_VERSION,
    AUDIT_REPLICATE_REPAIR_LOOP_POLICY_SCHEMA_VERSION,
    AUDIT_REPLICATE_REPLAY_ADAPTER_SCHEMA_VERSION,
    AUDIT_REPLICATE_STATE_MACHINE_SCHEMA_VERSION,
    AUDIT_REPLICATE_WORKFLOW_PHASES,
    BGS_GATES,
    BGS_PAPER_ID,
    D447_VISIBLE_PHASE_IDS,
    PILOT_REQUIRED_CRITERIA,
    PILOT_VERDICT_CLASSES,
    PROTECTED_ACTION_IDS,
    SAFE_LOCAL_ACTION_IDS,
)


def _validate_replay_adapter(manifest: dict[str, Any], errors: list[str]) -> None:
    from aipostdoc.audit.legacy.validation import _validate_nonclaims
    if manifest.get("schema_version") != AUDIT_REPLICATE_REPLAY_ADAPTER_SCHEMA_VERSION:
        errors.append("bgs_replay_adapter_bad_schema_version")
    if manifest.get("paper_id") != BGS_PAPER_ID:
        errors.append("bgs_replay_adapter_paper_id_must_be_BGS")
    if manifest.get("mode") != "replay_backtest":
        errors.append("bgs_replay_adapter_mode_must_be_replay_backtest")
    if manifest.get("adapter_status") != "referenced_existing_evidence_only":
        errors.append("bgs_replay_adapter_status_must_be_referenced_existing_evidence_only")
    _validate_nonclaims(manifest.get("nonclaim_boundary"), "bgs_replay_adapter.nonclaim_boundary", errors)

    phase_mappings = manifest.get("workflow_phase_mappings")
    if not isinstance(phase_mappings, list):
        errors.append("bgs_replay_adapter_workflow_phase_mappings_must_be_list")
        phase_mappings = []
    phase_ids = {
        record.get("workflow_phase")
        for record in phase_mappings
        if isinstance(record, dict) and isinstance(record.get("workflow_phase"), str)
    }
    for phase_id in AUDIT_REPLICATE_WORKFLOW_PHASES:
        if phase_id not in phase_ids:
            errors.append(f"bgs_replay_adapter_missing_workflow_phase:{phase_id}")
    for record in phase_mappings:
        if not isinstance(record, dict):
            errors.append("bgs_replay_adapter_workflow_phase_row_not_object")
            continue
        phase_id = record.get("workflow_phase")
        if phase_id not in AUDIT_REPLICATE_WORKFLOW_PHASES:
            errors.append(f"bgs_replay_adapter_unknown_workflow_phase:{phase_id}")
        if record.get("artifact_mode") != "referenced_existing_evidence":
            errors.append(f"bgs_replay_adapter_workflow_phase_bad_artifact_mode:{phase_id}")
        if not record.get("d447_phase_ids"):
            errors.append(f"bgs_replay_adapter_workflow_phase_missing_d447_phase_ids:{phase_id}")
        if not record.get("controlling_artifacts"):
            errors.append(f"bgs_replay_adapter_workflow_phase_missing_controlling_artifacts:{phase_id}")

    d447_records = manifest.get("d447_phase_records")
    if not isinstance(d447_records, list):
        errors.append("bgs_replay_adapter_d447_phase_records_must_be_list")
        d447_records = []
    d447_ids = {
        record.get("d447_phase_id")
        for record in d447_records
        if isinstance(record, dict) and isinstance(record.get("d447_phase_id"), str)
    }
    for phase_id in D447_VISIBLE_PHASE_IDS:
        if phase_id not in d447_ids:
            errors.append(f"bgs_replay_adapter_missing_d447_phase:{phase_id}")
    for record in d447_records:
        if not isinstance(record, dict):
            errors.append("bgs_replay_adapter_d447_phase_row_not_object")
            continue
        phase_id = record.get("d447_phase_id")
        if phase_id not in D447_VISIBLE_PHASE_IDS:
            errors.append(f"bgs_replay_adapter_unknown_d447_phase:{phase_id}")
        if record.get("artifact_mode") != "referenced_existing_evidence":
            errors.append(f"bgs_replay_adapter_d447_phase_bad_artifact_mode:{phase_id}")
        if not record.get("primary_artifact"):
            errors.append(f"bgs_replay_adapter_d447_phase_missing_primary_artifact:{phase_id}")

    gate_crosswalk = manifest.get("gate_crosswalk")
    if not isinstance(gate_crosswalk, list):
        errors.append("bgs_replay_adapter_gate_crosswalk_must_be_list")
        gate_crosswalk = []
    gate_ids = {
        record.get("gate_id")
        for record in gate_crosswalk
        if isinstance(record, dict) and isinstance(record.get("gate_id"), str)
    }
    for gate_id, _title in BGS_GATES:
        if gate_id not in gate_ids:
            errors.append(f"bgs_replay_adapter_missing_gate_crosswalk:{gate_id}")
    for record in gate_crosswalk:
        if not isinstance(record, dict):
            errors.append("bgs_replay_adapter_gate_crosswalk_row_not_object")
            continue
        gate_id = record.get("gate_id")
        if record.get("evidence_mode") != "referenced_existing_evidence":
            errors.append(f"bgs_replay_adapter_gate_bad_evidence_mode:{gate_id}")
        _validate_nonclaims(record.get("nonclaim_boundary"), f"bgs_replay_adapter.gate_crosswalk.{gate_id}", errors)

    policy = manifest.get("evidence_mode_policy")
    if not isinstance(policy, dict):
        errors.append("bgs_replay_adapter_missing_evidence_mode_policy")
    elif policy.get("forbidden_mode") != "new_BGS_replication_evidence":
        errors.append("bgs_replay_adapter_missing_new_replication_forbidden_mode")



def _validate_phase_templates(payload: dict[str, Any], errors: list[str]) -> None:
    from aipostdoc.audit.legacy.validation import _validate_nonclaims
    if payload.get("schema_version") != AUDIT_REPLICATE_PHASE_TEMPLATES_SCHEMA_VERSION:
        errors.append("phase_templates_bad_schema_version")
    if payload.get("paper_id") != BGS_PAPER_ID:
        errors.append("phase_templates_paper_id_must_be_BGS")
    if payload.get("template_status") != "local_gate_engine_substrate":
        errors.append("phase_templates_status_must_be_local_gate_engine_substrate")
    _validate_nonclaims(payload.get("nonclaim_boundary"), "phase_templates.nonclaim_boundary", errors)

    templates = payload.get("phase_templates")
    if not isinstance(templates, list):
        errors.append("phase_templates_must_be_list")
        return
    by_id = {
        template.get("phase_id"): template
        for template in templates
        if isinstance(template, dict) and isinstance(template.get("phase_id"), str)
    }
    for phase_id in AUDIT_REPLICATE_WORKFLOW_PHASES:
        template = by_id.get(phase_id)
        if template is None:
            errors.append(f"phase_templates_missing_phase:{phase_id}")
            continue
        _validate_phase_template_row(template, phase_id, errors)
    for phase_id in by_id:
        if phase_id not in AUDIT_REPLICATE_WORKFLOW_PHASES:
            errors.append(f"phase_templates_unknown_phase:{phase_id}")



def _validate_phase_template_row(template: dict[str, Any], phase_id: str, errors: list[str]) -> None:
    from aipostdoc.audit.legacy.validation import _validate_nonclaims
    required_list_fields = [
        "entry_conditions",
        "required_artifacts",
        "required_checks_reviews",
        "forbidden_claims_actions",
        "handoff_conditions",
        "stop_conditions",
        "close_record_requirements",
        "nonclaim_boundary",
    ]
    required_scalar_fields = [
        "phase_objective",
        "phase_order",
        "repair_loop_behavior",
    ]
    for field in required_scalar_fields:
        if field not in template or template.get(field) in {"", None}:
            errors.append(f"phase_template_missing_{field}:{phase_id}")
    for field in required_list_fields:
        if not isinstance(template.get(field), list) or not template.get(field):
            errors.append(f"phase_template_missing_or_empty_{field}:{phase_id}")
    evidence_contract = template.get("evidence_contract")
    if not isinstance(evidence_contract, dict):
        errors.append(f"phase_template_missing_evidence_contract:{phase_id}")
    else:
        for field in [
            "question",
            "baseline_or_comparator",
            "primary_pass_criterion",
            "veto_diagnostics",
            "explanatory_diagnostics",
            "not_concluded",
        ]:
            value = evidence_contract.get(field)
            if value is None or value == "" or (isinstance(value, list) and not value):
                errors.append(f"phase_template_evidence_contract_missing_{field}:{phase_id}")
    _validate_nonclaims(template.get("nonclaim_boundary"), f"phase_template.{phase_id}.nonclaim_boundary", errors)
    forbidden = template.get("forbidden_claims_actions", [])
    for claim in ("claim_product_readiness", "claim_universal_paper_replication", "claim_final_scientific_truth"):
        if claim not in forbidden:
            errors.append(f"phase_template_missing_forbidden_claim:{phase_id}:{claim}")



def _validate_repair_loop_policy(policy: dict[str, Any], errors: list[str]) -> None:
    from aipostdoc.audit.legacy.validation import _validate_nonclaims
    if policy.get("schema_version") != AUDIT_REPLICATE_REPAIR_LOOP_POLICY_SCHEMA_VERSION:
        errors.append("repair_loop_policy_bad_schema_version")
    if not isinstance(policy.get("max_repair_rounds"), int) or policy.get("max_repair_rounds") <= 0:
        errors.append("repair_loop_policy_max_repair_rounds_must_be_positive_int")
    if policy.get("max_repair_rounds", 0) > 5:
        errors.append("repair_loop_policy_max_repair_rounds_exceeds_5")
    for field in [
        "continue_on_fixable_blocker",
        "stop_on_true_blocker",
        "requires_focused_check_after_patch",
        "requires_close_record_after_phase",
    ]:
        if policy.get(field) is not True:
            errors.append(f"repair_loop_policy_{field}_must_be_true")
    forbidden = policy.get("forbidden_boundary_crossings")
    if not isinstance(forbidden, list):
        errors.append("repair_loop_policy_forbidden_boundary_crossings_must_be_list")
        forbidden = []
    for boundary in [
        "human_approval_boundary",
        "runtime_execution_boundary",
        "model_file_edit_boundary",
        "funding_claim_boundary",
        "product_readiness_boundary",
        "scientific_truth_claim_boundary",
    ]:
        if boundary not in forbidden:
            errors.append(f"repair_loop_policy_missing_forbidden_boundary:{boundary}")
    forbidden_success = policy.get("forbidden_success_criteria")
    if not isinstance(forbidden_success, list):
        errors.append("repair_loop_policy_forbidden_success_criteria_must_be_list")
        forbidden_success = []
    for criterion in ["artifact_count_only", "review_tool_agreement_only"]:
        if criterion not in forbidden_success:
            errors.append(f"repair_loop_policy_missing_forbidden_success_criterion:{criterion}")
    _validate_nonclaims(policy.get("nonclaim_boundary"), "repair_loop_policy.nonclaim_boundary", errors)



def _validate_protected_actions(
    payload: dict[str, Any],
    authorization_records: list[dict[str, Any]],
    errors: list[str],
) -> None:
    from aipostdoc.audit.legacy.report_validation import _validate_authorization_records
    from aipostdoc.audit.legacy.validation import _validate_nonclaims
    if payload.get("schema_version") != AUDIT_REPLICATE_PROTECTED_ACTIONS_SCHEMA_VERSION:
        errors.append("protected_actions_bad_schema_version")
    if payload.get("paper_id") != BGS_PAPER_ID:
        errors.append("protected_actions_paper_id_must_be_BGS")
    if payload.get("policy_status") != "local_authorization_surface_only":
        errors.append("protected_actions_policy_status_must_be_local_authorization_surface_only")
    _validate_nonclaims(payload.get("nonclaim_boundary"), "protected_actions.nonclaim_boundary", errors)

    actions = payload.get("actions")
    if not isinstance(actions, list):
        errors.append("protected_actions_actions_must_be_list")
        actions = []
    by_id = {
        action.get("action_id"): action
        for action in actions
        if isinstance(action, dict) and isinstance(action.get("action_id"), str)
    }
    for action_id in PROTECTED_ACTION_IDS:
        action = by_id.get(action_id)
        if action is None:
            errors.append(f"protected_actions_missing_action:{action_id}")
            continue
        _validate_protected_action_row(action, action_id, errors)
    for action_id in by_id:
        if action_id not in PROTECTED_ACTION_IDS:
            errors.append(f"protected_actions_unknown_action:{action_id}")

    _validate_authorization_records(authorization_records, errors)



def _validate_protected_action_row(action: dict[str, Any], action_id: str, errors: list[str]) -> None:
    from aipostdoc.audit.legacy.validation import _validate_nonclaims
    requires_auth = action.get("requires_explicit_authorization")
    default_allowed = action.get("default_allowed_without_explicit_authorization")
    if action_id in SAFE_LOCAL_ACTION_IDS:
        if requires_auth is not False:
            errors.append(f"safe_local_action_must_not_require_authorization:{action_id}")
        if default_allowed is not True:
            errors.append(f"safe_local_action_must_be_default_allowed:{action_id}")
        if action.get("action_class") != "safe_local_control":
            errors.append(f"safe_local_action_bad_class:{action_id}")
    else:
        if requires_auth is not True:
            errors.append(f"protected_action_must_require_authorization:{action_id}")
        if default_allowed is not False:
            errors.append(f"protected_action_must_not_be_default_allowed:{action_id}")
        if not action.get("authorization_boundary"):
            errors.append(f"protected_action_missing_authorization_boundary:{action_id}")
        if not action.get("forbidden_scope_without_authorization"):
            errors.append(f"protected_action_missing_forbidden_scope:{action_id}")
        required_fields = action.get("required_authorization_fields")
        if not isinstance(required_fields, list):
            errors.append(f"protected_action_required_authorization_fields_must_be_list:{action_id}")
            required_fields = []
        for field in [
            "authorization_id",
            "authorized_action_id",
            "authorized_scope",
            "provenance",
            "expires_or_budget",
            "nonclaim_boundary",
        ]:
            if field not in required_fields:
                errors.append(f"protected_action_missing_required_authorization_field:{action_id}:{field}")
    _validate_nonclaims(action.get("nonclaim_boundary"), f"protected_action.{action_id}.nonclaim_boundary", errors)



def _validate_state_machine(
    payload: dict[str, Any],
    errors: list[str],
    *,
    allow_legacy_endpoint_contract: bool = False,
) -> None:
    from aipostdoc.audit.legacy.validation import _validate_nonclaims
    if payload.get("schema_version") != AUDIT_REPLICATE_STATE_MACHINE_SCHEMA_VERSION:
        errors.append("state_machine_bad_schema_version")
    if payload.get("paper_id") != BGS_PAPER_ID:
        errors.append("state_machine_paper_id_must_be_BGS")
    if payload.get("machine_status") != "local_design_schema_not_product_runtime":
        errors.append("state_machine_status_must_be_local_design_schema_not_product_runtime")
    _validate_nonclaims(payload.get("nonclaim_boundary"), "state_machine.nonclaim_boundary", errors)

    gates = payload.get("gate_sequence")
    if not isinstance(gates, list):
        errors.append("state_machine_gate_sequence_must_be_list")
        gates = []
    gate_ids = {record.get("gate_id") for record in gates if isinstance(record, dict)}
    for phase_id in AUDIT_REPLICATE_WORKFLOW_PHASES:
        if phase_id not in gate_ids:
            errors.append(f"state_machine_missing_gate:{phase_id}")
    for record in gates:
        if not isinstance(record, dict):
            errors.append("state_machine_gate_row_not_object")
            continue
        gate_id = record.get("gate_id")
        if gate_id not in AUDIT_REPLICATE_WORKFLOW_PHASES:
            errors.append(f"state_machine_unknown_gate:{gate_id}")
        for field in ("objective", "entry_requires", "handoff_requires"):
            value = record.get(field)
            if value is None or value == "" or (isinstance(value, list) and not value):
                errors.append(f"state_machine_gate_missing_{field}:{gate_id}")

    transition_questions = payload.get("transition_questions")
    if not isinstance(transition_questions, list):
        errors.append("state_machine_transition_questions_must_be_list")
        transition_questions = []
    for question in [
        "what_previous_gate_proved_and_at_what_claim_class",
        "what_previous_gate_does_not_prove",
        "what_exact_evidence_object_unlocks_next_gate",
        "what_would_make_next_gate_misleading_even_if_command_succeeds",
    ]:
        if question not in transition_questions:
            errors.append(f"state_machine_missing_transition_question:{question}")

    checker = payload.get("invalid_stop_checker")
    if not isinstance(checker, dict):
        errors.append("state_machine_missing_invalid_stop_checker")
        checker = {}
    valid_stops = checker.get("valid_stop_conditions")
    invalid_stops = checker.get("invalid_stop_conditions")
    stop_fields = checker.get("required_stop_record_fields")
    if not isinstance(valid_stops, list):
        errors.append("state_machine_valid_stop_conditions_must_be_list")
        valid_stops = []
    if not isinstance(invalid_stops, list):
        errors.append("state_machine_invalid_stop_conditions_must_be_list")
        invalid_stops = []
    if not isinstance(stop_fields, list):
        errors.append("state_machine_required_stop_record_fields_must_be_list")
        stop_fields = []
    for condition in [
        "all_safe_source_backed_nodes_closed",
        "real_senior_PI_decision_boundary_appeared",
        "declared_budget_frontier_reached_with_state_preserved",
    ]:
        if condition not in valid_stops:
            errors.append(f"state_machine_missing_valid_stop_condition:{condition}")
    if not allow_legacy_endpoint_contract and "declared_endpoint_passed" in valid_stops:
        errors.append("state_machine_declared_endpoint_passage_must_not_be_valid_stop")
    if (
        not allow_legacy_endpoint_contract
        and "endpoint_passage_requires_validated_endpoint_evidence" not in invalid_stops
    ):
        errors.append(
            "state_machine_missing_invalid_stop_condition:endpoint_passage_requires_validated_endpoint_evidence"
        )
    if "local_artifact_completed_but_endpoint_open" not in invalid_stops:
        errors.append("state_machine_missing_invalid_stop_condition:local_artifact_completed_but_endpoint_open")
    if "next_safe_node_or_true_blocker" not in stop_fields:
        errors.append("state_machine_missing_stop_record_field:next_safe_node_or_true_blocker")

    resume_requirements = payload.get("resume_requirements")
    if not isinstance(resume_requirements, list) or "validate_run_directory_before_resume" not in resume_requirements:
        errors.append("state_machine_missing_resume_validation_requirement")
    evidence_ledgers = payload.get("evidence_ledgers")
    if not isinstance(evidence_ledgers, list):
        errors.append("state_machine_evidence_ledgers_must_be_list")
        evidence_ledgers = []
    for ledger in ("source_witnesses.jsonl", "foundation_contract.json", "hypothesis_nodes.jsonl", "validation_rungs.jsonl"):
        if ledger not in evidence_ledgers:
            errors.append(f"state_machine_missing_evidence_ledger:{ledger}")
    if not isinstance(payload.get("protected_action_boundary"), str) or "protected_actions" not in payload.get(
        "protected_action_boundary", ""
    ):
        errors.append("state_machine_missing_protected_action_boundary")



def _validate_pilot_screening(payload: dict[str, Any], errors: list[str]) -> None:
    from aipostdoc.audit.legacy.validation import _validate_nonclaims
    if payload.get("schema_version") != AUDIT_REPLICATE_PILOT_SCREENING_SCHEMA_VERSION:
        errors.append("pilot_screening_bad_schema_version")
    if payload.get("paper_id") != BGS_PAPER_ID:
        errors.append("pilot_screening_paper_id_must_be_BGS")
    if payload.get("package_status") != "local_screening_schema_not_launched":
        errors.append("pilot_screening_status_must_be_local_screening_schema_not_launched")
    nonclaims = payload.get("nonclaim_boundary")
    _validate_nonclaims(nonclaims, "pilot_screening.nonclaim_boundary", errors)
    if isinstance(nonclaims, list):
        for nonclaim in (
            "not_fresh_pilot_launched",
            "not_public_retrieval_authorized",
            "not_runtime_authorized",
        ):
            if nonclaim not in nonclaims:
                errors.append(f"pilot_screening.nonclaim_boundary_missing:{nonclaim}")

    criteria = payload.get("candidate_criteria")
    if not isinstance(criteria, list):
        errors.append("pilot_screening_candidate_criteria_must_be_list")
        criteria = []
    by_id = {
        criterion.get("criterion_id"): criterion
        for criterion in criteria
        if isinstance(criterion, dict) and isinstance(criterion.get("criterion_id"), str)
    }
    for criterion_id in PILOT_REQUIRED_CRITERIA:
        criterion = by_id.get(criterion_id)
        if criterion is None:
            errors.append(f"pilot_screening_missing_criterion:{criterion_id}")
            continue
        if not isinstance(criterion.get("description"), str) or not criterion.get("description"):
            errors.append(f"pilot_screening_criterion_missing_description:{criterion_id}")
        if "veto_if_missing" not in criterion:
            errors.append(f"pilot_screening_criterion_missing_veto_flag:{criterion_id}")
    for criterion_id in by_id:
        if criterion_id not in PILOT_REQUIRED_CRITERIA:
            errors.append(f"pilot_screening_unknown_criterion:{criterion_id}")

    verdicts = payload.get("screening_verdict_classes")
    if not isinstance(verdicts, list):
        errors.append("pilot_screening_verdict_classes_must_be_list")
        verdicts = []
    for verdict in PILOT_VERDICT_CLASSES:
        if verdict not in verdicts:
            errors.append(f"pilot_screening_missing_verdict_class:{verdict}")

    protected_actions = payload.get("protected_actions_required_for_launch")
    if not isinstance(protected_actions, list):
        errors.append("pilot_screening_protected_actions_required_for_launch_must_be_list")
        protected_actions = []
    for action in ("bounded_public_retrieval", "no_publication_or_final_truth_claims"):
        if action not in protected_actions:
            errors.append(f"pilot_screening_missing_protected_action_requirement:{action}")

    fallback = payload.get("no_run_fallback")
    if not isinstance(fallback, dict):
        errors.append("pilot_screening_missing_no_run_fallback")
        fallback = {}
    if fallback.get("required") is not True:
        errors.append("pilot_screening_no_run_fallback_must_be_required")
    certificate_fields = fallback.get("certificate_fields")
    if not isinstance(certificate_fields, list):
        errors.append("pilot_screening_no_run_certificate_fields_must_be_list")
        certificate_fields = []
    for field in [
        "target_considered",
        "blocking_protected_action",
        "best_local_reconstruction_possible",
        "evidence_or_authorization_that_would_unblock",
        "nonclaims",
    ]:
        if field not in certificate_fields:
            errors.append(f"pilot_screening_missing_no_run_certificate_field:{field}")

    boundary = payload.get("authorization_boundary")
    if not isinstance(boundary, dict):
        errors.append("pilot_screening_missing_authorization_boundary")
        boundary = {}
    if boundary.get("current_status") != "not_authorized_for_public_retrieval_or_runtime":
        errors.append("pilot_screening_authorization_boundary_status_mismatch")
    blocked = boundary.get("blocked_without_explicit_authorization")
    if not isinstance(blocked, list):
        errors.append("pilot_screening_blocked_without_authorization_must_be_list")
        blocked = []
    for action in ("bounded_public_retrieval", "run_dynare_runtime", "run_pydsge_runtime"):
        if action not in blocked:
            errors.append(f"pilot_screening_missing_blocked_action:{action}")



def _validate_no_run_certificates(records: list[dict[str, Any]], errors: list[str]) -> None:
    from aipostdoc.audit.legacy.report_validation import _validate_no_run_certificate_row
    seen_ids: set[str] = set()
    for index, record in enumerate(records, start=1):
        certificate_id = record.get("candidate_id")
        if isinstance(certificate_id, str) and certificate_id:
            if certificate_id in seen_ids:
                errors.append(f"no_run_certificate_duplicate_candidate_id:{certificate_id}")
            seen_ids.add(certificate_id)
        _validate_no_run_certificate_row(record, index, errors)



__all__ = (
    "_validate_replay_adapter",
    "_validate_phase_templates",
    "_validate_phase_template_row",
    "_validate_repair_loop_policy",
    "_validate_protected_actions",
    "_validate_protected_action_row",
    "_validate_state_machine",
    "_validate_pilot_screening",
    "_validate_no_run_certificates",
)
