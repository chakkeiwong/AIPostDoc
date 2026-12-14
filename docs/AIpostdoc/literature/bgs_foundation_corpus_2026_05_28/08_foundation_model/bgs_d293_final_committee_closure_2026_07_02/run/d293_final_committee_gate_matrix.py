#!/usr/bin/env python3
"""D293 final committee gate matrix.

This is an evidence aggregator. It does not run pydsge, Dynare, MCMC,
counterfactual simulation, or extraction.
"""

from __future__ import annotations

import csv
import hashlib
import json
import platform
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
REPORT = ROOT / "docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29"

PLAN = ROOT / "docs/plans/bgs_d293_15h_final_committee_closure_run_plan_2026_07_02.md"

D283_RESULT = FOUNDATION / "bgs_d283_active_lambda_surface_of_record_update_2026_07_01/run/d283_active_lambda_surface_of_record_result.json"
D285_RESULT = FOUNDATION / "bgs_d285_active_lambda_multipoint_pydsge_dynare_bridge_2026_07_01/run/d285_active_lambda_multipoint_bridge_result.json"
D285_BRIDGE = FOUNDATION / "bgs_d285_active_lambda_multipoint_pydsge_dynare_bridge_2026_07_01/run/d285_multipoint_likelihood_bridge.tsv"
D289_RESULT = FOUNDATION / "bgs_d289_author_sampler_posterior_convergence_dossier_2026_07_01/run/d289_author_sampler_posterior_convergence_result.json"
D289_WINDOW = FOUNDATION / "bgs_d289_author_sampler_posterior_convergence_dossier_2026_07_01/run/d289_window_summary.tsv"
D290_RESULT = FOUNDATION / "bgs_d290_post_d286_obc_boundary_certificate_2026_07_02/run/d290_post_d286_obc_boundary_certificate_result.json"
D290_MATRIX = FOUNDATION / "bgs_d290_post_d286_obc_boundary_certificate_2026_07_02/run/d290_obc_boundary_decision_matrix.tsv"
D292_RESULT = FOUNDATION / "bgs_d292_appendix_i_l_public_route_freshness_2026_07_02/run/d292_appendix_i_l_public_route_freshness_result.json"
D288_RESULT = FOUNDATION / "bgs_d288_full_draw_figure45_sampler_evidence_2026_07_01/run/d288_full_draw_figure45_result.json"
D294_RESULT = FOUNDATION / "bgs_d294_obc_reopening_sensitivity_no_go_2026_07_02/run/d294_obc_reopening_sensitivity_no_go_result.json"
D295_RESULT = FOUNDATION / "bgs_d295_selected_surface_validation_transfer_audit_2026_07_02/run/d295_selected_surface_validation_transfer_audit_result.json"
D296_RESULT = FOUNDATION / "bgs_d296_active_lambda_same_surface_synthetic_validation_2026_07_02/run/d296_active_lambda_same_surface_synthetic_validation_result.json"
D297_RESULT = FOUNDATION / "bgs_d297_active_lambda_synthetic_recovery_profile_localizer_2026_07_02/run/d297_active_lambda_recovery_profile_result.json"
D298_RESULT = FOUNDATION / "bgs_d298_active_lambda_recovery_reference_distribution_2026_07_02/run/d298_active_lambda_recovery_reference_distribution_result.json"
D299_RESULT = FOUNDATION / "bgs_d299_active_lambda_profile_geometry_classifier_2026_07_02/run/d299_active_lambda_profile_geometry_classifier_result.json"
D300_RESULT = FOUNDATION / "bgs_d300_active_lambda_long_sample_ridge_persistence_2026_07_02/run/d300_active_lambda_long_sample_ridge_persistence_result.json"
D301_RESULT = FOUNDATION / "bgs_d301_active_lambda_train_holdout_identification_validation_2026_07_02/run/d301_active_lambda_train_holdout_identification_validation_result.json"
D302_RESULT = FOUNDATION / "bgs_d302_actual_data_active_lambda_posterior_ridge_alignment_2026_07_02/run/d302_actual_data_active_lambda_posterior_ridge_alignment_result.json"
D282_RESULT = FOUNDATION / "bgs_d282_active_lambda_two_replicate_posterior_diagnostic_2026_07_01/run/d282_active_lambda_two_replicate_posterior_result.json"
D303_RESULT = FOUNDATION / "bgs_d303_obc_no_local_reopening_route_boundary_2026_07_02/run/d303_obc_no_local_reopening_route_boundary_result.json"
D304_RESULT = FOUNDATION / "bgs_d304_appendix_i_l_same_object_constructibility_2026_07_02/run/d304_appendix_i_l_same_object_constructibility_result.json"
D304_MATRIX = FOUNDATION / "bgs_d304_appendix_i_l_same_object_constructibility_2026_07_02/run/d304_appendix_i_l_constructibility_matrix.tsv"
D305_RESULT = FOUNDATION / "bgs_d305_appendix_i_endogenous_qe_source_seed_preflight_2026_07_02/run/d305_appendix_i_endogenous_qe_source_seed_result.json"
D305_ROUTE = FOUNDATION / "bgs_d305_appendix_i_endogenous_qe_source_seed_preflight_2026_07_02/run/d305_appendix_i_source_seed_route_matrix.tsv"
D306_RESULT = FOUNDATION / "bgs_d306_appendix_j_k_sample_variant_seed_preflight_2026_07_02/run/d306_appendix_j_k_sample_variant_seed_result.json"
D306_ROUTE = FOUNDATION / "bgs_d306_appendix_j_k_sample_variant_seed_preflight_2026_07_02/run/d306_appendix_j_k_seed_route_matrix.tsv"
D307_RESULT = FOUNDATION / "bgs_d307_appendix_l_borrower_model_source_preflight_2026_07_02/run/d307_appendix_l_borrower_model_source_preflight_result.json"
D307_CERTIFICATE = FOUNDATION / "bgs_d307_appendix_l_borrower_model_source_preflight_2026_07_02/d307_appendix_l_no_run_constructibility_certificate.md"
D308_RESULT = FOUNDATION / "bgs_d308_appendix_j_strict_prior_scope_repair_2026_07_02/run/d308_appendix_j_strict_prior_scope_repair_result.json"
D308_ROUTE = FOUNDATION / "bgs_d308_appendix_j_strict_prior_scope_repair_2026_07_02/run/d308_appendix_j_route_matrix.tsv"
D309_RESULT = FOUNDATION / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_result.json"
D309_ROUTE = FOUNDATION / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_route_matrix.tsv"
D310_RESULT = FOUNDATION / "bgs_d310_appendix_i_j_k_bounded_mode_candidate_artifacts_2026_07_02/run/d310_appendix_i_j_k_bounded_mode_candidates_result.json"
D310_ROUTE = FOUNDATION / "bgs_d310_appendix_i_j_k_bounded_mode_candidate_artifacts_2026_07_02/run/d310_appendix_i_j_k_candidate_route_matrix.tsv"
D311_RESULT = FOUNDATION / "bgs_d311_appendix_i_j_k_bounded_curvature_feasibility_2026_07_02/run/d311_appendix_i_j_k_bounded_curvature_feasibility_result.json"
D311_ROUTE = FOUNDATION / "bgs_d311_appendix_i_j_k_bounded_curvature_feasibility_2026_07_02/run/d311_appendix_i_j_k_curvature_route_matrix.tsv"
D312_RESULT = FOUNDATION / "bgs_d312_appendix_i_j_k_bounded_proposal_cloud_preflight_2026_07_02/run/d312_appendix_i_j_k_bounded_proposal_cloud_preflight_result.json"
D312_ROUTE = FOUNDATION / "bgs_d312_appendix_i_j_k_bounded_proposal_cloud_preflight_2026_07_02/run/d312_appendix_i_j_k_proposal_cloud_route_matrix.tsv"
D313_RESULT = FOUNDATION / "bgs_d313_appendix_i_j_k_bounded_stationarity_repair_2026_07_02/run/d313_appendix_i_j_k_bounded_stationarity_repair_result.json"
D313_ROUTE = FOUNDATION / "bgs_d313_appendix_i_j_k_bounded_stationarity_repair_2026_07_02/run/d313_appendix_i_j_k_stationarity_repair_route_matrix.tsv"
D314_RESULT = FOUNDATION / "bgs_d314_appendix_i_j_k_stationarity_profile_ridge_classifier_2026_07_02/run/d314_appendix_i_j_k_stationarity_profile_ridge_classifier_result.json"
D314_ROUTE = FOUNDATION / "bgs_d314_appendix_i_j_k_stationarity_profile_ridge_classifier_2026_07_02/run/d314_appendix_i_j_k_profile_ridge_route_matrix.tsv"
D315_RESULT = FOUNDATION / "bgs_d315_appendix_i_j_k_profile_directed_refinement_2026_07_02/run/d315_appendix_i_j_k_profile_directed_refinement_result.json"
D315_ROUTE = FOUNDATION / "bgs_d315_appendix_i_j_k_profile_directed_refinement_2026_07_02/run/d315_appendix_i_j_k_profile_directed_refinement_route_matrix.tsv"
D316_RESULT = FOUNDATION / "bgs_d316_appendix_i_j_k_bounded_mode_construction_viability_2026_07_02/run/d316_appendix_i_j_k_bounded_mode_construction_viability_result.json"
D316_ROUTE = FOUNDATION / "bgs_d316_appendix_i_j_k_bounded_mode_construction_viability_2026_07_02/run/d316_appendix_i_j_k_mode_construction_route_matrix.tsv"
D317_RESULT = FOUNDATION / "bgs_d317_obc_independent_occbin_comparator_reopening_audit_2026_07_02/run/d317_obc_independent_occbin_comparator_reopening_audit_result.json"
D317_ROUTE = FOUNDATION / "bgs_d317_obc_independent_occbin_comparator_reopening_audit_2026_07_02/run/d317_comparator_route_matrix.tsv"
D317_SMOKE = FOUNDATION / "bgs_d317_obc_independent_occbin_comparator_reopening_audit_2026_07_02/run/d317_current_surface_occbin_smoke_summary.tsv"
D318_RESULT = FOUNDATION / "bgs_d318_same_surface_official_mask_occbin_comparator_preflight_2026_07_02/run/d318_same_surface_official_mask_occbin_comparator_preflight_result.json"
D318_ROUTE = FOUNDATION / "bgs_d318_same_surface_official_mask_occbin_comparator_preflight_2026_07_02/run/d318_route_matrix.tsv"
D318_RUN = FOUNDATION / "bgs_d318_same_surface_official_mask_occbin_comparator_preflight_2026_07_02/run/d318_occbin_run_summary.tsv"
D319_RESULT = FOUNDATION / "bgs_d319_exactness_bound_nonzero_init_occbin_preflight_2026_07_02/run/d319_exactness_bound_nonzero_init_occbin_preflight_result.json"
D319_RUN = FOUNDATION / "bgs_d319_exactness_bound_nonzero_init_occbin_preflight_2026_07_02/run/d319_occbin_nonzero_init_run_summary.tsv"
D320_RESULT = FOUNDATION / "bgs_d320_pydsge_lag_state_timing_semantics_2026_07_02/run/d320_pydsge_lag_state_timing_semantics_result.json"
D321_RESULT = FOUNDATION / "bgs_d321_alias_covered_same_path_comparison_2026_07_02/run/d321_alias_covered_same_path_comparison_result.json"
D322_RESULT = FOUNDATION / "bgs_d322_observable_transform_alignment_2026_07_02/run/d322_observable_transform_alignment_result.json"
D323_RESULT = FOUNDATION / "bgs_d323_first_step_decision_rule_alignment_2026_07_02/run/d323_first_step_decision_rule_alignment_result.json"

TEX = REPORT / "bgs_human_derivation_monograph_d176.tex"
PDF = REPORT / "bgs_human_derivation_monograph_d176.pdf"
PDF_TEXT = REPORT / "bgs_human_derivation_monograph_d176_pdf_text.txt"

RESULT_JSON = RUN / "d293_final_committee_gate_matrix_result.json"
GATE_TSV = RUN / "d293_final_gate_matrix.tsv"
CODE_INDEX = RUN / "d293_code_package_index.tsv"
CLAIM_TSV = RUN / "d293_claim_verdict_table.tsv"
MANIFEST_TSV = RUN / "d293_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d293_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d293.md"
FINAL_BLOCKERS = PKG / "d293_final_blocker_matrix.md"


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def git_commit() -> str:
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    return proc.stdout.strip() or "UNKNOWN"


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def required_inputs() -> list[Path]:
    return [
        PLAN,
        D283_RESULT,
        D285_RESULT,
        D285_BRIDGE,
        D288_RESULT,
        D289_RESULT,
        D289_WINDOW,
        D290_RESULT,
        D290_MATRIX,
        D292_RESULT,
        TEX,
        PDF,
        PDF_TEXT,
        D294_RESULT,
        D282_RESULT,
        D295_RESULT,
        D296_RESULT,
        D297_RESULT,
        D298_RESULT,
        D299_RESULT,
        D300_RESULT,
        D301_RESULT,
        D302_RESULT,
        D303_RESULT,
        D304_RESULT,
        D304_MATRIX,
        D305_RESULT,
        D305_ROUTE,
        D306_RESULT,
        D306_ROUTE,
        D307_RESULT,
        D307_CERTIFICATE,
        D308_RESULT,
        D308_ROUTE,
        D309_RESULT,
        D309_ROUTE,
        D310_RESULT,
        D310_ROUTE,
        D311_RESULT,
        D311_ROUTE,
        D312_RESULT,
        D312_ROUTE,
        D313_RESULT,
        D313_ROUTE,
        D314_RESULT,
        D314_ROUTE,
        D315_RESULT,
        D315_ROUTE,
        D316_RESULT,
        D316_ROUTE,
        D317_RESULT,
        D317_ROUTE,
        D317_SMOKE,
        D318_RESULT,
        D318_ROUTE,
        D318_RUN,
        D319_RESULT,
        D319_RUN,
        D320_RESULT,
        D321_RESULT,
        D322_RESULT,
        D323_RESULT,
    ]


def build_rows() -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    d283 = read_json(D283_RESULT)
    d285 = read_json(D285_RESULT)
    d288 = read_json(D288_RESULT)
    d289 = read_json(D289_RESULT)
    d290 = read_json(D290_RESULT)
    d292 = read_json(D292_RESULT)
    d294 = read_json(D294_RESULT)
    d282 = read_json(D282_RESULT)
    d295 = read_json(D295_RESULT)
    d296 = read_json(D296_RESULT)
    d297 = read_json(D297_RESULT)
    d298 = read_json(D298_RESULT)
    d299 = read_json(D299_RESULT)
    d300 = read_json(D300_RESULT)
    d301 = read_json(D301_RESULT)
    d302 = read_json(D302_RESULT)
    d303 = read_json(D303_RESULT)
    d304 = read_json(D304_RESULT)
    d305 = read_json(D305_RESULT)
    d306 = read_json(D306_RESULT)
    d307 = read_json(D307_RESULT)
    d308 = read_json(D308_RESULT)
    d309 = read_json(D309_RESULT)
    d310 = read_json(D310_RESULT)
    d311 = read_json(D311_RESULT)
    d312 = read_json(D312_RESULT)
    d313 = read_json(D313_RESULT)
    d314 = read_json(D314_RESULT)
    d315 = read_json(D315_RESULT)
    d316 = read_json(D316_RESULT)
    d317 = read_json(D317_RESULT)
    d318 = read_json(D318_RESULT)
    d319 = read_json(D319_RESULT)
    d320 = read_json(D320_RESULT)
    d321 = read_json(D321_RESULT)
    d322 = read_json(D322_RESULT)
    d323 = read_json(D323_RESULT)
    d290_matrix = read_tsv(D290_MATRIX)
    d317_smoke = read_tsv(D317_SMOKE)
    d317_smoke_row = d317_smoke[0] if d317_smoke else {}
    d318_run = read_tsv(D318_RUN)
    d318_pass_count = sum(1 for row in d318_run if row.get("dynare_exit") == "0" and row.get("extract_exit") == "0")
    d318_binding_counts = ",".join(row.get("binding_count", "") for row in d318_run)
    d318_clamp_max = max((float(row.get("max_clamp_error") or "nan") for row in d318_run), default=float("nan"))
    d319_run = read_tsv(D319_RUN)
    d319_summary = d319.get("mapping_summary", {})
    d321_meta = d321.get("branch_meta", {})
    d322_meta = d322.get("branch_meta", {})
    d323_meta = d323.get("branch_meta", {})

    obc_boundary = next((row for row in d290_matrix if row.get("gate") == "post-D286 OBC boundary"), {})
    exact_obc = next((row for row in d290_matrix if row.get("gate", "").startswith("exact official-mask")), {})
    approx_obc = next((row for row in d290_matrix if row.get("gate", "").startswith("accepted approximation")), {})

    gates = [
        {
            "gate": "final surface authority",
            "status": "blocked_final_full_bgs",
            "evidence": (
                f"D283 verdict {d283.get('verdict')}; active-lambda paper-shadow is live restricted surface; "
                "D291 report consistency patch preserves final full-BGS nonclaim"
            ),
            "committee_claim": "restricted active-lambda paper-shadow surface only",
            "nonclaim": "no final full-BGS surface recovered",
            "next_action": "senior PI decision to narrow final target or build source-backed full-BGS active-CBL repair",
        },
        {
            "gate": "pydsge/Dynare code package",
            "status": "pass_restricted_surface_only",
            "evidence": (
                f"D285 verdict {d285.get('verdict')}; point_count {d285.get('point_count')}; "
                f"worst_abs_likelihood_residual {d285.get('worst_abs_likelihood_residual')}"
            ),
            "committee_claim": "bounded same-surface pydsge/Dynare likelihood bridge exists for active-lambda restricted surface",
            "nonclaim": "no global code identity and no final full-BGS code identity",
            "next_action": "package command index and exact paths in final report",
        },
        {
            "gate": "exact OBC or accepted approximation",
            "status": "blocked",
            "evidence": (
                f"D290 verdict {d290.get('verdict')}; exact gate {exact_obc.get('status')}; "
                f"approximation gate {approx_obc.get('status')}; boundary {obc_boundary.get('status')}; "
                f"D294 verdict {d294.get('verdict')}; "
                f"D303 verdict {d303.get('verdict')}; open local routes {d303.get('route_open_count')}; "
                f"D317 verdict {d317.get('verdict')}; current-surface OccBin smoke pass "
                f"{d317.get('current_surface_adapter_smoke_pass')}; parser/Dynare/extract exits "
                f"{d317_smoke_row.get('parser_exit')}/{d317_smoke_row.get('dynare_exit')}/{d317_smoke_row.get('extract_exit')}; "
                f"official-mask same-object comparator available {d317.get('official_mask_same_object_comparator_available')}; "
                f"D318 verdict {d318.get('verdict')}; official-mask Dynare/OccBin preflight pass count "
                f"{d318_pass_count}/{len(d318_run)}; binding counts {d318_binding_counts}; "
                f"max clamp error {d318_clamp_max}; exactness-bound frontier opened {d318.get('opens_exactness_bound_frontier')}; "
                f"D319 verdict {d319.get('verdict')}; zero/nonzero rows {len(d319_run)}; "
                f"lag-aware mapped coverage {d319_summary.get('lag_aware', {}).get('mapped_coverage_fraction_of_pydsge')}; "
                f"D320 verdict {d320.get('verdict')}; lag states in svv {d320.get('unresolved_all_in_svv')}; "
                f"D321 verdict {d321.get('verdict')}; alias coverage {d321.get('alias_coverage_ok')}; "
                f"D321 exact-name max path diff {d321_meta.get('dynare_nonzero_exact_name_piecewise', {}).get('max_abs_diff_all_common')}; "
                f"D322 verdict {d322.get('verdict')}; observable overlap {d322.get('observable_overlap_ok')}; "
                f"D322 exact-name max observable diff {d322_meta.get('dynare_nonzero_exact_name_piecewise', {}).get('max_abs_diff_all_overlap')}; "
                f"D323 verdict {d323.get('verdict')}; Dynare first-step internal reconstruction ok {d323.get('dynare_internal_reconstruction_ok')}; "
                f"D323 exact-name first-step observable max diff {d323_meta.get('dynare_nonzero_exact_name', {}).get('obs_first_max_abs_diff')}"
            ),
            "committee_claim": "official-mask OBC remains nonaccepted; same-surface Dynare/OccBin constructibility exists, but pydsge-Dynare same-object matching is blocked at first-step state/shock/timing alignment",
            "nonclaim": "no exact structural lower-bound validation and no accepted approximation-error bound",
            "next_action": "D319-D323 close the lag-alias and observable-transform subquestions and show the remaining exact-OBC frontier is a first-step same-object repair: audit pydsge shock/residual units, state scaling, and timing against Dynare's level-space first-step decision rule before any full-path approximation certificate",
        },
        {
            "gate": "structural QE/CBL effect-size validation",
            "status": "blocked_by_obc",
            "evidence": (
                f"D290 OBC boundary rejects structural promotion; D294 verdict {d294.get('verdict')}; "
                f"D317 verdict {d317.get('verdict')}; D318 verdict {d318.get('verdict')}; "
                f"D319 verdict {d319.get('verdict')}; D321 verdict {d321.get('verdict')}; "
                f"D322 verdict {d322.get('verdict')}; D323 verdict {d323.get('verdict')}; "
                "stored-output/runtime replay, adapter-smoke evidence, same-surface official-mask Dynare/OccBin preflight, and alias-covered pydsge/Dynare diagnostics remain separate from exact same-object structural validation"
            ),
            "committee_claim": "author-output headline replay plus same-surface Dynare/OccBin official-mask constructibility and narrowed first-step pydsge-Dynare mismatch with explicit limits",
            "nonclaim": "no independently validated structural QE/CBL effect sizes",
            "next_action": "solve the D323 first-step same-object state/shock-unit/timing mismatch and pass a quantitative same-object error-bound check before any structural effect-size claim",
        },
        {
            "gate": "posterior/convergence",
            "status": "blocked_publication_grade",
            "evidence": (
                f"D289 status {d289.get('status')}; structure {d289.get('structure_status')}; "
                f"HDF shape {d289.get('hdf_shape')}; "
                f"D282 verdict {d282.get('verdict')}; "
                f"D302 verdict {d302.get('verdict')}; aligned anchors {d302.get('aligned_anchor_count')}/{d302.get('anchor_count')}"
            ),
            "committee_claim": "sampler-backed diagnostic evidence and exact table-summary route with cautions",
            "nonclaim": "no publication-grade posterior convergence certificate",
            "next_action": "accepted posterior protocol on restricted active-lambda surface; do not revise the surface from synthetic ridge evidence alone",
        },
        {
            "gate": "validation on selected surface",
            "status": "partial_restricted_only",
            "evidence": (
                "D285 active-lambda bridge exists; "
                f"D295 verdict {d295.get('verdict')}; "
                f"D296 verdict {d296.get('verdict')}; "
                f"D296 worst_abs_likelihood_residual {d296.get('worst_abs_likelihood_residual')}; "
                f"D297 verdict {d297.get('verdict')}; "
                f"D297 max_profile_best_minus_scale_truth_lprob {d297.get('max_profile_best_minus_scale_truth_lprob')}; "
                f"D298 verdict {d298.get('verdict')}; "
                f"D298 material_winner_fraction {d298.get('material_winner_fraction')}; "
                f"D298 winner_dimensions {d298.get('winner_dimensions')}; "
                f"D299 dominant_geometry {d299.get('dominant_geometry')}; "
                f"D299 combined_theta_sigma_ridge_count {d299.get('combined_theta_sigma_ridge_count')}; "
                f"D300 verdict {d300.get('verdict')}; "
                f"D300 ridge_fraction {d300.get('combined_theta_sigma_ridge_fraction')}; "
                f"D300 persistence_ratio_gain {d300.get('persistence_ratio_gain')}; "
                f"D301 verdict {d301.get('verdict')}; "
                f"D301 holdout_pass_count {d301.get('holdout_pass_count')}/{d301.get('path_count')}; "
                f"D301 mean_holdout_llike_gain_per_obs {d301.get('mean_holdout_llike_gain_per_obs')}; "
                f"D302 verdict {d302.get('verdict')}; "
                f"D302 aligned_anchor_count {d302.get('aligned_anchor_count')}/{d302.get('anchor_count')}; "
                f"D302 mean_best_lprob_gain {d302.get('mean_best_lprob_gain')}; "
                "D246 accepted-equivalent synthetic evidence does not transfer to active-lambda"
            ),
            "committee_claim": "bounded active-lambda likelihood bridge and generated-data pydsge/Dynare parity evidence; active-lambda synthetic recovery/profile geometry is systematically open as a theta-shock-variance ridge that persists, shrinks in long samples, and passes a bounded train/holdout transfer check, but actual-data posterior ridge alignment is only 2 of 4 anchors",
            "nonclaim": "no active-lambda posterior recovery certificate, no publication-grade known-DGP recovery certificate, and no final full-BGS validation",
            "next_action": "prioritize posterior sampler diagnostics or non-ridge blockers; do not make a surface-revision decision from synthetic ridge evidence alone",
        },
        {
            "gate": "Appendix I--L same-object route",
            "status": "blocked_public_route",
            "evidence": (
                f"D292 verdict {d292.get('verdict')}; code_added {d292.get('code_added')}; "
                f"output_status {d292.get('output_status_d292')}; "
                f"D304 verdict {d304.get('verdict')}; "
                f"object_count {d304.get('object_count')}; "
                f"same_object_published_output_routes {len(d304.get('objects_with_same_object_published_output_route', []))}; "
                f"D305 verdict {d305.get('verdict')}; "
                f"Appendix I source-seed ndim {d305.get('source_seed', {}).get('ndim')}; "
                f"Appendix I source-seed finite_status {d305.get('source_seed', {}).get('finite_status')}; "
                f"D306 verdict {d306.get('verdict')}; "
                f"Appendix J/K seed pass_count {d306.get('pass_count')}/{d306.get('seed_count')}; "
                f"D307 verdict {d307.get('verdict')}; "
                f"Appendix L missing_contract_count {d307.get('missing_contract_count')}; "
                f"D308 verdict {d308.get('verdict')}; "
                f"Appendix J strict seed pass_count {d308.get('pass_count')}/{d308.get('seed_count')}; "
                f"D309 verdict {d309.get('verdict')}; "
                f"Appendix I/J/K mode-ready candidates {d309.get('ready_count')}/{d309.get('seed_count')}; "
                f"D310 verdict {d310.get('verdict')}; "
                f"bounded improved candidates {d310.get('improved_count')}/{d310.get('seed_count')}; "
                f"D311 verdict {d311.get('verdict')}; "
                f"curvature-feasible candidates {d311.get('curvature_feasible_count')}/{d311.get('seed_count')}; "
                f"D312 verdict {d312.get('verdict')}; "
                f"proposal-cloud warnings {d312.get('warning_count')}/{d312.get('seed_count')}; "
                f"D313 verdict {d313.get('verdict')}; "
                f"stationarity partial warnings {d313.get('partial_count')}/{d313.get('seed_count')}; "
                f"D314 verdict {d314.get('verdict')}; "
                f"classifications {d314.get('classification_counts')}; "
                f"D315 verdict {d315.get('verdict')}; "
                f"profile-directed refinement partial warnings {d315.get('partial_count')}/{d315.get('seed_count')}; "
                f"D316 verdict {d316.get('verdict')}; "
                f"mode-construction partial warnings {d316.get('partial_count')}/{d316.get('seed_count')}"
            ),
            "committee_claim": "current public route lacks I--L same-object published-output artifacts; Appendix I has a package-local endogenous-QE pydsge source seed; Appendix J has two strict finite pre-crisis no-balance-sheet-observable seeds with the excluded prior rows removed; Appendix K has a finite extended-sample benchmark seed; D309 upgrades all four I/J/K seeds to bounded local mode-ready candidates; D310 adds concrete bounded improved candidate vectors for all four I/J/K seeds; D311 finds all four D310 candidates curvature-feasible under bounded diagonal finite-difference checks; D312 creates finite proposal-scale artifacts but finds stationarity warnings for all four seeds; D313 improves all four candidates substantially while preserving those stationarity warnings; D314 classifies all four persistent warnings as candidate-repair insufficiency because the top one-dimensional profiles keep improving at the diagnostic grid edge and half-scale profiles still improve; D315 runs one bounded profile-directed refinement and improves all four centers again, but all four still fail the post-refinement stationarity gate; D316 then runs a formal bounded deterministic mode-construction ladder, accepts 96 finite improving moves for each seed, and improves all four centers again, but every seed still fails the final cloud screen with improvement rates around 0.48 to 0.49 and best remaining local gains between about 13.6 and 25.8 log units, so the current Appendix I/J/K route is pre-sampler blocked rather than sampler-ready; Appendix L has a no-run source/code constructibility certificate because borrower/private-loan variables, steady states, observable/data contract, priors, and posterior/output route are missing from the captured executable package",
            "nonclaim": "no Appendix I/J/K certified posterior mode, full Hessian/covariance matrix, posterior sampler, table, figure, or counterfactual replication; D312/D313/D314/D315/D316 do not authorize MCMC launch; no Appendix L runtime seed; no paper-error claim; no private-material absence claim",
            "next_action": "preserve Appendix I/J/K as pre-sampler blocked under the current bounded deterministic route, or design a stronger explicitly reviewed mode protocol; for L, write the source-led borrower-household derivation and steady-state/observable contract before any runtime seed",
        },
        {
            "gate": "main Figures 4--5 draw-count evidence",
            "status": "pass_author_style_draw_count_only",
            "evidence": f"D288 verdict {d288.get('verdict')}",
            "committee_claim": "full published-draw-count author-style sampler evidence for Figures 4--5",
            "nonclaim": "no pixel/coordinate identity, independent Dynare IRF validation, or OBC validation",
            "next_action": "optional coordinate/pixel identity if committee requires printed-figure identity",
        },
        {
            "gate": "report readability and PDF artifact",
            "status": "pass_boundary_report_after_d293_patch",
            "evidence": "D293 final verdict section states supported claims, unsupported claims, gate matrix, and reopening conditions",
            "committee_claim": "reader-facing resolved-or-blocked report can be submitted as a reconstruction boundary report after PDF rebuild",
            "nonclaim": "not a final full-BGS replication report",
            "next_action": "preserve PDF/text hash with any future report edit",
        },
    ]

    claims = [
        {
            "claim": "final full-BGS replication",
            "verdict": "not_supported",
            "evidence": "surface, OBC, posterior, validation, and appendix gates remain blocked",
        },
        {
            "claim": "restricted active-lambda paper-shadow reconstruction",
            "verdict": "supported_with_limits",
            "evidence": "D283 surface-of-record, D285 multipoint bridge, D291 report consistency",
        },
        {
            "claim": "author-output headline replay",
            "verdict": "supported_with_limits",
            "evidence": "prior author-output/table/figure evidence; not reclassified as structural validation",
        },
        {
            "claim": "exact structural QE/CBL effects",
            "verdict": "not_supported",
            "evidence": "D290 OBC/approximation gate rejected",
        },
        {
            "claim": "Appendix I--L same-object replication",
            "verdict": "not_supported_public_route_blocked",
            "evidence": "D292 public route unchanged and same-object artifacts absent; D304 maps partial local constructibility; D305 passes an Appendix I endogenous-QE pydsge source-seed preflight; D306 passes Appendix K extended-sample and initial Appendix J seed preflights; D307 certifies Appendix L as no-run pending source-led borrower-model contracts; D308 repairs Appendix J prior scope and passes two strict finite pre-crisis seeds; D309 classifies all four I/J/K local seeds as bounded mode-ready candidates; D310 produces concrete improved bounded candidate vectors for all four I/J/K seeds; D311 classifies all four D310 candidates as bounded diagonal-curvature-feasible; D312 creates finite proposal-scale artifacts but flags all four candidates as locally improvable warm starts rather than sampler-ready modes; D313 improves all four warm starts by 397--813 log units but leaves stationarity warnings; D314 classifies the warnings as candidate-repair insufficiency, not sampler readiness; D315 improves all four again but leaves post-refinement stationarity warnings; D316 bounded mode-construction improves all four again but still leaves all four final cloud screens partial; zero Appendix I--L published-output same-object routes are captured",
        },
    ]

    code_index = [
        {
            "component": "active-lambda pydsge YAML",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d285_active_lambda_multipoint_pydsge_dynare_bridge_2026_07_01/local_inputs/bgs_rnk_exo_l68a_d279_paper_shadow_active_lambda.yaml",
            "role": "restricted active-lambda pydsge input copy",
            "status": "package_local",
        },
        {
            "component": "active-lambda Dynare mod",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d285_active_lambda_multipoint_pydsge_dynare_bridge_2026_07_01/local_inputs/d279_paper_shadow_active_lambda_runtime.mod",
            "role": "restricted active-lambda Dynare replay file",
            "status": "package_local",
        },
        {
            "component": "active-lambda bridge script",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d285_active_lambda_multipoint_pydsge_dynare_bridge_2026_07_01/run/d285_active_lambda_multipoint_pydsge_dynare_bridge.py",
            "role": "four-point pydsge/Dynare bridge",
            "status": "pass_restricted",
        },
        {
            "component": "active-lambda synthetic parity script",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d296_active_lambda_same_surface_synthetic_validation_2026_07_02/run/d296_active_lambda_same_surface_synthetic_validation.py",
            "role": "zero-shock and nonzero generated-data pydsge/Dynare parity",
            "status": "pass_restricted_recovery_open",
        },
        {
            "component": "active-lambda recovery/profile localizer script",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d297_active_lambda_synthetic_recovery_profile_localizer_2026_07_02/run/d297_active_lambda_synthetic_recovery_profile_localizer.py",
            "role": "bounded local profile check on D296 active-lambda synthetic paths",
            "status": "geometry_open_restricted",
        },
        {
            "component": "active-lambda recovery reference distribution script",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d298_active_lambda_recovery_reference_distribution_2026_07_02/run/d298_active_lambda_recovery_reference_distribution.py",
            "role": "eight-path active-lambda profile-winner frequency diagnostic",
            "status": "systematic_geometry_open_restricted",
        },
        {
            "component": "active-lambda profile geometry classifier script",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d299_active_lambda_profile_geometry_classifier_2026_07_02/run/d299_active_lambda_profile_geometry_classifier.py",
            "role": "theta-shock-variance ridge classifier on D298 paths",
            "status": "theta_sigma_ridge_classified_restricted",
        },
        {
            "component": "active-lambda long-sample ridge persistence script",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d300_active_lambda_long_sample_ridge_persistence_2026_07_02/run/d300_active_lambda_long_sample_ridge_persistence.py",
            "role": "372-observation ridge persistence diagnostic",
            "status": "ridge_persists_but_shrinks_restricted",
        },
        {
            "component": "active-lambda train/holdout identification validation script",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d301_active_lambda_train_holdout_identification_validation_2026_07_02/run/d301_active_lambda_train_holdout_identification_validation.py",
            "role": "bounded first-half to second-half ridge transfer diagnostic",
            "status": "holdout_validated_with_limits_restricted",
        },
        {
            "component": "actual-data active-lambda posterior ridge alignment script",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d302_actual_data_active_lambda_posterior_ridge_alignment_2026_07_02/run/d302_actual_data_active_lambda_posterior_ridge_alignment.py",
            "role": "bounded actual-data posterior ridge alignment diagnostic around D279-D282 anchors",
            "status": "ridge_not_aligned_enough_for_surface_revision",
        },
        {
            "component": "OBC boundary certificate",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d290_post_d286_obc_boundary_certificate_2026_07_02/committee_obc_boundary_certificate_post_d286.md",
            "role": "post-D286 exact-OBC/approximation boundary",
            "status": "rejects_gate",
        },
        {
            "component": "OBC no-local-reopening-route certificate",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d303_obc_no_local_reopening_route_boundary_2026_07_02/committee_obc_no_local_reopening_route_certificate_d303.md",
            "role": "certifies no current package-local OBC reopening route after D261/D286/D290/D294",
            "status": "no_local_route_certified",
        },
        {
            "component": "OBC independent OccBin comparator reopening audit",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d317_obc_independent_occbin_comparator_reopening_audit_2026_07_02/committee_obc_occbin_reopening_certificate_d317.md",
            "role": "shows Dynare/OccBin tooling and current-surface adapter smoke are available, but same-object official-mask comparator remains absent",
            "status": "constructibility_smoke_pass_gate_blocked",
        },
        {
            "component": "same-surface official-mask Dynare OccBin preflight",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d318_same_surface_official_mask_occbin_comparator_preflight_2026_07_02/run/d318_same_surface_official_mask_occbin_comparator_preflight.py",
            "role": "generates baseline and official-mask Dynare/OccBin paths on the selected active-lambda surface and exposes headline quantities while preserving the initial-state and shock-unit blocker",
            "status": "constructibility_preflight_pass_exactness_bound_first_step_blocked",
        },
        {
            "component": "nonzero-init official-mask OccBin preflight",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d319_exactness_bound_nonzero_init_occbin_preflight_2026_07_02/run/d319_exactness_bound_nonzero_init_occbin_preflight.py",
            "role": "injects D286 pydsge initial state into branch-specific Dynare/OccBin runs and records mapping coverage",
            "status": "runtime_pass_mapping_alias_frontier_narrowed",
        },
        {
            "component": "pydsge lag-state timing semantics diagnostic",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d320_pydsge_lag_state_timing_semantics_2026_07_02/run/d320_pydsge_lag_state_timing_semantics.py",
            "role": "classifies remaining pydsge `_lag` states as generated state-space memory for mixed lead/lag variables",
            "status": "alias_semantics_classified_deeper_harness_required",
        },
        {
            "component": "alias-covered pydsge-Dynare path comparison",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d321_alias_covered_same_path_comparison_2026_07_02/run/d321_alias_covered_same_path_comparison.py",
            "role": "tests pydsge simulated paths against D319 Dynare paths after alias-covering generated lag states",
            "status": "material_path_mismatch_exact_comparator_blocked",
        },
        {
            "component": "observable-transform alignment diagnostic",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d322_observable_transform_alignment_2026_07_02/run/d322_observable_transform_alignment.py",
            "role": "tests pydsge `o_func` observables against D319 Dynare observable endogenous paths",
            "status": "observable_transform_material_mismatch",
        },
        {
            "component": "first-step decision-rule alignment diagnostic",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d323_first_step_decision_rule_alignment_2026_07_02/run/d323_first_step_decision_rule_alignment.py",
            "role": "verifies Dynare first-step reconstruction after adding steady-state constants and localizes pydsge-Dynare mismatch to the first step",
            "status": "dynare_internal_ok_cross_engine_first_step_mismatch",
        },
        {
            "component": "author sampler convergence dossier",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d289_author_sampler_posterior_convergence_dossier_2026_07_01/run/d289_author_sampler_posterior_convergence_dossier.py",
            "role": "captured sampler posterior/convergence diagnostics",
            "status": "diagnostic_not_publication_grade",
        },
        {
            "component": "Appendix I--L public route freshness",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d292_appendix_i_l_public_route_freshness_2026_07_02/run/d292_appendix_i_l_public_route_freshness.py",
            "role": "same-object route freshness audit",
            "status": "public_route_blocked",
        },
        {
            "component": "Appendix I--L same-object constructibility audit",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d304_appendix_i_l_same_object_constructibility_2026_07_02/run/d304_appendix_i_l_same_object_constructibility.py",
            "role": "source-grounded constructibility matrix for Appendix I/J/K/L objects",
            "status": "partial_constructibility_posterior_blocked",
        },
        {
            "component": "Appendix I endogenous-QE source seed",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d305_appendix_i_endogenous_qe_source_seed_preflight_2026_07_02/run/d305_appendix_i_endogenous_qe_source_seed_preflight.py",
            "role": "package-local Appendix I pydsge parse/setup/finite-probability seed with phi_qeb/phi_qek priors",
            "status": "source_seed_preflight_pass_no_posterior",
        },
        {
            "component": "Appendix J/K sample-variant seeds",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d306_appendix_j_k_sample_variant_seed_preflight_2026_07_02/run/d306_appendix_j_k_sample_variant_seed_preflight.py",
            "role": "package-local Appendix J pre-crisis and Appendix K extended-sample parse/setup/finite-probability seeds",
            "status": "seed_preflight_pass_no_posterior; Appendix J strict prior scope superseded by D308",
        },
        {
            "component": "Appendix L borrower-model no-run certificate",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d307_appendix_l_borrower_model_source_preflight_2026_07_02/d307_appendix_l_no_run_constructibility_certificate.md",
            "role": "source-led inventory and missing-contract ledger for Appendix L borrower-household model",
            "status": "no_run_constructibility_certificate_runtime_not_nominated",
        },
        {
            "component": "Appendix J strict prior-scope seeds",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d308_appendix_j_strict_prior_scope_repair_2026_07_02/run/d308_appendix_j_strict_prior_scope_repair.py",
            "role": "strict Appendix J pre-crisis seed repair with excluded Fed-balance-sheet/CBL/purchase prior rows removed",
            "status": "strict_seed_preflight_pass_no_posterior",
        },
        {
            "component": "Appendix I/J/K bounded mode-readiness ladder",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py",
            "role": "bounded local-neighborhood pydsge objective checks for Appendix I, strict Appendix J, and Appendix K seeds",
            "status": "mode_ready_candidate_no_posterior_no_replication",
        },
        {
            "component": "Appendix I/J/K bounded mode-candidate artifacts",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d310_appendix_i_j_k_bounded_mode_candidate_artifacts_2026_07_02/run/d310_appendix_i_j_k_bounded_mode_candidates.py",
            "role": "bounded coordinate-search candidate vectors and objective-improvement traces for Appendix I, strict Appendix J, and Appendix K seeds",
            "status": "improved_candidate_vectors_no_certified_mode_no_posterior",
        },
        {
            "component": "Appendix I/J/K bounded curvature feasibility",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d311_appendix_i_j_k_bounded_curvature_feasibility_2026_07_02/run/d311_appendix_i_j_k_bounded_curvature_feasibility.py",
            "role": "bounded diagonal finite-difference curvature feasibility checks around the D310 candidates",
            "status": "curvature_feasible_no_certified_mode_no_covariance_no_posterior",
        },
        {
            "component": "Appendix I/J/K bounded proposal-cloud preflight",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d312_appendix_i_j_k_bounded_proposal_cloud_preflight_2026_07_02/run/d312_appendix_i_j_k_bounded_proposal_cloud_preflight.py",
            "role": "conservative proposal-scale artifacts and deterministic proposal-cloud stationarity preflight around D310/D311 candidates",
            "status": "finite_clouds_with_stationarity_warning_no_sampler",
        },
        {
            "component": "Appendix I/J/K bounded stationarity repair",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d313_appendix_i_j_k_bounded_stationarity_repair_2026_07_02/run/d313_appendix_i_j_k_bounded_stationarity_repair.py",
            "role": "bounded D312-direction warm-start improvement and post-repair stationarity recheck",
            "status": "large_candidate_improvements_stationarity_warning_persists_no_sampler",
        },
        {
            "component": "Appendix I/J/K stationarity profile-ridge classifier",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d314_appendix_i_j_k_stationarity_profile_ridge_classifier_2026_07_02/run/d314_appendix_i_j_k_stationarity_profile_ridge_classifier.py",
            "role": "bounded 1D and 2D profile classification of persistent post-D313 stationarity warnings",
            "status": "candidate_repair_insufficiency_no_sampler",
        },
        {
            "component": "Appendix I/J/K profile-directed refinement",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d315_appendix_i_j_k_profile_directed_refinement_2026_07_02/run/d315_appendix_i_j_k_profile_directed_refinement.py",
            "role": "bounded D314-direction warm-start refinement and post-refinement cloud recheck",
            "status": "large_candidate_improvements_stationarity_warning_persists_no_sampler",
        },
        {
            "component": "Appendix I/J/K bounded mode-construction viability",
            "path": "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d316_appendix_i_j_k_bounded_mode_construction_viability_2026_07_02/run/d316_appendix_i_j_k_bounded_mode_construction_viability.py",
            "role": "formal bounded deterministic cloud/retry ladder after D315",
            "status": "pre_sampler_blocked_after_bounded_mode_ladder",
        },
    ]

    all_pass = all(row["status"].startswith("pass") for row in gates)
    summary = {
        "all_final_gates_pass": all_pass,
        "blocked_gates": [row["gate"] for row in gates if "blocked" in row["status"] or row["status"].startswith("partial") or row["status"].startswith("needs")],
        "verdict": "D293_FINAL_COMMITTEE_SUBMISSION_GATE_PASS" if all_pass else "D293_RESOLVED_OR_BLOCKED_FINAL_COMMITTEE_REPORT",
    }
    return gates, claims, code_index, summary


def write_markdown(gates: list[dict[str, Any]], claims: list[dict[str, Any]], code_index: list[dict[str, Any]], summary: dict[str, Any]) -> None:
    gate_lines = "\n".join(
        f"| {row['gate']} | {row['status']} | {row['committee_claim']} | {row['nonclaim']} | {row['next_action']} |"
        for row in gates
    )
    claim_lines = "\n".join(f"| {row['claim']} | {row['verdict']} | {row['evidence']} |" for row in claims)
    blocker_lines = "\n".join(f"- {gate}" for gate in summary["blocked_gates"])

    FINAL_BLOCKERS.write_text(
        f"""# D293 Final Blocker Matrix

Date: 2026-07-02

Verdict:

```text
{summary['verdict']}
```

## Gate Matrix

| gate | status | committee claim | nonclaim | next action |
| --- | --- | --- | --- | --- |
{gate_lines}

## Claim Verdicts

| claim | verdict | evidence |
| --- | --- | --- |
{claim_lines}

## Remaining Blocked Or Partial Gates

{blocker_lines}
""",
        encoding="utf-8",
    )

    PHASE_RESULT.write_text(
        f"""# D293 Phase Result: Final Committee Closure Gate Matrix

Date: 2026-07-02

Verdict: `{summary['verdict']}`

D293 aggregates D283--D323 into one final committee gate matrix. The result is
resolved-or-blocked rather than final replication: active-lambda paper-shadow
is the live restricted surface, but final full-BGS replication remains blocked
by final-surface authority, exact OBC or accepted approximation, structural
QE/CBL effect-size validation, publication-grade posterior convergence,
Appendix I--L same-object route, and final-surface validation. D304 maps
the Appendix I--L route more sharply, D305 advances Appendix I from
paper-level constructibility to a package-local pydsge source-seed preflight:
the endogenous-QE YAML with source-backed `phi_qeb` and `phi_qek` priors
parses, loads data, and returns finite probability at a declared test vector,
and D306 advances Appendix K from data-window constructibility to a finite
package-local seed preflight. D308 repairs Appendix J's prior-scope issue:
both plausible pre-crisis endpoints now have strict finite seeds with the
excluded Fed-balance-sheet, CBL, and purchase-process prior rows removed from
estimation. D309 runs bounded local-neighborhood pydsge objective checks on
Appendix I, strict Appendix J, and Appendix K. All four I/J/K seeds have finite
base kernels and finite probes in every tested one-dimensional direction, so
they are mode-ready candidates for a later explicitly planned appendix
posterior frontier. D305, D306, D308, and D309 do not provide Appendix I/J/K
posterior, table, figure, or counterfactual routes. D310 adds bounded
coordinate-search candidate vectors for all four I/J/K seeds, with finite
objective improvements and saved candidate artifacts; those candidates are not
certified posterior modes and do not include Hessian, covariance, sampler, or
published-output evidence. D311 runs bounded diagonal finite-difference
curvature checks around those D310 candidates. All four pass the declared
curvature-feasibility screen, which nominates a later explicitly planned
covariance or posterior frontier, but still does not provide a certified mode,
full Hessian, covariance matrix, sampler, table, or figure. D312 then builds
conservative proposal-scale artifacts and tests deterministic proposal clouds.
All four clouds are finite, but all four also have stationarity warnings:
roughly half of the tested local proposal points improve on the candidate
center. That blocks a direct sampler launch from D310/D311; the candidates are
warm starts requiring bounded stationarity improvement, not sampler-ready
modes. D313 then performs a bounded D312-direction repair. It improves all four
candidate centers by large amounts, but the post-repair proposal clouds still
have roughly half of local points improving on the center. D314 runs the
bounded profile/ridge classifier required by that warning. It classifies all
four I/J/K warm starts as candidate-repair insufficient: the top
one-dimensional profiles keep improving at the diagnostic grid edge, the
half-scale profiles still improve, and paired moves are plain two-dimensional
climbs rather than a ridge certificate. The next I/J/K frontier is therefore
bounded profile-directed candidate repair or mode construction, still not
MCMC. D315 performs one such bounded profile-directed refinement. It again
improves all four centers substantially, but it does not clear the
post-refinement cloud screen: all four still have roughly half of local points
improving on the center. The next I/J/K frontier is therefore a more formal
bounded mode-construction protocol or an explicit pre-sampler blocker, not
MCMC. D316 performs that bounded mode-construction viability ladder. It accepts
96 finite improving moves for each seed and again improves all four objective
values, but it exhausts the declared six rounds without clearing any final
cloud screen: final improvement rates remain about 0.48--0.49 and best
remaining cloud gains remain between about 13.6 and 25.8 log units. Under the
current bounded deterministic route, Appendix I/J/K are therefore
pre-sampler blocked rather than sampler-ready. D307 inventories Appendix L and
writes a no-run
constructibility certificate: the official appendix is source-rich, but the
captured executable package lacks the borrower/private-loan state-control set,
steady-state contract, observable/data contract, prior/test-vector contract,
and posterior/output route needed before a legitimate runtime seed.

D317--D323 materially sharpen the lower-bound/counterfactual frontier. D317
showed that the selected active-lambda surface can be put through a small
Dynare/OccBin adapter smoke test. D318 then generated baseline plus all four
official-mask Dynare/OccBin paths on that same selected surface. All five
preflight paths parse, run, extract finite headline quantities, bind for seven
periods, and clamp at machine precision. D319 repaired the nonzero-initial-state
preflight: zero, exact-name nonzero, and lag-aware nonzero Dynare/OccBin
branches all run and extract finite 185-by-90 paths. D320 classifies the six
remaining pydsge `_lag` entries as pydsge-generated state-space memory for
mixed lead/lag variables. D321 accepts that alias coverage, but the
alias-covered pydsge and Dynare paths still differ materially. D322 shows that
using pydsge's observable transform does not remove the mismatch. D323 then
localizes the issue to the first transition: Dynare's first row is internally
reconstructed to numerical precision after adding `oo_.dr.ys`/observable
constants, while pydsge and Dynare still disagree materially at the first step.
This is a real constructibility and localization advance, but it is not exact
OBC validation. The next OBC frontier is therefore a first-step same-object
state/shock-unit/timing repair, not another broad search for any OccBin route.

D293 report action completed: the gate matrix and final verdict language have
been integrated into the final verdict chapter, the PDF has been rebuilt, and
the extracted text has been checked for the key supported-claim, unsupported-
claim, gate-matrix, and reopening-condition language. The PDF hash recorded by
the result JSON is authoritative for this D293 close.
""",
        encoding="utf-8",
    )

    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D293 Gate Matrix

The final committee status is now a single resolved-or-blocked matrix.
No current evidence supports a final full-BGS replication claim. The strongest
supported object is a restricted active-lambda paper-shadow reconstruction
with bounded pydsge/Dynare bridge evidence and author-output replication
evidence. Appendix I now additionally has a package-local endogenous-QE
pydsge source seed. Appendix J now has two strict finite package-local
pre-crisis seeds, and Appendix K has a finite extended-sample seed. D309
classifies all four I/J/K seeds as bounded local mode-ready candidates, and
D310 adds concrete bounded improved candidate vectors. D311 adds bounded
diagonal-curvature feasibility around those candidates. D312 adds finite
proposal-scale artifacts but also stationarity warnings. D313 improves the
warm starts but leaves those warnings in place. D314 classifies the warnings
as candidate-repair insufficiency, not ridge evidence or sampler readiness.
D315 improves all four centers again but leaves post-refinement stationarity
warnings in place.
D316 then runs the declared bounded mode-construction ladder and still leaves
all four final cloud screens partial.
These are route seeds, mode-readiness diagnostics, candidate artifacts,
curvature screens, proposal preflights, bounded stationarity repairs, and
profile classifiers, not certified posterior modes, covariance matrices,
posterior samplers, tables, or figure replications. Appendix L now has a
source-led no-run certificate rather
than a runtime seed; that is the correct status until the borrower-household
model contracts are derived.

The decisive scientific veto remains exact OBC or accepted approximation for
the official masks. D318 gives a concrete same-surface Dynare/OccBin
official-mask preflight; D319-D323 then show that nonzero-init runtime,
lag-alias semantics, and pydsge observable transforms are not enough to obtain
a same-object match. Dynare internally reconstructs its own first step after
adding steady-state/reporting constants, but pydsge and Dynare disagree
materially already at that first step. Without repairing that state/shock-unit
and timing contract, the QE/CBL effect sizes cannot be promoted to
independently validated structural lower-bound effects.

The D293 report action is closed as a boundary-report artifact: the final
verdict chapter is integrated, the PDF is rebuilt, and the result JSON records
the current PDF hash. This is not a final replication claim.
""",
        encoding="utf-8",
    )


def main() -> int:
    start = time.time()
    missing = [rel(path) for path in required_inputs() if not path.exists()]
    if missing:
        result = {
            "verdict": "D293_BLOCKED_PENDING_MISSING_EVIDENCE",
            "missing_inputs": missing,
            "wall_time_seconds": time.time() - start,
        }
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True))
        return 1

    gates, claims, code_index, summary = build_rows()
    write_tsv(GATE_TSV, gates, ["gate", "status", "evidence", "committee_claim", "nonclaim", "next_action"])
    write_tsv(CLAIM_TSV, claims, ["claim", "verdict", "evidence"])
    write_tsv(CODE_INDEX, code_index, ["component", "path", "role", "status"])
    write_markdown(gates, claims, code_index, summary)

    manifest_rows = []
    for artifact, path in [
        ("gate_matrix", GATE_TSV),
        ("claim_verdict_table", CLAIM_TSV),
        ("code_package_index", CODE_INDEX),
        ("final_blocker_matrix", FINAL_BLOCKERS),
        ("phase_result", PHASE_RESULT),
        ("senior_readout", SENIOR_READOUT),
    ]:
        manifest_rows.append({"artifact": artifact, "path": rel(path), "sha256": sha256(path)})
    write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "path", "sha256"])

    result = {
        "verdict": summary["verdict"],
        "all_final_gates_pass": summary["all_final_gates_pass"],
        "blocked_gates": summary["blocked_gates"],
        "git_commit": git_commit(),
        "python": sys.executable,
        "platform": platform.platform(),
        "wall_time_seconds": time.time() - start,
        "plan": rel(PLAN),
        "report_pdf": rel(PDF),
        "report_pdf_sha256": sha256(PDF),
        "artifacts": {row["artifact"]: row["path"] for row in manifest_rows},
        "nonclaims": [
            "no_final_bgs_truth",
            "no_paper_error_claim",
            "no_publication_grade_posterior",
            "no_structural_qe_cbl_effect_size_validation",
            "no_appendix_i_l_same_object_replication",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
