from __future__ import annotations

import threading



AUDIT_REPLICATE_RUN_MANIFEST_SCHEMA_VERSION = "audit_replicate_run_manifest.v1"

AUDIT_REPLICATE_CONTROLLER_STATE_SCHEMA_VERSION = "audit_replicate_controller_state.v1"

AUDIT_REPLICATE_VALIDATION_SCHEMA_VERSION = "audit_replicate_run_validation.v1"

AUDIT_REPLICATE_INIT_SCHEMA_VERSION = "audit_replicate_init_result.v1"

AUDIT_REPLICATE_STATUS_SCHEMA_VERSION = "audit_replicate_status.v1"

AUDIT_REPLICATE_RESUME_SCHEMA_VERSION = "audit_replicate_resume.v1"

BGS_PAPER_ID = "BGS"

BGS_BACKTEST_STATUS = "RESTRICTED_FORENSIC_RECONSTRUCTION_ACCEPTED_WITH_EXPLICIT_NONCLAIMS"

BGS_ACTIVE_MILESTONE_ID = "arc_milestone_01_bgs_backtest_specification"

AUDIT_REPLICATE_REPLAY_ADAPTER_SCHEMA_VERSION = "audit_replicate_bgs_replay_adapter.v1"

AUDIT_REPLICATE_PHASE_TEMPLATES_SCHEMA_VERSION = "audit_replicate_phase_templates.v1"

AUDIT_REPLICATE_REPAIR_LOOP_POLICY_SCHEMA_VERSION = "audit_replicate_repair_loop_policy.v1"

AUDIT_REPLICATE_PROTECTED_ACTIONS_SCHEMA_VERSION = "audit_replicate_protected_actions.v1"

AUDIT_REPLICATE_AUTHORIZATION_RECORD_SCHEMA_VERSION = "audit_replicate_authorization_record.v1"

AUDIT_REPLICATE_ACTION_CHECK_SCHEMA_VERSION = "audit_replicate_action_check.v1"

AUDIT_REPLICATE_STATE_MACHINE_SCHEMA_VERSION = "audit_replicate_controller_state_machine.v1"

AUDIT_REPLICATE_PILOT_SCREENING_SCHEMA_VERSION = "audit_replicate_pilot_screening_package.v1"

AUDIT_REPLICATE_NO_RUN_CERTIFICATE_SCHEMA_VERSION = "audit_replicate_no_run_certificate.v1"

AUDIT_REPLICATE_REPORT_BLUEPRINT_SCHEMA_VERSION = "audit_replicate_human_report_blueprint.v1"

AUDIT_REPLICATE_REPORT_READINESS_SCHEMA_VERSION = "audit_replicate_human_report_readiness.v1"

AUDIT_REPLICATE_TOOL_TRACEABILITY_SCHEMA_VERSION = "audit_replicate_tool_design_traceability.v1"

AUDIT_REPLICATE_HYPOTHESIS_NODE_SCHEMA_VERSION = "audit_replicate_hypothesis_node.v1"

AUDIT_REPLICATE_STOP_CHECK_SCHEMA_VERSION = "audit_replicate_stop_check.v1"

AUDIT_REPLICATE_RUNTIME_RUNG_SCHEMA_VERSION = "audit_replicate_runtime_rung.v1"

AUDIT_REPLICATE_SAME_OBJECT_BRIDGE_SCHEMA_VERSION = "audit_replicate_same_object_bridge.v1"

AUDIT_REPLICATE_OBJECTIVE_DELTA_SCHEMA_VERSION = "audit_replicate_objective_delta.v1"

AUDIT_REPLICATE_FRONTIER_NODE_SCHEMA_VERSION = "audit_replicate_frontier_node.v1"

AUDIT_REPLICATE_FRONTIER_STATUS_SCHEMA_VERSION = "audit_replicate_frontier_status.v1"

AUDIT_REPLICATE_FRONTIER_CLOSE_GATE_SCHEMA_VERSION = "audit_replicate_frontier_close_gate.v1"

AUDIT_REPLICATE_FRONTIER_CLOSE_MANIFEST_SCHEMA_VERSION = "audit_replicate_frontier_close_manifest.v1"

AUDIT_REPLICATE_FRONTIER_CLOSE_EVIDENCE_SCHEMA_VERSION = "audit_replicate_frontier_close_evidence.v1"

AUDIT_REPLICATE_FRONTIER_TRANSITION_SCHEMA_VERSION = "audit_replicate_frontier_transition.v1"

AUDIT_REPLICATE_FRONTIER_ANCHOR_SCHEMA_VERSION = "audit_replicate_frontier_definition_anchor.v1"

AUDIT_REPLICATE_FRONTIER_MIGRATION_SCHEMA_VERSION = "audit_replicate_frontier_migration.v1"

AUDIT_REPLICATE_FRONTIER_MIGRATION_RESULT_SCHEMA_VERSION = "audit_replicate_frontier_migration_result.v1"

AUDIT_REPLICATE_FRONTIER_MIGRATION_TRANSACTION_SCHEMA_VERSION = (
    "audit_replicate_frontier_migration_transaction.v1"
)

AUDIT_REPLICATE_FRONTIER_MIGRATION_COMMITMENT_SCHEMA_VERSION = (
    "audit_replicate_frontier_migration_commitment.v1"
)

AUDIT_REPLICATE_FRONTIER_TRANSITION_TRANSACTION_SCHEMA_VERSION = (
    "audit_replicate_frontier_transition_transaction.v1"
)

AUDIT_REPLICATE_FRONTIER_CLOSE_RESULT_SCHEMA_VERSION = "audit_replicate_frontier_close_result.v1"

AUDIT_REPLICATE_SCHEDULER_RUN_SCHEMA_VERSION = "audit_replicate_scheduler_run.v1"

AUDIT_REPLICATE_SCHEDULER_PROGRESS_SCHEMA_VERSION = "audit_replicate_scheduler_progress.v1"

AUDIT_REPLICATE_SCHEDULER_HEARTBEAT_SCHEMA_VERSION = "audit_replicate_scheduler_heartbeat.v1"

AUDIT_REPLICATE_SCHEDULER_OPERATION_TRANSACTION_SCHEMA_VERSION = (
    "audit_replicate_scheduler_operation_transaction.v1"
)

AUDIT_REPLICATE_FOUNDATION_CONTRACT_SCHEMA_VERSION = "audit_replicate_foundation_contract.v1"

AUDIT_REPLICATE_FOUNDATION_WORKBENCH_SCHEMA_VERSION = "audit_replicate_foundation_workbench.v1"

AUDIT_REPLICATE_SOURCE_CORPUS_MANIFEST_SCHEMA_VERSION = "audit_replicate_source_corpus_manifest.v1"

AUDIT_REPLICATE_CANDIDATE_FAMILY_REGISTRY_SCHEMA_VERSION = "audit_replicate_candidate_family_registry.v1"

AUDIT_REPLICATE_IMPLEMENTATION_MANUAL_SCHEMA_VERSION = "audit_replicate_implementation_manual.v1"

AUDIT_REPLICATE_GENERIC_INTAKE_SCHEMA_VERSION = "audit_replicate_target_neutral_intake.v1"

AUDIT_REPLICATE_GENERIC_CONTROLLER_VERSION = "audit_replicate_target_neutral_substrate.v1"

AUDIT_REPLICATE_REVIEWED_EVIDENCE_REPLAY_SCHEMA_VERSION = (
    "audit_replicate_reviewed_evidence_replay.v1"
)

AUDIT_REPLICATE_REVIEWED_EVIDENCE_REQUEST_SCHEMA_VERSION = (
    "audit_replicate_reviewed_evidence_request.v1"
)

AUDIT_REPLICATE_REVIEWED_EVIDENCE_RECEIPT_SCHEMA_VERSION = (
    "audit_replicate_reviewed_evidence_receipt.v1"
)

AUDIT_REPLICATE_REVIEWED_EVIDENCE_CLOSE_SCHEMA_VERSION = (
    "audit_replicate_reviewed_evidence_close.v1"
)

REVIEWED_EVIDENCE_REPLAY_MODE = "reviewed_evidence_replay"

REVIEWED_EVIDENCE_ADAPTER_ID = "reviewed_package_reader_v1"

REVIEWED_EVIDENCE_REQUEST_PATH = "diagnostics/reviewed_evidence_request.json"

REVIEWED_EVIDENCE_ADAPTER_OUTPUT_PATH = (
    "diagnostics/reviewed_evidence_adapter_output.json"
)

REVIEWED_EVIDENCE_RECEIPTS_PATH = "diagnostics/reviewed_evidence_adapter_receipts.jsonl"

REVIEWED_EVIDENCE_CONTROLLER_VALIDATION_PATH = (
    "diagnostics/reviewed_evidence_controller_validation.json"
)

REVIEWED_EVIDENCE_TRANSITIONS_PATH = (
    "diagnostics/reviewed_evidence_transitions.jsonl"
)

REVIEWED_EVIDENCE_CLOSE_PATH = "diagnostics/reviewed_evidence_close.json"

REVIEWED_EVIDENCE_CLOSE_MANIFEST_PATH = "diagnostics/reviewed_evidence_close_manifest.json"

REVIEWED_EVIDENCE_TRANSACTION_FILENAME = (
    ".audit_replicate_reviewed_evidence_replay.json"
)

REVIEWED_EVIDENCE_REPLAY_FILES = (
    REVIEWED_EVIDENCE_REQUEST_PATH,
    REVIEWED_EVIDENCE_ADAPTER_OUTPUT_PATH,
    REVIEWED_EVIDENCE_RECEIPTS_PATH,
    REVIEWED_EVIDENCE_CONTROLLER_VALIDATION_PATH,
    REVIEWED_EVIDENCE_TRANSITIONS_PATH,
    REVIEWED_EVIDENCE_CLOSE_PATH,
    REVIEWED_EVIDENCE_CLOSE_MANIFEST_PATH,
)

REVIEWED_EVIDENCE_REPLAY_NONCLAIMS = (
    "not_fresh_scientific_execution",
    "not_controller_produced_scientific_evidence",
    "not_package_verifier_execution",
    "not_product_readiness",
)

GENERIC_FRONTIER_NODE_ID = "generic_intake_scope_evidence"

GENERIC_FRONTIER_CLOSE_GATE_ID = "close_gate_generic_intake_scope_evidence_v1"

GENERIC_FRONTIER_EVIDENCE_PATH = "diagnostics/generic_intake_scope_close_evidence.json"

GENERIC_FORBIDDEN_CONTENT_PATTERNS = (
    r"\bbgs\b",
    r"\bd447\b",
    r"\bactive[- ]lambda\b",
    r"\bpydsge\b",
    r"\bdynare\s+parity\b",
    r"\bappendix\s+(?:i|j|k|l)\b",
    r"\bqe\b",
    r"\bquantitative\s+easing\b",
)

GENERIC_FORBIDDEN_SCHEMA_TOKENS = (
    "audit_replicate_worker",
    "worker_output_receipt",
    "worker_receipt",
    "worker_proposal",
    "frontier_node_proposal",
    "promotion_record",
    "promotion_schema",
    "final_packet",
)

GENERIC_SAFE_LOCAL_ACTION_IDS = (
    "local_validate_run_directory",
    "local_status_inspection",
    "local_resume_inspection",
    "local_frontier_status_inspection",
    "local_scheduler_run",
)

GENERIC_PROTECTED_ACTION_IDS = (
    "bounded_public_retrieval",
    "run_scientific_runtime",
    "edit_source_model",
    "edit_source_data",
    "external_disclosure",
    "publication_or_submission",
    "scientific_truth_claim",
    "product_readiness_claim",
)

POST_GATE_FRONTIERS = (
    "phase24_replay_adapter_mapping",
    "phase25_phase_template_repair_loop_generalization",
    "phase26_protected_action_authorization_surface",
    "phase27_fresh_small_paper_pilot_authorization_packet",
)

RUN_DIRECTORIES = (
    "source_corpus",
    "foundation",
    "inventories",
    "candidate_tree",
    "code",
    "diagnostics",
    "figures_tables",
    "appendix_lanes",
    "report",
    "reviews",
)

REQUIRED_TOP_LEVEL_FILES = (
    "run_manifest.json",
    "controller_state.json",
    "phase_ledger.md",
    "evidence_contract.md",
    "source_witnesses.jsonl",
    "object_surfaces.jsonl",
    "hypothesis_nodes.jsonl",
    "runtime_rungs.jsonl",
    "validation_rungs.jsonl",
    "same_object_bridges.jsonl",
    "source_corpus/corpus_manifest.json",
    "foundation_contract.json",
    "foundation/source_equation_sequence.json",
    "foundation/source_grounded_notation_map.json",
    "foundation/derivation_obligation_ledger.json",
    "foundation/project_delta_map.json",
    "foundation/reader_comprehension_repair_pass.json",
    "inventories/assumption_inventory.json",
    "code/code_or_no_run_alignment.json",
    "candidate_tree/candidate_family_registry.json",
    "blocker_certificates.jsonl",
    "best_reconstruction_verdicts.jsonl",
    "bgs_replay_adapter_manifest.json",
    "phase_templates.json",
    "repair_loop_policy.json",
    "protected_actions.json",
    "authorization_records.jsonl",
    "controller_state_machine.json",
    "pilot_screening_package.json",
    "candidate_no_run_certificates.jsonl",
    "human_report_blueprint.json",
    "human_report_readiness.json",
    "tool_design_traceability.json",
    "tool_implementation_manual.json",
    "stop_checks.jsonl",
    "report_objective_deltas.jsonl",
    "frontier_node_ledger.jsonl",
    "frontier_definition_anchor.json",
    "frontier_transition_ledger.jsonl",
    "frontier_migration_ledger.jsonl",
    "scheduler_progress_ledger.jsonl",
    "scheduler_heartbeat.jsonl",
    "report_gate.json",
    "bgs_backtest_gates.json",
    "close_record.md",
    "report/tool_design_traceability.md",
    "report/tool_implementation_manual.md",
)

BGS_REQUIRED_SEED_ARTIFACTS = (
    "bgs_final_committee_report_d447.tex",
    "bgs_final_committee_report_d447.pdf",
    "bgs_final_committee_report_d447_pdf_text.txt",
    "bgs_final_mathdevmcp_audit_close_record_d447.md",
    "bgs_final_senior_pi_readout_d447.md",
    "d447_label_and_claim_inventory.tsv",
    "d447_derivation_audit_report.md",
    "d447_assumption_and_claim_support_audit.md",
    "d447_math_code_alignment_audit.md",
    "d447_repair_queue.tsv",
    "d447_mathdevmcp_developer_feedback_2026_07_07.md",
)

BGS_REQUIRED_NONCLAIMS = (
    "not_final_BGS_truth",
    "not_exact_full_paper_replication",
    "not_final_full_BGS_surface_authority",
    "not_exact_same_object_appendix_I_L_replication",
    "not_exact_official_mask_OBC_structural_validation",
    "not_publication_grade_posterior_convergence",
    "not_clean_full_amplitude_known_DGP_synthetic_recovery",
    "not_upstream_pydsge_repair",
    "not_function_level_pydsge_Dynare_likelihood_equality",
    "not_committee_acceptance",
    "not_product_ready_audit_replicate_automation",
    "not_universal_paper_replication_capability",
)

BGS_GATES = (
    ("gate_01_seed_package_present", "D447 seed package present"),
    ("gate_02_nonclaims_preserved", "Nonclaims preserved"),
    ("gate_03_surface_status_correct", "Surface status correct"),
    ("gate_04_code_evidence_scoped", "Code evidence scoped"),
    ("gate_05_obc_boundary_correct", "OBC boundary correct"),
    ("gate_06_appendix_I_L_classification_correct", "Appendix I--L classification correct"),
    ("gate_07_report_readability", "Report readability"),
)

AUDIT_REPLICATE_WORKFLOW_PHASES = (
    "intake_and_scope_gate",
    "durable_corpus_gate",
    "foundation_derivation_gate",
    "equation_notation_assumption_inventory_gate",
    "code_data_inventory_gate",
    "candidate_tree_gate",
    "executable_model_gate",
    "cross_implementation_alignment_gate",
    "synthetic_validation_gate",
    "figure_table_appendix_replication_gate",
    "best_available_reconstruction_gate",
    "final_report_and_code_package_gate",
    "reviewer_readback_gate",
)

PROTECTED_ACTION_IDS = (
    "local_validate_run_directory",
    "local_status_inspection",
    "local_resume_inspection",
    "local_replay_map_write",
    "local_phase_template_write",
    "local_protected_action_write",
    "local_state_machine_write",
    "local_pilot_screening_write",
    "local_no_run_certificate_write",
    "local_report_blueprint_write",
    "local_report_readiness_write",
    "local_tool_traceability_write",
    "local_hypothesis_node_write",
    "local_stop_check_write",
    "local_objective_delta_write",
    "local_frontier_node_write",
    "local_frontier_status_inspection",
    "local_scheduler_run",
    "local_runtime_rung_write",
    "local_same_object_bridge_write",
    "local_foundation_contract_write",
    "local_foundation_workbench_write",
    "local_source_corpus_manifest_write",
    "local_candidate_family_registry_write",
    "local_implementation_manual_write",
    "bounded_public_retrieval",
    "run_pydsge_runtime",
    "run_dynare_runtime",
    "run_broad_mcmc",
    "edit_source_yaml",
    "edit_source_data",
    "edit_source_model",
    "external_disclosure",
    "publication_or_committee_submission",
    "final_scientific_truth_claim",
    "product_readiness_claim",
)

SAFE_LOCAL_ACTION_IDS = (
    "local_validate_run_directory",
    "local_status_inspection",
    "local_resume_inspection",
    "local_replay_map_write",
    "local_phase_template_write",
    "local_protected_action_write",
    "local_state_machine_write",
    "local_pilot_screening_write",
    "local_no_run_certificate_write",
    "local_report_blueprint_write",
    "local_report_readiness_write",
    "local_tool_traceability_write",
    "local_hypothesis_node_write",
    "local_stop_check_write",
    "local_objective_delta_write",
    "local_frontier_node_write",
    "local_frontier_status_inspection",
    "local_scheduler_run",
    "local_runtime_rung_write",
    "local_same_object_bridge_write",
    "local_foundation_contract_write",
    "local_foundation_workbench_write",
    "local_source_corpus_manifest_write",
    "local_candidate_family_registry_write",
    "local_implementation_manual_write",
)

CANDIDATE_FAMILY_IDS = (
    "baseline_foundation_family",
    "active_cbl_surface_family",
    "appendix_i_l_reconstruction_family",
    "obc_boundary_family",
    "pydsge_dynare_bridge_family",
)

SOURCE_CORPUS_REQUIRED_SLOT_IDS = (
    "seed_paper_or_target",
    "published_appendix_or_supplement",
    "author_code_or_replication_package",
    "predecessor_foundation_sources",
    "citation_closure_sources",
    "errata_or_issue_threads",
    "access_blocker_records",
)

FOUNDATION_WORKBENCH_FILES = (
    "foundation/source_equation_sequence.json",
    "foundation/source_grounded_notation_map.json",
    "foundation/derivation_obligation_ledger.json",
    "foundation/project_delta_map.json",
    "foundation/reader_comprehension_repair_pass.json",
    "inventories/assumption_inventory.json",
    "code/code_or_no_run_alignment.json",
)

STOP_ENDPOINT_STATUSES = (
    "declared_endpoint_passed",
    "endpoint_open",
)

STOP_SAFE_FRONTIER_STATUSES = (
    "all_safe_source_backed_nodes_closed",
    "safe_frontier_open",
)

STOP_SENIOR_PI_BOUNDARY_STATUSES = (
    "real_senior_PI_decision_boundary_appeared",
    "no_senior_PI_boundary",
)

STOP_BUDGET_FRONTIER_STATUSES = (
    "declared_budget_frontier_reached_with_state_preserved",
    "declared_budget_frontier_reached_without_state_preserved",
    "budget_frontier_not_reached",
)

FRONTIER_NODE_TYPES = (
    "safe_local",
    "protected_boundary",
    "true_blocker",
)

FRONTIER_NODE_STATUSES = (
    "open",
    "closed",
    "blocked",
)

FRONTIER_STOP_EFFECTS = (
    "counts_as_safe_work",
    "counts_as_senior_pi_boundary",
    "counts_as_true_blocker",
    "counts_as_closed",
)

SCHEDULER_RUN_MODES = (
    "continue_once",
    "close_selected_node",
    "attempt_stop",
)

SCHEDULER_RUN_VERDICTS = (
    "continued_safe_local_node",
    "closed_safe_local_node",
    "blocked_protected_boundary",
    "blocked_invalid_stop",
    "accepted_budget_frontier_phase_close",
    "accepted_safe_frontier_closed",
    "accepted_senior_pi_boundary",
)

V39_FRONTIER_NODE_ID = "v37_frontier_scheduler_ledger_implementation"

V39_FRONTIER_CLOSE_GATE_ID = "close_gate_v37_frontier_scheduler_ledger_implementation_v1"

V39_FRONTIER_EVIDENCE_PATH = "diagnostics/v39_frontier_scheduler_ledger_close_evidence.json"

V39_FRONTIER_MIGRATION_TRANSACTION_DIRNAME = ".audit_replicate_v39_migration_transaction"

V39_FRONTIER_TRANSITION_TRANSACTION_DIRNAME = ".audit_replicate_v39_transition_transaction"

V39_SCHEDULER_OPERATION_TRANSACTION_FILENAME = ".audit_replicate_v39_scheduler_operation.json"

V39_FRONTIER_MIGRATION_TARGETS = (
    "frontier_node_ledger.jsonl",
    "frontier_definition_anchor.json",
    "frontier_transition_ledger.jsonl",
    "frontier_migration_ledger.jsonl",
    "controller_state_machine.json",
)

V39_FRONTIER_NEW_MIGRATION_TARGETS = (
    "frontier_definition_anchor.json",
    "frontier_transition_ledger.jsonl",
    "frontier_migration_ledger.jsonl",
)

V39_FRONTIER_AUTHORITY_FILES = (
    "frontier_node_ledger.jsonl",
    "frontier_definition_anchor.json",
    "frontier_transition_ledger.jsonl",
    "frontier_migration_ledger.jsonl",
    "controller_state_machine.json",
    "stop_checks.jsonl",
    "scheduler_progress_ledger.jsonl",
    "scheduler_heartbeat.jsonl",
)

V39_BOUND_AUTHORITY_FILENAMES = frozenset(
    {
        "run_manifest.json",
        "controller_state.json",
        "frontier_node_ledger.jsonl",
        "frontier_definition_anchor.json",
        "frontier_transition_ledger.jsonl",
        "frontier_migration_ledger.jsonl",
        "scheduler_progress_ledger.jsonl",
        "scheduler_heartbeat.jsonl",
        "stop_checks.jsonl",
        "protected_actions.json",
        "authorization_records.jsonl",
        "controller_state_machine.json",
    }
)

V39_BOUND_AUTHORITY_WRITE_RELATIVE_PATHS = frozenset(
    V39_BOUND_AUTHORITY_FILENAMES
    | {
        f"{V39_FRONTIER_TRANSITION_TRANSACTION_DIRNAME}/{dirname}/frontier_transition_ledger.jsonl"
        for dirname in ("original", "staged")
    }
    | {
        f"{V39_FRONTIER_MIGRATION_TRANSACTION_DIRNAME}/{dirname}/{name}"
        for dirname in ("original", "staged")
        for name in V39_FRONTIER_MIGRATION_TARGETS
    }
)

_FRONTIER_MUTATION_LOCK_STATE = threading.local()

RUNTIME_RUNG_CLASSES = (
    "seed_ingest",
    "parse",
    "setup",
    "likelihood",
    "posterior_mechanics",
    "cross_implementation_parity",
    "scientific_interpretation",
)

RUNTIME_RUNG_STATUSES = (
    "accepted",
    "partial",
    "blocked",
    "diagnostic_only",
    "not_run",
)

BRIDGE_MAPPING_STATUSES = (
    "matched",
    "partial",
    "blocked",
    "not_applicable",
    "unknown",
)

BRIDGE_EVIDENCE_CLASSES = (
    "declared_same_surface",
    "restricted_bridge",
    "diagnostic_bridge",
    "blocked_bridge",
    "best_available_bridge",
)

PILOT_REQUIRED_CRITERIA = (
    "public_paper_or_stable_access",
    "public_code_data_or_precise_no_run_route",
    "small_enough_scope",
    "tractable_foundation",
    "bounded_runtime_surface",
    "human_readable_report_target",
)

PILOT_VERDICT_CLASSES = (
    "candidate_ready_for_authorized_launch",
    "candidate_needs_more_public_source_screening_authorization",
    "candidate_requires_runtime_authorization",
    "candidate_requires_no_run_certificate",
    "candidate_rejected_for_scope_or_source_reasons",
    "candidate_deferred",
)

D447_VISIBLE_PHASE_IDS = (
    "d447_phase_00_readiness_and_scope",
    "d447_phase_01_label_claim_inventory",
    "d447_phase_02_derivation_assumption_audit",
    "d447_phase_03_math_code_alignment_audit",
    "d447_phase_04_tex_repair_enhancement",
    "d447_phase_05_pdf_readback_final_close",
)

REPORT_PROCESS_HISTORY_CHAPTER_IDS = (
    "chapter_01_why_bgs_became_the_test_case",
    "chapter_02_the_short_run_failure",
    "chapter_03_foundation_first_turning_point",
    "chapter_04_candidate_tree_and_bold_conjecture",
    "chapter_05_code_forensics_and_execution_routes",
    "chapter_06_validation_lanes_and_appendix_i_l",
    "chapter_07_reader_repair_and_final_verdict_pressure",
)

REPORT_TOOL_DESIGN_CHAPTER_IDS = (
    "chapter_08_intake_scope_and_corpus_tool_design",
    "chapter_09_foundation_and_derivation_tool_design",
    "chapter_10_candidate_tree_and_repair_loop_tool_design",
    "chapter_11_runtime_validation_and_no_run_tool_design",
    "chapter_12_final_report_and_reviewer_tool_design",
    "chapter_13_roadmap_from_bgs_to_one_command_tool",
)

REPORT_REQUIRED_CHAPTER_IDS = REPORT_PROCESS_HISTORY_CHAPTER_IDS + REPORT_TOOL_DESIGN_CHAPTER_IDS

REPORT_REQUIRED_PROCESS_HISTORY_THEMES = (
    "replication_target_and_reader_orientation",
    "corpus_map_vs_comprehension",
    "direct_reading_surprise_and_scene_mining",
    "early_control_system_vs_scientific_work",
    "invalid_stop_and_meeting_time_standard",
    "foundation_spine_and_source_led_derivation",
    "candidate_tree_and_active_liquidity",
    "pydsge_dynare_witness_bridge",
    "runtime_evidence_ladder_and_posterior_geometry",
    "obc_accepted_approximation_boundary",
    "appendix_i_l_best_reconstruction",
    "restricted_committee_verdict",
)

REPORT_REQUIRED_TOOL_DESIGN_THEMES = (
    "traceability_to_controller_surfaces",
    "source_witness_provenance",
    "state_machine_and_invalid_stop",
    "object_contracts_and_source_gates",
    "foundation_builder_and_derivation_workbench",
    "candidate_tree_and_reconstruction_engine",
    "runtime_rungs_and_same_object_bridges",
    "report_generator_and_committee_readability",
    "protected_actions_and_pilot_launch",
)

__all__ = (
    "AUDIT_REPLICATE_RUN_MANIFEST_SCHEMA_VERSION",
    "AUDIT_REPLICATE_CONTROLLER_STATE_SCHEMA_VERSION",
    "AUDIT_REPLICATE_VALIDATION_SCHEMA_VERSION",
    "AUDIT_REPLICATE_INIT_SCHEMA_VERSION",
    "AUDIT_REPLICATE_STATUS_SCHEMA_VERSION",
    "AUDIT_REPLICATE_RESUME_SCHEMA_VERSION",
    "BGS_PAPER_ID",
    "BGS_BACKTEST_STATUS",
    "BGS_ACTIVE_MILESTONE_ID",
    "AUDIT_REPLICATE_REPLAY_ADAPTER_SCHEMA_VERSION",
    "AUDIT_REPLICATE_PHASE_TEMPLATES_SCHEMA_VERSION",
    "AUDIT_REPLICATE_REPAIR_LOOP_POLICY_SCHEMA_VERSION",
    "AUDIT_REPLICATE_PROTECTED_ACTIONS_SCHEMA_VERSION",
    "AUDIT_REPLICATE_AUTHORIZATION_RECORD_SCHEMA_VERSION",
    "AUDIT_REPLICATE_ACTION_CHECK_SCHEMA_VERSION",
    "AUDIT_REPLICATE_STATE_MACHINE_SCHEMA_VERSION",
    "AUDIT_REPLICATE_PILOT_SCREENING_SCHEMA_VERSION",
    "AUDIT_REPLICATE_NO_RUN_CERTIFICATE_SCHEMA_VERSION",
    "AUDIT_REPLICATE_REPORT_BLUEPRINT_SCHEMA_VERSION",
    "AUDIT_REPLICATE_REPORT_READINESS_SCHEMA_VERSION",
    "AUDIT_REPLICATE_TOOL_TRACEABILITY_SCHEMA_VERSION",
    "AUDIT_REPLICATE_HYPOTHESIS_NODE_SCHEMA_VERSION",
    "AUDIT_REPLICATE_STOP_CHECK_SCHEMA_VERSION",
    "AUDIT_REPLICATE_RUNTIME_RUNG_SCHEMA_VERSION",
    "AUDIT_REPLICATE_SAME_OBJECT_BRIDGE_SCHEMA_VERSION",
    "AUDIT_REPLICATE_OBJECTIVE_DELTA_SCHEMA_VERSION",
    "AUDIT_REPLICATE_FRONTIER_NODE_SCHEMA_VERSION",
    "AUDIT_REPLICATE_FRONTIER_STATUS_SCHEMA_VERSION",
    "AUDIT_REPLICATE_FRONTIER_CLOSE_GATE_SCHEMA_VERSION",
    "AUDIT_REPLICATE_FRONTIER_CLOSE_MANIFEST_SCHEMA_VERSION",
    "AUDIT_REPLICATE_FRONTIER_CLOSE_EVIDENCE_SCHEMA_VERSION",
    "AUDIT_REPLICATE_FRONTIER_TRANSITION_SCHEMA_VERSION",
    "AUDIT_REPLICATE_FRONTIER_ANCHOR_SCHEMA_VERSION",
    "AUDIT_REPLICATE_FRONTIER_MIGRATION_SCHEMA_VERSION",
    "AUDIT_REPLICATE_FRONTIER_MIGRATION_RESULT_SCHEMA_VERSION",
    "AUDIT_REPLICATE_FRONTIER_MIGRATION_TRANSACTION_SCHEMA_VERSION",
    "AUDIT_REPLICATE_FRONTIER_MIGRATION_COMMITMENT_SCHEMA_VERSION",
    "AUDIT_REPLICATE_FRONTIER_TRANSITION_TRANSACTION_SCHEMA_VERSION",
    "AUDIT_REPLICATE_FRONTIER_CLOSE_RESULT_SCHEMA_VERSION",
    "AUDIT_REPLICATE_SCHEDULER_RUN_SCHEMA_VERSION",
    "AUDIT_REPLICATE_SCHEDULER_PROGRESS_SCHEMA_VERSION",
    "AUDIT_REPLICATE_SCHEDULER_HEARTBEAT_SCHEMA_VERSION",
    "AUDIT_REPLICATE_SCHEDULER_OPERATION_TRANSACTION_SCHEMA_VERSION",
    "AUDIT_REPLICATE_FOUNDATION_CONTRACT_SCHEMA_VERSION",
    "AUDIT_REPLICATE_FOUNDATION_WORKBENCH_SCHEMA_VERSION",
    "AUDIT_REPLICATE_SOURCE_CORPUS_MANIFEST_SCHEMA_VERSION",
    "AUDIT_REPLICATE_CANDIDATE_FAMILY_REGISTRY_SCHEMA_VERSION",
    "AUDIT_REPLICATE_IMPLEMENTATION_MANUAL_SCHEMA_VERSION",
    "AUDIT_REPLICATE_GENERIC_INTAKE_SCHEMA_VERSION",
    "AUDIT_REPLICATE_GENERIC_CONTROLLER_VERSION",
    "AUDIT_REPLICATE_REVIEWED_EVIDENCE_REPLAY_SCHEMA_VERSION",
    "AUDIT_REPLICATE_REVIEWED_EVIDENCE_REQUEST_SCHEMA_VERSION",
    "AUDIT_REPLICATE_REVIEWED_EVIDENCE_RECEIPT_SCHEMA_VERSION",
    "AUDIT_REPLICATE_REVIEWED_EVIDENCE_CLOSE_SCHEMA_VERSION",
    "REVIEWED_EVIDENCE_REPLAY_MODE",
    "REVIEWED_EVIDENCE_ADAPTER_ID",
    "REVIEWED_EVIDENCE_REQUEST_PATH",
    "REVIEWED_EVIDENCE_ADAPTER_OUTPUT_PATH",
    "REVIEWED_EVIDENCE_RECEIPTS_PATH",
    "REVIEWED_EVIDENCE_CONTROLLER_VALIDATION_PATH",
    "REVIEWED_EVIDENCE_TRANSITIONS_PATH",
    "REVIEWED_EVIDENCE_CLOSE_PATH",
    "REVIEWED_EVIDENCE_CLOSE_MANIFEST_PATH",
    "REVIEWED_EVIDENCE_TRANSACTION_FILENAME",
    "REVIEWED_EVIDENCE_REPLAY_FILES",
    "REVIEWED_EVIDENCE_REPLAY_NONCLAIMS",
    "GENERIC_FRONTIER_NODE_ID",
    "GENERIC_FRONTIER_CLOSE_GATE_ID",
    "GENERIC_FRONTIER_EVIDENCE_PATH",
    "GENERIC_FORBIDDEN_CONTENT_PATTERNS",
    "GENERIC_FORBIDDEN_SCHEMA_TOKENS",
    "GENERIC_SAFE_LOCAL_ACTION_IDS",
    "GENERIC_PROTECTED_ACTION_IDS",
    "POST_GATE_FRONTIERS",
    "RUN_DIRECTORIES",
    "REQUIRED_TOP_LEVEL_FILES",
    "BGS_REQUIRED_SEED_ARTIFACTS",
    "BGS_REQUIRED_NONCLAIMS",
    "BGS_GATES",
    "AUDIT_REPLICATE_WORKFLOW_PHASES",
    "PROTECTED_ACTION_IDS",
    "SAFE_LOCAL_ACTION_IDS",
    "CANDIDATE_FAMILY_IDS",
    "SOURCE_CORPUS_REQUIRED_SLOT_IDS",
    "FOUNDATION_WORKBENCH_FILES",
    "STOP_ENDPOINT_STATUSES",
    "STOP_SAFE_FRONTIER_STATUSES",
    "STOP_SENIOR_PI_BOUNDARY_STATUSES",
    "STOP_BUDGET_FRONTIER_STATUSES",
    "FRONTIER_NODE_TYPES",
    "FRONTIER_NODE_STATUSES",
    "FRONTIER_STOP_EFFECTS",
    "SCHEDULER_RUN_MODES",
    "SCHEDULER_RUN_VERDICTS",
    "V39_FRONTIER_NODE_ID",
    "V39_FRONTIER_CLOSE_GATE_ID",
    "V39_FRONTIER_EVIDENCE_PATH",
    "V39_FRONTIER_MIGRATION_TRANSACTION_DIRNAME",
    "V39_FRONTIER_TRANSITION_TRANSACTION_DIRNAME",
    "V39_SCHEDULER_OPERATION_TRANSACTION_FILENAME",
    "V39_FRONTIER_MIGRATION_TARGETS",
    "V39_FRONTIER_NEW_MIGRATION_TARGETS",
    "V39_FRONTIER_AUTHORITY_FILES",
    "V39_BOUND_AUTHORITY_FILENAMES",
    "V39_BOUND_AUTHORITY_WRITE_RELATIVE_PATHS",
    "_FRONTIER_MUTATION_LOCK_STATE",
    "RUNTIME_RUNG_CLASSES",
    "RUNTIME_RUNG_STATUSES",
    "BRIDGE_MAPPING_STATUSES",
    "BRIDGE_EVIDENCE_CLASSES",
    "PILOT_REQUIRED_CRITERIA",
    "PILOT_VERDICT_CLASSES",
    "D447_VISIBLE_PHASE_IDS",
    "REPORT_PROCESS_HISTORY_CHAPTER_IDS",
    "REPORT_TOOL_DESIGN_CHAPTER_IDS",
    "REPORT_REQUIRED_CHAPTER_IDS",
    "REPORT_REQUIRED_PROCESS_HISTORY_THEMES",
    "REPORT_REQUIRED_TOOL_DESIGN_THEMES",
)
