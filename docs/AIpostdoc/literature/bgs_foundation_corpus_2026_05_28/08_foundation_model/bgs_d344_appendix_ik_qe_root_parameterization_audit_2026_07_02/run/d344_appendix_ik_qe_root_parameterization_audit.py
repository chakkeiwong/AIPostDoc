#!/usr/bin/env python3
"""D344 Appendix I/K QE root parameterization audit.

This is a package-local source/geometry diagnostic. It does not edit YAML files,
run optimizers, build covariance matrices, or certify posterior modes.
"""

from __future__ import annotations

import csv
import json
import math
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
RUN = Path(__file__).resolve().parent
OUT = RUN.parent

D341 = BASE / "bgs_d341_appendix_i_j_k_honest_budget_mode_continuation_2026_07_02"
D343 = BASE / "bgs_d343_appendix_ijk_boundary_source_classifier_2026_07_02"
D305 = BASE / "bgs_d305_appendix_i_endogenous_qe_source_seed_preflight_2026_07_02"
D306 = BASE / "bgs_d306_appendix_j_k_sample_variant_seed_preflight_2026_07_02"
D266 = BASE / "bgs_d266_published_results_graph_table_replication_dossier_2026_06_30"

SEEDS = {
    "appendix_i_endogenous_qe_source_seed": {
        "appendix": "I",
        "yaml": D305 / "local_inputs/bgs_rnk_exo_appendix_i_endogenous_qe_d305_source_seed.yaml",
        "candidate": D341 / "local_outputs/appendix_i_endogenous_qe_source_seed_honest_budget_mode_continuation_candidate.json",
        "official_table": "main_table_2",
    },
    "appendix_k_extended_1983q1_2019q4": {
        "appendix": "K",
        "yaml": D306 / "local_inputs/bgs_rnk_exo_appendix_k_extended_1983q1_2019q4_d306.yaml",
        "candidate": D341 / "local_outputs/appendix_k_extended_1983q1_2019q4_honest_budget_mode_continuation_candidate.json",
        "official_table": "appendix_k_table",
    },
}

PAIRS = [
    ("bond", "rootb1", "rootb2", "rho_qe_b1", "rho_qe_b2"),
    ("capital", "rootk1", "rootk2", "rho_qe_k1", "rho_qe_k2"),
]

OFFICIAL_ROOTS = {
    "main_table_2": {
        "rootb1": 0.883,
        "rootb2": 0.899,
        "rootk1": 0.891,
        "rootk2": 0.872,
        "source": "RES main published text Table 2 extracted lines 616-624",
    },
    "appendix_k_table": {
        "rootb1": 0.896,
        "rootb2": 0.892,
        "rootk1": 0.899,
        "rootk2": 0.886,
        "source": "RES appendix published text extracted lines 2104-2113",
    },
}


def read_candidate(path: Path) -> dict[str, float]:
    data = json.loads(path.read_text())
    names = data["parameter_names"]
    values = data["candidate_vector"]
    return {str(k): float(v) for k, v in zip(names, values)}


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    with path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, delimiter="\t", fieldnames=fields)
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fields})


def yaml_line_map(path: Path) -> dict[str, tuple[int, str]]:
    out: dict[str, tuple[int, str]] = {}
    for idx, line in enumerate(path.read_text().splitlines(), start=1):
        stripped = line.strip()
        for key in [
            "rho_qe_b1",
            "rho_qe_b2",
            "rho_qe_k1",
            "rho_qe_k2",
            "rootb1",
            "rootb2",
            "rootk1",
            "rootk2",
        ]:
            if re.match(rf"^{re.escape(key)}\s*:", stripped):
                out.setdefault(key, (idx, stripped))
    return out


def ar2_stats(r1: float, r2: float) -> dict[str, float | str]:
    rho1 = r1 + r2
    rho2 = -r1 * r2
    discriminant = rho1 * rho1 + 4 * rho2
    jacobian_det = r1 - r2
    # Characteristic roots are r1 and r2 under y_t = (r1+r2)y_{t-1} - r1*r2*y_{t-2}.
    max_abs_root = max(abs(r1), abs(r2))
    stationary = max_abs_root < 1.0
    repeated = abs(r1 - r2) < 1e-8
    return {
        "root1": r1,
        "root2": r2,
        "root_gap": abs(r1 - r2),
        "rho1_sum": rho1,
        "rho2_neg_product": rho2,
        "discriminant": discriminant,
        "jacobian_det_root_to_coeff": jacobian_det,
        "max_abs_root": max_abs_root,
        "stationary_by_roots": stationary,
        "repeated_root_singularity": repeated,
    }


def classify_pair(seed: str, pair: str, center: dict[str, float], official: dict[str, float]) -> str:
    gap = abs(center["root1"] - center["root2"])
    official_gap = abs(float(official[pair + "1"]) - float(official[pair + "2"]))
    official_level = (float(official[pair + "1"]) + float(official[pair + "2"])) / 2
    center_level = (center["root1"] + center["root2"]) / 2
    if gap < 1e-8 and official_gap > 1e-3 and official_level - center_level > 0.20:
        return "package_local_repeated_root_search_geometry_not_source_tie"
    if gap < 1e-8:
        return "repeated_root_weak_identification"
    return "ordinary_asymmetric_root_pair"


def main() -> None:
    top_rows = read_tsv(D343 / "run/d343_top_direction_classification.tsv")
    top_by_seed_param = {(r["seed"], r["parameter"]): r for r in top_rows}

    geometry_rows: list[dict[str, object]] = []
    source_rows: list[dict[str, object]] = []
    route_rows: list[dict[str, object]] = []

    for seed, cfg in SEEDS.items():
        cand = read_candidate(cfg["candidate"])
        lines = yaml_line_map(cfg["yaml"])
        official = OFFICIAL_ROOTS[cfg["official_table"]]
        for family, r1_name, r2_name, rho1_name, rho2_name in PAIRS:
            center = ar2_stats(cand[r1_name], cand[r2_name])
            off = ar2_stats(float(official[r1_name]), float(official[r2_name]))

            plus1 = top_by_seed_param.get((seed, r1_name), {})
            plus2 = top_by_seed_param.get((seed, r2_name), {})
            classification = classify_pair(seed, "rootb" if family == "bond" else "rootk", center, official)

            geometry_rows.append(
                {
                    "seed": seed,
                    "appendix": cfg["appendix"],
                    "root_family": family,
                    "r1_name": r1_name,
                    "r2_name": r2_name,
                    "center_r1": f"{center['root1']:.12g}",
                    "center_r2": f"{center['root2']:.12g}",
                    "center_root_gap": f"{center['root_gap']:.12g}",
                    "center_rho1_sum": f"{center['rho1_sum']:.12g}",
                    "center_rho2_neg_product": f"{center['rho2_neg_product']:.12g}",
                    "center_jacobian_det": f"{center['jacobian_det_root_to_coeff']:.12g}",
                    "center_stationary": center["stationary_by_roots"],
                    "official_r1_mean": f"{official[r1_name]:.12g}",
                    "official_r2_mean": f"{official[r2_name]:.12g}",
                    "official_root_gap": f"{off['root_gap']:.12g}",
                    "official_rho1_sum": f"{off['rho1_sum']:.12g}",
                    "official_rho2_neg_product": f"{off['rho2_neg_product']:.12g}",
                    "d343_r1_gain": plus1.get("gain_vs_center", ""),
                    "d343_r2_gain": plus2.get("gain_vs_center", ""),
                    "d343_r1_direction": plus1.get("direction", ""),
                    "d343_r2_direction": plus2.get("direction", ""),
                    "classification": classification,
                }
            )

            source_rows.extend(
                [
                    {
                        "seed": seed,
                        "appendix": cfg["appendix"],
                        "root_family": family,
                        "source_type": "yaml_formula",
                        "source_key": rho1_name,
                        "line": lines.get(rho1_name, ("", ""))[0],
                        "text": lines.get(rho1_name, ("", ""))[1],
                    },
                    {
                        "seed": seed,
                        "appendix": cfg["appendix"],
                        "root_family": family,
                        "source_type": "yaml_formula",
                        "source_key": rho2_name,
                        "line": lines.get(rho2_name, ("", ""))[0],
                        "text": lines.get(rho2_name, ("", ""))[1],
                    },
                    {
                        "seed": seed,
                        "appendix": cfg["appendix"],
                        "root_family": family,
                        "source_type": "yaml_prior",
                        "source_key": r1_name,
                        "line": lines.get(r1_name, ("", ""))[0],
                        "text": lines.get(r1_name, ("", ""))[1],
                    },
                    {
                        "seed": seed,
                        "appendix": cfg["appendix"],
                        "root_family": family,
                        "source_type": "yaml_prior",
                        "source_key": r2_name,
                        "line": lines.get(r2_name, ("", ""))[0],
                        "text": lines.get(r2_name, ("", ""))[1],
                    },
                    {
                        "seed": seed,
                        "appendix": cfg["appendix"],
                        "root_family": family,
                        "source_type": "official_published_root_means",
                        "source_key": cfg["official_table"],
                        "line": "",
                        "text": f"{official['source']}; {r1_name}={official[r1_name]}, {r2_name}={official[r2_name]}",
                    },
                ]
            )

            route = {
                "package_local_repeated_root_search_geometry_not_source_tie": "authorize_next_ordered_or_asymmetric_root_initialization_test",
                "repeated_root_weak_identification": "preserve_blocker_or_test_ordered_root_parameterization",
                "ordinary_asymmetric_root_pair": "ordinary_mode_method_escalation_possible",
            }[classification]
            route_rows.append(
                {
                    "seed": seed,
                    "appendix": cfg["appendix"],
                    "root_family": family,
                    "classification": classification,
                    "route": route,
                    "rationale": (
                        "YAML uses standard AR(2) root-to-coefficient mapping; "
                        "published means keep distinct high roots; D341/D343 center is an equal-root point with identical one-step gains."
                    ),
                    "nonclaim": "not a posterior mode, sampler certificate, Appendix I/K replication, or paper-error finding",
                }
            )

    write_tsv(
        RUN / "d344_root_geometry_audit.tsv",
        geometry_rows,
        [
            "seed",
            "appendix",
            "root_family",
            "r1_name",
            "r2_name",
            "center_r1",
            "center_r2",
            "center_root_gap",
            "center_rho1_sum",
            "center_rho2_neg_product",
            "center_jacobian_det",
            "center_stationary",
            "official_r1_mean",
            "official_r2_mean",
            "official_root_gap",
            "official_rho1_sum",
            "official_rho2_neg_product",
            "d343_r1_gain",
            "d343_r2_gain",
            "d343_r1_direction",
            "d343_r2_direction",
            "classification",
        ],
    )
    write_tsv(
        RUN / "d344_source_anchor_table.tsv",
        source_rows,
        ["seed", "appendix", "root_family", "source_type", "source_key", "line", "text"],
    )
    write_tsv(
        RUN / "d344_route_recommendation.tsv",
        route_rows,
        ["seed", "appendix", "root_family", "classification", "route", "rationale", "nonclaim"],
    )

    result = {
        "verdict": "D344_ROOT_PARAMETERIZATION_AUDIT_ACCEPTED",
        "route_summary": route_rows,
        "artifacts": {
            "geometry": str(RUN / "d344_root_geometry_audit.tsv"),
            "source_anchors": str(RUN / "d344_source_anchor_table.tsv"),
            "route": str(RUN / "d344_route_recommendation.tsv"),
        },
        "nonclaims": [
            "No Appendix I/K posterior mode or sampler readiness is certified.",
            "No source YAML/data/model file is edited.",
            "No published-paper error is claimed.",
        ],
    }
    (RUN / "d344_appendix_ik_qe_root_parameterization_result.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n"
    )


if __name__ == "__main__":
    main()
