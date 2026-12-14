from __future__ import annotations

from typing import Any

from aipostdoc.audit_replicate_profiles import ResolvedRunIdentity

from aipostdoc.audit.legacy.constants import (
    AUDIT_REPLICATE_CANDIDATE_FAMILY_REGISTRY_SCHEMA_VERSION,
    AUDIT_REPLICATE_HYPOTHESIS_NODE_SCHEMA_VERSION,
    AUDIT_REPLICATE_OBJECTIVE_DELTA_SCHEMA_VERSION,
    AUDIT_REPLICATE_STOP_CHECK_SCHEMA_VERSION,
    BGS_BACKTEST_STATUS,
    BGS_PAPER_ID,
    BGS_REQUIRED_NONCLAIMS,
)


def _object_surface_records() -> list[dict[str, Any]]:
    return [
        {
            "object_id": "bgs_restricted_active_lambda_paper_shadow",
            "paper_id": BGS_PAPER_ID,
            "claim_class": "restricted_forensic_reconstruction",
            "surface_name": "active-lambda paper-shadow",
            "surface_status": "restricted_surface_of_record",
            "data_window": "D447 scoped evidence",
            "parameter_vector_id": "D447 restricted surface records",
            "observable_set_id": "D447 scoped observables",
            "solver_route": "pydsge-Dynare scoped bridge plus OBC accepted-approximation boundary",
            "code_route": "package-local pydsge/Dynare evidence references",
            "output_target": BGS_BACKTEST_STATUS,
            "evidence_class": "candidate_surface_choice",
            "allowed_conclusions": [
                "restricted reconstruction surface of record",
                "same-surface diagnostics are meaningful for declared objects",
            ],
            "forbidden_conclusions": [
                "final_full_BGS_model",
                "final_BGS_truth",
                "exact_full_paper_replication",
            ],
        }
    ]



def _hypothesis_node_records() -> list[dict[str, Any]]:
    return [
        {
            "schema_version": AUDIT_REPLICATE_HYPOTHESIS_NODE_SCHEMA_VERSION,
            "node_id": "appendix_I_L_best_available_reconstruction",
            "lane": "Appendix I--L",
            "ambiguity": "missing exact same-object public posterior/table/figure routes",
            "hypothesis": "ranked best-available reconstructions under public and package-local evidence",
            "source_support": "D447 Appendix I--L route records and final committee-report sidecars",
            "code_support": "package-local BGS replay/backtest artifacts only",
            "diagnostic": "lane status must remain best-available unless same-object output route appears",
            "rank_score": 0.82,
            "current_status": "best_available",
            "falsifier": "new same-object author posterior/output/plotting/model artifacts",
            "nonclaim_boundary": "not_exact_same_object_appendix_I_L_replication",
        },
        {
            "schema_version": AUDIT_REPLICATE_HYPOTHESIS_NODE_SCHEMA_VERSION,
            "node_id": "obc_accepted_method_approximation",
            "lane": "OBC and lower-bound validation",
            "ambiguity": "official-mask exact structural validation not established",
            "hypothesis": "accepted-method approximation evidence is the correct restricted-report status",
            "source_support": "D447 OBC boundary records and final committee-report sidecars",
            "code_support": "package-local accepted-approximation and replay evidence only",
            "diagnostic": "lower-bound lane must not be promoted to exact validation without exact comparator",
            "rank_score": 0.78,
            "current_status": "best_available",
            "falsifier": "accepted same-object exact OBC comparator for official masks",
            "nonclaim_boundary": "not_exact_official_mask_OBC_structural_validation",
        },
    ]



def _candidate_family_registry_payload() -> dict[str, Any]:
    return {
        "schema_version": AUDIT_REPLICATE_CANDIDATE_FAMILY_REGISTRY_SCHEMA_VERSION,
        "paper_id": BGS_PAPER_ID,
        "registry_status": "local_candidate_family_scaffold_not_algorithmic_discovery",
        "artifact_mode": "local_candidate_family_registry_not_final_candidate_set",
        "source_led_rule": (
            "Candidate families may be expanded only after source/code/foundation evidence or an explicit "
            "delta gap justifies the branch."
        ),
        "ranking_policy": {
            "policy_status": "scaffolded_weights_not_empirical_ranking",
            "criteria": [
                {"criterion_id": "source_support", "weight": 0.30},
                {"criterion_id": "code_support", "weight": 0.20},
                {"criterion_id": "mathematical_coherence", "weight": 0.20},
                {"criterion_id": "diagnostic_performance", "weight": 0.15},
                {"criterion_id": "proximity_to_published_target", "weight": 0.15},
            ],
            "tie_breaker": "prefer the branch closest to canonical foundation and explicit source/code evidence",
        },
        "expansion_policy": {
            "expand_next": "highest_ranked_live_family_with_source_or_code_rationale",
            "do_not_expand_on": [
                "curiosity_only",
                "single_failed_runtime",
                "optimizer_convenience",
                "artifact_count_pressure",
            ],
            "required_before_runtime": [
                "family_id",
                "lead_node_ids_or_empty_scaffold_reason",
                "source_support_status",
                "code_support_status",
                "falsifier_policy",
                "nonclaim_boundary",
            ],
        },
        "candidate_families": [
            _candidate_family(
                "baseline_foundation_family",
                "Canonical baseline and predecessor foundation spine.",
                [],
                "baseline_required_before_extension_debugging",
                "foundation/source_equation_sequence.json",
                "code/code_or_no_run_alignment.json",
                0.88,
                "A different canonical foundation with stronger source/code proximity becomes available.",
            ),
            _candidate_family(
                "active_cbl_surface_family",
                "Active-liquidity and central-bank-liquidity surface interpretations.",
                [],
                "live_scaffold_from_D447_restricted_surface",
                "foundation/project_delta_map.json",
                "same_object_bridges.jsonl",
                0.78,
                "Same-object author artifact proves a different active-CBL interpretation.",
            ),
            _candidate_family(
                "appendix_i_l_reconstruction_family",
                "Appendix I--L best-available reconstruction lanes.",
                ["appendix_I_L_best_available_reconstruction"],
                "scientifically_closed_with_public_evidence_limits",
                "source_corpus/corpus_manifest.json",
                "best_reconstruction_verdicts.jsonl",
                0.74,
                "Public same-object posterior/output route appears for Appendix I--L.",
            ),
            _candidate_family(
                "obc_boundary_family",
                "OBC and accepted-approximation boundary interpretations.",
                ["obc_accepted_method_approximation"],
                "accepted_approximation_boundary_not_exact_validation",
                "foundation/derivation_obligation_ledger.json",
                "runtime_rungs.jsonl",
                0.70,
                "Exact official-mask OBC comparator validates or rejects the approximation boundary.",
            ),
            _candidate_family(
                "pydsge_dynare_bridge_family",
                "Restricted pydsge/Dynare same-surface bridge candidates.",
                [],
                "partial_bridge_scaffold_not_likelihood_equality",
                "code/code_or_no_run_alignment.json",
                "same_object_bridges.jsonl",
                0.69,
                "Function-level likelihood equality or mismatch is established on a declared same object.",
            ),
        ],
        "forbidden_conclusions": [
            "final_candidate_set",
            "algorithmic_candidate_discovery_completed",
            "exact_full_BGS_replication",
            "runtime_completed",
            "product_readiness",
            "final_scientific_truth",
        ],
        "allowed_claim": "The registry defines local candidate-family scaffolds and expansion rules.",
        "forbidden_claim": (
            "The registry does not discover candidates algorithmically, choose a final BGS model, "
            "run diagnostics, establish exact replication, or establish final scientific truth."
        ),
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def _candidate_family(
    family_id: str,
    description: str,
    seed_node_ids: list[str],
    family_status: str,
    required_source_artifact: str,
    required_code_or_diagnostic_artifact: str,
    lead_rank_score: float,
    falsifier: str,
) -> dict[str, Any]:
    return {
        "family_id": family_id,
        "description": description,
        "seed_node_ids": seed_node_ids,
        "family_status": family_status,
        "required_source_artifact": required_source_artifact,
        "required_code_or_diagnostic_artifact": required_code_or_diagnostic_artifact,
        "lead_rank_score": lead_rank_score,
        "source_support_status": "D447_replay_or_scaffold_only",
        "code_support_status": "D447_replay_or_scaffold_only",
        "expansion_status": "not_expanded_in_local_scaffold",
        "falsifier": falsifier,
        "next_action": "fill_source_code_and_diagnostic_evidence_before_expansion",
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def _hypothesis_node_payload(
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
    nonclaim_boundary: str,
) -> dict[str, Any]:
    return {
        "schema_version": AUDIT_REPLICATE_HYPOTHESIS_NODE_SCHEMA_VERSION,
        "node_id": node_id,
        "lane": lane,
        "ambiguity": ambiguity,
        "hypothesis": hypothesis,
        "source_support": source_support,
        "code_support": code_support,
        "diagnostic": diagnostic,
        "rank_score": rank_score,
        "current_status": "candidate_node_authored",
        "falsifier": falsifier,
        "nonclaim_boundary": nonclaim_boundary,
        "artifact_mode": "local_authoring_surface_not_algorithmic_search",
    }



def _stop_check_payload(
    *,
    endpoint_status: str,
    safe_frontier_status: str,
    senior_pi_boundary_status: str,
    budget_frontier_status: str,
    next_safe_node_or_true_blocker: str,
    stop_note: str | None,
    declared_safe_frontier_status: str | None = None,
    ledger_safe_frontier_status: str | None = None,
    declared_senior_pi_boundary_status: str | None = None,
    ledger_senior_pi_boundary_status: str | None = None,
    frontier_ledger_open_safe_node_ids: list[str] | None = None,
    frontier_ledger_open_protected_node_ids: list[str] | None = None,
    frontier_ledger_true_blocker_node_ids: list[str] | None = None,
    ledger_cross_check_errors: list[str] | None = None,
    scheduler_operation_id: str | None = None,
    identity: ResolvedRunIdentity | None = None,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.frontier_projection import _invalid_stop_conditions, _required_nonclaims_for_identity, _valid_stop_condition
    valid_condition = _valid_stop_condition(
        endpoint_status=endpoint_status,
        safe_frontier_status=safe_frontier_status,
        senior_pi_boundary_status=senior_pi_boundary_status,
        budget_frontier_status=budget_frontier_status,
    )
    ledger_errors = ledger_cross_check_errors or []
    invalid_conditions = _invalid_stop_conditions(
        endpoint_status=endpoint_status,
        safe_frontier_status=safe_frontier_status,
        senior_pi_boundary_status=senior_pi_boundary_status,
        budget_frontier_status=budget_frontier_status,
        ledger_cross_check_errors=ledger_errors,
    )
    payload = {
        "schema_version": AUDIT_REPLICATE_STOP_CHECK_SCHEMA_VERSION,
        "paper_id": identity.paper_id if identity is not None else BGS_PAPER_ID,
        "endpoint_status": endpoint_status,
        "safe_frontier_status": safe_frontier_status,
        "senior_PI_boundary_status": senior_pi_boundary_status,
        "budget_frontier_status": budget_frontier_status,
        "valid_stop_condition": valid_condition,
        "invalid_stop_conditions": invalid_conditions,
        "stop_verdict": "accepted" if valid_condition is not None and not ledger_errors else "blocked",
        "next_safe_node_or_true_blocker": next_safe_node_or_true_blocker,
        "stop_note": stop_note or "",
        "declared_safe_frontier_status": declared_safe_frontier_status or safe_frontier_status,
        "ledger_safe_frontier_status": ledger_safe_frontier_status or safe_frontier_status,
        "declared_senior_PI_boundary_status": declared_senior_pi_boundary_status or senior_pi_boundary_status,
        "ledger_senior_PI_boundary_status": ledger_senior_pi_boundary_status or senior_pi_boundary_status,
        "frontier_ledger_open_safe_node_ids": frontier_ledger_open_safe_node_ids or [],
        "frontier_ledger_open_protected_node_ids": frontier_ledger_open_protected_node_ids or [],
        "frontier_ledger_true_blocker_node_ids": frontier_ledger_true_blocker_node_ids or [],
        "ledger_cross_check_errors": ledger_errors,
        "artifact_mode": "local_stop_enforcement_record_not_long_running_supervisor",
        "nonclaim_boundary": _required_nonclaims_for_identity(identity),
    }
    if scheduler_operation_id is not None:
        payload["scheduler_operation_id"] = scheduler_operation_id
    return payload



def _objective_delta_payload(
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
    from aipostdoc.audit.legacy.frontier_projection import _objective_delta_failures
    failures = _objective_delta_failures(
        changed_body_sections=changed_body_sections,
        changed_sidecar_artifacts=changed_sidecar_artifacts,
        metadata_only_change=metadata_only_change,
        named_reader_gap=named_reader_gap,
        body_change_summary=body_change_summary,
        validator_or_test_surface=validator_or_test_surface,
        regression_fixture=regression_fixture,
        not_padding_rationale=not_padding_rationale,
        rendered_readback_status=rendered_readback_status,
    )
    delta_class = "reader_facing_body_delta" if not failures else "non_progress_delta"
    return {
        "schema_version": AUDIT_REPLICATE_OBJECTIVE_DELTA_SCHEMA_VERSION,
        "paper_id": BGS_PAPER_ID,
        "delta_id": delta_id,
        "previous_artifact": previous_artifact,
        "current_artifact": current_artifact,
        "objective": objective,
        "named_reader_gap": named_reader_gap,
        "changed_body_sections": changed_body_sections,
        "changed_sidecar_artifacts": changed_sidecar_artifacts,
        "metadata_only_change": metadata_only_change,
        "body_change_summary": body_change_summary,
        "validator_or_test_surface": validator_or_test_surface,
        "regression_fixture": regression_fixture,
        "not_padding_rationale": not_padding_rationale,
        "rendered_readback_status": rendered_readback_status,
        "objective_delta_class": delta_class,
        "delta_verdict": "accepted" if delta_class == "reader_facing_body_delta" else "blocked",
        "objective_delta_failures": failures,
        "artifact_mode": "local_objective_delta_record_not_prose_quality_certificate",
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS) + [nonclaim_boundary],
    }



__all__ = (
    "_object_surface_records",
    "_hypothesis_node_records",
    "_candidate_family_registry_payload",
    "_candidate_family",
    "_hypothesis_node_payload",
    "_stop_check_payload",
    "_objective_delta_payload",
)
