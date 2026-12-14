#!/usr/bin/env python3
"""D286 fresh active-lambda extraction plus official-mask exactness gate."""

from __future__ import annotations

import argparse
import csv
import importlib.util
import json
import math
import os
import platform
import re
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import h5py
import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
OUTPUT = RUN / "output"
NODE_DIR = PKG / "node_cards"
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D153 = BASE / "bgs_d153_b16_official_mask_obc_flag_localization_2026_06_29"
D281 = BASE / "bgs_d281_active_lambda_posterior_mechanics_preflight_2026_07_01"
D282 = BASE / "bgs_d282_active_lambda_two_replicate_posterior_diagnostic_2026_07_01"
D284 = BASE / "bgs_d284_active_lambda_selected_surface_obc_reopening_2026_07_01"
D285 = BASE / "bgs_d285_active_lambda_multipoint_pydsge_dynare_bridge_2026_07_01"

D153_RUNNER = D153 / "run/d153_b16_official_mask_obc_flag_localization.py"
D281_RUNNER = D281 / "run/d281_active_lambda_posterior_mechanics_preflight.py"
D282_OUTPUT = D282 / "run/output"
D282_RESULT = D282 / "run/d282_active_lambda_two_replicate_posterior_result.json"
D284_RESULT = D284 / "run/d284_active_lambda_selected_surface_obc_reopening_result.json"
D285_RESULT = D285 / "run/d285_active_lambda_multipoint_bridge_result.json"

PLAN = ROOT / "docs/plans/bgs_d286_active_lambda_fresh_extraction_obc_gate_plan_2026_07_01.md"
RESULT_JSON = RUN / "d286_active_lambda_fresh_extraction_obc_gate_result.json"
MANIFEST_JSON = RUN / "d286_run_manifest.json"
EXTRACTION_TSV = RUN / "d286_fresh_extraction_summary.tsv"
EXCEEDANCE_TSV = RUN / "d286_fresh_extraction_exceedances.tsv"
SUMMARY_TSV = RUN / "d286_fresh_extraction_obc_summary.tsv"
EVENT_TSV = RUN / "d286_fresh_extraction_obc_events.tsv"
PATH_DELTA_TSV = RUN / "d286_fresh_extraction_source_vs_stronger_path_delta.tsv"
PHASE_RESULT = PKG / "d286_phase_result.md"
GAP_LEDGER = PKG / "d286_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d286.md"
NODE_CARD = NODE_DIR / "d286_node_001_fresh_active_lambda_obc.md"

BOUND_SIGMA = 6.0
NPAS_ARGS = {"maxfev": 400, "frtol": 1e-4, "popsize": 8}
HORIZONS = [
    ("source_default_l3_k16", 3, 16),
    ("stronger_l6_k64", 6, 64),
]
PLOT_VARIABLES = ["y", "c", "i", "excess_return_b", "Pi", "excessreturnkb"]
MATERIAL_PATH_DELTA_THRESHOLD = 0.10


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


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
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), check=False, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    return proc.stdout.strip() or "UNKNOWN"


def setup_active_lambda_nonlinear() -> tuple[Any, Any, list[str], np.ndarray]:
    d281 = load_module(D281_RUNNER, "d286_d281")
    d281.prepare_local_inputs()
    mod, loaded, names, raw_mode, _d139a = d281.setup_active_lambda_model()
    obs_cov = mod.filter.R.copy()
    mod.prep_estim(N=120, seed=0, verbose=False, linear=False)
    mod.filter.R = obs_cov
    return mod, loaded, names, np.asarray(raw_mode, dtype=float)


def selected_points(names: list[str], raw_mode: np.ndarray, max_points: int) -> list[dict[str, Any]]:
    points: list[dict[str, Any]] = [{"label": "active_lambda_mode", "source": "D279_D281_mode", "point": raw_mode.copy(), "source_log_prob": ""}]
    for hdf_path in sorted(D282_OUTPUT.glob("d282_active_lambda_replicate_seed*_96w192s_2p.h5")):
        with h5py.File(hdf_path, "r") as handle:
            chain = np.asarray(handle["mcmc/chain"])
            log_prob = np.asarray(handle["mcmc/log_prob"])
        finite = np.isfinite(log_prob)
        if not finite.any():
            continue
        flat = int(np.nanargmax(np.where(finite, log_prob, -np.inf).reshape(-1)))
        step, walker = np.unravel_index(flat, log_prob.shape)
        seed_match = re.search(r"seed(\d+)", hdf_path.name)
        seed = seed_match.group(1) if seed_match else hdf_path.stem
        points.append(
            {
                "label": f"d282_seed{seed}_best_log_prob",
                "source": rel(hdf_path),
                "point": chain[step, walker, :].astype(float),
                "source_log_prob": float(log_prob[step, walker]),
                "step": int(step),
                "walker": int(walker),
            }
        )
        if len(points) >= max_points:
            break
    return points[:max_points]


def sigma_map(mod: Any, raw: np.ndarray, names: list[str], shock_names: list[str]) -> dict[str, float]:
    by_name = {name: float(raw[idx]) for idx, name in enumerate(names)}
    q_std = np.sqrt(np.diag(np.asarray(mod.filter.Q, dtype=float)))
    out: dict[str, float] = {}
    for idx, shock in enumerate(shock_names):
        param_name = f"sig_{shock[2:]}" if shock.startswith("e_") else ""
        p_sigma = by_name.get(param_name, math.nan)
        q_sigma = float(q_std[idx]) if idx < len(q_std) else math.nan
        out[shock] = q_sigma if math.isfinite(q_sigma) and q_sigma > 0 else p_sigma
    return out


def exceedance_rows(resid: np.ndarray, shock_names: list[str], sigmas: dict[str, float], label: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    arr = np.asarray(resid, dtype=float)
    for sample in range(arr.shape[0]):
        for time_idx in range(arr.shape[1]):
            for shock_idx, shock in enumerate(shock_names):
                value = float(arr[sample, time_idx, shock_idx])
                sigma = sigmas.get(shock, math.nan)
                units = value / sigma if math.isfinite(sigma) and sigma > 0 else math.nan
                if math.isfinite(units) and abs(units) > BOUND_SIGMA:
                    rows.append(
                        {
                            "point_label": label,
                            "sample": sample,
                            "time_index": time_idx,
                            "shock_index": shock_idx,
                            "shock": shock,
                            "value": value,
                            "used_sigma": finite_float(sigma),
                            "filter_sigma_units": finite_float(units),
                        }
                    )
    return sorted(rows, key=lambda row: abs(float(row["filter_sigma_units"])), reverse=True)


def baseline_simulate(mod: Any, init: np.ndarray, resid: np.ndarray, par: np.ndarray) -> tuple[bool, int, str]:
    mod.set_par(np.asarray(par, dtype=float), l_max=3, k_max=16)
    states = [np.asarray(init[0], dtype=float).copy()]
    flag_sum = 0
    with np.errstate(all="ignore"):
        for eps_t in np.asarray(resid[0], dtype=float):
            state, _lk, flag = mod.t_func(states[-1], eps_t, return_k=True, linear=False)
            state = np.asarray(state, dtype=float)
            flag_int = int(flag) if isinstance(flag, (np.integer, int, bool, np.bool_)) else int(bool(flag))
            flag_sum += flag_int
            states.append(state)
            if not np.isfinite(state).all():
                return False, flag_sum, "nonfinite"
    sim = np.asarray(states, dtype=float)
    return bool(np.isfinite(sim).all()), int(flag_sum), "completed"


def tolerance_bucket(score: float | str) -> str:
    try:
        value = float(score)
    except Exception:
        return "not_numeric"
    if not math.isfinite(value):
        return "nonfinite"
    if value == 0:
        return "exact_zero"
    if value <= 1e-6:
        return "numerical_le_1e-6"
    if value <= 1e-2:
        return "small_le_1e-2"
    if value <= 0.10:
        return "moderate_le_0p10"
    if value <= 0.25:
        return "large_le_0p25"
    return "material_gt_0p25"


def best_candidate_details(d153: Any, bmat: np.ndarray, bterm: np.ndarray, x_bar: float, q: np.ndarray) -> dict[str, Any]:
    _families, l_max, k_max = bterm.shape
    exact_count = 0
    best_score = math.inf
    best_l = -1
    best_k = -1
    best_margins: dict[int, float] = {}
    for l_val in range(l_max):
        for k_val in range(1, k_max):
            margins = {family: float(d153.constraint_margin(bmat, bterm, x_bar, family, l_val, k_val, q)) for family in d153.CONSTRAINT_FAMILIES}
            violations = [
                max(0.0, -margins[0]) if l_val else 0.0,
                max(0.0, -margins[1]) if l_val > 1 else 0.0,
                max(0.0, -margins[4]),
                max(0.0, margins[2]),
                max(0.0, margins[3]) if k_val > 1 else 0.0,
            ]
            score = float(max(violations))
            if score < best_score:
                best_score = score
                best_l = int(l_val)
                best_k = int(k_val)
                best_margins = margins
            if d153.candidate_is_exact_solution(bmat, bterm, x_bar, l_val, k_val, q):
                exact_count += 1
    dominant_family = ""
    dominant_name = ""
    dominant_value: float | str = ""
    if best_margins:
        checks: list[tuple[int, str, float]] = []
        if best_l:
            checks.append((0, "entry condition for a positive binding spell", max(0.0, -best_margins[0])))
        if best_l > 1:
            checks.append((1, "continued binding entry condition", max(0.0, -best_margins[1])))
        checks.append((4, "binding condition at the candidate spell", max(0.0, -best_margins[4])))
        checks.append((2, "relaxation condition after the binding spell", max(0.0, best_margins[2])))
        if best_k > 1:
            checks.append((3, "exit condition for a multi-period recovery spell", max(0.0, best_margins[3])))
        dominant_family, dominant_name, dominant_value_raw = max(checks, key=lambda item: item[2])
        dominant_value = finite_float(dominant_value_raw)
    return {
        "exact_candidate_count": int(exact_count),
        "best_pair": f"{best_l},{best_k}",
        "best_l": best_l,
        "best_k": best_k,
        "best_violation_score": finite_float(best_score),
        "tolerance_bucket": tolerance_bucket(best_score),
        "dominant_violation_family": dominant_family,
        "dominant_violation_name": dominant_name,
        "dominant_violation_value": dominant_value,
    }


def run_path(d153: Any, mod: Any, init: np.ndarray, resid: np.ndarray, par: np.ndarray, point_label: str, mask_name: str, horizon_label: str, l_max: int, k_max: int) -> tuple[dict[str, Any], list[dict[str, Any]], np.ndarray | None]:
    started = time.perf_counter()
    mod.set_par(np.asarray(par, dtype=float), l_max=l_max, k_max=k_max)
    _omg, _lam, x_bar = mod.sys
    _pmat, _qmat, _pterm, _qterm, bmat, bterm = mod.precalc_mat
    data_index = getattr(mod, "data").index
    states = [np.asarray(init[0], dtype=float).copy()]
    events: list[dict[str, Any]] = []
    flag_values: list[int] = []
    all_finite = True
    with np.errstate(all="ignore"):
        for time_idx, eps_t in enumerate(np.asarray(resid[0], dtype=float)):
            pre_state = states[-1]
            next_state, (l_val, k_val), flag = mod.t_func(pre_state, eps_t, return_k=True, linear=False)
            next_state = np.asarray(next_state, dtype=float)
            flag_int = int(flag) if isinstance(flag, (np.integer, int, bool, np.bool_)) else int(bool(flag))
            flag_values.append(flag_int)
            if not np.isfinite(next_state).all():
                all_finite = False
            if flag_int:
                q = np.hstack((pre_state[-(mod.dimq - mod.dimeps) :], eps_t))
                details = best_candidate_details(d153, bmat, bterm, float(x_bar), q)
                date = str(data_index[time_idx + 1]) if time_idx + 1 < len(data_index) else f"t+{time_idx + 1}"
                events.append(
                    {
                        "point_label": point_label,
                        "mask": mask_name,
                        "horizon": horizon_label,
                        "time_index": int(time_idx + 1),
                        "date": date,
                        "flag_code": flag_int,
                        "returned_l": int(l_val),
                        "returned_k": int(k_val),
                        "x_bar": finite_float(x_bar),
                        "path_finite_after_step": bool(np.isfinite(next_state).all()),
                        **details,
                    }
                )
            states.append(next_state)
    sim = np.asarray(states, dtype=float).reshape(1, len(states), -1)
    scores = [float(event["best_violation_score"]) for event in events if str(event.get("best_violation_score", "")) not in {"", "nan", "inf", "-inf"}]
    summary = {
        "point_label": point_label,
        "mask": mask_name,
        "horizon": horizon_label,
        "l_max_arg": l_max,
        "k_max_arg": k_max,
        "path_all_finite": bool(all_finite and np.isfinite(sim).all()),
        "flag_event_count": int(sum(1 for value in flag_values if value)),
        "zero_exact_candidate_flag_count": int(sum(1 for event in events if int(event.get("exact_candidate_count", 0)) == 0)),
        "min_best_violation_score": finite_float(min(scores)) if scores else "",
        "max_best_violation_score": finite_float(max(scores)) if scores else "",
        "runtime_seconds": round(time.perf_counter() - started, 6),
    }
    return summary, events, sim


def path_delta_rows(mod: Any, point_label: str, mask_name: str, source_sim: np.ndarray | None, strong_sim: np.ndarray | None) -> list[dict[str, Any]]:
    if source_sim is None or strong_sim is None or source_sim.shape != strong_sim.shape:
        return [{"point_label": point_label, "mask": mask_name, "variable": "ALL", "available": False, "max_abs_delta": "", "reason": "missing_or_shape_mismatch"}]
    all_delta = np.asarray(strong_sim) - np.asarray(source_sim)
    rows = []
    for variable in ["ALL_STATES", *PLOT_VARIABLES]:
        try:
            delta = all_delta if variable == "ALL_STATES" else all_delta[..., mod.vix(variable)]
            abs_delta = np.abs(delta[np.isfinite(delta)])
            rows.append({"point_label": point_label, "mask": mask_name, "variable": variable, "available": True, "max_abs_delta": finite_float(np.max(abs_delta)) if abs_delta.size else "", "reason": ""})
        except Exception as exc:  # noqa: BLE001
            rows.append({"point_label": point_label, "mask": mask_name, "variable": variable, "available": False, "max_abs_delta": "", "reason": f"{type(exc).__name__}:{exc}"})
    return rows


def write_records(result: dict[str, Any]) -> None:
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    verdict = result.get("verdict", "UNKNOWN")
    reopened = verdict == "D286_ACTIVE_LAMBDA_FRESH_EXTRACTION_EXACT_OBC_REOPENED"
    bottom = (
        "Fresh active-lambda extraction clears the bounded official-mask exactness diagnostic and nominates a larger effect-size validation gate."
        if reopened
        else "Fresh active-lambda extraction does not clear the official-mask exact-OBC gate; structural QE/CBL effect-size validation remains blocked."
    )
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D286 Phase Result: Active-Lambda Fresh Extraction OBC Gate",
                "",
                f"Verdict: `{verdict}`",
                "",
                bottom,
                "",
                f"Extraction summary: `{rel(EXTRACTION_TSV)}`.",
                f"Exactness summary: `{rel(SUMMARY_TSV)}`.",
                f"Event ledger: `{rel(EVENT_TSV)}`.",
                f"Path deltas: `{rel(PATH_DELTA_TSV)}`.",
                "",
                "Nonclaims: no final BGS truth, no publication-grade convergence, no paper-error claim, and no full posterior effect-size validation.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D286 Gap Ledger Update",
                "",
                "| gap | D286 status | next action |",
                "| --- | --- | --- |",
                f"| fresh active-lambda exact OBC | `{verdict}` | {'larger effect-size validation gate' if reopened else 'keep exact-OBC/accepted-approximation blocker'} |",
                f"| extraction points passed | `{result.get('extraction_pass_count')}` of `{result.get('point_count')}` | inspect extraction table if not all passed |",
                f"| official zero-exact events at strongest horizon | `{result.get('official_zero_exact_events_at_strongest')}` | see event ledger |",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout: D286\n\n" + bottom + "\n", encoding="utf-8")
    NODE_CARD.write_text(
        "# D286 Node 001: Fresh Active-Lambda Extraction OBC\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-points", type=int, default=3)
    args = parser.parse_args()
    started = time.time()
    for path in [OUTPUT, NODE_DIR]:
        path.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    for key in ["MPLCONFIGDIR", "NUMBA_CACHE_DIR"]:
        Path(os.environ[key]).mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D286",
        "objective": "fresh active-lambda extraction plus official-mask exactness",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "runtime": vars(args),
        "non_claims": ["no_final_bgs_truth", "no_publication_grade_convergence", "no_paper_error_claim", "no_full_posterior_effect_size_validation"],
    }
    try:
        required = [PLAN, D153_RUNNER, D281_RUNNER, D282_RESULT, D284_RESULT, D285_RESULT]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result["verdict"] = "D286_ACTIVE_LAMBDA_FRESH_EXTRACTION_RUNTIME_BLOCKED"
            result["missing_inputs"] = missing
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            write_records(result)
            return 1
        d153 = load_module(D153_RUNNER, "d286_d153")
        mod, loaded, names, raw_mode = setup_active_lambda_nonlinear()
        shock_names = [str(x) for x in getattr(mod, "shocks", [])]
        masks = d153.official_masks(mod, shock_names)
        points = selected_points(names, raw_mode, max(1, args.max_points))
        extraction_rows: list[dict[str, Any]] = []
        exceedance_all: list[dict[str, Any]] = []
        summary_rows: list[dict[str, Any]] = []
        event_rows: list[dict[str, Any]] = []
        delta_rows: list[dict[str, Any]] = []
        official_flagged = 0
        official_zero_exact = 0
        max_plot_delta: float | None = None

        for point in points:
            label = re.sub(r"[^A-Za-z0-9_]", "_", str(point["label"]))
            raw = np.asarray(point["point"], dtype=float)
            extract_started = time.perf_counter()
            try:
                epsd = mod.extract(raw.reshape(1, -1), nsamples=1, bound_sigma=BOUND_SIGMA, seed=28601, nattemps=1, accept_failure=False, verbose=False, debug=True, **NPAS_ARGS)
                extract_seconds = time.perf_counter() - extract_started
                pars = np.asarray(epsd["pars"], dtype=float)
                init = np.asarray(epsd["init"], dtype=float)
                resid = np.asarray(epsd["resid"], dtype=float)
                flags = np.asarray(epsd.get("flags", []))
                base_finite, base_flag_sum, base_reason = baseline_simulate(mod, init, resid, pars[0])
                sigmas = sigma_map(mod, raw, names, shock_names)
                exc = exceedance_rows(resid, shock_names, sigmas, label)
                exceedance_all.extend(exc)
                np.savez_compressed(OUTPUT / f"d286_{label}_fresh_active_lambda_epsd.npz", pars=pars, init=init, resid=resid, flags=flags, raw=raw)
                row = {
                    "point_label": label,
                    "point_source": point.get("source", ""),
                    "source_log_prob": point.get("source_log_prob", ""),
                    "lambda_cbl": float(raw[names.index("lamb_cbl")]),
                    "status": "OK",
                    "npas_args": json.dumps(NPAS_ARGS, sort_keys=True),
                    "extract_seconds": round(extract_seconds, 6),
                    "extract_flag_sum": int(flags.sum()) if flags.size else 0,
                    "resid_all_finite": bool(np.isfinite(resid).all()),
                    "exceedance_count_gt6": len(exc),
                    "top_exceedance_shock": exc[0]["shock"] if exc else "",
                    "top_exceedance_units": exc[0]["filter_sigma_units"] if exc else "",
                    "baseline_all_finite": base_finite,
                    "baseline_flag_sum": base_flag_sum,
                    "baseline_reason": base_reason,
                    "epsd_npz": rel(OUTPUT / f"d286_{label}_fresh_active_lambda_epsd.npz"),
                }
            except Exception as exc:  # noqa: BLE001
                row = {
                    "point_label": label,
                    "point_source": point.get("source", ""),
                    "source_log_prob": point.get("source_log_prob", ""),
                    "lambda_cbl": float(raw[names.index("lamb_cbl")]),
                    "status": f"ERROR:{type(exc).__name__}:{exc}",
                    "npas_args": json.dumps(NPAS_ARGS, sort_keys=True),
                    "extract_seconds": finite_float(time.perf_counter() - extract_started),
                    "extract_flag_sum": "",
                    "resid_all_finite": "",
                    "exceedance_count_gt6": "",
                    "top_exceedance_shock": "",
                    "top_exceedance_units": "",
                    "baseline_all_finite": "",
                    "baseline_flag_sum": "",
                    "baseline_reason": "",
                    "epsd_npz": "",
                }
                extraction_rows.append(row)
                write_tsv(EXTRACTION_TSV, extraction_rows, list(row.keys()))
                continue
            extraction_rows.append(row)
            write_tsv(EXTRACTION_TSV, extraction_rows, list(row.keys()))
            if exceedance_all:
                write_tsv(EXCEEDANCE_TSV, exceedance_all, ["point_label", "sample", "time_index", "shock_index", "shock", "value", "used_sigma", "filter_sigma_units"])
            if not (row["status"] == "OK" and row["extract_flag_sum"] == 0 and row["resid_all_finite"] and row["baseline_all_finite"] and row["baseline_flag_sum"] == 0):
                continue
            for mask_spec in masks:
                mask_name = str(mask_spec["name"])
                masked_resid = d153.apply_mask(resid, mask_spec["mask"])
                sims = {}
                for hlabel, lmax, kmax in HORIZONS:
                    summary, events, sim = run_path(d153, mod, init, masked_resid, pars[0], label, mask_name, hlabel, lmax, kmax)
                    summary_rows.append(summary)
                    event_rows.extend(events)
                    sims[hlabel] = sim
                    write_tsv(SUMMARY_TSV, summary_rows, ["point_label", "mask", "horizon", "l_max_arg", "k_max_arg", "path_all_finite", "flag_event_count", "zero_exact_candidate_flag_count", "min_best_violation_score", "max_best_violation_score", "runtime_seconds"])
                    write_tsv(EVENT_TSV, event_rows, ["point_label", "mask", "horizon", "time_index", "date", "flag_code", "returned_l", "returned_k", "x_bar", "path_finite_after_step", "exact_candidate_count", "best_pair", "best_l", "best_k", "best_violation_score", "tolerance_bucket", "dominant_violation_family", "dominant_violation_name", "dominant_violation_value"])
                delta_rows.extend(path_delta_rows(mod, label, mask_name, sims.get(HORIZONS[0][0]), sims.get(HORIZONS[-1][0])))
                write_tsv(PATH_DELTA_TSV, delta_rows, ["point_label", "mask", "variable", "available", "max_abs_delta", "reason"])
                strong = [r for r in summary_rows if r["point_label"] == label and r["mask"] == mask_name and r["horizon"] == HORIZONS[-1][0]][-1]
                if mask_name != "baseline":
                    if int(strong.get("flag_event_count") or 0) > 0:
                        official_flagged += 1
                    official_zero_exact += int(strong.get("zero_exact_candidate_flag_count") or 0)
        for row in delta_rows:
            if row.get("variable") in PLOT_VARIABLES:
                try:
                    value = float(row.get("max_abs_delta", "nan"))
                except Exception:
                    continue
                if math.isfinite(value):
                    max_plot_delta = value if max_plot_delta is None else max(max_plot_delta, value)
        extraction_pass = [
            row for row in extraction_rows
            if row.get("status") == "OK" and row.get("extract_flag_sum") == 0 and row.get("resid_all_finite") is True and row.get("baseline_all_finite") is True and row.get("baseline_flag_sum") == 0
        ]
        reopened = bool(extraction_pass) and official_flagged == 0 and official_zero_exact == 0 and max_plot_delta is not None and max_plot_delta <= MATERIAL_PATH_DELTA_THRESHOLD
        result.update(
            {
                "point_count": len(points),
                "extraction_pass_count": len(extraction_pass),
                "summary_rows": len(summary_rows),
                "event_rows": len(event_rows),
                "official_masked_rows_flagged_at_strongest": official_flagged,
                "official_zero_exact_events_at_strongest": official_zero_exact,
                "max_source_vs_stronger_plot_variable_delta": finite_float(max_plot_delta) if max_plot_delta is not None else "",
                "extraction_tsv": rel(EXTRACTION_TSV),
                "summary_tsv": rel(SUMMARY_TSV),
                "event_tsv": rel(EVENT_TSV),
                "path_delta_tsv": rel(PATH_DELTA_TSV),
                "run_seconds": round(time.time() - started, 3),
            }
        )
        result["verdict"] = "D286_ACTIVE_LAMBDA_FRESH_EXTRACTION_EXACT_OBC_REOPENED" if reopened else "D286_ACTIVE_LAMBDA_FRESH_EXTRACTION_OBC_STILL_BLOCKED"
        MANIFEST_JSON.write_text(json.dumps({"phase": "D286", "git_commit": result["git_commit"], "plan": rel(PLAN), "points": [{k: v for k, v in p.items() if k != "point"} for p in points], "loaded_shape": list(getattr(loaded, "shape", [])), "npas_args": NPAS_ARGS}, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_records(result)
        return 0
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D286_ACTIVE_LAMBDA_FRESH_EXTRACTION_RUNTIME_BLOCKED"
        result["exception"] = f"{type(exc).__name__}:{exc}"
        result["run_seconds"] = round(time.time() - started, 3)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_records(result)
        raise


if __name__ == "__main__":
    raise SystemExit(main())
