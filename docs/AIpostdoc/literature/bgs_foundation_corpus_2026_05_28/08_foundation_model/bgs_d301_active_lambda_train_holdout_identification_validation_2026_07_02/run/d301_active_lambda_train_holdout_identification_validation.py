#!/usr/bin/env python3
"""D301 active-lambda train/holdout identification validation."""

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
D300 = BASE / "bgs_d300_active_lambda_long_sample_ridge_persistence_2026_07_02"
D300_RESULT = D300 / "run/d300_active_lambda_long_sample_ridge_persistence_result.json"
D300_PATHS = D300 / "run/d300_long_path_summary.tsv"
D300_WINNERS = D300 / "run/d300_two_dimensional_winners.tsv"
D300_YAML = D300 / "local_inputs/bgs_rnk_exo_l68a_d300_active_lambda_copy.yaml"
D300_MODE = D300 / "local_inputs/d300_active_lambda_true_mode.mat"
D300_MOD = D300 / "local_inputs/d300_active_lambda_runtime_source.mod"

PLAN = ROOT / "docs/plans/bgs_d301_active_lambda_train_holdout_identification_validation_plan_2026_07_02.md"
RESULT_JSON = RUN / "d301_active_lambda_train_holdout_identification_validation_result.json"
MANIFEST_JSON = RUN / "d301_run_manifest.json"
SPLIT_TSV = RUN / "d301_split_manifest.tsv"
CANDIDATE_TSV = RUN / "d301_candidate_evaluations.tsv"
GRID_TSV = RUN / "d301_train_grid.tsv"
TRANSFER_TSV = RUN / "d301_holdout_transfer.tsv"
CLASS_TSV = RUN / "d301_holdout_classification.tsv"

LOCAL_YAML = LOCAL / "bgs_rnk_exo_l68a_d301_active_lambda_copy.yaml"
LOCAL_MODE = LOCAL / "d301_active_lambda_true_mode.mat"
LOCAL_MOD = LOCAL / "d301_active_lambda_runtime_source.mod"

PHASE_RESULT = PKG / "d301_phase_result.md"
GAP_LEDGER = PKG / "d301_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d301.md"
NODE_CARD = NODE_DIR / "d301_node_001_active_lambda_train_holdout_identification_validation.md"

EXPECTED_NDIM = 46
SCALE = 0.15
SPLIT_NOBS = 186
LONG_NOBS = 372
MATERIAL_TOL = 0.50
THETA_FRACS = [0.0, 0.03, 0.05, 0.075, 0.10, 0.125, 0.15, 0.175, 0.20]
SIGMA_FRACS = [0.0, -0.03, -0.05, -0.075, -0.10, -0.15, -0.20, -0.25, -0.30]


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


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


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


def configure_d297():
    d297 = load_module(D297_SCRIPT, "d301_d297")
    d297.RUN = RUN
    d297.LOCAL = LOCAL
    d297.LOGS = LOGS
    d297.NODE_DIR = NODE_DIR
    d297.SYNTH_YAML = LOCAL_YAML
    d297.SYNTH_MODE = LOCAL_MODE
    d297.LOCAL_MOD = LOCAL_MOD
    return d297


def copy_inputs() -> None:
    LOCAL.mkdir(parents=True, exist_ok=True)
    shutil.copy2(D300_YAML, LOCAL_YAML)
    shutil.copy2(D300_MODE, LOCAL_MODE)
    shutil.copy2(D300_MOD, LOCAL_MOD)


def phase_text(result: dict[str, Any]) -> str:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    return (
        "# D301 Active-Lambda Train/Holdout Identification Validation Phase Result\n\n"
        "Date: 2026-07-02\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "D301 is a bounded train/holdout identification diagnostic on the active-lambda restricted surface. "
        "It is not publication-grade posterior convergence, final known-DGP recovery, exact OBC validation, "
        "structural QE/CBL effect-size validation, final full-BGS validation, or paper-error evidence.\n"
    )


def write_markdown(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    PHASE_RESULT.write_text(phase_text(result), encoding="utf-8")
    GAP_LEDGER.write_text(
        "# D301 Gap Ledger Update\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Holdout pass count: `{result.get('holdout_pass_count', 'UNKNOWN')}`.\n\n"
        f"Mean holdout likelihood gain per observation: `{result.get('mean_holdout_llike_gain_per_obs', 'UNKNOWN')}`.\n\n"
        f"Next frontier: `{result.get('next_frontier', 'UNKNOWN')}`.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout D301\n\n" f"Verdict: `{verdict}`.\n\n{explanation}\n", encoding="utf-8")
    NODE_CARD.write_text(
        "# D301 Node 001: Active-Lambda Train/Holdout Identification Validation\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def split_long_csv(source_csv: Path, label: str) -> tuple[dict[str, Any], Path, Path]:
    raw = pd.read_csv(source_csv)
    expected_rows = LONG_NOBS + 1
    if len(raw) != expected_rows:
        raise RuntimeError(f"{source_csv} has {len(raw)} rows; expected {expected_rows}")
    train = raw.iloc[: SPLIT_NOBS + 1].copy()
    holdout = raw.iloc[SPLIT_NOBS : LONG_NOBS + 1].copy()
    if len(train) != SPLIT_NOBS + 1 or len(holdout) != SPLIT_NOBS + 1:
        raise RuntimeError(f"bad split lengths for {source_csv}: train={len(train)} holdout={len(holdout)}")
    train_path = LOCAL / f"{label}_train186.csv"
    holdout_path = LOCAL / f"{label}_holdout186.csv"
    train.to_csv(train_path, index=False)
    holdout.to_csv(holdout_path, index=False)
    row = {
        "label": label,
        "source_csv": rel(source_csv),
        "source_sha256": sha256(source_csv),
        "train_csv": rel(train_path),
        "train_sha256": sha256(train_path),
        "holdout_csv": rel(holdout_path),
        "holdout_sha256": sha256(holdout_path),
        "source_rows": len(raw),
        "train_rows": len(train),
        "holdout_rows": len(holdout),
        "train_start": str(train["date"].iloc[0]),
        "train_end": str(train["date"].iloc[-1]),
        "holdout_start": str(holdout["date"].iloc[0]),
        "holdout_end": str(holdout["date"].iloc[-1]),
    }
    return row, train_path, holdout_path


def setup_model_for_split(d297: Any, csv_path: Path, module_label: str) -> tuple[Any, list[str], np.ndarray, Any]:
    d248 = d297.load_module(d297.D248_SCRIPT, f"d301_d248_{module_label}_{csv_path.stem}")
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
    if int(getattr(loaded, "shape", [0])[0]) != SPLIT_NOBS:
        raise RuntimeError(f"unexpected loaded rows for {csv_path}: {getattr(loaded, 'shape', None)}")
    mod.prep_estim(N=350, seed=0, verbose=False, linear=True)
    d296 = load_module(D296_SCRIPT, f"d301_d296_R_{module_label}_{csv_path.stem}")
    d296.set_fixed_R_from_dynare(mod, LOCAL_MOD.read_text(encoding="utf-8"), names_for_source=rel(LOCAL_MOD))
    return mod, list(names), np.asarray(raw_mode, dtype=float), d139a


def close_pool(mod: Any) -> None:
    try:
        if hasattr(mod, "pool"):
            mod.pool.close()
    except Exception:
        pass


def evaluate(mod: Any, raw: np.ndarray) -> dict[str, Any]:
    try:
        lprior = float(mod.lprior(raw))
        llike = float(mod.llike(raw, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
        lprob = float(mod.lprob(raw, linear=True, verbose=False, lprob_seed="set"))
        return {
            "lprior": lprior,
            "llike": llike,
            "lprob": lprob,
            "finite": bool(np.isfinite([lprior, llike, lprob]).all()),
            "error": "",
        }
    except Exception as exc:  # noqa: BLE001
        return {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "finite": False, "error": f"{type(exc).__name__}: {exc}"}


def support_combo(d297: Any, raw_base: np.ndarray, names: list[str], theta_frac: float, sig_i_frac: float, sig_r_frac: float) -> np.ndarray:
    out = raw_base.copy()
    for param, frac in [("theta", theta_frac), ("sig_i", sig_i_frac), ("sig_r", sig_r_frac)]:
        idx = names.index(param)
        out[idx] = float(raw_base[idx]) * (1.0 + frac)
        d297.support_adjust(out, names, idx)
    return out


def d300_winner_by_label() -> dict[str, dict[str, float]]:
    out: dict[str, dict[str, float]] = {}
    for row in read_tsv(D300_WINNERS):
        out[row["label"]] = {
            "theta_frac": float(row["best_2d_theta_frac"]),
            "sig_i_frac": float(row["best_2d_sig_i_frac"]),
            "sig_r_frac": float(row["best_2d_sig_r_frac"]),
        }
    return out


def candidate_row(label: str, split: str, point: str, ev: dict[str, Any], ev_scale: dict[str, Any], fracs: dict[str, float] | None = None) -> dict[str, Any]:
    fracs = fracs or {}
    return {
        "label": label,
        "split": split,
        "point": point,
        "theta_frac": fracs.get("theta_frac", 0.0),
        "sig_i_frac": fracs.get("sig_i_frac", 0.0),
        "sig_r_frac": fracs.get("sig_r_frac", 0.0),
        "lprior": ev["lprior"],
        "llike": ev["llike"],
        "lprob": ev["lprob"],
        "finite": ev["finite"],
        "lprior_gap_vs_scale_truth": ev["lprior"] - ev_scale["lprior"],
        "llike_gap_vs_scale_truth": ev["llike"] - ev_scale["llike"],
        "lprob_gap_vs_scale_truth": ev["lprob"] - ev_scale["lprob"],
        "llike_gap_vs_scale_truth_per_obs": (ev["llike"] - ev_scale["llike"]) / SPLIT_NOBS,
        "lprob_gap_vs_scale_truth_per_obs": (ev["lprob"] - ev_scale["lprob"]) / SPLIT_NOBS,
        "error": ev.get("error", ""),
    }


def classify_path(d297: Any, label: str, train_path: Path, holdout_path: Path, d300_fracs: dict[str, float]) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    train_mod, train_names, train_raw_full, train_d139a = setup_model_for_split(d297, train_path, f"{label}_train")
    hold_mod, hold_names, hold_raw_full, hold_d139a = setup_model_for_split(d297, holdout_path, f"{label}_holdout")
    if train_names != hold_names:
        raise RuntimeError(f"name mismatch for {label}")
    if len(train_names) != EXPECTED_NDIM or len(train_raw_full) != EXPECTED_NDIM:
        raise RuntimeError(f"unexpected active parameter count for {label}: names={len(train_names)} raw={len(train_raw_full)}")
    shock_sigmas = sorted(set(train_d139a.SHOCK_NAME_MAP.values()))
    holdout_shock_sigmas = sorted(set(hold_d139a.SHOCK_NAME_MAP.values()))
    if shock_sigmas != holdout_shock_sigmas:
        raise RuntimeError(f"shock sigma mismatch for {label}")

    raw_scale = d297.scale_consistent_truth(train_raw_full, train_names, SCALE, shock_sigmas)
    train_scale_ev = evaluate(train_mod, raw_scale)
    hold_scale_ev = evaluate(hold_mod, raw_scale)
    if not train_scale_ev["finite"] or not hold_scale_ev["finite"]:
        raise RuntimeError(f"nonfinite scale-consistent truth for {label}: train={train_scale_ev.get('error', '')} holdout={hold_scale_ev.get('error', '')}")

    candidate_rows: list[dict[str, Any]] = [
        candidate_row(label, "train", "scale_consistent_truth", train_scale_ev, train_scale_ev),
        candidate_row(label, "holdout", "scale_consistent_truth", hold_scale_ev, hold_scale_ev),
    ]

    d300_raw = support_combo(d297, raw_scale, train_names, d300_fracs["theta_frac"], d300_fracs["sig_i_frac"], d300_fracs["sig_r_frac"])
    d300_train_ev = evaluate(train_mod, d300_raw)
    d300_hold_ev = evaluate(hold_mod, d300_raw)
    candidate_rows.append(candidate_row(label, "train", "d300_full_sample_winner", d300_train_ev, train_scale_ev, d300_fracs))
    candidate_rows.append(candidate_row(label, "holdout", "d300_full_sample_winner", d300_hold_ev, hold_scale_ev, d300_fracs))

    grid_rows: list[dict[str, Any]] = []
    finite_grid: list[dict[str, Any]] = []
    for theta_frac in THETA_FRACS:
        for sig_i_frac in SIGMA_FRACS:
            for sig_r_frac in SIGMA_FRACS:
                raw = support_combo(d297, raw_scale, train_names, theta_frac, sig_i_frac, sig_r_frac)
                ev = evaluate(train_mod, raw)
                row = {
                    "label": label,
                    "theta_frac": theta_frac,
                    "sig_i_frac": sig_i_frac,
                    "sig_r_frac": sig_r_frac,
                    "lprior": ev["lprior"],
                    "llike": ev["llike"],
                    "lprob": ev["lprob"],
                    "finite": ev["finite"],
                    "train_lprior_gap_vs_scale_truth": ev["lprior"] - train_scale_ev["lprior"],
                    "train_llike_gap_vs_scale_truth": ev["llike"] - train_scale_ev["llike"],
                    "train_lprob_gap_vs_scale_truth": ev["lprob"] - train_scale_ev["lprob"],
                    "train_llike_gap_vs_scale_truth_per_obs": (ev["llike"] - train_scale_ev["llike"]) / SPLIT_NOBS,
                    "error": ev.get("error", ""),
                }
                grid_rows.append(row)
                if row["finite"]:
                    finite_grid.append(row)
    if not finite_grid:
        raise RuntimeError(f"all first-half grid rows nonfinite for {label}")
    best_train = max(finite_grid, key=lambda row: float(row["llike"]))
    train_fracs = {
        "theta_frac": float(best_train["theta_frac"]),
        "sig_i_frac": float(best_train["sig_i_frac"]),
        "sig_r_frac": float(best_train["sig_r_frac"]),
    }
    train_winner_raw = support_combo(d297, raw_scale, train_names, train_fracs["theta_frac"], train_fracs["sig_i_frac"], train_fracs["sig_r_frac"])
    train_winner_ev_train = evaluate(train_mod, train_winner_raw)
    train_winner_ev_hold = evaluate(hold_mod, train_winner_raw)
    candidate_rows.append(candidate_row(label, "train", "first_half_llike_winner", train_winner_ev_train, train_scale_ev, train_fracs))
    candidate_rows.append(candidate_row(label, "holdout", "first_half_llike_winner", train_winner_ev_hold, hold_scale_ev, train_fracs))

    transfer = {
        "label": label,
        "first_half_winner_theta_frac": train_fracs["theta_frac"],
        "first_half_winner_sig_i_frac": train_fracs["sig_i_frac"],
        "first_half_winner_sig_r_frac": train_fracs["sig_r_frac"],
        "first_half_winner_boundary": train_fracs["theta_frac"] in {min(THETA_FRACS), max(THETA_FRACS)} or train_fracs["sig_i_frac"] in {min(SIGMA_FRACS), max(SIGMA_FRACS)} or train_fracs["sig_r_frac"] in {min(SIGMA_FRACS), max(SIGMA_FRACS)},
        "train_llike_gain": train_winner_ev_train["llike"] - train_scale_ev["llike"],
        "train_lprob_gain": train_winner_ev_train["lprob"] - train_scale_ev["lprob"],
        "holdout_llike_gain": train_winner_ev_hold["llike"] - hold_scale_ev["llike"],
        "holdout_lprior_gain": train_winner_ev_hold["lprior"] - hold_scale_ev["lprior"],
        "holdout_lprob_gain": train_winner_ev_hold["lprob"] - hold_scale_ev["lprob"],
        "holdout_llike_gain_per_obs": (train_winner_ev_hold["llike"] - hold_scale_ev["llike"]) / SPLIT_NOBS,
        "holdout_lprob_gain_per_obs": (train_winner_ev_hold["lprob"] - hold_scale_ev["lprob"]) / SPLIT_NOBS,
        "holdout_material_pass": (train_winner_ev_hold["llike"] - hold_scale_ev["llike"]) > MATERIAL_TOL,
        "d300_theta_frac": d300_fracs["theta_frac"],
        "d300_sig_i_frac": d300_fracs["sig_i_frac"],
        "d300_sig_r_frac": d300_fracs["sig_r_frac"],
        "d300_train_llike_gain": d300_train_ev["llike"] - train_scale_ev["llike"],
        "d300_holdout_llike_gain": d300_hold_ev["llike"] - hold_scale_ev["llike"],
        "d300_holdout_llike_gain_per_obs": (d300_hold_ev["llike"] - hold_scale_ev["llike"]) / SPLIT_NOBS,
        "d300_holdout_material_pass": (d300_hold_ev["llike"] - hold_scale_ev["llike"]) > MATERIAL_TOL,
    }
    close_pool(train_mod)
    close_pool(hold_mod)
    return candidate_rows, grid_rows, transfer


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
        "phase": "D301",
        "objective": "active-lambda train/holdout identification validation after D300",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "split_nobs": SPLIT_NOBS,
        "long_nobs": LONG_NOBS,
        "shock_scale": SCALE,
        "runtime": vars(args),
        "nonclaims": [
            "no_publication_grade_posterior_convergence",
            "no_final_known_dgp_recovery_certificate",
            "no_exact_obc_validation",
            "no_structural_qe_cbl_effect_size_validation",
            "no_final_full_bgs_surface_authority",
            "no_paper_error_claim",
        ],
    }
    try:
        required = [PLAN, D296_SCRIPT, D297_SCRIPT, D300_RESULT, D300_PATHS, D300_WINNERS, D300_YAML, D300_MODE, D300_MOD]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            raise RuntimeError(f"missing required inputs: {missing}")
        d300 = json.loads(D300_RESULT.read_text(encoding="utf-8"))
        if d300.get("verdict") not in {"D300_ACTIVE_LAMBDA_LONG_SAMPLE_RIDGE_SHRINKS", "D300_ACTIVE_LAMBDA_LONG_SAMPLE_RIDGE_PERSISTS"}:
            raise RuntimeError(f"D300 precondition failed: {d300.get('verdict')}")

        copy_inputs()
        d297 = configure_d297()
        winners = d300_winner_by_label()
        accepted_rows = [row for row in read_tsv(D300_PATHS) if row.get("status") == "ACCEPT_FINITE_NONZERO"]
        if len(accepted_rows) < 3:
            raise RuntimeError(f"fewer than 3 D300 accepted paths: {len(accepted_rows)}")

        split_rows: list[dict[str, Any]] = []
        candidate_rows: list[dict[str, Any]] = []
        grid_rows: list[dict[str, Any]] = []
        transfer_rows: list[dict[str, Any]] = []
        for row in accepted_rows[: args.max_paths]:
            label = row["label"]
            if label not in winners:
                raise RuntimeError(f"missing D300 winner for {label}")
            source_csv = ROOT / row["synthetic_csv"]
            split_row, train_path, holdout_path = split_long_csv(source_csv, label)
            split_rows.append(split_row)
            candidates, grid, transfer = classify_path(d297, label, train_path, holdout_path, winners[label])
            candidate_rows.extend(candidates)
            grid_rows.extend(grid)
            transfer_rows.append(transfer)

        if len(transfer_rows) < 3:
            raise RuntimeError(f"fewer than 3 completed transfer rows: {len(transfer_rows)}")

        holdout_pass_count = sum(1 for row in transfer_rows if bool(row["holdout_material_pass"]))
        d300_holdout_pass_count = sum(1 for row in transfer_rows if bool(row["d300_holdout_material_pass"]))
        mean_holdout_llike_gain = float(np.mean([float(row["holdout_llike_gain"]) for row in transfer_rows]))
        mean_holdout_llike_gain_per_obs = float(np.mean([float(row["holdout_llike_gain_per_obs"]) for row in transfer_rows]))
        mean_holdout_lprob_gain = float(np.mean([float(row["holdout_lprob_gain"]) for row in transfer_rows]))
        mean_d300_holdout_llike_gain = float(np.mean([float(row["d300_holdout_llike_gain"]) for row in transfer_rows]))
        boundary_winner_count = sum(1 for row in transfer_rows if bool(row["first_half_winner_boundary"]))
        class_row = {
            "path_count": len(transfer_rows),
            "holdout_pass_count": holdout_pass_count,
            "d300_holdout_pass_count": d300_holdout_pass_count,
            "mean_holdout_llike_gain": mean_holdout_llike_gain,
            "mean_holdout_llike_gain_per_obs": mean_holdout_llike_gain_per_obs,
            "mean_holdout_lprob_gain": mean_holdout_lprob_gain,
            "mean_d300_holdout_llike_gain": mean_d300_holdout_llike_gain,
            "boundary_winner_count": boundary_winner_count,
        }

        if holdout_pass_count >= 3 and mean_holdout_llike_gain_per_obs > 0.0:
            verdict = "D301_ACTIVE_LAMBDA_HOLDOUT_RIDGE_VALIDATED_WITH_LIMITS"
            explanation = (
                f"First-half ridge winners improve second-half holdout likelihood in {holdout_pass_count}/{len(transfer_rows)} paths. "
                f"Mean holdout likelihood gain is {mean_holdout_llike_gain:.6g}, or {mean_holdout_llike_gain_per_obs:.6g} per observation. "
                "This validates the ridge diagnostic with limits, but does not certify posterior convergence or final BGS surface authority."
            )
            next_frontier = "run bounded posterior/identification validation on active-lambda restricted surface or decide surface revision"
            exit_code = 0
        else:
            verdict = "D301_ACTIVE_LAMBDA_HOLDOUT_RIDGE_NOT_VALIDATED"
            explanation = (
                f"First-half ridge winners improve second-half holdout likelihood in only {holdout_pass_count}/{len(transfer_rows)} paths, "
                f"with mean holdout likelihood gain per observation {mean_holdout_llike_gain_per_obs:.6g}. "
                "The active-lambda ridge remains an in-sample/profile identification concern rather than a validated holdout recovery improvement."
            )
            next_frontier = "do not revise surface from ridge alone; either run posterior recovery protocol or attack OBC/Appendix same-object blockers"
            exit_code = 0

        write_tsv(SPLIT_TSV, split_rows, ["label", "source_csv", "source_sha256", "train_csv", "train_sha256", "holdout_csv", "holdout_sha256", "source_rows", "train_rows", "holdout_rows", "train_start", "train_end", "holdout_start", "holdout_end"])
        write_tsv(CANDIDATE_TSV, candidate_rows, ["label", "split", "point", "theta_frac", "sig_i_frac", "sig_r_frac", "lprior", "llike", "lprob", "finite", "lprior_gap_vs_scale_truth", "llike_gap_vs_scale_truth", "lprob_gap_vs_scale_truth", "llike_gap_vs_scale_truth_per_obs", "lprob_gap_vs_scale_truth_per_obs", "error"])
        write_tsv(GRID_TSV, grid_rows, ["label", "theta_frac", "sig_i_frac", "sig_r_frac", "lprior", "llike", "lprob", "finite", "train_lprior_gap_vs_scale_truth", "train_llike_gap_vs_scale_truth", "train_lprob_gap_vs_scale_truth", "train_llike_gap_vs_scale_truth_per_obs", "error"])
        write_tsv(TRANSFER_TSV, transfer_rows, ["label", "first_half_winner_theta_frac", "first_half_winner_sig_i_frac", "first_half_winner_sig_r_frac", "first_half_winner_boundary", "train_llike_gain", "train_lprob_gain", "holdout_llike_gain", "holdout_lprior_gain", "holdout_lprob_gain", "holdout_llike_gain_per_obs", "holdout_lprob_gain_per_obs", "holdout_material_pass", "d300_theta_frac", "d300_sig_i_frac", "d300_sig_r_frac", "d300_train_llike_gain", "d300_holdout_llike_gain", "d300_holdout_llike_gain_per_obs", "d300_holdout_material_pass"])
        write_tsv(CLASS_TSV, [class_row], list(class_row.keys()))

        result.update(
            {
                "verdict": verdict,
                "verdict_explanation": explanation,
                "path_count": len(transfer_rows),
                "holdout_pass_count": holdout_pass_count,
                "d300_holdout_pass_count": d300_holdout_pass_count,
                "mean_holdout_llike_gain": mean_holdout_llike_gain,
                "mean_holdout_llike_gain_per_obs": mean_holdout_llike_gain_per_obs,
                "mean_holdout_lprob_gain": mean_holdout_lprob_gain,
                "mean_d300_holdout_llike_gain": mean_d300_holdout_llike_gain,
                "boundary_winner_count": boundary_winner_count,
                "artifacts": {
                    "manifest": rel(MANIFEST_JSON),
                    "split_manifest": rel(SPLIT_TSV),
                    "candidate_evaluations": rel(CANDIDATE_TSV),
                    "train_grid": rel(GRID_TSV),
                    "holdout_transfer": rel(TRANSFER_TSV),
                    "classification": rel(CLASS_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "senior_pi_readout": rel(SENIOR_READOUT),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d300_result_sha256": sha256(D300_RESULT),
                    "d300_paths_sha256": sha256(D300_PATHS),
                    "d300_winners_sha256": sha256(D300_WINNERS),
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
                    "phase": "D301",
                    "git_commit": result["git_commit"],
                    "plan": rel(PLAN),
                    "d300_result": rel(D300_RESULT),
                    "d300_paths": rel(D300_PATHS),
                    "d300_winners": rel(D300_WINNERS),
                    "split_nobs": SPLIT_NOBS,
                    "long_nobs": LONG_NOBS,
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
                "verdict": "D301_ACTIVE_LAMBDA_HOLDOUT_VALIDATION_BLOCKED",
                "error_type": type(exc).__name__,
                "error": str(exc),
                "traceback_tail": traceback.format_exc().splitlines()[-80:],
                "verdict_explanation": "D301 blocked before completing active-lambda train/holdout identification validation.",
                "next_frontier": "repair D301 setup/runtime before interpreting active-lambda holdout transfer",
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
