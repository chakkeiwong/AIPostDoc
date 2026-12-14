#!/usr/bin/env python3
"""D335 localize D334 h101 strict residuals."""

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

PLAN = ROOT / "docs/plans/bgs_d335_prefix_strict_residual_localizer_plan_2026_07_02.md"
D286 = BASE / "bgs_d286_active_lambda_fresh_extraction_obc_gate_2026_07_01"
D286_RUNNER = D286 / "run/d286_active_lambda_fresh_extraction_obc_gate.py"
D286_NPZ = D286 / "run/output/d286_active_lambda_mode_fresh_active_lambda_epsd.npz"
D333 = BASE / "bgs_d333_true_prefix_boundary_regime_diagnostic_2026_07_02"
D333_LAG_H101 = D333 / "run/generated_mods/d333_lag_aware_base_h101/Output/d333_active_lambda_same_parameter_results.mat"
D334 = BASE / "bgs_d334_same_surface_prefix_path_consistency_2026_07_02"
D334_RESULT = D334 / "run/d334_same_surface_prefix_path_consistency_result.json"

RESULT_JSON = RUN / "d335_prefix_strict_residual_localizer_result.json"
MANIFEST_JSON = RUN / "d335_run_manifest.json"
SERIES_TSV = RUN / "d335_residual_series_summary.tsv"
TOP_TSV = RUN / "d335_top_residual_events.tsv"
CROSS_TSV = RUN / "d335_threshold_crossings.tsv"
FAMILY_TSV = RUN / "d335_family_summary.tsv"
GATE_TSV = RUN / "d335_gate_classification.tsv"
PHASE_RESULT = PKG / "d335_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d335.md"
NODE_CARD = NODE_DIR / "d335_node_001_prefix_strict_residual_localizer.md"

STRICT_TOL = 1e-6
MID_TOL = 1e-5
HIGH_TOL = 1e-4
REPORT_MAX_TOL = 1e-3
LOOSE_TOL = 1e-2
EARLY_PERIOD_CUTOFF = 20
HEADLINES = {"y", "c", "i", "Pi", "rn", "r", "w", "c_r", "i_f", "cf_r"}
OBSERVABLES = {"GDP", "Cons", "Inv", "Lab", "Infl", "Wage", "FFR", "CB_Bonds_10Y", "CBL", "CB_Loans", "GZSpread"}
FINANCIAL = {"mu", "nu_k", "nu_b", "nu_n", "n", "nn", "rk", "rb", "kb", "bb", "kh", "bh", "q", "qb", "omeg", "rd", "rr", "lev", "mpk", "cap", "keff", "excess_return_k", "excess_return_b", "excessreturnkb", "b"}
NOMINAL_POLICY = {"Pi", "rn", "r", "eps_r", "eps_i", "rd", "rr"}
QE_CBL = {"eps_qe_b", "eps_qe_b_GDP", "eps_qe_k", "eps_qe_k_GDP", "qe_all", "cbl", "CBL", "CB_Loans", "CB_Bonds_10Y", "lamb_k"}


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


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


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


def setup_model() -> tuple[Any, np.ndarray, np.ndarray, np.ndarray]:
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)
    d286 = load_module(D286_RUNNER, "d335_d286")
    mod, _loaded, _names, _raw = d286.setup_active_lambda_nonlinear()
    z = np.load(D286_NPZ)
    pars = np.asarray(z["pars"], dtype=float)
    init = np.asarray(z["init"], dtype=float)
    resid = np.asarray(z["resid"], dtype=float)
    mod.set_par(pars[0], l_max=3, k_max=16)
    return mod, init, resid, pars


def simulate_pydsge(mod: Any, init: np.ndarray, resid: np.ndarray) -> tuple[np.ndarray, list[int], list[tuple[int, int]]]:
    states = [np.asarray(init[0], dtype=float).copy()]
    flags: list[int] = []
    lks: list[tuple[int, int]] = []
    for eps_t in np.asarray(resid[0], dtype=float):
        state, (l_val, k_val), flag = mod.t_func(states[-1], eps_t, return_k=True, linear=False)
        state = np.asarray(state, dtype=float)
        flags.append(int(flag) if isinstance(flag, (np.integer, int, bool, np.bool_)) else int(bool(flag)))
        lks.append((int(l_val), int(k_val)))
        states.append(state)
    return np.asarray(states[1:], dtype=float), flags, lks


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


def load_dynare(path: Path) -> tuple[list[str], np.ndarray]:
    data = sio.loadmat(path, squeeze_me=True, struct_as_record=False)
    m = data["M_"]
    oo = data["oo_"]
    names = mat_names(m.endo_names)
    piecewise = normalize_path_array(oo.occbin.simul.piecewise, len(names))
    return names, piecewise


def family_for(name: str) -> str:
    if name in OBSERVABLES:
        return "observable"
    if name in QE_CBL:
        return "qe_cbl"
    if name in FINANCIAL:
        return "financial_bank"
    if name in NOMINAL_POLICY:
        return "nominal_policy"
    if name.endswith("_f") or name in {"wf", "lf", "lf_h2m", "lf_r", "keff_f", "mpkf", "capf", "i_f", "qf", "rkf", "yf", "kf", "cf", "cf_h2m", "cf_r", "rrf"}:
        return "flex_auxiliary"
    return "household_real"


def threshold_crossings(absdiff: np.ndarray) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for name, tol in [("gt_1e_6", STRICT_TOL), ("gt_1e_5", MID_TOL), ("gt_1e_4", HIGH_TOL)]:
        idx = np.where(absdiff > tol)[0]
        out[f"first_{name}_period"] = int(idx[0] + 1) if idx.size else ""
        out[f"last_{name}_period"] = int(idx[-1] + 1) if idx.size else ""
        out[f"count_{name}"] = int(idx.size)
    return out


def slope_class(absdiff: np.ndarray) -> str:
    finite = absdiff[np.isfinite(absdiff)]
    if finite.size == 0:
        return "no_finite_residuals"
    if finite.size < 5:
        return "short_series"
    max_idx = int(np.argmax(finite))
    early_max = np.max(finite[: min(EARLY_PERIOD_CUTOFF, finite.size)])
    late_max = np.max(finite[max(0, finite.size - 10) :])
    if max_idx >= finite.size - 10 and late_max >= 5 * max(early_max, 1e-15):
        return "late_accumulation"
    large = np.where(finite > HIGH_TOL)[0]
    if large.size and large.size <= 3:
        return "sparse_spike"
    if finite[-1] > finite[0] and np.nanmean(np.diff(finite)) > 0:
        return "gradual_drift"
    return "diffuse_small"


def write_records(result: dict[str, Any]) -> None:
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    verdict = result.get("verdict", "UNKNOWN")
    if verdict == "D335_PREFIX_NUMERICAL_ALIGNMENT_ACCEPTED_STRICT_EXACTNESS_NONCLAIM":
        bottom = (
            "D335 localizes the D334 h101 residual as small numerical drift: it stays below "
            "1e-3, all common variables pass 1e-2, headline variables pass 1e-3, no residual "
            "exceeds 1e-4 before period 20, and the largest residuals are concentrated in "
            "derived financial/bank states. Prefix numerical alignment is acceptable for the "
            "committee report, while strict exactness remains a nonclaim."
        )
    elif verdict == "D335_PREFIX_SEMANTIC_MISMATCH_REMAINS":
        bottom = (
            "D335 finds that the h101 residual violates at least one numerical-alignment veto, "
            "so prefix consistency remains a semantic or state-alignment blocker."
        )
    else:
        bottom = f"D335 ended with `{verdict}`; see result JSON."
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D335 Phase Result: Prefix Strict Residual Localizer",
                "",
                f"Verdict: `{verdict}`",
                "",
                bottom,
                "",
                f"Residual series summary: `{rel(SERIES_TSV)}`.",
                f"Top residual events: `{rel(TOP_TSV)}`.",
                f"Threshold crossings: `{rel(CROSS_TSV)}`.",
                f"Family summary: `{rel(FAMILY_TSV)}`.",
                f"Gate classification: `{rel(GATE_TSV)}`.",
                "",
                "Nonclaims: no final BGS replication, no exact full-path OBC validation, no paper-error claim, no posterior/convergence claim, no structural QE/CBL effect-size validation, and no strict exactness claim.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout: D335\n\n" + bottom + "\n", encoding="utf-8")
    NODE_CARD.write_text("# D335 Node 001: Prefix Strict Residual Localizer\n\n" f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n", encoding="utf-8")


def main() -> int:
    started = time.time()
    for path in [RUN / "mplconfig", RUN / "numba_cache", NODE_DIR]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D335",
        "objective": "localize D334 prefix strict residual",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "platform": platform.platform(),
        "thresholds": {"strict": STRICT_TOL, "mid": MID_TOL, "high": HIGH_TOL, "report_max": REPORT_MAX_TOL, "loose": LOOSE_TOL},
        "nonclaims": [
            "no_final_bgs_replication",
            "no_exact_full_path_obc_validation",
            "no_paper_error_claim",
            "no_posterior_convergence_claim",
            "no_structural_effect_size_validation",
            "no_strict_exactness_claim",
        ],
    }
    try:
        required = [PLAN, D286_RUNNER, D286_NPZ, D333_LAG_H101, D334_RESULT]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result.update({"verdict": "D335_BLOCKED_MISSING_INPUTS", "missing_inputs": missing, "blocker": "missing required inputs"})
            return 1
        mod, init, resid, _pars = setup_model()
        pyd_path, flags, lks = simulate_pydsge(mod, init, resid)
        pyd_names = [str(x) for x in mod.vv]
        dyn_names, dyn_path = load_dynare(D333_LAG_H101)
        dyn_pos = {name: idx for idx, name in enumerate(dyn_names)}
        horizon = min(pyd_path.shape[0], dyn_path.shape[0])

        series_rows: list[dict[str, Any]] = []
        crossing_rows: list[dict[str, Any]] = []
        top_events: list[dict[str, Any]] = []
        family_accum: dict[str, list[float]] = {}
        for p_idx, name in enumerate(pyd_names):
            if name.endswith("_lag") or name not in dyn_pos:
                continue
            d_idx = dyn_pos[name]
            diff = np.asarray(pyd_path[:horizon, p_idx], dtype=float) - np.asarray(dyn_path[:horizon, d_idx], dtype=float)
            absdiff = np.abs(diff)
            finite = absdiff[np.isfinite(absdiff)]
            family = family_for(name)
            if finite.size:
                family_accum.setdefault(family, []).append(float(np.max(finite)))
            max_idx = int(np.nanargmax(absdiff)) if absdiff.size else -1
            crossings = threshold_crossings(absdiff)
            series_rows.append(
                {
                    "variable": name,
                    "family": family,
                    "pydsge_index_0based": p_idx,
                    "dynare_index_0based": d_idx,
                    "horizon": horizon,
                    "max_abs_diff": finite_float(np.nanmax(absdiff)),
                    "max_abs_diff_period": max_idx + 1 if max_idx >= 0 else "",
                    "rms_diff": finite_float(np.sqrt(np.nanmean(diff * diff))),
                    "mean_abs_diff": finite_float(np.nanmean(absdiff)),
                    "last_abs_diff": finite_float(absdiff[-1]),
                    "slope_class": slope_class(absdiff),
                    "headline": name in HEADLINES,
                    **crossings,
                }
            )
            crossing_rows.append(
                {
                    "variable": name,
                    "family": family,
                    "headline": name in HEADLINES,
                    **crossings,
                }
            )
            for idx in np.argsort(absdiff)[::-1][:5]:
                top_events.append(
                    {
                        "variable": name,
                        "family": family,
                        "headline": name in HEADLINES,
                        "period": int(idx + 1),
                        "abs_diff": finite_float(absdiff[idx]),
                        "signed_diff": finite_float(diff[idx]),
                        "pydsge_value": finite_float(pyd_path[idx, p_idx]),
                        "dynare_value": finite_float(dyn_path[idx, d_idx]),
                    }
                )
        series_rows.sort(key=lambda row: float(row["max_abs_diff"]) if str(row["max_abs_diff"]) not in {"", "nan", "inf", "-inf"} else -1.0, reverse=True)
        top_events.sort(key=lambda row: float(row["abs_diff"]) if str(row["abs_diff"]) not in {"", "nan", "inf", "-inf"} else -1.0, reverse=True)
        top_events = top_events[:100]
        family_rows = []
        for family, vals in sorted(family_accum.items()):
            arr = np.asarray(vals, dtype=float)
            family_rows.append(
                {
                    "family": family,
                    "variable_count": int(arr.size),
                    "max_variable_max_abs_diff": finite_float(np.max(arr)) if arr.size else "",
                    "median_variable_max_abs_diff": finite_float(np.median(arr)) if arr.size else "",
                    "count_gt_1e_6": int(np.sum(arr > STRICT_TOL)),
                    "count_gt_1e_5": int(np.sum(arr > MID_TOL)),
                    "count_gt_1e_4": int(np.sum(arr > HIGH_TOL)),
                    "count_gt_1e_3": int(np.sum(arr > REPORT_MAX_TOL)),
                }
            )
        write_tsv(SERIES_TSV, series_rows, ["variable", "family", "pydsge_index_0based", "dynare_index_0based", "horizon", "max_abs_diff", "max_abs_diff_period", "rms_diff", "mean_abs_diff", "last_abs_diff", "slope_class", "headline", "first_gt_1e_6_period", "last_gt_1e_6_period", "count_gt_1e_6", "first_gt_1e_5_period", "last_gt_1e_5_period", "count_gt_1e_5", "first_gt_1e_4_period", "last_gt_1e_4_period", "count_gt_1e_4"])
        write_tsv(TOP_TSV, top_events, ["variable", "family", "headline", "period", "abs_diff", "signed_diff", "pydsge_value", "dynare_value"])
        write_tsv(CROSS_TSV, crossing_rows, ["variable", "family", "headline", "first_gt_1e_6_period", "last_gt_1e_6_period", "count_gt_1e_6", "first_gt_1e_5_period", "last_gt_1e_5_period", "count_gt_1e_5", "first_gt_1e_4_period", "last_gt_1e_4_period", "count_gt_1e_4"])
        write_tsv(FAMILY_TSV, family_rows, ["family", "variable_count", "max_variable_max_abs_diff", "median_variable_max_abs_diff", "count_gt_1e_6", "count_gt_1e_5", "count_gt_1e_4", "count_gt_1e_3"])

        max_resid = float(series_rows[0]["max_abs_diff"]) if series_rows else math.inf
        all_loose = max_resid <= LOOSE_TOL
        report_max_ok = max_resid <= REPORT_MAX_TOL
        headline_max = max(float(row["max_abs_diff"]) for row in series_rows if row["headline"]) if any(row["headline"] for row in series_rows) else math.inf
        headline_ok = headline_max <= REPORT_MAX_TOL
        early_bad_rows = [
            row for row in series_rows
            if row["first_gt_1e_4_period"] != "" and int(row["first_gt_1e_4_period"]) <= EARLY_PERIOD_CUTOFF
        ]
        early_ok = not early_bad_rows
        top10 = series_rows[:10]
        top_families = {row["family"] for row in top10}
        top_financial_count = sum(1 for row in top10 if row["family"] == "financial_bank")
        top_observable_count = sum(1 for row in top10 if row["family"] == "observable")
        top_headline_count = sum(1 for row in top10 if row["headline"])
        top_concentrated = top_financial_count >= 8 and top_observable_count == 0 and top_headline_count == 0
        gate_rows = [
            {"check": "all_common_variables_pass_1e_2", "status": "PASS" if all_loose else "FAIL", "evidence": f"max_resid={max_resid}"},
            {"check": "max_residual_below_1e_3", "status": "PASS" if report_max_ok else "FAIL", "evidence": f"max_resid={max_resid}"},
            {"check": "headline_variables_below_1e_3", "status": "PASS" if headline_ok else "FAIL", "evidence": f"headline_max={headline_max}"},
            {"check": "no_early_gt_1e_4_before_or_at_period_20", "status": "PASS" if early_ok else "FAIL", "evidence": json.dumps(early_bad_rows[:10], default=json_default)},
            {"check": "top_residuals_financial_bank_concentrated", "status": "PASS" if top_concentrated else "FAIL", "evidence": json.dumps({"top_financial_count": top_financial_count, "top_observable_count": top_observable_count, "top_headline_count": top_headline_count, "top10": [{k: row[k] for k in ['variable','family','headline','max_abs_diff','max_abs_diff_period']} for row in top10]}, default=json_default)},
            {"check": "strict_exactness_claim", "status": "FAIL", "evidence": "strict 1e-6 exactness remains a nonclaim"},
        ]
        write_tsv(GATE_TSV, gate_rows, ["check", "status", "evidence"])
        accepted = all(row["status"] == "PASS" for row in gate_rows if row["check"] != "strict_exactness_claim")
        verdict = "D335_PREFIX_NUMERICAL_ALIGNMENT_ACCEPTED_STRICT_EXACTNESS_NONCLAIM" if accepted else "D335_PREFIX_SEMANTIC_MISMATCH_REMAINS"
        blocker = "" if accepted else "D335 residual violates at least one numerical-alignment veto"
        result.update(
            {
                "verdict": verdict,
                "blocker": blocker,
                "horizon": horizon,
                "d333_lag_h101_mat": rel(D333_LAG_H101),
                "d333_lag_h101_sha256": sha256(D333_LAG_H101),
                "max_residual": finite_float(max_resid),
                "headline_max_residual": finite_float(headline_max),
                "top_residual_variable": series_rows[0]["variable"] if series_rows else "",
                "top_residual_family": series_rows[0]["family"] if series_rows else "",
                "early_bad_count": len(early_bad_rows),
                "top_families": sorted(top_families),
                "series_tsv": rel(SERIES_TSV),
                "top_tsv": rel(TOP_TSV),
                "cross_tsv": rel(CROSS_TSV),
                "family_tsv": rel(FAMILY_TSV),
                "gate_tsv": rel(GATE_TSV),
                "run_seconds": round(time.time() - started, 3),
            }
        )
        return 0
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D335_RUNTIME_EXCEPTION"
        result["blocker"] = f"{type(exc).__name__}:{exc}"
        result["run_seconds"] = round(time.time() - started, 3)
        raise
    finally:
        result.setdefault("run_seconds", round(time.time() - started, 3))
        MANIFEST_JSON.write_text(json.dumps({"phase": "D335", "git_commit": result.get("git_commit"), "plan": rel(PLAN), "python_executable": sys.executable, "python_prefix": sys.prefix, "platform": platform.platform()}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_records(result)


if __name__ == "__main__":
    raise SystemExit(main())
