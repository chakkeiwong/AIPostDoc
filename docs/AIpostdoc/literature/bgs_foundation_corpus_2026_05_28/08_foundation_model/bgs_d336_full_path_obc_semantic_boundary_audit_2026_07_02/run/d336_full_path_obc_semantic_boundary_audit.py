#!/usr/bin/env python3
"""D336 audit full-path OBC semantic boundary after prefix alignment."""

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
from pathlib import Path
from typing import Any

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
NODE_DIR = PKG / "node_cards"
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

PLAN = ROOT / "docs/plans/bgs_d336_full_path_obc_semantic_boundary_audit_plan_2026_07_02.md"
D153 = BASE / "bgs_d153_b16_official_mask_obc_flag_localization_2026_06_29"
D153_RUNNER = D153 / "run/d153_b16_official_mask_obc_flag_localization.py"
D286 = BASE / "bgs_d286_active_lambda_fresh_extraction_obc_gate_2026_07_01"
D286_RUNNER = D286 / "run/d286_active_lambda_fresh_extraction_obc_gate.py"
D286_NPZ = D286 / "run/output/d286_active_lambda_mode_fresh_active_lambda_epsd.npz"
D286_SUMMARY = D286 / "run/d286_fresh_extraction_obc_summary.tsv"
D286_EVENTS = D286 / "run/d286_fresh_extraction_obc_events.tsv"
D333 = BASE / "bgs_d333_true_prefix_boundary_regime_diagnostic_2026_07_02"
D333_BOUNDARY = D333 / "run/d333_prefix_boundary_summary.tsv"
D333_PERIODIC = D333 / "run/d333_periodic_solution_diagnostic.tsv"
D333_PATH = D333 / "run/d333_path_summary.tsv"
D333_LAG_H101 = D333 / "run/generated_mods/d333_lag_aware_base_h101/Output/d333_active_lambda_same_parameter_results.mat"
D333_LAG_PERIODIC_H102 = D333 / "run/generated_mods/d333_lag_aware_periodic_true_h102/Output/d333_active_lambda_same_parameter_results.mat"
D333_LAG_PERIODIC_H185 = D333 / "run/generated_mods/d333_lag_aware_periodic_true_h185/Output/d333_active_lambda_same_parameter_results.mat"
D334_BRANCH = BASE / "bgs_d334_same_surface_prefix_path_consistency_2026_07_02/run/d334_branch_summary.tsv"
D335_GATE = BASE / "bgs_d335_prefix_strict_residual_localizer_2026_07_02/run/d335_gate_classification.tsv"

PYDSGE_ENGINE = Path("/home/chakwong/miniconda3/envs/bgs-pydsge-py38/lib/python3.8/site-packages/pydsge/engine.py")
PYDSGE_TOOLS = Path("/home/chakwong/miniconda3/envs/bgs-pydsge-py38/lib/python3.8/site-packages/pydsge/tools.py")
DYNARE_OCCBIN_SOLVER = Path("/usr/lib/dynare/matlab/+occbin/solve_one_constraint.m")

RESULT_JSON = RUN / "d336_full_path_obc_semantic_boundary_audit_result.json"
MANIFEST_JSON = RUN / "d336_run_manifest.json"
SOURCE_TSV = RUN / "d336_obc_algorithm_source_semantics.tsv"
TIMELINE_TSV = RUN / "d336_obc_boundary_timeline.tsv"
COMPARE_TSV = RUN / "d336_periodic_true_path_comparison.tsv"
WINDOW_TSV = RUN / "d336_event_window_alignment.tsv"
GATE_TSV = RUN / "d336_gate_classification.tsv"
PHASE_RESULT = PKG / "d336_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d336.md"
NODE_CARD = NODE_DIR / "d336_node_001_full_path_obc_semantic_boundary.md"

STRICT_TOL = 1e-6
LOOSE_TOL = 1e-2
REPORT_TOL = 1e-3
FOCUS_PERIOD_START = 95
FOCUS_PERIOD_END = 185
HEADLINES = {"y", "c", "i", "Pi", "rn", "r", "GDP", "Cons", "Inv", "Infl", "GZSpread", "CBL", "w", "c_r", "i_f", "cf_r"}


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


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace") if path.exists() else ""


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def json_default(obj: Any) -> Any:
    if isinstance(obj, Path):
        return rel(obj)
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.bool_):
        return bool(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    return str(obj)


def finite_float(value: Any) -> float | str:
    try:
        v = float(value)
    except Exception:
        return str(value)
    if math.isnan(v):
        return "nan"
    if math.isinf(v):
        return "inf" if v > 0 else "-inf"
    return v


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    return proc.stdout.strip() or "UNKNOWN"


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def line_with(path: Path, needles: list[str]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    lines = read(path).splitlines()
    for needle in needles:
        for idx, line in enumerate(lines, start=1):
            if needle in line:
                rows.append({"source_file": rel(path), "line": idx, "needle": needle, "text": line.strip()})
    return rows


def source_semantics_rows() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    rows.extend(line_with(PYDSGE_ENGINE, ["def find_lk", "flag = 1", "flag = 2", "bruite_wrapper", "if l == 999", "check_cnst(bmat, bterm, 4", "return 999, 999"]))
    rows.extend(line_with(PYDSGE_TOOLS, ["state, (l, k), flag = pelf.t_func", "superflag |= flag", "return X, (LK", "find_lk(bmat, bterm, x_bar, state)"]))
    rows.extend(line_with(DYNARE_OCCBIN_SOLVER, ["periodic_solution", "is_periodic", "error_flag = 310", "binding_indicator_history", "Occbin solver loops between two regimes"]))
    for row in rows:
        if "pydsge/engine.py" in row["source_file"]:
            row["semantics"] = "pydsge local finite (l,k) search with approximate fallback flags"
        elif "pydsge/tools.py" in row["source_file"]:
            row["semantics"] = "pydsge simulation accumulates local t_func flags"
        else:
            row["semantics"] = "Dynare OccBin full anticipated regime iteration with periodic-cycle option"
    return rows


def setup_model() -> tuple[Any, np.ndarray, np.ndarray, np.ndarray, Any]:
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)
    d286 = load_module(D286_RUNNER, "d336_d286")
    d153 = load_module(D153_RUNNER, "d336_d153")
    mod, _loaded, _names, _raw = d286.setup_active_lambda_nonlinear()
    z = np.load(D286_NPZ)
    pars = np.asarray(z["pars"], dtype=float)
    init = np.asarray(z["init"], dtype=float)
    resid = np.asarray(z["resid"], dtype=float)
    mod.set_par(pars[0], l_max=3, k_max=16)
    return mod, init, resid, pars, d153


def simulate_with_exactness(d153: Any, mod: Any, init: np.ndarray, resid: np.ndarray, l_max: int, k_max: int) -> tuple[np.ndarray, list[dict[str, Any]]]:
    mod.set_par(np.asarray(np.load(D286_NPZ)["pars"][0], dtype=float), l_max=l_max, k_max=k_max)
    _omg, _lam, x_bar = mod.sys
    _pmat, _qmat, _pterm, _qterm, bmat, bterm = mod.precalc_mat
    states = [np.asarray(init[0], dtype=float).copy()]
    rows: list[dict[str, Any]] = []
    for time_idx, eps_t in enumerate(np.asarray(resid[0], dtype=float)):
        pre_state = states[-1]
        q = np.hstack((pre_state[-(mod.dimq - mod.dimeps):], eps_t))
        details = best_candidate_details(d153, bmat, bterm, float(x_bar), q)
        state, (l_val, k_val), flag = mod.t_func(pre_state, eps_t, return_k=True, linear=False)
        state = np.asarray(state, dtype=float)
        rows.append(
            {
                "horizon_label": f"l{l_max}_k{k_max}",
                "period": int(time_idx + 1),
                "returned_l": int(l_val),
                "returned_k": int(k_val),
                "flag": int(flag) if isinstance(flag, (int, np.integer, bool, np.bool_)) else int(bool(flag)),
                "state_finite": bool(np.isfinite(state).all()),
                **details,
            }
        )
        states.append(state)
    return np.asarray(states[1:], dtype=float), rows


def best_candidate_details(d153: Any, bmat: np.ndarray, bterm: np.ndarray, x_bar: float, q: np.ndarray) -> dict[str, Any]:
    _families, l_max, k_max = bterm.shape
    exact_count = 0
    best_score = math.inf
    best_l = -1
    best_k = -1
    best_family = ""
    best_name = ""
    for l_val in range(l_max):
        for k_val in range(1, k_max):
            margins = {family: float(d153.constraint_margin(bmat, bterm, x_bar, family, l_val, k_val, q)) for family in d153.CONSTRAINT_FAMILIES}
            violations = [
                (0, "entry condition for a positive binding spell", max(0.0, -margins[0]) if l_val else 0.0),
                (1, "continued binding entry condition", max(0.0, -margins[1]) if l_val > 1 else 0.0),
                (4, "binding condition at the candidate spell", max(0.0, -margins[4])),
                (2, "relaxation condition after the binding spell", max(0.0, margins[2])),
                (3, "exit condition for a multi-period recovery spell", max(0.0, margins[3]) if k_val > 1 else 0.0),
            ]
            score_family, score_name, score = max(violations, key=lambda item: item[2])
            if score < best_score:
                best_score = float(score)
                best_l = int(l_val)
                best_k = int(k_val)
                best_family = str(score_family)
                best_name = score_name
            if d153.candidate_is_exact_solution(bmat, bterm, x_bar, l_val, k_val, q):
                exact_count += 1
    return {
        "exact_candidate_count": int(exact_count),
        "best_l": int(best_l),
        "best_k": int(best_k),
        "best_pair": f"{best_l},{best_k}",
        "best_violation_score": finite_float(best_score),
        "dominant_violation_family": best_family,
        "dominant_violation_name": best_name,
    }


def mat_names(value: Any) -> list[str]:
    arr = np.asarray(value)
    if arr.ndim == 0:
        return [str(arr.item())]
    return [str(x.item() if hasattr(x, "item") else x) for x in arr.reshape(-1)]


def normalize_path_array(value: Any, n_endo: int) -> np.ndarray:
    arr = np.asarray(value, dtype=float)
    if arr.ndim == 1:
        if arr.size == n_endo:
            return arr.reshape(1, n_endo)
        if n_endo and arr.size % n_endo == 0:
            return arr.reshape(-1, n_endo)
        return np.atleast_2d(arr)
    return arr


def load_dynare(path: Path) -> tuple[list[str], np.ndarray, dict[str, Any]]:
    data = sio.loadmat(path, squeeze_me=True, struct_as_record=False)
    m = data["M_"]
    oo = data["oo_"]
    names = mat_names(m.endo_names)
    piecewise = normalize_path_array(oo.occbin.simul.piecewise, len(names))
    meta = {"mat_path": rel(path), "sha256": sha256(path), "rows": int(piecewise.shape[0]), "cols": int(piecewise.shape[1]), "finite": bool(np.isfinite(piecewise).all())}
    return names, piecewise, meta


def compare_paths(pyd_names: list[str], pyd_path: np.ndarray, dyn_names: list[str], dyn_path: np.ndarray, label: str) -> list[dict[str, Any]]:
    dyn_pos = {name: idx for idx, name in enumerate(dyn_names)}
    rows: list[dict[str, Any]] = []
    horizon = min(pyd_path.shape[0], dyn_path.shape[0])
    for p_idx, name in enumerate(pyd_names):
        if name.endswith("_lag") or name not in dyn_pos:
            continue
        d_idx = dyn_pos[name]
        p = np.asarray(pyd_path[:horizon, p_idx], dtype=float)
        d = np.asarray(dyn_path[:horizon, d_idx], dtype=float)
        diff = p - d
        absdiff = np.abs(diff)
        max_idx = int(np.nanargmax(absdiff)) if absdiff.size else -1
        max_abs = float(np.nanmax(absdiff)) if absdiff.size else math.nan
        rows.append(
            {
                "comparison_label": label,
                "variable": name,
                "headline": name in HEADLINES,
                "horizon": int(horizon),
                "max_abs_diff": finite_float(max_abs),
                "max_abs_diff_period": max_idx + 1 if max_idx >= 0 else "",
                "rms_diff": finite_float(np.sqrt(np.nanmean(diff * diff))),
                "last_diff": finite_float(diff[-1]),
                "strict_match_1e_6": bool(math.isfinite(max_abs) and max_abs <= STRICT_TOL),
                "loose_match_1e_2": bool(math.isfinite(max_abs) and max_abs <= LOOSE_TOL),
                "report_match_1e_3": bool(math.isfinite(max_abs) and max_abs <= REPORT_TOL),
            }
        )
    rows.sort(key=lambda row: float(row["max_abs_diff"]) if str(row["max_abs_diff"]) not in {"", "nan", "inf", "-inf"} else -1.0, reverse=True)
    return rows


def first_int(rows: list[dict[str, str]], key_filter: tuple[str, str], column: str) -> int | None:
    key, value = key_filter
    for row in rows:
        if row.get(key) == value and row.get(column, "") not in {"", "none"}:
            try:
                return int(float(row[column]))
            except Exception:
                return None
    return None


def summarize_lk_rows(rows: list[dict[str, Any]], label: str) -> dict[str, Any]:
    flags = [row for row in rows if int(row["flag"]) != 0]
    flagged_zero = [row for row in flags if int(row["exact_candidate_count"]) == 0]
    scores = [float(row["best_violation_score"]) for row in flagged_zero if str(row["best_violation_score"]) not in {"", "nan", "inf", "-inf"}]
    return {
        "source": label,
        "first_flag_period": int(flags[0]["period"]) if flags else "",
        "flag_count": len(flags),
        "first_flagged_zero_exact_candidate_period": int(flagged_zero[0]["period"]) if flagged_zero else "",
        "flagged_zero_exact_candidate_count": len(flagged_zero),
        "max_flagged_zero_exact_best_violation": finite_float(max(scores)) if scores else "",
        "first_flagged_material_violation_period": int(next((row["period"] for row in flagged_zero if str(row["best_violation_score"]) not in {"", "nan", "inf", "-inf"} and float(row["best_violation_score"]) > 0.25), "")) if any(str(row["best_violation_score"]) not in {"", "nan", "inf", "-inf"} and float(row["best_violation_score"]) > 0.25 for row in flagged_zero) else "",
    }


def write_records(result: dict[str, Any]) -> None:
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    verdict = result.get("verdict", "UNKNOWN")
    if verdict == "D336_FULL_PATH_EXACT_OBC_ROUTE_BLOCKED_PREFIX_ALIGNMENT_ACCEPTED":
        bottom = (
            "D336 keeps the full-path exact-OBC gate blocked. The last standard non-periodic "
            "prefix remains usable as numerical-alignment evidence, but the full h185 route is "
            "not a promoted pydsge-Dynare match: Dynare's finite h185 path relies on "
            "`periodic_solution=true`, differs materially from pydsge, and overlaps the window "
            "where stronger pydsge exactness diagnostics find no exact candidate / material "
            "violations."
        )
    elif verdict == "D336_FULL_PATH_ROUTE_ACCEPTED_WITH_EXPLICIT_APPROXIMATION_BOUNDARY":
        bottom = (
            "D336 accepts a full-path route only with explicit approximation boundaries. "
            "This verdict should be used carefully and does not imply strict exactness."
        )
    else:
        bottom = f"D336 ended with `{verdict}`; see result JSON for details."
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D336 Phase Result: Full-Path OBC Semantic Boundary Audit",
                "",
                f"Verdict: `{verdict}`",
                "",
                bottom,
                "",
                f"Source semantics: `{rel(SOURCE_TSV)}`.",
                f"OBC timeline: `{rel(TIMELINE_TSV)}`.",
                f"Periodic-true path comparisons: `{rel(COMPARE_TSV)}`.",
                f"Event-window alignment: `{rel(WINDOW_TSV)}`.",
                f"Gate classification: `{rel(GATE_TSV)}`.",
                "",
                "Committee report wording: prefix numerical alignment may be cited. Full-path exact OBC validation remains blocked unless a later phase supplies a same-object solver route. `periodic_solution=true` is diagnostic evidence, not final implementation authority.",
                "",
                "Nonclaims: no final BGS replication, no exact full-path OBC validation, no acceptance of `periodic_solution=true` as final implementation, no posterior/convergence claim, no structural QE/CBL effect-size validation, and no published-paper error accusation.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout: D336\n\n" + bottom + "\n", encoding="utf-8")
    NODE_CARD.write_text("# D336 Node 001: Full-Path OBC Semantic Boundary\n\n" f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n", encoding="utf-8")


def main() -> int:
    started = time.time()
    for path in [RUN / "mplconfig", RUN / "numba_cache", NODE_DIR]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D336",
        "objective": "full-path OBC semantic boundary audit",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "platform": platform.platform(),
        "nonclaims": [
            "no_final_bgs_replication",
            "no_exact_full_path_obc_validation",
            "no_periodic_solution_promotion",
            "no_posterior_convergence_claim",
            "no_structural_effect_size_validation",
            "no_paper_error_accusation",
        ],
    }
    try:
        required = [
            PLAN,
            D153_RUNNER,
            D286_RUNNER,
            D286_NPZ,
            D286_SUMMARY,
            D286_EVENTS,
            D333_BOUNDARY,
            D333_PERIODIC,
            D333_PATH,
            D333_LAG_H101,
            D333_LAG_PERIODIC_H102,
            D333_LAG_PERIODIC_H185,
            D334_BRANCH,
            D335_GATE,
            PYDSGE_ENGINE,
            PYDSGE_TOOLS,
            DYNARE_OCCBIN_SOLVER,
        ]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result.update({"verdict": "D336_BLOCKED_MISSING_INPUTS", "missing_inputs": missing, "blocker": "missing required inputs"})
            return 1

        source_rows = source_semantics_rows()
        write_tsv(SOURCE_TSV, source_rows, ["source_file", "line", "needle", "text", "semantics"])

        mod, init, resid, _pars, d153 = setup_model()
        pyd_source_path, lk_source = simulate_with_exactness(d153, mod, init, resid, 3, 16)
        pyd_stronger_path, lk_stronger = simulate_with_exactness(d153, mod, init, resid, 6, 64)
        pyd_names = [str(x) for x in mod.vv]

        dyn_h102_names, dyn_h102, dyn_h102_meta = load_dynare(D333_LAG_PERIODIC_H102)
        dyn_h185_names, dyn_h185, dyn_h185_meta = load_dynare(D333_LAG_PERIODIC_H185)
        h102_rows = compare_paths(pyd_names, pyd_source_path, dyn_h102_names, dyn_h102, "lag_aware_periodic_true_h102_vs_pydsge_source_default")
        h185_rows = compare_paths(pyd_names, pyd_source_path, dyn_h185_names, dyn_h185, "lag_aware_periodic_true_h185_vs_pydsge_source_default")
        compare_rows = h102_rows + h185_rows
        write_tsv(COMPARE_TSV, compare_rows, ["comparison_label", "variable", "headline", "horizon", "max_abs_diff", "max_abs_diff_period", "rms_diff", "last_diff", "strict_match_1e_6", "loose_match_1e_2", "report_match_1e_3"])

        d333_boundary = read_tsv(D333_BOUNDARY)
        d333_path = read_tsv(D333_PATH)
        d334_branch = read_tsv(D334_BRANCH)
        d335_gate = read_tsv(D335_GATE)
        lag_last_pass = first_int(d333_boundary, ("branch", "lag_aware"), "last_passing_horizon")
        lag_first_fail = first_int(d333_boundary, ("branch", "lag_aware"), "first_failing_horizon")
        h185_path_row = next((row for row in d333_path if row.get("branch") == "lag_aware" and row.get("horizon") == "185" and row.get("tag") == "periodic_true"), {})
        h102_path_row = next((row for row in d333_path if row.get("branch") == "lag_aware" and row.get("horizon") == "102" and row.get("tag") == "periodic_true"), {})
        source_lk_summary = summarize_lk_rows(lk_source, "pydsge_source_default_l3_k16")
        stronger_lk_summary = summarize_lk_rows(lk_stronger, "pydsge_stronger_l6_k64")
        prefix_summary = next((row for row in d334_branch if row.get("comparison_label") == "lag_aware_h101_base"), {})
        d335_status = {row.get("check"): row.get("status") for row in d335_gate}

        timeline_rows = [
            {"event": "dynare_standard_lag_aware_last_passing_prefix", "period": lag_last_pass or "", "source": rel(D333_BOUNDARY), "interpretation": "last standard non-periodic same-surface Dynare prefix usable for prefix alignment"},
            {"event": "dynare_standard_lag_aware_first_periodic_failure", "period": lag_first_fail or "", "source": rel(D333_BOUNDARY), "interpretation": "standard full-path Dynare/OccBin gate fails from this horizon"},
            {"event": "dynare_periodic_true_h102_binding_start", "period": h102_path_row.get("first_binding_period", ""), "source": rel(D333_PATH), "interpretation": "h102 periodic-true remains nonbinding despite standard solver cycle"},
            {"event": "dynare_periodic_true_h185_binding_start", "period": h185_path_row.get("first_binding_period", ""), "source": rel(D333_PATH), "interpretation": "full h185 periodic-true selects a later binding spell"},
            {"event": "pydsge_source_default_first_flag", "period": source_lk_summary["first_flag_period"], "source": "fresh D336 source-default replay", "interpretation": "source-default pydsge flags are absent if blank"},
            {"event": "pydsge_source_default_first_flagged_zero_exact_candidate", "period": source_lk_summary["first_flagged_zero_exact_candidate_period"], "source": "fresh D336 source-default replay", "interpretation": "zero exact candidates among flagged source-default pydsge fallback events"},
            {"event": "pydsge_stronger_first_flag", "period": stronger_lk_summary["first_flag_period"], "source": "fresh D336 stronger replay", "interpretation": "stronger pydsge exactness flags begin here if nonblank"},
            {"event": "pydsge_stronger_first_flagged_zero_exact_candidate", "period": stronger_lk_summary["first_flagged_zero_exact_candidate_period"], "source": "fresh D336 stronger replay", "interpretation": "stronger scan finds no exact candidate among flagged fallback events from this period if nonblank"},
            {"event": "pydsge_stronger_first_flagged_material_violation", "period": stronger_lk_summary["first_flagged_material_violation_period"], "source": "fresh D336 stronger replay", "interpretation": "best flagged fallback candidate violation exceeds 0.25 from this period if nonblank"},
        ]
        write_tsv(TIMELINE_TSV, timeline_rows, ["event", "period", "source", "interpretation"])

        event_windows: list[dict[str, Any]] = []
        for row in lk_stronger:
            period = int(row["period"])
            if FOCUS_PERIOD_START <= period <= FOCUS_PERIOD_END and int(row["flag"]):
                event_windows.append(row)
        write_tsv(WINDOW_TSV, event_windows, ["horizon_label", "period", "returned_l", "returned_k", "flag", "state_finite", "exact_candidate_count", "best_l", "best_k", "best_pair", "best_violation_score", "dominant_violation_family", "dominant_violation_name"])

        h185_max = float(h185_rows[0]["max_abs_diff"]) if h185_rows else math.inf
        h102_max = float(h102_rows[0]["max_abs_diff"]) if h102_rows else math.inf
        h185_headline_max = max([float(row["max_abs_diff"]) for row in h185_rows if row["headline"]] or [math.inf])
        h102_headline_max = max([float(row["max_abs_diff"]) for row in h102_rows if row["headline"]] or [math.inf])
        h185_binding_start = int(float(h185_path_row.get("first_binding_period", "0") or 0))
        h185_binding_count = int(float(h185_path_row.get("binding_count", "0") or 0))
        stronger_zero_count = int(stronger_lk_summary["flagged_zero_exact_candidate_count"])
        stronger_material_period = stronger_lk_summary["first_flagged_material_violation_period"]
        h185_matches_pydsge = h185_max <= LOOSE_TOL
        h102_matches_pydsge = h102_max <= LOOSE_TOL
        periodic_after_standard_failure = bool(lag_first_fail and h185_binding_start and h185_binding_start > lag_first_fail)
        stronger_exactness_veto = stronger_zero_count > 0 and stronger_material_period != ""
        source_semantics_veto = True

        gate_rows = [
            {"check": "d335_prefix_alignment_accepted", "status": "PASS" if d335_status.get("all_common_variables_pass_1e_2") == "PASS" and d335_status.get("max_residual_below_1e_3") == "PASS" else "FAIL", "evidence": json.dumps(d335_status, sort_keys=True)},
            {"check": "h102_periodic_true_matches_pydsge_loose", "status": "PASS" if h102_matches_pydsge else "FAIL", "evidence": f"max_abs={h102_max}; headline_max={h102_headline_max}"},
            {"check": "h185_periodic_true_matches_pydsge_loose", "status": "PASS" if h185_matches_pydsge else "FAIL", "evidence": f"max_abs={h185_max}; headline_max={h185_headline_max}"},
            {"check": "h185_periodic_true_no_new_binding_spell_after_standard_failure", "status": "PASS" if not periodic_after_standard_failure and h185_binding_count == 0 else "FAIL", "evidence": f"standard_first_fail={lag_first_fail}; h185_binding_start={h185_binding_start}; h185_binding_count={h185_binding_count}"},
            {"check": "pydsge_stronger_exactness_no_material_veto", "status": "PASS" if not stronger_exactness_veto else "FAIL", "evidence": json.dumps(stronger_lk_summary, default=json_default, sort_keys=True)},
            {"check": "source_semantics_same_object_authority", "status": "FAIL" if source_semantics_veto else "PASS", "evidence": "pydsge uses local finite (l,k) search with approximate fallback flags; Dynare periodic_solution selects a periodic-cycle regime history"},
            {"check": "periodic_solution_promotable_as_final_implementation", "status": "PASS" if h185_matches_pydsge and not periodic_after_standard_failure and not stronger_exactness_veto and not source_semantics_veto else "FAIL", "evidence": "requires all full-path same-object criteria to pass"},
        ]
        write_tsv(GATE_TSV, gate_rows, ["check", "status", "evidence"])

        full_route_pass = all(row["status"] == "PASS" for row in gate_rows if row["check"] != "d335_prefix_alignment_accepted")
        if full_route_pass:
            verdict = "D336_FULL_PATH_ROUTE_ACCEPTED_WITH_EXPLICIT_APPROXIMATION_BOUNDARY"
            blocker = "strict exactness remains nonclaim"
            rc = 0
        else:
            verdict = "D336_FULL_PATH_EXACT_OBC_ROUTE_BLOCKED_PREFIX_ALIGNMENT_ACCEPTED"
            blocker = "full-path periodic-true Dynare route and pydsge source-default full path are not accepted as the same exact OBC object"
            rc = 0

        result.update(
            {
                "verdict": verdict,
                "blocker": blocker,
                "dynare_h102_meta": dyn_h102_meta,
                "dynare_h185_meta": dyn_h185_meta,
                "prefix_summary": prefix_summary,
                "source_lk_summary": source_lk_summary,
                "stronger_lk_summary": stronger_lk_summary,
                "h102_max_abs_diff": finite_float(h102_max),
                "h102_headline_max_abs_diff": finite_float(h102_headline_max),
                "h185_max_abs_diff": finite_float(h185_max),
                "h185_headline_max_abs_diff": finite_float(h185_headline_max),
                "h185_binding_start": h185_binding_start,
                "h185_binding_count": h185_binding_count,
                "timeline_tsv": rel(TIMELINE_TSV),
                "compare_tsv": rel(COMPARE_TSV),
                "source_tsv": rel(SOURCE_TSV),
                "event_window_tsv": rel(WINDOW_TSV),
                "gate_tsv": rel(GATE_TSV),
                "run_seconds": round(time.time() - started, 3),
            }
        )
        return rc
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D336_RUNTIME_EXCEPTION"
        result["blocker"] = f"{type(exc).__name__}:{exc}"
        result["run_seconds"] = round(time.time() - started, 3)
        raise
    finally:
        result.setdefault("run_seconds", round(time.time() - started, 3))
        MANIFEST_JSON.write_text(json.dumps({"phase": "D336", "git_commit": result.get("git_commit"), "plan": rel(PLAN), "python_executable": sys.executable, "python_prefix": sys.prefix, "platform": platform.platform()}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_records(result)


if __name__ == "__main__":
    raise SystemExit(main())
