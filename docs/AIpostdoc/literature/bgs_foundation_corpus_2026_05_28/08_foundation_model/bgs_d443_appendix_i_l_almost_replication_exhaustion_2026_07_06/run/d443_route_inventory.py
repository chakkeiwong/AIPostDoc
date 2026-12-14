#!/usr/bin/env python3
"""Build D443 Appendix I-L almost-replication route inventory."""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[7]
BASE = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
)
OUT = BASE / "bgs_d443_appendix_i_l_almost_replication_exhaustion_2026_07_06/run"


LANES = {
    "I": {
        "published_targets": "Tables I.2-I.3; Figures I.9-I.10",
        "candidate_vectors": [
            "bgs_d433_appendix_i_qe_anchor_directed_refinement_2026_07_05/local_outputs/appendix_i_qe_anchor_d433_candidate.json",
            "bgs_d434_appendix_i_sigqek_source_boundary_2026_07_05/local_outputs/appendix_i_sigqek_d434_candidate.json",
        ],
        "yaml_data_model_routes": [
            "bgs_d305_appendix_i_endogenous_qe_source_seed_preflight_2026_07_02/local_inputs/bgs_rnk_exo_appendix_i_endogenous_qe_d305_source_seed.yaml",
            "bgs_d305_appendix_i_endogenous_qe_source_seed_preflight_2026_07_02/local_inputs/BGS_est_data_d305_source_copy.csv",
        ],
        "route_matrices": [
            "bgs_d305_appendix_i_endogenous_qe_source_seed_preflight_2026_07_02/run/d305_appendix_i_source_seed_route_matrix.tsv",
            "bgs_d432_appendix_i_source_table_anchor_closure_2026_07_05/run/d432_appendix_i_route_matrix.tsv",
            "bgs_d433_appendix_i_qe_anchor_directed_refinement_2026_07_05/run/d433_appendix_i_route_matrix.tsv",
            "bgs_d434_appendix_i_sigqek_source_boundary_2026_07_05/run/d434_route_matrix.tsv",
        ],
        "table_routes": [
            "bgs_d432_appendix_i_source_table_anchor_closure_2026_07_05/run/d432_appendix_i_variant_evaluation.tsv",
        ],
        "figure_routes": [],
        "extraction_routes": [],
        "latest_authority": "D434 sig_qe_k source-surface tension",
    },
    "J": {
        "published_targets": "Tables J.4-J.5; Figures J.11-J.12",
        "candidate_vectors": [
            "bgs_d438_appendix_j_official_rhog_source_direction_refinement_2026_07_05/local_outputs/appendix_j_strict_1983q1_2008q2_d438_source_direction_candidate.json",
            "bgs_d438_appendix_j_official_rhog_source_direction_refinement_2026_07_05/local_outputs/appendix_j_strict_1983q1_2008q3_d438_source_direction_candidate.json",
        ],
        "yaml_data_model_routes": [
            "bgs_d308_appendix_j_strict_prior_scope_repair_2026_07_02/local_inputs/bgs_rnk_exo_appendix_j_strict_1983q1_2008q2_d308.yaml",
            "bgs_d308_appendix_j_strict_prior_scope_repair_2026_07_02/local_inputs/BGS_est_data_appendix_j_1983q1_2008q2_d308.csv",
            "bgs_d308_appendix_j_strict_prior_scope_repair_2026_07_02/local_inputs/bgs_rnk_exo_appendix_j_strict_1983q1_2008q3_d308.yaml",
            "bgs_d308_appendix_j_strict_prior_scope_repair_2026_07_02/local_inputs/BGS_est_data_appendix_j_1983q1_2008q3_d308.csv",
        ],
        "route_matrices": [
            "bgs_d308_appendix_j_strict_prior_scope_repair_2026_07_02/run/d308_appendix_j_route_matrix.tsv",
            "bgs_d438_appendix_j_official_table_mode_replay_2026_07_05/run/d438_appendix_j_route_matrix.tsv",
            "bgs_d439_appendix_j_official_interval_blocker_profile_2026_07_05/run/d439_appendix_j_route_matrix.tsv",
        ],
        "table_routes": [
            "bgs_d438_appendix_j_official_table_mode_replay_2026_07_05/run/d438_official_table_mode_map.tsv",
            "bgs_d438_appendix_j_official_table_mode_replay_2026_07_05/run/d438_appendix_j_vector_replay.tsv",
            "bgs_d439_appendix_j_official_interval_blocker_profile_2026_07_05/run/d439_official_interval_map.tsv",
            "bgs_d439_appendix_j_official_interval_blocker_profile_2026_07_05/run/d439_appendix_j_repair_replay.tsv",
        ],
        "figure_routes": [],
        "extraction_routes": [],
        "latest_authority": "D439 official-interval blocker profile",
    },
    "K": {
        "published_targets": "Tables K.6-K.7; Figures K.13-K.15",
        "candidate_vectors": [
            "bgs_d341_appendix_i_j_k_honest_budget_mode_continuation_2026_07_02/local_outputs/appendix_k_extended_1983q1_2019q4_honest_budget_mode_continuation_candidate.json",
            "bgs_d315_appendix_i_j_k_profile_directed_refinement_2026_07_02/local_outputs/appendix_k_extended_1983q1_2019q4_profile_directed_refined_candidate.json",
        ],
        "yaml_data_model_routes": [
            "bgs_d306_appendix_j_k_sample_variant_seed_preflight_2026_07_02/local_inputs/bgs_rnk_exo_appendix_k_extended_1983q1_2019q4_d306.yaml",
            "bgs_d306_appendix_j_k_sample_variant_seed_preflight_2026_07_02/local_inputs/BGS_est_data_appendix_k_1983q1_2019q4_d306.csv",
        ],
        "route_matrices": [
            "bgs_d306_appendix_j_k_sample_variant_seed_preflight_2026_07_02/run/d306_appendix_j_k_seed_route_matrix.tsv",
            "bgs_d368_appendix_k_full54_posterior_mechanics_dossier_2026_07_03/run/d368_route_matrix.tsv",
            "bgs_d377_appendix_k_blocker_certificate_integration_2026_07_03/appendix_k_geometry_blocker_certificate_d375_d376.md",
        ],
        "table_routes": [
            "bgs_d377_appendix_k_blocker_certificate_integration_2026_07_03/appendix_k_geometry_blocker_certificate_d375_d376.md",
        ],
        "figure_routes": [],
        "extraction_routes": [],
        "diagnostic_outputs": [
            "bgs_d370_appendix_k_block_sampler_preflight_2026_07_03/local_outputs/appendix_k_d370_block_sampler_draws.npz",
        ],
        "latest_authority": "D377 source-supported geometry/nonidentification; D370 sampler mechanics only",
    },
    "L": {
        "published_targets": "Table L.8; Figures L.16-L.17",
        "candidate_vectors": [
            "bgs_d415_appendix_l_boundary_plateau_classifier_2026_07_04/local_outputs/d415_appendix_l_candidate.json",
            "bgs_d407_appendix_l_targeted_stationarity_repair_2026_07_04/local_outputs/d407_appendix_l_repaired_candidate.json",
            "bgs_d409_appendix_l_larger_scale_mode_construction_2026_07_04/local_outputs/d409_appendix_l_larger_scale_candidate.json",
        ],
        "yaml_data_model_routes": [
            "bgs_d394_appendix_l_package_local_seed_authoring_2026_07_03/local_inputs/bgs_rnk_exo_appendix_l_borrower_seed_d394.yaml",
            "bgs_d419_appendix_l_contract_sensitivity_followup_2026_07_04/local_inputs/BGS_est_data_d419.csv",
        ],
        "route_matrices": [
            "bgs_d307_appendix_l_borrower_model_source_preflight_2026_07_02/run/d307_appendix_l_route_matrix.tsv",
            "bgs_d419_appendix_l_contract_sensitivity_followup_2026_07_04/run/d419_appendix_l_blocker_certificate.tsv",
        ],
        "table_routes": [
            "bgs_d307_appendix_l_borrower_model_source_preflight_2026_07_02/run/d307_appendix_l_table_l8_parameter_map.tsv",
            "bgs_d419_appendix_l_contract_sensitivity_followup_2026_07_04/run/d419_contract_followup_summary.tsv",
        ],
        "figure_routes": [],
        "extraction_routes": [],
        "latest_authority": "D419 public-source contract omission blocker",
    },
}


def exists(rel: str) -> bool:
    return (BASE / rel).exists()


def infer_candidate_count(paths: list[str]) -> int:
    return sum(1 for path in paths if exists(path))


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for lane, info in LANES.items():
        candidate_count = infer_candidate_count(info["candidate_vectors"])
        yaml_count = infer_candidate_count(info["yaml_data_model_routes"])
        route_count = infer_candidate_count(info["route_matrices"])
        table_count = infer_candidate_count(info["table_routes"])
        figure_count = infer_candidate_count(info["figure_routes"])
        extraction_count = infer_candidate_count(info["extraction_routes"])
        diagnostic_count = infer_candidate_count(info.get("diagnostic_outputs", []))

        if table_count and figure_count:
            status = "candidate_table_and_figure_routes_present"
        elif table_count and not figure_count:
            status = "candidate_table_proxy_only_figure_route_missing"
        elif candidate_count and yaml_count:
            status = "candidate_mechanics_only_output_route_missing"
        else:
            status = "route_material_missing"

        missing = []
        if candidate_count == 0:
            missing.append("candidate_vector")
        if yaml_count == 0:
            missing.append("yaml_data_model_route")
        if table_count == 0:
            missing.append("candidate_table_route")
        if figure_count == 0:
            missing.append("figure_counterfactual_irf_route")
        if extraction_count == 0:
            missing.append("extraction_code_route")

        rows.append(
            {
                "lane": lane,
                "published_targets": info["published_targets"],
                "candidate_vector_count": candidate_count,
                "yaml_data_model_route_count": yaml_count,
                "route_matrix_count": route_count,
                "candidate_table_route_count": table_count,
                "figure_output_route_count": figure_count,
                "extraction_route_count": extraction_count,
                "diagnostic_output_count": diagnostic_count,
                "almost_replication_status": status,
                "genuine_missing_ingredients": ";".join(missing),
                "latest_authority": info["latest_authority"],
                "candidate_vectors": ";".join(info["candidate_vectors"]),
                "table_routes": ";".join(info["table_routes"]),
                "figure_routes": ";".join(info["figure_routes"]),
                "diagnostic_outputs": ";".join(info.get("diagnostic_outputs", [])),
            }
        )

    tsv = OUT / "d443_route_exhaustion_inventory.tsv"
    with tsv.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    result = {
        "verdict": "D443_ROUTE_INVENTORY_BUILT",
        "rows": rows,
        "nonclaims": [
            "not_exact_appendix_i_l_replication",
            "not_posterior_convergence",
            "not_paper_error",
            "not_absence_of_private_artifacts",
        ],
    }
    (OUT / "d443_route_exhaustion_inventory.json").write_text(
        json.dumps(result, indent=2) + "\n"
    )
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

