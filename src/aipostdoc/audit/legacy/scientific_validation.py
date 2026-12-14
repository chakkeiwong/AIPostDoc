from __future__ import annotations

from typing import Any


from aipostdoc.audit.legacy.constants import (
    AUDIT_REPLICATE_CANDIDATE_FAMILY_REGISTRY_SCHEMA_VERSION,
    AUDIT_REPLICATE_FOUNDATION_CONTRACT_SCHEMA_VERSION,
    AUDIT_REPLICATE_FOUNDATION_WORKBENCH_SCHEMA_VERSION,
    AUDIT_REPLICATE_HYPOTHESIS_NODE_SCHEMA_VERSION,
    AUDIT_REPLICATE_OBJECTIVE_DELTA_SCHEMA_VERSION,
    AUDIT_REPLICATE_RUNTIME_RUNG_SCHEMA_VERSION,
    AUDIT_REPLICATE_SAME_OBJECT_BRIDGE_SCHEMA_VERSION,
    AUDIT_REPLICATE_STOP_CHECK_SCHEMA_VERSION,
    BGS_PAPER_ID,
    BGS_REQUIRED_NONCLAIMS,
    BRIDGE_EVIDENCE_CLASSES,
    BRIDGE_MAPPING_STATUSES,
    CANDIDATE_FAMILY_IDS,
    RUNTIME_RUNG_CLASSES,
    RUNTIME_RUNG_STATUSES,
    STOP_BUDGET_FRONTIER_STATUSES,
    STOP_ENDPOINT_STATUSES,
    STOP_SAFE_FRONTIER_STATUSES,
    STOP_SENIOR_PI_BOUNDARY_STATUSES,
)


def _validate_hypothesis_nodes(records: list[dict[str, Any]], errors: list[str]) -> None:
    if not records:
        errors.append("missing_hypothesis_nodes")
        return
    seen: set[str] = set()
    for index, record in enumerate(records, start=1):
        _validate_hypothesis_node_row(record, index, errors)
        node_id = record.get("node_id")
        if isinstance(node_id, str):
            if node_id in seen:
                errors.append(f"duplicate_hypothesis_node_id:{node_id}")
            seen.add(node_id)



def _validate_hypothesis_node_row(record: dict[str, Any], index: int, errors: list[str]) -> None:
    label = f"hypothesis_node_{index}"
    if record.get("schema_version") != AUDIT_REPLICATE_HYPOTHESIS_NODE_SCHEMA_VERSION:
        errors.append(f"{label}_bad_schema_version")
    for field in (
        "node_id",
        "lane",
        "ambiguity",
        "hypothesis",
        "source_support",
        "code_support",
        "diagnostic",
        "current_status",
        "falsifier",
        "nonclaim_boundary",
    ):
        value = record.get(field)
        if not isinstance(value, str) or not value.strip():
            errors.append(f"{label}_{field}_must_be_nonempty_string")
    rank_score = record.get("rank_score")
    if not isinstance(rank_score, (int, float)) or isinstance(rank_score, bool):
        errors.append(f"{label}_rank_score_must_be_number")
    elif not 0 <= float(rank_score) <= 1:
        errors.append(f"{label}_rank_score_must_be_between_0_and_1")
    nonclaim = record.get("nonclaim_boundary")
    if isinstance(nonclaim, str) and nonclaim not in BGS_REQUIRED_NONCLAIMS:
        errors.append(f"{label}_nonclaim_boundary_unknown:{nonclaim}")



def _validate_candidate_family_registry(
    payload: dict[str, Any],
    hypothesis_nodes: list[dict[str, Any]],
    errors: list[str],
) -> None:
    from aipostdoc.audit.legacy.validation import _validate_nonclaims
    if payload.get("schema_version") != AUDIT_REPLICATE_CANDIDATE_FAMILY_REGISTRY_SCHEMA_VERSION:
        errors.append("candidate_family_registry_bad_schema_version")
    if payload.get("paper_id") != BGS_PAPER_ID:
        errors.append("candidate_family_registry_paper_id_must_be_BGS")
    if payload.get("registry_status") != "local_candidate_family_scaffold_not_algorithmic_discovery":
        errors.append("candidate_family_registry_status_must_be_local_scaffold")
    if payload.get("artifact_mode") != "local_candidate_family_registry_not_final_candidate_set":
        errors.append("candidate_family_registry_bad_artifact_mode")
    if not isinstance(payload.get("source_led_rule"), str) or not payload.get("source_led_rule"):
        errors.append("candidate_family_registry_missing_source_led_rule")
    _validate_nonclaims(payload.get("nonclaim_boundary"), "candidate_family_registry.nonclaim_boundary", errors)

    ranking = payload.get("ranking_policy")
    if not isinstance(ranking, dict):
        errors.append("candidate_family_registry_missing_ranking_policy")
        ranking = {}
    if ranking.get("policy_status") != "scaffolded_weights_not_empirical_ranking":
        errors.append("candidate_family_registry_ranking_policy_status_mismatch")
    criteria = ranking.get("criteria")
    if not isinstance(criteria, list):
        errors.append("candidate_family_registry_ranking_criteria_must_be_list")
        criteria = []
    criterion_ids = set()
    total_weight = 0.0
    for criterion in criteria:
        if not isinstance(criterion, dict):
            errors.append("candidate_family_registry_ranking_criterion_must_be_object")
            continue
        criterion_id = criterion.get("criterion_id")
        if not isinstance(criterion_id, str) or not criterion_id:
            errors.append("candidate_family_registry_ranking_criterion_missing_id")
        else:
            criterion_ids.add(criterion_id)
        weight = criterion.get("weight")
        if not isinstance(weight, (int, float)) or isinstance(weight, bool) or weight <= 0:
            errors.append(f"candidate_family_registry_bad_weight:{criterion_id}")
        else:
            total_weight += float(weight)
    for criterion_id in (
        "source_support",
        "code_support",
        "mathematical_coherence",
        "diagnostic_performance",
        "proximity_to_published_target",
    ):
        if criterion_id not in criterion_ids:
            errors.append(f"candidate_family_registry_missing_ranking_criterion:{criterion_id}")
    if criteria and abs(total_weight - 1.0) > 1e-9:
        errors.append("candidate_family_registry_ranking_weights_must_sum_to_one")
    if not isinstance(ranking.get("tie_breaker"), str) or not ranking.get("tie_breaker"):
        errors.append("candidate_family_registry_missing_tie_breaker")

    expansion_policy = payload.get("expansion_policy")
    if not isinstance(expansion_policy, dict):
        errors.append("candidate_family_registry_missing_expansion_policy")
        expansion_policy = {}
    if expansion_policy.get("expand_next") != "highest_ranked_live_family_with_source_or_code_rationale":
        errors.append("candidate_family_registry_bad_expand_next_policy")
    do_not_expand = expansion_policy.get("do_not_expand_on")
    if not isinstance(do_not_expand, list):
        errors.append("candidate_family_registry_do_not_expand_on_must_be_list")
        do_not_expand = []
    for reason in ("curiosity_only", "artifact_count_pressure"):
        if reason not in do_not_expand:
            errors.append(f"candidate_family_registry_missing_do_not_expand_reason:{reason}")
    required_before_runtime = expansion_policy.get("required_before_runtime")
    if not isinstance(required_before_runtime, list):
        errors.append("candidate_family_registry_required_before_runtime_must_be_list")
        required_before_runtime = []
    for requirement in ("family_id", "source_support_status", "falsifier_policy", "nonclaim_boundary"):
        if requirement not in required_before_runtime:
            errors.append(f"candidate_family_registry_missing_required_before_runtime:{requirement}")

    node_ids = {
        node.get("node_id")
        for node in hypothesis_nodes
        if isinstance(node, dict) and isinstance(node.get("node_id"), str)
    }
    families = payload.get("candidate_families")
    if not isinstance(families, list):
        errors.append("candidate_family_registry_candidate_families_must_be_list")
        families = []
    families_by_id = {
        family.get("family_id"): family
        for family in families
        if isinstance(family, dict) and isinstance(family.get("family_id"), str)
    }
    for family_id in CANDIDATE_FAMILY_IDS:
        family = families_by_id.get(family_id)
        if family is None:
            errors.append(f"candidate_family_registry_missing_family:{family_id}")
            continue
        _validate_candidate_family_row(family, family_id, node_ids, errors)
    for family_id in families_by_id:
        if family_id not in CANDIDATE_FAMILY_IDS:
            errors.append(f"candidate_family_registry_unknown_family:{family_id}")

    forbidden = payload.get("forbidden_conclusions")
    if not isinstance(forbidden, list):
        errors.append("candidate_family_registry_forbidden_conclusions_must_be_list")
        forbidden = []
    for conclusion in ("final_candidate_set", "exact_full_BGS_replication", "runtime_completed", "final_scientific_truth"):
        if conclusion not in forbidden:
            errors.append(f"candidate_family_registry_missing_forbidden_conclusion:{conclusion}")
    for text_field in ("allowed_claim", "forbidden_claim"):
        if not isinstance(payload.get(text_field), str) or not payload.get(text_field):
            errors.append(f"candidate_family_registry_missing_{text_field}")
    forbidden_claim = payload.get("forbidden_claim")
    if isinstance(forbidden_claim, str):
        lowered = forbidden_claim.lower()
        for phrase in ("does not discover", "final scientific truth"):
            if phrase not in lowered:
                errors.append(f"candidate_family_registry_forbidden_claim_missing_boundary:{phrase}")



def _validate_candidate_family_row(
    family: dict[str, Any],
    family_id: str,
    node_ids: set[str],
    errors: list[str],
) -> None:
    from aipostdoc.audit.legacy.validation import _validate_nonclaims
    for field in (
        "description",
        "family_status",
        "required_source_artifact",
        "required_code_or_diagnostic_artifact",
        "source_support_status",
        "code_support_status",
        "expansion_status",
        "falsifier",
        "next_action",
    ):
        if not isinstance(family.get(field), str) or not family.get(field):
            errors.append(f"candidate_family_registry_family_missing_{field}:{family_id}")
    seed_node_ids = family.get("seed_node_ids")
    if not isinstance(seed_node_ids, list):
        errors.append(f"candidate_family_registry_family_seed_nodes_must_be_list:{family_id}")
        seed_node_ids = []
    for node_id in seed_node_ids:
        if node_id not in node_ids:
            errors.append(f"candidate_family_registry_family_unknown_seed_node:{family_id}:{node_id}")
    rank = family.get("lead_rank_score")
    if not isinstance(rank, (int, float)) or isinstance(rank, bool) or not 0 <= float(rank) <= 1:
        errors.append(f"candidate_family_registry_family_bad_rank:{family_id}")
    if family.get("expansion_status") != "not_expanded_in_local_scaffold":
        errors.append(f"candidate_family_registry_family_bad_expansion_status:{family_id}")
    _validate_nonclaims(family.get("nonclaim_boundary"), f"candidate_family_registry.{family_id}.nonclaim_boundary", errors)



def _validate_runtime_rungs(records: list[dict[str, Any]], errors: list[str]) -> None:
    if not records:
        errors.append("missing_runtime_rungs")
        return
    seen: set[str] = set()
    for index, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            errors.append(f"runtime_rung_{index}_row_must_be_object")
            continue
        _validate_runtime_rung_row(record, index, errors)
        rung_id = record.get("rung_id")
        if isinstance(rung_id, str):
            if rung_id in seen:
                errors.append(f"duplicate_runtime_rung_id:{rung_id}")
            seen.add(rung_id)



def _validate_runtime_rung_row(record: dict[str, Any], index: int, errors: list[str]) -> None:
    from aipostdoc.audit.legacy.validation import _validate_nonclaims
    label = f"runtime_rung_{index}"
    if record.get("schema_version") != AUDIT_REPLICATE_RUNTIME_RUNG_SCHEMA_VERSION:
        errors.append(f"{label}_bad_schema_version")
    for field in (
        "rung_id",
        "object_id",
        "implementation",
        "route",
        "primary_criterion",
        "allowed_claim",
        "forbidden_claim",
        "next_action",
    ):
        value = record.get(field)
        if not isinstance(value, str) or not value.strip():
            errors.append(f"{label}_{field}_must_be_nonempty_string")
    rung_class = record.get("rung_class")
    if rung_class not in RUNTIME_RUNG_CLASSES:
        errors.append(f"{label}_bad_rung_class:{rung_class}")
    status = record.get("status")
    if status not in RUNTIME_RUNG_STATUSES:
        errors.append(f"{label}_bad_status:{status}")
    for field in ("veto_diagnostics", "explanatory_diagnostics"):
        value = record.get(field)
        if not isinstance(value, list) or not value:
            errors.append(f"{label}_{field}_must_be_nonempty_list")
            continue
        for item in value:
            if not isinstance(item, str) or not item.strip():
                errors.append(f"{label}_{field}_item_must_be_nonempty_string")
    if record.get("artifact_mode") != "local_runtime_rung_record_not_runtime_execution":
        errors.append(f"{label}_bad_artifact_mode")
    forbidden_claim = record.get("forbidden_claim")
    if isinstance(forbidden_claim, str):
        if record.get("rung_class") == "scientific_interpretation" and "final" not in forbidden_claim.lower():
            errors.append(f"{label}_scientific_interpretation_missing_final_truth_boundary")
        if status in {"diagnostic_only", "not_run", "blocked"} and "runtime" not in forbidden_claim.lower():
            errors.append(f"{label}_diagnostic_or_blocked_rung_missing_runtime_forbidden_claim")
    _validate_nonclaims(record.get("nonclaim_boundary"), f"{label}.nonclaim_boundary", errors)



def _validate_same_object_bridges(records: list[dict[str, Any]], errors: list[str]) -> None:
    if not records:
        errors.append("missing_same_object_bridges")
        return
    seen: set[str] = set()
    for index, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            errors.append(f"same_object_bridge_{index}_row_must_be_object")
            continue
        _validate_same_object_bridge_row(record, index, errors)
        bridge_id = record.get("bridge_id")
        if isinstance(bridge_id, str):
            if bridge_id in seen:
                errors.append(f"duplicate_same_object_bridge_id:{bridge_id}")
            seen.add(bridge_id)



def _validate_same_object_bridge_row(record: dict[str, Any], index: int, errors: list[str]) -> None:
    from aipostdoc.audit.legacy.validation import _validate_nonclaims
    label = f"same_object_bridge_{index}"
    if record.get("schema_version") != AUDIT_REPLICATE_SAME_OBJECT_BRIDGE_SCHEMA_VERSION:
        errors.append(f"{label}_bad_schema_version")
    for field in (
        "bridge_id",
        "object_id",
        "left_implementation",
        "right_implementation",
        "allowed_claim",
        "forbidden_claim",
        "next_action",
    ):
        value = record.get(field)
        if not isinstance(value, str) or not value.strip():
            errors.append(f"{label}_{field}_must_be_nonempty_string")
    for field in ("parameter_mapping_status", "data_mapping_status", "observable_mapping_status", "bridge_status"):
        value = record.get(field)
        if value not in BRIDGE_MAPPING_STATUSES:
            errors.append(f"{label}_bad_{field}:{value}")
    evidence_class = record.get("evidence_class")
    if evidence_class not in BRIDGE_EVIDENCE_CLASSES:
        errors.append(f"{label}_bad_evidence_class:{evidence_class}")
    allowed_claim = record.get("allowed_claim")
    forbidden_claim = record.get("forbidden_claim")
    if isinstance(allowed_claim, str):
        lowered_allowed = allowed_claim.lower()
        exact_language = any(term in lowered_allowed for term in ("exact", "identical", "equal", "equality"))
        all_mapping_matched = all(
            record.get(field) == "matched"
            for field in ("parameter_mapping_status", "data_mapping_status", "observable_mapping_status")
        )
        if exact_language and not all_mapping_matched:
            errors.append(f"{label}_allowed_claim_overstates_exactness_without_full_mapping")
    if isinstance(forbidden_claim, str):
        lowered_forbidden = forbidden_claim.lower()
        for boundary_word in ("final", "replication", "equality"):
            if boundary_word not in lowered_forbidden:
                errors.append(f"{label}_forbidden_claim_missing_boundary:{boundary_word}")
    if record.get("artifact_mode") != "local_same_object_bridge_record_not_parity_execution":
        errors.append(f"{label}_bad_artifact_mode")
    _validate_nonclaims(record.get("nonclaim_boundary"), f"{label}.nonclaim_boundary", errors)



def _validate_objective_deltas(records: list[dict[str, Any]], errors: list[str]) -> None:
    seen_ids: set[str] = set()
    for index, record in enumerate(records, start=1):
        delta_id = record.get("delta_id")
        if isinstance(delta_id, str) and delta_id:
            if delta_id in seen_ids:
                errors.append(f"objective_delta_duplicate_delta_id:{delta_id}")
            seen_ids.add(delta_id)
        _validate_objective_delta_row(record, index, errors)



def _validate_objective_delta_row(record: dict[str, Any], index: int, errors: list[str]) -> None:
    from aipostdoc.audit.legacy.frontier_projection import _objective_delta_failures
    from aipostdoc.audit.legacy.validation import _validate_nonclaims
    label = f"objective_delta_{index}"
    if record.get("schema_version") != AUDIT_REPLICATE_OBJECTIVE_DELTA_SCHEMA_VERSION:
        errors.append(f"{label}_bad_schema_version")
    if record.get("paper_id") != BGS_PAPER_ID:
        errors.append(f"{label}_paper_id_must_be_BGS")
    for field in (
        "delta_id",
        "previous_artifact",
        "current_artifact",
        "objective",
        "named_reader_gap",
        "body_change_summary",
        "validator_or_test_surface",
        "regression_fixture",
        "not_padding_rationale",
        "rendered_readback_status",
    ):
        value = record.get(field)
        if not isinstance(value, str) or not value.strip():
            errors.append(f"{label}_{field}_must_be_nonempty_string")
    if not isinstance(record.get("metadata_only_change"), bool):
        errors.append(f"{label}_metadata_only_change_must_be_bool")
    for field in ("changed_body_sections", "changed_sidecar_artifacts", "objective_delta_failures"):
        value = record.get(field)
        if not isinstance(value, list):
            errors.append(f"{label}_{field}_must_be_list")
        elif field == "changed_body_sections" and any(not isinstance(item, str) or not item for item in value):
            errors.append(f"{label}_changed_body_sections_items_must_be_nonempty_strings")
        elif field == "changed_sidecar_artifacts" and any(not isinstance(item, str) or not item for item in value):
            errors.append(f"{label}_changed_sidecar_artifacts_items_must_be_nonempty_strings")

    body_sections = record.get("changed_body_sections") if isinstance(record.get("changed_body_sections"), list) else []
    sidecars = record.get("changed_sidecar_artifacts") if isinstance(record.get("changed_sidecar_artifacts"), list) else []
    expected_failures = _objective_delta_failures(
        changed_body_sections=[item for item in body_sections if isinstance(item, str)],
        changed_sidecar_artifacts=[item for item in sidecars if isinstance(item, str)],
        metadata_only_change=record.get("metadata_only_change") is True,
        named_reader_gap=record.get("named_reader_gap", "") if isinstance(record.get("named_reader_gap"), str) else "",
        body_change_summary=record.get("body_change_summary", "") if isinstance(record.get("body_change_summary"), str) else "",
        validator_or_test_surface=record.get("validator_or_test_surface", "") if isinstance(record.get("validator_or_test_surface"), str) else "",
        regression_fixture=record.get("regression_fixture", "") if isinstance(record.get("regression_fixture"), str) else "",
        not_padding_rationale=record.get("not_padding_rationale", "") if isinstance(record.get("not_padding_rationale"), str) else "",
        rendered_readback_status=record.get("rendered_readback_status", "")
        if isinstance(record.get("rendered_readback_status"), str)
        else "",
    )
    actual_failures = record.get("objective_delta_failures")
    if not isinstance(actual_failures, list):
        actual_failures = []
    if sorted(actual_failures) != sorted(expected_failures):
        errors.append(f"{label}_objective_delta_failures_mismatch")

    expected_class = "reader_facing_body_delta" if not expected_failures else "non_progress_delta"
    if record.get("objective_delta_class") != expected_class:
        errors.append(f"{label}_objective_delta_class_mismatch")
    expected_verdict = "accepted" if expected_class == "reader_facing_body_delta" else "blocked"
    if record.get("delta_verdict") != expected_verdict:
        errors.append(f"{label}_delta_verdict_mismatch")
    if record.get("artifact_mode") != "local_objective_delta_record_not_prose_quality_certificate":
        errors.append(f"{label}_bad_artifact_mode")
    _validate_nonclaims(record.get("nonclaim_boundary"), f"{label}.nonclaim_boundary", errors)



def _validate_foundation_contract(payload: dict[str, Any], errors: list[str]) -> None:
    from aipostdoc.audit.legacy.validation import _validate_nonclaims
    if payload.get("schema_version") != AUDIT_REPLICATE_FOUNDATION_CONTRACT_SCHEMA_VERSION:
        errors.append("foundation_contract_bad_schema_version")
    if payload.get("paper_id") != BGS_PAPER_ID:
        errors.append("foundation_contract_paper_id_must_be_BGS")
    if payload.get("contract_status") != "local_foundation_contract_not_foundation_generation":
        errors.append("foundation_contract_status_must_be_local_contract_not_generation")
    if payload.get("artifact_mode") != "local_contract_surface_not_foundation_generation":
        errors.append("foundation_contract_bad_artifact_mode")
    _validate_nonclaims(payload.get("nonclaim_boundary"), "foundation_contract.nonclaim_boundary", errors)

    gate = payload.get("foundation_gate")
    if not isinstance(gate, dict):
        errors.append("foundation_contract_missing_foundation_gate")
        gate = {}
    if gate.get("gate_id") != "foundation_derivation_gate":
        errors.append("foundation_contract_gate_id_must_be_foundation_derivation_gate")
    if gate.get("gate_status") != "contract_required_before_debugging":
        errors.append("foundation_contract_gate_status_must_require_pre_debugging_contract")
    must_precede = gate.get("must_precede")
    if not isinstance(must_precede, list):
        errors.append("foundation_contract_must_precede_must_be_list")
        must_precede = []
    for phase_id in (
        "candidate_tree_gate",
        "executable_model_gate",
        "cross_implementation_alignment_gate",
        "figure_table_appendix_replication_gate",
        "best_available_reconstruction_gate",
        "final_report_and_code_package_gate",
    ):
        if phase_id not in must_precede:
            errors.append(f"foundation_contract_missing_must_precede:{phase_id}")
    for field in ("allowed_claim", "forbidden_claim"):
        if not isinstance(gate.get(field), str) or not gate.get(field):
            errors.append(f"foundation_contract_gate_missing_{field}")
    forbidden_claim = gate.get("forbidden_claim")
    if isinstance(forbidden_claim, str):
        lowered = forbidden_claim.lower()
        for boundary in ("does not generate", "final scientific truth"):
            if boundary not in lowered:
                errors.append(f"foundation_contract_gate_forbidden_claim_missing_boundary:{boundary}")

    roles = payload.get("selected_foundation_roles")
    if not isinstance(roles, list):
        errors.append("foundation_contract_selected_foundation_roles_must_be_list")
        roles = []
    roles_by_id = {
        role.get("role_id"): role
        for role in roles
        if isinstance(role, dict) and isinstance(role.get("role_id"), str)
    }
    for role_id in (
        "primary_canonical_model",
        "predecessor_or_extension_sources",
        "executable_baseline_or_no_run_certificate",
    ):
        role = roles_by_id.get(role_id)
        if role is None:
            errors.append(f"foundation_contract_missing_foundation_role:{role_id}")
            continue
        if not isinstance(role.get("status"), str) or not role.get("status"):
            errors.append(f"foundation_contract_role_missing_status:{role_id}")
        if not isinstance(role.get("description"), str) or not role.get("description"):
            errors.append(f"foundation_contract_role_missing_description:{role_id}")

    obligations = payload.get("required_obligations")
    if not isinstance(obligations, list):
        errors.append("foundation_contract_required_obligations_must_be_list")
        obligations = []
    required_obligations = (
        "durable_source_corpus_manifest",
        "source_equation_sequence",
        "source_grounded_notation_map",
        "derivation_obligation_ledger",
        "assumption_inventory",
        "code_or_no_run_alignment",
        "project_delta_map",
        "reader_comprehension_repair_pass",
        "nonclaim_boundary_preserved",
    )
    for obligation in required_obligations:
        if obligation not in obligations:
            errors.append(f"foundation_contract_missing_required_obligation:{obligation}")

    obligation_map = payload.get("obligation_artifact_map")
    if not isinstance(obligation_map, dict):
        errors.append("foundation_contract_obligation_artifact_map_must_be_object")
        obligation_map = {}
    for obligation in required_obligations:
        artifacts = obligation_map.get(obligation)
        if not isinstance(artifacts, list) or not artifacts:
            errors.append(f"foundation_contract_missing_obligation_artifacts:{obligation}")
            continue
        for artifact in artifacts:
            if not isinstance(artifact, str) or not artifact:
                errors.append(f"foundation_contract_bad_obligation_artifact:{obligation}")

    shortcuts = payload.get("forbidden_shortcuts")
    if not isinstance(shortcuts, list):
        errors.append("foundation_contract_forbidden_shortcuts_must_be_list")
        shortcuts = []
    for shortcut in (
        "broad_debugging_before_foundation",
        "synthetic_foundation_without_source_sequence",
        "artifact_synthesis_before_foundation",
        "paper_error_claim_before_source_derivation",
        "code_or_author_package_treated_as_oracle",
        "row_count_or_page_count_treated_as_derivation_progress",
        "final_truth_or_product_claim_from_contract",
    ):
        if shortcut not in shortcuts:
            errors.append(f"foundation_contract_missing_forbidden_shortcut:{shortcut}")

    diagnostics = payload.get("early_diagnostics")
    if not isinstance(diagnostics, list):
        errors.append("foundation_contract_early_diagnostics_must_be_list")
        diagnostics = []
    for diagnostic in (
        "validate_foundation_contract",
        "validate_foundation_workbench_scaffolds",
        "check_selected_foundation_roles_present",
        "check_obligation_artifact_map_present",
        "check_forbidden_shortcuts_preserved",
        "check_nonclaim_boundary_preserved",
    ):
        if diagnostic not in diagnostics:
            errors.append(f"foundation_contract_missing_early_diagnostic:{diagnostic}")

    allowed_next = payload.get("allowed_next_actions")
    if not isinstance(allowed_next, list):
        errors.append("foundation_contract_allowed_next_actions_must_be_list")
        allowed_next = []
    for action in (
        "write_local_foundation_workbench_scaffold",
        "write_source_led_foundation_artifacts_after_target_authorized",
        "write_precise_no_run_certificate_if_foundation_route_blocked",
        "expand_hypothesis_nodes_only_after_foundation_or_explicit_delta_gap",
    ):
        if action not in allowed_next:
            errors.append(f"foundation_contract_missing_allowed_next_action:{action}")

    blocked = payload.get("blocked_without_extra_authorization")
    if not isinstance(blocked, list):
        errors.append("foundation_contract_blocked_without_authorization_must_be_list")
        blocked = []
    for action in ("bounded_public_retrieval", "run_dynare_runtime", "run_pydsge_runtime", "run_broad_mcmc"):
        if action not in blocked:
            errors.append(f"foundation_contract_missing_blocked_action:{action}")



def _validate_foundation_workbench(payloads: dict[str, dict[str, Any]], errors: list[str]) -> None:
    from aipostdoc.audit.legacy.scientific_artifacts import _foundation_workbench_payloads
    expected_payloads = _foundation_workbench_payloads()
    for relative_path, expected in expected_payloads.items():
        payload = payloads.get(relative_path)
        label = relative_path.replace("/", ".").removesuffix(".json")
        if not isinstance(payload, dict):
            errors.append(f"foundation_workbench_missing_payload:{relative_path}")
            continue
        _validate_foundation_workbench_payload(payload, expected, label, errors)



def _validate_foundation_workbench_payload(
    payload: dict[str, Any],
    expected: dict[str, Any],
    label: str,
    errors: list[str],
) -> None:
    from aipostdoc.audit.legacy.validation import _validate_nonclaims
    if payload.get("schema_version") != AUDIT_REPLICATE_FOUNDATION_WORKBENCH_SCHEMA_VERSION:
        errors.append(f"{label}_bad_schema_version")
    if payload.get("paper_id") != BGS_PAPER_ID:
        errors.append(f"{label}_paper_id_must_be_BGS")
    if payload.get("workbench_id") != expected["workbench_id"]:
        errors.append(f"{label}_bad_workbench_id")
    if payload.get("obligation_id") != expected["obligation_id"]:
        errors.append(f"{label}_bad_obligation_id")
    if payload.get("workbench_status") != "local_scaffold_only_not_source_derived_foundation":
        errors.append(f"{label}_status_must_be_local_scaffold_only")
    if payload.get("foundation_contract_dependency") != "foundation_contract.json":
        errors.append(f"{label}_missing_foundation_contract_dependency")
    if payload.get("artifact_mode") != "local_foundation_workbench_scaffold_not_derivation":
        errors.append(f"{label}_bad_artifact_mode")
    if payload.get("entry_status") != expected["entry_status"]:
        errors.append(f"{label}_bad_entry_status")

    required_fields = payload.get("required_entry_fields")
    if not isinstance(required_fields, list):
        errors.append(f"{label}_required_entry_fields_must_be_list")
        required_fields = []
    for field in expected["required_entry_fields"]:
        if field not in required_fields:
            errors.append(f"{label}_missing_required_entry_field:{field}")

    entries = payload.get("entries")
    if not isinstance(entries, list):
        errors.append(f"{label}_entries_must_be_list")
        entries = []
    for index, entry in enumerate(entries, start=1):
        if not isinstance(entry, dict):
            errors.append(f"{label}_entry_{index}_must_be_object")
            continue
        for field in expected["required_entry_fields"]:
            if field not in entry:
                errors.append(f"{label}_entry_{index}_missing_field:{field}")
        status_text = " ".join(str(value).lower() for value in entry.values())
        for forbidden in ("complete", "final", "truth", "product_ready", "accepted_foundation"):
            if forbidden in status_text:
                errors.append(f"{label}_entry_{index}_overclaims:{forbidden}")

    for text_field in ("allowed_claim", "forbidden_claim", "required_future_action"):
        if not isinstance(payload.get(text_field), str) or not payload.get(text_field):
            errors.append(f"{label}_missing_{text_field}")
    forbidden_claim = payload.get("forbidden_claim")
    if isinstance(forbidden_claim, str):
        lowered = forbidden_claim.lower()
        for phrase in ("does not extract", "final scientific truth"):
            if phrase not in lowered:
                errors.append(f"{label}_forbidden_claim_missing_boundary:{phrase}")

    vetoes = payload.get("veto_if_filled_without")
    if not isinstance(vetoes, list) or not vetoes:
        errors.append(f"{label}_veto_if_filled_without_must_be_nonempty_list")
    _validate_nonclaims(payload.get("nonclaim_boundary"), f"{label}.nonclaim_boundary", errors)



def _validate_stop_checks(
    records: list[dict[str, Any]],
    errors: list[str],
    *,
    historical_v38_prefix_count: int = 0,
    expected_paper_id: str = BGS_PAPER_ID,
    required_nonclaims: tuple[str, ...] | list[str] = BGS_REQUIRED_NONCLAIMS,
) -> None:
    for index, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            errors.append(f"stop_check_{index}_row_must_be_object")
            continue
        _validate_stop_check_row(
            record,
            index,
            errors,
            allow_legacy_v38_endpoint=index <= historical_v38_prefix_count,
            expected_paper_id=expected_paper_id,
            required_nonclaims=required_nonclaims,
        )



def _validate_stop_check_row(
    record: dict[str, Any],
    index: int,
    errors: list[str],
    *,
    allow_legacy_v38_endpoint: bool = False,
    expected_paper_id: str = BGS_PAPER_ID,
    required_nonclaims: tuple[str, ...] | list[str] = BGS_REQUIRED_NONCLAIMS,
) -> None:
    from aipostdoc.audit.legacy.frontier_projection import _invalid_stop_conditions, _legacy_v38_invalid_stop_conditions, _legacy_v38_valid_stop_condition, _valid_stop_condition
    from aipostdoc.audit.legacy.scheduler_validation import _validate_scheduler_operation_id
    from aipostdoc.audit.legacy.validation import _validate_required_nonclaims
    label = f"stop_check_{index}"
    expected_fields = {
        "schema_version",
        "paper_id",
        "endpoint_status",
        "safe_frontier_status",
        "senior_PI_boundary_status",
        "budget_frontier_status",
        "valid_stop_condition",
        "invalid_stop_conditions",
        "stop_verdict",
        "next_safe_node_or_true_blocker",
        "stop_note",
        "declared_safe_frontier_status",
        "ledger_safe_frontier_status",
        "declared_senior_PI_boundary_status",
        "ledger_senior_PI_boundary_status",
        "frontier_ledger_open_safe_node_ids",
        "frontier_ledger_open_protected_node_ids",
        "frontier_ledger_true_blocker_node_ids",
        "ledger_cross_check_errors",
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
    if record.get("schema_version") != AUDIT_REPLICATE_STOP_CHECK_SCHEMA_VERSION:
        errors.append(f"{label}_bad_schema_version")
    if record.get("paper_id") != expected_paper_id:
        errors.append(f"{label}_paper_id_mismatch")
    endpoint_status = record.get("endpoint_status")
    safe_frontier_status = record.get("safe_frontier_status")
    senior_pi_boundary_status = record.get("senior_PI_boundary_status")
    budget_frontier_status = record.get("budget_frontier_status")
    if endpoint_status not in STOP_ENDPOINT_STATUSES:
        errors.append(f"{label}_bad_endpoint_status:{endpoint_status}")
    if safe_frontier_status not in STOP_SAFE_FRONTIER_STATUSES:
        errors.append(f"{label}_bad_safe_frontier_status:{safe_frontier_status}")
    if senior_pi_boundary_status not in STOP_SENIOR_PI_BOUNDARY_STATUSES:
        errors.append(f"{label}_bad_senior_PI_boundary_status:{senior_pi_boundary_status}")
    if budget_frontier_status not in STOP_BUDGET_FRONTIER_STATUSES:
        errors.append(f"{label}_bad_budget_frontier_status:{budget_frontier_status}")

    valid_condition_fn = _legacy_v38_valid_stop_condition if allow_legacy_v38_endpoint else _valid_stop_condition
    invalid_conditions_fn = (
        _legacy_v38_invalid_stop_conditions if allow_legacy_v38_endpoint else _invalid_stop_conditions
    )
    expected_valid_condition = valid_condition_fn(
        endpoint_status=str(endpoint_status),
        safe_frontier_status=str(safe_frontier_status),
        senior_pi_boundary_status=str(senior_pi_boundary_status),
        budget_frontier_status=str(budget_frontier_status),
    )
    expected_invalid_conditions = invalid_conditions_fn(
        endpoint_status=str(endpoint_status),
        safe_frontier_status=str(safe_frontier_status),
        senior_pi_boundary_status=str(senior_pi_boundary_status),
        budget_frontier_status=str(budget_frontier_status),
        ledger_cross_check_errors=record.get("ledger_cross_check_errors")
        if isinstance(record.get("ledger_cross_check_errors"), list)
        else [],
    )
    if record.get("valid_stop_condition") != expected_valid_condition:
        errors.append(f"{label}_valid_stop_condition_mismatch")
    invalid_conditions = record.get("invalid_stop_conditions")
    if not isinstance(invalid_conditions, list):
        errors.append(f"{label}_invalid_stop_conditions_must_be_list")
        invalid_conditions = []
    if invalid_conditions != expected_invalid_conditions:
        errors.append(f"{label}_invalid_stop_conditions_mismatch")
    expected_verdict = (
        "accepted"
        if expected_valid_condition is not None and not record.get("ledger_cross_check_errors")
        else "blocked"
    )
    if record.get("stop_verdict") != expected_verdict:
        errors.append(f"{label}_stop_verdict_mismatch")
    if expected_verdict == "blocked" and not expected_invalid_conditions:
        errors.append(f"{label}_blocked_stop_missing_invalid_condition")
    if not isinstance(record.get("next_safe_node_or_true_blocker"), str) or not record.get(
        "next_safe_node_or_true_blocker"
    ):
        errors.append(f"{label}_missing_next_safe_node_or_true_blocker")
    if record.get("artifact_mode") != "local_stop_enforcement_record_not_long_running_supervisor":
        errors.append(f"{label}_bad_artifact_mode")
    for field in (
        "declared_safe_frontier_status",
        "ledger_safe_frontier_status",
        "declared_senior_PI_boundary_status",
        "ledger_senior_PI_boundary_status",
    ):
        if not isinstance(record.get(field), str) or not record.get(field):
            errors.append(f"{label}_{field}_must_be_nonempty_string")
    for field in (
        "frontier_ledger_open_safe_node_ids",
        "frontier_ledger_open_protected_node_ids",
        "frontier_ledger_true_blocker_node_ids",
        "ledger_cross_check_errors",
    ):
        value = record.get(field)
        if not isinstance(value, list):
            errors.append(f"{label}_{field}_must_be_list")
        elif any(not isinstance(item, str) or not item for item in value):
            errors.append(f"{label}_{field}_items_must_be_nonempty_strings")
    _validate_required_nonclaims(
        record.get("nonclaim_boundary"),
        required_nonclaims,
        f"{label}.nonclaim_boundary",
        errors,
    )



def _validate_frontier_nodes(
    records: list[dict[str, Any]],
    errors: list[str],
    *,
    expected_paper_id: str = BGS_PAPER_ID,
    required_nonclaims: tuple[str, ...] | list[str] = BGS_REQUIRED_NONCLAIMS,
) -> None:
    from aipostdoc.audit.legacy.scheduler_validation import _validate_frontier_node_row
    seen: set[str] = set()
    for index, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            errors.append(f"frontier_node_{index}_row_must_be_object")
            continue
        _validate_frontier_node_row(
            record,
            index,
            errors,
            require_close_gate=True,
            expected_paper_id=expected_paper_id,
            required_nonclaims=required_nonclaims,
        )
        node_id = record.get("node_id")
        if isinstance(node_id, str):
            if node_id in seen:
                errors.append(f"duplicate_frontier_node_id:{node_id}")
            seen.add(node_id)



__all__ = (
    "_validate_hypothesis_nodes",
    "_validate_hypothesis_node_row",
    "_validate_candidate_family_registry",
    "_validate_candidate_family_row",
    "_validate_runtime_rungs",
    "_validate_runtime_rung_row",
    "_validate_same_object_bridges",
    "_validate_same_object_bridge_row",
    "_validate_objective_deltas",
    "_validate_objective_delta_row",
    "_validate_foundation_contract",
    "_validate_foundation_workbench",
    "_validate_foundation_workbench_payload",
    "_validate_stop_checks",
    "_validate_stop_check_row",
    "_validate_frontier_nodes",
)
