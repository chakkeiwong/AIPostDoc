#!/usr/bin/env python3
"""Validate the audit-replicate controller lane mission control."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
LANE_RELATIVE = Path("docs/AIpostdoc/audit_replicate_controller")

ACTIVE_FRONTIER_SCHEMA_VERSION = "audit_replicate_active_frontier.v1"
ACTIVE_FRONTIER_BEGIN = "<!-- BEGIN AUDIT_REPLICATE_ACTIVE_FRONTIER_CONTRACT -->"
ACTIVE_FRONTIER_END = "<!-- END AUDIT_REPLICATE_ACTIVE_FRONTIER_CONTRACT -->"
ACTIVE_FRONTIER_FIELDS = (
    "schema_version",
    "milestone_id",
    "phase_id",
    "status",
    "plan_file",
    "next_action_class",
)

REQUIRED_NONCLAIMS = {
    "product_readiness",
    "universal_paper_replication",
    "exact_replication_without_same_object_evidence",
    "final_scientific_truth",
}

GATE_ENGINE_REGISTRY_HISTORY = {
    "completed_at": "2026-07-08",
    "result_note": (
        "docs/AIpostdoc/audit_replicate_controller/"
        "bgs_process_history_monograph_2026_07_07/full_corpus_history/phase25_result.md"
    ),
}

GATE_ENGINE_COMPLETED_HISTORY = {
    "milestone_id": "arc_milestone_03_gate_engine",
    "status": "complete_with_limits_phase_templates_repair_policy_and_protected_actions",
    "plan_file": "docs/plans/bgs_process_history_full_corpus_phase26_protected_action_authorization_subplan_2026_07_08.md",
    "result_note": (
        "docs/AIpostdoc/audit_replicate_controller/"
        "bgs_process_history_monograph_2026_07_07/full_corpus_history/phase26_result.md"
    ),
}

V38_SCHEDULER_HISTORY = {
    "artifact_class": "audit_replicate_v38_local_scheduler_loop",
    "milestone_id": "arc_milestone_03_gate_engine",
    "status": "complete_with_limits_local_deterministic_scheduler_not_live_worker_autonomy",
    "plan_file": "docs/plans/audit_replicate_v38_live_supervised_scheduler_goal_plan_2026_07_10.md",
    "result_note": "docs/AIpostdoc/results/audit_replicate_v38_phase0_1_scheduler_loop_result_2026_07_10.md",
    "reset_memo": "docs/AIpostdoc/reset_memos/audit_replicate_v38_phase0_1_scheduler_loop_reset_memo_2026_07_10.md",
}

V39_PHASE0_1_HISTORY = {
    "artifact_class": "audit_replicate_v39_phase0_1_evidence_bound_repair",
    "milestone_id": "arc_milestone_03_gate_engine",
    "status": "passed_with_limits_phase2_not_authorized",
    "plan_file": "docs/plans/audit_replicate_v39_controller_repair_master_program_2026_07_11.md",
    "result_note": "docs/AIpostdoc/results/audit_replicate_v39_phase01_evidence_bound_transitions_result_2026_07_11.md",
    "reset_memo": "docs/AIpostdoc/reset_memos/audit_replicate_v39_phase01_evidence_bound_transitions_reset_memo_2026_07_11.md",
    "review_record": "docs/reviews/audit_replicate_v39_phase01_implementation_codex_fallback_review_r4_2026_07_11.md",
    "terminal_handoff": "docs/plans/audit_replicate_v39_visible_stop_handoff_2026_07_11.md",
}

V39_PHASE02_BLOCKER_HISTORY = {
    "artifact_class": "audit_replicate_v39_phase02_material_review_blocker",
    "milestone_id": "arc_milestone_03_gate_engine",
    "status": "blocked_max_material_review_rounds_exhausted",
    "plan_file": "docs/plans/audit_replicate_v39_phase02_target_neutral_run_subplan_2026_07_11.md",
    "result_note": "docs/AIpostdoc/results/audit_replicate_v39_phase02_target_neutral_run_result_2026_07_11.md",
    "reset_memo": "docs/AIpostdoc/reset_memos/audit_replicate_v39_phase02_target_neutral_run_blocker_reset_memo_2026_07_12.md",
    "review_record": "docs/reviews/audit_replicate_v39_phase02_material_codex_fallback_review_r5_2026_07_12.md",
    "terminal_handoff": "docs/plans/audit_replicate_v39_visible_stop_handoff_2026_07_11.md",
}

V39_PHASE02_ACCEPTED_HISTORY = {
    "artifact_class": "audit_replicate_v39_phase02_target_neutral_run",
    "milestone_id": "arc_milestone_03_gate_engine",
    "status": "passed_with_limits_phase03a_not_authorized",
    "plan_file": "docs/plans/audit_replicate_v39_phase02_target_neutral_run_subplan_2026_07_11.md",
    "result_note": "docs/AIpostdoc/results/audit_replicate_v39_phase02_target_neutral_run_result_2026_07_11.md",
    "reset_memo": "docs/AIpostdoc/reset_memos/audit_replicate_v39_phase02_target_neutral_run_reset_memo_2026_07_12.md",
    "review_record": "docs/reviews/audit_replicate_v39_phase02_material_codex_fallback_review_r6_2026_07_12.md",
    "review_supplement": "docs/reviews/audit_replicate_v39_phase02_material_review_r6_supplement_2026_07_12.md",
    "candidate_binding": "f12b7b0d67b3c218139f7dac7ad06fe9d0ef8039236efb2285f0edae4ff41cca",
}

V39_PHASE03A_DESIGN_HISTORY = {
    "artifact_class": "audit_replicate_v39_phase03a_design_review",
    "milestone_id": "arc_milestone_03_gate_engine",
    "status": "agreed_design_only_execution_not_authorized",
    "plan_file": "docs/plans/audit_replicate_v39_phase03a_worker_output_quarantine_subplan_2026_07_11.md",
    "plan_sha256": "05a99cf7f2661d87127250891f1c4714f34bc8c999e2e318585b72a90e7c995f",
    "review_record": "docs/reviews/audit_replicate_v39_phase03a_design_codex_fallback_review_r5_2026_07_12.md",
    "review_sha256": "bc06b4a1e6ec9311fccc65ea09f9d5ef93d2459e1158561d5be32ea332b370ca",
    "execution_status": "not_authorized",
}

PHASE02_AUTHORIZATION_FRONTIER = {
    "phase_id": "v39_phase02_authorization_decision",
    "status": "blocked",
    "next_action_class": "phase02_explicit_authorization_required",
    "blocked_reason": "phase02_execution_not_authorized",
}

PHASE02_EXECUTION_FRONTIER = {
    "phase_id": "v39_phase02_target_neutral_run_substrate",
    "status": "in_progress",
    "next_action_class": "target_neutral_profile_substrate",
}

PHASE02_MATERIAL_REVIEW_BLOCKER_FRONTIER = {
    "phase_id": "v39_phase02_material_review_blocker",
    "status": "blocked",
    "next_action_class": "phase02_human_direction_required",
    "blocked_reason": "phase02_material_review_round_limit_exhausted",
}

PHASE02_PACKET_ONLY_R6_FRONTIER = {
    "phase_id": "v39_phase02_packet_only_r6_review",
    "status": "in_progress",
    "next_action_class": "phase02_packet_only_r6_review",
}

PHASE02_PACKET_ONLY_R6_EXCEPTION = {
    "exception_id": "phase02_packet_only_r6_2026_07_12",
    "authorization_source": "explicit_human_user_message",
    "round": 6,
    "maximum_uses": 1,
    "uses_started": 1,
    "uses_completed": 1,
    "status": "consumed_agree",
    "candidate_binding": "f12b7b0d67b3c218139f7dac7ad06fe9d0ef8039236efb2285f0edae4ff41cca",
    "candidate_files_must_remain_unchanged": True,
    "supplement": "docs/reviews/audit_replicate_v39_phase02_material_review_r6_supplement_2026_07_12.md",
    "review_record": "docs/reviews/audit_replicate_v39_phase02_material_codex_fallback_review_r6_2026_07_12.md",
    "verdict": "AGREE",
    "allowed_scope": [
        "src/dynaremcp/cli.py:1-43",
        "src/dynaremcp/cli.py:439-889",
        "src/dynaremcp/cli.py:1266-1496",
        "docs/plans/audit_replicate_v39_phase02_target_neutral_run_subplan_2026_07_11.md:1-90",
        "docs/plans/audit_replicate_v39_phase02_target_neutral_run_subplan_2026_07_11.md:246-323",
        "docs/plans/audit_replicate_v39_phase02_target_neutral_run_subplan_2026_07_11.md:338-394",
    ],
    "forbidden_scope": [
        "candidate_file_edits",
        "second_r6_or_r7",
        "phase02_promotion_before_agree",
        "phase03a_planning_or_execution",
    ],
}

PHASE03A_AUTHORIZATION_FRONTIER = {
    "phase_id": "v39_phase03a_authorization_decision",
    "status": "blocked",
    "next_action_class": "phase03a_explicit_authorization_required",
    "blocked_reason": "phase03a_execution_not_authorized",
}

PHASE03A_AUTHORIZATION_STATE = {
    "status": "not_authorized",
    "execution_authorized": False,
    "authorization_source": None,
    "required_authority": "new_explicit_human_phase03a_execution_authorization",
    "accepted_plan_sha256": V39_PHASE03A_DESIGN_HISTORY["plan_sha256"],
    "accepted_review_sha256": V39_PHASE03A_DESIGN_HISTORY["review_sha256"],
}

PHASE03A_LOCK_UNIFICATION_FRONTIER = {
    "phase_id": "v39_phase03a_lock_unification",
    "status": "in_progress",
    "next_action_class": "phase03a_bound_writer_lock_unification",
}

PHASE03A_QUARANTINE_FRONTIER = {
    "phase_id": "v39_phase03a_worker_output_quarantine",
    "status": "in_progress",
    "next_action_class": "phase03a_worker_output_quarantine_implementation",
}

PHASE03B_AUTHORIZATION_FRONTIER = {
    "phase_id": "v39_phase03b_authorization_decision",
    "status": "blocked",
    "next_action_class": "phase03b_explicit_authorization_required",
    "blocked_reason": "phase03b_execution_not_authorized",
}

FRESH_PAPER_PILOT_FRONTIER = {
    "milestone_id": "arc_milestone_05_fresh_small_paper_pilot",
    "phase_id": "fresh_paper_pilot_hansen_reader_report_and_code_package",
    "status": "in_progress",
    "next_action_class": "reader_report_and_code_package",
    "plan_file": (
        "docs/plans/"
        "audit_replicate_fresh_paper_pilot_phase05_hansen_reader_report_and_code_package_2026_07_13.md"
    ),
}

SECOND_PAPER_GENERALIZATION_FRONTIER = {
    "milestone_id": "arc_milestone_07_second_paper_generalization_pilot",
    "phase_id": "second_paper_born_pfeifer_table4_fresh_preflight_authorization",
    "status": "blocked",
    "next_action_class": "born_pfeifer_table4_fresh_paired_preflight_authorization_required",
    "plan_file": (
        "docs/plans/"
        "audit_replicate_second_paper_born_pfeifer_two_definition_table4_runtime_2026_07_13.md"
    ),
}

SECOND_PAPER_PREFLIGHT_EXECUTION_FRONTIER = {
    "milestone_id": "arc_milestone_07_second_paper_generalization_pilot",
    "phase_id": "second_paper_born_pfeifer_table4_fresh_preflight_execution",
    "status": "in_progress",
    "next_action_class": "born_pfeifer_table4_fresh_paired_preflight_execute_and_assess",
    "plan_file": (
        "docs/plans/"
        "audit_replicate_second_paper_born_pfeifer_two_definition_table4_runtime_2026_07_13.md"
    ),
}

SECOND_PAPER_EXPANSION_AUTHORIZATION_FRONTIER = {
    "milestone_id": "arc_milestone_07_second_paper_generalization_pilot",
    "phase_id": "second_paper_born_pfeifer_table4_composite_expansion_authorization",
    "status": "blocked",
    "next_action_class": "born_pfeifer_table4_fourteen_case_expansion_authorization_required",
    "plan_file": (
        "docs/plans/"
        "audit_replicate_second_paper_born_pfeifer_two_definition_table4_runtime_2026_07_13.md"
    ),
}

SECOND_PAPER_EXPANSION_EXECUTION_FRONTIER = {
    "milestone_id": "arc_milestone_07_second_paper_generalization_pilot",
    "phase_id": "second_paper_born_pfeifer_table4_composite_expansion_execution",
    "status": "in_progress",
    "next_action_class": "born_pfeifer_table4_fourteen_case_expansion_execute_and_assess",
    "plan_file": (
        "docs/plans/"
        "audit_replicate_second_paper_born_pfeifer_two_definition_table4_runtime_2026_07_13.md"
    ),
}

SECOND_PAPER_REPORT_PACKAGE_FRONTIER = {
    "milestone_id": "arc_milestone_07_second_paper_generalization_pilot",
    "phase_id": "second_paper_born_pfeifer_reader_report_and_code_package",
    "status": "in_progress",
    "next_action_class": "born_pfeifer_reader_report_package_and_material_review",
    "plan_file": (
        "docs/plans/"
        "audit_replicate_academic_science_pivot_visible_execution_runbook_2026_07_14.md"
    ),
}

PRODUCT_READINESS_REVIEW_FRONTIER = {
    "milestone_id": "arc_milestone_06_product_readiness_review",
    "phase_id": "audit_replicate_product_readiness_review",
    "status": "in_progress",
    "next_action_class": "assess_reliability_scientific_validity_and_usability",
    "plan_file": (
        "docs/plans/"
        "audit_replicate_academic_science_pivot_visible_execution_runbook_2026_07_14.md"
    ),
}

GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_FRONTIER = {
    "milestone_id": "arc_milestone_08_generic_reviewed_evidence_vertical_slice",
    "phase_id": "generic_reviewed_evidence_end_to_end_vertical_slice",
    "status": "planned",
    "next_action_class": (
        "implement_generic_controller_owned_frozen_evidence_vertical_slice"
    ),
    "plan_file": (
        "docs/plans/"
        "audit_replicate_generic_reviewed_evidence_vertical_slice_2026_07_14.md"
    ),
}

THIRD_CASE_GENERIC_INTAKE_FRONTIER = {
    "milestone_id": "arc_milestone_09_third_case_generic_intake_pilot",
    "phase_id": "third_case_target_selection_and_generic_intake",
    "status": "planned",
    "next_action_class": "select_third_case_and_normalize_fresh_evidence_intake",
    "plan_file": (
        "docs/plans/"
        "audit_replicate_third_case_generic_intake_pilot_2026_07_14.md"
    ),
}

AGUIAR_GOPINATH_SOURCE_CLOSURE_FRONTIER = {
    "milestone_id": (
        "arc_milestone_10_aguiar_gopinath_source_closure_and_runtime_contract"
    ),
    "phase_id": "aguiar_gopinath_source_closure_and_runtime_contract",
    "status": "planned",
    "next_action_class": (
        "close_method_sources_and_freeze_target_specific_runtime_contract"
    ),
    "plan_file": (
        "docs/plans/"
        "audit_replicate_aguiar_gopinath_source_closure_and_runtime_contract_2026_07_14.md"
    ),
}

AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_FRONTIER = {
    "milestone_id": "arc_milestone_11_aguiar_gopinath_table5_runtime_authorization",
    "phase_id": "aguiar_gopinath_table5_runtime_authorization",
    "status": "blocked",
    "next_action_class": "exact_aguiar_gopinath_table5_runtime_authorization_required",
    "blocked_reason": "aguiar_gopinath_table5_generated_model_and_runtime_not_authorized",
    "plan_file": AGUIAR_GOPINATH_SOURCE_CLOSURE_FRONTIER["plan_file"],
}

AGUIAR_GOPINATH_RUNTIME_EXECUTION_FRONTIER = {
    "milestone_id": "arc_milestone_11_aguiar_gopinath_table5_runtime_authorization",
    "phase_id": "aguiar_gopinath_table5_runtime_execution",
    "status": "planned",
    "next_action_class": "implement_validate_and_execute_authorized_aguiar_gopinath_table5_runtime",
    "plan_file": AGUIAR_GOPINATH_SOURCE_CLOSURE_FRONTIER["plan_file"],
}

AGUIAR_GOPINATH_RUNTIME_REPAIR_AUTHORIZATION_FRONTIER = {
    "milestone_id": "arc_milestone_11_aguiar_gopinath_table5_runtime_authorization",
    "phase_id": "aguiar_gopinath_reader_report_and_reproducible_package",
    "status": "planned",
    "next_action_class": "author_and_review_aguiar_gopinath_reader_package_without_model_execution",
    "blocked_reason": None,
    "plan_file": (
        "docs/plans/"
        "audit_replicate_aguiar_gopinath_reader_report_and_package_2026_07_14.md"
    ),
}

AGUIAR_GOPINATH_EXACT_SAME_OBJECT_BRIDGE_SCOPING_FRONTIER = {
    "milestone_id": "arc_milestone_12_aguiar_gopinath_exact_same_object_bridge_scoping",
    "phase_id": "aguiar_gopinath_exact_same_object_bridge_scoping",
    "status": "planned",
    "next_action_class": "scope_and_rank_exact_same_object_bridge_without_execution",
    "plan_file": (
        "docs/plans/"
        "audit_replicate_aguiar_gopinath_exact_same_object_bridge_scoping_2026_07_15.md"
    ),
}

AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_AUTHORIZATION_FRONTIER = {
    "milestone_id": (
        "arc_milestone_13_aguiar_gopinath_theoretical_point_moment_bridge_implementation"
    ),
    "phase_id": (
        "aguiar_gopinath_theoretical_point_moment_bridge_implementation_authorization"
    ),
    "status": "blocked",
    "next_action_class": "explicit_point_moment_implementation_authorization_required",
    "blocked_reason": "explicit_theoretical_point_moment_implementation_authorization_required",
    "plan_file": (
        "docs/plans/"
        "audit_replicate_aguiar_gopinath_theoretical_point_moment_bridge_"
        "implementation_2026_07_15.md"
    ),
}

AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_FRONTIER = {
    "milestone_id": (
        "arc_milestone_13_aguiar_gopinath_theoretical_point_moment_bridge_implementation"
    ),
    "phase_id": "aguiar_gopinath_theoretical_point_moment_bridge_local_implementation",
    "status": "in_progress",
    "next_action_class": "implement_and_validate_spectral_operator_without_model_execution",
    "plan_file": (
        "docs/plans/"
        "audit_replicate_aguiar_gopinath_point_moment_local_implementation_"
        "execution_2026_07_15.md"
    ),
}

AGUIAR_GOPINATH_DECISION_RULE_EXTRACTION_PLANNING_FRONTIER = {
    "milestone_id": (
        "arc_milestone_14_aguiar_gopinath_decision_rule_extraction_"
        "and_point_moment_comparison"
    ),
    "phase_id": (
        "aguiar_gopinath_decision_rule_extraction_"
        "and_point_moment_comparison_planning"
    ),
    "status": "planned",
    "next_action_class": (
        "design_exact_decision_rule_extraction_and_resolve_tier_c_boundary"
    ),
    "plan_file": (
        "docs/plans/"
        "audit_replicate_aguiar_gopinath_decision_rule_extraction_"
        "and_point_moment_comparison_2026_07_15.md"
    ),
}

AGUIAR_GOPINATH_DECISION_RULE_COMPLETE_FRONTIER = {
    "milestone_id": (
        "arc_milestone_14_aguiar_gopinath_decision_rule_extraction_"
        "and_point_moment_comparison"
    ),
    "phase_id": (
        "aguiar_gopinath_decision_rule_extraction_"
        "and_point_moment_comparison_complete"
    ),
    "status": "complete_with_limits",
    "next_action_class": "no_automatic_successor_human_scope_required",
    "plan_file": (
        "docs/plans/"
        "audit_replicate_aguiar_gopinath_decision_rule_extraction_"
        "and_point_moment_execution_2026_07_15.md"
    ),
}

REMAINING_MISSION_GAP_CLOSURE_FRONTIER = {
    "milestone_id": "arc_milestone_15_unseen_paper_end_to_end_gap_closure",
    "phase_id": "final_product_complete_with_scientific_limits",
    "status": "complete_with_limits",
    "next_action_class": "no_automatic_successor_new_scope_required",
    "plan_file": "docs/plans/audit_replicate_final_product_program_2026_07_16.md",
}

MISSION_GAP_BACKLOG_RELATIVE = LANE_RELATIVE / "mission_gap_backlog.json"
MISSION_GAP_BACKLOG_SCHEMA_VERSION = "audit_replicate_mission_gap_backlog.v1"
MISSION_DEFECT_BACKLOG_RELATIVE = (
    LANE_RELATIVE / "mission_defect_backlog_2026_07_16.json"
)
MISSION_DEFECT_BACKLOG_SCHEMA_VERSION = "audit_replicate_mission_defect_backlog.v1"
MILESTONE18_DEFECT_BACKLOG_RELATIVE = (
    LANE_RELATIVE / "mission_defect_backlog_milestone18_2026_07_16.json"
)
MILESTONE18_DEFECT_BACKLOG_SCHEMA_VERSION = (
    "audit_replicate_milestone18_defect_backlog.v1"
)
REQUIRED_CONTROLLER_GAP_IDS = {
    "arc_gap_01_paper_corpus_output_one_command",
    "arc_gap_02_generic_scientific_stage_production",
    "arc_gap_03_remove_bgs_only_substantive_path",
    "arc_gap_04_replace_manual_scientific_orchestration",
    "arc_gap_05_real_scientific_adapter_implementations",
    "arc_gap_06_end_to_end_restart_coverage",
    "arc_gap_07_milestone14_clean_checkout_raw_witness",
    "arc_gap_08_default_environment_test_isolation",
    "arc_gap_09_reduce_case_specific_control_plane",
}
REQUIRED_AGUIAR_SCIENTIFIC_GAP_IDS = {
    "arc_ag_gap_01_complete_printed_table5",
    "arc_ag_gap_02_delta_method_standard_errors",
    "arc_ag_gap_03_specification1_mu_g_provenance",
    "arc_ag_gap_04_historical_author_runtime_identity",
    "arc_ag_gap_05_empirical_data_and_gmm_replication",
    "arc_ag_gap_06_explain_two_nonmatching_cells",
}
REQUIRED_MISSION_DEFECT_IDS = {
    "arc17_gap_01_outcome_declared_not_derived",
    "arc17_gap_02_blocked_repair_and_blocker_close_missing",
    "arc17_gap_03_no_run_route_unwirable",
    "arc17_gap_04_scientific_progression_is_prepackaged",
    "arc17_gap_05_evidence_contract_not_enforced",
    "arc17_gap_06_git_reproducibility_missing",
    "arc17_gap_07_mission_gate_spine_not_implemented",
    "arc17_gap_08_final_report_and_provenance_tamper_accepted",
    "arc17_gap_09_code_package_not_self_contained",
    "arc17_gap_10_mission_counterexamples_untested",
}
REQUIRED_MILESTONE18_DEFECT_IDS = {
    "arc18_gap_01_clean_checkout_and_git_provenance",
    "arc18_gap_02_exact_replication_self_certifiable",
    "arc18_gap_03_failure_taxonomy_collapsed",
    "arc18_gap_04_gate_status_declared_not_evaluated",
    "arc18_gap_05_scientific_progression_pre_authored",
    "arc18_gap_06_report_scientifically_thin",
    "arc18_gap_07_mission_control_accepts_stale_closure",
    "arc18_gap_08_generalization_evidence_missing",
}

PRODUCT_READINESS_REVIEW_RESULT = (
    "docs/AIpostdoc/results/"
    "audit_replicate_product_readiness_review_2026_07_14.md"
)
PRODUCT_READINESS_REVIEW_RESULT_SHA256 = (
    "666b33a56d3f521795e1289bb1e139f560a4905b19a34fe94153523f7337b445"
)
GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_PLAN_SHA256 = (
    "dc68d09a43efba2029883f0486b5e69dfa8a378b5b94a2bcb7e1d847b8dc9216"
)
GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_RESULT = (
    "docs/AIpostdoc/results/"
    "audit_replicate_generic_reviewed_evidence_vertical_slice_2026_07_14.md"
)
GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_RESULT_SHA256 = (
    "863415b8a3ab8d090d269eb08503aedd84689d84e4b7e69cbc1baeff7f260b63"
)
THIRD_CASE_GENERIC_INTAKE_PLAN_SHA256 = (
    "c91b44d33db3601eb4330ff190b1ac9e6d48259ba29ecffa0d09cc475cf363f2"
)
THIRD_CASE_GENERIC_INTAKE_RESULT = (
    "docs/AIpostdoc/results/"
    "audit_replicate_third_case_generic_intake_pilot_2026_07_14.md"
)
THIRD_CASE_GENERIC_INTAKE_RESULT_SHA256 = (
    "df127feba3943cbf42b082ed729d091ddc5f76f4a90e48ffe5b203a23e651679"
)
AGUIAR_GOPINATH_CORPUS_README = (
    "docs/AIpostdoc/literature/"
    "aguiar_gopinath_2007_foundation_corpus_2026_07_14/README.md"
)
AGUIAR_GOPINATH_CORPUS_README_SHA256 = (
    "95530e53353658b0651da7fa08b6f81be308c0aa6e332a917d842ce6a02f2b31"
)
AGUIAR_GOPINATH_SOURCE_CLOSURE_PLAN_SHA256 = (
    "2c08c41751b0abed8462c588630d7090f021a0c5cc7258d41b5428f97fa7fa92"
)
AGUIAR_GOPINATH_SOURCE_CLOSURE_RESULT = (
    "docs/AIpostdoc/results/"
    "audit_replicate_aguiar_gopinath_source_closure_and_runtime_contract_2026_07_14.md"
)
AGUIAR_GOPINATH_SOURCE_CLOSURE_RESULT_SHA256 = (
    "e1a177da70ef0d0c2c205132ed87113c273c16715e5c96ee197016006f102b86"
)
AGUIAR_GOPINATH_RUNTIME_CONTRACT = (
    "docs/AIpostdoc/literature/"
    "aguiar_gopinath_2007_foundation_corpus_2026_07_14/"
    "07_derivation_notes/table5_spec1_runtime_evidence_contract.md"
)
AGUIAR_GOPINATH_RUNTIME_CONTRACT_SHA256 = (
    "f8c471a8c15ac10e7f3779bb8c3311f054492068bfbd9f48bd32a7c94481b4cf"
)
AGUIAR_GOPINATH_RUNTIME_HARNESS = (
    "docs/AIpostdoc/literature/"
    "aguiar_gopinath_2007_foundation_corpus_2026_07_14/"
    "08_foundation_model/generated_dynare5/aguiar_gopinath_table5_runtime.py"
)
AGUIAR_GOPINATH_RUNTIME_OUTPUT = (
    "docs/AIpostdoc/literature/"
    "aguiar_gopinath_2007_foundation_corpus_2026_07_14/"
    "08_foundation_model/runs/table5_spec1_mexico_dynare5_2026_07_14/full_v1"
)
AGUIAR_GOPINATH_PARTIAL_MANIFEST = (
    AGUIAR_GOPINATH_RUNTIME_OUTPUT + "/partial_run_manifest.json"
)
AGUIAR_GOPINATH_PARTIAL_MANIFEST_SHA256 = (
    "b9df949b0a6aa27de360eb782fae9b7bfa5886d70cdd48547e7c0f8c94af8b31"
)
AGUIAR_GOPINATH_FAILED_PROCESS_RECORD = (
    AGUIAR_GOPINATH_RUNTIME_OUTPUT
    + "/preflight/paper_beta_0p98__seed_2026071401/process_record.json"
)
AGUIAR_GOPINATH_FAILED_PROCESS_RECORD_SHA256 = (
    "3dc2f4cd5965a5e9cc36f5c6b311c9f2c320dfe7be1abd17c3545cb7b605b793"
)
AGUIAR_GOPINATH_RUNTIME_RESULT = (
    "docs/AIpostdoc/results/"
    "audit_replicate_aguiar_gopinath_table5_runtime_2026_07_14.md"
)
AGUIAR_GOPINATH_RUNTIME_RESULT_SHA256 = (
    "5a4f7746df4635afffc460c9312ff8de3739faefb18150b2d84713397f727204"
)
AGUIAR_GOPINATH_FULL_V2_HARNESS_SHA256 = (
    "113b36837adc8bb0dae9bf7104c1f34ca4a6aef3b867781b28fb3e78ed21fce4"
)
AGUIAR_GOPINATH_FULL_V2_TEST_SHA256 = (
    "d2c32cea0e670464f1b4ebe987422ce3685dd235899e280fdbe7add723f2ef3e"
)
AGUIAR_GOPINATH_STATIC_REPAIR_V2_HARNESS_SHA256 = (
    "a98926fe9c67531b574bb88ec1ae2d30e0a4589c02f4e9dd8192cea020a9315a"
)
AGUIAR_GOPINATH_STATIC_REPAIR_V2_TEST_SHA256 = (
    "1c40e256fce4257b8e7ec4e568e2ba9b3dce766dc5b9d30ba0855b8ed1a5b2c2"
)
AGUIAR_GOPINATH_FULL_V2_OUTPUT = (
    "docs/AIpostdoc/literature/"
    "aguiar_gopinath_2007_foundation_corpus_2026_07_14/"
    "08_foundation_model/runs/table5_spec1_mexico_dynare5_2026_07_14/full_v2"
)
AGUIAR_GOPINATH_FULL_V2_PARTIAL_MANIFEST = (
    AGUIAR_GOPINATH_FULL_V2_OUTPUT + "/partial_run_manifest.json"
)
AGUIAR_GOPINATH_FULL_V2_PARTIAL_MANIFEST_SHA256 = (
    "0471e5e2bdec6865ca644e8dd789b89d1a2ad16abe5c5517a8edf31d32abffad"
)
AGUIAR_GOPINATH_FULL_V2_FAILED_PROCESS_RECORD = (
    AGUIAR_GOPINATH_FULL_V2_OUTPUT
    + "/preflight/paper_beta_0p98__seed_2026071401/process_record.json"
)
AGUIAR_GOPINATH_FULL_V2_FAILED_PROCESS_RECORD_SHA256 = (
    "0401a5b9b96eea7f49ee1f80e544b47c3435ffeb3cb720482ee171f840cee807"
)
AGUIAR_GOPINATH_STATIC_REPAIR_V2_OUTPUT = (
    "docs/AIpostdoc/literature/"
    "aguiar_gopinath_2007_foundation_corpus_2026_07_14/"
    "08_foundation_model/runs/table5_spec1_mexico_dynare5_2026_07_14/static_repair_v2"
)
AGUIAR_GOPINATH_STATIC_REPAIR_V2_MANIFEST = (
    AGUIAR_GOPINATH_STATIC_REPAIR_V2_OUTPUT + "/static_manifest.json"
)
AGUIAR_GOPINATH_STATIC_REPAIR_V2_MANIFEST_SHA256 = (
    "ef6838912d5c3a974c597b75a29f09534e22403c44f3e1e65ccf35b2e7de394a"
)
AGUIAR_GOPINATH_STATIC_REPAIR_V2_VALIDATION = (
    AGUIAR_GOPINATH_STATIC_REPAIR_V2_OUTPUT + "/static_validation.json"
)
AGUIAR_GOPINATH_STATIC_REPAIR_V2_VALIDATION_SHA256 = (
    "465e463f1160196bdbc7ce5c199e0a6f7dc08d24200a2436776da38a73a8cde0"
)
AGUIAR_GOPINATH_FULL_V3_OUTPUT = (
    "docs/AIpostdoc/literature/"
    "aguiar_gopinath_2007_foundation_corpus_2026_07_14/"
    "08_foundation_model/runs/table5_spec1_mexico_dynare5_2026_07_14/full_v3"
)
AGUIAR_GOPINATH_FULL_V3_RUN_MANIFEST = (
    AGUIAR_GOPINATH_FULL_V3_OUTPUT + "/run_manifest.json"
)
AGUIAR_GOPINATH_FULL_V3_RUN_MANIFEST_SHA256 = (
    "4471a314b5c05acba87b7f83f7397383b2f40eb20f7d1bcc1f305c049411843b"
)
AGUIAR_GOPINATH_FULL_V3_RUNTIME_RESULT = (
    AGUIAR_GOPINATH_FULL_V3_OUTPUT + "/runtime_result.json"
)
AGUIAR_GOPINATH_FULL_V3_RUNTIME_RESULT_SHA256 = (
    "af26aa0597f81190e9161465c977fefa9d15a7ad43cfac932b55e04978090bbf"
)
AGUIAR_GOPINATH_FULL_V3_PREFLIGHT_CERTIFICATE = (
    AGUIAR_GOPINATH_FULL_V3_OUTPUT + "/preflight_certificate.json"
)
AGUIAR_GOPINATH_FULL_V3_PREFLIGHT_CERTIFICATE_SHA256 = (
    "3eb30c9114de5894406da1f78e5735a7abb045db996c4780cf855bd4235f944f"
)
AGUIAR_GOPINATH_FULL_V3_MOMENT_CLASSIFICATION = (
    AGUIAR_GOPINATH_FULL_V3_OUTPUT + "/moment_classification.csv"
)
AGUIAR_GOPINATH_FULL_V3_MOMENT_CLASSIFICATION_SHA256 = (
    "a6a1be0857e8268fb94ae73b5e2cc517fd3dd79f6b182a906ee3def4a0e23f1a"
)
AGUIAR_GOPINATH_REPORT_PACKAGE_PLAN_SHA256 = (
    "8652cd9f5045df1302d620c099a636ca2378ec8d8e11c806da156954aee3f58c"
)
AGUIAR_GOPINATH_PACKAGE_ROOT = (
    "docs/AIpostdoc/literature/"
    "aguiar_gopinath_2007_foundation_corpus_2026_07_14/"
    "10_report_and_code_package"
)
AGUIAR_GOPINATH_PACKAGE_MANIFEST = AGUIAR_GOPINATH_PACKAGE_ROOT + "/package_manifest.json"
AGUIAR_GOPINATH_PACKAGE_MANIFEST_SHA256 = (
    "77459bcd5caef6c7d8a96caa2df81bfaa72534721fbdddf685bd7aac91191b09"
)
AGUIAR_GOPINATH_PACKAGE_VALIDATION = AGUIAR_GOPINATH_PACKAGE_ROOT + "/package_validation.json"
AGUIAR_GOPINATH_PACKAGE_VALIDATION_SHA256 = (
    "1cca3c7b436c3e0d98af24034b3e0f981cf6f654e11f485ef541fdf7510782b6"
)
AGUIAR_GOPINATH_REPORT_PDF = (
    AGUIAR_GOPINATH_PACKAGE_ROOT + "/aguiar_gopinath_table5_replication_note.pdf"
)
AGUIAR_GOPINATH_REPORT_PDF_SHA256 = (
    "48d61bb8ad69c7a8cc6ea2d1eec0d09fda736f4c99fe9d09271068752b3ddf8c"
)
AGUIAR_GOPINATH_PACKAGE_REVIEW = (
    "docs/reviews/audit_replicate_aguiar_gopinath_report_package_review_bundle_2026_07_15.md"
)
AGUIAR_GOPINATH_PACKAGE_REVIEW_SHA256 = (
    "5f369b61d7e4cb52ca6cfd4fe362e6c1c99ac5caf3026e82e4e8b714186600bf"
)
AGUIAR_GOPINATH_PACKAGE_CLOSE_RESULT = (
    "docs/AIpostdoc/results/"
    "audit_replicate_aguiar_gopinath_reader_report_package_and_generic_replay_2026_07_15.md"
)
AGUIAR_GOPINATH_PACKAGE_CLOSE_RESULT_SHA256 = (
    "c2e00e55d12d6d3e54eb714414e6f6cf48b3a21cea89f8e8c1a847e9252737fd"
)
AGUIAR_GOPINATH_EXACT_SAME_OBJECT_BRIDGE_SCOPING_PLAN_SHA256 = (
    "dca82b2e81601e9e40e869a9cf34833129837a809aafdd438ad007412c896d4e"
)
AGUIAR_GOPINATH_CORPUS_ROOT = (
    "docs/AIpostdoc/literature/"
    "aguiar_gopinath_2007_foundation_corpus_2026_07_14"
)
AGUIAR_GOPINATH_POINT_MOMENT_OPERATOR_MAP = (
    AGUIAR_GOPINATH_CORPUS_ROOT
    + "/07_derivation_notes/table5_theoretical_moment_operator_map.md"
)
AGUIAR_GOPINATH_POINT_MOMENT_OPERATOR_MAP_SHA256 = (
    "fcb6347da66fb057880e3af54e6d07ed9435326785df179366c25f87d32bd369"
)
AGUIAR_GOPINATH_POINT_MOMENT_CANDIDATE_MATRIX = (
    AGUIAR_GOPINATH_CORPUS_ROOT
    + "/07_derivation_notes/exact_same_object_candidate_evidence_matrix.md"
)
AGUIAR_GOPINATH_POINT_MOMENT_CANDIDATE_MATRIX_SHA256 = (
    "193d5570bed42aa174fc3d6c64780246ab78ec03340b2ac68b06ec39ec9b2362"
)
AGUIAR_GOPINATH_POINT_MOMENT_ASSUMPTION_LEDGER = (
    AGUIAR_GOPINATH_CORPUS_ROOT
    + "/07_derivation_notes/theoretical_moment_default_assumption_ledger.md"
)
AGUIAR_GOPINATH_POINT_MOMENT_ASSUMPTION_LEDGER_SHA256 = (
    "720c0570db5183bb3f67816a6a7b37273c3cb22e09bbeed97654645253e5a78f"
)
AGUIAR_GOPINATH_POINT_MOMENT_PUBLIC_SEARCH_RECORD = (
    AGUIAR_GOPINATH_CORPUS_ROOT
    + "/03_code_and_replication_sources/exact_same_object_public_search_record.md"
)
AGUIAR_GOPINATH_POINT_MOMENT_PUBLIC_SEARCH_RECORD_SHA256 = (
    "4797d0e85d998303ec7f522c6b56e1cc257788b2d2329cb35a0d14c3d8146ac6"
)
AGUIAR_GOPINATH_POINT_MOMENT_CONTRACT = (
    AGUIAR_GOPINATH_CORPUS_ROOT
    + "/07_derivation_notes/table5_theoretical_point_moment_bridge_contract.md"
)
AGUIAR_GOPINATH_POINT_MOMENT_CONTRACT_SHA256 = (
    "7ed4e107a13bbc383799da4ed12d3fa0f00bba3e577ae400e2767d36cfe75baf"
)
AGUIAR_GOPINATH_POINT_MOMENT_REVIEW = (
    "docs/reviews/"
    "audit_replicate_aguiar_gopinath_exact_same_object_bridge_scoping_"
    "review_bundle_2026_07_15.md"
)
AGUIAR_GOPINATH_POINT_MOMENT_REVIEW_SHA256 = (
    "31bfb9e2fe83671f5a07110adb95baade5936de7f974a60e0e283dde6cedbe09"
)
AGUIAR_GOPINATH_POINT_MOMENT_SCOPING_RESULT = (
    "docs/AIpostdoc/results/"
    "audit_replicate_aguiar_gopinath_exact_same_object_bridge_scoping_"
    "2026_07_15.md"
)
AGUIAR_GOPINATH_POINT_MOMENT_SCOPING_RESULT_SHA256 = (
    "ffd699e12dda2fce31b89bbe9e96068ea3dfd6f3ed369a78b10669f0bea18caf"
)
AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_PLAN_SHA256 = (
    "5db4cef169c825ea9d0bce03687ed0ee436c8e4f0926c22e4960528a8cc4aab0"
)
AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_PLAN_SHA256 = (
    "8884b577df40704a50c30e453746a2d20ae13c0554aa109ddcb3dba97c0c0a44"
)
AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_REVIEW = (
    "docs/reviews/"
    "audit_replicate_aguiar_gopinath_point_moment_local_implementation_"
    "plan_review_2026_07_15.md"
)
AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_REVIEW_SHA256 = (
    "86a3f7a9ba9b0121d56f61deaae2de6f4f2fccb67cfc9c93397f975f23b7b35f"
)
AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_PATHS = (
    AGUIAR_GOPINATH_CORPUS_ROOT
    + "/08_foundation_model/theoretical_moments/aguiar_gopinath_table5_spectral.py",
    AGUIAR_GOPINATH_CORPUS_ROOT
    + "/08_foundation_model/theoretical_moments/test_aguiar_gopinath_table5_spectral.py",
)
AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION = (
    AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_PATHS[0]
)
AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_SHA256 = (
    "049b7abccbdfac7701c690fe2e9014d12ed8c2a7b857d70e86b19a55adfea5d1"
)
AGUIAR_GOPINATH_POINT_MOMENT_FOCUSED_TEST = (
    AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_PATHS[1]
)
AGUIAR_GOPINATH_POINT_MOMENT_FOCUSED_TEST_SHA256 = (
    "7b9f84defa6da112a11b5a0260f5aa73e49f95803caae9c38a1c629d02a3f714"
)
AGUIAR_GOPINATH_POINT_MOMENT_STATIC_ROOT = (
    AGUIAR_GOPINATH_CORPUS_ROOT
    + "/08_foundation_model/runs/"
    "table5_theoretical_point_moments_2026_07_15/static_v1"
)
AGUIAR_GOPINATH_POINT_MOMENT_STATIC_MANIFEST = (
    AGUIAR_GOPINATH_POINT_MOMENT_STATIC_ROOT + "/static_manifest.json"
)
AGUIAR_GOPINATH_POINT_MOMENT_STATIC_MANIFEST_SHA256 = (
    "6da133b112e45fab702ce0d879c44dc995bbb91b6248187fe4501958ff5a8056"
)
AGUIAR_GOPINATH_POINT_MOMENT_STATIC_VALIDATION = (
    AGUIAR_GOPINATH_POINT_MOMENT_STATIC_ROOT + "/static_validation.json"
)
AGUIAR_GOPINATH_POINT_MOMENT_STATIC_VALIDATION_SHA256 = (
    "2f087f3cad247ca93d5d462f6536ac232f6ab9543dc98885fdd8015a0d451bde"
)
AGUIAR_GOPINATH_POINT_MOMENT_GRID_LEDGER = (
    AGUIAR_GOPINATH_POINT_MOMENT_STATIC_ROOT + "/grid_convergence_ledger.json"
)
AGUIAR_GOPINATH_POINT_MOMENT_GRID_LEDGER_SHA256 = (
    "0df75c8939f347bdeda001708ace26ecbedd59b3c5e2102afd376698bdca6e05"
)
AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_RESULT = (
    "docs/AIpostdoc/results/"
    "audit_replicate_aguiar_gopinath_theoretical_point_moment_bridge_"
    "implementation_2026_07_15.md"
)
AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_RESULT_SHA256 = (
    "cfae97a9734b4126b2e3e253145ef9ce403f692d87502806d984f37d84827b54"
)
AGUIAR_GOPINATH_DECISION_RULE_EXTRACTION_PLAN_SHA256 = (
    "a49d6e1080694c9a79f7ccc644e91bc71ddde096419f8ce645216eba47067c97"
)
AGUIAR_GOPINATH_DECISION_RULE_EXECUTION_PLAN_SHA256 = (
    "4b63f623e58fdafb7a7699b6c12a0fdebb110a5a1439b3de38738fae1b092c90"
)
AGUIAR_GOPINATH_DECISION_RULE_PLAN_REVIEW = (
    "docs/reviews/"
    "audit_replicate_aguiar_gopinath_decision_rule_execution_"
    "plan_review_2026_07_15.md"
)
AGUIAR_GOPINATH_DECISION_RULE_PLAN_REVIEW_SHA256 = (
    "5517e68d1933c8480c425c629230f98d423f309bdf0f39dc0839bdad753e1e15"
)
AGUIAR_GOPINATH_DECISION_RULE_EXTRACTION_MAP = (
    "docs/AIpostdoc/literature/"
    "aguiar_gopinath_2007_foundation_corpus_2026_07_14/"
    "07_derivation_notes/table5_decision_rule_extraction_map.md"
)
AGUIAR_GOPINATH_DECISION_RULE_EXTRACTION_MAP_SHA256 = (
    "14106f3164a1bf3877944c29ae50f9e8e229c3f1eee6c6a187f9c116f911c375"
)
AGUIAR_GOPINATH_DECISION_RULE_IMPLEMENTATION = (
    "docs/AIpostdoc/literature/"
    "aguiar_gopinath_2007_foundation_corpus_2026_07_14/"
    "08_foundation_model/theoretical_moments/"
    "aguiar_gopinath_table5_decision_rule.py"
)
AGUIAR_GOPINATH_DECISION_RULE_IMPLEMENTATION_SHA256 = (
    "9f3a003b7d1593c44a31a0a6ebab22a53160bfd260ada36c1a44d5e04b7478a0"
)
AGUIAR_GOPINATH_DECISION_RULE_FOCUSED_TEST = (
    "docs/AIpostdoc/literature/"
    "aguiar_gopinath_2007_foundation_corpus_2026_07_14/"
    "08_foundation_model/theoretical_moments/"
    "test_aguiar_gopinath_table5_decision_rule.py"
)
AGUIAR_GOPINATH_DECISION_RULE_FOCUSED_TEST_SHA256 = (
    "b1e3808f6430d3113a665a4b1c6913a977ad14653d5a2260608760aae4dfaf09"
)
AGUIAR_GOPINATH_DECISION_RULE_RUN_ROOT = (
    "docs/AIpostdoc/literature/"
    "aguiar_gopinath_2007_foundation_corpus_2026_07_14/"
    "08_foundation_model/runs/table5_theoretical_point_moments_2026_07_15/"
    "decision_rule_v1"
)
AGUIAR_GOPINATH_DECISION_RULE_MANIFEST = (
    AGUIAR_GOPINATH_DECISION_RULE_RUN_ROOT + "/decision_rule_manifest.json"
)
AGUIAR_GOPINATH_DECISION_RULE_MANIFEST_SHA256 = (
    "ce6fc27f772b8363d10838ad5eae81b1a4372b899677b45989af876cbe852d4d"
)
AGUIAR_GOPINATH_DECISION_RULE_VALIDATION = (
    AGUIAR_GOPINATH_DECISION_RULE_RUN_ROOT + "/extraction_validation.json"
)
AGUIAR_GOPINATH_DECISION_RULE_VALIDATION_SHA256 = (
    "e0ba51c3a9b7d3914bb24ea8b3bebdca0fe86894032d46f782881c3e375f4491"
)
AGUIAR_GOPINATH_DECISION_RULE_GRID_LEDGER = (
    AGUIAR_GOPINATH_DECISION_RULE_RUN_ROOT + "/grid_convergence_ledger.json"
)
AGUIAR_GOPINATH_DECISION_RULE_GRID_LEDGER_SHA256 = (
    "8415651d478fc6aa97ebe7a10ec540188ebee05f59ab5868a683b7761aed3426"
)
AGUIAR_GOPINATH_DECISION_RULE_RUN_MANIFEST = (
    AGUIAR_GOPINATH_DECISION_RULE_RUN_ROOT + "/run_manifest.json"
)
AGUIAR_GOPINATH_DECISION_RULE_RUN_MANIFEST_SHA256 = (
    "ca373c4c625ae625ba45ecd8c7f90ef4f548302e4e806ce2bf355cc8809b2668"
)
AGUIAR_GOPINATH_DECISION_RULE_POINT_MOMENTS = (
    AGUIAR_GOPINATH_DECISION_RULE_RUN_ROOT + "/table5_point_moments.json"
)
AGUIAR_GOPINATH_DECISION_RULE_POINT_MOMENTS_SHA256 = (
    "3d88d7a1f0eba30df750912a9f5b6a3cd180cc7a448f47b2e1e54578ab9a4e0f"
)
AGUIAR_GOPINATH_DECISION_RULE_COMPARISON = (
    AGUIAR_GOPINATH_DECISION_RULE_RUN_ROOT + "/table5_point_comparison.csv"
)
AGUIAR_GOPINATH_DECISION_RULE_COMPARISON_SHA256 = (
    "fbf8b926b9795124b4e788da7a7ded0cbb43f28770f8d8c89db1a44dc655dd22"
)
AGUIAR_GOPINATH_DECISION_RULE_RESULT = (
    "docs/AIpostdoc/results/"
    "audit_replicate_aguiar_gopinath_decision_rule_point_moment_"
    "comparison_2026_07_15.md"
)
AGUIAR_GOPINATH_DECISION_RULE_RESULT_SHA256 = (
    "184fe7b1c08901e699bfd32a7981e5d17f6bd50b7c8ed60655c727a07015594f"
)
AGUIAR_GOPINATH_DECISION_RULE_RESULT_REVIEW = (
    "docs/reviews/"
    "audit_replicate_aguiar_gopinath_decision_rule_point_moment_"
    "result_review_2026_07_15.md"
)
AGUIAR_GOPINATH_DECISION_RULE_RESULT_REVIEW_SHA256 = (
    "9249b9f62a545eb8dae673861df86c6567422adfb576f553c3bb4609a3c38684"
)

PRODUCT_READINESS_REVIEW_COMPLETED_HISTORY = {
    "milestone_id": "arc_milestone_06_product_readiness_review",
    "status": "complete_with_limits_not_product_ready",
    "completed_at": "2026-07-14",
    "plan_file": PRODUCT_READINESS_REVIEW_FRONTIER["plan_file"],
    "result_note": PRODUCT_READINESS_REVIEW_RESULT,
}

GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_COMPLETED_HISTORY = {
    "milestone_id": "arc_milestone_08_generic_reviewed_evidence_vertical_slice",
    "status": "complete_with_limits",
    "completed_at": "2026-07-14",
    "plan_file": GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_FRONTIER["plan_file"],
    "result_note": GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_RESULT,
}

THIRD_CASE_GENERIC_INTAKE_COMPLETED_HISTORY = {
    "milestone_id": "arc_milestone_09_third_case_generic_intake_pilot",
    "status": "complete_with_limits",
    "completed_at": "2026-07-14",
    "plan_file": THIRD_CASE_GENERIC_INTAKE_FRONTIER["plan_file"],
    "result_note": THIRD_CASE_GENERIC_INTAKE_RESULT,
}

AGUIAR_GOPINATH_SOURCE_CLOSURE_COMPLETED_HISTORY = {
    "milestone_id": "arc_milestone_10_aguiar_gopinath_source_closure_and_runtime_contract",
    "status": "complete_with_limits_runtime_not_authorized",
    "completed_at": "2026-07-14",
    "plan_file": AGUIAR_GOPINATH_SOURCE_CLOSURE_FRONTIER["plan_file"],
    "result_note": AGUIAR_GOPINATH_SOURCE_CLOSURE_RESULT,
}

AGUIAR_GOPINATH_RUNTIME_AND_PACKAGE_COMPLETED_HISTORY = {
    "milestone_id": "arc_milestone_11_aguiar_gopinath_table5_runtime_authorization",
    "status": "complete_with_limits",
    "completed_at": "2026-07-15",
    "plan_file": AGUIAR_GOPINATH_RUNTIME_REPAIR_AUTHORIZATION_FRONTIER["plan_file"],
    "result_note": AGUIAR_GOPINATH_PACKAGE_CLOSE_RESULT,
}

AGUIAR_GOPINATH_POINT_MOMENT_SCOPING_COMPLETED_HISTORY = {
    "milestone_id": "arc_milestone_12_aguiar_gopinath_exact_same_object_bridge_scoping",
    "status": "complete_with_limits",
    "completed_at": "2026-07-15",
    "plan_file": AGUIAR_GOPINATH_EXACT_SAME_OBJECT_BRIDGE_SCOPING_FRONTIER["plan_file"],
    "result_note": AGUIAR_GOPINATH_POINT_MOMENT_SCOPING_RESULT,
}

AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_COMPLETED_HISTORY = {
    "milestone_id": (
        "arc_milestone_13_aguiar_gopinath_theoretical_point_moment_"
        "bridge_implementation"
    ),
    "status": "complete_with_limits",
    "completed_at": "2026-07-15",
    "plan_file": AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_FRONTIER[
        "plan_file"
    ],
    "result_note": AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_RESULT,
}

AGUIAR_GOPINATH_DECISION_RULE_COMPLETED_HISTORY = {
    "milestone_id": AGUIAR_GOPINATH_DECISION_RULE_COMPLETE_FRONTIER["milestone_id"],
    "status": "complete_with_limits",
    "completed_at": "2026-07-15",
    "plan_file": AGUIAR_GOPINATH_DECISION_RULE_COMPLETE_FRONTIER["plan_file"],
    "result_note": AGUIAR_GOPINATH_DECISION_RULE_RESULT,
}

AGUIAR_GOPINATH_POINT_MOMENT_SCOPING_STATE = {
    "status": "complete_with_limits_point_moment_bridge_ready_authority_required",
    "verdict": (
        "POINT_MOMENT_BRIDGE_READY_FOR_SEPARATE_AUTHORIZATION_"
        "WITH_EXACT_TABLE_UNCERTAINTY_BLOCKED"
    ),
    "plan_file": AGUIAR_GOPINATH_EXACT_SAME_OBJECT_BRIDGE_SCOPING_FRONTIER["plan_file"],
    "plan_sha256": AGUIAR_GOPINATH_EXACT_SAME_OBJECT_BRIDGE_SCOPING_PLAN_SHA256,
    "operator_map_sha256": AGUIAR_GOPINATH_POINT_MOMENT_OPERATOR_MAP_SHA256,
    "candidate_matrix_sha256": AGUIAR_GOPINATH_POINT_MOMENT_CANDIDATE_MATRIX_SHA256,
    "assumption_ledger_sha256": AGUIAR_GOPINATH_POINT_MOMENT_ASSUMPTION_LEDGER_SHA256,
    "public_search_record_sha256": AGUIAR_GOPINATH_POINT_MOMENT_PUBLIC_SEARCH_RECORD_SHA256,
    "future_contract_sha256": AGUIAR_GOPINATH_POINT_MOMENT_CONTRACT_SHA256,
    "review_record_sha256": AGUIAR_GOPINATH_POINT_MOMENT_REVIEW_SHA256,
    "review_verdict": "AGREE",
    "result_note": AGUIAR_GOPINATH_POINT_MOMENT_SCOPING_RESULT,
    "result_sha256": AGUIAR_GOPINATH_POINT_MOMENT_SCOPING_RESULT_SHA256,
    "point_moment_operator_rows": 10,
    "printed_standard_errors_recoverable": False,
    "implementation_performed": False,
    "model_execution_performed": False,
    "implementation_authorized": False,
    "model_execution_authorized": False,
}

AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_STATE = {
    "status": "in_progress_local_implementation_only",
    "authority_basis": (
        "replacement_agents_policy_and_audit_replicate_"
        "tier_a_tier_b_standing_authority"
    ),
    "plan_file": AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_FRONTIER[
        "plan_file"
    ],
    "plan_sha256": AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_PLAN_SHA256,
    "plan_review": AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_REVIEW,
    "plan_review_sha256": (
        AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_REVIEW_SHA256
    ),
    "plan_review_verdict": "AGREE",
    "local_implementation_authorized": True,
    "synthetic_cpu_diagnostics_authorized": True,
    "model_authoring_authorized": False,
    "model_execution_authorized": False,
    "target_comparison_authorized": False,
    "install_authorized": False,
    "network_authorized": False,
    "gpu_authorized": False,
    "publication_authorized": False,
    "commit_push_authorized": False,
    "destructive_action_authorized": False,
    "claim_default_product_promotion_authorized": False,
}

AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_COMPLETED_STATE = {
    **AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_STATE,
    "status": "complete_with_limits_operator_validated_model_not_connected",
    "local_implementation_authorized": False,
    "synthetic_cpu_diagnostics_authorized": False,
    "verdict": "IMPLEMENTATION_VALIDATED_MODEL_EXTRACTION_PLAN_REQUIRED",
    "implementation": AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION,
    "implementation_sha256": AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_SHA256,
    "focused_test": AGUIAR_GOPINATH_POINT_MOMENT_FOCUSED_TEST,
    "focused_test_sha256": AGUIAR_GOPINATH_POINT_MOMENT_FOCUSED_TEST_SHA256,
    "static_manifest": AGUIAR_GOPINATH_POINT_MOMENT_STATIC_MANIFEST,
    "static_manifest_sha256": AGUIAR_GOPINATH_POINT_MOMENT_STATIC_MANIFEST_SHA256,
    "static_validation": AGUIAR_GOPINATH_POINT_MOMENT_STATIC_VALIDATION,
    "static_validation_sha256": AGUIAR_GOPINATH_POINT_MOMENT_STATIC_VALIDATION_SHA256,
    "grid_ledger": AGUIAR_GOPINATH_POINT_MOMENT_GRID_LEDGER,
    "grid_ledger_sha256": AGUIAR_GOPINATH_POINT_MOMENT_GRID_LEDGER_SHA256,
    "result_note": AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_RESULT,
    "result_sha256": AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_RESULT_SHA256,
    "focused_tests_passed": 19,
    "full_lane_tests_passed": 497,
    "final_grid_size": 2048,
    "model_connected": False,
}

AGUIAR_GOPINATH_DECISION_RULE_COMPLETED_STATE = {
    "status": "complete_with_limits_point_moment_comparison",
    "verdict": "POINT_MOMENT_COMPARISON_COMPLETE_WITH_LIMITS",
    "authority_basis": "audit_replicate_tier_a_tier_b_no_model_execution_route",
    "planning_file": AGUIAR_GOPINATH_DECISION_RULE_EXTRACTION_PLANNING_FRONTIER[
        "plan_file"
    ],
    "planning_sha256": AGUIAR_GOPINATH_DECISION_RULE_EXTRACTION_PLAN_SHA256,
    "execution_plan": AGUIAR_GOPINATH_DECISION_RULE_COMPLETE_FRONTIER["plan_file"],
    "execution_plan_sha256": AGUIAR_GOPINATH_DECISION_RULE_EXECUTION_PLAN_SHA256,
    "plan_review": AGUIAR_GOPINATH_DECISION_RULE_PLAN_REVIEW,
    "plan_review_sha256": AGUIAR_GOPINATH_DECISION_RULE_PLAN_REVIEW_SHA256,
    "plan_review_status": "bounded_fallback_agree",
    "extraction_map": AGUIAR_GOPINATH_DECISION_RULE_EXTRACTION_MAP,
    "extraction_map_sha256": AGUIAR_GOPINATH_DECISION_RULE_EXTRACTION_MAP_SHA256,
    "implementation": AGUIAR_GOPINATH_DECISION_RULE_IMPLEMENTATION,
    "implementation_sha256": AGUIAR_GOPINATH_DECISION_RULE_IMPLEMENTATION_SHA256,
    "focused_test": AGUIAR_GOPINATH_DECISION_RULE_FOCUSED_TEST,
    "focused_test_sha256": AGUIAR_GOPINATH_DECISION_RULE_FOCUSED_TEST_SHA256,
    "decision_rule_manifest": AGUIAR_GOPINATH_DECISION_RULE_MANIFEST,
    "decision_rule_manifest_sha256": AGUIAR_GOPINATH_DECISION_RULE_MANIFEST_SHA256,
    "extraction_validation": AGUIAR_GOPINATH_DECISION_RULE_VALIDATION,
    "extraction_validation_sha256": AGUIAR_GOPINATH_DECISION_RULE_VALIDATION_SHA256,
    "grid_ledger": AGUIAR_GOPINATH_DECISION_RULE_GRID_LEDGER,
    "grid_ledger_sha256": AGUIAR_GOPINATH_DECISION_RULE_GRID_LEDGER_SHA256,
    "run_manifest": AGUIAR_GOPINATH_DECISION_RULE_RUN_MANIFEST,
    "run_manifest_sha256": AGUIAR_GOPINATH_DECISION_RULE_RUN_MANIFEST_SHA256,
    "point_moments": AGUIAR_GOPINATH_DECISION_RULE_POINT_MOMENTS,
    "point_moments_sha256": AGUIAR_GOPINATH_DECISION_RULE_POINT_MOMENTS_SHA256,
    "comparison": AGUIAR_GOPINATH_DECISION_RULE_COMPARISON,
    "comparison_sha256": AGUIAR_GOPINATH_DECISION_RULE_COMPARISON_SHA256,
    "result_note": AGUIAR_GOPINATH_DECISION_RULE_RESULT,
    "result_sha256": AGUIAR_GOPINATH_DECISION_RULE_RESULT_SHA256,
    "result_review": AGUIAR_GOPINATH_DECISION_RULE_RESULT_REVIEW,
    "result_review_sha256": AGUIAR_GOPINATH_DECISION_RULE_RESULT_REVIEW_SHA256,
    "result_review_verdict": "AGREE",
    "focused_tests_passed": 33,
    "full_lane_tests_passed": 503,
    "observable_transition_count": 99999,
    "paper_beta_decision_rule_count": 10,
    "final_grid_size": 4096,
    "point_moment_row_count": 10,
    "printed_cell_agreement_count": 8,
    "model_authoring_performed": False,
    "model_execution_performed": False,
    "simulation_performed": False,
    "network_performed": False,
    "gpu_performed": False,
    "new_execution_authorized": False,
    "claim_default_product_promotion_authorized": False,
}

AGUIAR_GOPINATH_PACKAGE_STATE = {
    "status": "reviewed_complete_with_limits",
    "verdict": "NUMERICALLY_VALID_FINITE_SIMULATION_RECONSTRUCTION_WITH_MIXED_COMPATIBILITY",
    "result_note": AGUIAR_GOPINATH_PACKAGE_CLOSE_RESULT,
    "result_sha256": AGUIAR_GOPINATH_PACKAGE_CLOSE_RESULT_SHA256,
    "package_manifest": AGUIAR_GOPINATH_PACKAGE_MANIFEST,
    "package_manifest_sha256": AGUIAR_GOPINATH_PACKAGE_MANIFEST_SHA256,
    "package_validation": AGUIAR_GOPINATH_PACKAGE_VALIDATION,
    "package_validation_sha256": AGUIAR_GOPINATH_PACKAGE_VALIDATION_SHA256,
    "report_pdf": AGUIAR_GOPINATH_REPORT_PDF,
    "report_pdf_sha256": AGUIAR_GOPINATH_REPORT_PDF_SHA256,
    "review_record": AGUIAR_GOPINATH_PACKAGE_REVIEW,
    "review_record_sha256": AGUIAR_GOPINATH_PACKAGE_REVIEW_SHA256,
    "manifest_file_count": 29,
    "process_record_count": 20,
    "runtime_payload_count": 20,
    "runtime_validation_count": 20,
    "independent_material_review_status": "agree",
    "model_execution_performed": False,
    "exact_replication_claimed": False,
    "product_promotion_authorized": False,
}

AGUIAR_GOPINATH_GENERIC_REPLAY_STATE = {
    "status": "accepted_with_limits",
    "verdict": "REVIEWED_EVIDENCE_REPLAY_ACCEPTED_WITH_LIMITS",
    "run_dir": "/tmp/dynaremcp_arc12_aguiar_gopinath_replay_20260715_v2",
    "run_manifest_sha256": "a9e2df4b48d5d0b06d816c823f1de6a6f1156a7cdf109ea0c36c0e591a34af1e",
    "controller_state_sha256": "baffabe34217e7bfe5af20f82c4c1d5b1ada1598a91f6b75e1385d2962ee97f5",
    "adapter_receipts_sha256": "51be0e9f18a5f02be758212148f63009ea4f56326b9c6a0bef0d8a9d9bde5d48",
    "transitions_sha256": "565e3b9eaa61d2cb22b0b4827cba69a15368110e854119206cefcc01fab15d1e",
    "close_sha256": "f11ecdb0b69224a065a15002fdb0d6e61e8d25e65e9f3a28947b9a63b4d39088",
    "close_manifest_sha256": "896abd025c6a26b251595f431bf3f6a22e44d3574b28ca97c4db0d6c84ff98f3",
    "adapter_receipt_count": 1,
    "transition_count": 5,
    "controller_scientific_status": "not_established_by_replay",
    "model_execution_performed": False,
    "product_readiness": False,
}

AGUIAR_GOPINATH_SOURCE_CLOSURE_STATE = {
    "status": "complete_with_limits_runtime_not_authorized",
    "verdict": (
        "AGUIAR_GOPINATH_SOURCE_CLOSURE_COMPLETE_"
        "RUNTIME_CONTRACT_FROZEN_AUTHORITY_REQUIRED"
    ),
    "result_note": AGUIAR_GOPINATH_SOURCE_CLOSURE_RESULT,
    "result_sha256": AGUIAR_GOPINATH_SOURCE_CLOSURE_RESULT_SHA256,
    "plan_sha256": AGUIAR_GOPINATH_SOURCE_CLOSURE_PLAN_SHA256,
    "runtime_contract": AGUIAR_GOPINATH_RUNTIME_CONTRACT,
    "runtime_contract_sha256": AGUIAR_GOPINATH_RUNTIME_CONTRACT_SHA256,
    "model_execution_performed": False,
    "generated_model_authoring_performed": False,
    "product_promotion_authorized": False,
}

AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_REQUIRED_STATE = {
    "status": "required_not_authorized",
    "execution_authorized": False,
    "generated_model_authoring_authorized": False,
    "authorization_source": None,
    "plan_sha256": AGUIAR_GOPINATH_SOURCE_CLOSURE_PLAN_SHA256,
    "runtime_contract_sha256": AGUIAR_GOPINATH_RUNTIME_CONTRACT_SHA256,
    "cpu_only": True,
    "model_process_budget": 20,
    "preflight_processes": 2,
    "conditional_remaining_processes": 18,
    "one_process_at_a_time": True,
    "timeout_seconds_per_process": 180,
    "paired_seeds": list(range(2026071401, 2026071411)),
    "output_dir": AGUIAR_GOPINATH_RUNTIME_OUTPUT,
    "stop_on_first_veto": True,
    "install_authorized": False,
    "network_authorized": False,
    "gpu_authorized": False,
    "retrieved_original_mutation_authorized": False,
    "empirical_data_authoring_authorized": False,
    "extra_branch_seed_retry_authorized": False,
    "publication_authorized": False,
    "commit_push_authorized": False,
    "destructive_action_authorized": False,
    "claim_default_product_promotion_authorized": False,
}

AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_GRANTED_STATE = {
    **AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_REQUIRED_STATE,
    "status": "authorized_not_started_single_use",
    "execution_authorized": True,
    "generated_model_authoring_authorized": True,
    "authorization_source": (
        "explicit_human_user_message_2026_07_14_exact_plan_and_contract_hashes"
    ),
    "maximum_uses": 1,
    "uses_started": 0,
    "uses_completed": 0,
}

AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_IN_PROGRESS_STATE = {
    **AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_GRANTED_STATE,
    "status": "authorized_in_progress_single_use",
    "uses_started": 1,
}

AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_CONSUMED_STATE = {
    **AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_IN_PROGRESS_STATE,
    "status": "consumed_stopped_on_first_preflight_process_exit_veto",
    "execution_authorized": False,
    "generated_model_authoring_authorized": False,
    "uses_completed": 1,
    "processes_attempted": 1,
    "processes_accepted": 0,
    "preflight_completed": False,
    "conditional_remaining_started": False,
    "stop_reason": "paper_beta_0p98_seed_2026071401_process_exit_veto",
    "partial_manifest": AGUIAR_GOPINATH_PARTIAL_MANIFEST,
    "partial_manifest_sha256": AGUIAR_GOPINATH_PARTIAL_MANIFEST_SHA256,
    "failed_process_record": AGUIAR_GOPINATH_FAILED_PROCESS_RECORD,
    "failed_process_record_sha256": AGUIAR_GOPINATH_FAILED_PROCESS_RECORD_SHA256,
    "failure_class": "runtime_compatibility_failure_octave_workspace_orientation",
}

AGUIAR_GOPINATH_RUNTIME_RESULT_STATE = {
    "status": "full_v3_numerically_valid_simulated_comparator_complete_with_mixed_compatibility",
    "verdict": (
        "AGUIAR_GOPINATH_TABLE5_FULL_V3_NUMERICALLY_VALID_SIMULATED_"
        "COMPARATOR_COMPLETE_WITH_MIXED_COMPATIBILITY"
    ),
    "result_note": AGUIAR_GOPINATH_RUNTIME_RESULT,
    "result_sha256": AGUIAR_GOPINATH_RUNTIME_RESULT_SHA256,
    "processes_attempted": 20,
    "processes_accepted": 20,
    "all_runtime_vetoes_pass": True,
    "paper_beta_compatible_rows": 5,
    "paper_beta_inconclusive_rows": 5,
    "code_beta_compatible_rows": 6,
    "code_beta_inconclusive_rows": 4,
    "discrepant_rows": 0,
    "exact_replication_claimed": False,
    "fresh_rerun_authorized": False,
}

AGUIAR_GOPINATH_FULL_V2_AUTHORIZATION_CONSUMED_STATE = {
    "status": "consumed_stopped_on_first_preflight_preprocessor_veto",
    "execution_authorized": False,
    "generated_model_authoring_authorized": False,
    "authorization_source": (
        "explicit_human_user_message_2026_07_14_exact_repaired_harness_and_test_hashes"
    ),
    "plan_sha256": AGUIAR_GOPINATH_SOURCE_CLOSURE_PLAN_SHA256,
    "runtime_contract_sha256": AGUIAR_GOPINATH_RUNTIME_CONTRACT_SHA256,
    "authorized_harness_sha256": AGUIAR_GOPINATH_FULL_V2_HARNESS_SHA256,
    "authorized_focused_test_sha256": AGUIAR_GOPINATH_FULL_V2_TEST_SHA256,
    "cpu_only": True,
    "model_process_budget": 20,
    "maximum_uses": 1,
    "uses_started": 1,
    "uses_completed": 1,
    "preflight_processes": 2,
    "conditional_remaining_processes": 18,
    "one_process_at_a_time": True,
    "timeout_seconds_per_process": 180,
    "paired_seeds": list(range(2026071401, 2026071411)),
    "output_dir": AGUIAR_GOPINATH_FULL_V2_OUTPUT,
    "stop_on_first_veto": True,
    "install_authorized": False,
    "network_authorized": False,
    "gpu_authorized": False,
    "retrieved_original_mutation_authorized": False,
    "empirical_data_authoring_authorized": False,
    "extra_branch_seed_retry_authorized": False,
    "publication_authorized": False,
    "commit_push_authorized": False,
    "destructive_action_authorized": False,
    "claim_default_product_promotion_authorized": False,
    "processes_attempted": 1,
    "processes_accepted": 0,
    "preflight_completed": False,
    "conditional_remaining_started": False,
    "stop_reason": "paper_beta_0p98_seed_2026071401_dynare_preprocessor_exit_veto",
    "partial_manifest": AGUIAR_GOPINATH_FULL_V2_PARTIAL_MANIFEST,
    "partial_manifest_sha256": AGUIAR_GOPINATH_FULL_V2_PARTIAL_MANIFEST_SHA256,
    "failed_process_record": AGUIAR_GOPINATH_FULL_V2_FAILED_PROCESS_RECORD,
    "failed_process_record_sha256": AGUIAR_GOPINATH_FULL_V2_FAILED_PROCESS_RECORD_SHA256,
    "failure_class": (
        "generated_model_preprocessor_compatibility_failure_"
        "colon_index_and_endogenous_reassignment"
    ),
}

AGUIAR_GOPINATH_FULL_V3_AUTHORIZATION_CONSUMED_STATE = {
    "status": "consumed_accepted_runtime_complete",
    "execution_authorized": False,
    "generated_model_authoring_authorized": False,
    "authorization_source": (
        "explicit_human_user_message_2026_07_14_exact_preprocessor_valid_"
        "harness_static_and_contract_hashes"
    ),
    "plan_sha256": AGUIAR_GOPINATH_SOURCE_CLOSURE_PLAN_SHA256,
    "runtime_contract_sha256": AGUIAR_GOPINATH_RUNTIME_CONTRACT_SHA256,
    "authorized_harness_sha256": AGUIAR_GOPINATH_STATIC_REPAIR_V2_HARNESS_SHA256,
    "authorized_focused_test_sha256": AGUIAR_GOPINATH_STATIC_REPAIR_V2_TEST_SHA256,
    "authorized_static_manifest_sha256": AGUIAR_GOPINATH_STATIC_REPAIR_V2_MANIFEST_SHA256,
    "authorized_static_validation_sha256": AGUIAR_GOPINATH_STATIC_REPAIR_V2_VALIDATION_SHA256,
    "cpu_only": True,
    "model_process_budget": 20,
    "maximum_uses": 1,
    "uses_started": 1,
    "uses_completed": 1,
    "preflight_processes": 2,
    "conditional_remaining_processes": 18,
    "one_process_at_a_time": True,
    "timeout_seconds_per_process": 180,
    "paired_seeds": list(range(2026071401, 2026071411)),
    "output_dir": AGUIAR_GOPINATH_FULL_V3_OUTPUT,
    "stop_on_first_veto": True,
    "install_authorized": False,
    "network_authorized": False,
    "gpu_authorized": False,
    "retrieved_original_mutation_authorized": False,
    "empirical_data_authoring_authorized": False,
    "extra_branch_seed_retry_authorized": False,
    "publication_authorized": False,
    "commit_push_authorized": False,
    "destructive_action_authorized": False,
    "claim_default_product_promotion_authorized": False,
    "processes_attempted": 20,
    "processes_accepted": 20,
    "preflight_completed": True,
    "conditional_remaining_started": True,
    "all_runtime_vetoes_pass": True,
    "run_manifest": AGUIAR_GOPINATH_FULL_V3_RUN_MANIFEST,
    "run_manifest_sha256": AGUIAR_GOPINATH_FULL_V3_RUN_MANIFEST_SHA256,
    "runtime_result": AGUIAR_GOPINATH_FULL_V3_RUNTIME_RESULT,
    "runtime_result_sha256": AGUIAR_GOPINATH_FULL_V3_RUNTIME_RESULT_SHA256,
    "preflight_certificate": AGUIAR_GOPINATH_FULL_V3_PREFLIGHT_CERTIFICATE,
    "preflight_certificate_sha256": AGUIAR_GOPINATH_FULL_V3_PREFLIGHT_CERTIFICATE_SHA256,
    "moment_classification": AGUIAR_GOPINATH_FULL_V3_MOMENT_CLASSIFICATION,
    "moment_classification_sha256": AGUIAR_GOPINATH_FULL_V3_MOMENT_CLASSIFICATION_SHA256,
}

BORN_PFEIFER_R5_PACKAGE_MANIFEST = (
    "docs/AIpostdoc/literature/"
    "born_pfeifer_2018_foundation_corpus_2026_07_13/"
    "10_report_and_code_package/package_manifest.json"
)
BORN_PFEIFER_R5_PACKAGE_MANIFEST_SHA256 = (
    "a85a28f97c0310a330e7fad285829d2528e03d9b1b9a1fba9d9c1afc77df9dbb"
)
BORN_PFEIFER_R5_PACKAGE_VALIDATION = (
    "docs/AIpostdoc/literature/"
    "born_pfeifer_2018_foundation_corpus_2026_07_13/"
    "10_report_and_code_package/package_validation.json"
)
BORN_PFEIFER_R5_PACKAGE_VALIDATION_SHA256 = (
    "929ab6a17b239a1ccf5db229e2d16154fdbbc8a93d471ec1979cbf9d13ddbc20"
)
BORN_PFEIFER_R5_REPORT_PDF = (
    "docs/AIpostdoc/literature/"
    "born_pfeifer_2018_foundation_corpus_2026_07_13/"
    "10_report_and_code_package/born_pfeifer_table4_replication_note.pdf"
)
BORN_PFEIFER_R5_REPORT_PDF_SHA256 = (
    "8fbe6b0a1400d5270fcd6e15c5e6cc506e8e1352da87368ccc986fedba749e6b"
)
BORN_PFEIFER_R5_REVIEW = (
    "docs/reviews/"
    "audit_replicate_born_pfeifer_r5_report_package_review_2026_07_14.md"
)
BORN_PFEIFER_R5_REVIEW_SHA256 = (
    "5b898b4cb9aa0391582897fd5b632101918501cddfbbd8f8462ec2b18dfa0422"
)
BORN_PFEIFER_R5_RESULT = (
    "docs/AIpostdoc/results/"
    "audit_replicate_second_paper_born_pfeifer_reader_report_and_code_package_2026_07_14.md"
)
BORN_PFEIFER_R5_RESULT_SHA256 = (
    "053c80ab19073af3008196bce88e9b4842dd4b4b5daa2e014b4e802d22abc063"
)
BORN_PFEIFER_PILOT_CLOSE = (
    "docs/AIpostdoc/results/"
    "audit_replicate_second_paper_born_pfeifer_close_and_failure_backlog_2026_07_14.md"
)
BORN_PFEIFER_PILOT_CLOSE_SHA256 = (
    "41839c3a9ea7f95372f95ec46694f31755d4eb1735478297ed4d0fff1f70256c"
)

BORN_PFEIFER_PILOT_COMPLETED_HISTORY = {
    "milestone_id": "arc_milestone_07_second_paper_generalization_pilot",
    "status": "reviewed_complete_with_limits_same_source_object_reconstruction",
    "completed_at": "2026-07-14",
    "plan_file": PRODUCT_READINESS_REVIEW_FRONTIER["plan_file"],
    "result_note": BORN_PFEIFER_PILOT_CLOSE,
}

BORN_PFEIFER_TABLE4_RUNTIME_AUTHORIZATION_STATE = {
    "status": "consumed_stopped_on_first_preflight_veto",
    "execution_authorized": False,
    "authorization_source": "explicit_human_user_message_2026_07_13",
    "authorization_scope": (
        "two_fresh_six_case_preflight_repetitions_then_conditional_"
        "fourteen_case_composite_expansion_if_all_preflight_vetoes_clear"
    ),
    "cpu_only": True,
    "preflight_processes": 12,
    "attempted_preflight_processes": 3,
    "unattempted_preflight_processes": 9,
    "conditional_expansion_processes": 14,
    "conditional_expansion_activated": False,
    "stop_reason": "first_preflight_process_exit_veto",
    "partial_manifest": (
        "docs/AIpostdoc/literature/"
        "born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/"
        "table4_two_definition_dynare5_2026_07_13/preflight/"
        "partial_preflight_manifest.json"
    ),
    "install_authorized": False,
    "network_authorized": False,
    "gpu_authorized": False,
    "retrieved_original_mutation_authorized": False,
}

BORN_PFEIFER_TABLE4_DISPATCH_PROBE_AUTHORIZATION_STATE = {
    "status": "consumed_passed_normal_dispatch_fallback_not_triggered",
    "execution_authorized": False,
    "authorization_source": "explicit_human_user_message_2026_07_14",
    "authorization_scope": "one_fresh_cpu_only_same_slope_ehl_calvo_strict_wage_dispatch_probe",
    "case_id": "same_slope__ehl_calvo__strict__wage",
    "model_process_budget": 1,
    "maximum_uses": 1,
    "uses_started": 1,
    "uses_completed": 1,
    "implementation_sha256": "6120beeb93100d78a2f52e4fe0bb1c09dad03dec73a70d42deeec233f9d0aa81",
    "focused_test_sha256": "165fe726ad51a259d346cca32ffb2f4d5a8432fa53927cb83a1cd61f2e4d49ca",
    "static_manifest_sha256": "1dc19df6ff994130757b53c5fa8a2d27fd0f2760388d29a1bfc27e82ef442648",
    "static_validation_sha256": "ff83307bc3b37ce6284c8bdbf58bbd09a0f2a2b1796b4d4f0c47abdac3013423",
    "result_status": "wage_dispatch_compatibility_probe_passed",
    "dispatch_fallback_used": False,
    "result_manifest_sha256": "3aef3398ece21922cf70c8307141f91874e32863f769a9c07cfee04a7ce8b7fe",
    "dispatch_probe_result_sha256": "2adb9704345966923957161aa1dd29c8afc0784bc70ddcc8479caeda05b2e167",
    "preflight_restart_authorized": False,
    "conditional_expansion_authorized": False,
    "install_authorized": False,
    "network_authorized": False,
    "gpu_authorized": False,
    "retrieved_original_mutation_authorized": False,
}

BORN_PFEIFER_TABLE4_FRESH_PREFLIGHT_AUTHORIZATION_STATE = {
    "status": "authorized_in_progress_single_use",
    "execution_authorized": True,
    "authorization_source": "explicit_human_user_message_2026_07_14_continue_with_runbook",
    "authorization_scope": "fresh_complete_12_process_cpu_only_paired_preflight_under_static_v6",
    "cpu_only": True,
    "model_process_budget": 12,
    "maximum_uses": 1,
    "uses_started": 1,
    "uses_completed": 0,
    "output_dir": (
        "docs/AIpostdoc/literature/"
        "born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/"
        "table4_two_definition_dynare5_2026_07_13/preflight_v2"
    ),
    "implementation_sha256": "6120beeb93100d78a2f52e4fe0bb1c09dad03dec73a70d42deeec233f9d0aa81",
    "focused_test_sha256": "165fe726ad51a259d346cca32ffb2f4d5a8432fa53927cb83a1cd61f2e4d49ca",
    "static_manifest_sha256": "1dc19df6ff994130757b53c5fa8a2d27fd0f2760388d29a1bfc27e82ef442648",
    "static_validation_sha256": "ff83307bc3b37ce6284c8bdbf58bbd09a0f2a2b1796b4d4f0c47abdac3013423",
    "stop_on_first_veto": True,
    "conditional_expansion_authorized": False,
    "install_authorized": False,
    "network_authorized": False,
    "gpu_authorized": False,
    "retrieved_original_mutation_authorized": False,
}

BORN_PFEIFER_TABLE4_FRESH_PREFLIGHT_CONSUMED_STATE = {
    **BORN_PFEIFER_TABLE4_FRESH_PREFLIGHT_AUTHORIZATION_STATE,
    "status": "consumed_accepted_expansion_not_authorized",
    "execution_authorized": False,
    "uses_completed": 1,
    "processes_attempted": 12,
    "processes_accepted": 12,
    "dispatch_fallback_uses": 0,
    "certificate_accepted": True,
    "preflight_certificate": (
        "docs/AIpostdoc/literature/"
        "born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/"
        "table4_two_definition_dynare5_2026_07_13/preflight_v2/"
        "preflight_certificate.json"
    ),
    "preflight_certificate_sha256": "d8922bbade0e5937f73acef2835ac320ff2d2891c492a80bb3285523e13779f4",
    "run_manifest": (
        "docs/AIpostdoc/literature/"
        "born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/"
        "table4_two_definition_dynare5_2026_07_13/preflight_v2/run_manifest.json"
    ),
    "run_manifest_sha256": "08abb057e01bc81718d027e6ec64ad8d20bd94b10d06f49d65cec754e1a0f8e7",
    "result_note": (
        "docs/AIpostdoc/results/"
        "audit_replicate_second_paper_born_pfeifer_table4_fresh_preflight_2026_07_14.md"
    ),
    "result_note_sha256": "6c20f8c428f9191d5a28591ea4e001a32ccb0c43ed8073000579e3b7e9cb4440",
}

BORN_PFEIFER_TABLE4_PREFLIGHT_CERTIFICATE = (
    BORN_PFEIFER_TABLE4_FRESH_PREFLIGHT_CONSUMED_STATE["preflight_certificate"]
)
BORN_PFEIFER_TABLE4_PREFLIGHT_RUN_MANIFEST = (
    BORN_PFEIFER_TABLE4_FRESH_PREFLIGHT_CONSUMED_STATE["run_manifest"]
)
BORN_PFEIFER_TABLE4_PREFLIGHT_RESULT = (
    BORN_PFEIFER_TABLE4_FRESH_PREFLIGHT_CONSUMED_STATE["result_note"]
)

BORN_PFEIFER_TABLE4_EXPANSION_AUTHORIZATION_STATE = {
    "status": "authorized_in_progress_single_use",
    "execution_authorized": True,
    "authorization_source": "explicit_human_user_message_2026_07_14_fourteen_case_expansion",
    "authorization_scope": "exactly_14_remaining_cpu_only_table4_composite_processes",
    "cpu_only": True,
    "model_process_budget": 14,
    "maximum_uses": 1,
    "uses_started": 1,
    "uses_completed": 0,
    "output_dir": (
        "docs/AIpostdoc/literature/"
        "born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/"
        "table4_two_definition_dynare5_2026_07_13/full_v1"
    ),
    "preflight_certificate": BORN_PFEIFER_TABLE4_PREFLIGHT_CERTIFICATE,
    "preflight_certificate_sha256": "d8922bbade0e5937f73acef2835ac320ff2d2891c492a80bb3285523e13779f4",
    "implementation_sha256": "6120beeb93100d78a2f52e4fe0bb1c09dad03dec73a70d42deeec233f9d0aa81",
    "focused_test_sha256": "165fe726ad51a259d346cca32ffb2f4d5a8432fa53927cb83a1cd61f2e4d49ca",
    "stop_on_first_veto": True,
    "install_authorized": False,
    "network_authorized": False,
    "gpu_authorized": False,
    "retrieved_original_mutation_authorized": False,
    "publication_authorized": False,
    "commit_push_authorized": False,
    "destructive_action_authorized": False,
    "claim_default_product_promotion_authorized": False,
}

BORN_PFEIFER_TABLE4_EXPANSION_CONSUMED_STATE = {
    **BORN_PFEIFER_TABLE4_EXPANSION_AUTHORIZATION_STATE,
    "status": "consumed_accepted_runtime_complete",
    "execution_authorized": False,
    "uses_completed": 1,
    "processes_attempted": 14,
    "processes_accepted": 14,
    "dispatch_fallback_uses": 0,
    "primary_criterion_pass": True,
    "runtime_result": (
        "docs/AIpostdoc/literature/"
        "born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/"
        "table4_two_definition_dynare5_2026_07_13/full_v1/runtime_result.json"
    ),
    "runtime_result_sha256": "3d8225f3ea4a96465956440314a9dc0a103caad2eb9bf717127eac60dc6e0ccb",
    "run_manifest": (
        "docs/AIpostdoc/literature/"
        "born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/"
        "table4_two_definition_dynare5_2026_07_13/full_v1/run_manifest.json"
    ),
    "run_manifest_sha256": "e531d6c3c94d851b42187a417ad94a82e3665a5d711b476d92ab7821cbbf4da4",
    "same_slope_comparison": (
        "docs/AIpostdoc/literature/"
        "born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/"
        "table4_two_definition_dynare5_2026_07_13/full_v1/"
        "same_slope_table4_comparison.csv"
    ),
    "same_slope_comparison_sha256": "ab0e107bccf6006a5e379bf9dd336cab2e6861b755aaa334d234c743fa009248",
    "definition_deltas": (
        "docs/AIpostdoc/literature/"
        "born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/"
        "table4_two_definition_dynare5_2026_07_13/full_v1/"
        "two_definition_deltas.csv"
    ),
    "definition_deltas_sha256": "70820b53572427e175e050d2261232123cd7255428b4c3252e7a2516cddf1e5a",
    "result_note": (
        "docs/AIpostdoc/results/"
        "audit_replicate_second_paper_born_pfeifer_two_definition_table4_runtime_2026_07_13.md"
    ),
    "result_note_sha256": "e21bb2d97b888941287c0eb7ba24bb91e7b61985d8de7fdca1b7e1767c8390ce",
}

BORN_PFEIFER_TABLE4_FULL_RUNTIME_RESULT = (
    BORN_PFEIFER_TABLE4_EXPANSION_CONSUMED_STATE["runtime_result"]
)
BORN_PFEIFER_TABLE4_FULL_RUN_MANIFEST = (
    BORN_PFEIFER_TABLE4_EXPANSION_CONSUMED_STATE["run_manifest"]
)
BORN_PFEIFER_TABLE4_FULL_COMPARISON = (
    BORN_PFEIFER_TABLE4_EXPANSION_CONSUMED_STATE["same_slope_comparison"]
)
BORN_PFEIFER_TABLE4_FULL_DELTAS = (
    BORN_PFEIFER_TABLE4_EXPANSION_CONSUMED_STATE["definition_deltas"]
)
BORN_PFEIFER_TABLE4_FULL_RESULT_NOTE = (
    BORN_PFEIFER_TABLE4_EXPANSION_CONSUMED_STATE["result_note"]
)

BORN_PFEIFER_TABLE4_IMPLEMENTATION = (
    "docs/AIpostdoc/literature/"
    "born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/"
    "generated_dynare5/born_pfeifer_table4_runtime.py"
)
BORN_PFEIFER_TABLE4_TEST = (
    "docs/AIpostdoc/literature/"
    "born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/"
    "generated_dynare5/test_born_pfeifer_table4_runtime.py"
)
BORN_PFEIFER_TABLE4_STATIC_MANIFEST = (
    "docs/AIpostdoc/literature/"
    "born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/"
    "table4_two_definition_dynare5_2026_07_13/static_v4/static_manifest.json"
)
BORN_PFEIFER_TABLE4_STATIC_VALIDATION = (
    "docs/AIpostdoc/literature/"
    "born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/"
    "table4_two_definition_dynare5_2026_07_13/static_v4/static_validation.json"
)
BORN_PFEIFER_TABLE4_REPAIR_STATIC_MANIFEST = (
    "docs/AIpostdoc/literature/"
    "born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/"
    "table4_two_definition_dynare5_2026_07_13/static_v6/static_manifest.json"
)
BORN_PFEIFER_TABLE4_REPAIR_STATIC_VALIDATION = (
    "docs/AIpostdoc/literature/"
    "born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/"
    "table4_two_definition_dynare5_2026_07_13/static_v6/static_validation.json"
)
BORN_PFEIFER_TABLE4_PARTIAL_MANIFEST = (
    "docs/AIpostdoc/literature/"
    "born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/"
    "table4_two_definition_dynare5_2026_07_13/preflight/"
    "partial_preflight_manifest.json"
)
BORN_PFEIFER_TABLE4_PARTIAL_RESULT = (
    "docs/AIpostdoc/results/"
    "audit_replicate_second_paper_born_pfeifer_table4_partial_preflight_2026_07_13.md"
)
BORN_PFEIFER_TABLE4_PARTIAL_RESET_MEMO = (
    "docs/AIpostdoc/reset_memos/"
    "audit_replicate_second_paper_born_pfeifer_table4_partial_preflight_reset_memo_2026_07_13.md"
)
BORN_PFEIFER_TABLE4_DISPATCH_REVIEW = (
    "docs/reviews/"
    "audit_replicate_born_pfeifer_table4_dispatch_fallback_review_2026_07_13.md"
)
BORN_PFEIFER_TABLE4_DISPATCH_PROBE_MANIFEST = (
    "docs/AIpostdoc/literature/"
    "born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/"
    "table4_two_definition_dynare5_2026_07_13/dispatch_probe_v1/run_manifest.json"
)
BORN_PFEIFER_TABLE4_DISPATCH_PROBE_RESULT_PAYLOAD = (
    "docs/AIpostdoc/literature/"
    "born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/"
    "table4_two_definition_dynare5_2026_07_13/dispatch_probe_v1/"
    "dispatch_probe_result.json"
)
BORN_PFEIFER_TABLE4_DISPATCH_PROBE_RESULT = (
    "docs/AIpostdoc/results/"
    "audit_replicate_second_paper_born_pfeifer_table4_dispatch_probe_2026_07_14.md"
)
BORN_PFEIFER_TABLE4_DISPATCH_PROBE_RESET_MEMO = (
    "docs/AIpostdoc/reset_memos/"
    "audit_replicate_second_paper_born_pfeifer_table4_dispatch_probe_reset_memo_2026_07_14.md"
)

BORN_PFEIFER_TABLE4_STAGE0_HISTORY = {
    "artifact_class": "audit_replicate_born_pfeifer_table4_stage0",
    "milestone_id": "arc_milestone_07_second_paper_generalization_pilot",
    "status": "reviewed_stage0_static_accepted_runtime_not_authorized",
    "plan_file": SECOND_PAPER_GENERALIZATION_FRONTIER["plan_file"],
    "result_note": (
        "docs/AIpostdoc/results/"
        "audit_replicate_second_paper_born_pfeifer_table4_stage0_2026_07_13.md"
    ),
    "reset_memo": (
        "docs/AIpostdoc/reset_memos/"
        "audit_replicate_second_paper_born_pfeifer_table4_stage0_reset_memo_2026_07_13.md"
    ),
    "review_record": (
        "docs/reviews/"
        "audit_replicate_born_pfeifer_table2_result_and_table4_runtime_review_bundle_2026_07_13.md"
    ),
    "static_manifest": BORN_PFEIFER_TABLE4_STATIC_MANIFEST,
}

BORN_PFEIFER_TABLE4_PARTIAL_PREFLIGHT_HISTORY = {
    "artifact_class": "audit_replicate_born_pfeifer_table4_partial_preflight",
    "milestone_id": "arc_milestone_07_second_paper_generalization_pilot",
    "status": "stopped_after_three_attempts_dispatch_compatibility_repair_unexecuted",
    "plan_file": SECOND_PAPER_GENERALIZATION_FRONTIER["plan_file"],
    "partial_manifest": BORN_PFEIFER_TABLE4_PARTIAL_MANIFEST,
    "result_note": BORN_PFEIFER_TABLE4_PARTIAL_RESULT,
    "reset_memo": BORN_PFEIFER_TABLE4_PARTIAL_RESET_MEMO,
    "repair_static_manifest": BORN_PFEIFER_TABLE4_REPAIR_STATIC_MANIFEST,
    "repair_review": BORN_PFEIFER_TABLE4_DISPATCH_REVIEW,
}

BORN_PFEIFER_TABLE4_DISPATCH_PROBE_HISTORY = {
    "artifact_class": "audit_replicate_born_pfeifer_table4_dispatch_probe",
    "milestone_id": "arc_milestone_07_second_paper_generalization_pilot",
    "status": "passed_normal_dispatch_fallback_not_triggered_preflight_not_authorized",
    "plan_file": SECOND_PAPER_GENERALIZATION_FRONTIER["plan_file"],
    "run_manifest": BORN_PFEIFER_TABLE4_DISPATCH_PROBE_MANIFEST,
    "result_payload": BORN_PFEIFER_TABLE4_DISPATCH_PROBE_RESULT_PAYLOAD,
    "result_note": BORN_PFEIFER_TABLE4_DISPATCH_PROBE_RESULT,
    "reset_memo": BORN_PFEIFER_TABLE4_DISPATCH_PROBE_RESET_MEMO,
}

HANSEN_PILOT_COMPLETED_HISTORY = {
    "milestone_id": "arc_milestone_05_fresh_small_paper_pilot",
    "status": "reviewed_complete_with_limits_best_available_reconstruction",
    "completed_at": "2026-07-13",
    "plan_file": (
        "docs/plans/"
        "audit_replicate_academic_science_pivot_master_program_2026_07_13.md"
    ),
    "result_note": (
        "docs/AIpostdoc/results/"
        "audit_replicate_hansen_pilot_close_and_failure_backlog_2026_07_13.md"
    ),
}

PHASE03A_EXECUTION_AUTHORIZATION = {
    "status": "authorized_phase03a_lock_unification_tranche",
    "execution_authorized": True,
    "authorization_source": "explicit_human_user_message_2026_07_12",
    "authorization_scope": "phase03a_local_implementation_and_synthetic_execution",
    "accepted_plan_sha256": V39_PHASE03A_DESIGN_HISTORY["plan_sha256"],
    "accepted_review_sha256": V39_PHASE03A_DESIGN_HISTORY["review_sha256"],
    "current_tranche": "bound_writer_lock_unification_only",
    "quarantine_implementation_unlocked": False,
    "forbidden_without_separate_authorization": [
        "real_worker_or_model_api_call",
        "external_retrieval",
        "scientific_or_model_runtime",
        "model_data_or_yaml_edit",
        "phase03b_execution",
        "publication",
        "commit_or_push",
        "destructive_action",
    ],
}

PHASE03A_LOCK_UNIFICATION_ACCEPTANCE = {
    "artifact_class": "audit_replicate_v39_phase03a_lock_unification",
    "milestone_id": "arc_milestone_03_gate_engine",
    "status": "agreed_with_limits_quarantine_implementation_unlocked",
    "plan_file": V39_PHASE03A_DESIGN_HISTORY["plan_file"],
    "plan_sha256": V39_PHASE03A_DESIGN_HISTORY["plan_sha256"],
    "inventory_file": "docs/plans/audit_replicate_v39_phase03a_bound_writer_inventory_2026_07_12.md",
    "inventory_sha256": "31b3bc27e5972b6d8d7679e956c04aee90fe78eee8c0549a6bc419b332e90083",
    "candidate_binding": "76ebf64ae1dc32c94d1cfa476eb9e724f414d8fbf92a49dd45b6e7cbe63d739e",
    "review_bundle": "docs/reviews/audit_replicate_v39_phase03a_lock_unification_review_bundle_2026_07_12.md",
    "review_bundle_sha256": "a67154695c361b870f1551600c8be318d7df09e83a24d774f533a6449339ecf2",
    "review_record": "docs/reviews/audit_replicate_v39_phase03a_lock_unification_codex_fallback_review_2026_07_12.md",
    "review_record_sha256": "be5fd0546cfc4e4566c9820dd469b5f96f8c87044fc203f8e6536115c4e90d02",
    "verdict": "AGREE",
}

PHASE03A_QUARANTINE_EXECUTION_AUTHORIZATION = {
    "status": "authorized_phase03a_quarantine_implementation_tranche",
    "execution_authorized": True,
    "authorization_source": "explicit_human_user_message_2026_07_12",
    "authorization_scope": "phase03a_local_implementation_and_synthetic_execution",
    "accepted_plan_sha256": V39_PHASE03A_DESIGN_HISTORY["plan_sha256"],
    "accepted_review_sha256": V39_PHASE03A_DESIGN_HISTORY["review_sha256"],
    "current_tranche": "worker_output_quarantine_implementation",
    "quarantine_implementation_unlocked": True,
    "lock_unification_candidate_binding": PHASE03A_LOCK_UNIFICATION_ACCEPTANCE[
        "candidate_binding"
    ],
    "lock_unification_review_sha256": PHASE03A_LOCK_UNIFICATION_ACCEPTANCE[
        "review_record_sha256"
    ],
    "forbidden_without_separate_authorization": [
        "real_worker_or_model_api_call",
        "external_retrieval",
        "scientific_or_model_runtime",
        "model_data_or_yaml_edit",
        "phase03b_execution",
        "publication",
        "commit_or_push",
        "destructive_action",
    ],
}

PHASE03A_IMPLEMENTATION_ACCEPTANCE = {
    "artifact_class": "audit_replicate_v39_phase03a_worker_output_quarantine",
    "milestone_id": "arc_milestone_03_gate_engine",
    "status": "passed_with_limits_phase03b_not_authorized",
    "plan_file": V39_PHASE03A_DESIGN_HISTORY["plan_file"],
    "plan_sha256": V39_PHASE03A_DESIGN_HISTORY["plan_sha256"],
    "candidate_binding": "b5b1f750609013bc60a60858cb87e2c08328ebf34327ea08671ddb529975d444",
    "result_note": "docs/AIpostdoc/results/audit_replicate_v39_phase03a_worker_output_quarantine_result_2026_07_11.md",
    "reset_memo": "docs/AIpostdoc/reset_memos/audit_replicate_v39_phase03a_worker_output_quarantine_reset_memo_2026_07_12.md",
    "review_bundle": "docs/reviews/audit_replicate_v39_phase03a_implementation_review_bundle_2026_07_12.md",
    "review_bundle_sha256": "6f63cd67ff9781ebc62c16e23e3a7fcc3d7d7bca16a83e08f09783240cbfa392",
    "review_record": "docs/reviews/audit_replicate_v39_phase03a_implementation_codex_fallback_review_2026_07_12.md",
    "review_record_sha256": "29a8e5575d9733509fdb436a957151ccd97efd5613a4c7df8e36f301cb72f41f",
    "verdict": "AGREE",
}

PHASE03A_IMPLEMENTATION_CANDIDATE_PATHS = (
    "src/dynaremcp/audit_replicate.py",
    "src/dynaremcp/audit_replicate_quarantine.py",
    "src/dynaremcp/cli.py",
    "tests/test_audit_replicate_cli.py",
    "tests/test_audit_replicate_quarantine.py",
    "tests/test_audit_replicate_mission_control.py",
    "tests/fixtures/audit_replicate_phase03a/generic_valid_envelope.json",
    "tests/fixtures/audit_replicate_phase03a/bgs_valid_envelope.json",
    "tests/fixtures/audit_replicate_phase03a/untyped_worker_output.txt",
)

PHASE03B_DESIGN_HISTORY = {
    "artifact_class": "audit_replicate_v39_phase03b_design_review",
    "milestone_id": "arc_milestone_03_gate_engine",
    "status": "agreed_design_only_execution_not_authorized",
    "plan_file": "docs/plans/audit_replicate_v39_phase03b_definition_evolution_and_proposal_promotion_subplan_2026_07_12.md",
    "plan_sha256": "dfd2c8ccd511965f0cb4ba6571ebddef342f3ad99ac85f554fa2f28b1ca25df8",
    "review_bundle": "docs/reviews/audit_replicate_v39_phase03b_design_review_bundle_2026_07_12.md",
    "review_bundle_sha256": "3dea5c540d61e34819405a88c424c0bc578ac178b3ca7d442e3b374c03321c88",
    "review_record": "docs/reviews/audit_replicate_v39_phase03b_design_codex_fallback_review_2026_07_12.md",
    "review_record_sha256": "67632c21d61022055812e51c814f00dc4722e370cdd664cd04d2339e43f10a86",
    "verdict": "AGREE",
    "execution_status": "not_authorized",
}

PHASE03B_AUTHORIZATION_STATE = {
    "status": "not_authorized",
    "execution_authorized": False,
    "authorization_source": None,
    "required_authority": (
        "new_explicit_human_phase03b_implementation_and_local_synthetic_execution_authorization"
    ),
    "accepted_plan_sha256": PHASE03B_DESIGN_HISTORY["plan_sha256"],
    "accepted_review_sha256": PHASE03B_DESIGN_HISTORY["review_record_sha256"],
    "real_run_promotion_authorized": False,
}

PHASE03B_DEFERRED_STATE = {
    "status": "deferred_product_hardening_not_live_frontier",
    "execution_authorized": False,
    "authorization_source": "human_directed_academic_science_pivot_2026_07_13",
    "reopening_condition": "observed_integrity_failure_or_product_deployment_trigger",
    "accepted_plan_sha256": PHASE03B_DESIGN_HISTORY["plan_sha256"],
    "accepted_review_sha256": PHASE03B_DESIGN_HISTORY["review_record_sha256"],
    "real_run_promotion_authorized": False,
}

ACADEMIC_RESEARCH_PROFILE = {
    "profile_id": "audit_replicate_academic_research_v1",
    "status": "active",
    "authority_source": "explicit_human_user_message_2026_07_13",
    "threat_model_path": (
        "docs/AIpostdoc/audit_replicate_controller/"
        "academic_research_threat_model_2026_07_13.md"
    ),
    "master_program_path": (
        "docs/plans/audit_replicate_academic_science_pivot_master_program_2026_07_13.md"
    ),
    "tier_a_routine_local_authorized": True,
    "tier_b_bounded_scholarly_authorized": True,
    "tier_c_requires_explicit_human_authorization": True,
    "phase03b_disposition": "deferred_product_hardening_not_live_frontier",
}

PHASE03A_BOUND_WRITER_INVENTORY = {
    "path": "docs/plans/audit_replicate_v39_phase03a_bound_writer_inventory_2026_07_12.md",
    "sha256": "31b3bc27e5972b6d8d7679e956c04aee90fe78eee8c0549a6bc419b332e90083",
}

PHASE03A_REQUIRED_EVIDENCE = [
    "docs/plans/audit_replicate_v39_phase03a_worker_output_quarantine_subplan_2026_07_11.md",
    "docs/reviews/audit_replicate_v39_phase03a_design_codex_fallback_review_r5_2026_07_12.md",
    "docs/AIpostdoc/results/audit_replicate_v39_phase02_target_neutral_run_result_2026_07_11.md",
    "docs/AIpostdoc/reset_memos/audit_replicate_v39_phase02_target_neutral_run_reset_memo_2026_07_12.md",
    "docs/reviews/audit_replicate_v39_phase02_material_review_r6_supplement_2026_07_12.md",
    "docs/reviews/audit_replicate_v39_phase02_material_codex_fallback_review_r6_2026_07_12.md",
]

PHASE03A_LOCK_UNIFICATION_REQUIRED_EVIDENCE = [
    "docs/plans/audit_replicate_v39_phase03a_worker_output_quarantine_subplan_2026_07_11.md",
    "docs/reviews/audit_replicate_v39_phase03a_design_codex_fallback_review_r5_2026_07_12.md",
    PHASE03A_BOUND_WRITER_INVENTORY["path"],
    "docs/AIpostdoc/results/audit_replicate_v39_phase02_target_neutral_run_result_2026_07_11.md",
    "docs/AIpostdoc/reset_memos/audit_replicate_v39_phase02_target_neutral_run_reset_memo_2026_07_12.md",
    "docs/reviews/audit_replicate_v39_phase02_material_review_r6_supplement_2026_07_12.md",
    "docs/reviews/audit_replicate_v39_phase02_material_codex_fallback_review_r6_2026_07_12.md",
]

PHASE03A_QUARANTINE_REQUIRED_EVIDENCE = [
    "docs/plans/audit_replicate_v39_phase03a_worker_output_quarantine_subplan_2026_07_11.md",
    "docs/reviews/audit_replicate_v39_phase03a_design_codex_fallback_review_r5_2026_07_12.md",
    PHASE03A_BOUND_WRITER_INVENTORY["path"],
    PHASE03A_LOCK_UNIFICATION_ACCEPTANCE["review_bundle"],
    PHASE03A_LOCK_UNIFICATION_ACCEPTANCE["review_record"],
    "docs/AIpostdoc/results/audit_replicate_v39_phase02_target_neutral_run_result_2026_07_11.md",
    "docs/AIpostdoc/reset_memos/audit_replicate_v39_phase02_target_neutral_run_reset_memo_2026_07_12.md",
    "docs/reviews/audit_replicate_v39_phase02_material_review_r6_supplement_2026_07_12.md",
    "docs/reviews/audit_replicate_v39_phase02_material_codex_fallback_review_r6_2026_07_12.md",
]

PHASE03B_AUTHORIZATION_REQUIRED_EVIDENCE = [
    PHASE03B_DESIGN_HISTORY["plan_file"],
    PHASE03B_DESIGN_HISTORY["review_bundle"],
    PHASE03B_DESIGN_HISTORY["review_record"],
    PHASE03A_IMPLEMENTATION_ACCEPTANCE["result_note"],
    PHASE03A_IMPLEMENTATION_ACCEPTANCE["reset_memo"],
    PHASE03A_IMPLEMENTATION_ACCEPTANCE["review_bundle"],
    PHASE03A_IMPLEMENTATION_ACCEPTANCE["review_record"],
    V39_PHASE03A_DESIGN_HISTORY["plan_file"],
    PHASE03A_BOUND_WRITER_INVENTORY["path"],
    PHASE03A_LOCK_UNIFICATION_ACCEPTANCE["review_record"],
]

FRESH_PAPER_PILOT_REQUIRED_EVIDENCE = [
    ACADEMIC_RESEARCH_PROFILE["threat_model_path"],
    ACADEMIC_RESEARCH_PROFILE["master_program_path"],
    (
        "docs/plans/"
        "audit_replicate_fresh_paper_pilot_phase01_target_selection_and_corpus_2026_07_13.md"
    ),
    (
        "docs/AIpostdoc/results/"
        "audit_replicate_fresh_paper_pilot_phase01_target_selection_2026_07_13.md"
    ),
    (
        "docs/plans/"
        "audit_replicate_fresh_paper_pilot_phase02_hansen_technical_reading_and_alignment_2026_07_13.md"
    ),
    (
        "docs/AIpostdoc/results/"
        "audit_replicate_fresh_paper_pilot_phase02_hansen_alignment_2026_07_13.md"
    ),
    "docs/reviews/audit_replicate_hansen_phase02_alignment_review_bundle_2026_07_13.md",
    (
        "docs/plans/"
        "audit_replicate_fresh_paper_pilot_phase03_hansen_first_order_cpu_reconstruction_2026_07_13.md"
    ),
    (
        "docs/AIpostdoc/results/"
        "audit_replicate_fresh_paper_pilot_phase03_hansen_first_order_cpu_reconstruction_2026_07_13.md"
    ),
    (
        "docs/plans/"
        "audit_replicate_fresh_paper_pilot_phase04_hansen_dynare5_same_object_crosscheck_2026_07_13.md"
    ),
    (
        "docs/AIpostdoc/results/"
        "audit_replicate_fresh_paper_pilot_phase04_hansen_dynare5_same_object_crosscheck_2026_07_13.md"
    ),
    "docs/reviews/audit_replicate_hansen_phase04_same_object_result_review_2026_07_13.md",
    (
        "docs/AIpostdoc/literature/hansen_1985_foundation_corpus_2026_07_13/"
        "08_foundation_model/runs/phase04_dynare5_same_object_2026_07_13/full/"
        "run_manifest.json"
    ),
    FRESH_PAPER_PILOT_FRONTIER["plan_file"],
    (
        "docs/AIpostdoc/literature/"
        "hansen_1985_foundation_corpus_2026_07_13/README.md"
    ),
    (
        "docs/AIpostdoc/literature/"
        "hansen_1985_foundation_corpus_2026_07_13/corpus_manifest.jsonl"
    ),
]

SECOND_PAPER_GENERALIZATION_REQUIRED_EVIDENCE = [
    ACADEMIC_RESEARCH_PROFILE["threat_model_path"],
    (
        "docs/plans/"
        "audit_replicate_academic_science_pivot_visible_execution_runbook_2026_07_14.md"
    ),
    HANSEN_PILOT_COMPLETED_HISTORY["result_note"],
    (
        "docs/plans/"
        "audit_replicate_second_paper_generalization_target_selection_2026_07_13.md"
    ),
    (
        "docs/AIpostdoc/results/"
        "audit_replicate_second_paper_generalization_target_selection_2026_07_13.md"
    ),
    (
        "docs/AIpostdoc/literature/"
        "born_pfeifer_2018_foundation_corpus_2026_07_13/README.md"
    ),
    (
        "docs/AIpostdoc/literature/"
        "born_pfeifer_2018_foundation_corpus_2026_07_13/"
        "03_code_and_replication_sources/code_source_registry.md"
    ),
    (
        "docs/AIpostdoc/literature/"
        "born_pfeifer_2018_foundation_corpus_2026_07_13/"
        "05_pi_reading_notes/initial_technical_reading.md"
    ),
    (
        "docs/AIpostdoc/results/"
        "audit_replicate_second_paper_born_pfeifer_technical_reading_and_alignment_2026_07_13.md"
    ),
    SECOND_PAPER_GENERALIZATION_FRONTIER["plan_file"],
    BORN_PFEIFER_TABLE4_STAGE0_HISTORY["review_record"],
    BORN_PFEIFER_TABLE4_STAGE0_HISTORY["result_note"],
    BORN_PFEIFER_TABLE4_STAGE0_HISTORY["reset_memo"],
    BORN_PFEIFER_TABLE4_IMPLEMENTATION,
    BORN_PFEIFER_TABLE4_TEST,
    BORN_PFEIFER_TABLE4_STATIC_MANIFEST,
    BORN_PFEIFER_TABLE4_STATIC_VALIDATION,
    BORN_PFEIFER_TABLE4_PARTIAL_MANIFEST,
    BORN_PFEIFER_TABLE4_PARTIAL_RESULT,
    BORN_PFEIFER_TABLE4_PARTIAL_RESET_MEMO,
    BORN_PFEIFER_TABLE4_REPAIR_STATIC_MANIFEST,
    BORN_PFEIFER_TABLE4_REPAIR_STATIC_VALIDATION,
    BORN_PFEIFER_TABLE4_DISPATCH_REVIEW,
    BORN_PFEIFER_TABLE4_DISPATCH_PROBE_MANIFEST,
    BORN_PFEIFER_TABLE4_DISPATCH_PROBE_RESULT_PAYLOAD,
    BORN_PFEIFER_TABLE4_DISPATCH_PROBE_RESULT,
    BORN_PFEIFER_TABLE4_DISPATCH_PROBE_RESET_MEMO,
    BORN_PFEIFER_TABLE4_PREFLIGHT_CERTIFICATE,
    BORN_PFEIFER_TABLE4_PREFLIGHT_RUN_MANIFEST,
    BORN_PFEIFER_TABLE4_PREFLIGHT_RESULT,
    BORN_PFEIFER_TABLE4_FULL_RUNTIME_RESULT,
    BORN_PFEIFER_TABLE4_FULL_RUN_MANIFEST,
    BORN_PFEIFER_TABLE4_FULL_COMPARISON,
    BORN_PFEIFER_TABLE4_FULL_DELTAS,
    BORN_PFEIFER_TABLE4_FULL_RESULT_NOTE,
]

PRODUCT_READINESS_REVIEW_REQUIRED_EVIDENCE = [
    ACADEMIC_RESEARCH_PROFILE["threat_model_path"],
    ACADEMIC_RESEARCH_PROFILE["master_program_path"],
    PRODUCT_READINESS_REVIEW_FRONTIER["plan_file"],
    HANSEN_PILOT_COMPLETED_HISTORY["result_note"],
    BORN_PFEIFER_R5_PACKAGE_MANIFEST,
    BORN_PFEIFER_R5_PACKAGE_VALIDATION,
    BORN_PFEIFER_R5_REPORT_PDF,
    BORN_PFEIFER_R5_REVIEW,
    BORN_PFEIFER_R5_RESULT,
    BORN_PFEIFER_PILOT_CLOSE,
    BORN_PFEIFER_TABLE4_FULL_RUNTIME_RESULT,
    BORN_PFEIFER_TABLE4_FULL_RUN_MANIFEST,
]

GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_REQUIRED_EVIDENCE = [
    *PRODUCT_READINESS_REVIEW_REQUIRED_EVIDENCE,
    GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_FRONTIER["plan_file"],
    PRODUCT_READINESS_REVIEW_RESULT,
]

THIRD_CASE_GENERIC_INTAKE_REQUIRED_EVIDENCE = [
    ACADEMIC_RESEARCH_PROFILE["threat_model_path"],
    ACADEMIC_RESEARCH_PROFILE["master_program_path"],
    GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_FRONTIER["plan_file"],
    GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_RESULT,
    THIRD_CASE_GENERIC_INTAKE_FRONTIER["plan_file"],
]

AGUIAR_GOPINATH_SOURCE_CLOSURE_REQUIRED_EVIDENCE = [
    ACADEMIC_RESEARCH_PROFILE["threat_model_path"],
    ACADEMIC_RESEARCH_PROFILE["master_program_path"],
    GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_RESULT,
    THIRD_CASE_GENERIC_INTAKE_FRONTIER["plan_file"],
    THIRD_CASE_GENERIC_INTAKE_RESULT,
    AGUIAR_GOPINATH_CORPUS_README,
    AGUIAR_GOPINATH_SOURCE_CLOSURE_FRONTIER["plan_file"],
]

AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_REQUIRED_EVIDENCE = [
    ACADEMIC_RESEARCH_PROFILE["threat_model_path"],
    ACADEMIC_RESEARCH_PROFILE["master_program_path"],
    THIRD_CASE_GENERIC_INTAKE_RESULT,
    AGUIAR_GOPINATH_CORPUS_README,
    AGUIAR_GOPINATH_SOURCE_CLOSURE_FRONTIER["plan_file"],
    AGUIAR_GOPINATH_RUNTIME_CONTRACT,
    AGUIAR_GOPINATH_SOURCE_CLOSURE_RESULT,
    AGUIAR_GOPINATH_RUNTIME_RESULT,
    AGUIAR_GOPINATH_RUNTIME_REPAIR_AUTHORIZATION_FRONTIER["plan_file"],
]

AGUIAR_GOPINATH_EXACT_SAME_OBJECT_BRIDGE_SCOPING_REQUIRED_EVIDENCE = [
    ACADEMIC_RESEARCH_PROFILE["threat_model_path"],
    ACADEMIC_RESEARCH_PROFILE["master_program_path"],
    AGUIAR_GOPINATH_RUNTIME_REPAIR_AUTHORIZATION_FRONTIER["plan_file"],
    AGUIAR_GOPINATH_RUNTIME_RESULT,
    AGUIAR_GOPINATH_PACKAGE_MANIFEST,
    AGUIAR_GOPINATH_PACKAGE_VALIDATION,
    AGUIAR_GOPINATH_REPORT_PDF,
    AGUIAR_GOPINATH_PACKAGE_REVIEW,
    AGUIAR_GOPINATH_PACKAGE_CLOSE_RESULT,
    AGUIAR_GOPINATH_EXACT_SAME_OBJECT_BRIDGE_SCOPING_FRONTIER["plan_file"],
]

AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_AUTHORIZATION_REQUIRED_EVIDENCE = [
    ACADEMIC_RESEARCH_PROFILE["threat_model_path"],
    ACADEMIC_RESEARCH_PROFILE["master_program_path"],
    AGUIAR_GOPINATH_EXACT_SAME_OBJECT_BRIDGE_SCOPING_FRONTIER["plan_file"],
    AGUIAR_GOPINATH_POINT_MOMENT_OPERATOR_MAP,
    AGUIAR_GOPINATH_POINT_MOMENT_CANDIDATE_MATRIX,
    AGUIAR_GOPINATH_POINT_MOMENT_ASSUMPTION_LEDGER,
    AGUIAR_GOPINATH_POINT_MOMENT_PUBLIC_SEARCH_RECORD,
    AGUIAR_GOPINATH_POINT_MOMENT_CONTRACT,
    AGUIAR_GOPINATH_POINT_MOMENT_REVIEW,
    AGUIAR_GOPINATH_POINT_MOMENT_SCOPING_RESULT,
    AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_AUTHORIZATION_FRONTIER["plan_file"],
]

AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_REQUIRED_EVIDENCE = [
    ACADEMIC_RESEARCH_PROFILE["threat_model_path"],
    ACADEMIC_RESEARCH_PROFILE["master_program_path"],
    AGUIAR_GOPINATH_EXACT_SAME_OBJECT_BRIDGE_SCOPING_FRONTIER["plan_file"],
    AGUIAR_GOPINATH_POINT_MOMENT_OPERATOR_MAP,
    AGUIAR_GOPINATH_POINT_MOMENT_CANDIDATE_MATRIX,
    AGUIAR_GOPINATH_POINT_MOMENT_ASSUMPTION_LEDGER,
    AGUIAR_GOPINATH_POINT_MOMENT_PUBLIC_SEARCH_RECORD,
    AGUIAR_GOPINATH_POINT_MOMENT_CONTRACT,
    AGUIAR_GOPINATH_POINT_MOMENT_REVIEW,
    AGUIAR_GOPINATH_POINT_MOMENT_SCOPING_RESULT,
    AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_FRONTIER["plan_file"],
    AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_REVIEW,
]

AGUIAR_GOPINATH_DECISION_RULE_EXTRACTION_PLANNING_REQUIRED_EVIDENCE = [
    ACADEMIC_RESEARCH_PROFILE["threat_model_path"],
    ACADEMIC_RESEARCH_PROFILE["master_program_path"],
    AGUIAR_GOPINATH_POINT_MOMENT_OPERATOR_MAP,
    AGUIAR_GOPINATH_POINT_MOMENT_ASSUMPTION_LEDGER,
    AGUIAR_GOPINATH_POINT_MOMENT_CONTRACT,
    AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_FRONTIER["plan_file"],
    AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_REVIEW,
    AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION,
    AGUIAR_GOPINATH_POINT_MOMENT_FOCUSED_TEST,
    AGUIAR_GOPINATH_POINT_MOMENT_STATIC_MANIFEST,
    AGUIAR_GOPINATH_POINT_MOMENT_STATIC_VALIDATION,
    AGUIAR_GOPINATH_POINT_MOMENT_GRID_LEDGER,
    AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_RESULT,
    AGUIAR_GOPINATH_DECISION_RULE_EXTRACTION_PLANNING_FRONTIER["plan_file"],
]

AGUIAR_GOPINATH_DECISION_RULE_COMPLETE_REQUIRED_EVIDENCE = [
    ACADEMIC_RESEARCH_PROFILE["threat_model_path"],
    ACADEMIC_RESEARCH_PROFILE["master_program_path"],
    AGUIAR_GOPINATH_POINT_MOMENT_OPERATOR_MAP,
    AGUIAR_GOPINATH_POINT_MOMENT_ASSUMPTION_LEDGER,
    AGUIAR_GOPINATH_POINT_MOMENT_CONTRACT,
    AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_FRONTIER["plan_file"],
    AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_REVIEW,
    AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION,
    AGUIAR_GOPINATH_POINT_MOMENT_FOCUSED_TEST,
    AGUIAR_GOPINATH_POINT_MOMENT_STATIC_MANIFEST,
    AGUIAR_GOPINATH_POINT_MOMENT_STATIC_VALIDATION,
    AGUIAR_GOPINATH_POINT_MOMENT_GRID_LEDGER,
    AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_RESULT,
    AGUIAR_GOPINATH_DECISION_RULE_EXTRACTION_PLANNING_FRONTIER["plan_file"],
    AGUIAR_GOPINATH_DECISION_RULE_COMPLETE_FRONTIER["plan_file"],
    AGUIAR_GOPINATH_DECISION_RULE_PLAN_REVIEW,
    AGUIAR_GOPINATH_DECISION_RULE_EXTRACTION_MAP,
    AGUIAR_GOPINATH_DECISION_RULE_IMPLEMENTATION,
    AGUIAR_GOPINATH_DECISION_RULE_FOCUSED_TEST,
    AGUIAR_GOPINATH_DECISION_RULE_MANIFEST,
    AGUIAR_GOPINATH_DECISION_RULE_VALIDATION,
    AGUIAR_GOPINATH_DECISION_RULE_GRID_LEDGER,
    AGUIAR_GOPINATH_DECISION_RULE_RUN_MANIFEST,
    AGUIAR_GOPINATH_DECISION_RULE_POINT_MOMENTS,
    AGUIAR_GOPINATH_DECISION_RULE_COMPARISON,
    AGUIAR_GOPINATH_DECISION_RULE_RESULT,
    AGUIAR_GOPINATH_DECISION_RULE_RESULT_REVIEW,
]


def _path_label(path: Path, root: Path) -> str:
    try:
        return str(path.relative_to(root))
    except ValueError:
        return str(path)


def load_json(path: Path, errors: list[str], root: Path) -> dict[str, Any]:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        errors.append(f"missing_file:{_path_label(path, root)}")
        return {}
    except json.JSONDecodeError as exc:
        errors.append(f"invalid_json:{_path_label(path, root)}:{exc}")
        return {}
    if not isinstance(payload, dict):
        errors.append(f"json_root_not_object:{_path_label(path, root)}")
        return {}
    return payload


def _read_text(path: Path, errors: list[str], root: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError:
        errors.append(f"missing_file:{_path_label(path, root)}")
        return ""


def _parse_active_frontier_contract(
    mission_path: Path,
    errors: list[str],
    root: Path,
) -> dict[str, Any]:
    text = _read_text(mission_path, errors, root)
    if not text:
        return {}
    if text.count(ACTIVE_FRONTIER_BEGIN) != 1 or text.count(ACTIVE_FRONTIER_END) != 1:
        errors.append("mission_active_frontier_contract_marker_count_invalid")
        return {}
    begin = text.index(ACTIVE_FRONTIER_BEGIN) + len(ACTIVE_FRONTIER_BEGIN)
    end = text.index(ACTIVE_FRONTIER_END)
    if end <= begin:
        errors.append("mission_active_frontier_contract_marker_order_invalid")
        return {}
    fenced = text[begin:end].strip()
    if not fenced.startswith("```json\n") or not fenced.endswith("\n```"):
        errors.append("mission_active_frontier_contract_fence_invalid")
        return {}
    raw_json = fenced[len("```json\n") : -len("\n```")]
    try:
        contract = json.loads(raw_json)
    except json.JSONDecodeError as exc:
        errors.append(f"mission_active_frontier_contract_invalid_json:{exc}")
        return {}
    if not isinstance(contract, dict):
        errors.append("mission_active_frontier_contract_not_object")
        return {}
    return contract


def _validate_contract_shape(contract: dict[str, Any], errors: list[str], surface: str) -> None:
    for field in ACTIVE_FRONTIER_FIELDS:
        value = contract.get(field)
        if not isinstance(value, str) or not value:
            errors.append(f"frontier_contract_missing_or_invalid_field:{surface}:{field}")
    if contract.get("schema_version") != ACTIVE_FRONTIER_SCHEMA_VERSION:
        errors.append(f"frontier_contract_schema_mismatch:{surface}")
    if contract.get("status") not in {
        "planned",
        "in_progress",
        "blocked",
        "complete_with_limits",
        "complete_with_commit_pending",
    }:
        errors.append(f"frontier_contract_status_invalid:{surface}:{contract.get('status')}")


def _compare_contract_fields(
    expected: dict[str, Any],
    actual: dict[str, Any],
    errors: list[str],
    surface: str,
) -> None:
    if not isinstance(actual, dict):
        errors.append(f"frontier_contract_not_object:{surface}")
        return
    _validate_contract_shape(actual, errors, surface)
    for field in ACTIVE_FRONTIER_FIELDS:
        if actual.get(field) != expected.get(field):
            errors.append(f"frontier_binding_mismatch:{surface}:{field}")


def _validate_gap_rows(
    rows_value: Any,
    *,
    required_ids: set[str],
    surface: str,
    errors: list[str],
) -> list[dict[str, Any]]:
    if not isinstance(rows_value, list):
        errors.append(f"mission_gap_backlog_{surface}_not_list")
        return []
    rows = [row for row in rows_value if isinstance(row, dict)]
    if len(rows) != len(rows_value):
        errors.append(f"mission_gap_backlog_{surface}_row_not_object")
    ids = [row.get("gap_id") for row in rows]
    if len(ids) != len(set(ids)):
        errors.append(f"mission_gap_backlog_{surface}_duplicate_id")
    observed_ids = {value for value in ids if isinstance(value, str)}
    missing = sorted(required_ids - observed_ids)
    extra = sorted(observed_ids - required_ids)
    if missing:
        errors.append(f"mission_gap_backlog_{surface}_missing_ids:{','.join(missing)}")
    if extra:
        errors.append(f"mission_gap_backlog_{surface}_unexpected_ids:{','.join(extra)}")
    for row in rows:
        gap_id = row.get("gap_id", "<missing>")
        if row.get("status") not in {"open", "partially_closed", "closed", "true_blocked"}:
            errors.append(f"mission_gap_backlog_invalid_status:{gap_id}")
        for field in ("title", "closure_evidence"):
            if not isinstance(row.get(field), str) or not row.get(field):
                errors.append(f"mission_gap_backlog_missing_{field}:{gap_id}")
        if row.get("status") == "closed":
            evidence = row.get("closure_artifacts")
            if not isinstance(evidence, list) or not evidence:
                errors.append(f"mission_gap_backlog_closed_without_artifacts:{gap_id}")
            if not isinstance(row.get("closed_at"), str) or not row.get("closed_at"):
                errors.append(f"mission_gap_backlog_closed_without_date:{gap_id}")
    return rows


def _validate_defect_rows(
    value: Any,
    *,
    errors: list[str],
    required_ids: set[str] | None = None,
    label: str = "mission_defect_backlog",
) -> list[dict[str, Any]]:
    if not isinstance(value, list):
        errors.append("mission_defect_backlog_defects_not_list")
        return []
    rows = [row for row in value if isinstance(row, dict)]
    if len(rows) != len(value):
        errors.append("mission_defect_backlog_defect_not_object")
    required_ids = REQUIRED_MISSION_DEFECT_IDS if required_ids is None else required_ids
    observed_ids = {row.get("defect_id") for row in rows if row.get("defect_id")}
    missing = sorted(required_ids - observed_ids)
    extra = sorted(observed_ids - required_ids)
    if missing:
        errors.append(f"mission_defect_backlog_missing_ids:{','.join(missing)}")
    if extra:
        errors.append(f"mission_defect_backlog_unexpected_ids:{','.join(extra)}")
    for row in rows:
        defect_id = row.get("defect_id", "<missing>")
        if row.get("status") not in {"open", "closed", "pending_commit_authority"}:
            errors.append(f"mission_defect_backlog_invalid_status:{defect_id}")
        for field in ("severity", "problem", "required_closure"):
            if not isinstance(row.get(field), str) or not row[field]:
                errors.append(f"mission_defect_backlog_missing_{field}:{defect_id}")
        if not isinstance(row.get("required_tests"), list) or not row["required_tests"]:
            errors.append(f"mission_defect_backlog_missing_required_tests:{defect_id}")
        dependencies = row.get("dependency_ids")
        if not isinstance(dependencies, list) or any(
            dependency not in required_ids for dependency in dependencies
        ):
            errors.append(f"{label}_invalid_dependencies:{defect_id}")
        if row.get("status") == "closed":
            evidence = row.get("closure_artifacts")
            if not isinstance(evidence, list) or not evidence:
                errors.append(f"mission_defect_backlog_closed_without_artifacts:{defect_id}")
            if not isinstance(row.get("closed_at"), str) or not row["closed_at"]:
                errors.append(f"mission_defect_backlog_closed_without_date:{defect_id}")
        if row.get("status") == "pending_commit_authority" and not row.get("authority_note"):
            errors.append(f"mission_defect_backlog_pending_without_authority_note:{defect_id}")
    return rows


def _validate_repo_relative_file(
    root: Path,
    path_value: Any,
    errors: list[str],
    field: str,
) -> None:
    if not isinstance(path_value, str) or not path_value:
        errors.append(f"frontier_path_invalid:{field}")
        return
    relative = Path(path_value)
    if relative.is_absolute() or ".." in relative.parts:
        errors.append(f"frontier_path_not_repo_relative:{field}:{path_value}")
        return
    resolved_root = root.resolve()
    resolved = (resolved_root / relative).resolve()
    try:
        resolved.relative_to(resolved_root)
    except ValueError:
        errors.append(f"frontier_path_escapes_repo:{field}:{path_value}")
        return
    if not resolved.is_file():
        errors.append(f"frontier_path_missing_file:{field}:{path_value}")
    elif resolved.stat().st_size == 0:
        errors.append(f"frontier_path_empty_file:{field}:{path_value}")


def _validate_repo_relative_file_sha256(
    root: Path,
    path_value: Any,
    expected_sha256: str,
    errors: list[str],
    field: str,
) -> None:
    before = len(errors)
    _validate_repo_relative_file(root, path_value, errors, field)
    if len(errors) != before or not isinstance(path_value, str):
        return
    digest = hashlib.sha256((root / path_value).read_bytes()).hexdigest()
    if digest != expected_sha256:
        errors.append(f"frontier_path_sha256_mismatch:{field}")


def _phase03a_candidate_aggregate(root: Path, errors: list[str]) -> str | None:
    rows: list[str] = []
    for relative in PHASE03A_IMPLEMENTATION_CANDIDATE_PATHS:
        path = root / relative
        if not path.is_file():
            errors.append(f"phase03a_candidate_path_missing:{relative}")
            continue
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        rows.append(f"{digest}  {relative}\n")
    if len(rows) != len(PHASE03A_IMPLEMENTATION_CANDIDATE_PATHS):
        return None
    return hashlib.sha256("".join(sorted(rows)).encode("utf-8")).hexdigest()


def _require_history_record(
    records: Any,
    *,
    identity_field: str,
    identity_value: str,
    expected: dict[str, str],
    errors: list[str],
    label: str,
) -> None:
    if not isinstance(records, list):
        errors.append(f"history_records_not_list:{label}")
        return
    matches = [
        record
        for record in records
        if isinstance(record, dict) and record.get(identity_field) == identity_value
    ]
    if len(matches) != 1:
        errors.append(f"history_record_count_invalid:{label}:{len(matches)}")
        return
    record = matches[0]
    for field, expected_value in expected.items():
        if record.get(field) != expected_value:
            errors.append(f"history_record_mismatch:{label}:{field}")


def validate_audit_replicate_mission_control(root: Path = ROOT) -> dict[str, Any]:
    root = root.resolve()
    lane = root / LANE_RELATIVE
    errors: list[str] = []
    warnings: list[str] = []

    mission_path = lane / "mission_control.md"
    state_path = lane / "state.json"
    milestones_path = lane / "milestones.json"
    gap_backlog_path = root / MISSION_GAP_BACKLOG_RELATIVE
    defect_backlog_path = root / MISSION_DEFECT_BACKLOG_RELATIVE
    milestone18_defect_backlog_path = root / MILESTONE18_DEFECT_BACKLOG_RELATIVE

    mission_text = _read_text(mission_path, errors, root)
    state = load_json(state_path, errors, root)
    milestones_doc = load_json(milestones_path, errors, root)
    gap_backlog = load_json(gap_backlog_path, errors, root)
    defect_backlog = load_json(defect_backlog_path, errors, root)
    milestone18_defect_backlog = load_json(
        milestone18_defect_backlog_path, errors, root
    )

    if "AUDIT_REPLICATE_CONTROLLER_MISSION_CONTROL_ACTIVE" not in mission_text:
        errors.append("mission_control_missing_active_status")
    if "exact replication where evidence and artifacts allow" not in mission_text:
        errors.append("mission_control_missing_exact_vs_reconstruction_contract")
    if "best defensible reconstruction plus true-blocker certificate" not in mission_text:
        errors.append("mission_control_missing_true_blocker_contract")
    if "aipostdoc audit-replicate" not in mission_text:
        errors.append("mission_control_missing_cli_target")
    if "trusted academic workspace" not in mission_text:
        errors.append("mission_control_missing_academic_threat_model")
    if "Tier C actions still require an explicit human decision" not in mission_text:
        errors.append("mission_control_missing_tier_c_boundary")
    if str(MISSION_GAP_BACKLOG_RELATIVE) not in mission_text:
        errors.append("mission_control_missing_gap_backlog_path")
    if str(MISSION_DEFECT_BACKLOG_RELATIVE) not in mission_text:
        errors.append("mission_control_missing_defect_backlog_path")
    if str(MILESTONE18_DEFECT_BACKLOG_RELATIVE) not in mission_text:
        errors.append("mission_control_missing_milestone18_defect_backlog_path")

    if gap_backlog.get("schema_version") != MISSION_GAP_BACKLOG_SCHEMA_VERSION:
        errors.append("mission_gap_backlog_schema_version_mismatch")
    if gap_backlog.get("status") not in {"open", "complete_with_limits", "closed"}:
        errors.append("mission_gap_backlog_status_invalid")
    if gap_backlog.get("governing_milestone_id") != (
        REMAINING_MISSION_GAP_CLOSURE_FRONTIER["milestone_id"]
    ):
        errors.append("mission_gap_backlog_governing_milestone_mismatch")
    controller_gap_rows = _validate_gap_rows(
        gap_backlog.get("controller_gaps"),
        required_ids=REQUIRED_CONTROLLER_GAP_IDS,
        surface="controller_gaps",
        errors=errors,
    )
    aguiar_gap_rows = _validate_gap_rows(
        gap_backlog.get("aguiar_gopinath_scientific_gaps"),
        required_ids=REQUIRED_AGUIAR_SCIENTIFIC_GAP_IDS,
        surface="aguiar_scientific_gaps",
        errors=errors,
    )
    if any(row.get("mission_blocking") is not True for row in controller_gap_rows):
        errors.append("mission_gap_backlog_controller_gap_not_mission_blocking")
    if any(row.get("blocks_controller_milestone_15") is not False for row in aguiar_gap_rows):
        errors.append("mission_gap_backlog_aguiar_scope_boundary_mismatch")

    if defect_backlog.get("schema_version") != MISSION_DEFECT_BACKLOG_SCHEMA_VERSION:
        errors.append("mission_defect_backlog_schema_version_mismatch")
    if defect_backlog.get("status") not in {
        "open",
        "complete_with_commit_pending",
        "closed",
    }:
        errors.append("mission_defect_backlog_status_invalid")
    if defect_backlog.get("governing_milestone_id") != (
        "arc_milestone_17_scientific_contract_and_failure_repair"
    ):
        errors.append("mission_defect_backlog_governing_milestone_mismatch")
    defect_rows = _validate_defect_rows(defect_backlog.get("defects"), errors=errors)
    for row in defect_rows:
        if row.get("status") != "closed":
            continue
        for index, path_value in enumerate(row.get("closure_artifacts", ()), start=1):
            _validate_repo_relative_file(
                root,
                path_value,
                errors,
                f"mission_defect_backlog.{row['defect_id']}.closure_artifacts[{index}]",
            )

    if milestone18_defect_backlog.get("schema_version") != (
        MILESTONE18_DEFECT_BACKLOG_SCHEMA_VERSION
    ):
        errors.append("milestone18_defect_backlog_schema_version_mismatch")
    if milestone18_defect_backlog.get("status") not in {"open", "complete_with_limits", "closed"}:
        errors.append("milestone18_defect_backlog_status_invalid")
    if milestone18_defect_backlog.get("governing_milestone_id") != (
        "arc_milestone_18_evidence_authority_and_capability_closure"
    ):
        errors.append("milestone18_defect_backlog_governing_milestone_mismatch")
    milestone18_defect_rows = _validate_defect_rows(
        milestone18_defect_backlog.get("defects"),
        errors=errors,
        required_ids=REQUIRED_MILESTONE18_DEFECT_IDS,
        label="milestone18_defect_backlog",
    )

    milestones_value = milestones_doc.get("milestones", [])
    milestones = milestones_value if isinstance(milestones_value, list) else []
    if not isinstance(milestones_value, list):
        errors.append("milestones_not_list")
    milestone_items = [item for item in milestones if isinstance(item, dict)]
    milestone_ids = [item.get("milestone_id") for item in milestone_items if item.get("milestone_id")]
    if len(milestone_ids) != len(set(milestone_ids)):
        errors.append("duplicate_milestone_id")

    if state.get("schema_version") != "audit_replicate_controller_state.v1":
        errors.append("state_schema_version_mismatch")
    if milestones_doc.get("schema_version") != "audit_replicate_controller_milestones.v1":
        errors.append("milestones_schema_version_mismatch")
    if state.get("mission_control_path") != str(LANE_RELATIVE / "mission_control.md"):
        errors.append("state_bad_mission_control_path")
    if state.get("milestones_path") != str(LANE_RELATIVE / "milestones.json"):
        errors.append("state_bad_milestones_path")

    active_id = state.get("active_milestone_id")
    if active_id not in set(milestone_ids):
        errors.append(f"active_milestone_not_in_registry:{active_id}")

    next_frontier = state.get("next_frontier", {})
    if not isinstance(next_frontier, dict):
        errors.append("state_next_frontier_not_object")
        next_frontier = {}
    next_frontier_id = next_frontier.get("frontier_id")
    if next_frontier_id not in set(milestone_ids):
        errors.append(f"next_frontier_not_in_registry:{next_frontier_id}")

    expected_defect_summary = {
        "path": str(MISSION_DEFECT_BACKLOG_RELATIVE),
        "status": defect_backlog.get("status"),
        "defect_count": len(defect_rows),
        "closed_count": sum(row.get("status") == "closed" for row in defect_rows),
        "open_count": sum(row.get("status") == "open" for row in defect_rows),
        "pending_commit_authority_count": sum(
            row.get("status") == "pending_commit_authority" for row in defect_rows
        ),
        "governing_milestone_id": defect_backlog.get("governing_milestone_id"),
    }
    if state.get("mission_defect_backlog") != expected_defect_summary:
        errors.append("state_mission_defect_backlog_summary_mismatch")
    if defect_backlog.get("status") == "complete_with_commit_pending":
        if expected_defect_summary["closed_count"] != 9:
            errors.append("mission_defect_backlog_commit_pending_closed_count_invalid")
        if expected_defect_summary["open_count"] != 0:
            errors.append("mission_defect_backlog_commit_pending_has_open_defects")
        if expected_defect_summary["pending_commit_authority_count"] != 1:
            errors.append("mission_defect_backlog_commit_pending_boundary_count_invalid")

    expected_milestone18_defect_summary = {
        "path": str(MILESTONE18_DEFECT_BACKLOG_RELATIVE),
        "status": milestone18_defect_backlog.get("status"),
        "defect_count": len(milestone18_defect_rows),
        "closed_count": sum(
            row.get("status") == "closed" for row in milestone18_defect_rows
        ),
        "open_count": sum(
            row.get("status") != "closed" for row in milestone18_defect_rows
        ),
        "governing_milestone_id": milestone18_defect_backlog.get(
            "governing_milestone_id"
        ),
    }
    if state.get("milestone18_defect_backlog") != expected_milestone18_defect_summary:
        errors.append("state_milestone18_defect_backlog_summary_mismatch")
    active_frontier_state = state.get("active_frontier_contract", {})
    milestone18_items = [
        item
        for item in milestone_items
        if item.get("milestone_id")
        == "arc_milestone_18_evidence_authority_and_capability_closure"
    ]
    milestone18_status = (
        milestone18_items[0].get("status") if len(milestone18_items) == 1 else None
    )
    if active_id == "arc_milestone_18_evidence_authority_and_capability_closure":
        if active_frontier_state.get("status") == "in_progress" and not (
            expected_milestone18_defect_summary["open_count"] > 0
        ):
            errors.append("milestone18_in_progress_without_open_defects")
    if (
        isinstance(milestone18_status, str)
        and milestone18_status.startswith("complete")
        and expected_milestone18_defect_summary["open_count"] > 0
    ):
        errors.append("milestone18_completion_claimed_with_open_defects")

    state_nonclaims_value = state.get("non_claims", [])
    registry_nonclaims_value = milestones_doc.get("non_claims", [])
    state_nonclaims = set(state_nonclaims_value) if isinstance(state_nonclaims_value, list) else set()
    registry_nonclaims = set(registry_nonclaims_value) if isinstance(registry_nonclaims_value, list) else set()
    missing_state_nonclaims = sorted(REQUIRED_NONCLAIMS - state_nonclaims)
    missing_registry_nonclaims = sorted(REQUIRED_NONCLAIMS - registry_nonclaims)
    if missing_state_nonclaims:
        errors.append(f"state_missing_nonclaims:{','.join(missing_state_nonclaims)}")
    if missing_registry_nonclaims:
        errors.append(f"registry_missing_nonclaims:{','.join(missing_registry_nonclaims)}")

    required_milestones = [
        "arc_milestone_00_control_plane_activation",
        "arc_milestone_01_bgs_backtest_specification",
        "arc_milestone_02_cli_contract_and_run_directory",
        "arc_milestone_03_gate_engine",
        "arc_milestone_04_bgs_replay_adapter",
        "arc_milestone_05_fresh_small_paper_pilot",
        "arc_milestone_06_product_readiness_review",
        "arc_milestone_07_second_paper_generalization_pilot",
        "arc_milestone_08_generic_reviewed_evidence_vertical_slice",
        "arc_milestone_09_third_case_generic_intake_pilot",
        "arc_milestone_10_aguiar_gopinath_source_closure_and_runtime_contract",
        "arc_milestone_11_aguiar_gopinath_table5_runtime_authorization",
        "arc_milestone_12_aguiar_gopinath_exact_same_object_bridge_scoping",
        "arc_milestone_13_aguiar_gopinath_theoretical_point_moment_bridge_implementation",
        "arc_milestone_14_aguiar_gopinath_decision_rule_extraction_and_point_moment_comparison",
        "arc_milestone_15_unseen_paper_end_to_end_gap_closure",
        "arc_milestone_16_aguiar_gopinath_remaining_scientific_closure",
        "arc_milestone_17_scientific_contract_and_failure_repair",
        "arc_milestone_18_evidence_authority_and_capability_closure",
        "arc_milestone_19_reviewed_recipe_l3_closure",
    ]
    missing_milestones = [mid for mid in required_milestones if mid not in set(milestone_ids)]
    if missing_milestones:
        errors.append(f"missing_required_milestones:{','.join(missing_milestones)}")

    for item in milestones:
        if not isinstance(item, dict):
            errors.append("milestone_not_object")
            continue
        mid = item.get("milestone_id", "<missing>")
        for field in [
            "title",
            "status",
            "kind",
            "objective",
            "required_evidence",
            "accomplishment_criteria",
            "veto_checks",
            "non_claim_boundary",
        ]:
            if field not in item:
                errors.append(f"milestone_missing_{field}:{mid}")
        for list_field in ["required_evidence", "accomplishment_criteria", "veto_checks"]:
            if not isinstance(item.get(list_field), list) or not item.get(list_field):
                errors.append(f"milestone_empty_{list_field}:{mid}")

    completed = state.get("completed_milestones", [])
    _require_history_record(
        completed,
        identity_field="milestone_id",
        identity_value="arc_milestone_03_gate_engine",
        expected=GATE_ENGINE_COMPLETED_HISTORY,
        errors=errors,
        label="state.completed_gate_engine",
    )
    if state.get("active_phase") in {
        SECOND_PAPER_GENERALIZATION_FRONTIER["phase_id"],
        SECOND_PAPER_PREFLIGHT_EXECUTION_FRONTIER["phase_id"],
        SECOND_PAPER_EXPANSION_AUTHORIZATION_FRONTIER["phase_id"],
        SECOND_PAPER_EXPANSION_EXECUTION_FRONTIER["phase_id"],
        SECOND_PAPER_REPORT_PACKAGE_FRONTIER["phase_id"],
        PRODUCT_READINESS_REVIEW_FRONTIER["phase_id"],
        GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_FRONTIER["phase_id"],
        THIRD_CASE_GENERIC_INTAKE_FRONTIER["phase_id"],
        AGUIAR_GOPINATH_SOURCE_CLOSURE_FRONTIER["phase_id"],
        AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_FRONTIER["phase_id"],
        AGUIAR_GOPINATH_RUNTIME_EXECUTION_FRONTIER["phase_id"],
        AGUIAR_GOPINATH_RUNTIME_REPAIR_AUTHORIZATION_FRONTIER["phase_id"],
        AGUIAR_GOPINATH_EXACT_SAME_OBJECT_BRIDGE_SCOPING_FRONTIER["phase_id"],
        AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_AUTHORIZATION_FRONTIER["phase_id"],
        AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_FRONTIER["phase_id"],
        AGUIAR_GOPINATH_DECISION_RULE_EXTRACTION_PLANNING_FRONTIER["phase_id"],
        AGUIAR_GOPINATH_DECISION_RULE_COMPLETE_FRONTIER["phase_id"],
        REMAINING_MISSION_GAP_CLOSURE_FRONTIER["phase_id"],
    }:
        _require_history_record(
            completed,
            identity_field="milestone_id",
            identity_value=HANSEN_PILOT_COMPLETED_HISTORY["milestone_id"],
            expected=HANSEN_PILOT_COMPLETED_HISTORY,
            errors=errors,
            label="state.completed_hansen_pilot",
        )
    legacy_v39_phases = {
        PHASE02_AUTHORIZATION_FRONTIER["phase_id"],
        PHASE02_EXECUTION_FRONTIER["phase_id"],
        PHASE02_MATERIAL_REVIEW_BLOCKER_FRONTIER["phase_id"],
        PHASE02_PACKET_ONLY_R6_FRONTIER["phase_id"],
        PHASE03A_AUTHORIZATION_FRONTIER["phase_id"],
        PHASE03A_LOCK_UNIFICATION_FRONTIER["phase_id"],
        PHASE03A_QUARANTINE_FRONTIER["phase_id"],
        PHASE03B_AUTHORIZATION_FRONTIER["phase_id"],
    }
    if state.get("active_phase") in legacy_v39_phases:
        for artifact_class, expected, label in (
            (
                "audit_replicate_v38_local_scheduler_loop",
                V38_SCHEDULER_HISTORY,
                "state.v38_scheduler",
            ),
            (
                "audit_replicate_v39_phase0_1_evidence_bound_repair",
                V39_PHASE0_1_HISTORY,
                "state.v39_phase0_1",
            ),
            (
                "audit_replicate_v39_phase02_material_review_blocker",
                V39_PHASE02_BLOCKER_HISTORY,
                "state.v39_phase02_blocker",
            ),
            (
                "audit_replicate_v39_phase02_target_neutral_run",
                V39_PHASE02_ACCEPTED_HISTORY,
                "state.v39_phase02_accepted",
            ),
            (
                "audit_replicate_v39_phase03a_design_review",
                V39_PHASE03A_DESIGN_HISTORY,
                "state.v39_phase03a_design",
            ),
        ):
            _require_history_record(
                state.get("recent_artifacts", []),
                identity_field="artifact_class",
                identity_value=artifact_class,
                expected=expected,
                errors=errors,
                label=label,
            )
    if state.get("active_phase") == PHASE03A_QUARANTINE_FRONTIER["phase_id"]:
        _require_history_record(
            state.get("recent_artifacts", []),
            identity_field="artifact_class",
            identity_value="audit_replicate_v39_phase03a_lock_unification",
            expected=PHASE03A_LOCK_UNIFICATION_ACCEPTANCE,
            errors=errors,
            label="state.v39_phase03a_lock_unification",
        )
    if state.get("active_phase") in {
        PHASE03B_AUTHORIZATION_FRONTIER["phase_id"],
    }:
        _require_history_record(
            state.get("recent_artifacts", []),
            identity_field="artifact_class",
            identity_value=PHASE03A_LOCK_UNIFICATION_ACCEPTANCE["artifact_class"],
            expected=PHASE03A_LOCK_UNIFICATION_ACCEPTANCE,
            errors=errors,
            label="state.v39_phase03a_lock_unification",
        )
        _require_history_record(
            state.get("recent_artifacts", []),
            identity_field="artifact_class",
            identity_value=PHASE03A_IMPLEMENTATION_ACCEPTANCE["artifact_class"],
            expected=PHASE03A_IMPLEMENTATION_ACCEPTANCE,
            errors=errors,
            label="state.v39_phase03a_implementation",
        )
        _require_history_record(
            state.get("recent_artifacts", []),
            identity_field="artifact_class",
            identity_value=PHASE03B_DESIGN_HISTORY["artifact_class"],
            expected=PHASE03B_DESIGN_HISTORY,
            errors=errors,
            label="state.v39_phase03b_design",
        )
    if state.get("active_phase") in {
        SECOND_PAPER_GENERALIZATION_FRONTIER["phase_id"],
        SECOND_PAPER_PREFLIGHT_EXECUTION_FRONTIER["phase_id"],
        SECOND_PAPER_EXPANSION_AUTHORIZATION_FRONTIER["phase_id"],
        SECOND_PAPER_EXPANSION_EXECUTION_FRONTIER["phase_id"],
        SECOND_PAPER_REPORT_PACKAGE_FRONTIER["phase_id"],
        PRODUCT_READINESS_REVIEW_FRONTIER["phase_id"],
    }:
        _require_history_record(
            state.get("recent_artifacts", []),
            identity_field="artifact_class",
            identity_value=BORN_PFEIFER_TABLE4_STAGE0_HISTORY["artifact_class"],
            expected=BORN_PFEIFER_TABLE4_STAGE0_HISTORY,
            errors=errors,
            label="state.born_pfeifer_table4_stage0",
        )
        _require_history_record(
            state.get("recent_artifacts", []),
            identity_field="artifact_class",
            identity_value=BORN_PFEIFER_TABLE4_PARTIAL_PREFLIGHT_HISTORY[
                "artifact_class"
            ],
            expected=BORN_PFEIFER_TABLE4_PARTIAL_PREFLIGHT_HISTORY,
            errors=errors,
            label="state.born_pfeifer_table4_partial_preflight",
        )
        _require_history_record(
            state.get("recent_artifacts", []),
            identity_field="artifact_class",
            identity_value=BORN_PFEIFER_TABLE4_DISPATCH_PROBE_HISTORY[
                "artifact_class"
            ],
            expected=BORN_PFEIFER_TABLE4_DISPATCH_PROBE_HISTORY,
            errors=errors,
            label="state.born_pfeifer_table4_dispatch_probe",
        )

    mission_contract = _parse_active_frontier_contract(mission_path, errors, root)
    _validate_contract_shape(mission_contract, errors, "mission")
    state_contract = state.get("active_frontier_contract", {})
    _compare_contract_fields(mission_contract, state_contract, errors, "state.active_frontier_contract")

    top_level_contract = {
        "schema_version": mission_contract.get("schema_version"),
        "milestone_id": state.get("active_milestone_id"),
        "phase_id": state.get("active_phase"),
        "status": state_contract.get("status") if isinstance(state_contract, dict) else None,
        "plan_file": state.get("active_plan_file"),
        "next_action_class": state_contract.get("next_action_class") if isinstance(state_contract, dict) else None,
    }
    _compare_contract_fields(mission_contract, top_level_contract, errors, "state.top_level")

    next_frontier_contract = {
        "schema_version": mission_contract.get("schema_version"),
        "milestone_id": next_frontier.get("frontier_id"),
        "phase_id": next_frontier.get("phase_id"),
        "status": next_frontier.get("status"),
        "plan_file": next_frontier.get("plan_file"),
        "next_action_class": next_frontier.get("next_action_class"),
    }
    _compare_contract_fields(mission_contract, next_frontier_contract, errors, "state.next_frontier")

    gate_engine_items = [
        item
        for item in milestone_items
        if item.get("milestone_id") == "arc_milestone_03_gate_engine"
    ]
    if len(gate_engine_items) != 1:
        errors.append(f"gate_engine_registry_count_invalid:{len(gate_engine_items)}")
    else:
        for field, expected_value in GATE_ENGINE_REGISTRY_HISTORY.items():
            if gate_engine_items[0].get(field) != expected_value:
                errors.append(f"history_record_mismatch:milestone.gate_engine:{field}")

    active_items = [item for item in milestone_items if item.get("milestone_id") == mission_contract.get("milestone_id")]
    if len(active_items) != 1:
        errors.append(f"active_frontier_milestone_count_invalid:{len(active_items)}")
        active_repair: dict[str, Any] = {}
    else:
        active_repair_value = active_items[0].get("active_repair", {})
        active_repair = active_repair_value if isinstance(active_repair_value, dict) else {}
        if not isinstance(active_repair_value, dict):
            errors.append("milestone_active_repair_not_object")
    _compare_contract_fields(mission_contract, active_repair, errors, "milestone.active_repair")

    _validate_repo_relative_file(root, mission_contract.get("plan_file"), errors, "active_frontier.plan_file")
    repair_evidence = active_repair.get("required_evidence", [])
    if not isinstance(repair_evidence, list) or not repair_evidence:
        errors.append("milestone_active_repair_required_evidence_missing")
    else:
        for index, path_value in enumerate(repair_evidence, start=1):
            _validate_repo_relative_file(root, path_value, errors, f"active_repair.required_evidence[{index}]")

    if mission_contract.get("phase_id") == REMAINING_MISSION_GAP_CLOSURE_FRONTIER["phase_id"]:
        for field in ("milestone_id", "status", "next_action_class", "plan_file"):
            if mission_contract.get(field) != REMAINING_MISSION_GAP_CLOSURE_FRONTIER[field]:
                errors.append(f"remaining_mission_gap_closure_frontier_mismatch:{field}")
        if state.get("blocked_reason") is not None:
            errors.append("remaining_mission_gap_closure_has_blocked_reason")
        state_backlog = state.get("mission_gap_backlog", {})
        expected_state_backlog = {
            "path": str(MISSION_GAP_BACKLOG_RELATIVE),
            "status": gap_backlog.get("status"),
            "controller_gap_count": len(controller_gap_rows),
            "controller_mission_blocking_count": sum(
                row.get("mission_blocking") is True for row in controller_gap_rows
            ),
            "controller_closed_count": sum(
                row.get("status") == "closed" for row in controller_gap_rows
            ),
            "controller_open_or_partial_count": sum(
                row.get("status") != "closed" for row in controller_gap_rows
            ),
            "aguiar_gopinath_scientific_gap_count": len(aguiar_gap_rows),
            "controller_milestone_id": gap_backlog.get("governing_milestone_id"),
            "scientific_followup_milestone_id": gap_backlog.get(
                "scientific_followup_milestone_id"
            ),
        }
        if state_backlog != expected_state_backlog:
            errors.append("state_mission_gap_backlog_summary_mismatch")
        if mission_contract.get("status") == "complete_with_limits" and any(
            row.get("status") != "closed" for row in controller_gap_rows
        ):
            errors.append("mission_gap_closure_claimed_with_open_controller_gaps")
    elif mission_contract.get("phase_id") == PHASE02_AUTHORIZATION_FRONTIER["phase_id"]:
        for field in ("status", "next_action_class"):
            if mission_contract.get(field) != PHASE02_AUTHORIZATION_FRONTIER[field]:
                errors.append(f"phase02_authorization_frontier_mismatch:{field}")
        if state.get("blocked_reason") != PHASE02_AUTHORIZATION_FRONTIER["blocked_reason"]:
            errors.append("phase02_authorization_blocked_reason_mismatch")
    elif mission_contract.get("phase_id") == PHASE02_EXECUTION_FRONTIER["phase_id"]:
        for field in ("status", "next_action_class"):
            if mission_contract.get(field) != PHASE02_EXECUTION_FRONTIER[field]:
                errors.append(f"phase02_execution_frontier_mismatch:{field}")
        if state.get("blocked_reason") is not None:
            errors.append("phase02_execution_frontier_has_blocked_reason")
    elif mission_contract.get("phase_id") == PHASE02_MATERIAL_REVIEW_BLOCKER_FRONTIER["phase_id"]:
        for field in ("status", "next_action_class"):
            if mission_contract.get(field) != PHASE02_MATERIAL_REVIEW_BLOCKER_FRONTIER[field]:
                errors.append(f"phase02_material_review_blocker_frontier_mismatch:{field}")
        if state.get("blocked_reason") != PHASE02_MATERIAL_REVIEW_BLOCKER_FRONTIER["blocked_reason"]:
            errors.append("phase02_material_review_blocked_reason_mismatch")
    elif mission_contract.get("phase_id") == PHASE02_PACKET_ONLY_R6_FRONTIER["phase_id"]:
        for field in ("status", "next_action_class"):
            if mission_contract.get(field) != PHASE02_PACKET_ONLY_R6_FRONTIER[field]:
                errors.append(f"phase02_packet_only_r6_frontier_mismatch:{field}")
        if state.get("blocked_reason") is not None:
            errors.append("phase02_packet_only_r6_has_blocked_reason")
        if state.get("phase02_review_exception") != PHASE02_PACKET_ONLY_R6_EXCEPTION:
            errors.append("phase02_packet_only_r6_exception_mismatch")
        _validate_repo_relative_file(
            root,
            PHASE02_PACKET_ONLY_R6_EXCEPTION["supplement"],
            errors,
            "phase02_packet_only_r6.supplement",
        )
    elif mission_contract.get("phase_id") == PHASE03A_AUTHORIZATION_FRONTIER["phase_id"]:
        for field in ("status", "next_action_class"):
            if mission_contract.get(field) != PHASE03A_AUTHORIZATION_FRONTIER[field]:
                errors.append(f"phase03a_authorization_frontier_mismatch:{field}")
        if state.get("blocked_reason") != PHASE03A_AUTHORIZATION_FRONTIER["blocked_reason"]:
            errors.append("phase03a_authorization_blocked_reason_mismatch")
        if state.get("phase02_review_exception") != PHASE02_PACKET_ONLY_R6_EXCEPTION:
            errors.append("phase03a_frontier_phase02_r6_history_mismatch")
        if state.get("phase03a_authorization") != PHASE03A_AUTHORIZATION_STATE:
            errors.append("phase03a_authorization_state_mismatch")
        if repair_evidence != PHASE03A_REQUIRED_EVIDENCE:
            errors.append("phase03a_authorization_required_evidence_mismatch")
        _validate_repo_relative_file_sha256(
            root,
            V39_PHASE03A_DESIGN_HISTORY["plan_file"],
            V39_PHASE03A_DESIGN_HISTORY["plan_sha256"],
            errors,
            "phase03a.accepted_plan",
        )
        _validate_repo_relative_file_sha256(
            root,
            V39_PHASE03A_DESIGN_HISTORY["review_record"],
            V39_PHASE03A_DESIGN_HISTORY["review_sha256"],
            errors,
            "phase03a.accepted_review",
        )
        for path_value in (
            PHASE02_PACKET_ONLY_R6_EXCEPTION["supplement"],
            PHASE02_PACKET_ONLY_R6_EXCEPTION["review_record"],
        ):
            _validate_repo_relative_file(root, path_value, errors, "phase03a.phase02_r6_evidence")
    elif mission_contract.get("phase_id") == PHASE03A_LOCK_UNIFICATION_FRONTIER["phase_id"]:
        for field in ("status", "next_action_class"):
            if mission_contract.get(field) != PHASE03A_LOCK_UNIFICATION_FRONTIER[field]:
                errors.append(f"phase03a_lock_unification_frontier_mismatch:{field}")
        if state.get("blocked_reason") is not None:
            errors.append("phase03a_lock_unification_has_blocked_reason")
        if state.get("phase02_review_exception") != PHASE02_PACKET_ONLY_R6_EXCEPTION:
            errors.append("phase03a_lock_unification_phase02_r6_history_mismatch")
        if state.get("phase03a_authorization") != PHASE03A_EXECUTION_AUTHORIZATION:
            errors.append("phase03a_execution_authorization_mismatch")
        if repair_evidence != PHASE03A_LOCK_UNIFICATION_REQUIRED_EVIDENCE:
            errors.append("phase03a_lock_unification_required_evidence_mismatch")
        _validate_repo_relative_file_sha256(
            root,
            V39_PHASE03A_DESIGN_HISTORY["plan_file"],
            V39_PHASE03A_DESIGN_HISTORY["plan_sha256"],
            errors,
            "phase03a.accepted_plan",
        )
        _validate_repo_relative_file_sha256(
            root,
            V39_PHASE03A_DESIGN_HISTORY["review_record"],
            V39_PHASE03A_DESIGN_HISTORY["review_sha256"],
            errors,
            "phase03a.accepted_review",
        )
        _validate_repo_relative_file_sha256(
            root,
            PHASE03A_BOUND_WRITER_INVENTORY["path"],
            PHASE03A_BOUND_WRITER_INVENTORY["sha256"],
            errors,
            "phase03a.bound_writer_inventory",
        )
        for forbidden_path in (
            "src/dynaremcp/audit_replicate_quarantine.py",
            "tests/test_audit_replicate_quarantine.py",
        ):
            if (root / forbidden_path).exists() or (root / forbidden_path).is_symlink():
                errors.append(f"phase03a_lock_unification_forbidden_surface_present:{forbidden_path}")
        fixture_root = root / "tests/fixtures/audit_replicate_phase03a"
        if fixture_root.exists() or fixture_root.is_symlink():
            errors.append("phase03a_lock_unification_forbidden_fixture_root_present")
    elif mission_contract.get("phase_id") == PHASE03A_QUARANTINE_FRONTIER["phase_id"]:
        for field in ("status", "next_action_class"):
            if mission_contract.get(field) != PHASE03A_QUARANTINE_FRONTIER[field]:
                errors.append(f"phase03a_quarantine_frontier_mismatch:{field}")
        if state.get("blocked_reason") is not None:
            errors.append("phase03a_quarantine_has_blocked_reason")
        if state.get("phase02_review_exception") != PHASE02_PACKET_ONLY_R6_EXCEPTION:
            errors.append("phase03a_quarantine_phase02_r6_history_mismatch")
        if state.get("phase03a_authorization") != PHASE03A_QUARANTINE_EXECUTION_AUTHORIZATION:
            errors.append("phase03a_quarantine_execution_authorization_mismatch")
        if repair_evidence != PHASE03A_QUARANTINE_REQUIRED_EVIDENCE:
            errors.append("phase03a_quarantine_required_evidence_mismatch")
        for path_value, expected_sha256, label in (
            (
                V39_PHASE03A_DESIGN_HISTORY["plan_file"],
                V39_PHASE03A_DESIGN_HISTORY["plan_sha256"],
                "phase03a.accepted_plan",
            ),
            (
                V39_PHASE03A_DESIGN_HISTORY["review_record"],
                V39_PHASE03A_DESIGN_HISTORY["review_sha256"],
                "phase03a.accepted_review",
            ),
            (
                PHASE03A_BOUND_WRITER_INVENTORY["path"],
                PHASE03A_BOUND_WRITER_INVENTORY["sha256"],
                "phase03a.bound_writer_inventory",
            ),
            (
                PHASE03A_LOCK_UNIFICATION_ACCEPTANCE["review_bundle"],
                PHASE03A_LOCK_UNIFICATION_ACCEPTANCE["review_bundle_sha256"],
                "phase03a.lock_unification_review_bundle",
            ),
            (
                PHASE03A_LOCK_UNIFICATION_ACCEPTANCE["review_record"],
                PHASE03A_LOCK_UNIFICATION_ACCEPTANCE["review_record_sha256"],
                "phase03a.lock_unification_review_record",
            ),
        ):
            _validate_repo_relative_file_sha256(
                root,
                path_value,
                expected_sha256,
                errors,
                label,
            )
    elif mission_contract.get("phase_id") == PHASE03B_AUTHORIZATION_FRONTIER["phase_id"]:
        for field in ("status", "next_action_class"):
            if mission_contract.get(field) != PHASE03B_AUTHORIZATION_FRONTIER[field]:
                errors.append(f"phase03b_authorization_frontier_mismatch:{field}")
        if state.get("blocked_reason") != PHASE03B_AUTHORIZATION_FRONTIER["blocked_reason"]:
            errors.append("phase03b_authorization_blocked_reason_mismatch")
        if state.get("phase02_review_exception") != PHASE02_PACKET_ONLY_R6_EXCEPTION:
            errors.append("phase03b_authorization_phase02_r6_history_mismatch")
        if state.get("phase03a_authorization") != PHASE03A_QUARANTINE_EXECUTION_AUTHORIZATION:
            errors.append("phase03b_authorization_phase03a_authority_mismatch")
        if state.get("phase03b_authorization") != PHASE03B_AUTHORIZATION_STATE:
            errors.append("phase03b_authorization_state_mismatch")
        if repair_evidence != PHASE03B_AUTHORIZATION_REQUIRED_EVIDENCE:
            errors.append("phase03b_authorization_required_evidence_mismatch")
        implementation_aggregate = _phase03a_candidate_aggregate(root, errors)
        if implementation_aggregate != PHASE03A_IMPLEMENTATION_ACCEPTANCE[
            "candidate_binding"
        ]:
            errors.append("phase03a_implementation_candidate_binding_mismatch")
        for path_value, expected_sha256, label in (
            (
                V39_PHASE03A_DESIGN_HISTORY["plan_file"],
                V39_PHASE03A_DESIGN_HISTORY["plan_sha256"],
                "phase03b.phase03a_accepted_plan",
            ),
            (
                PHASE03B_DESIGN_HISTORY["plan_file"],
                PHASE03B_DESIGN_HISTORY["plan_sha256"],
                "phase03b.accepted_plan",
            ),
            (
                PHASE03B_DESIGN_HISTORY["review_bundle"],
                PHASE03B_DESIGN_HISTORY["review_bundle_sha256"],
                "phase03b.accepted_review_bundle",
            ),
            (
                PHASE03B_DESIGN_HISTORY["review_record"],
                PHASE03B_DESIGN_HISTORY["review_record_sha256"],
                "phase03b.accepted_review_record",
            ),
            (
                PHASE03A_IMPLEMENTATION_ACCEPTANCE["review_bundle"],
                PHASE03A_IMPLEMENTATION_ACCEPTANCE["review_bundle_sha256"],
                "phase03b.phase03a_implementation_review_bundle",
            ),
            (
                PHASE03A_IMPLEMENTATION_ACCEPTANCE["review_record"],
                PHASE03A_IMPLEMENTATION_ACCEPTANCE["review_record_sha256"],
                "phase03b.phase03a_implementation_review_record",
            ),
        ):
            _validate_repo_relative_file_sha256(
                root,
                path_value,
                expected_sha256,
                errors,
                label,
            )
        for path_value in (
            PHASE03A_IMPLEMENTATION_ACCEPTANCE["result_note"],
            PHASE03A_IMPLEMENTATION_ACCEPTANCE["reset_memo"],
        ):
            _validate_repo_relative_file(
                root,
                path_value,
                errors,
                "phase03b.phase03a_acceptance_evidence",
            )
    elif mission_contract.get("phase_id") == GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_FRONTIER[
        "phase_id"
    ]:
        for field in (
            "milestone_id",
            "status",
            "next_action_class",
            "plan_file",
        ):
            if (
                mission_contract.get(field)
                != GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_FRONTIER[field]
            ):
                errors.append(f"generic_vertical_slice_frontier_mismatch:{field}")
        if state.get("blocked_reason") is not None:
            errors.append("generic_vertical_slice_frontier_has_blocked_reason")
        if repair_evidence != GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_REQUIRED_EVIDENCE:
            errors.append("generic_vertical_slice_required_evidence_mismatch")
        if state.get("academic_research_profile") != ACADEMIC_RESEARCH_PROFILE:
            errors.append("generic_vertical_slice_academic_profile_mismatch")
        if state.get("phase03b_authorization") != PHASE03B_DEFERRED_STATE:
            errors.append("generic_vertical_slice_phase03b_deferred_state_mismatch")
        for key in (
            "born_pfeifer_table4_runtime_authorization",
            "born_pfeifer_table4_dispatch_probe_authorization",
            "born_pfeifer_table4_fresh_preflight_authorization",
            "born_pfeifer_table4_expansion_authorization",
        ):
            if state.get(key, {}).get("execution_authorized") is not False:
                errors.append(f"generic_vertical_slice_execution_reactivated:{key}")
        _require_history_record(
            completed,
            identity_field="milestone_id",
            identity_value=HANSEN_PILOT_COMPLETED_HISTORY["milestone_id"],
            expected=HANSEN_PILOT_COMPLETED_HISTORY,
            errors=errors,
            label="state.completed_hansen_pilot",
        )
        _require_history_record(
            completed,
            identity_field="milestone_id",
            identity_value=BORN_PFEIFER_PILOT_COMPLETED_HISTORY["milestone_id"],
            expected=BORN_PFEIFER_PILOT_COMPLETED_HISTORY,
            errors=errors,
            label="state.completed_born_pfeifer_pilot",
        )
        _require_history_record(
            completed,
            identity_field="milestone_id",
            identity_value=PRODUCT_READINESS_REVIEW_COMPLETED_HISTORY["milestone_id"],
            expected=PRODUCT_READINESS_REVIEW_COMPLETED_HISTORY,
            errors=errors,
            label="state.completed_product_readiness_review",
        )
        readiness_state = state.get("product_readiness_review", {})
        if not isinstance(readiness_state, dict):
            errors.append("generic_vertical_slice_readiness_state_not_object")
        else:
            expected_readiness_state = {
                "status": "complete_with_limits_not_product_ready",
                "verdict": (
                    "NOT_PRODUCT_READY_SCIENTIFIC_WORKFLOW_PROVEN_BUT_"
                    "GENERIC_END_TO_END_AUTOMATION_UNVALIDATED"
                ),
                "result_note": PRODUCT_READINESS_REVIEW_RESULT,
                "result_sha256": PRODUCT_READINESS_REVIEW_RESULT_SHA256,
                "product_promotion_authorized": False,
                "new_model_execution_authorized": False,
            }
            if readiness_state != expected_readiness_state:
                errors.append("generic_vertical_slice_readiness_state_mismatch")
        package_validation = load_json(
            root / BORN_PFEIFER_R5_PACKAGE_VALIDATION, errors, root
        )
        if package_validation.get("accepted") is not True:
            errors.append("generic_vertical_slice_born_pfeifer_package_not_accepted")
        if package_validation.get("model_execution_performed") is not False:
            errors.append("generic_vertical_slice_package_model_execution_mismatch")
        if package_validation.get("independent_material_review_status") != (
            "agree_after_focused_repair"
        ):
            errors.append("generic_vertical_slice_package_review_status_mismatch")
        for path_value, expected_sha256, label in (
            (
                BORN_PFEIFER_R5_PACKAGE_MANIFEST,
                BORN_PFEIFER_R5_PACKAGE_MANIFEST_SHA256,
                "generic_vertical_slice.born_pfeifer_package_manifest",
            ),
            (
                BORN_PFEIFER_R5_PACKAGE_VALIDATION,
                BORN_PFEIFER_R5_PACKAGE_VALIDATION_SHA256,
                "generic_vertical_slice.born_pfeifer_package_validation",
            ),
            (
                BORN_PFEIFER_R5_REPORT_PDF,
                BORN_PFEIFER_R5_REPORT_PDF_SHA256,
                "generic_vertical_slice.born_pfeifer_report_pdf",
            ),
            (
                BORN_PFEIFER_R5_REVIEW,
                BORN_PFEIFER_R5_REVIEW_SHA256,
                "generic_vertical_slice.born_pfeifer_review",
            ),
            (
                BORN_PFEIFER_R5_RESULT,
                BORN_PFEIFER_R5_RESULT_SHA256,
                "generic_vertical_slice.born_pfeifer_r5_result",
            ),
            (
                BORN_PFEIFER_PILOT_CLOSE,
                BORN_PFEIFER_PILOT_CLOSE_SHA256,
                "generic_vertical_slice.born_pfeifer_close",
            ),
            (
                PRODUCT_READINESS_REVIEW_RESULT,
                PRODUCT_READINESS_REVIEW_RESULT_SHA256,
                "generic_vertical_slice.product_readiness_result",
            ),
            (
                GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_FRONTIER["plan_file"],
                GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_PLAN_SHA256,
                "generic_vertical_slice.plan",
            ),
        ):
            _validate_repo_relative_file_sha256(
                root, path_value, expected_sha256, errors, label
            )
    elif mission_contract.get("phase_id") == AGUIAR_GOPINATH_SOURCE_CLOSURE_FRONTIER[
        "phase_id"
    ]:
        for field in (
            "milestone_id",
            "status",
            "next_action_class",
            "plan_file",
        ):
            if mission_contract.get(field) != AGUIAR_GOPINATH_SOURCE_CLOSURE_FRONTIER[
                field
            ]:
                errors.append(f"aguiar_gopinath_source_closure_frontier_mismatch:{field}")
        if state.get("blocked_reason") is not None:
            errors.append("aguiar_gopinath_source_closure_has_blocked_reason")
        if repair_evidence != AGUIAR_GOPINATH_SOURCE_CLOSURE_REQUIRED_EVIDENCE:
            errors.append("aguiar_gopinath_source_closure_required_evidence_mismatch")
        if state.get("academic_research_profile") != ACADEMIC_RESEARCH_PROFILE:
            errors.append("aguiar_gopinath_source_closure_academic_profile_mismatch")
        if state.get("phase03b_authorization") != PHASE03B_DEFERRED_STATE:
            errors.append("aguiar_gopinath_source_closure_phase03b_deferred_state_mismatch")
        for key in (
            "born_pfeifer_table4_runtime_authorization",
            "born_pfeifer_table4_dispatch_probe_authorization",
            "born_pfeifer_table4_fresh_preflight_authorization",
            "born_pfeifer_table4_expansion_authorization",
        ):
            if state.get(key, {}).get("execution_authorized") is not False:
                errors.append(f"aguiar_gopinath_source_closure_execution_reactivated:{key}")
        intake_state = state.get("third_case_generic_intake", {})
        expected_intake_state = {
            "status": "complete_with_limits",
            "verdict": (
                "THIRD_CASE_AGUIAR_GOPINATH_INTAKE_ACCEPTED_"
                "COMPLETED_PACKAGE_CORRECTLY_BLOCKED"
            ),
            "result_note": THIRD_CASE_GENERIC_INTAKE_RESULT,
            "result_sha256": THIRD_CASE_GENERIC_INTAKE_RESULT_SHA256,
            "selected_paper_id": "aguiar_gopinath_2007",
            "real_role_count": 3,
            "missing_downstream_role_count": 4,
            "adapter_receipt_count": 1,
            "reviewed_package_transition_count": 0,
            "reviewed_package_close_emitted": False,
            "model_execution_performed": False,
            "new_model_execution_authorized": False,
            "product_promotion_authorized": False,
        }
        if intake_state != expected_intake_state:
            errors.append("aguiar_gopinath_source_closure_intake_state_mismatch")
        _require_history_record(
            completed,
            identity_field="milestone_id",
            identity_value=THIRD_CASE_GENERIC_INTAKE_COMPLETED_HISTORY[
                "milestone_id"
            ],
            expected=THIRD_CASE_GENERIC_INTAKE_COMPLETED_HISTORY,
            errors=errors,
            label="state.completed_third_case_generic_intake",
        )
        for path_value, expected_sha256, label in (
            (
                THIRD_CASE_GENERIC_INTAKE_FRONTIER["plan_file"],
                THIRD_CASE_GENERIC_INTAKE_PLAN_SHA256,
                "aguiar_gopinath_source_closure.milestone09_plan",
            ),
            (
                THIRD_CASE_GENERIC_INTAKE_RESULT,
                THIRD_CASE_GENERIC_INTAKE_RESULT_SHA256,
                "aguiar_gopinath_source_closure.milestone09_result",
            ),
            (
                AGUIAR_GOPINATH_CORPUS_README,
                AGUIAR_GOPINATH_CORPUS_README_SHA256,
                "aguiar_gopinath_source_closure.corpus_readme",
            ),
            (
                AGUIAR_GOPINATH_SOURCE_CLOSURE_FRONTIER["plan_file"],
                AGUIAR_GOPINATH_SOURCE_CLOSURE_PLAN_SHA256,
                "aguiar_gopinath_source_closure.plan",
            ),
        ):
            _validate_repo_relative_file_sha256(
                root, path_value, expected_sha256, errors, label
            )
    elif mission_contract.get("phase_id") == AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_FRONTIER[
        "phase_id"
    ]:
        for field in (
            "milestone_id",
            "status",
            "next_action_class",
            "plan_file",
        ):
            if mission_contract.get(field) != AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_FRONTIER[
                field
            ]:
                errors.append(f"aguiar_gopinath_runtime_authorization_frontier_mismatch:{field}")
        if state.get("blocked_reason") != AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_FRONTIER[
            "blocked_reason"
        ]:
            errors.append("aguiar_gopinath_runtime_authorization_blocked_reason_mismatch")
        if repair_evidence != AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_REQUIRED_EVIDENCE:
            errors.append("aguiar_gopinath_runtime_authorization_required_evidence_mismatch")
        if state.get("academic_research_profile") != ACADEMIC_RESEARCH_PROFILE:
            errors.append("aguiar_gopinath_runtime_authorization_academic_profile_mismatch")
        if state.get("phase03b_authorization") != PHASE03B_DEFERRED_STATE:
            errors.append("aguiar_gopinath_runtime_authorization_phase03b_deferred_state_mismatch")
        if state.get("aguiar_gopinath_source_closure") != AGUIAR_GOPINATH_SOURCE_CLOSURE_STATE:
            errors.append("aguiar_gopinath_source_closure_state_mismatch")
        if state.get("aguiar_gopinath_table5_runtime_authorization") != (
            AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_REQUIRED_STATE
        ):
            errors.append("aguiar_gopinath_runtime_authorization_state_mismatch")
        for key in (
            "born_pfeifer_table4_runtime_authorization",
            "born_pfeifer_table4_dispatch_probe_authorization",
            "born_pfeifer_table4_fresh_preflight_authorization",
            "born_pfeifer_table4_expansion_authorization",
        ):
            if state.get(key, {}).get("execution_authorized") is not False:
                errors.append(f"aguiar_gopinath_runtime_authorization_prior_execution_reactivated:{key}")
        if (root / AGUIAR_GOPINATH_RUNTIME_HARNESS).exists():
            errors.append("aguiar_gopinath_runtime_harness_exists_before_authority")
        if (root / AGUIAR_GOPINATH_RUNTIME_OUTPUT).exists():
            errors.append("aguiar_gopinath_runtime_output_exists_before_authority")
        _require_history_record(
            completed,
            identity_field="milestone_id",
            identity_value=AGUIAR_GOPINATH_SOURCE_CLOSURE_COMPLETED_HISTORY[
                "milestone_id"
            ],
            expected=AGUIAR_GOPINATH_SOURCE_CLOSURE_COMPLETED_HISTORY,
            errors=errors,
            label="state.completed_aguiar_gopinath_source_closure",
        )
        for path_value, expected_sha256, label in (
            (
                AGUIAR_GOPINATH_SOURCE_CLOSURE_FRONTIER["plan_file"],
                AGUIAR_GOPINATH_SOURCE_CLOSURE_PLAN_SHA256,
                "aguiar_gopinath_runtime_authorization.plan",
            ),
            (
                AGUIAR_GOPINATH_RUNTIME_CONTRACT,
                AGUIAR_GOPINATH_RUNTIME_CONTRACT_SHA256,
                "aguiar_gopinath_runtime_authorization.contract",
            ),
            (
                AGUIAR_GOPINATH_SOURCE_CLOSURE_RESULT,
                AGUIAR_GOPINATH_SOURCE_CLOSURE_RESULT_SHA256,
                "aguiar_gopinath_runtime_authorization.result",
            ),
        ):
            _validate_repo_relative_file_sha256(
                root, path_value, expected_sha256, errors, label
            )
    elif mission_contract.get("phase_id") == AGUIAR_GOPINATH_RUNTIME_EXECUTION_FRONTIER[
        "phase_id"
    ]:
        for field in (
            "milestone_id",
            "status",
            "next_action_class",
            "plan_file",
        ):
            if mission_contract.get(field) != AGUIAR_GOPINATH_RUNTIME_EXECUTION_FRONTIER[
                field
            ]:
                errors.append(f"aguiar_gopinath_runtime_execution_frontier_mismatch:{field}")
        if state.get("blocked_reason") is not None:
            errors.append("aguiar_gopinath_runtime_execution_has_blocked_reason")
        if repair_evidence != AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_REQUIRED_EVIDENCE:
            errors.append("aguiar_gopinath_runtime_execution_required_evidence_mismatch")
        if state.get("academic_research_profile") != ACADEMIC_RESEARCH_PROFILE:
            errors.append("aguiar_gopinath_runtime_execution_academic_profile_mismatch")
        if state.get("phase03b_authorization") != PHASE03B_DEFERRED_STATE:
            errors.append("aguiar_gopinath_runtime_execution_phase03b_deferred_state_mismatch")
        if state.get("aguiar_gopinath_source_closure") != AGUIAR_GOPINATH_SOURCE_CLOSURE_STATE:
            errors.append("aguiar_gopinath_runtime_execution_source_closure_state_mismatch")
        if state.get("aguiar_gopinath_table5_runtime_authorization") not in (
            AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_GRANTED_STATE,
            AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_IN_PROGRESS_STATE,
        ):
            errors.append("aguiar_gopinath_runtime_execution_authorization_state_mismatch")
        for key in (
            "born_pfeifer_table4_runtime_authorization",
            "born_pfeifer_table4_dispatch_probe_authorization",
            "born_pfeifer_table4_fresh_preflight_authorization",
            "born_pfeifer_table4_expansion_authorization",
        ):
            if state.get(key, {}).get("execution_authorized") is not False:
                errors.append(f"aguiar_gopinath_runtime_execution_prior_authority_reactivated:{key}")
        if (root / AGUIAR_GOPINATH_RUNTIME_OUTPUT).exists():
            errors.append("aguiar_gopinath_runtime_output_exists_before_launch")
        _require_history_record(
            completed,
            identity_field="milestone_id",
            identity_value=AGUIAR_GOPINATH_SOURCE_CLOSURE_COMPLETED_HISTORY[
                "milestone_id"
            ],
            expected=AGUIAR_GOPINATH_SOURCE_CLOSURE_COMPLETED_HISTORY,
            errors=errors,
            label="state.completed_aguiar_gopinath_source_closure",
        )
        for path_value, expected_sha256, label in (
            (
                AGUIAR_GOPINATH_SOURCE_CLOSURE_FRONTIER["plan_file"],
                AGUIAR_GOPINATH_SOURCE_CLOSURE_PLAN_SHA256,
                "aguiar_gopinath_runtime_execution.plan",
            ),
            (
                AGUIAR_GOPINATH_RUNTIME_CONTRACT,
                AGUIAR_GOPINATH_RUNTIME_CONTRACT_SHA256,
                "aguiar_gopinath_runtime_execution.contract",
            ),
            (
                AGUIAR_GOPINATH_SOURCE_CLOSURE_RESULT,
                AGUIAR_GOPINATH_SOURCE_CLOSURE_RESULT_SHA256,
                "aguiar_gopinath_runtime_execution.result",
            ),
        ):
            _validate_repo_relative_file_sha256(
                root, path_value, expected_sha256, errors, label
            )
    elif mission_contract.get("phase_id") == AGUIAR_GOPINATH_RUNTIME_REPAIR_AUTHORIZATION_FRONTIER[
        "phase_id"
    ]:
        for field in (
            "milestone_id",
            "status",
            "next_action_class",
            "plan_file",
        ):
            if mission_contract.get(field) != AGUIAR_GOPINATH_RUNTIME_REPAIR_AUTHORIZATION_FRONTIER[
                field
            ]:
                errors.append(f"aguiar_gopinath_runtime_repair_frontier_mismatch:{field}")
        if state.get("blocked_reason") != AGUIAR_GOPINATH_RUNTIME_REPAIR_AUTHORIZATION_FRONTIER[
            "blocked_reason"
        ]:
            errors.append("aguiar_gopinath_runtime_repair_blocked_reason_mismatch")
        if repair_evidence != AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_REQUIRED_EVIDENCE:
            errors.append("aguiar_gopinath_runtime_repair_required_evidence_mismatch")
        if state.get("academic_research_profile") != ACADEMIC_RESEARCH_PROFILE:
            errors.append("aguiar_gopinath_runtime_repair_academic_profile_mismatch")
        if state.get("phase03b_authorization") != PHASE03B_DEFERRED_STATE:
            errors.append("aguiar_gopinath_runtime_repair_phase03b_deferred_state_mismatch")
        if state.get("aguiar_gopinath_source_closure") != AGUIAR_GOPINATH_SOURCE_CLOSURE_STATE:
            errors.append("aguiar_gopinath_runtime_repair_source_closure_state_mismatch")
        if state.get("aguiar_gopinath_table5_runtime_authorization") != (
            AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_CONSUMED_STATE
        ):
            errors.append("aguiar_gopinath_runtime_repair_consumed_state_mismatch")
        if state.get("aguiar_gopinath_table5_full_v2_authorization") != (
            AGUIAR_GOPINATH_FULL_V2_AUTHORIZATION_CONSUMED_STATE
        ):
            errors.append("aguiar_gopinath_runtime_repair_full_v2_consumed_state_mismatch")
        if state.get("aguiar_gopinath_table5_full_v3_authorization") != (
            AGUIAR_GOPINATH_FULL_V3_AUTHORIZATION_CONSUMED_STATE
        ):
            errors.append("aguiar_gopinath_runtime_repair_full_v3_consumed_state_mismatch")
        if state.get("aguiar_gopinath_table5_runtime_result") != (
            AGUIAR_GOPINATH_RUNTIME_RESULT_STATE
        ):
            errors.append("aguiar_gopinath_runtime_repair_result_state_mismatch")
        for runtime_output, output_label in (
            (AGUIAR_GOPINATH_RUNTIME_OUTPUT, "full_v1"),
            (AGUIAR_GOPINATH_FULL_V2_OUTPUT, "full_v2"),
        ):
            for suffix, label in (
                ("/preflight_certificate.json", "preflight_certificate"),
                ("/remaining", "remaining"),
                ("/runtime_result.json", "runtime_result"),
            ):
                if (root / (runtime_output + suffix)).exists():
                    errors.append(
                        f"aguiar_gopinath_runtime_repair_unexpected_artifact:{output_label}:{label}"
                    )
        if (root / (AGUIAR_GOPINATH_FULL_V3_OUTPUT + "/partial_run_manifest.json")).exists():
            errors.append("aguiar_gopinath_runtime_repair_unexpected_full_v3_partial_manifest")
        for path_value, expected_sha256, label in (
            (
                AGUIAR_GOPINATH_SOURCE_CLOSURE_FRONTIER["plan_file"],
                AGUIAR_GOPINATH_SOURCE_CLOSURE_PLAN_SHA256,
                "aguiar_gopinath_runtime_repair.plan",
            ),
            (
                AGUIAR_GOPINATH_RUNTIME_CONTRACT,
                AGUIAR_GOPINATH_RUNTIME_CONTRACT_SHA256,
                "aguiar_gopinath_runtime_repair.contract",
            ),
            (
                AGUIAR_GOPINATH_PARTIAL_MANIFEST,
                AGUIAR_GOPINATH_PARTIAL_MANIFEST_SHA256,
                "aguiar_gopinath_runtime_repair.partial_manifest",
            ),
            (
                AGUIAR_GOPINATH_FAILED_PROCESS_RECORD,
                AGUIAR_GOPINATH_FAILED_PROCESS_RECORD_SHA256,
                "aguiar_gopinath_runtime_repair.failed_process_record",
            ),
            (
                AGUIAR_GOPINATH_FULL_V2_PARTIAL_MANIFEST,
                AGUIAR_GOPINATH_FULL_V2_PARTIAL_MANIFEST_SHA256,
                "aguiar_gopinath_runtime_repair.full_v2_partial_manifest",
            ),
            (
                AGUIAR_GOPINATH_FULL_V2_FAILED_PROCESS_RECORD,
                AGUIAR_GOPINATH_FULL_V2_FAILED_PROCESS_RECORD_SHA256,
                "aguiar_gopinath_runtime_repair.full_v2_failed_process_record",
            ),
            (
                AGUIAR_GOPINATH_RUNTIME_RESULT,
                AGUIAR_GOPINATH_RUNTIME_RESULT_SHA256,
                "aguiar_gopinath_runtime_repair.result",
            ),
            (
                AGUIAR_GOPINATH_RUNTIME_REPAIR_AUTHORIZATION_FRONTIER["plan_file"],
                AGUIAR_GOPINATH_REPORT_PACKAGE_PLAN_SHA256,
                "aguiar_gopinath_runtime_repair.report_package_plan",
            ),
            (
                AGUIAR_GOPINATH_RUNTIME_HARNESS,
                AGUIAR_GOPINATH_STATIC_REPAIR_V2_HARNESS_SHA256,
                "aguiar_gopinath_runtime_repair.harness",
            ),
            (
                str(Path(AGUIAR_GOPINATH_RUNTIME_HARNESS).with_name(
                    "test_aguiar_gopinath_table5_runtime.py"
                )),
                AGUIAR_GOPINATH_STATIC_REPAIR_V2_TEST_SHA256,
                "aguiar_gopinath_runtime_repair.focused_test",
            ),
            (
                AGUIAR_GOPINATH_STATIC_REPAIR_V2_MANIFEST,
                AGUIAR_GOPINATH_STATIC_REPAIR_V2_MANIFEST_SHA256,
                "aguiar_gopinath_runtime_repair.static_manifest",
            ),
            (
                AGUIAR_GOPINATH_STATIC_REPAIR_V2_VALIDATION,
                AGUIAR_GOPINATH_STATIC_REPAIR_V2_VALIDATION_SHA256,
                "aguiar_gopinath_runtime_repair.static_validation",
            ),
            (
                AGUIAR_GOPINATH_FULL_V3_RUN_MANIFEST,
                AGUIAR_GOPINATH_FULL_V3_RUN_MANIFEST_SHA256,
                "aguiar_gopinath_runtime_repair.full_v3_run_manifest",
            ),
            (
                AGUIAR_GOPINATH_FULL_V3_RUNTIME_RESULT,
                AGUIAR_GOPINATH_FULL_V3_RUNTIME_RESULT_SHA256,
                "aguiar_gopinath_runtime_repair.full_v3_runtime_result",
            ),
            (
                AGUIAR_GOPINATH_FULL_V3_PREFLIGHT_CERTIFICATE,
                AGUIAR_GOPINATH_FULL_V3_PREFLIGHT_CERTIFICATE_SHA256,
                "aguiar_gopinath_runtime_repair.full_v3_preflight_certificate",
            ),
            (
                AGUIAR_GOPINATH_FULL_V3_MOMENT_CLASSIFICATION,
                AGUIAR_GOPINATH_FULL_V3_MOMENT_CLASSIFICATION_SHA256,
                "aguiar_gopinath_runtime_repair.full_v3_moment_classification",
            ),
        ):
            _validate_repo_relative_file_sha256(
                root, path_value, expected_sha256, errors, label
            )
    elif mission_contract.get("phase_id") == (
        AGUIAR_GOPINATH_DECISION_RULE_COMPLETE_FRONTIER["phase_id"]
    ):
        for field in ("milestone_id", "status", "next_action_class", "plan_file"):
            if mission_contract.get(field) != (
                AGUIAR_GOPINATH_DECISION_RULE_COMPLETE_FRONTIER[field]
            ):
                errors.append(
                    f"aguiar_gopinath_decision_rule_complete_frontier_mismatch:{field}"
                )
        if state.get("blocked_reason") is not None:
            errors.append("aguiar_gopinath_decision_rule_complete_has_blocked_reason")
        if repair_evidence != AGUIAR_GOPINATH_DECISION_RULE_COMPLETE_REQUIRED_EVIDENCE:
            errors.append("aguiar_gopinath_decision_rule_complete_evidence_mismatch")
        if state.get("academic_research_profile") != ACADEMIC_RESEARCH_PROFILE:
            errors.append("aguiar_gopinath_decision_rule_complete_profile_mismatch")
        if state.get("aguiar_gopinath_point_moment_implementation") != (
            AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_COMPLETED_STATE
        ):
            errors.append("aguiar_gopinath_decision_rule_complete_operator_state_mismatch")
        if state.get("aguiar_gopinath_decision_rule_point_moment_comparison") != (
            AGUIAR_GOPINATH_DECISION_RULE_COMPLETED_STATE
        ):
            errors.append("aguiar_gopinath_decision_rule_complete_state_mismatch")
        for key in (
            "aguiar_gopinath_table5_runtime_authorization",
            "aguiar_gopinath_table5_full_v2_authorization",
            "aguiar_gopinath_table5_full_v3_authorization",
            "born_pfeifer_table4_runtime_authorization",
            "born_pfeifer_table4_dispatch_probe_authorization",
            "born_pfeifer_table4_fresh_preflight_authorization",
            "born_pfeifer_table4_expansion_authorization",
        ):
            if state.get(key, {}).get("execution_authorized") is not False:
                errors.append(
                    f"aguiar_gopinath_decision_rule_complete_prior_execution_reactivated:{key}"
                )
        _require_history_record(
            completed,
            identity_field="milestone_id",
            identity_value=AGUIAR_GOPINATH_DECISION_RULE_COMPLETED_HISTORY[
                "milestone_id"
            ],
            expected=AGUIAR_GOPINATH_DECISION_RULE_COMPLETED_HISTORY,
            errors=errors,
            label="state.completed_aguiar_gopinath_decision_rule_comparison",
        )
        for path_value, expected_sha256, label in (
            (
                AGUIAR_GOPINATH_DECISION_RULE_COMPLETE_FRONTIER["plan_file"],
                AGUIAR_GOPINATH_DECISION_RULE_EXECUTION_PLAN_SHA256,
                "aguiar_gopinath_decision_rule_complete.plan",
            ),
            (
                AGUIAR_GOPINATH_DECISION_RULE_PLAN_REVIEW,
                AGUIAR_GOPINATH_DECISION_RULE_PLAN_REVIEW_SHA256,
                "aguiar_gopinath_decision_rule_complete.plan_review",
            ),
            (
                AGUIAR_GOPINATH_DECISION_RULE_EXTRACTION_MAP,
                AGUIAR_GOPINATH_DECISION_RULE_EXTRACTION_MAP_SHA256,
                "aguiar_gopinath_decision_rule_complete.extraction_map",
            ),
            (
                AGUIAR_GOPINATH_DECISION_RULE_IMPLEMENTATION,
                AGUIAR_GOPINATH_DECISION_RULE_IMPLEMENTATION_SHA256,
                "aguiar_gopinath_decision_rule_complete.implementation",
            ),
            (
                AGUIAR_GOPINATH_DECISION_RULE_FOCUSED_TEST,
                AGUIAR_GOPINATH_DECISION_RULE_FOCUSED_TEST_SHA256,
                "aguiar_gopinath_decision_rule_complete.focused_test",
            ),
            (
                AGUIAR_GOPINATH_DECISION_RULE_MANIFEST,
                AGUIAR_GOPINATH_DECISION_RULE_MANIFEST_SHA256,
                "aguiar_gopinath_decision_rule_complete.decision_rule_manifest",
            ),
            (
                AGUIAR_GOPINATH_DECISION_RULE_VALIDATION,
                AGUIAR_GOPINATH_DECISION_RULE_VALIDATION_SHA256,
                "aguiar_gopinath_decision_rule_complete.validation",
            ),
            (
                AGUIAR_GOPINATH_DECISION_RULE_GRID_LEDGER,
                AGUIAR_GOPINATH_DECISION_RULE_GRID_LEDGER_SHA256,
                "aguiar_gopinath_decision_rule_complete.grid_ledger",
            ),
            (
                AGUIAR_GOPINATH_DECISION_RULE_RUN_MANIFEST,
                AGUIAR_GOPINATH_DECISION_RULE_RUN_MANIFEST_SHA256,
                "aguiar_gopinath_decision_rule_complete.run_manifest",
            ),
            (
                AGUIAR_GOPINATH_DECISION_RULE_POINT_MOMENTS,
                AGUIAR_GOPINATH_DECISION_RULE_POINT_MOMENTS_SHA256,
                "aguiar_gopinath_decision_rule_complete.point_moments",
            ),
            (
                AGUIAR_GOPINATH_DECISION_RULE_COMPARISON,
                AGUIAR_GOPINATH_DECISION_RULE_COMPARISON_SHA256,
                "aguiar_gopinath_decision_rule_complete.comparison",
            ),
            (
                AGUIAR_GOPINATH_DECISION_RULE_RESULT,
                AGUIAR_GOPINATH_DECISION_RULE_RESULT_SHA256,
                "aguiar_gopinath_decision_rule_complete.result",
            ),
            (
                AGUIAR_GOPINATH_DECISION_RULE_RESULT_REVIEW,
                AGUIAR_GOPINATH_DECISION_RULE_RESULT_REVIEW_SHA256,
                "aguiar_gopinath_decision_rule_complete.result_review",
            ),
        ):
            _validate_repo_relative_file_sha256(
                root, path_value, expected_sha256, errors, label
            )
        decision_manifest = load_json(
            root / AGUIAR_GOPINATH_DECISION_RULE_MANIFEST, errors, root
        )
        validation = load_json(
            root / AGUIAR_GOPINATH_DECISION_RULE_VALIDATION, errors, root
        )
        grid_ledger = load_json(
            root / AGUIAR_GOPINATH_DECISION_RULE_GRID_LEDGER, errors, root
        )
        run_manifest = load_json(
            root / AGUIAR_GOPINATH_DECISION_RULE_RUN_MANIFEST, errors, root
        )
        point_moments = load_json(
            root / AGUIAR_GOPINATH_DECISION_RULE_POINT_MOMENTS, errors, root
        )
        if decision_manifest.get("status") != (
            "accepted_preserved_dynare5_decision_rule_no_model_execution"
        ):
            errors.append("aguiar_gopinath_decision_rule_complete_manifest_status_mismatch")
        if validation.get("accepted") is not True:
            errors.append("aguiar_gopinath_decision_rule_complete_validation_not_accepted")
        recurrence = validation.get("recurrence", {})
        if recurrence.get("observable_transition_count") != 99999:
            errors.append("aguiar_gopinath_decision_rule_complete_recurrence_count_mismatch")
        if not isinstance(recurrence.get("max_abs_error"), (int, float)) or (
            recurrence.get("max_abs_error", float("inf")) >= 1e-12
        ):
            errors.append("aguiar_gopinath_decision_rule_complete_recurrence_error_mismatch")
        cross_seed = validation.get("cross_seed_identity", {})
        if cross_seed.get("paper_beta_result_count") != 10 or (
            cross_seed.get("maximum_abs_difference") != 0.0
        ):
            errors.append("aguiar_gopinath_decision_rule_complete_cross_seed_mismatch")
        for field in (
            "model_execution_performed",
            "model_authoring_performed",
            "simulation_performed",
        ):
            if validation.get(field) is not False:
                errors.append(
                    f"aguiar_gopinath_decision_rule_complete_boundary_mismatch:{field}"
                )
            if run_manifest.get(field) is not False:
                errors.append(
                    f"aguiar_gopinath_decision_rule_complete_run_boundary_mismatch:{field}"
                )
        if validation.get("network_performed") is not False:
            errors.append(
                "aguiar_gopinath_decision_rule_complete_boundary_mismatch:network_performed"
            )
        if validation.get("gpu_intentionally_hidden") is not True:
            errors.append("aguiar_gopinath_decision_rule_complete_gpu_boundary_mismatch")
        if run_manifest.get("status") != "complete_no_model_execution":
            errors.append("aguiar_gopinath_decision_rule_complete_run_status_mismatch")
        if run_manifest.get("environment", {}).get("cuda_visible_devices") != "-1":
            errors.append("aguiar_gopinath_decision_rule_complete_cpu_hiding_mismatch")
        if grid_ledger.get("accepted") is not True:
            errors.append("aguiar_gopinath_decision_rule_complete_grid_not_accepted")
        entries = grid_ledger.get("entries", [])
        if [entry.get("grid_size") for entry in entries if isinstance(entry, dict)] != [
            512,
            1024,
            2048,
            4096,
        ]:
            errors.append("aguiar_gopinath_decision_rule_complete_grid_ladder_mismatch")
        elif entries[-1].get("consecutive_pass_count") != 2:
            errors.append("aguiar_gopinath_decision_rule_complete_grid_confirmation_mismatch")
        if point_moments.get("verdict") != "POINT_MOMENT_COMPARISON_COMPLETE_WITH_LIMITS":
            errors.append("aguiar_gopinath_decision_rule_complete_verdict_mismatch")
        comparisons = point_moments.get("comparisons", [])
        if len(comparisons) != 10:
            errors.append("aguiar_gopinath_decision_rule_complete_row_count_mismatch")
        if point_moments.get("printed_cell_agreement_count") != 8:
            errors.append("aguiar_gopinath_decision_rule_complete_printed_count_mismatch")
        review_text = _read_text(
            root / AGUIAR_GOPINATH_DECISION_RULE_RESULT_REVIEW, errors, root
        )
        if "Status: `REVIEWED_AGREE`" not in review_text or (
            "VERDICT=AGREE" not in review_text
        ):
            errors.append("aguiar_gopinath_decision_rule_complete_review_mismatch")
    elif mission_contract.get("phase_id") == (
        AGUIAR_GOPINATH_DECISION_RULE_EXTRACTION_PLANNING_FRONTIER["phase_id"]
    ):
        for field in ("milestone_id", "status", "next_action_class", "plan_file"):
            if mission_contract.get(field) != (
                AGUIAR_GOPINATH_DECISION_RULE_EXTRACTION_PLANNING_FRONTIER[field]
            ):
                errors.append(
                    f"aguiar_gopinath_decision_rule_planning_frontier_mismatch:{field}"
                )
        if state.get("blocked_reason") is not None:
            errors.append("aguiar_gopinath_decision_rule_planning_has_blocked_reason")
        if repair_evidence != (
            AGUIAR_GOPINATH_DECISION_RULE_EXTRACTION_PLANNING_REQUIRED_EVIDENCE
        ):
            errors.append("aguiar_gopinath_decision_rule_planning_evidence_mismatch")
        if state.get("academic_research_profile") != ACADEMIC_RESEARCH_PROFILE:
            errors.append("aguiar_gopinath_decision_rule_planning_profile_mismatch")
        if state.get("aguiar_gopinath_point_moment_implementation") != (
            AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_COMPLETED_STATE
        ):
            errors.append("aguiar_gopinath_decision_rule_planning_completed_state_mismatch")
        for key in (
            "aguiar_gopinath_table5_runtime_authorization",
            "aguiar_gopinath_table5_full_v2_authorization",
            "aguiar_gopinath_table5_full_v3_authorization",
            "born_pfeifer_table4_runtime_authorization",
            "born_pfeifer_table4_dispatch_probe_authorization",
            "born_pfeifer_table4_fresh_preflight_authorization",
            "born_pfeifer_table4_expansion_authorization",
        ):
            if state.get(key, {}).get("execution_authorized") is not False:
                errors.append(
                    f"aguiar_gopinath_decision_rule_planning_prior_execution_reactivated:{key}"
                )
        _require_history_record(
            completed,
            identity_field="milestone_id",
            identity_value=AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_COMPLETED_HISTORY[
                "milestone_id"
            ],
            expected=AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_COMPLETED_HISTORY,
            errors=errors,
            label="state.completed_aguiar_gopinath_point_moment_implementation",
        )
        for path_value, expected_sha256, label in (
            (
                AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_FRONTIER["plan_file"],
                AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_PLAN_SHA256,
                "aguiar_gopinath_decision_rule_planning.implementation_plan",
            ),
            (
                AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_REVIEW,
                AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_REVIEW_SHA256,
                "aguiar_gopinath_decision_rule_planning.plan_review",
            ),
            (
                AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION,
                AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_SHA256,
                "aguiar_gopinath_decision_rule_planning.implementation",
            ),
            (
                AGUIAR_GOPINATH_POINT_MOMENT_FOCUSED_TEST,
                AGUIAR_GOPINATH_POINT_MOMENT_FOCUSED_TEST_SHA256,
                "aguiar_gopinath_decision_rule_planning.focused_test",
            ),
            (
                AGUIAR_GOPINATH_POINT_MOMENT_STATIC_MANIFEST,
                AGUIAR_GOPINATH_POINT_MOMENT_STATIC_MANIFEST_SHA256,
                "aguiar_gopinath_decision_rule_planning.static_manifest",
            ),
            (
                AGUIAR_GOPINATH_POINT_MOMENT_STATIC_VALIDATION,
                AGUIAR_GOPINATH_POINT_MOMENT_STATIC_VALIDATION_SHA256,
                "aguiar_gopinath_decision_rule_planning.static_validation",
            ),
            (
                AGUIAR_GOPINATH_POINT_MOMENT_GRID_LEDGER,
                AGUIAR_GOPINATH_POINT_MOMENT_GRID_LEDGER_SHA256,
                "aguiar_gopinath_decision_rule_planning.grid_ledger",
            ),
            (
                AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_RESULT,
                AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_RESULT_SHA256,
                "aguiar_gopinath_decision_rule_planning.result",
            ),
            (
                AGUIAR_GOPINATH_DECISION_RULE_EXTRACTION_PLANNING_FRONTIER[
                    "plan_file"
                ],
                AGUIAR_GOPINATH_DECISION_RULE_EXTRACTION_PLAN_SHA256,
                "aguiar_gopinath_decision_rule_planning.plan",
            ),
        ):
            _validate_repo_relative_file_sha256(
                root, path_value, expected_sha256, errors, label
            )
        static_manifest = load_json(
            root / AGUIAR_GOPINATH_POINT_MOMENT_STATIC_MANIFEST, errors, root
        )
        static_validation = load_json(
            root / AGUIAR_GOPINATH_POINT_MOMENT_STATIC_VALIDATION, errors, root
        )
        grid_ledger = load_json(
            root / AGUIAR_GOPINATH_POINT_MOMENT_GRID_LEDGER, errors, root
        )
        if static_manifest.get("status") != (
            "synthetic_operator_validation_no_model_execution"
        ):
            errors.append("aguiar_gopinath_decision_rule_planning_manifest_status_mismatch")
        for field in (
            "model_execution_performed",
            "model_authoring_performed",
            "target_comparison_performed",
            "network_performed",
        ):
            if static_validation.get(field) is not False:
                errors.append(
                    f"aguiar_gopinath_decision_rule_planning_validation_boundary_mismatch:{field}"
                )
        if static_validation.get("accepted") is not True:
            errors.append("aguiar_gopinath_decision_rule_planning_static_not_accepted")
        if static_validation.get("operator_row_count") != 10:
            errors.append("aguiar_gopinath_decision_rule_planning_row_count_mismatch")
        if static_validation.get("final_grid_size") != 2048:
            errors.append("aguiar_gopinath_decision_rule_planning_grid_mismatch")
        if grid_ledger.get("accepted") is not True:
            errors.append("aguiar_gopinath_decision_rule_planning_ledger_not_accepted")
        entries = grid_ledger.get("entries", [])
        if [item.get("grid_size") for item in entries if isinstance(item, dict)] != [
            512,
            1024,
            2048,
        ]:
            errors.append("aguiar_gopinath_decision_rule_planning_grid_ladder_mismatch")
    elif mission_contract.get("phase_id") == (
        AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_FRONTIER["phase_id"]
    ):
        for field in ("milestone_id", "status", "next_action_class", "plan_file"):
            if mission_contract.get(field) != (
                AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_FRONTIER[field]
            ):
                errors.append(
                    f"aguiar_gopinath_point_moment_local_frontier_mismatch:{field}"
                )
        if state.get("blocked_reason") is not None:
            errors.append("aguiar_gopinath_point_moment_local_has_blocked_reason")
        if repair_evidence != (
            AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_REQUIRED_EVIDENCE
        ):
            errors.append("aguiar_gopinath_point_moment_local_evidence_mismatch")
        if state.get("academic_research_profile") != ACADEMIC_RESEARCH_PROFILE:
            errors.append("aguiar_gopinath_point_moment_local_profile_mismatch")
        if state.get("aguiar_gopinath_exact_same_object_bridge_scoping") != (
            AGUIAR_GOPINATH_POINT_MOMENT_SCOPING_STATE
        ):
            errors.append("aguiar_gopinath_point_moment_local_scoping_state_mismatch")
        if state.get("aguiar_gopinath_point_moment_implementation") != (
            AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_STATE
        ):
            errors.append("aguiar_gopinath_point_moment_local_state_mismatch")
        for key in (
            "aguiar_gopinath_table5_runtime_authorization",
            "aguiar_gopinath_table5_full_v2_authorization",
            "aguiar_gopinath_table5_full_v3_authorization",
            "born_pfeifer_table4_runtime_authorization",
            "born_pfeifer_table4_dispatch_probe_authorization",
            "born_pfeifer_table4_fresh_preflight_authorization",
            "born_pfeifer_table4_expansion_authorization",
        ):
            if state.get(key, {}).get("execution_authorized") is not False:
                errors.append(
                    f"aguiar_gopinath_point_moment_local_prior_execution_reactivated:{key}"
                )
        _require_history_record(
            completed,
            identity_field="milestone_id",
            identity_value=AGUIAR_GOPINATH_POINT_MOMENT_SCOPING_COMPLETED_HISTORY[
                "milestone_id"
            ],
            expected=AGUIAR_GOPINATH_POINT_MOMENT_SCOPING_COMPLETED_HISTORY,
            errors=errors,
            label="state.completed_aguiar_gopinath_point_moment_scoping",
        )
        for path_value, expected_sha256, label in (
            (
                AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_FRONTIER[
                    "plan_file"
                ],
                AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_PLAN_SHA256,
                "aguiar_gopinath_point_moment_local.plan",
            ),
            (
                AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_REVIEW,
                AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_REVIEW_SHA256,
                "aguiar_gopinath_point_moment_local.review",
            ),
            (
                AGUIAR_GOPINATH_POINT_MOMENT_OPERATOR_MAP,
                AGUIAR_GOPINATH_POINT_MOMENT_OPERATOR_MAP_SHA256,
                "aguiar_gopinath_point_moment_local.operator_map",
            ),
            (
                AGUIAR_GOPINATH_POINT_MOMENT_CONTRACT,
                AGUIAR_GOPINATH_POINT_MOMENT_CONTRACT_SHA256,
                "aguiar_gopinath_point_moment_local.contract",
            ),
        ):
            _validate_repo_relative_file_sha256(
                root, path_value, expected_sha256, errors, label
            )
    elif mission_contract.get("phase_id") == (
        AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_AUTHORIZATION_FRONTIER["phase_id"]
    ):
        for field in (
            "milestone_id",
            "status",
            "next_action_class",
            "plan_file",
        ):
            if mission_contract.get(field) != (
                AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_AUTHORIZATION_FRONTIER[field]
            ):
                errors.append(
                    f"aguiar_gopinath_point_moment_authorization_frontier_mismatch:{field}"
                )
        if state.get("blocked_reason") != (
            AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_AUTHORIZATION_FRONTIER[
                "blocked_reason"
            ]
        ):
            errors.append("aguiar_gopinath_point_moment_authorization_blocked_reason_mismatch")
        if repair_evidence != (
            AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_AUTHORIZATION_REQUIRED_EVIDENCE
        ):
            errors.append("aguiar_gopinath_point_moment_authorization_evidence_mismatch")
        if state.get("academic_research_profile") != ACADEMIC_RESEARCH_PROFILE:
            errors.append("aguiar_gopinath_point_moment_authorization_profile_mismatch")
        if state.get("phase03b_authorization") != PHASE03B_DEFERRED_STATE:
            errors.append("aguiar_gopinath_point_moment_authorization_phase03b_mismatch")
        if state.get("aguiar_gopinath_exact_same_object_bridge_scoping") != (
            AGUIAR_GOPINATH_POINT_MOMENT_SCOPING_STATE
        ):
            errors.append("aguiar_gopinath_point_moment_scoping_state_mismatch")
        for key in (
            "aguiar_gopinath_table5_runtime_authorization",
            "aguiar_gopinath_table5_full_v2_authorization",
            "aguiar_gopinath_table5_full_v3_authorization",
            "born_pfeifer_table4_runtime_authorization",
            "born_pfeifer_table4_dispatch_probe_authorization",
            "born_pfeifer_table4_fresh_preflight_authorization",
            "born_pfeifer_table4_expansion_authorization",
        ):
            if state.get(key, {}).get("execution_authorized") is not False:
                errors.append(
                    f"aguiar_gopinath_point_moment_authorization_prior_execution_reactivated:{key}"
                )
        _require_history_record(
            completed,
            identity_field="milestone_id",
            identity_value=AGUIAR_GOPINATH_POINT_MOMENT_SCOPING_COMPLETED_HISTORY[
                "milestone_id"
            ],
            expected=AGUIAR_GOPINATH_POINT_MOMENT_SCOPING_COMPLETED_HISTORY,
            errors=errors,
            label="state.completed_aguiar_gopinath_point_moment_scoping",
        )
        for path_value, expected_sha256, label in (
            (
                AGUIAR_GOPINATH_EXACT_SAME_OBJECT_BRIDGE_SCOPING_FRONTIER["plan_file"],
                AGUIAR_GOPINATH_EXACT_SAME_OBJECT_BRIDGE_SCOPING_PLAN_SHA256,
                "aguiar_gopinath_point_moment_authorization.scoping_plan",
            ),
            (
                AGUIAR_GOPINATH_POINT_MOMENT_OPERATOR_MAP,
                AGUIAR_GOPINATH_POINT_MOMENT_OPERATOR_MAP_SHA256,
                "aguiar_gopinath_point_moment_authorization.operator_map",
            ),
            (
                AGUIAR_GOPINATH_POINT_MOMENT_CANDIDATE_MATRIX,
                AGUIAR_GOPINATH_POINT_MOMENT_CANDIDATE_MATRIX_SHA256,
                "aguiar_gopinath_point_moment_authorization.candidate_matrix",
            ),
            (
                AGUIAR_GOPINATH_POINT_MOMENT_ASSUMPTION_LEDGER,
                AGUIAR_GOPINATH_POINT_MOMENT_ASSUMPTION_LEDGER_SHA256,
                "aguiar_gopinath_point_moment_authorization.assumption_ledger",
            ),
            (
                AGUIAR_GOPINATH_POINT_MOMENT_PUBLIC_SEARCH_RECORD,
                AGUIAR_GOPINATH_POINT_MOMENT_PUBLIC_SEARCH_RECORD_SHA256,
                "aguiar_gopinath_point_moment_authorization.public_search",
            ),
            (
                AGUIAR_GOPINATH_POINT_MOMENT_CONTRACT,
                AGUIAR_GOPINATH_POINT_MOMENT_CONTRACT_SHA256,
                "aguiar_gopinath_point_moment_authorization.contract",
            ),
            (
                AGUIAR_GOPINATH_POINT_MOMENT_REVIEW,
                AGUIAR_GOPINATH_POINT_MOMENT_REVIEW_SHA256,
                "aguiar_gopinath_point_moment_authorization.review",
            ),
            (
                AGUIAR_GOPINATH_POINT_MOMENT_SCOPING_RESULT,
                AGUIAR_GOPINATH_POINT_MOMENT_SCOPING_RESULT_SHA256,
                "aguiar_gopinath_point_moment_authorization.result",
            ),
            (
                AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_AUTHORIZATION_FRONTIER[
                    "plan_file"
                ],
                AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_PLAN_SHA256,
                "aguiar_gopinath_point_moment_authorization.implementation_plan",
            ),
        ):
            _validate_repo_relative_file_sha256(
                root, path_value, expected_sha256, errors, label
            )
        for relative in AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_PATHS:
            if (root / relative).exists():
                errors.append(
                    f"aguiar_gopinath_point_moment_implementation_exists_before_authority:{relative}"
                )
    elif mission_contract.get("phase_id") == (
        AGUIAR_GOPINATH_EXACT_SAME_OBJECT_BRIDGE_SCOPING_FRONTIER["phase_id"]
    ):
        for field in (
            "milestone_id",
            "status",
            "next_action_class",
            "plan_file",
        ):
            if mission_contract.get(field) != (
                AGUIAR_GOPINATH_EXACT_SAME_OBJECT_BRIDGE_SCOPING_FRONTIER[field]
            ):
                errors.append(f"aguiar_gopinath_bridge_scoping_frontier_mismatch:{field}")
        if state.get("blocked_reason") is not None:
            errors.append("aguiar_gopinath_bridge_scoping_has_blocked_reason")
        if repair_evidence != AGUIAR_GOPINATH_EXACT_SAME_OBJECT_BRIDGE_SCOPING_REQUIRED_EVIDENCE:
            errors.append("aguiar_gopinath_bridge_scoping_required_evidence_mismatch")
        if state.get("academic_research_profile") != ACADEMIC_RESEARCH_PROFILE:
            errors.append("aguiar_gopinath_bridge_scoping_academic_profile_mismatch")
        if state.get("phase03b_authorization") != PHASE03B_DEFERRED_STATE:
            errors.append("aguiar_gopinath_bridge_scoping_phase03b_deferred_state_mismatch")
        if state.get("aguiar_gopinath_source_closure") != AGUIAR_GOPINATH_SOURCE_CLOSURE_STATE:
            errors.append("aguiar_gopinath_bridge_scoping_source_closure_state_mismatch")
        if state.get("aguiar_gopinath_table5_runtime_authorization") != (
            AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_CONSUMED_STATE
        ):
            errors.append("aguiar_gopinath_bridge_scoping_runtime_authority_reactivated")
        if state.get("aguiar_gopinath_table5_full_v2_authorization") != (
            AGUIAR_GOPINATH_FULL_V2_AUTHORIZATION_CONSUMED_STATE
        ):
            errors.append("aguiar_gopinath_bridge_scoping_full_v2_authority_reactivated")
        if state.get("aguiar_gopinath_table5_full_v3_authorization") != (
            AGUIAR_GOPINATH_FULL_V3_AUTHORIZATION_CONSUMED_STATE
        ):
            errors.append("aguiar_gopinath_bridge_scoping_full_v3_authority_reactivated")
        if state.get("aguiar_gopinath_table5_runtime_result") != (
            AGUIAR_GOPINATH_RUNTIME_RESULT_STATE
        ):
            errors.append("aguiar_gopinath_bridge_scoping_runtime_result_state_mismatch")
        if state.get("aguiar_gopinath_reader_package") != AGUIAR_GOPINATH_PACKAGE_STATE:
            errors.append("aguiar_gopinath_bridge_scoping_package_state_mismatch")
        if state.get("aguiar_gopinath_generic_replay") != AGUIAR_GOPINATH_GENERIC_REPLAY_STATE:
            errors.append("aguiar_gopinath_bridge_scoping_generic_replay_state_mismatch")
        for key in (
            "born_pfeifer_table4_runtime_authorization",
            "born_pfeifer_table4_dispatch_probe_authorization",
            "born_pfeifer_table4_fresh_preflight_authorization",
            "born_pfeifer_table4_expansion_authorization",
        ):
            if state.get(key, {}).get("execution_authorized") is not False:
                errors.append(f"aguiar_gopinath_bridge_scoping_prior_execution_reactivated:{key}")
        _require_history_record(
            completed,
            identity_field="milestone_id",
            identity_value=AGUIAR_GOPINATH_RUNTIME_AND_PACKAGE_COMPLETED_HISTORY[
                "milestone_id"
            ],
            expected=AGUIAR_GOPINATH_RUNTIME_AND_PACKAGE_COMPLETED_HISTORY,
            errors=errors,
            label="state.completed_aguiar_gopinath_runtime_and_package",
        )
        package_manifest = load_json(root / AGUIAR_GOPINATH_PACKAGE_MANIFEST, errors, root)
        package_validation = load_json(root / AGUIAR_GOPINATH_PACKAGE_VALIDATION, errors, root)
        if package_manifest.get("scientific_status") != (
            "reviewed_numerically_valid_finite_simulation_reconstruction_with_mixed_compatibility"
        ):
            errors.append("aguiar_gopinath_bridge_scoping_manifest_scientific_status_mismatch")
        if package_manifest.get("independent_material_review_status") != "agree":
            errors.append("aguiar_gopinath_bridge_scoping_manifest_review_status_mismatch")
        if package_validation.get("accepted") is not True:
            errors.append("aguiar_gopinath_bridge_scoping_package_not_accepted")
        if package_validation.get("model_execution_performed") is not False:
            errors.append("aguiar_gopinath_bridge_scoping_package_model_execution_mismatch")
        if package_validation.get("independent_material_review_status") != "agree":
            errors.append("aguiar_gopinath_bridge_scoping_validation_review_status_mismatch")
        for path_value, expected_sha256, label in (
            (
                AGUIAR_GOPINATH_PACKAGE_MANIFEST,
                AGUIAR_GOPINATH_PACKAGE_MANIFEST_SHA256,
                "aguiar_gopinath_bridge_scoping.package_manifest",
            ),
            (
                AGUIAR_GOPINATH_PACKAGE_VALIDATION,
                AGUIAR_GOPINATH_PACKAGE_VALIDATION_SHA256,
                "aguiar_gopinath_bridge_scoping.package_validation",
            ),
            (
                AGUIAR_GOPINATH_REPORT_PDF,
                AGUIAR_GOPINATH_REPORT_PDF_SHA256,
                "aguiar_gopinath_bridge_scoping.report_pdf",
            ),
            (
                AGUIAR_GOPINATH_PACKAGE_REVIEW,
                AGUIAR_GOPINATH_PACKAGE_REVIEW_SHA256,
                "aguiar_gopinath_bridge_scoping.review",
            ),
            (
                AGUIAR_GOPINATH_PACKAGE_CLOSE_RESULT,
                AGUIAR_GOPINATH_PACKAGE_CLOSE_RESULT_SHA256,
                "aguiar_gopinath_bridge_scoping.close_result",
            ),
            (
                AGUIAR_GOPINATH_EXACT_SAME_OBJECT_BRIDGE_SCOPING_FRONTIER["plan_file"],
                AGUIAR_GOPINATH_EXACT_SAME_OBJECT_BRIDGE_SCOPING_PLAN_SHA256,
                "aguiar_gopinath_bridge_scoping.plan",
            ),
        ):
            _validate_repo_relative_file_sha256(
                root, path_value, expected_sha256, errors, label
            )
    elif mission_contract.get("phase_id") == THIRD_CASE_GENERIC_INTAKE_FRONTIER[
        "phase_id"
    ]:
        for field in (
            "milestone_id",
            "status",
            "next_action_class",
            "plan_file",
        ):
            if mission_contract.get(field) != THIRD_CASE_GENERIC_INTAKE_FRONTIER[field]:
                errors.append(f"third_case_generic_intake_frontier_mismatch:{field}")
        if state.get("blocked_reason") is not None:
            errors.append("third_case_generic_intake_has_blocked_reason")
        if repair_evidence != THIRD_CASE_GENERIC_INTAKE_REQUIRED_EVIDENCE:
            errors.append("third_case_generic_intake_required_evidence_mismatch")
        if state.get("academic_research_profile") != ACADEMIC_RESEARCH_PROFILE:
            errors.append("third_case_generic_intake_academic_profile_mismatch")
        if state.get("phase03b_authorization") != PHASE03B_DEFERRED_STATE:
            errors.append("third_case_generic_intake_phase03b_deferred_state_mismatch")
        for key in (
            "born_pfeifer_table4_runtime_authorization",
            "born_pfeifer_table4_dispatch_probe_authorization",
            "born_pfeifer_table4_fresh_preflight_authorization",
            "born_pfeifer_table4_expansion_authorization",
        ):
            if state.get(key, {}).get("execution_authorized") is not False:
                errors.append(f"third_case_generic_intake_execution_reactivated:{key}")
        _require_history_record(
            completed,
            identity_field="milestone_id",
            identity_value=GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_COMPLETED_HISTORY[
                "milestone_id"
            ],
            expected=GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_COMPLETED_HISTORY,
            errors=errors,
            label="state.completed_generic_reviewed_evidence_vertical_slice",
        )
        slice_state = state.get("generic_reviewed_evidence_vertical_slice", {})
        expected_slice_state = {
            "status": "complete_with_limits",
            "verdict": "GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_ACCEPTED_WITH_LIMITS",
            "result_note": GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_RESULT,
            "result_sha256": GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_RESULT_SHA256,
            "focused_replay_tests": 16,
            "full_lane_tests": 336,
            "fresh_replay_run_dir": "/tmp/dynaremcp_arc08_born_pfeifer_replay_20260714_v1",
            "adapter_receipt_count": 1,
            "transition_count": 5,
            "model_execution_performed": False,
            "product_promotion_authorized": False,
        }
        if slice_state != expected_slice_state:
            errors.append("third_case_generic_intake_slice_state_mismatch")
        for path_value, expected_sha256, label in (
            (
                GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_FRONTIER["plan_file"],
                GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_PLAN_SHA256,
                "third_case_generic_intake.milestone08_plan",
            ),
            (
                GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_RESULT,
                GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_RESULT_SHA256,
                "third_case_generic_intake.milestone08_result",
            ),
            (
                THIRD_CASE_GENERIC_INTAKE_FRONTIER["plan_file"],
                THIRD_CASE_GENERIC_INTAKE_PLAN_SHA256,
                "third_case_generic_intake.plan",
            ),
        ):
            _validate_repo_relative_file_sha256(
                root, path_value, expected_sha256, errors, label
            )
    elif mission_contract.get("phase_id") == PRODUCT_READINESS_REVIEW_FRONTIER["phase_id"]:
        for field in (
            "milestone_id",
            "status",
            "next_action_class",
            "plan_file",
        ):
            if mission_contract.get(field) != PRODUCT_READINESS_REVIEW_FRONTIER[field]:
                errors.append(f"product_readiness_frontier_mismatch:{field}")
        if state.get("blocked_reason") is not None:
            errors.append("product_readiness_frontier_has_blocked_reason")
        if repair_evidence != PRODUCT_READINESS_REVIEW_REQUIRED_EVIDENCE:
            errors.append("product_readiness_required_evidence_mismatch")
        if state.get("academic_research_profile") != ACADEMIC_RESEARCH_PROFILE:
            errors.append("product_readiness_academic_profile_mismatch")
        if state.get("phase03b_authorization") != PHASE03B_DEFERRED_STATE:
            errors.append("product_readiness_phase03b_deferred_state_mismatch")
        if state.get("phase03b_authorization", {}).get("execution_authorized") is not False:
            errors.append("product_readiness_phase03b_execution_not_deferred")
        if state.get("phase03b_authorization", {}).get("real_run_promotion_authorized") is not False:
            errors.append("product_readiness_real_run_promotion_inferred")
        for key in (
            "born_pfeifer_table4_runtime_authorization",
            "born_pfeifer_table4_dispatch_probe_authorization",
            "born_pfeifer_table4_fresh_preflight_authorization",
            "born_pfeifer_table4_expansion_authorization",
        ):
            if state.get(key, {}).get("execution_authorized") is not False:
                errors.append(f"product_readiness_execution_reactivated:{key}")
        _require_history_record(
            completed,
            identity_field="milestone_id",
            identity_value=BORN_PFEIFER_PILOT_COMPLETED_HISTORY["milestone_id"],
            expected=BORN_PFEIFER_PILOT_COMPLETED_HISTORY,
            errors=errors,
            label="state.completed_born_pfeifer_pilot",
        )
        package_validation = load_json(
            root / BORN_PFEIFER_R5_PACKAGE_VALIDATION, errors, root
        )
        if package_validation.get("accepted") is not True:
            errors.append("product_readiness_born_pfeifer_package_not_accepted")
        if package_validation.get("model_execution_performed") is not False:
            errors.append("product_readiness_package_model_execution_mismatch")
        if package_validation.get("independent_material_review_status") != (
            "agree_after_focused_repair"
        ):
            errors.append("product_readiness_package_review_status_mismatch")
        for path_value, expected_hash, label in (
            (
                BORN_PFEIFER_R5_PACKAGE_MANIFEST,
                BORN_PFEIFER_R5_PACKAGE_MANIFEST_SHA256,
                "product_readiness.born_pfeifer_package_manifest",
            ),
            (
                BORN_PFEIFER_R5_PACKAGE_VALIDATION,
                BORN_PFEIFER_R5_PACKAGE_VALIDATION_SHA256,
                "product_readiness.born_pfeifer_package_validation",
            ),
            (
                BORN_PFEIFER_R5_REPORT_PDF,
                BORN_PFEIFER_R5_REPORT_PDF_SHA256,
                "product_readiness.born_pfeifer_report_pdf",
            ),
            (
                BORN_PFEIFER_R5_REVIEW,
                BORN_PFEIFER_R5_REVIEW_SHA256,
                "product_readiness.born_pfeifer_review",
            ),
            (
                BORN_PFEIFER_R5_RESULT,
                BORN_PFEIFER_R5_RESULT_SHA256,
                "product_readiness.born_pfeifer_r5_result",
            ),
            (
                BORN_PFEIFER_PILOT_CLOSE,
                BORN_PFEIFER_PILOT_CLOSE_SHA256,
                "product_readiness.born_pfeifer_close",
            ),
        ):
            _validate_repo_relative_file_sha256(
                root, path_value, expected_hash, errors, label
            )
    elif mission_contract.get("phase_id") == FRESH_PAPER_PILOT_FRONTIER["phase_id"]:
        for field in (
            "milestone_id",
            "status",
            "next_action_class",
            "plan_file",
        ):
            if mission_contract.get(field) != FRESH_PAPER_PILOT_FRONTIER[field]:
                errors.append(f"fresh_pilot_frontier_mismatch:{field}")
        if state.get("blocked_reason") is not None:
            errors.append("fresh_pilot_frontier_has_blocked_reason")
        if state.get("academic_research_profile") != ACADEMIC_RESEARCH_PROFILE:
            errors.append("fresh_pilot_academic_profile_mismatch")
        if state.get("phase03b_authorization") != PHASE03B_DEFERRED_STATE:
            errors.append("fresh_pilot_phase03b_deferred_state_mismatch")
        if repair_evidence != FRESH_PAPER_PILOT_REQUIRED_EVIDENCE:
            errors.append("fresh_pilot_required_evidence_mismatch")
        for field in ("threat_model_path", "master_program_path"):
            _validate_repo_relative_file(
                root,
                ACADEMIC_RESEARCH_PROFILE[field],
                errors,
                f"fresh_pilot.{field}",
            )
        if state.get("phase03b_authorization", {}).get("execution_authorized") is not False:
            errors.append("fresh_pilot_phase03b_execution_not_deferred")
        if state.get("phase03b_authorization", {}).get("real_run_promotion_authorized") is not False:
            errors.append("fresh_pilot_real_run_promotion_inferred")
    elif mission_contract.get("phase_id") in {
        SECOND_PAPER_GENERALIZATION_FRONTIER["phase_id"],
        SECOND_PAPER_PREFLIGHT_EXECUTION_FRONTIER["phase_id"],
        SECOND_PAPER_EXPANSION_AUTHORIZATION_FRONTIER["phase_id"],
        SECOND_PAPER_EXPANSION_EXECUTION_FRONTIER["phase_id"],
        SECOND_PAPER_REPORT_PACKAGE_FRONTIER["phase_id"],
    }:
        preflight_execution_active = (
            mission_contract.get("phase_id")
            == SECOND_PAPER_PREFLIGHT_EXECUTION_FRONTIER["phase_id"]
        )
        expansion_authorization_active = (
            mission_contract.get("phase_id")
            == SECOND_PAPER_EXPANSION_AUTHORIZATION_FRONTIER["phase_id"]
        )
        expansion_execution_active = (
            mission_contract.get("phase_id")
            == SECOND_PAPER_EXPANSION_EXECUTION_FRONTIER["phase_id"]
        )
        report_package_active = (
            mission_contract.get("phase_id")
            == SECOND_PAPER_REPORT_PACKAGE_FRONTIER["phase_id"]
        )
        if preflight_execution_active:
            expected_frontier = SECOND_PAPER_PREFLIGHT_EXECUTION_FRONTIER
        elif expansion_authorization_active:
            expected_frontier = SECOND_PAPER_EXPANSION_AUTHORIZATION_FRONTIER
        elif expansion_execution_active:
            expected_frontier = SECOND_PAPER_EXPANSION_EXECUTION_FRONTIER
        elif report_package_active:
            expected_frontier = SECOND_PAPER_REPORT_PACKAGE_FRONTIER
        else:
            expected_frontier = SECOND_PAPER_GENERALIZATION_FRONTIER
        for field in (
            "milestone_id",
            "status",
            "next_action_class",
            "plan_file",
        ):
            if mission_contract.get(field) != expected_frontier[field]:
                errors.append(f"second_pilot_frontier_mismatch:{field}")
        if preflight_execution_active:
            if state.get("blocked_reason") is not None:
                errors.append("second_pilot_preflight_execution_has_blocked_reason")
            if (
                state.get("born_pfeifer_table4_fresh_preflight_authorization")
                != BORN_PFEIFER_TABLE4_FRESH_PREFLIGHT_AUTHORIZATION_STATE
            ):
                errors.append("second_pilot_fresh_preflight_authorization_state_mismatch")
        elif expansion_authorization_active:
            if state.get("blocked_reason") != "born_pfeifer_table4_composite_expansion_not_authorized":
                errors.append("second_pilot_expansion_authorization_blocked_reason_mismatch")
            if (
                state.get("born_pfeifer_table4_fresh_preflight_authorization")
                != BORN_PFEIFER_TABLE4_FRESH_PREFLIGHT_CONSUMED_STATE
            ):
                errors.append("second_pilot_consumed_preflight_authorization_state_mismatch")
        elif expansion_execution_active:
            if state.get("blocked_reason") is not None:
                errors.append("second_pilot_expansion_execution_has_blocked_reason")
            if (
                state.get("born_pfeifer_table4_fresh_preflight_authorization")
                != BORN_PFEIFER_TABLE4_FRESH_PREFLIGHT_CONSUMED_STATE
            ):
                errors.append("second_pilot_expansion_execution_consumed_preflight_mismatch")
            if (
                state.get("born_pfeifer_table4_expansion_authorization")
                != BORN_PFEIFER_TABLE4_EXPANSION_AUTHORIZATION_STATE
            ):
                errors.append("second_pilot_expansion_authorization_state_mismatch")
        elif report_package_active:
            if state.get("blocked_reason") is not None:
                errors.append("second_pilot_report_package_has_blocked_reason")
            if (
                state.get("born_pfeifer_table4_fresh_preflight_authorization")
                != BORN_PFEIFER_TABLE4_FRESH_PREFLIGHT_CONSUMED_STATE
            ):
                errors.append("second_pilot_report_package_consumed_preflight_mismatch")
            if (
                state.get("born_pfeifer_table4_expansion_authorization")
                != BORN_PFEIFER_TABLE4_EXPANSION_CONSUMED_STATE
            ):
                errors.append("second_pilot_consumed_expansion_authorization_state_mismatch")
        else:
            if state.get("blocked_reason") != "born_pfeifer_table4_fresh_preflight_not_authorized":
                errors.append("second_pilot_fresh_preflight_blocked_reason_mismatch")
            if "born_pfeifer_table4_fresh_preflight_authorization" in state:
                errors.append("second_pilot_blocked_frontier_has_fresh_authorization")
        if state.get("academic_research_profile") != ACADEMIC_RESEARCH_PROFILE:
            errors.append("second_pilot_academic_profile_mismatch")
        if state.get("phase03b_authorization") != PHASE03B_DEFERRED_STATE:
            errors.append("second_pilot_phase03b_deferred_state_mismatch")
        if repair_evidence != SECOND_PAPER_GENERALIZATION_REQUIRED_EVIDENCE:
            errors.append("second_pilot_required_evidence_mismatch")
        if (
            state.get("born_pfeifer_table4_runtime_authorization")
            != BORN_PFEIFER_TABLE4_RUNTIME_AUTHORIZATION_STATE
        ):
            errors.append("second_pilot_runtime_authorization_state_mismatch")
        if (
            state.get("born_pfeifer_table4_dispatch_probe_authorization")
            != BORN_PFEIFER_TABLE4_DISPATCH_PROBE_AUTHORIZATION_STATE
        ):
            errors.append("second_pilot_dispatch_probe_authorization_state_mismatch")
        for field in ("threat_model_path", "master_program_path"):
            _validate_repo_relative_file(
                root,
                ACADEMIC_RESEARCH_PROFILE[field],
                errors,
                f"second_pilot.{field}",
            )
        if state.get("phase03b_authorization", {}).get("execution_authorized") is not False:
            errors.append("second_pilot_phase03b_execution_not_deferred")
        if state.get("phase03b_authorization", {}).get("real_run_promotion_authorized") is not False:
            errors.append("second_pilot_real_run_promotion_inferred")
        historical_manifest = load_json(
            root / BORN_PFEIFER_TABLE4_STATIC_MANIFEST, errors, root
        )
        manifest = load_json(
            root / BORN_PFEIFER_TABLE4_REPAIR_STATIC_MANIFEST, errors, root
        )
        static_validation = load_json(
            root / BORN_PFEIFER_TABLE4_REPAIR_STATIC_VALIDATION, errors, root
        )
        if historical_manifest.get("status") != "stage0_static_only_no_model_execution":
            errors.append("second_pilot_historical_static_manifest_status_mismatch")
        if manifest.get("status") != "stage0_static_only_no_model_execution":
            errors.append("second_pilot_repair_static_manifest_status_mismatch")
        if manifest.get("implementation_path") != BORN_PFEIFER_TABLE4_IMPLEMENTATION:
            errors.append("second_pilot_static_manifest_implementation_path_mismatch")
        if manifest.get("focused_test_path") != BORN_PFEIFER_TABLE4_TEST:
            errors.append("second_pilot_static_manifest_test_path_mismatch")
        for path_value, hash_field, label in (
            (
                BORN_PFEIFER_TABLE4_IMPLEMENTATION,
                "implementation_sha256",
                "second_pilot.repair_implementation",
            ),
            (
                BORN_PFEIFER_TABLE4_TEST,
                "focused_test_sha256",
                "second_pilot.repair_test",
            ),
        ):
            expected_hash = manifest.get(hash_field)
            if not isinstance(expected_hash, str):
                errors.append(f"second_pilot_static_manifest_hash_missing:{hash_field}")
            else:
                _validate_repo_relative_file_sha256(
                    root, path_value, expected_hash, errors, label
                )
        if static_validation.get("accepted") is not True:
            errors.append("second_pilot_repair_static_validation_not_accepted")
        if static_validation.get("no_model_execution") is not True:
            errors.append("second_pilot_repair_static_validation_model_execution_not_false")
        partial_manifest = load_json(
            root / BORN_PFEIFER_TABLE4_PARTIAL_MANIFEST, errors, root
        )
        if partial_manifest.get("status") != (
            "stopped_on_first_preflight_veto_no_certificate_no_expansion"
        ):
            errors.append("second_pilot_partial_preflight_status_mismatch")
        authorization = partial_manifest.get("authorization", {})
        if not isinstance(authorization, dict):
            errors.append("second_pilot_partial_preflight_authorization_not_object")
        else:
            if authorization.get("attempted_preflight_processes") != 3:
                errors.append("second_pilot_partial_preflight_attempt_count_mismatch")
            if authorization.get("attempted_expansion_processes") != 0:
                errors.append("second_pilot_partial_preflight_expansion_attempted")
        observed = partial_manifest.get("observed_scientific_evidence", {})
        if not isinstance(observed, dict) or observed.get(
            "preflight_certificate_created"
        ) is not False:
            errors.append("second_pilot_partial_preflight_certificate_state_mismatch")
        probe_manifest = load_json(
            root / BORN_PFEIFER_TABLE4_DISPATCH_PROBE_MANIFEST, errors, root
        )
        probe_result = load_json(
            root / BORN_PFEIFER_TABLE4_DISPATCH_PROBE_RESULT_PAYLOAD, errors, root
        )
        if probe_manifest.get("status") != (
            "complete_with_limits_normal_dispatch_passed_fallback_not_triggered"
        ):
            errors.append("second_pilot_dispatch_probe_manifest_status_mismatch")
        manifest_result = probe_manifest.get("result", {})
        if not isinstance(manifest_result, dict):
            errors.append("second_pilot_dispatch_probe_manifest_result_not_object")
        else:
            for field, expected in (
                ("accepted", True),
                ("process_returncode", 0),
                ("runtime_validation_accepted", True),
                ("dispatch_fallback_used", False),
                ("preflight_certificate_created", False),
                ("expansion_authorized_or_unlocked", False),
            ):
                if manifest_result.get(field) != expected:
                    errors.append(
                        f"second_pilot_dispatch_probe_manifest_result_mismatch:{field}"
                    )
        for field, expected in (
            ("accepted", True),
            ("case_id", "same_slope__ehl_calvo__strict__wage"),
            ("model_process_budget", 1),
            ("model_processes_attempted", 1),
            ("dispatch_fallback_used", False),
            ("runtime_validation_accepted", True),
            ("preflight_certificate_created", False),
            ("expansion_authorized_or_unlocked", False),
        ):
            if probe_result.get(field) != expected:
                errors.append(f"second_pilot_dispatch_probe_result_mismatch:{field}")
        for path_value, expected_hash, label in (
            (
                BORN_PFEIFER_TABLE4_DISPATCH_PROBE_MANIFEST,
                BORN_PFEIFER_TABLE4_DISPATCH_PROBE_AUTHORIZATION_STATE[
                    "result_manifest_sha256"
                ],
                "second_pilot.dispatch_probe_manifest",
            ),
            (
                BORN_PFEIFER_TABLE4_DISPATCH_PROBE_RESULT_PAYLOAD,
                BORN_PFEIFER_TABLE4_DISPATCH_PROBE_AUTHORIZATION_STATE[
                    "dispatch_probe_result_sha256"
                ],
                "second_pilot.dispatch_probe_result",
            ),
        ):
            _validate_repo_relative_file_sha256(
                root, path_value, expected_hash, errors, label
            )
        if expansion_authorization_active or expansion_execution_active or report_package_active:
            certificate = load_json(
                root / BORN_PFEIFER_TABLE4_PREFLIGHT_CERTIFICATE, errors, root
            )
            manifest_v2 = load_json(
                root / BORN_PFEIFER_TABLE4_PREFLIGHT_RUN_MANIFEST, errors, root
            )
            for field in (
                "accepted",
                "inventory_pass",
                "all_case_vetoes_pass",
                "price_wage_definition_invariants_pass",
                "fresh_repeat_determinism_pass",
                "selected_same_slope_table_cells_pass",
            ):
                if certificate.get(field) is not True:
                    errors.append(f"second_pilot_preflight_certificate_gate_mismatch:{field}")
            payloads = certificate.get("payloads", {})
            if not isinstance(payloads, dict) or {
                key: len(value) if isinstance(value, dict) else -1
                for key, value in payloads.items()
            } != {"repeat_1": 6, "repeat_2": 6}:
                errors.append("second_pilot_preflight_certificate_inventory_mismatch")
            if manifest_v2.get("status") != "accepted_paired_preflight_expansion_not_authorized":
                errors.append("second_pilot_preflight_run_manifest_status_mismatch")
            if manifest_v2.get("processes_attempted") != 12:
                errors.append("second_pilot_preflight_run_manifest_attempt_count_mismatch")
            if manifest_v2.get("processes_accepted") != 12:
                errors.append("second_pilot_preflight_run_manifest_accept_count_mismatch")
            if manifest_v2.get("authorization", {}).get("conditional_expansion_authorized") is not False:
                errors.append("second_pilot_preflight_manifest_expansion_inferred")
            for path_value, expected_hash, label in (
                (
                    BORN_PFEIFER_TABLE4_PREFLIGHT_CERTIFICATE,
                    BORN_PFEIFER_TABLE4_FRESH_PREFLIGHT_CONSUMED_STATE[
                        "preflight_certificate_sha256"
                    ],
                    "second_pilot.preflight_certificate",
                ),
                (
                    BORN_PFEIFER_TABLE4_PREFLIGHT_RUN_MANIFEST,
                    BORN_PFEIFER_TABLE4_FRESH_PREFLIGHT_CONSUMED_STATE[
                        "run_manifest_sha256"
                    ],
                    "second_pilot.preflight_run_manifest",
                ),
                (
                    BORN_PFEIFER_TABLE4_PREFLIGHT_RESULT,
                    BORN_PFEIFER_TABLE4_FRESH_PREFLIGHT_CONSUMED_STATE[
                        "result_note_sha256"
                    ],
                    "second_pilot.preflight_result",
                ),
            ):
                _validate_repo_relative_file_sha256(
                    root, path_value, expected_hash, errors, label
                )
        if report_package_active:
            full_result = load_json(
                root / BORN_PFEIFER_TABLE4_FULL_RUNTIME_RESULT, errors, root
            )
            full_manifest = load_json(
                root / BORN_PFEIFER_TABLE4_FULL_RUN_MANIFEST, errors, root
            )
            for field in (
                "primary_criterion_pass",
                "inventory_pass",
                "all_runtime_vetoes_pass",
                "preflight_certificate_accepted",
            ):
                if full_result.get(field) is not True:
                    errors.append(f"second_pilot_full_runtime_gate_mismatch:{field}")
            table = full_result.get("table4_same_slope_evaluation", {})
            if not isinstance(table, dict):
                errors.append("second_pilot_full_runtime_table_not_object")
            else:
                if table.get("row_count") != 32:
                    errors.append("second_pilot_full_runtime_table_row_count_mismatch")
                if table.get("matched_count") != 32:
                    errors.append("second_pilot_full_runtime_table_match_count_mismatch")
                if table.get("all_32_printed_cells_match") is not True:
                    errors.append("second_pilot_full_runtime_table_gate_mismatch")
            if full_result.get("definition_delta_row_count") != 80:
                errors.append("second_pilot_full_runtime_delta_count_mismatch")
            if full_manifest.get("primary_criterion_pass") is not True:
                errors.append("second_pilot_full_manifest_primary_gate_mismatch")
            if full_manifest.get("preflight_certificate_sha256") != (
                BORN_PFEIFER_TABLE4_FRESH_PREFLIGHT_CONSUMED_STATE[
                    "preflight_certificate_sha256"
                ]
            ):
                errors.append("second_pilot_full_manifest_preflight_binding_mismatch")
            for path_value, hash_key, label in (
                (
                    BORN_PFEIFER_TABLE4_FULL_RUNTIME_RESULT,
                    "runtime_result_sha256",
                    "second_pilot.full_runtime_result",
                ),
                (
                    BORN_PFEIFER_TABLE4_FULL_RUN_MANIFEST,
                    "run_manifest_sha256",
                    "second_pilot.full_run_manifest",
                ),
                (
                    BORN_PFEIFER_TABLE4_FULL_COMPARISON,
                    "same_slope_comparison_sha256",
                    "second_pilot.full_same_slope_comparison",
                ),
                (
                    BORN_PFEIFER_TABLE4_FULL_DELTAS,
                    "definition_deltas_sha256",
                    "second_pilot.full_definition_deltas",
                ),
                (
                    BORN_PFEIFER_TABLE4_FULL_RESULT_NOTE,
                    "result_note_sha256",
                    "second_pilot.full_result_note",
                ),
            ):
                _validate_repo_relative_file_sha256(
                    root,
                    path_value,
                    BORN_PFEIFER_TABLE4_EXPANSION_CONSUMED_STATE[hash_key],
                    errors,
                    label,
                )
    elif mission_contract.get("status") == "blocked":
        blocked_reason = state.get("blocked_reason")
        if not isinstance(blocked_reason, str) or not blocked_reason:
            errors.append("blocked_frontier_missing_blocked_reason")
    elif state.get("blocked_reason") is not None:
        errors.append("unblocked_frontier_has_blocked_reason")

    if state.get("status") != "active":
        errors.append("state_not_active")
    if milestones_doc.get("status") != "active":
        errors.append("milestones_not_active")

    return {
        "accepted": not errors,
        "errors": errors,
        "warnings": warnings,
        "mission_control": _path_label(mission_path, root),
        "state_file": _path_label(state_path, root),
        "milestones_file": _path_label(milestones_path, root),
        "active_milestone_id": active_id,
        "active_phase_id": state.get("active_phase"),
        "active_plan_file": state.get("active_plan_file"),
        "active_next_action_class": mission_contract.get("next_action_class"),
        "next_frontier_id": next_frontier_id,
        "milestone_count": len(milestones),
        "schema_version": "audit_replicate_controller_validation.v1",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="Repository root (tests only when overridden).")
    args = parser.parse_args(argv)
    result = validate_audit_replicate_mission_control(args.root)
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
