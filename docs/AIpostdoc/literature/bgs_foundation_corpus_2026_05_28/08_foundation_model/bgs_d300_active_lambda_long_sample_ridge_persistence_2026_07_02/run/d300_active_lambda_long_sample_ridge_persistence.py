#!/usr/bin/env python3
"""D300 active-lambda long-sample ridge persistence diagnostic."""

from __future__ import annotations

import argparse
import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
import shutil
import subprocess
import sys
import time
import traceback
from collections import Counter
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
NODE_DIR = PKG / "node_cards"

D296_SCRIPT = BASE / "bgs_d296_active_lambda_same_surface_synthetic_validation_2026_07_02/run/d296_active_lambda_same_surface_synthetic_validation.py"
D297_SCRIPT = BASE / "bgs_d297_active_lambda_synthetic_recovery_profile_localizer_2026_07_02/run/d297_active_lambda_synthetic_recovery_profile_localizer.py"
D299_RESULT = BASE / "bgs_d299_active_lambda_profile_geometry_classifier_2026_07_02/run/d299_active_lambda_profile_geometry_classifier_result.json"
D298_YAML = BASE / "bgs_d298_active_lambda_recovery_reference_distribution_2026_07_02/local_inputs/bgs_rnk_exo_l68a_d298_active_lambda_copy.yaml"
D298_DATA = BASE / "bgs_d298_active_lambda_recovery_reference_distribution_2026_07_02/local_inputs/BGS_est_data_d298_active_lambda.csv"
D298_MODE = BASE / "bgs_d298_active_lambda_recovery_reference_distribution_2026_07_02/local_inputs/d298_active_lambda_true_mode.mat"
D298_MOD = BASE / "bgs_d298_active_lambda_recovery_reference_distribution_2026_07_02/local_inputs/d298_active_lambda_runtime_source.mod"
D298_PACKAGE = BASE / "bgs_d298_active_lambda_recovery_reference_distribution_2026_07_02/local_inputs/+d279_paper_shadow_active_lambda_runtime"

PLAN = ROOT / "docs/plans/bgs_d300_active_lambda_long_sample_ridge_persistence_plan_2026_07_02.md"
RESULT_JSON = RUN / "d300_active_lambda_long_sample_ridge_persistence_result.json"
MANIFEST_JSON = RUN / "d300_run_manifest.json"
PATH_TSV = RUN / "d300_long_path_summary.tsv"
COMPONENT_TSV = RUN / "d300_one_dimensional_components.tsv"
TWOD_TSV = RUN / "d300_two_dimensional_profile_grid.tsv"
WINNER_TSV = RUN / "d300_two_dimensional_winners.tsv"
CLASS_TSV = RUN / "d300_long_sample_ridge_classification.tsv"

LOCAL_YAML = LOCAL / "bgs_rnk_exo_l68a_d300_active_lambda_copy.yaml"
LOCAL_DATA = LOCAL / "BGS_est_data_d300_active_lambda.csv"
LOCAL_MODE = LOCAL / "d300_active_lambda_true_mode.mat"
LOCAL_MOD = LOCAL / "d300_active_lambda_runtime_source.mod"

PHASE_RESULT = PKG / "d300_phase_result.md"
GAP_LEDGER = PKG / "d300_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d300.md"
NODE_CARD = NODE_DIR / "d300_node_001_active_lambda_long_sample_ridge_persistence.md"

EXPECTED_NDIM = 46
SCALE = 0.15
LONG_NOBS = 372
BASE_NOBS = 186
DEFAULT_SEEDS = [30001, 30002, 30003, 30004, 30005, 30006]
THETA_FRACS = [0.0, 0.03, 0.05, 0.075, 0.10, 0.125, 0.15, 0.175, 0.20]
SIGMA_FRACS = [0.0, -0.03, -0.05, -0.075, -0.10, -0.15, -0.20, -0.25, -0.30]
MATERIAL_TOL = 0.50
RIDGE_INCREMENT_TOL = 0.50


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
    if isinstance(obj, Path):
        return rel(obj)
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
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), check=False, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    return proc.stdout.strip() or "UNKNOWN"


def configure_d296():
    d296 = load_module(D296_SCRIPT, "d300_d296")
    d296.RUN = RUN
    d296.LOCAL = LOCAL
    d296.LOGS = LOGS
    d296.NODE_DIR = NODE_DIR
    d296.D285_YAML = D298_YAML
    d296.D285_DATA = D298_DATA
    d296.D285_MODE = D298_MODE
    d296.D285_MOD = D298_MOD
    d296.D285_PACKAGE = D298_PACKAGE
    d296.LOCAL_YAML = LOCAL_YAML
    d296.LOCAL_DATA = LOCAL_DATA
    d296.LOCAL_MODE = LOCAL_MODE
    d296.LOCAL_MOD = LOCAL_MOD
    return d296


def configure_d297():
    d297 = load_module(D297_SCRIPT, "d300_d297")
    d297.RUN = RUN
    d297.LOCAL = LOCAL
    d297.LOGS = LOGS
    d297.NODE_DIR = NODE_DIR
    d297.SYNTH_YAML = LOCAL_YAML
    d297.SYNTH_MODE = LOCAL_MODE
    d297.LOCAL_MOD = LOCAL_MOD
    return d297


def copy_inputs(d296: Any) -> None:
    LOCAL.mkdir(parents=True, exist_ok=True)
    d296.copy_inputs()


def phase_text(result: dict[str, Any]) -> str:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    return (
        "# D300 Active-Lambda Long-Sample Ridge Persistence Phase Result\n\n"
        "Date: 2026-07-02\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "D300 is a bounded long-sample geometry diagnostic. It is not publication-grade known-truth recovery, posterior convergence, exact OBC validation, structural QE/CBL effect-size validation, final full-BGS validation, or paper-error evidence.\n"
    )


def write_markdown(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    PHASE_RESULT.write_text(phase_text(result), encoding="utf-8")
    GAP_LEDGER.write_text(
        "# D300 Gap Ledger Update\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Long-path count: `{result.get('accepted_path_count', 'UNKNOWN')}`.\n\n"
        f"Next frontier: `{result.get('next_frontier', 'UNKNOWN')}`.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout D300\n\n" f"Verdict: `{verdict}`.\n\n{explanation}\n", encoding="utf-8")
    NODE_CARD.write_text(
        "# D300 Node 001: Active-Lambda Long-Sample Ridge Persistence\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def long_path_csv(d296: Any, mod: Any, raw_mode: np.ndarray, shock_sigma: np.ndarray, observables: list[str], seed: int, label: str) -> dict[str, Any]:
    path = d296.simulate_path(mod, raw_mode, shock_sigma, LONG_NOBS, label, seed, SCALE)
    status = "ACCEPT_FINITE_NONZERO" if path["simulate_all_finite"] and not path["simulate_flags_any"] and path["nonzero"] else "REJECT_NONFINITE_OR_FLAGGED"
    csv_path = LOCAL / f"{label}_synthetic_long.csv"
    if status == "ACCEPT_FINITE_NONZERO":
        d296.write_synthetic_csv(csv_path, path["obs"], observables, LONG_NOBS)
        csv_hash = sha256(csv_path)
    else:
        csv_hash = ""
    return {
        "label": label,
        "seed": seed,
        "scale": SCALE,
        "nobs": LONG_NOBS,
        "status": status,
        "simulate_all_finite": path["simulate_all_finite"],
        "simulate_flags_any": path["simulate_flags_any"],
        "nonzero": path["nonzero"],
        "max_abs_resid": path["max_abs_resid"],
        "max_abs_obs": path["max_abs_obs"],
        "synthetic_csv": rel(csv_path) if status == "ACCEPT_FINITE_NONZERO" else "",
        "synthetic_csv_sha256": csv_hash,
    }


def setup_model_for_long_csv(d297: Any, csv_path: Path) -> tuple[Any, list[str], np.ndarray, Any]:
    d248 = d297.load_module(d297.D248_SCRIPT, f"d300_d248_{csv_path.stem}")
    d248.SYNTH_YAML = LOCAL_YAML
    d248.SYNTH_MODE = LOCAL_MODE
    d248.D246_DATA = csv_path
    d248.RUN = RUN
    d248.LOCAL = LOCAL
    d248.LOGS = LOGS
    mod, _loaded, names, raw_mode, d139a = d248.setup_d246_model()
    raw = pd.read_csv(csv_path)
    data = raw.drop(columns=["date"])
    periods = pd.PeriodIndex(raw["date"].astype(str), freq="Q")
    data.index = periods.to_timestamp(how="start")
    data = data.iloc[1:].copy()
    loaded = mod.load_data(data, start=str(data.index[0].date()), end=str(data.index[-1].date()))
    if int(getattr(loaded, "shape", [0])[0]) != LONG_NOBS:
        raise RuntimeError(f"unexpected loaded rows for {csv_path}: {getattr(loaded, 'shape', None)}")
    mod.prep_estim(N=350, seed=0, verbose=False, linear=True)
    d296 = load_module(D296_SCRIPT, f"d300_d296_R_{csv_path.stem}")
    d296.set_fixed_R_from_dynare(mod, LOCAL_MOD.read_text(encoding="utf-8"), names_for_source=rel(LOCAL_MOD))
    return mod, list(names), np.asarray(raw_mode, dtype=float), d139a


def evaluate(mod: Any, raw: np.ndarray) -> dict[str, Any]:
    try:
        lprior = float(mod.lprior(raw))
        llike = float(mod.llike(raw, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
        lprob = float(mod.lprob(raw, linear=True, verbose=False, lprob_seed="set"))
        return {"lprior": lprior, "llike": llike, "lprob": lprob, "finite": bool(np.isfinite([lprior, llike, lprob]).all()), "error": ""}
    except Exception as exc:  # noqa: BLE001
        return {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "finite": False, "error": f"{type(exc).__name__}: {exc}"}


def combo_vec(d297: Any, raw_base: np.ndarray, names: list[str], theta_frac: float, sig_i_frac: float, sig_r_frac: float) -> np.ndarray:
    out = raw_base.copy()
    for param, frac in [("theta", theta_frac), ("sig_i", sig_i_frac), ("sig_r", sig_r_frac)]:
        idx = names.index(param)
        out[idx] = float(raw_base[idx]) * (1.0 + frac)
        d297.support_adjust(out, names, idx)
    return out


def classify_csv(d297: Any, csv_path: Path, label: str, seed: int) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    mod, names, raw_full, d139a = setup_model_for_long_csv(d297, csv_path)
    if len(names) != EXPECTED_NDIM or len(raw_full) != EXPECTED_NDIM:
        raise RuntimeError(f"unexpected active parameter count for {label}: names={len(names)} raw={len(raw_full)}")
    shock_sigmas = sorted(set(d139a.SHOCK_NAME_MAP.values()))
    raw_scale = d297.scale_consistent_truth(raw_full, names, SCALE, shock_sigmas)
    ev_scale = evaluate(mod, raw_scale)
    if not ev_scale["finite"]:
        raise RuntimeError(f"nonfinite scale-consistent truth for {label}: {ev_scale.get('error', '')}")

    component_rows: list[dict[str, Any]] = []
    comp_best: dict[str, dict[str, Any]] = {}
    for param, fracs in [("theta", THETA_FRACS), ("sig_i", SIGMA_FRACS), ("sig_r", SIGMA_FRACS)]:
        finite: list[dict[str, Any]] = []
        for frac in fracs:
            raw = raw_scale.copy()
            idx = names.index(param)
            raw[idx] = float(raw_scale[idx]) * (1.0 + frac)
            d297.support_adjust(raw, names, idx)
            ev = evaluate(mod, raw)
            row = {
                "label": label,
                "seed": seed,
                "param": param,
                "frac": frac,
                "value": raw[idx],
                "lprior_gap_vs_scale_truth": ev["lprior"] - ev_scale["lprior"],
                "llike_gap_vs_scale_truth": ev["llike"] - ev_scale["llike"],
                "lprob_gap_vs_scale_truth": ev["lprob"] - ev_scale["lprob"],
                "lprob_gap_vs_scale_truth_per_obs": (ev["lprob"] - ev_scale["lprob"]) / LONG_NOBS,
                "finite": ev["finite"],
                "error": ev.get("error", ""),
            }
            component_rows.append(row)
            if row["finite"]:
                finite.append(row)
        if not finite:
            raise RuntimeError(f"all one-dimensional rows nonfinite for {label}/{param}")
        comp_best[param] = max(finite, key=lambda row: float(row["lprob_gap_vs_scale_truth"]))

    grid_rows: list[dict[str, Any]] = []
    finite_grid: list[dict[str, Any]] = []
    for theta_frac in THETA_FRACS:
        for sig_i_frac in SIGMA_FRACS:
            for sig_r_frac in SIGMA_FRACS:
                raw = combo_vec(d297, raw_scale, names, theta_frac, sig_i_frac, sig_r_frac)
                ev = evaluate(mod, raw)
                row = {
                    "label": label,
                    "seed": seed,
                    "theta_frac": theta_frac,
                    "sig_i_frac": sig_i_frac,
                    "sig_r_frac": sig_r_frac,
                    "lprior_gap_vs_scale_truth": ev["lprior"] - ev_scale["lprior"],
                    "llike_gap_vs_scale_truth": ev["llike"] - ev_scale["llike"],
                    "lprob_gap_vs_scale_truth": ev["lprob"] - ev_scale["lprob"],
                    "lprob_gap_vs_scale_truth_per_obs": (ev["lprob"] - ev_scale["lprob"]) / LONG_NOBS,
                    "finite": ev["finite"],
                    "error": ev.get("error", ""),
                }
                grid_rows.append(row)
                if row["finite"]:
                    finite_grid.append(row)
    if not finite_grid:
        raise RuntimeError(f"all two-dimensional rows nonfinite for {label}")
    best_grid = max(finite_grid, key=lambda row: float(row["lprob_gap_vs_scale_truth"]))
    best_1d_param, best_1d = max(comp_best.items(), key=lambda kv: float(kv[1]["lprob_gap_vs_scale_truth"]))
    increment = float(best_grid["lprob_gap_vs_scale_truth"]) - float(best_1d["lprob_gap_vs_scale_truth"])
    theta_active = abs(float(best_grid["theta_frac"])) > 1e-12
    sigma_active = abs(float(best_grid["sig_i_frac"])) > 1e-12 or abs(float(best_grid["sig_r_frac"])) > 1e-12
    if increment > RIDGE_INCREMENT_TOL and theta_active and sigma_active:
        geometry = "combined_theta_sigma_ridge"
    elif best_1d_param == "theta" and float(best_1d["frac"]) not in {min(THETA_FRACS), max(THETA_FRACS)}:
        geometry = "interior_theta_dominant"
    elif best_1d_param in {"sig_i", "sig_r"} and float(best_1d["frac"]) == min(SIGMA_FRACS):
        geometry = "lower_sigma_boundary_dominant"
    else:
        geometry = f"{best_1d_param}_dominant"
    winner = {
        "label": label,
        "seed": seed,
        "nobs": LONG_NOBS,
        "best_1d_param": best_1d_param,
        "best_1d_frac": best_1d["frac"],
        "best_1d_gain": best_1d["lprob_gap_vs_scale_truth"],
        "best_1d_gain_per_obs": float(best_1d["lprob_gap_vs_scale_truth"]) / LONG_NOBS,
        "best_2d_theta_frac": best_grid["theta_frac"],
        "best_2d_sig_i_frac": best_grid["sig_i_frac"],
        "best_2d_sig_r_frac": best_grid["sig_r_frac"],
        "best_2d_lprob_gap": best_grid["lprob_gap_vs_scale_truth"],
        "best_2d_gain_per_obs": float(best_grid["lprob_gap_vs_scale_truth"]) / LONG_NOBS,
        "best_2d_gain_increment_over_1d": increment,
        "best_2d_increment_per_obs": increment / LONG_NOBS,
        "best_2d_boundary": float(best_grid["theta_frac"]) in {min(THETA_FRACS), max(THETA_FRACS)} or float(best_grid["sig_i_frac"]) in {min(SIGMA_FRACS), max(SIGMA_FRACS)} or float(best_grid["sig_r_frac"]) in {min(SIGMA_FRACS), max(SIGMA_FRACS)},
        "geometry_class": geometry,
    }
    try:
        if hasattr(mod, "pool"):
            mod.pool.close()
    except Exception:
        pass
    return component_rows, grid_rows, winner


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-paths", type=int, default=4)
    args = parser.parse_args()

    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    os.environ.setdefault("XDG_CACHE_HOME", str(RUN / "xdg_cache"))
    for key in ["MPLCONFIGDIR", "NUMBA_CACHE_DIR", "XDG_CACHE_HOME"]:
        Path(os.environ[key]).mkdir(parents=True, exist_ok=True)
    for path in [RUN, LOCAL, LOGS, NODE_DIR]:
        path.mkdir(parents=True, exist_ok=True)

    result: dict[str, Any] = {
        "phase": "D300",
        "objective": "active-lambda long-sample ridge persistence after D299",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "long_nobs": LONG_NOBS,
        "baseline_nobs": BASE_NOBS,
        "shock_scale": SCALE,
        "runtime": vars(args),
        "nonclaims": [
            "no_publication_grade_known_truth_recovery",
            "no_posterior_convergence",
            "no_exact_obc_validation",
            "no_structural_qe_cbl_effect_size_validation",
            "no_final_full_bgs_validation",
            "no_paper_error_claim",
        ],
    }
    try:
        required = [PLAN, D296_SCRIPT, D297_SCRIPT, D299_RESULT, D298_YAML, D298_DATA, D298_MODE, D298_MOD, D298_PACKAGE]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            raise RuntimeError(f"missing required inputs: {missing}")
        d299 = json.loads(D299_RESULT.read_text(encoding="utf-8"))
        if d299.get("verdict") != "D299_ACTIVE_LAMBDA_PROFILE_GEOMETRY_CLASSIFIED":
            raise RuntimeError(f"D299 precondition failed: {d299.get('verdict')}")
        d299_mean_gain_per_obs = float(d299.get("max_2d_gain", math.nan)) / BASE_NOBS
        d299_mean_increment_per_obs = float(d299.get("mean_increment_over_1d", math.nan)) / BASE_NOBS

        d296 = configure_d296()
        d297 = configure_d297()
        copy_inputs(d296)
        mod_text = LOCAL_MOD.read_text(encoding="utf-8")
        generator_mod, loaded, names, raw_mode, d139a = d296.setup_active_lambda_model()
        if len(names) != EXPECTED_NDIM or len(raw_mode) != EXPECTED_NDIM:
            raise RuntimeError(f"active-lambda setup failed: names={len(names)} raw={len(raw_mode)}")
        observables = list(generator_mod.observables)
        shock_sigma, _mapping_rows = d296.sigma_mapping(generator_mod, raw_mode, names, d139a)

        path_rows: list[dict[str, Any]] = []
        accepted: list[dict[str, Any]] = []
        for seed in DEFAULT_SEEDS:
            if len(accepted) >= args.max_paths:
                break
            label = f"d300l{len(accepted) + 1}"
            row = long_path_csv(d296, generator_mod, raw_mode, shock_sigma, observables, seed, label)
            path_rows.append(row)
            if row["status"] == "ACCEPT_FINITE_NONZERO":
                accepted.append({"label": label, "seed": seed, "csv": ROOT / row["synthetic_csv"]})
        if len(accepted) < 3:
            raise RuntimeError(f"fewer than 3 accepted long paths: {len(accepted)}")

        component_rows: list[dict[str, Any]] = []
        grid_rows: list[dict[str, Any]] = []
        winner_rows: list[dict[str, Any]] = []
        for item in accepted:
            comps, grid, winner = classify_csv(d297, item["csv"], item["label"], item["seed"])
            component_rows.extend(comps)
            grid_rows.extend(grid)
            winner_rows.append(winner)

        geometry_counts = Counter(row["geometry_class"] for row in winner_rows)
        combined_count = geometry_counts.get("combined_theta_sigma_ridge", 0)
        max_gain = max(float(row["best_2d_lprob_gap"]) for row in winner_rows)
        mean_gain = float(np.mean([float(row["best_2d_lprob_gap"]) for row in winner_rows]))
        mean_gain_per_obs = float(np.mean([float(row["best_2d_gain_per_obs"]) for row in winner_rows]))
        mean_increment = float(np.mean([float(row["best_2d_gain_increment_over_1d"]) for row in winner_rows]))
        mean_increment_per_obs = float(np.mean([float(row["best_2d_increment_per_obs"]) for row in winner_rows]))
        ridge_fraction = combined_count / len(winner_rows)
        persistence_ratio_gain = mean_gain_per_obs / d299_mean_gain_per_obs if d299_mean_gain_per_obs > 0 else math.nan
        persistence_ratio_increment = mean_increment_per_obs / d299_mean_increment_per_obs if d299_mean_increment_per_obs > 0 else math.nan
        class_row = {
            "accepted_path_count": len(winner_rows),
            "combined_theta_sigma_ridge_count": combined_count,
            "combined_theta_sigma_ridge_fraction": ridge_fraction,
            "mean_2d_gain": mean_gain,
            "mean_2d_gain_per_obs": mean_gain_per_obs,
            "max_2d_gain": max_gain,
            "mean_increment_over_1d": mean_increment,
            "mean_increment_over_1d_per_obs": mean_increment_per_obs,
            "d299_max_gain_per_obs_comparator": d299_mean_gain_per_obs,
            "d299_mean_increment_per_obs_comparator": d299_mean_increment_per_obs,
            "persistence_ratio_gain": persistence_ratio_gain,
            "persistence_ratio_increment": persistence_ratio_increment,
        }

        if ridge_fraction >= 0.5 and persistence_ratio_gain >= 0.5:
            verdict = "D300_ACTIVE_LAMBDA_LONG_SAMPLE_RIDGE_PERSISTS"
            explanation = (
                f"On {len(winner_rows)} accepted 372-observation active-lambda paths, combined theta-shock-variance ridge appears in {combined_count} paths "
                f"(fraction {ridge_fraction:.3f}). Mean two-dimensional gain per observation is {mean_gain_per_obs:.6g}, "
                f"ratio {persistence_ratio_gain:.3f} relative to the D299 186-observation comparator."
            )
            next_frontier = "treat ridge as persistent under longer generated samples; run posterior/identification validation or revise active-lambda surface"
            exit_code = 0
        elif ridge_fraction < 0.5 or persistence_ratio_gain < 0.5:
            verdict = "D300_ACTIVE_LAMBDA_LONG_SAMPLE_RIDGE_SHRINKS"
            explanation = (
                f"On {len(winner_rows)} accepted 372-observation active-lambda paths, ridge evidence shrinks: combined count {combined_count}, "
                f"gain-per-observation ratio {persistence_ratio_gain:.3f}."
            )
            next_frontier = "design longer-sample recovery criterion before model revision"
            exit_code = 0
        else:
            verdict = "D300_ACTIVE_LAMBDA_LONG_SAMPLE_RIDGE_BLOCKED"
            explanation = "D300 reached an unclassified long-sample ridge state."
            next_frontier = "inspect D300 classifier rows"
            exit_code = 1

        write_tsv(PATH_TSV, path_rows, ["label", "seed", "scale", "nobs", "status", "simulate_all_finite", "simulate_flags_any", "nonzero", "max_abs_resid", "max_abs_obs", "synthetic_csv", "synthetic_csv_sha256"])
        write_tsv(COMPONENT_TSV, component_rows, ["label", "seed", "param", "frac", "value", "lprior_gap_vs_scale_truth", "llike_gap_vs_scale_truth", "lprob_gap_vs_scale_truth", "lprob_gap_vs_scale_truth_per_obs", "finite", "error"])
        write_tsv(TWOD_TSV, grid_rows, ["label", "seed", "theta_frac", "sig_i_frac", "sig_r_frac", "lprior_gap_vs_scale_truth", "llike_gap_vs_scale_truth", "lprob_gap_vs_scale_truth", "lprob_gap_vs_scale_truth_per_obs", "finite", "error"])
        write_tsv(WINNER_TSV, winner_rows, ["label", "seed", "nobs", "best_1d_param", "best_1d_frac", "best_1d_gain", "best_1d_gain_per_obs", "best_2d_theta_frac", "best_2d_sig_i_frac", "best_2d_sig_r_frac", "best_2d_lprob_gap", "best_2d_gain_per_obs", "best_2d_gain_increment_over_1d", "best_2d_increment_per_obs", "best_2d_boundary", "geometry_class"])
        write_tsv(CLASS_TSV, [class_row], list(class_row.keys()))

        result.update(
            {
                "verdict": verdict,
                "verdict_explanation": explanation,
                "accepted_path_count": len(winner_rows),
                "combined_theta_sigma_ridge_count": combined_count,
                "combined_theta_sigma_ridge_fraction": ridge_fraction,
                "mean_2d_gain": mean_gain,
                "mean_2d_gain_per_obs": mean_gain_per_obs,
                "max_2d_gain": max_gain,
                "mean_increment_over_1d": mean_increment,
                "mean_increment_over_1d_per_obs": mean_increment_per_obs,
                "persistence_ratio_gain": persistence_ratio_gain,
                "persistence_ratio_increment": persistence_ratio_increment,
                "artifacts": {
                    "manifest": rel(MANIFEST_JSON),
                    "long_paths": rel(PATH_TSV),
                    "one_dimensional_components": rel(COMPONENT_TSV),
                    "two_dimensional_profile_grid": rel(TWOD_TSV),
                    "two_dimensional_winners": rel(WINNER_TSV),
                    "classification": rel(CLASS_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "senior_pi_readout": rel(SENIOR_READOUT),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d299_result_sha256": sha256(D299_RESULT),
                    "local_yaml_sha256": sha256(LOCAL_YAML),
                    "local_mode_sha256": sha256(LOCAL_MODE),
                    "local_mod_sha256": sha256(LOCAL_MOD),
                },
                "next_frontier": next_frontier,
            }
        )
        MANIFEST_JSON.write_text(
            json.dumps(
                {
                    "phase": "D300",
                    "git_commit": result["git_commit"],
                    "plan": rel(PLAN),
                    "d299_result": rel(D299_RESULT),
                    "long_nobs": LONG_NOBS,
                    "baseline_nobs": BASE_NOBS,
                    "shock_scale": SCALE,
                    "nonclaims": result["nonclaims"],
                },
                indent=2,
                sort_keys=True,
                default=json_default,
            )
            + "\n",
            encoding="utf-8",
        )
        return exit_code
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D300_ACTIVE_LAMBDA_LONG_SAMPLE_RIDGE_BLOCKED",
                "error_type": type(exc).__name__,
                "error": str(exc),
                "traceback_tail": traceback.format_exc().splitlines()[-80:],
                "verdict_explanation": "D300 blocked before completing active-lambda long-sample ridge persistence.",
                "next_frontier": "repair D300 setup/runtime before interpreting long-sample ridge persistence",
            }
        )
        return 1
    finally:
        result["elapsed_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_markdown(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
