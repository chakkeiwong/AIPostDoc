from __future__ import annotations

from pathlib import Path
from typing import Any


from aipostdoc.audit.legacy.constants import (
    AUDIT_REPLICATE_AUTHORIZATION_RECORD_SCHEMA_VERSION,
    AUDIT_REPLICATE_FOUNDATION_CONTRACT_SCHEMA_VERSION,
    AUDIT_REPLICATE_FOUNDATION_WORKBENCH_SCHEMA_VERSION,
    AUDIT_REPLICATE_NO_RUN_CERTIFICATE_SCHEMA_VERSION,
    AUDIT_REPLICATE_PHASE_TEMPLATES_SCHEMA_VERSION,
    AUDIT_REPLICATE_PILOT_SCREENING_SCHEMA_VERSION,
    AUDIT_REPLICATE_PROTECTED_ACTIONS_SCHEMA_VERSION,
    AUDIT_REPLICATE_REPAIR_LOOP_POLICY_SCHEMA_VERSION,
    AUDIT_REPLICATE_REPLAY_ADAPTER_SCHEMA_VERSION,
    AUDIT_REPLICATE_RUNTIME_RUNG_SCHEMA_VERSION,
    AUDIT_REPLICATE_SAME_OBJECT_BRIDGE_SCHEMA_VERSION,
    AUDIT_REPLICATE_STATE_MACHINE_SCHEMA_VERSION,
    AUDIT_REPLICATE_WORKFLOW_PHASES,
    BGS_BACKTEST_STATUS,
    BGS_GATES,
    BGS_PAPER_ID,
    BGS_REQUIRED_NONCLAIMS,
    PILOT_VERDICT_CLASSES,
    PROTECTED_ACTION_IDS,
    SAFE_LOCAL_ACTION_IDS,
)


def _runtime_rung_records() -> list[dict[str, Any]]:
    return [
        _runtime_rung_payload(
            rung_id="bgs_replay_seed_ingest",
            rung_class="seed_ingest",
            object_id="bgs_restricted_active_lambda_paper_shadow",
            implementation="audit_replicate_skeleton",
            route="D447 seed package ingest",
            status="accepted",
            primary_criterion="Required D447 seed artifacts are present and hashed.",
            veto_diagnostics=["missing_seed_artifact", "missing_nonclaim_boundary"],
            explanatory_diagnostics=["seed_artifact_count", "source_witness_hashes"],
            allowed_claim="D447 evidence can be organized for replay/backtest.",
            forbidden_claim="Fresh runtime or model execution has occurred.",
            next_action="Proceed only to local replay/backtest or authorized runtime/no-run gates.",
        )
    ]



def _runtime_rung_payload(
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
    return {
        "schema_version": AUDIT_REPLICATE_RUNTIME_RUNG_SCHEMA_VERSION,
        "rung_id": rung_id,
        "rung_class": rung_class,
        "object_id": object_id,
        "implementation": implementation,
        "route": route,
        "status": status,
        "primary_criterion": primary_criterion,
        "veto_diagnostics": veto_diagnostics,
        "explanatory_diagnostics": explanatory_diagnostics,
        "allowed_claim": allowed_claim,
        "forbidden_claim": forbidden_claim,
        "next_action": next_action,
        "artifact_mode": "local_runtime_rung_record_not_runtime_execution",
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def _validation_rung_records() -> list[dict[str, Any]]:
    return [
        {
            "validation_id": "d447_same_surface_likelihood_parity_scope",
            "object_id": "bgs_restricted_active_lambda_paper_shadow",
            "validation_class": "same_surface_likelihood_parity",
            "result": "scoped_positive_from_D447",
            "what_pass_allows": "restricted implementation-parity discussion",
            "what_pass_does_not_allow": "function-level likelihood equality or final BGS truth",
        },
        {
            "validation_id": "d447_obc_boundary_scope",
            "object_id": "bgs_restricted_active_lambda_paper_shadow",
            "validation_class": "accepted_method_approximation",
            "result": "accepted_boundary_from_D447",
            "what_pass_allows": "accepted lower-bound approximation language",
            "what_pass_does_not_allow": "exact official-mask structural validation",
        },
    ]



def _same_object_bridge_records() -> list[dict[str, Any]]:
    return [
        _same_object_bridge_payload(
            bridge_id="d447_restricted_active_lambda_pydsge_dynare_bridge",
            object_id="bgs_restricted_active_lambda_paper_shadow",
            left_implementation="package-local pydsge restricted surface evidence",
            right_implementation="package-local Dynare restricted surface evidence",
            parameter_mapping_status="partial",
            data_mapping_status="partial",
            observable_mapping_status="partial",
            evidence_class="restricted_bridge",
            bridge_status="partial",
            allowed_claim="D447 can discuss scoped same-surface bridge evidence for the declared restricted object.",
            forbidden_claim="No function-level likelihood equality, exact full-paper replication, or final BGS truth is established.",
            next_action="Use explicit bridge records before interpreting residual, likelihood, parity, or scientific claims.",
        )
    ]



def _same_object_bridge_payload(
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
    return {
        "schema_version": AUDIT_REPLICATE_SAME_OBJECT_BRIDGE_SCHEMA_VERSION,
        "bridge_id": bridge_id,
        "object_id": object_id,
        "left_implementation": left_implementation,
        "right_implementation": right_implementation,
        "parameter_mapping_status": parameter_mapping_status,
        "data_mapping_status": data_mapping_status,
        "observable_mapping_status": observable_mapping_status,
        "evidence_class": evidence_class,
        "bridge_status": bridge_status,
        "allowed_claim": allowed_claim,
        "forbidden_claim": forbidden_claim,
        "next_action": next_action,
        "artifact_mode": "local_same_object_bridge_record_not_parity_execution",
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def _foundation_contract_payload() -> dict[str, Any]:
    return {
        "schema_version": AUDIT_REPLICATE_FOUNDATION_CONTRACT_SCHEMA_VERSION,
        "paper_id": BGS_PAPER_ID,
        "contract_status": "local_foundation_contract_not_foundation_generation",
        "source_design_artifacts": [
            "bgs_replication_bumpy_ride_monograph_v15",
            "phase47_foundation_contract_hardening_subplan",
        ],
        "foundation_gate": {
            "gate_id": "foundation_derivation_gate",
            "gate_status": "contract_required_before_debugging",
            "must_precede": [
                "candidate_tree_gate",
                "executable_model_gate",
                "cross_implementation_alignment_gate",
                "figure_table_appendix_replication_gate",
                "best_available_reconstruction_gate",
                "final_report_and_code_package_gate",
            ],
            "allowed_claim": "A run may proceed to later gates only after the selected foundation route and derivation obligations are explicit.",
            "forbidden_claim": "The contract does not generate a foundation chapter, equation inventory, code alignment, or final scientific truth.",
        },
        "selected_foundation_roles": [
            {
                "role_id": "primary_canonical_model",
                "status": "required_or_no_run_certificate",
                "description": "Closest canonical paper, textbook, or model that controls notation and equation order.",
            },
            {
                "role_id": "predecessor_or_extension_sources",
                "status": "required_when_project_variation_depends_on_them",
                "description": "Sources needed for solution method, ZLB/OBC/QE, estimation, or code lineage.",
            },
            {
                "role_id": "executable_baseline_or_no_run_certificate",
                "status": "required_when_code_is_relevant",
                "description": "Working .mod/code baseline, or a precise no-code/no-run certificate.",
            },
        ],
        "required_obligations": [
            "durable_source_corpus_manifest",
            "source_equation_sequence",
            "source_grounded_notation_map",
            "derivation_obligation_ledger",
            "assumption_inventory",
            "code_or_no_run_alignment",
            "project_delta_map",
            "reader_comprehension_repair_pass",
            "nonclaim_boundary_preserved",
        ],
        "obligation_artifact_map": {
            "durable_source_corpus_manifest": ["source_witnesses.jsonl", "source_corpus/"],
            "source_equation_sequence": ["foundation/", "inventories/"],
            "source_grounded_notation_map": ["foundation/", "inventories/"],
            "derivation_obligation_ledger": ["foundation/", "inventories/"],
            "assumption_inventory": ["inventories/"],
            "code_or_no_run_alignment": ["code/", "runtime_rungs.jsonl", "candidate_no_run_certificates.jsonl"],
            "project_delta_map": ["candidate_tree/", "hypothesis_nodes.jsonl", "best_reconstruction_verdicts.jsonl"],
            "reader_comprehension_repair_pass": ["report/", "reviews/"],
            "nonclaim_boundary_preserved": ["run_manifest.json", "controller_state.json", "report_gate.json"],
        },
        "forbidden_shortcuts": [
            "broad_debugging_before_foundation",
            "synthetic_foundation_without_source_sequence",
            "artifact_synthesis_before_foundation",
            "paper_error_claim_before_source_derivation",
            "code_or_author_package_treated_as_oracle",
            "row_count_or_page_count_treated_as_derivation_progress",
            "final_truth_or_product_claim_from_contract",
        ],
        "early_diagnostics": [
            "validate_foundation_contract",
            "validate_foundation_workbench_scaffolds",
            "check_selected_foundation_roles_present",
            "check_obligation_artifact_map_present",
            "check_forbidden_shortcuts_preserved",
            "check_nonclaim_boundary_preserved",
        ],
        "allowed_next_actions": [
            "write_local_foundation_workbench_scaffold",
            "write_source_led_foundation_artifacts_after_target_authorized",
            "write_precise_no_run_certificate_if_foundation_route_blocked",
            "expand_hypothesis_nodes_only_after_foundation_or_explicit_delta_gap",
        ],
        "blocked_without_extra_authorization": [
            "bounded_public_retrieval",
            "run_dynare_runtime",
            "run_pydsge_runtime",
            "run_broad_mcmc",
            "edit_source_yaml",
            "edit_source_data",
            "edit_source_model",
        ],
        "artifact_mode": "local_contract_surface_not_foundation_generation",
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def _write_foundation_workbench_files(run_dir: Path) -> dict[str, dict[str, Any]]:
    from aipostdoc.audit.legacy.storage import _write_json
    payloads = _foundation_workbench_payloads()
    for relative_path, payload in payloads.items():
        _write_json(run_dir / relative_path, payload)
    return payloads



def _foundation_workbench_payloads() -> dict[str, dict[str, Any]]:
    common = {
        "schema_version": AUDIT_REPLICATE_FOUNDATION_WORKBENCH_SCHEMA_VERSION,
        "paper_id": BGS_PAPER_ID,
        "workbench_status": "local_scaffold_only_not_source_derived_foundation",
        "foundation_contract_dependency": "foundation_contract.json",
        "artifact_mode": "local_foundation_workbench_scaffold_not_derivation",
        "allowed_claim": "This file provides typed slots for future source-led foundation work.",
        "forbidden_claim": (
            "This scaffold does not extract equations, harmonize notation, derive the model, "
            "validate code, run diagnostics, or establish final scientific truth."
        ),
        "required_future_action": "Fill only after source/code evidence is inspected and cited.",
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }
    return {
        "foundation/source_equation_sequence.json": {
            **common,
            "workbench_id": "source_equation_sequence",
            "obligation_id": "source_equation_sequence",
            "entry_status": "empty_pending_source_reading",
            "required_entry_fields": [
                "source_equation_id",
                "source_id",
                "source_location",
                "source_display",
                "local_equation_label",
                "notation_ids",
                "derivation_obligation_ids",
                "code_alignment_id",
                "include_in_reader_chapter",
                "not_padding_verdict",
            ],
            "entries": [],
            "veto_if_filled_without": [
                "source_id",
                "exact_source_location",
                "derivation_obligation_id",
                "nonclaim_boundary",
            ],
        },
        "foundation/source_grounded_notation_map.json": {
            **common,
            "workbench_id": "source_grounded_notation_map",
            "obligation_id": "source_grounded_notation_map",
            "entry_status": "empty_pending_source_reading",
            "required_entry_fields": [
                "notation_id",
                "symbol",
                "source_id",
                "source_location",
                "meaning",
                "local_normalized_symbol",
                "conflict_status",
                "reader_explanation_needed",
            ],
            "entries": [],
            "veto_if_filled_without": ["source_id", "meaning", "conflict_status"],
        },
        "foundation/derivation_obligation_ledger.json": {
            **common,
            "workbench_id": "derivation_obligation_ledger",
            "obligation_id": "derivation_obligation_ledger",
            "entry_status": "empty_pending_source_reading",
            "required_entry_fields": [
                "derivation_obligation_id",
                "source_equation_id",
                "obligation_type",
                "hidden_step",
                "local_derivation_status",
                "reader_confusion_risk",
                "blocking_downstream_claim",
                "falsifier_or_check",
            ],
            "entries": [],
            "veto_if_filled_without": ["source_equation_id", "hidden_step", "falsifier_or_check"],
        },
        "foundation/project_delta_map.json": {
            **common,
            "workbench_id": "project_delta_map",
            "obligation_id": "project_delta_map",
            "entry_status": "empty_pending_foundation_mapping",
            "required_entry_fields": [
                "delta_id",
                "foundation_source_equation_id",
                "project_claim_or_equation",
                "delta_type",
                "source_support",
                "code_support",
                "candidate_nodes",
                "remaining_discrepancy",
                "best_available_reconstruction_status",
            ],
            "entries": [],
            "veto_if_filled_without": ["foundation_source_equation_id", "source_support", "remaining_discrepancy"],
        },
        "foundation/reader_comprehension_repair_pass.json": {
            **common,
            "workbench_id": "reader_comprehension_repair_pass",
            "obligation_id": "reader_comprehension_repair_pass",
            "entry_status": "empty_pending_rendered_reader_review",
            "required_entry_fields": [
                "repair_id",
                "chapter_or_section",
                "reader_persona",
                "confusion_point",
                "source_context_needed",
                "planned_tex_repair",
                "rendered_check",
                "status",
            ],
            "entries": [],
            "veto_if_filled_without": ["reader_persona", "confusion_point", "planned_tex_repair"],
        },
        "inventories/assumption_inventory.json": {
            **common,
            "workbench_id": "assumption_inventory",
            "obligation_id": "assumption_inventory",
            "entry_status": "empty_pending_source_reading",
            "required_entry_fields": [
                "assumption_id",
                "source_id",
                "source_location",
                "assumption_text_or_formula",
                "model_block",
                "used_by_equation_ids",
                "code_or_data_implication",
                "violation_risk",
                "nonclaim_boundary",
            ],
            "entries": [],
            "veto_if_filled_without": ["source_id", "source_location", "used_by_equation_ids"],
        },
        "code/code_or_no_run_alignment.json": {
            **common,
            "workbench_id": "code_or_no_run_alignment",
            "obligation_id": "code_or_no_run_alignment",
            "entry_status": "empty_pending_code_or_no_run_route",
            "required_entry_fields": [
                "code_alignment_id",
                "source_equation_or_assumption_id",
                "code_source_id",
                "code_location",
                "alignment_status",
                "run_status",
                "no_run_certificate_id",
                "allowed_claim",
                "forbidden_claim",
            ],
            "entries": [],
            "veto_if_filled_without": ["alignment_status", "allowed_claim", "forbidden_claim"],
        },
    }



def _blocker_certificate_records() -> list[dict[str, Any]]:
    return [
        {
            "blocker_id": "full_BGS_surface_authority",
            "blocked_target": "final full-BGS model surface",
            "claim_that_cannot_be_made": "final full-BGS surface authority",
            "same_object_requirement": "source-backed final surface with matched pydsge/Dynare evidence",
            "attempted_routes": ["D447 restricted active-lambda paper-shadow reconstruction"],
            "why_routes_fail": "restricted surface evidence does not establish final full-BGS truth",
            "best_available_reconstruction": "active-lambda paper-shadow restricted surface",
            "falsifier_or_promoting_evidence": "reviewed final-surface implementation and posterior/effect-size gates",
            "nonclaim_boundary": "not_final_full_BGS_surface_authority",
        },
        {
            "blocker_id": "appendix_I_L_exact_same_object",
            "blocked_target": "exact same-object Appendix I--L replication",
            "claim_that_cannot_be_made": "exact same-object Appendix I--L replication",
            "same_object_requirement": "same-variant posterior/table/figure/output route",
            "attempted_routes": ["D447 best-available reconstruction lanes"],
            "why_routes_fail": "public/package-local routes do not identify exact same-object artifacts",
            "best_available_reconstruction": "Appendix I--L ranked reconstructions with falsifiers",
            "falsifier_or_promoting_evidence": "new same-object author artifacts",
            "nonclaim_boundary": "not_exact_same_object_appendix_I_L_replication",
        },
    ]



def _best_reconstruction_records() -> list[dict[str, Any]]:
    return [
        {
            "verdict_id": "bgs_restricted_forensic_reconstruction",
            "lane": "full restricted committee report",
            "target_claim": "strongest defensible BGS reconstruction under D447",
            "best_candidate": "active-lambda paper-shadow restricted surface",
            "what_it_reproduces": [
                "declared restricted surface package",
                "bounded pydsge-Dynare same-surface evidence",
                "accepted OBC approximation boundary",
                "Appendix I--L best-available route map",
            ],
            "what_it_fails_to_reproduce": [
                "final full-BGS truth",
                "exact official-mask OBC validation",
                "publication-grade posterior convergence",
                "exact same-object Appendix I--L replication",
            ],
            "falsifier": "new same-object author or official artifacts that contradict the restricted reconstruction",
            "recommended_report_wording": (
                "Restricted forensic reconstruction accepted with explicit nonclaims; not final full-BGS replication."
            ),
        }
    ]



def _bgs_replay_adapter_manifest() -> dict[str, Any]:
    return {
        "schema_version": AUDIT_REPLICATE_REPLAY_ADAPTER_SCHEMA_VERSION,
        "paper_id": BGS_PAPER_ID,
        "mode": "replay_backtest",
        "adapter_status": "referenced_existing_evidence_only",
        "expected_verdict": BGS_BACKTEST_STATUS,
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        "workflow_phase_mappings": _workflow_phase_mappings(),
        "d447_phase_records": _d447_phase_records(),
        "gate_crosswalk": _gate_crosswalk_records(),
        "evidence_mode_policy": {
            "allowed_modes": [
                "referenced_existing_evidence",
                "generated_by_backtest_control",
                "missing_with_blocker",
            ],
            "forbidden_mode": "new_BGS_replication_evidence",
            "replay_boundary": (
                "D447 artifacts are replay/backtest seed evidence. They are not fresh pydsge, Dynare, "
                "posterior, MCMC, figure, table, or model execution evidence generated by this command."
            ),
        },
    }



def _workflow_phase_mappings() -> list[dict[str, Any]]:
    return [
        {
            "workflow_phase": "intake_and_scope_gate",
            "d447_phase_ids": ["d447_phase_00_readiness_and_scope"],
            "status": "accepted_as_replay_evidence",
            "artifact_mode": "referenced_existing_evidence",
            "controlling_artifacts": [
                "docs/plans/bgs_d447_phase_00_readiness_and_scope_result_2026_07_07.md",
                "docs/plans/bgs_d447_visible_execution_ledger_2026_07_07.md",
            ],
            "replay_limit": "scope and audit-channel readiness only",
        },
        {
            "workflow_phase": "durable_corpus_gate",
            "d447_phase_ids": ["d447_phase_00_readiness_and_scope"],
            "status": "partial_replay_evidence",
            "artifact_mode": "referenced_existing_evidence",
            "controlling_artifacts": [
                "docs/AIpostdoc/finalBGS/archive/2026_08_12/bgs_final_committee_report_d447.tex",
                "docs/AIpostdoc/finalBGS/archive/2026_08_12/bgs_final_committee_report_d447.pdf",
                "docs/AIpostdoc/finalBGS/archive/2026_08_12/bgs_final_committee_report_d447_pdf_text.txt",
            ],
            "replay_limit": "D447 finalBGS seed package only, not a fresh public-source retrieval",
        },
        {
            "workflow_phase": "foundation_derivation_gate",
            "d447_phase_ids": ["d447_phase_02_derivation_assumption_audit"],
            "status": "accepted_as_replay_evidence",
            "artifact_mode": "referenced_existing_evidence",
            "controlling_artifacts": [
                "docs/AIpostdoc/finalBGS/archive/2026_08_12/d447_derivation_audit_report.md",
                "docs/AIpostdoc/finalBGS/archive/2026_08_12/d447_assumption_and_claim_support_audit.md",
            ],
            "replay_limit": "audit of final report derivation claims, not regeneration of the foundation chapters",
        },
        {
            "workflow_phase": "equation_notation_assumption_inventory_gate",
            "d447_phase_ids": [
                "d447_phase_01_label_claim_inventory",
                "d447_phase_02_derivation_assumption_audit",
            ],
            "status": "accepted_as_replay_evidence",
            "artifact_mode": "referenced_existing_evidence",
            "controlling_artifacts": [
                "docs/AIpostdoc/finalBGS/archive/2026_08_12/d447_label_and_claim_inventory.tsv",
                "docs/AIpostdoc/finalBGS/archive/2026_08_12/d447_assumption_and_claim_support_audit.md",
            ],
            "replay_limit": "high-stakes label and claim inventory, not a full new equation extraction",
        },
        {
            "workflow_phase": "code_data_inventory_gate",
            "d447_phase_ids": ["d447_phase_03_math_code_alignment_audit"],
            "status": "partial_replay_evidence",
            "artifact_mode": "referenced_existing_evidence",
            "controlling_artifacts": [
                "docs/AIpostdoc/finalBGS/archive/2026_08_12/d447_math_code_alignment_audit.md",
            ],
            "replay_limit": "math-code alignment audit only, not a fresh code/data inventory",
        },
        {
            "workflow_phase": "candidate_tree_gate",
            "d447_phase_ids": ["d447_phase_01_label_claim_inventory"],
            "status": "partial_replay_evidence",
            "artifact_mode": "referenced_existing_evidence",
            "controlling_artifacts": [
                "docs/AIpostdoc/finalBGS/archive/2026_08_12/d447_label_and_claim_inventory.tsv",
                "docs/AIpostdoc/finalBGS/archive/2026_08_12/bgs_final_senior_pi_readout_d447.md",
            ],
            "replay_limit": "candidate status is inherited from D447 report/readout, not recomputed",
        },
        {
            "workflow_phase": "executable_model_gate",
            "d447_phase_ids": ["d447_phase_03_math_code_alignment_audit"],
            "status": "partial_replay_evidence",
            "artifact_mode": "referenced_existing_evidence",
            "controlling_artifacts": [
                "docs/AIpostdoc/finalBGS/archive/2026_08_12/d447_math_code_alignment_audit.md",
            ],
            "replay_limit": "no pydsge, Dynare, YAML, data, or model execution in replay-map phase",
        },
        {
            "workflow_phase": "cross_implementation_alignment_gate",
            "d447_phase_ids": ["d447_phase_03_math_code_alignment_audit"],
            "status": "accepted_as_replay_evidence_with_boundary",
            "artifact_mode": "referenced_existing_evidence",
            "controlling_artifacts": [
                "docs/AIpostdoc/finalBGS/archive/2026_08_12/d447_math_code_alignment_audit.md",
            ],
            "replay_limit": "fixed-parameter accounting boundary, not function-level likelihood equality",
        },
        {
            "workflow_phase": "synthetic_validation_gate",
            "d447_phase_ids": ["d447_phase_05_pdf_readback_final_close"],
            "status": "missing_with_replay_boundary",
            "artifact_mode": "referenced_existing_evidence",
            "controlling_artifacts": [
                "docs/AIpostdoc/finalBGS/archive/2026_08_12/bgs_final_mathdevmcp_audit_close_record_d447.md",
            ],
            "replay_limit": "D447 preserves nonclaim of no clean full-amplitude known-DGP synthetic recovery",
        },
        {
            "workflow_phase": "figure_table_appendix_replication_gate",
            "d447_phase_ids": ["d447_phase_01_label_claim_inventory", "d447_phase_05_pdf_readback_final_close"],
            "status": "partial_replay_evidence_with_nonclaims",
            "artifact_mode": "referenced_existing_evidence",
            "controlling_artifacts": [
                "docs/AIpostdoc/finalBGS/archive/2026_08_12/d447_label_and_claim_inventory.tsv",
                "docs/AIpostdoc/finalBGS/archive/2026_08_12/bgs_final_committee_report_d447.pdf",
            ],
            "replay_limit": "Appendix I-L status inherited from D447 best reconstruction, not exact same-object replication",
        },
        {
            "workflow_phase": "best_available_reconstruction_gate",
            "d447_phase_ids": ["d447_phase_04_tex_repair_enhancement", "d447_phase_05_pdf_readback_final_close"],
            "status": "accepted_as_replay_evidence",
            "artifact_mode": "referenced_existing_evidence",
            "controlling_artifacts": [
                "docs/AIpostdoc/finalBGS/archive/2026_08_12/bgs_final_committee_report_d447.tex",
                "docs/AIpostdoc/finalBGS/archive/2026_08_12/bgs_final_senior_pi_readout_d447.md",
            ],
            "replay_limit": "restricted forensic reconstruction, not final BGS truth",
        },
        {
            "workflow_phase": "final_report_and_code_package_gate",
            "d447_phase_ids": ["d447_phase_04_tex_repair_enhancement", "d447_phase_05_pdf_readback_final_close"],
            "status": "accepted_as_replay_evidence",
            "artifact_mode": "referenced_existing_evidence",
            "controlling_artifacts": [
                "docs/AIpostdoc/finalBGS/archive/2026_08_12/bgs_final_committee_report_d447.tex",
                "docs/AIpostdoc/finalBGS/archive/2026_08_12/bgs_final_committee_report_d447.pdf",
                "docs/AIpostdoc/finalBGS/archive/2026_08_12/bgs_final_mathdevmcp_audit_close_record_d447.md",
            ],
            "replay_limit": "report package evidence only, not upstream pydsge repair",
        },
        {
            "workflow_phase": "reviewer_readback_gate",
            "d447_phase_ids": ["d447_phase_05_pdf_readback_final_close"],
            "status": "accepted_as_replay_evidence",
            "artifact_mode": "referenced_existing_evidence",
            "controlling_artifacts": [
                "docs/AIpostdoc/finalBGS/archive/2026_08_12/bgs_final_committee_report_d447_pdf_text.txt",
                "docs/AIpostdoc/finalBGS/archive/2026_08_12/bgs_final_senior_pi_readout_d447.md",
            ],
            "replay_limit": "targeted readback only, not committee acceptance",
        },
    ]



def _d447_phase_records() -> list[dict[str, Any]]:
    return [
        {
            "d447_phase_id": "d447_phase_00_readiness_and_scope",
            "title": "Readiness, Scope, And Plan Review",
            "status": "repaired_and_passed_with_local_fallback",
            "artifact_mode": "referenced_existing_evidence",
            "primary_artifact": "docs/plans/bgs_d447_phase_00_readiness_and_scope_result_2026_07_07.md",
            "claim_boundary": "audit-channel readiness only",
        },
        {
            "d447_phase_id": "d447_phase_01_label_claim_inventory",
            "title": "Label And High-Stakes Claim Inventory",
            "status": "passed",
            "artifact_mode": "referenced_existing_evidence",
            "primary_artifact": "docs/plans/bgs_d447_phase_01_label_claim_inventory_result_2026_07_07.md",
            "claim_boundary": "inventory targets, not claim proof",
        },
        {
            "d447_phase_id": "d447_phase_02_derivation_assumption_audit",
            "title": "Derivation And Assumption Audit",
            "status": "passed_with_repair_queue",
            "artifact_mode": "referenced_existing_evidence",
            "primary_artifact": "docs/plans/bgs_d447_phase_02_derivation_assumption_audit_result_2026_07_07.md",
            "claim_boundary": "diagnostic derivation audit, not formal proof certificate",
        },
        {
            "d447_phase_id": "d447_phase_03_math_code_alignment_audit",
            "title": "Math-Code Alignment Audit",
            "status": "passed_with_repair_queue",
            "artifact_mode": "referenced_existing_evidence",
            "primary_artifact": "docs/plans/bgs_d447_phase_03_math_code_alignment_audit_result_2026_07_07.md",
            "claim_boundary": "structural/audit alignment, not function-level code proof",
        },
        {
            "d447_phase_id": "d447_phase_04_tex_repair_enhancement",
            "title": "TeX Repair And Reader-Facing Enhancement",
            "status": "passed",
            "artifact_mode": "referenced_existing_evidence",
            "primary_artifact": "docs/plans/bgs_d447_phase_04_tex_repair_enhancement_result_2026_07_07.md",
            "claim_boundary": "document repair, not new BGS runtime evidence",
        },
        {
            "d447_phase_id": "d447_phase_05_pdf_readback_final_close",
            "title": "PDF Readback, Final Re-Audit, And Close",
            "status": "repaired_and_audited_with_boundaries",
            "artifact_mode": "referenced_existing_evidence",
            "primary_artifact": "docs/plans/bgs_d447_phase_05_pdf_readback_final_close_result_2026_07_07.md",
            "claim_boundary": "committee-report upgrade, not committee acceptance",
        },
    ]



def _gate_crosswalk_records() -> list[dict[str, Any]]:
    return [
        {
            "gate_id": gate_id,
            "gate_title": title,
            "workflow_phases": _gate_workflow_phases(gate_id),
            "evidence_mode": "referenced_existing_evidence",
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }
        for gate_id, title in BGS_GATES
    ]



def _gate_workflow_phases(gate_id: str) -> list[str]:
    mapping = {
        "gate_01_seed_package_present": ["intake_and_scope_gate", "durable_corpus_gate"],
        "gate_02_nonclaims_preserved": ["best_available_reconstruction_gate", "final_report_and_code_package_gate"],
        "gate_03_surface_status_correct": ["candidate_tree_gate", "best_available_reconstruction_gate"],
        "gate_04_code_evidence_scoped": ["code_data_inventory_gate", "cross_implementation_alignment_gate"],
        "gate_05_obc_boundary_correct": ["foundation_derivation_gate", "figure_table_appendix_replication_gate"],
        "gate_06_appendix_I_L_classification_correct": ["figure_table_appendix_replication_gate", "best_available_reconstruction_gate"],
        "gate_07_report_readability": ["final_report_and_code_package_gate", "reviewer_readback_gate"],
    }
    return mapping[gate_id]



def _phase_templates_payload() -> dict[str, Any]:
    return {
        "schema_version": AUDIT_REPLICATE_PHASE_TEMPLATES_SCHEMA_VERSION,
        "paper_id": BGS_PAPER_ID,
        "template_status": "local_gate_engine_substrate",
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        "phase_templates": [_phase_template(phase_id, index) for index, phase_id in enumerate(AUDIT_REPLICATE_WORKFLOW_PHASES, start=1)],
    }



def _phase_template(phase_id: str, index: int) -> dict[str, Any]:
    return {
        "phase_id": phase_id,
        "phase_order": index,
        "phase_objective": _phase_objective(phase_id),
        "entry_conditions": [
            "previous_phase_closed_or_valid_initial_run",
            "run_directory_validation_accepted",
            "nonclaim_boundary_present",
        ],
        "required_artifacts": _phase_required_artifacts(phase_id),
        "required_checks_reviews": [
            "validate_audit_replicate_run",
            "focused_artifact_existence_check",
            "claim_boundary_check",
        ],
        "evidence_contract": {
            "question": f"Can the {phase_id} phase close with evidence rather than artifact count?",
            "baseline_or_comparator": "previous accepted phase state or explicit initial scope",
            "primary_pass_criterion": "required artifacts exist and support only allowed claims",
            "veto_diagnostics": [
                "missing_required_artifact",
                "nonclaim_boundary_removed",
                "proxy_metric_promoted_to_scientific_truth",
                "fresh_runtime_or_source_action_without_authorization",
            ],
            "explanatory_diagnostics": [
                "artifact_count",
                "row_count",
                "review_notes",
                "tool_output",
            ],
            "not_concluded": [
                "product_readiness",
                "universal_paper_replication",
                "final_scientific_truth",
            ],
        },
        "forbidden_claims_actions": [
            "claim_product_readiness",
            "claim_universal_paper_replication",
            "claim_final_scientific_truth",
            "cross_runtime_or_model_boundary_without_authorization",
            "treat_review_tool_as_oracle",
        ],
        "handoff_conditions": [
            "phase_close_record_written",
            "next_frontier_declared",
            "validation_accepted_or_true_blocker_certificate_written",
        ],
        "stop_conditions": [
            "phase_closed_with_required_evidence",
            "true_blocker_requires_senior_PI_decision",
            "declared_budget_frontier_reached_with_state_preserved",
        ],
        "close_record_requirements": [
            "verdict",
            "artifacts",
            "checks_run",
            "decision_table",
            "remaining_limits",
            "nonclaims",
            "next_frontier",
        ],
        "repair_loop_behavior": "repair_fixable_blockers_then_rerun_focused_checks",
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def _phase_objective(phase_id: str) -> str:
    objectives = {
        "intake_and_scope_gate": "Define target paper, scope, evidence boundary, and forbidden claims.",
        "durable_corpus_gate": "Capture or reference source corpus with provenance and access limits.",
        "foundation_derivation_gate": "Build or map source-led foundation derivations before project-specific claims.",
        "equation_notation_assumption_inventory_gate": "Inventory equations, notation, assumptions, and high-stakes claims.",
        "code_data_inventory_gate": "Inventory code, data, model files, outputs, and executable boundaries.",
        "candidate_tree_gate": "Build ranked candidate and hypothesis nodes for ambiguous reconstruction points.",
        "executable_model_gate": "Record executable model status or no-run certificates.",
        "cross_implementation_alignment_gate": "Compare implementations only on declared same-object surfaces.",
        "synthetic_validation_gate": "Run or certify limits of synthetic validation under declared DGP boundaries.",
        "figure_table_appendix_replication_gate": "Attempt figures, tables, and appendix lanes or write true blockers.",
        "best_available_reconstruction_gate": "Rank the best defensible reconstruction when exact replication fails.",
        "final_report_and_code_package_gate": "Produce human-readable report and code/package evidence with nonclaims.",
        "reviewer_readback_gate": "Read the rendered output as target personas and repair reader-blocking gaps.",
    }
    return objectives[phase_id]



def _phase_required_artifacts(phase_id: str) -> list[str]:
    artifacts = {
        "intake_and_scope_gate": ["run_manifest.json", "evidence_contract.md"],
        "durable_corpus_gate": ["source_witnesses.jsonl"],
        "foundation_derivation_gate": ["foundation/"],
        "equation_notation_assumption_inventory_gate": ["inventories/"],
        "code_data_inventory_gate": ["code/"],
        "candidate_tree_gate": ["candidate_tree/", "hypothesis_nodes.jsonl"],
        "executable_model_gate": ["runtime_rungs.jsonl", "candidate_no_run_certificates.jsonl"],
        "cross_implementation_alignment_gate": ["validation_rungs.jsonl"],
        "synthetic_validation_gate": ["validation_rungs.jsonl"],
        "figure_table_appendix_replication_gate": ["figures_tables/", "appendix_lanes/"],
        "best_available_reconstruction_gate": ["best_reconstruction_verdicts.jsonl", "blocker_certificates.jsonl"],
        "final_report_and_code_package_gate": ["report/", "report_gate.json"],
        "reviewer_readback_gate": ["reviews/", "close_record.md"],
    }
    return artifacts[phase_id]



def _repair_loop_policy_payload() -> dict[str, Any]:
    return {
        "schema_version": AUDIT_REPLICATE_REPAIR_LOOP_POLICY_SCHEMA_VERSION,
        "policy_id": "audit_replicate_visible_repair_loop_v1",
        "max_repair_rounds": 5,
        "continue_on_fixable_blocker": True,
        "stop_on_true_blocker": True,
        "requires_focused_check_after_patch": True,
        "requires_close_record_after_phase": True,
        "forbidden_boundary_crossings": [
            "human_approval_boundary",
            "runtime_execution_boundary",
            "model_file_edit_boundary",
            "funding_claim_boundary",
            "product_readiness_boundary",
            "scientific_truth_claim_boundary",
        ],
        "forbidden_success_criteria": [
            "artifact_count_only",
            "row_count_only",
            "review_tool_agreement_only",
            "local_smoke_test_only_for_scientific_claim",
        ],
        "allowed_repair_actions": [
            "patch_same_artifact",
            "rerun_focused_checks",
            "write_blocker_certificate",
            "expand_source_backed_hypothesis_node",
            "refresh_next_phase_subplan",
        ],
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def _protected_actions_payload() -> dict[str, Any]:
    return {
        "schema_version": AUDIT_REPLICATE_PROTECTED_ACTIONS_SCHEMA_VERSION,
        "paper_id": BGS_PAPER_ID,
        "policy_id": "audit_replicate_protected_action_surface_v1",
        "policy_status": "local_authorization_surface_only",
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        "actions": [_protected_action_record(action_id) for action_id in PROTECTED_ACTION_IDS],
    }



def _state_machine_payload() -> dict[str, Any]:
    return {
        "schema_version": AUDIT_REPLICATE_STATE_MACHINE_SCHEMA_VERSION,
        "paper_id": BGS_PAPER_ID,
        "machine_status": "local_design_schema_not_product_runtime",
        "source_design_artifact": "bgs_replication_bumpy_ride_monograph_v10",
        "gate_sequence": [
            {
                "gate_id": phase_id,
                "order": index,
                "objective": _phase_objective(phase_id),
                "entry_requires": [
                    "previous_gate_closed_or_initial_scope",
                    "evidence_contract_present",
                    "nonclaim_boundary_present",
                ],
                "handoff_requires": [
                    "phase_close_record",
                    "next_frontier_declared",
                    "forbidden_claims_preserved",
                ],
            }
            for index, phase_id in enumerate(AUDIT_REPLICATE_WORKFLOW_PHASES, start=1)
        ],
        "transition_questions": [
            "what_previous_gate_proved_and_at_what_claim_class",
            "what_previous_gate_does_not_prove",
            "what_exact_evidence_object_unlocks_next_gate",
            "what_would_make_next_gate_misleading_even_if_command_succeeds",
        ],
        "invalid_stop_checker": {
            "valid_stop_conditions": [
                "all_safe_source_backed_nodes_closed",
                "real_senior_PI_decision_boundary_appeared",
                "declared_budget_frontier_reached_with_state_preserved",
            ],
            "invalid_stop_conditions": [
                "endpoint_passage_requires_validated_endpoint_evidence",
                "local_artifact_completed_but_endpoint_open",
                "single_diagnostic_passed_but_safe_frontier_remains",
                "pdf_built_but_reader_or_scientific_gap_remains",
                "plan_patched_but_execution_obligation_open",
            ],
            "required_stop_record_fields": [
                "endpoint_status",
                "safe_frontier_status",
                "senior_PI_boundary_status",
                "budget_frontier_status",
                "next_safe_node_or_true_blocker",
            ],
        },
        "resume_requirements": [
            "validate_run_directory_before_resume",
            "validate_noncontiguous_gate_acceptance_absent",
            "current_gate_known",
            "next_frontier_declared",
            "nonclaims_preserved",
        ],
        "evidence_ledgers": [
            "source_witnesses.jsonl",
            "foundation_contract.json",
            "object_surfaces.jsonl",
            "hypothesis_nodes.jsonl",
            "runtime_rungs.jsonl",
            "validation_rungs.jsonl",
            "same_object_bridges.jsonl",
            "blocker_certificates.jsonl",
            "best_reconstruction_verdicts.jsonl",
            "candidate_no_run_certificates.jsonl",
            "tool_design_traceability.json",
        ],
        "protected_action_boundary": "protected_actions_json_and_authorization_records_jsonl_control_external_retrieval_runtime_source_edits_publication_and_final_claims",
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def _legacy_v38_state_machine_payload() -> dict[str, Any]:
    payload = _state_machine_payload()
    checker = payload["invalid_stop_checker"]
    checker["valid_stop_conditions"].insert(0, "declared_endpoint_passed")
    checker["invalid_stop_conditions"].remove(
        "endpoint_passage_requires_validated_endpoint_evidence"
    )
    return payload



def _protected_action_record(action_id: str) -> dict[str, Any]:
    if action_id in SAFE_LOCAL_ACTION_IDS:
        return {
            "action_id": action_id,
            "action_class": "safe_local_control",
            "default_allowed_without_explicit_authorization": True,
            "requires_explicit_authorization": False,
            "authorization_boundary": "none_for_local_control",
            "allowed_scope": _safe_local_action_scope(action_id),
            "forbidden_scope": [
                "fresh_scientific_runtime",
                "external_retrieval",
                "source_model_or_data_edit",
                "publication_or_final_claim",
            ],
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }

    protected_classes = {
        "bounded_public_retrieval": "external_retrieval_boundary",
        "run_pydsge_runtime": "runtime_execution_boundary",
        "run_dynare_runtime": "runtime_execution_boundary",
        "run_broad_mcmc": "broad_sampler_boundary",
        "edit_source_yaml": "source_model_file_edit_boundary",
        "edit_source_data": "source_data_edit_boundary",
        "edit_source_model": "source_model_file_edit_boundary",
        "external_disclosure": "external_disclosure_boundary",
        "publication_or_committee_submission": "publication_boundary",
        "final_scientific_truth_claim": "scientific_truth_claim_boundary",
        "product_readiness_claim": "product_readiness_boundary",
    }
    return {
        "action_id": action_id,
        "action_class": protected_classes[action_id],
        "default_allowed_without_explicit_authorization": False,
        "requires_explicit_authorization": True,
        "authorization_boundary": protected_classes[action_id],
        "allowed_scope": [],
        "forbidden_scope_without_authorization": _forbidden_scope_for_action(action_id),
        "required_authorization_fields": [
            "authorization_id",
            "authorized_action_id",
            "authorized_scope",
            "provenance",
            "expires_or_budget",
            "nonclaim_boundary",
        ],
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def _safe_local_action_scope(action_id: str) -> list[str]:
    scopes = {
        "local_validate_run_directory": ["read_run_directory", "validate_json_and_jsonl_contracts"],
        "local_status_inspection": ["read_run_directory", "inspect_gate_state"],
        "local_resume_inspection": ["read_run_directory", "inspect_resume_frontier"],
        "local_replay_map_write": ["write_replay_adapter_manifest", "update_local_controller_state"],
        "local_phase_template_write": ["write_phase_templates", "write_repair_loop_policy", "update_local_controller_state"],
        "local_protected_action_write": ["write_protected_actions", "write_authorization_records", "update_local_controller_state"],
        "local_state_machine_write": ["write_controller_state_machine", "validate_state_machine_contract"],
        "local_pilot_screening_write": ["write_pilot_screening_package", "validate_pilot_screening_contract"],
        "local_no_run_certificate_write": ["write_candidate_no_run_certificate", "validate_no_run_certificate_contract"],
        "local_report_blueprint_write": ["write_human_report_blueprint", "validate_report_blueprint_contract"],
        "local_report_readiness_write": ["write_human_report_readiness", "validate_report_readiness_contract"],
        "local_tool_traceability_write": ["write_tool_design_traceability", "validate_tool_design_traceability_contract"],
        "local_hypothesis_node_write": ["write_hypothesis_node", "validate_hypothesis_node_contract"],
        "local_stop_check_write": ["write_stop_check_record", "validate_stop_check_contract"],
        "local_objective_delta_write": [
            "write_report_objective_delta_record",
            "validate_objective_delta_contract",
        ],
        "local_frontier_node_write": [
            "write_frontier_node_record",
            "validate_frontier_node_contract",
            "update_scheduler_frontier_status",
        ],
        "local_frontier_status_inspection": [
            "read_frontier_node_ledger",
            "derive_safe_frontier_status",
            "inspect_scheduler_next_node",
        ],
        "local_scheduler_run": [
            "read_frontier_node_ledger",
            "select_next_safe_local_node",
            "write_scheduler_progress_ledger",
            "write_scheduler_heartbeat",
            "run_ledger_derived_stop_check_before_phase_close",
        ],
        "local_runtime_rung_write": ["write_runtime_rung_record", "validate_runtime_rung_contract"],
        "local_same_object_bridge_write": ["write_same_object_bridge_record", "validate_same_object_bridge_contract"],
        "local_foundation_contract_write": ["write_foundation_contract", "validate_foundation_contract"],
        "local_foundation_workbench_write": [
            "write_foundation_workbench_scaffold",
            "validate_foundation_workbench_scaffold",
        ],
        "local_source_corpus_manifest_write": [
            "write_source_corpus_manifest_scaffold",
            "validate_source_corpus_manifest_scaffold",
        ],
        "local_candidate_family_registry_write": [
            "write_candidate_family_registry_scaffold",
            "validate_candidate_family_registry_scaffold",
        ],
        "local_implementation_manual_write": [
            "write_tool_implementation_manual",
            "validate_tool_implementation_manual",
        ],
    }
    return scopes[action_id]



def _forbidden_scope_for_action(action_id: str) -> list[str]:
    scopes = {
        "bounded_public_retrieval": ["network_or_public_source_fetch_without_authorization"],
        "run_pydsge_runtime": ["pydsge_model_setup_likelihood_sampler_or_runtime_without_authorization"],
        "run_dynare_runtime": ["dynare_octave_model_runtime_without_authorization"],
        "run_broad_mcmc": ["unbounded_or_broad_posterior_sampling_without_authorization"],
        "edit_source_yaml": ["source_yaml_edit_without_authorization"],
        "edit_source_data": ["source_data_edit_without_authorization"],
        "edit_source_model": ["source_model_file_edit_without_authorization"],
        "external_disclosure": ["external_disclosure_of_workspace_or_private_context_without_authorization"],
        "publication_or_committee_submission": ["publication_or_formal_submission_without_authorization"],
        "final_scientific_truth_claim": ["final_scientific_truth_claim_without_evidence_gate_and_authorization"],
        "product_readiness_claim": ["product_readiness_claim_without_readiness_review_and_authorization"],
    }
    return scopes[action_id]



def _authorization_record_rows() -> list[dict[str, Any]]:
    return [
        {
            "schema_version": AUDIT_REPLICATE_AUTHORIZATION_RECORD_SCHEMA_VERSION,
            "authorization_id": "local_control_actions_builtin",
            "authorized_action_id": "safe_local_control_actions",
            "authorized_scope": list(SAFE_LOCAL_ACTION_IDS),
            "authorization_type": "built_in_local_control_only",
            "provenance": "Phase 26 subplan permits local replay/status/validate/template/protected-action surface writes only.",
            "expires_or_budget": "valid_for_local_replay_backtest_control_surface",
            "status": "active",
            "does_not_authorize": [
                "bounded_public_retrieval",
                "run_pydsge_runtime",
                "run_dynare_runtime",
                "run_broad_mcmc",
                "source_file_edits",
                "external_disclosure",
                "publication_or_final_claims",
            ],
            "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
        }
    ]



def _pilot_screening_payload() -> dict[str, Any]:
    return {
        "schema_version": AUDIT_REPLICATE_PILOT_SCREENING_SCHEMA_VERSION,
        "paper_id": BGS_PAPER_ID,
        "package_status": "local_screening_schema_not_launched",
        "source_design_artifacts": [
            "fresh_small_paper_pilot_authorization_packet_2026_07_08.md",
            "fresh_small_paper_pilot_screening_form_2026_07_08.md",
            "fresh_small_paper_pilot_screening_ledger_template_2026_07_08.tsv",
            "bgs_replication_bumpy_ride_monograph_v10",
        ],
        "candidate_criteria": [
            {
                "criterion_id": "public_paper_or_stable_access",
                "description": "The target has a public paper PDF, official working paper, proceedings version, or stable access record.",
                "veto_if_missing": True,
            },
            {
                "criterion_id": "public_code_data_or_precise_no_run_route",
                "description": "The target has public code/data, or the run can be framed as a no-run reconstruction with a precise certificate.",
                "veto_if_missing": True,
            },
            {
                "criterion_id": "small_enough_scope",
                "description": "The target has modest equation, code, table, and figure scope relative to BGS.",
                "veto_if_missing": True,
            },
            {
                "criterion_id": "tractable_foundation",
                "description": "The target has an identifiable canonical model, method, or executable baseline.",
                "veto_if_missing": True,
            },
            {
                "criterion_id": "bounded_runtime_surface",
                "description": "Any runtime work can be bounded as smoke, compile, deterministic script, short simulation, or no-run certificate.",
                "veto_if_missing": False,
            },
            {
                "criterion_id": "human_readable_report_target",
                "description": "The final pilot report can be written for a first-year PhD student without private artifacts.",
                "veto_if_missing": True,
            },
        ],
        "screening_verdict_classes": list(PILOT_VERDICT_CLASSES),
        "protected_actions_required_for_launch": [
            "bounded_public_retrieval",
            "possibly_run_dynare_runtime",
            "possibly_run_pydsge_runtime",
            "possibly_run_small_deterministic_script",
            "no_broad_mcmc_unless_separate_authorization",
            "no_source_yaml_data_model_edits_without_separate_authorization",
            "no_publication_or_final_truth_claims",
        ],
        "evidence_gates": [
            "durable_corpus_gate",
            "foundation_derivation_gate",
            "code_data_inventory_gate",
            "candidate_tree_gate",
            "executable_or_no_run_gate",
            "figure_table_or_no_route_gate",
            "best_available_reconstruction_gate",
            "final_report_and_code_package_gate",
            "reviewer_readback_gate",
        ],
        "no_run_fallback": {
            "required": True,
            "certificate_fields": [
                "target_considered",
                "route_statuses.public_source_route_status",
                "route_statuses.code_data_route_status",
                "route_statuses.foundation_route_status",
                "route_statuses.runtime_route_status",
                "blocking_protected_action",
                "best_local_reconstruction_possible",
                "evidence_or_authorization_that_would_unblock",
                "verdict_class",
                "allowed_conclusions",
                "forbidden_conclusions",
                "nonclaims",
            ],
        },
        "authorization_boundary": {
            "current_status": "not_authorized_for_public_retrieval_or_runtime",
            "allowed_without_further_authorization": [
                "local_screening_template_refresh",
                "local_no_run_preparation",
                "local_run_directory_validation",
            ],
            "blocked_without_explicit_authorization": [
                "bounded_public_retrieval",
                "run_dynare_runtime",
                "run_pydsge_runtime",
                "run_broad_mcmc",
                "edit_source_yaml",
                "edit_source_data",
                "edit_source_model",
                "publication_or_committee_submission",
                "final_scientific_truth_claim",
                "product_readiness_claim",
            ],
        },
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS)
        + [
            "not_fresh_pilot_launched",
            "not_public_retrieval_authorized",
            "not_runtime_authorized",
        ],
    }



def _active_authorization_for_action(action_id: str, records: list[dict[str, Any]]) -> dict[str, Any] | None:
    # Writable run data cannot establish external human authority.
    canonical_builtin = _authorization_record_rows()[0]
    if records != [canonical_builtin]:
        return None
    if action_id in canonical_builtin["authorized_scope"]:
        return canonical_builtin
    return None



def _no_run_certificate_payload(
    *,
    candidate_id: str,
    title: str,
    blocking_action: str,
    reason: str,
    unblocker: str,
    best_local_reconstruction: str | None,
) -> dict[str, Any]:
    reconstruction = best_local_reconstruction or (
        "Local-only screening can preserve the candidate identity, blocker, and expected evidence route, "
        "but it cannot inspect public sources, code/data, or runtime outputs until the protected action is authorized."
    )
    return {
        "schema_version": AUDIT_REPLICATE_NO_RUN_CERTIFICATE_SCHEMA_VERSION,
        "paper_id": BGS_PAPER_ID,
        "certificate_status": "local_no_run_fallback_only",
        "candidate_id": candidate_id,
        "target_considered": {
            "candidate_id": candidate_id,
            "title": title,
        },
        "blocking_protected_action": blocking_action,
        "blocking_reason": reason,
        "route_statuses": {
            "public_source_route_status": _route_status_for_blocking_action(blocking_action, "bounded_public_retrieval"),
            "code_data_route_status": "not_inspected_in_no_run_certificate",
            "foundation_route_status": "not_built_in_no_run_certificate",
            "runtime_route_status": _runtime_route_status(blocking_action),
        },
        "best_local_reconstruction_possible": reconstruction,
        "evidence_or_authorization_that_would_unblock": unblocker,
        "verdict_class": "candidate_requires_no_run_certificate",
        "allowed_conclusions": [
            "candidate cannot launch under current authorization or evidence boundary",
            "local-only fallback record preserves what would be needed next",
        ],
        "forbidden_conclusions": [
            "fresh_pilot_launched",
            "public_retrieval_completed",
            "runtime_completed",
            "exact_replication_established",
            "product_readiness_established",
        ],
        "nonclaims": list(BGS_REQUIRED_NONCLAIMS)
        + [
            "not_fresh_pilot_launched",
            "not_public_retrieval_completed",
            "not_runtime_completed",
            "not_exact_pilot_replication",
        ],
    }



def _route_status_for_blocking_action(blocking_action: str, action_id: str) -> str:
    if blocking_action == action_id:
        return f"blocked_pending_authorization:{action_id}"
    return "not_inspected_in_no_run_certificate"



def _runtime_route_status(blocking_action: str) -> str:
    if blocking_action in {"run_dynare_runtime", "run_pydsge_runtime", "run_broad_mcmc"}:
        return f"blocked_pending_authorization:{blocking_action}"
    return "not_run_in_no_run_certificate"



__all__ = (
    "_runtime_rung_records",
    "_runtime_rung_payload",
    "_validation_rung_records",
    "_same_object_bridge_records",
    "_same_object_bridge_payload",
    "_foundation_contract_payload",
    "_write_foundation_workbench_files",
    "_foundation_workbench_payloads",
    "_blocker_certificate_records",
    "_best_reconstruction_records",
    "_bgs_replay_adapter_manifest",
    "_workflow_phase_mappings",
    "_d447_phase_records",
    "_gate_crosswalk_records",
    "_gate_workflow_phases",
    "_phase_templates_payload",
    "_phase_template",
    "_phase_objective",
    "_phase_required_artifacts",
    "_repair_loop_policy_payload",
    "_protected_actions_payload",
    "_state_machine_payload",
    "_legacy_v38_state_machine_payload",
    "_protected_action_record",
    "_safe_local_action_scope",
    "_forbidden_scope_for_action",
    "_authorization_record_rows",
    "_pilot_screening_payload",
    "_active_authorization_for_action",
    "_no_run_certificate_payload",
    "_route_status_for_blocking_action",
    "_runtime_route_status",
)
