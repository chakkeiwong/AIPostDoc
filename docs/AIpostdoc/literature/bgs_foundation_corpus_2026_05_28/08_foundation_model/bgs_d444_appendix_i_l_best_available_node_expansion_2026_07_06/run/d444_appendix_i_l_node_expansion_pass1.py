#!/usr/bin/env python3
"""D444 Appendix I-L best-available node expansion pass 1.

This pass deliberately separates exact replication from scientific
almost-replication. It builds candidate table/function summaries and records
which output-template routes are worth executing next.
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import platform
import subprocess
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
OUT = PKG / "local_outputs"
NODE_DIR = PKG / "node_cards"

PLAN = ROOT / "docs/plans/bgs_d444_appendix_i_l_best_available_node_expansion_15h_plan_2026_07_06.md"
FRONTIER = PKG / "d444_node_frontier.md"
HEARTBEAT = PKG / "d444_heartbeat_ledger.md"
RESULT_JSON = RUN / "d444_pass1_result.json"
NODE_STATUS = RUN / "d444_pass1_node_status.tsv"
TABLE_SUMMARY = RUN / "d444_candidate_table_style_summary.tsv"
PARAM_SUMMARY = RUN / "d444_candidate_parameter_summary.tsv"
K_DRAW_SUMMARY = RUN / "d444_appendix_k_d370_draw_functional_summary.tsv"
TEMPLATE_FEAS = RUN / "d444_output_template_feasibility.tsv"
MANIFEST = RUN / "d444_pass1_artifact_manifest.tsv"

D271_SCRIPT = BASE / "bgs_d271_appendix_mechanism_replication_preflight_2026_07_01/run/d271_appendix_mechanism_irf_preflight.py"
D140_COUNTERFACTUAL = BASE / "bgs_d140_published_counterfactual_target_preflight_2026_06_28/run/d140_counterfactual_author_path_preflight.py"
D266_CF_SUMMARY = BASE / "bgs_d266_published_results_graph_table_replication_dossier_2026_06_30/run/figure2_figure3_counterfactual_series_summary.tsv"


CANDIDATES = {
    "I_D434_sigqek": {
        "lane": "I",
        "path": BASE / "bgs_d434_appendix_i_sigqek_source_boundary_2026_07_05/local_outputs/appendix_i_sigqek_d434_candidate.json",
        "target": "Tables I.2-I.3; Figures I.9-I.10",
        "identity": "D434 near-frontier endogenous-QE candidate with sig_qe_k source-surface tension",
    },
    "J_2008Q2_D438": {
        "lane": "J",
        "path": BASE / "bgs_d438_appendix_j_official_rhog_source_direction_refinement_2026_07_05/local_outputs/appendix_j_strict_1983q1_2008q2_d438_source_direction_candidate.json",
        "target": "Tables J.4-J.5; Figures J.11-J.12",
        "identity": "D438/D439 strict pre-crisis 1983Q1-2008Q2 endpoint",
    },
    "J_2008Q3_D438": {
        "lane": "J",
        "path": BASE / "bgs_d438_appendix_j_official_rhog_source_direction_refinement_2026_07_05/local_outputs/appendix_j_strict_1983q1_2008q3_d438_source_direction_candidate.json",
        "target": "Tables J.4-J.5; Figures J.11-J.12",
        "identity": "D438/D439 strict pre-crisis 1983Q1-2008Q3 endpoint",
    },
    "L_D415_boundary": {
        "lane": "L",
        "path": BASE / "bgs_d415_appendix_l_boundary_plateau_classifier_2026_07_04/local_outputs/d415_appendix_l_candidate.json",
        "target": "Table L.8; Figures L.16-L.17",
        "identity": "D415 finite borrower-household boundary candidate",
    },
    "L_D407_repaired": {
        "lane": "L",
        "path": BASE / "bgs_d407_appendix_l_targeted_stationarity_repair_2026_07_04/local_outputs/d407_appendix_l_repaired_candidate.json",
        "target": "Table L.8; Figures L.16-L.17",
        "identity": "D407 repaired borrower-household candidate",
    },
    "L_D409_larger_scale": {
        "lane": "L",
        "path": BASE / "bgs_d409_appendix_l_larger_scale_mode_construction_2026_07_04/local_outputs/d409_appendix_l_larger_scale_candidate.json",
        "target": "Table L.8; Figures L.16-L.17",
        "identity": "D409 larger-scale borrower-household candidate",
    },
}

K_DRAWS = BASE / "bgs_d370_appendix_k_block_sampler_preflight_2026_07_03/local_outputs/appendix_k_d370_block_sampler_draws.npz"

# Official anchor rows already transcribed in previous source-led scripts.
APPENDIX_J_OFFICIAL = {
    "pac": {"mean": 0.350, "mode": 0.101, "p5": 0.044, "p95": 0.256, "source": "Table J.4", "symbol": "kappa"},
    "mean_term_spread": {"mean": 0.503, "mode": 0.406, "p5": 0.351, "p95": 0.647, "source": "Table J.4", "symbol": "term spread mean"},
    "sig_i": {"mean": 0.616, "mode": 0.612, "p5": 0.474, "p95": 0.727, "source": "Table J.5", "symbol": "sigma_i"},
    "rho_z": {"mean": 0.916, "mode": 0.927, "p5": 0.870, "p95": 0.960, "source": "Table J.5", "symbol": "rho_z"},
    "phi_pi": {"mean": 1.906, "mode": 1.979, "p5": 1.398, "p95": 2.345, "source": "Table J.4", "symbol": "phi_pi"},
    "sig_w": {"mean": 0.391, "mode": 0.390, "p5": 0.267, "p95": 0.491, "source": "Table J.5", "symbol": "sigma_w"},
    "trend": {"mean": 0.455, "mode": 0.446, "p5": 0.416, "p95": 0.507, "source": "Table J.4", "symbol": "gamma"},
    "rho_gz": {"mean": 0.368, "mode": 0.375, "p5": 0.239, "p95": 0.518, "source": "Table J.5", "symbol": "rho_gz"},
    "h": {"mean": 0.691, "mode": 0.745, "p5": 0.606, "p95": 0.769, "source": "Table J.4", "symbol": "h"},
    "alpha": {"mean": 0.207, "mode": 0.195, "p5": 0.190, "p95": 0.227, "source": "Table J.4", "symbol": "alpha"},
    "rho_g": {"mean": 0.967, "mode": 0.976, "p5": 0.946, "p95": 0.991, "source": "Table J.5", "symbol": "rho_g"},
}

APPENDIX_I_OFFICIAL = {
    "sig_qe_k": {"mean": 0.128, "mode": 0.125, "p5": 0.089, "p95": 0.162, "source": "Table I.3", "symbol": "sigma_qe,k"},
    "sig_qe_b": {"source": "Table I.3", "symbol": "sigma_qe,b"},
    "sig_cbl": {"source": "Table I.3", "symbol": "sigma_cbl"},
}

KEY_PARAMETERS = [
    "sig_c",
    "sig_l",
    "h",
    "phiss",
    "phi_pi",
    "phi_y",
    "rho_g",
    "rho_z",
    "rho_gz",
    "pac",
    "alpha",
    "trend",
    "sig_i",
    "sig_w",
    "sig_cbl",
    "sig_qe_b",
    "sig_qe_k",
    "rootb1",
    "rootb2",
    "rootk1",
    "rootk2",
    "mean_term_spread",
]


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


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def json_default(obj: Any) -> Any:
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.bool_):
        return bool(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, Path):
        return rel(obj)
    return str(obj)


def git_commit() -> str:
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return proc.stdout.strip() or "UNKNOWN"


def load_candidate(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    names = [str(x) for x in payload["parameter_names"]]
    vector = np.asarray(payload["candidate_vector"], dtype=float)
    return {
        "names": names,
        "vector": vector,
        "summary": payload.get("summary", {}),
        "raw": payload,
    }


def candidate_value(candidate: dict[str, Any], name: str) -> float | None:
    names = candidate["names"]
    if name not in names:
        return None
    value = float(candidate["vector"][names.index(name)])
    if math.isfinite(value):
        return value
    return None


def interval_comparison(value: float | None, meta: dict[str, Any]) -> dict[str, Any]:
    if value is None:
        return {
            "official_mean": meta.get("mean", ""),
            "official_mode": meta.get("mode", ""),
            "official_p5": meta.get("p5", ""),
            "official_p95": meta.get("p95", ""),
            "distance_to_mean": "",
            "distance_to_mode": "",
            "inside_5_95": "",
            "outside_distance": "",
        }
    p5 = meta.get("p5")
    p95 = meta.get("p95")
    inside = ""
    outside = ""
    if p5 is not None and p95 is not None:
        inside = bool(float(p5) <= value <= float(p95))
        outside = 0.0 if inside else min(abs(value - float(p5)), abs(value - float(p95)))
    return {
        "official_mean": meta.get("mean", ""),
        "official_mode": meta.get("mode", ""),
        "official_p5": meta.get("p5", ""),
        "official_p95": meta.get("p95", ""),
        "distance_to_mean": value - float(meta["mean"]) if "mean" in meta else "",
        "distance_to_mode": value - float(meta["mode"]) if "mode" in meta else "",
        "inside_5_95": inside,
        "outside_distance": outside,
    }


def build_candidate_tables() -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    table_rows: list[dict[str, Any]] = []
    param_rows: list[dict[str, Any]] = []
    for cid, meta in CANDIDATES.items():
        path = meta["path"]
        if not path.exists():
            table_rows.append(
                {
                    "candidate_id": cid,
                    "lane": meta["lane"],
                    "target": meta["target"],
                    "status": "missing_candidate_file",
                    "candidate_path": rel(path),
                    "candidate_sha256": "",
                    "parameter_count": "",
                    "lprob": "",
                    "llike": "",
                    "lprior": "",
                    "classification": "",
                    "top_issue": "",
                    "nonclaim": "no candidate table output",
                }
            )
            continue
        cand = load_candidate(path)
        summary = cand["summary"]
        lprob = (
            summary.get("final_lprob")
            or summary.get("constructed_lprob")
            or summary.get("d414_lprob")
            or summary.get("d407_lprob")
            or summary.get("d433_lprob")
            or summary.get("best_overall", {}).get("lprob")
            or ""
        )
        llike = summary.get("final_llike") or summary.get("constructed_llike") or summary.get("d414_llike") or summary.get("d407_llike") or ""
        lprior = summary.get("final_lprior") or summary.get("constructed_lprior") or summary.get("d414_lprior") or summary.get("d407_lprior") or ""
        top_issue = (
            summary.get("final_cloud_top_improving")
            or summary.get("best_scale_top_improvers")
            or summary.get("offenders")
            or summary.get("reason")
            or ""
        )
        table_rows.append(
            {
                "candidate_id": cid,
                "lane": meta["lane"],
                "target": meta["target"],
                "status": "candidate_table_style_proxy_built",
                "candidate_path": rel(path),
                "candidate_sha256": sha256(path),
                "parameter_count": len(cand["names"]),
                "lprob": lprob,
                "llike": llike,
                "lprior": lprior,
                "classification": summary.get("classification", summary.get("verdict", summary.get("construction_status", ""))),
                "top_issue": top_issue,
                "nonclaim": "parameter-vector/table-style proxy only; not posterior table, not exact appendix output",
            }
        )
        official = APPENDIX_J_OFFICIAL if meta["lane"] == "J" else APPENDIX_I_OFFICIAL if meta["lane"] == "I" else {}
        for name in KEY_PARAMETERS:
            value = candidate_value(cand, name)
            row = {
                "candidate_id": cid,
                "lane": meta["lane"],
                "parameter": name,
                "candidate_value": value if value is not None else "",
                "official_source": official.get(name, {}).get("source", ""),
                "official_symbol": official.get(name, {}).get("symbol", ""),
            }
            row.update(interval_comparison(value, official.get(name, {})))
            param_rows.append(row)
    return table_rows, param_rows


def appendix_k_draw_summary() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    if not K_DRAWS.exists():
        return [
            {
                "lane": "K",
                "status": "missing_d370_draw_file",
                "parameter": "",
                "mean": "",
                "sd": "",
                "p5": "",
                "p50": "",
                "p95": "",
                "chain_mean_range": "",
                "nonclaim": "no ridge-aware functional output",
            }
        ]
    data = np.load(K_DRAWS, allow_pickle=True)
    names = [str(x) for x in data["parameter_names"]]
    draws = np.asarray(data["draws"], dtype=float)
    flat = draws.reshape(-1, draws.shape[-1])
    chain_means = draws.mean(axis=1)
    watch = [name for name in KEY_PARAMETERS if name in names]
    for name in watch:
        idx = names.index(name)
        vals = flat[:, idx]
        cmeans = chain_means[:, idx]
        rows.append(
            {
                "lane": "K",
                "status": "d370_sampler_mechanics_functional_summary",
                "parameter": name,
                "mean": float(np.mean(vals)),
                "sd": float(np.std(vals, ddof=1)),
                "p5": float(np.quantile(vals, 0.05)),
                "p50": float(np.quantile(vals, 0.50)),
                "p95": float(np.quantile(vals, 0.95)),
                "chain_mean_range": float(np.max(cmeans) - np.min(cmeans)),
                "nonclaim": "ridge-aware mechanics summary only; not posterior convergence or Table K replication",
            }
        )
    return rows


def template_feasibility() -> list[dict[str, Any]]:
    rows = []
    templates = [
        ("main_counterfactual_template", D140_COUNTERFACTUAL, "counterfactual"),
        ("main_irf_appendix_template", D271_SCRIPT, "irf"),
        ("main_counterfactual_series_summary", D266_CF_SUMMARY, "counterfactual_summary"),
    ]
    lane_contracts = {
        "I": "candidate vector exists; needs pydsge model load for endogenous-QE YAML and vector injection; output route likely needs shock/state/extraction adaptation",
        "J": "candidate vectors exist for both endpoints; IRF route may be deterministic at candidate vectors; posterior bands require missing draws",
        "K": "D370 draws exist but unstable; ridge-aware functionals possible; figure bands require reviewed functional protocol",
        "L": "candidate vectors and YAML variants exist; borrower model simulation route must be tested; posterior/counterfactual bands require contract closure",
    }
    for lane, contract in lane_contracts.items():
        for name, path, role in templates:
            status = "template_present_needs_lane_adaptation" if path.exists() else "template_missing"
            rows.append(
                {
                    "lane": lane,
                    "template": name,
                    "role": role,
                    "path": rel(path),
                    "exists": path.exists(),
                    "status": status,
                    "next_node": {
                        "I": "I3_author_template_irf_counterfactual_adaptation",
                        "J": "J2_endpoint_irf_template_adaptation",
                        "K": "K3_ridge_irf_counterfactual_protocol",
                        "L": "L3_borrower_counterfactual_template_adaptation",
                    }[lane],
                    "contract": contract,
                    "nonclaim": "feasibility inventory only; no figure replication claim",
                }
            )
    return rows


def node_status(table_rows: list[dict[str, Any]], k_rows: list[dict[str, Any]], template_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [
        {
            "node": "I1_sig_qe_k_transform_constraint",
            "lane": "I",
            "status": "still_live_after_pass1",
            "evidence": "D434 table proxy confirms outside-interval pressure; transform/prior/shock-unit hypotheses not yet exhausted",
            "next_action": "inspect D309 seed bounds/prior and run focused transform/unit diagnostic",
        },
        {
            "node": "I2_endogenous_qe_candidate_table",
            "lane": "I",
            "status": "candidate_output",
            "evidence": rel(TABLE_SUMMARY),
            "next_action": "expand official Table I.2-I.3 rows where source anchors are available",
        },
        {
            "node": "I3_author_template_irf_counterfactual_adaptation",
            "lane": "I",
            "status": "still_live_after_pass1",
            "evidence": rel(TEMPLATE_FEAS),
            "next_action": "attempt bounded model-load/vector-injection IRF smoke",
        },
        {
            "node": "J1_endpoint_dual_table_comparison",
            "lane": "J",
            "status": "candidate_output",
            "evidence": rel(TABLE_SUMMARY),
            "next_action": "rank endpoints using table-distance and D439 covariance evidence",
        },
        {
            "node": "J2_endpoint_irf_template_adaptation",
            "lane": "J",
            "status": "still_live_after_pass1",
            "evidence": rel(TEMPLATE_FEAS),
            "next_action": "attempt deterministic IRF smoke for both endpoints",
        },
        {
            "node": "J3_endpoint_authority_delta",
            "lane": "J",
            "status": "still_live_after_pass1",
            "evidence": "D439 favors 2008Q3 but table-label 2008Q2 remains live",
            "next_action": "inspect official text/date conventions and route data windows",
        },
        {
            "node": "K1_ridge_aware_table_functionals",
            "lane": "K",
            "status": "candidate_output",
            "evidence": rel(K_DRAW_SUMMARY),
            "next_action": "classify stable vs unstable functionals and map to Table K rows",
        },
        {
            "node": "K2_d370_draws_output_functional_screen",
            "lane": "K",
            "status": "candidate_output",
            "evidence": rel(K_DRAW_SUMMARY),
            "next_action": "run ridge-aware stability thresholds before any figure protocol",
        },
        {
            "node": "K3_ridge_irf_counterfactual_protocol",
            "lane": "K",
            "status": "still_live_after_pass1",
            "evidence": rel(TEMPLATE_FEAS),
            "next_action": "design/execute bounded ridge-aware IRF functional smoke if model route loads",
        },
        {
            "node": "L1_contract_grid_expansion",
            "lane": "L",
            "status": "still_live_after_pass1",
            "evidence": "D419 grid exists but four contracts are not fully ranked as conjectural surfaces",
            "next_action": "expand and rank contract hypotheses from D419 variants",
        },
        {
            "node": "L2_best_finite_candidate_table",
            "lane": "L",
            "status": "candidate_output",
            "evidence": rel(TABLE_SUMMARY),
            "next_action": "compare D407/D409/D415 candidates and D419 grid into Table L.8-style narrative",
        },
        {
            "node": "L3_borrower_counterfactual_template_adaptation",
            "lane": "L",
            "status": "still_live_after_pass1",
            "evidence": rel(TEMPLATE_FEAS),
            "next_action": "attempt bounded borrower model load/simulation feasibility",
        },
    ]


def write_manifest(paths: list[Path]) -> None:
    rows = []
    for path in paths:
        rows.append(
            {
                "path": rel(path),
                "exists": path.exists(),
                "sha256": sha256(path) if path.exists() and path.is_file() else "",
                "size": path.stat().st_size if path.exists() and path.is_file() else "",
            }
        )
    write_tsv(MANIFEST, rows, ["path", "exists", "sha256", "size"])


def main() -> int:
    RUN.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)

    table_rows, param_rows = build_candidate_tables()
    k_rows = appendix_k_draw_summary()
    template_rows = template_feasibility()
    status_rows = node_status(table_rows, k_rows, template_rows)

    write_tsv(
        TABLE_SUMMARY,
        table_rows,
        [
            "candidate_id",
            "lane",
            "target",
            "status",
            "candidate_path",
            "candidate_sha256",
            "parameter_count",
            "lprob",
            "llike",
            "lprior",
            "classification",
            "top_issue",
            "nonclaim",
        ],
    )
    write_tsv(
        PARAM_SUMMARY,
        param_rows,
        [
            "candidate_id",
            "lane",
            "parameter",
            "candidate_value",
            "official_source",
            "official_symbol",
            "official_mean",
            "official_mode",
            "official_p5",
            "official_p95",
            "distance_to_mean",
            "distance_to_mode",
            "inside_5_95",
            "outside_distance",
        ],
    )
    write_tsv(
        K_DRAW_SUMMARY,
        k_rows,
        ["lane", "status", "parameter", "mean", "sd", "p5", "p50", "p95", "chain_mean_range", "nonclaim"],
    )
    write_tsv(
        TEMPLATE_FEAS,
        template_rows,
        ["lane", "template", "role", "path", "exists", "status", "next_node", "contract", "nonclaim"],
    )
    write_tsv(NODE_STATUS, status_rows, ["node", "lane", "status", "evidence", "next_action"])

    result = {
        "verdict": "D444_PASS1_NODE_FRONTIER_REOPENED_AND_CANDIDATE_TABLES_BUILT",
        "git_commit": git_commit(),
        "platform": platform.platform(),
        "node_status_counts": {status: sum(1 for row in status_rows if row["status"] == status) for status in sorted({row["status"] for row in status_rows})},
        "candidate_table_rows": len(table_rows),
        "candidate_parameter_rows": len(param_rows),
        "k_draw_rows": len(k_rows),
        "template_feasibility_rows": len(template_rows),
        "next_required_nodes": [row for row in status_rows if row["status"] == "still_live_after_pass1"],
        "nonclaims": [
            "not_exact_appendix_i_l_replication",
            "not_posterior_convergence",
            "not_paper_error",
            "not_scientific_exhaustion",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")

    HEARTBEAT.write_text(
        """# D444 Heartbeat Ledger

## 2026-07-06 Pass 1

- Reopened D443's too-narrow exact-route closure.
- Built candidate table-style summaries for Appendix I, J, and L candidates.
- Built D370 draw functional summaries for Appendix K.
- Inventoried output-template feasibility for all four lanes.
- Result: several nodes now have candidate-output artifacts, but I1/I3/J2/J3/K3/L1/L3 remain live and must be executed next.
""",
        encoding="utf-8",
    )

    write_manifest(
        [
            PLAN,
            FRONTIER,
            Path(__file__),
            RESULT_JSON,
            NODE_STATUS,
            TABLE_SUMMARY,
            PARAM_SUMMARY,
            K_DRAW_SUMMARY,
            TEMPLATE_FEAS,
            HEARTBEAT,
            *[meta["path"] for meta in CANDIDATES.values()],
            K_DRAWS,
            D271_SCRIPT,
            D140_COUNTERFACTUAL,
            D266_CF_SUMMARY,
        ]
    )
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
