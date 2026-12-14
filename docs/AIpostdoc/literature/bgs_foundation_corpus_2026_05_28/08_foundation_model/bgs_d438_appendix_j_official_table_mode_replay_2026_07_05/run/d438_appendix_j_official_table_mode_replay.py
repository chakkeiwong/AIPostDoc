#!/usr/bin/env python3
"""D438 Appendix J official Table J.4--J.5 mode replay."""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
import subprocess
import sys
import time
import traceback
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
OUT = PKG / "local_outputs"
NODE_DIR = PKG / "node_cards"

PLAN = ROOT / "docs/plans/bgs_d438_appendix_j_official_table_mode_replay_plan_2026_07_05.md"
D437_SCRIPT = BASE / "bgs_d437_appendix_j_official_rhog_covariance_frontier_preflight_2026_07_05/run/d437_appendix_j_official_rhog_covariance_frontier_preflight.py"
D437_RESULT = BASE / "bgs_d437_appendix_j_official_rhog_covariance_frontier_preflight_2026_07_05/run/d437_appendix_j_covariance_frontier_result.json"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
OFFICIAL_TEXT = BASE / "bgs_d264_official_res_pdf_source_integrity_and_runtime_report_patch_2026_06_30/run/official_res_appendix_boehl24_text.txt"

J_CANDIDATES = {
    "appendix_j_strict_1983q1_2008q2": BASE
    / "bgs_d351_appendix_j_late_stage_cloud_closure_2026_07_02/local_outputs/appendix_j_strict_1983q1_2008q2_d347_constrained_d349_constrained_source_candidate.json",
    "appendix_j_strict_1983q1_2008q3": BASE
    / "bgs_d351_appendix_j_late_stage_cloud_closure_2026_07_02/local_outputs/appendix_j_strict_1983q1_2008q3_d347_constrained_d349_constrained_source_candidate.json",
}

RESULT_JSON = RUN / "d438_appendix_j_official_table_mode_replay_result.json"
MODE_MAP_TSV = RUN / "d438_official_table_mode_map.tsv"
REPLAY_TSV = RUN / "d438_appendix_j_vector_replay.tsv"
DIAG_TSV = RUN / "d438_appendix_j_diagonal_curvature.tsv"
PROPOSAL_TSV = RUN / "d438_appendix_j_selected_proposal_cloud.tsv"
ROUTE_TSV = RUN / "d438_appendix_j_route_matrix.tsv"
MANIFEST_TSV = RUN / "d438_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d438_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d438.md"
NODE_CARD = NODE_DIR / "d438_node_appendix_j_official_table_mode_replay.md"

OFFICIAL_MODE_MAP = {
    # Table J.4 lines 1573--1600 in official_res_appendix_boehl24_text.txt.
    "sig_c": {"mode": 0.896, "source": "Table J.4", "line": "1573", "symbol": "sigma_c"},
    "sig_l": {"mode": 1.837, "source": "Table J.4", "line": "1574", "symbol": "sigma_l"},
    "tpr_beta": {"mode": 0.237, "source": "Table J.4", "line": "1575", "symbol": "beta_tpr"},
    "h": {"mode": 0.745, "source": "Table J.4", "line": "1576", "symbol": "h"},
    "phiss": {"mode": 5.546, "source": "Table J.4", "line": "1577", "symbol": "S''"},
    "i_p": {"mode": 0.363, "source": "Table J.4", "line": "1578", "symbol": "iota_p"},
    "i_w": {"mode": 0.521, "source": "Table J.4", "line": "1579", "symbol": "iota_w"},
    "alpha": {"mode": 0.195, "source": "Table J.4", "line": "1580", "symbol": "alpha"},
    "zeta_p": {"mode": 0.639, "source": "Table J.4", "line": "1581", "symbol": "zeta_p"},
    "zeta_w": {"mode": 0.602, "source": "Table J.4", "line": "1582", "symbol": "zeta_w"},
    "Phi_p": {"mode": 1.511, "source": "Table J.4", "line": "1583", "symbol": "Phi_p"},
    "psi": {"mode": 0.621, "source": "Table J.4", "line": "1584", "symbol": "psi"},
    "phi_pi": {"mode": 1.979, "source": "Table J.4", "line": "1585", "symbol": "phi_pi"},
    "phi_y": {"mode": 0.002, "source": "Table J.4", "line": "1586", "symbol": "phi_y"},
    "phi_dy": {"mode": 0.212, "source": "Table J.4", "line": "1587", "symbol": "phi_dy"},
    "phi_sprd": {"mode": 0.143, "source": "Table J.4", "line": "1588", "symbol": "phi_s"},
    "rho": {"mode": 0.786, "source": "Table J.4", "line": "1589", "symbol": "rho"},
    "kap_tau": {"mode": 0.305, "source": "Table J.4", "line": "1590", "symbol": "kappa_tau"},
    "pac": {"mode": 0.101, "source": "Table J.4", "line": "1591", "symbol": "kappa"},
    "LEV": {"mode": 2.998, "source": "Table J.4", "line": "1592", "symbol": "LEV"},
    "theta": {"mode": 0.935, "source": "Table J.4", "line": "1593", "symbol": "theta"},
    "mean_term_spread": {"mode": 0.406, "source": "Table J.4", "line": "1594", "symbol": "termspread"},
    "mean_spread": {"mode": 0.550, "source": "Table J.4", "line": "1595", "symbol": "spread"},
    "trend": {"mode": 0.446, "source": "Table J.4", "line": "1596", "symbol": "gamma"},
    "mean_Pi": {"mode": 0.730, "source": "Table J.4", "line": "1597", "symbol": "pi"},
    "mean_l": {"mode": -2.260, "source": "Table J.4", "line": "1598", "symbol": "l"},
    # Table J.5 lines 1609--1628.
    "rho_r": {"mode": 0.528, "source": "Table J.5", "line": "1609", "symbol": "rho_r"},
    "rho_g": {"mode": 0.976, "source": "Table J.5", "line": "1610", "symbol": "rho_g"},
    "rho_i": {"mode": 0.554, "source": "Table J.5", "line": "1611", "symbol": "rho_i"},
    "rho_z": {"mode": 0.927, "source": "Table J.5", "line": "1612", "symbol": "rho_z"},
    "rho_p": {"mode": 0.958, "source": "Table J.5", "line": "1613", "symbol": "rho_p"},
    "rho_w": {"mode": 0.977, "source": "Table J.5", "line": "1614", "symbol": "rho_w"},
    "rho_u": {"mode": 0.766, "source": "Table J.5", "line": "1615", "symbol": "rho_u"},
    "rho_lk": {"mode": 0.972, "source": "Table J.5", "line": "1616", "symbol": "rho_lk"},
    "mu_p": {"mode": 0.690, "source": "Table J.5", "line": "1617", "symbol": "mu_p"},
    "mu_w": {"mode": 0.602, "source": "Table J.5", "line": "1618", "symbol": "mu_w"},
    "rho_gz": {"mode": 0.375, "source": "Table J.5", "line": "1619", "symbol": "rho_gz"},
    "sig_g": {"mode": 0.239, "source": "Table J.5", "line": "1620", "symbol": "sigma_g"},
    "sig_z": {"mode": 0.294, "source": "Table J.5", "line": "1621", "symbol": "sigma_z"},
    "sig_r": {"mode": 0.103, "source": "Table J.5", "line": "1622", "symbol": "sigma_r"},
    "sig_i": {"mode": 0.612, "source": "Table J.5", "line": "1623", "symbol": "sigma_i"},
    "sig_p": {"mode": 0.085, "source": "Table J.5", "line": "1624", "symbol": "sigma_p"},
    "sig_w": {"mode": 0.390, "source": "Table J.5", "line": "1625", "symbol": "sigma_w"},
    "sig_u": {"mode": 0.507, "source": "Table J.5", "line": "1626", "symbol": "sigma_u"},
    "sig_lk": {"mode": 0.323, "source": "Table J.5", "line": "1627", "symbol": "sigma_lk"},
}

TOP_D437_NAMES = [
    "rho_g",
    "rho_gz",
    "mean_term_spread",
    "rho",
    "phi_y",
    "rho_u",
    "sig_i",
    "sig_w",
    "alpha",
    "theta",
    "trend",
    "phi_pi",
    "rho_z",
    "h",
]

SELECTED_NAMES = TOP_D437_NAMES
LPROB_COLLAPSE_TOL = -50.0
PROMOTION_GAIN_TOL = 0.5


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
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


def json_default(obj: Any) -> Any:
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.bool_):
        return bool(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    return str(obj)


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    return proc.stdout.strip() or "UNKNOWN"


def load_candidate(path: Path) -> tuple[list[str], np.ndarray, dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    return (
        [str(name) for name in payload["parameter_names"]],
        np.asarray(payload["candidate_vector"], dtype=float),
        dict(payload.get("summary", {})),
    )


def seed_for(d309: Any, seed_name: str) -> dict[str, Any]:
    for seed in d309.SEEDS:
        if seed["seed"] == seed_name:
            return seed
    raise KeyError(seed_name)


def official_rhog_vector(names: list[str], vector: np.ndarray) -> np.ndarray:
    out = vector.copy()
    out[names.index("rho_g")] = OFFICIAL_MODE_MAP["rho_g"]["mode"]
    return out


def vector_with_modes(names: list[str], base: np.ndarray, mode_names: list[str]) -> np.ndarray:
    out = base.copy()
    missing = [name for name in mode_names if name not in names or name not in OFFICIAL_MODE_MAP]
    if missing:
        raise RuntimeError(f"missing official mode map entries: {missing}")
    for name in mode_names:
        out[names.index(name)] = float(OFFICIAL_MODE_MAP[name]["mode"])
    return out


def selected_mode_names(names: list[str], which: str) -> list[str]:
    mapped = [name for name in names if name in OFFICIAL_MODE_MAP]
    if which == "rho_g_only":
        return ["rho_g"]
    if which == "d437_top_modes":
        return [name for name in TOP_D437_NAMES if name in names and name in OFFICIAL_MODE_MAP]
    if which == "all_printed_modes":
        return mapped
    if which == "all_printed_modes_without_constants":
        return [name for name in mapped if name not in {"mean_l"}]
    raise KeyError(which)


def official_mode_rows(names: list[str]) -> list[dict[str, Any]]:
    rows = []
    for name in names:
        meta = OFFICIAL_MODE_MAP.get(name)
        rows.append(
            {
                "parameter": name,
                "mapped": meta is not None,
                "official_mode": meta["mode"] if meta else "",
                "source": meta["source"] if meta else "",
                "source_line": meta["line"] if meta else "",
                "source_symbol": meta["symbol"] if meta else "",
            }
        )
    return rows


def finite_float(value: Any) -> float:
    try:
        return float(value)
    except Exception:
        return math.nan


def classify_endpoint(best: dict[str, Any], d437_lprob: float | None, proposal_summary: dict[str, Any]) -> tuple[str, str]:
    if not best.get("all_finite"):
        return "appendix_j_official_table_mode_replay_blocked", "no source-backed official-mode vector replayed finite"
    if d437_lprob is not None and finite_float(best.get("gain_vs_d437")) < LPROB_COLLAPSE_TOL:
        return "appendix_j_official_table_mode_object_mismatch", "official table-mode vector collapses relative to D437 official-rho_g center"
    if proposal_summary.get("diag_positive_count", 0) > 0 or proposal_summary.get("diag_nonfinite_count", 0) > 0:
        return "appendix_j_official_table_mode_geometry_partial", "official table-mode replay finite but diagonal geometry remains incomplete"
    if proposal_summary.get("proposal_status") == "ran" and finite_float(proposal_summary.get("proposal_best_gain")) <= PROMOTION_GAIN_TOL:
        return "appendix_j_official_table_mode_covariance_frontier_nominated", "official table-mode vector passes bounded replay and local proposal preflight"
    return "appendix_j_official_table_mode_replay_partial", "official table-mode replay is finite but local proposal cloud remains improvable"


def write_markdown(result: dict[str, Any]) -> None:
    endpoint_lines = []
    for row in result["endpoint_results"]:
        endpoint_lines.append(
            f"- `{row['endpoint']}`: `{row['classification']}`. {row['classification_reason']} "
            f"best vector `{row.get('best_vector_label')}`, best lprob `{row.get('best_lprob')}`, "
            f"gain vs D437 `{row.get('best_gain_vs_d437')}`, proposal best gain `{row.get('proposal_best_gain')}`."
        )
    PHASE_RESULT.write_text(
        f"""# D438 Appendix J Official Table-Mode Replay Result

Date: 2026-07-05 HKT

Verdict: `{result['overall_verdict']}`

D438 asks whether the strict package-local Appendix J object can accept the
published Table J.4--J.5 posterior-mode coordinates as a coherent same-object
mode candidate. It replays both endpoint hypotheses and does not run MCMC or
claim Tables J.4--J.5/Figures J.11--J.12 replication.

## Endpoint Results

{chr(10).join(endpoint_lines)}

## Nonclaims

No Appendix J posterior sampler, MCMC convergence, Tables J.4--J.5 replication,
Figures J.11--J.12 replication, paper-error claim, final Appendix J truth
claim, or overall BGS completion is certified.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D438 Appendix J Official Table-Mode Replay

Overall verdict: `{result['overall_verdict']}`.

The run tests whether published Appendix J posterior modes are coherent under
the strict package-local pydsge object. Use this as route evidence only; it is
not a posterior-output replication.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D438 Node: Appendix J Official Table-Mode Replay

Node type: `source_table_mode_replay`

Verdict: `{result['overall_verdict']}`

Evidence:

- mode map: `{rel(MODE_MAP_TSV)}`
- vector replay: `{rel(REPLAY_TSV)}`
- diagonal curvature: `{rel(DIAG_TSV)}`
- selected proposal cloud: `{rel(PROPOSAL_TSV)}`
- route matrix: `{rel(ROUTE_TSV)}`
- result JSON: `{rel(RESULT_JSON)}`

Boundary: no posterior/MCMC/table/figure replication claim.
""",
        encoding="utf-8",
    )


def write_manifest() -> None:
    paths = [
        PLAN,
        Path(__file__),
        D437_SCRIPT,
        D437_RESULT,
        D309_SCRIPT,
        OFFICIAL_TEXT,
        *J_CANDIDATES.values(),
        RESULT_JSON,
        MODE_MAP_TSV,
        REPLAY_TSV,
        DIAG_TSV,
        PROPOSAL_TSV,
        ROUTE_TSV,
        PHASE_RESULT,
        SENIOR_READOUT,
        NODE_CARD,
    ]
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
    write_tsv(MANIFEST_TSV, rows, ["path", "exists", "sha256", "size"])


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    (RUN / "mplconfig").mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python": sys.executable,
        "platform": platform.platform(),
        "endpoint_results": [],
        "errors": [],
    }
    replay_rows: list[dict[str, Any]] = []
    diag_rows: list[dict[str, Any]] = []
    proposal_rows: list[dict[str, Any]] = []
    route_rows: list[dict[str, Any]] = []
    try:
        d437 = load_module(D437_SCRIPT, "d438_d437")
        d309 = d437.load_module(D309_SCRIPT, "d438_d309")
        d437_result = json.loads(D437_RESULT.read_text(encoding="utf-8"))
        d437_lprob = {row["endpoint"]: row.get("base_lprob") for row in d437_result.get("endpoint_results", [])}
        all_mode_rows: list[dict[str, Any]] = []
        for endpoint, candidate_path in J_CANDIDATES.items():
            names, raw_vector, candidate_summary = load_candidate(candidate_path)
            all_mode_rows.extend([{**row, "endpoint": endpoint} for row in official_mode_rows(names)])
            seed = seed_for(d309, endpoint)
            mod, loaded = d309.setup_model(seed)
            prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
            if prior_names != names:
                raise RuntimeError(f"{endpoint}: candidate parameter names do not match model prior names")
            bounds = d309.bounds_for(mod, len(names))
            vector_specs = [
                ("d351_candidate", [], raw_vector),
                ("d437_official_rho_g", ["rho_g"], official_rhog_vector(names, raw_vector)),
                ("d438_top_d437_printed_modes", selected_mode_names(names, "d437_top_modes"), vector_with_modes(names, raw_vector, selected_mode_names(names, "d437_top_modes"))),
                ("d438_all_printed_modes", selected_mode_names(names, "all_printed_modes"), vector_with_modes(names, raw_vector, selected_mode_names(names, "all_printed_modes"))),
                (
                    "d438_all_printed_modes_without_mean_l",
                    selected_mode_names(names, "all_printed_modes_without_constants"),
                    vector_with_modes(names, raw_vector, selected_mode_names(names, "all_printed_modes_without_constants")),
                ),
            ]
            endpoint_replays: list[dict[str, Any]] = []
            for label, mode_names, vector in vector_specs:
                comp = d437.evaluate(d309, mod, vector)
                row = {
                    "endpoint": endpoint,
                    "vector_label": label,
                    "mode_parameter_count": len(mode_names),
                    "mode_parameters": ";".join(mode_names),
                    "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                    "candidate_json": rel(candidate_path),
                    "candidate_sha256": sha256(candidate_path),
                    "lprior": comp["lprior"],
                    "llike": comp["llike"],
                    "lprob": comp["lprob"],
                    "all_finite": comp["all_finite"],
                    "error": comp["error"],
                    "gain_vs_d351": comp["lprob"] - endpoint_replays[0]["lprob"] if endpoint_replays and comp["all_finite"] and endpoint_replays[0]["all_finite"] else math.nan,
                    "gain_vs_d437": comp["lprob"] - d437_lprob[endpoint] if comp["all_finite"] and d437_lprob.get(endpoint) is not None else math.nan,
                }
                endpoint_replays.append(row)
                replay_rows.append(row)
            finite_replays = [row for row in endpoint_replays if row["all_finite"]]
            best = max(finite_replays, key=lambda row: row["lprob"]) if finite_replays else {"all_finite": False}
            best_label = best.get("vector_label", "none")
            best_vector = next(vector for label, _mode_names, vector in vector_specs if label == best_label) if finite_replays else raw_vector
            base = d437.evaluate(d309, mod, best_vector)
            proposal_summary: dict[str, Any] = {
                "diag_positive_count": math.nan,
                "diag_nonfinite_count": math.nan,
                "proposal_status": "skipped_no_finite_best",
                "proposal_best_gain": math.nan,
            }
            if base["all_finite"]:
                drows, dsummary = d437.diagonal_curvature(d309, mod, endpoint, names, best_vector, base, bounds)
                diag_rows.extend(drows)
                proposal_summary.update(dsummary)
                if dsummary["diag_positive_count"] == 0 and dsummary["diag_nonfinite_count"] == 0:
                    _hrows, hsummary, precision, selected_indices = d437.selected_hessian(d309, mod, endpoint, names, best_vector, base, bounds)
                    proposal_summary.update(hsummary)
                    prows, psummary = d437.proposal_cloud(d309, mod, endpoint, names, best_vector, base, precision, selected_indices, bounds)
                    proposal_rows.extend(prows)
                    proposal_summary.update(psummary)
            classification, reason = classify_endpoint(best, d437_lprob.get(endpoint), proposal_summary)
            summary = {
                "endpoint": endpoint,
                "classification": classification,
                "classification_reason": reason,
                "best_vector_label": best_label,
                "best_lprob": best.get("lprob"),
                "best_gain_vs_d437": best.get("gain_vs_d437"),
                "proposal_best_gain": proposal_summary.get("proposal_best_gain"),
                "proposal_improve_count": proposal_summary.get("proposal_improve_count"),
                "diag_positive_count": proposal_summary.get("diag_positive_count"),
                "diag_nonfinite_count": proposal_summary.get("diag_nonfinite_count"),
                "precision_pd": proposal_summary.get("precision_pd"),
                "candidate_summary": candidate_summary,
            }
            result["endpoint_results"].append(summary)
            route_rows.append(
                {
                    **summary,
                    "committee_effect": "Official Table J.4--J.5 mode replay is source-backed route evidence only; same-object posterior/output route remains absent unless posterior/draw/table/figure gates pass.",
                }
            )
        write_tsv(MODE_MAP_TSV, all_mode_rows, ["endpoint", "parameter", "mapped", "official_mode", "source", "source_line", "source_symbol"])
        classes = {row["classification"] for row in result["endpoint_results"]}
        if classes == {"appendix_j_official_table_mode_covariance_frontier_nominated"}:
            result["overall_verdict"] = "appendix_j_official_table_mode_covariance_frontier_nominated"
        elif any("mismatch" in cls or "blocked" in cls for cls in classes):
            result["overall_verdict"] = "appendix_j_official_table_mode_replay_blocked_or_mismatch"
        else:
            result["overall_verdict"] = "appendix_j_official_table_mode_replay_partial"
    except Exception as exc:  # noqa: BLE001
        result["overall_verdict"] = "appendix_j_official_table_mode_runtime_blocked"
        result["errors"].append({"type": type(exc).__name__, "message": str(exc), "traceback_tail": traceback.format_exc().splitlines()[-20:]})
    finally:
        result["elapsed_seconds"] = time.time() - started
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_tsv(
            REPLAY_TSV,
            replay_rows,
            [
                "endpoint",
                "vector_label",
                "mode_parameter_count",
                "mode_parameters",
                "loaded_rows",
                "lprior",
                "llike",
                "lprob",
                "all_finite",
                "gain_vs_d351",
                "gain_vs_d437",
                "error",
                "candidate_json",
                "candidate_sha256",
            ],
        )
        write_tsv(
            DIAG_TSV,
            diag_rows,
            [
                "endpoint",
                "parameter_index",
                "parameter",
                "center_value",
                "step",
                "minus_value",
                "plus_value",
                "minus_lprob",
                "center_lprob",
                "plus_lprob",
                "diagonal_curvature",
                "status",
                "finite_pair",
                "minus_status",
                "plus_status",
                "minus_error",
                "plus_error",
            ],
        )
        write_tsv(
            PROPOSAL_TSV,
            proposal_rows,
            [
                "endpoint",
                "basis_parameter",
                "side",
                "scale",
                "lprior",
                "llike",
                "lprob",
                "gain_vs_base",
                "all_finite",
                "move_status",
                "error",
            ],
        )
        write_tsv(
            ROUTE_TSV,
            route_rows,
            [
                "endpoint",
                "classification",
                "classification_reason",
                "best_vector_label",
                "best_lprob",
                "best_gain_vs_d437",
                "proposal_best_gain",
                "proposal_improve_count",
                "diag_positive_count",
                "diag_nonfinite_count",
                "precision_pd",
                "committee_effect",
            ],
        )
        write_markdown(result)
        write_manifest()
    return 0 if not result["errors"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
