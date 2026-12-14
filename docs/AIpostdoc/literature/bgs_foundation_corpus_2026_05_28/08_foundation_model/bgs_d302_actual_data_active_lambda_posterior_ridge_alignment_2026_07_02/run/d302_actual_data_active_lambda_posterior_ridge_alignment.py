#!/usr/bin/env python3
"""D302 actual-data active-lambda posterior ridge alignment diagnostic."""

from __future__ import annotations

import argparse
import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
import re
import shutil
import subprocess
import sys
import time
import traceback
from pathlib import Path
from typing import Any

import h5py
import numpy as np


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
NODE_DIR = PKG / "node_cards"

D281_SCRIPT = BASE / "bgs_d281_active_lambda_posterior_mechanics_preflight_2026_07_01/run/d281_active_lambda_posterior_mechanics_preflight.py"
D279 = BASE / "bgs_d279_paper_shadow_active_lambda_runtime_preflight_2026_07_01"
D282 = BASE / "bgs_d282_active_lambda_two_replicate_posterior_diagnostic_2026_07_01"
D301 = BASE / "bgs_d301_active_lambda_train_holdout_identification_validation_2026_07_02"
D279_YAML = D279 / "local_inputs/bgs_rnk_exo_l68a_d279_paper_shadow_active_lambda.yaml"
D279_DATA = D279 / "local_inputs/BGS_est_data_d279_b16.csv"
D279_MODE = D279 / "local_inputs/d279_paper_shadow_active_lambda_mode.mat"
D279_MOD = D279 / "local_inputs/d279_paper_shadow_active_lambda_runtime.mod"
D282_RESULT = D282 / "run/d282_active_lambda_two_replicate_posterior_result.json"
D282_OUTPUT = D282 / "run/output"
D301_RESULT = D301 / "run/d301_active_lambda_train_holdout_identification_validation_result.json"
D301_TRANSFER = D301 / "run/d301_holdout_transfer.tsv"

PLAN = ROOT / "docs/plans/bgs_d302_actual_data_active_lambda_posterior_ridge_alignment_plan_2026_07_02.md"
LOCAL_YAML = LOCAL / "bgs_rnk_exo_l68a_d302_active_lambda_copy.yaml"
LOCAL_DATA = LOCAL / "BGS_est_data_d302_b16.csv"
LOCAL_MODE = LOCAL / "d302_active_lambda_mode.mat"

RESULT_JSON = RUN / "d302_actual_data_active_lambda_posterior_ridge_alignment_result.json"
MANIFEST_JSON = RUN / "d302_run_manifest.json"
ANCHOR_TSV = RUN / "d302_anchor_evaluations.tsv"
GRID_TSV = RUN / "d302_actual_data_ridge_grid.tsv"
WINNER_TSV = RUN / "d302_actual_data_ridge_winners.tsv"
CLASS_TSV = RUN / "d302_actual_data_ridge_classification.tsv"

PHASE_RESULT = PKG / "d302_phase_result.md"
GAP_LEDGER = PKG / "d302_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d302.md"
NODE_CARD = NODE_DIR / "d302_node_001_actual_data_active_lambda_posterior_ridge_alignment.md"

EXPECTED_NDIM = 46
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


def copy_inputs() -> None:
    LOCAL.mkdir(parents=True, exist_ok=True)
    shutil.copy2(D279_YAML, LOCAL_YAML)
    shutil.copy2(D279_DATA, LOCAL_DATA)
    shutil.copy2(D279_MODE, LOCAL_MODE)


def configure_d281():
    d281 = load_module(D281_SCRIPT, "d302_d281")
    d281.D279_YAML = LOCAL_YAML
    d281.D279_DATA = LOCAL_DATA
    d281.D279_MODE = LOCAL_MODE
    d281.D279_MOD = D279_MOD
    d281.RUN = RUN
    d281.LOCAL = LOCAL
    d281.OUTPUT = RUN / "output"
    d281.NODE_DIR = NODE_DIR
    return d281


def setup_model(d281: Any) -> tuple[Any, Any, list[str], np.ndarray]:
    mod, loaded, names, raw_mode, _d139a = d281.setup_active_lambda_model()
    return mod, loaded, list(names), np.asarray(raw_mode, dtype=float)


def evaluate(mod: Any, raw: np.ndarray) -> dict[str, Any]:
    try:
        lprior = float(mod.lprior(raw))
        llike = float(mod.llike(raw, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
        lprob = float(mod.lprob(raw, linear=True, verbose=False, lprob_seed="set"))
        return {"lprior": lprior, "llike": llike, "lprob": lprob, "finite": bool(np.isfinite([lprior, llike, lprob]).all()), "error": ""}
    except Exception as exc:  # noqa: BLE001
        return {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "finite": False, "error": f"{type(exc).__name__}: {exc}"}


def support_adjust(vec: np.ndarray, names: list[str], idx: int) -> None:
    name = names[idx]
    if name.startswith("sig") or name in {"tpr_beta", "kap_tau", "lamb_cbl", "pac", "LEV"}:
        vec[idx] = max(float(vec[idx]), 1e-8)
    if name.startswith("rho") or name in {"h", "i_p", "i_w", "zeta_p", "zeta_w"}:
        vec[idx] = min(max(float(vec[idx]), 0.011), 0.989)
    if name == "phi_pi":
        vec[idx] = min(max(float(vec[idx]), 1.0), 3.0)
    if name == "theta":
        vec[idx] = min(max(float(vec[idx]), 0.501), 0.979)
    if not np.isfinite(vec[idx]):
        raise RuntimeError(f"nonfinite candidate value for {name}")


def combo_vec(raw_base: np.ndarray, names: list[str], theta_frac: float, sig_i_frac: float, sig_r_frac: float) -> np.ndarray:
    out = raw_base.copy()
    for param, frac in [("theta", theta_frac), ("sig_i", sig_i_frac), ("sig_r", sig_r_frac)]:
        idx = names.index(param)
        out[idx] = float(raw_base[idx]) * (1.0 + frac)
        support_adjust(out, names, idx)
    return out


def load_anchor_points(names: list[str], raw_mode: np.ndarray, max_anchors: int) -> list[dict[str, Any]]:
    anchors: list[dict[str, Any]] = [{"label": "active_lambda_mode", "source": "D279_D281_mode", "point": raw_mode.copy(), "source_log_prob": ""}]
    all_chain: list[np.ndarray] = []
    for hdf_path in sorted(D282_OUTPUT.glob("d282_active_lambda_replicate_seed*_96w192s_2p.h5")):
        with h5py.File(hdf_path, "r") as handle:
            chain = np.asarray(handle["mcmc/chain"])
            log_prob = np.asarray(handle["mcmc/log_prob"])
        if chain.shape[-1] != len(names):
            continue
        all_chain.append(chain.reshape(-1, chain.shape[-1]))
        finite = np.isfinite(log_prob)
        if finite.any():
            flat = int(np.nanargmax(np.where(finite, log_prob, -np.inf).reshape(-1)))
            step, walker = np.unravel_index(flat, log_prob.shape)
            seed_match = re.search(r"seed(\d+)", hdf_path.name)
            seed = seed_match.group(1) if seed_match else hdf_path.stem
            anchors.append(
                {
                    "label": f"d282_seed{seed}_best_log_prob",
                    "source": rel(hdf_path),
                    "point": chain[step, walker, :].astype(float),
                    "source_log_prob": float(log_prob[step, walker]),
                    "step": int(step),
                    "walker": int(walker),
                }
            )
    if all_chain:
        pooled = np.concatenate(all_chain, axis=0)
        anchors.append({"label": "d282_pooled_coordinate_median", "source": "D282 pooled coordinate median", "point": np.nanmedian(pooled, axis=0).astype(float), "source_log_prob": ""})
    unique: list[dict[str, Any]] = []
    for anchor in anchors:
        if len(anchor["point"]) != len(names):
            continue
        if not any(np.allclose(anchor["point"], other["point"], rtol=0, atol=1e-12) for other in unique):
            unique.append(anchor)
        if len(unique) >= max_anchors:
            break
    return unique


def anchor_eval_row(anchor: dict[str, Any], names: list[str], ev: dict[str, Any]) -> dict[str, Any]:
    point = np.asarray(anchor["point"], dtype=float)
    return {
        "anchor_label": anchor["label"],
        "anchor_source": anchor.get("source", ""),
        "anchor_step": anchor.get("step", ""),
        "anchor_walker": anchor.get("walker", ""),
        "source_log_prob": anchor.get("source_log_prob", ""),
        "theta": point[names.index("theta")],
        "sig_i": point[names.index("sig_i")],
        "sig_r": point[names.index("sig_r")],
        "lamb_cbl": point[names.index("lamb_cbl")],
        "lprior": ev["lprior"],
        "llike": ev["llike"],
        "lprob": ev["lprob"],
        "finite": ev["finite"],
        "error": ev.get("error", ""),
    }


def classify_anchor(mod: Any, names: list[str], anchor: dict[str, Any]) -> tuple[dict[str, Any], list[dict[str, Any]], dict[str, Any]]:
    base = np.asarray(anchor["point"], dtype=float)
    base_ev = evaluate(mod, base)
    if not base_ev["finite"]:
        raise RuntimeError(f"nonfinite anchor {anchor['label']}: {base_ev.get('error', '')}")
    grid_rows: list[dict[str, Any]] = []
    finite_rows: list[dict[str, Any]] = []
    for theta_frac in THETA_FRACS:
        for sig_i_frac in SIGMA_FRACS:
            for sig_r_frac in SIGMA_FRACS:
                raw = combo_vec(base, names, theta_frac, sig_i_frac, sig_r_frac)
                ev = evaluate(mod, raw)
                row = {
                    "anchor_label": anchor["label"],
                    "theta_frac": theta_frac,
                    "sig_i_frac": sig_i_frac,
                    "sig_r_frac": sig_r_frac,
                    "theta_value": raw[names.index("theta")],
                    "sig_i_value": raw[names.index("sig_i")],
                    "sig_r_value": raw[names.index("sig_r")],
                    "lprior": ev["lprior"],
                    "llike": ev["llike"],
                    "lprob": ev["lprob"],
                    "finite": ev["finite"],
                    "lprior_gain_vs_anchor": ev["lprior"] - base_ev["lprior"],
                    "llike_gain_vs_anchor": ev["llike"] - base_ev["llike"],
                    "lprob_gain_vs_anchor": ev["lprob"] - base_ev["lprob"],
                    "error": ev.get("error", ""),
                }
                grid_rows.append(row)
                if row["finite"]:
                    finite_rows.append(row)
    if not finite_rows:
        raise RuntimeError(f"all grid rows nonfinite for {anchor['label']}")
    best = max(finite_rows, key=lambda row: float(row["lprob_gain_vs_anchor"]))
    theta_active = abs(float(best["theta_frac"])) > 1e-12
    sigma_active = abs(float(best["sig_i_frac"])) > 1e-12 or abs(float(best["sig_r_frac"])) > 1e-12
    sigma_direction_lower = float(best["sig_i_frac"]) < 0 or float(best["sig_r_frac"]) < 0
    aligned = theta_active and sigma_active and sigma_direction_lower and float(best["lprob_gain_vs_anchor"]) > MATERIAL_TOL
    winner = {
        "anchor_label": anchor["label"],
        "best_theta_frac": best["theta_frac"],
        "best_sig_i_frac": best["sig_i_frac"],
        "best_sig_r_frac": best["sig_r_frac"],
        "best_theta_value": best["theta_value"],
        "best_sig_i_value": best["sig_i_value"],
        "best_sig_r_value": best["sig_r_value"],
        "best_lprior_gain_vs_anchor": best["lprior_gain_vs_anchor"],
        "best_llike_gain_vs_anchor": best["llike_gain_vs_anchor"],
        "best_lprob_gain_vs_anchor": best["lprob_gain_vs_anchor"],
        "best_boundary": float(best["theta_frac"]) in {min(THETA_FRACS), max(THETA_FRACS)} or float(best["sig_i_frac"]) in {min(SIGMA_FRACS), max(SIGMA_FRACS)} or float(best["sig_r_frac"]) in {min(SIGMA_FRACS), max(SIGMA_FRACS)},
        "theta_active": theta_active,
        "sigma_active": sigma_active,
        "sigma_direction_lower": sigma_direction_lower,
        "aligned_with_synthetic_ridge": aligned,
    }
    return anchor_eval_row(anchor, names, base_ev), grid_rows, winner


def d301_direction_summary() -> dict[str, Any]:
    if not D301_TRANSFER.exists():
        return {}
    rows = read_tsv(D301_TRANSFER)
    out: dict[str, Any] = {"path_count": len(rows)}
    for field in ["first_half_winner_theta_frac", "first_half_winner_sig_i_frac", "first_half_winner_sig_r_frac", "d300_theta_frac", "d300_sig_i_frac", "d300_sig_r_frac"]:
        vals = [float(row[field]) for row in rows if row.get(field) not in {"", None}]
        out[f"{field}_mean"] = float(np.mean(vals)) if vals else math.nan
    return out


def write_markdown(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    PHASE_RESULT.write_text(
        "# D302 Actual-Data Active-Lambda Posterior Ridge Alignment Phase Result\n\n"
        "Date: 2026-07-02\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "D302 is a bounded posterior-geometry diagnostic on the restricted active-lambda surface. It is not publication-grade posterior convergence, final surface authority, exact OBC validation, structural QE/CBL effect-size validation, final BGS truth, or paper-error evidence.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D302 Gap Ledger Update\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Aligned anchors: `{result.get('aligned_anchor_count', 'UNKNOWN')}/{result.get('anchor_count', 'UNKNOWN')}`.\n\n"
        f"Next frontier: `{result.get('next_frontier', 'UNKNOWN')}`.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout D302\n\n" f"Verdict: `{verdict}`.\n\n{explanation}\n", encoding="utf-8")
    NODE_CARD.write_text(
        "# D302 Node 001: Actual-Data Active-Lambda Posterior Ridge Alignment\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-anchors", type=int, default=4)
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
        "phase": "D302",
        "objective": "actual-data active-lambda posterior ridge alignment after D301",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "runtime": vars(args),
        "material_tolerance": MATERIAL_TOL,
        "nonclaims": [
            "no_publication_grade_posterior_convergence",
            "no_final_surface_authority",
            "no_exact_obc_validation",
            "no_structural_qe_cbl_effect_size_validation",
            "no_final_bgs_truth",
            "no_paper_error_claim",
        ],
    }
    try:
        required = [PLAN, D281_SCRIPT, D279_YAML, D279_DATA, D279_MODE, D279_MOD, D282_RESULT, D301_RESULT, D301_TRANSFER]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            raise RuntimeError(f"missing required inputs: {missing}")
        d282 = json.loads(D282_RESULT.read_text(encoding="utf-8"))
        d301 = json.loads(D301_RESULT.read_text(encoding="utf-8"))
        if d282.get("verdict") != "D282_ACTIVE_LAMBDA_TWO_REPLICATE_POSTERIOR_SUPPORT_WITH_LIMITS":
            raise RuntimeError(f"D282 precondition failed: {d282.get('verdict')}")
        if d301.get("verdict") != "D301_ACTIVE_LAMBDA_HOLDOUT_RIDGE_VALIDATED_WITH_LIMITS":
            raise RuntimeError(f"D301 precondition failed: {d301.get('verdict')}")
        copy_inputs()
        d281 = configure_d281()
        mod, loaded, names, raw_mode = setup_model(d281)
        if len(names) != EXPECTED_NDIM or len(raw_mode) != EXPECTED_NDIM or "lamb_cbl" not in names:
            raise RuntimeError(f"unexpected active-lambda setup: names={len(names)} raw={len(raw_mode)} lamb={'lamb_cbl' in names}")
        anchors = load_anchor_points(names, raw_mode, args.max_anchors)
        if len(anchors) < 4:
            raise RuntimeError(f"fewer than four anchors: {len(anchors)}")
        anchor_rows: list[dict[str, Any]] = []
        grid_rows: list[dict[str, Any]] = []
        winner_rows: list[dict[str, Any]] = []
        for anchor in anchors:
            anchor_row, grid, winner = classify_anchor(mod, names, anchor)
            anchor_rows.append(anchor_row)
            grid_rows.extend(grid)
            winner_rows.append(winner)

        aligned_count = sum(1 for row in winner_rows if bool(row["aligned_with_synthetic_ridge"]))
        material_count = sum(1 for row in winner_rows if float(row["best_lprob_gain_vs_anchor"]) > MATERIAL_TOL)
        combined_count = sum(1 for row in winner_rows if bool(row["theta_active"]) and bool(row["sigma_active"]))
        lower_sigma_count = sum(1 for row in winner_rows if bool(row["sigma_direction_lower"]))
        mean_best_lprob_gain = float(np.mean([float(row["best_lprob_gain_vs_anchor"]) for row in winner_rows]))
        mean_best_llike_gain = float(np.mean([float(row["best_llike_gain_vs_anchor"]) for row in winner_rows]))
        boundary_count = sum(1 for row in winner_rows if bool(row["best_boundary"]))
        classification = {
            "anchor_count": len(winner_rows),
            "aligned_anchor_count": aligned_count,
            "material_anchor_count": material_count,
            "combined_theta_sigma_count": combined_count,
            "lower_sigma_direction_count": lower_sigma_count,
            "mean_best_lprob_gain": mean_best_lprob_gain,
            "mean_best_llike_gain": mean_best_llike_gain,
            "boundary_winner_count": boundary_count,
            **{f"d301_{key}": value for key, value in d301_direction_summary().items()},
        }
        if aligned_count >= 3:
            verdict = "D302_ACTUAL_DATA_POSTERIOR_RIDGE_ALIGNED_WITH_SYNTHETIC"
            explanation = (
                f"Actual-data active-lambda posterior geometry aligns with the D301 synthetic ridge on {aligned_count}/{len(winner_rows)} anchors. "
                f"Mean best posterior gain is {mean_best_lprob_gain:.6g}; mean likelihood gain is {mean_best_llike_gain:.6g}. "
                "This supports treating the ridge as an actual-data posterior-geometry issue, but not as convergence proof."
            )
            next_frontier = "design bounded posterior protocol or surface-revision decision for theta-shock-variance ridge; do not claim publication-grade convergence"
        else:
            verdict = "D302_ACTUAL_DATA_POSTERIOR_RIDGE_NOT_ALIGNED"
            explanation = (
                f"Actual-data active-lambda posterior geometry aligns with the D301 synthetic ridge on only {aligned_count}/{len(winner_rows)} anchors. "
                f"Mean best posterior gain is {mean_best_lprob_gain:.6g}; mean likelihood gain is {mean_best_llike_gain:.6g}. "
                "This weakens the case that the synthetic ridge is the same as actual-data posterior geometry."
            )
            next_frontier = "prioritize posterior sampler diagnostics or non-ridge blockers rather than surface revision from synthetic ridge alone"

        write_tsv(ANCHOR_TSV, anchor_rows, ["anchor_label", "anchor_source", "anchor_step", "anchor_walker", "source_log_prob", "theta", "sig_i", "sig_r", "lamb_cbl", "lprior", "llike", "lprob", "finite", "error"])
        write_tsv(GRID_TSV, grid_rows, ["anchor_label", "theta_frac", "sig_i_frac", "sig_r_frac", "theta_value", "sig_i_value", "sig_r_value", "lprior", "llike", "lprob", "finite", "lprior_gain_vs_anchor", "llike_gain_vs_anchor", "lprob_gain_vs_anchor", "error"])
        write_tsv(WINNER_TSV, winner_rows, ["anchor_label", "best_theta_frac", "best_sig_i_frac", "best_sig_r_frac", "best_theta_value", "best_sig_i_value", "best_sig_r_value", "best_lprior_gain_vs_anchor", "best_llike_gain_vs_anchor", "best_lprob_gain_vs_anchor", "best_boundary", "theta_active", "sigma_active", "sigma_direction_lower", "aligned_with_synthetic_ridge"])
        write_tsv(CLASS_TSV, [classification], list(classification.keys()))

        result.update(
            {
                "verdict": verdict,
                "verdict_explanation": explanation,
                "anchor_count": len(winner_rows),
                "aligned_anchor_count": aligned_count,
                "material_anchor_count": material_count,
                "combined_theta_sigma_count": combined_count,
                "lower_sigma_direction_count": lower_sigma_count,
                "mean_best_lprob_gain": mean_best_lprob_gain,
                "mean_best_llike_gain": mean_best_llike_gain,
                "boundary_winner_count": boundary_count,
                "setup": {
                    "loaded_rows": int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0,
                    "ndim": len(names),
                    "d279_yaml_sha256": sha256(D279_YAML),
                    "d279_mod_sha256": sha256(D279_MOD),
                    "d301_result_sha256": sha256(D301_RESULT),
                },
                "artifacts": {
                    "manifest": rel(MANIFEST_JSON),
                    "anchor_evaluations": rel(ANCHOR_TSV),
                    "grid": rel(GRID_TSV),
                    "winners": rel(WINNER_TSV),
                    "classification": rel(CLASS_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "senior_pi_readout": rel(SENIOR_READOUT),
                    "node_card": rel(NODE_CARD),
                },
                "next_frontier": next_frontier,
            }
        )
        MANIFEST_JSON.write_text(
            json.dumps(
                {
                    "phase": "D302",
                    "git_commit": result["git_commit"],
                    "plan": rel(PLAN),
                    "d282_result": rel(D282_RESULT),
                    "d301_result": rel(D301_RESULT),
                    "anchors": [{k: v for k, v in anchor.items() if k != "point"} for anchor in anchors],
                    "nonclaims": result["nonclaims"],
                },
                indent=2,
                sort_keys=True,
                default=json_default,
            )
            + "\n",
            encoding="utf-8",
        )
        return 0
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D302_ACTUAL_DATA_POSTERIOR_RIDGE_ALIGNMENT_BLOCKED",
                "error_type": type(exc).__name__,
                "error": str(exc),
                "traceback_tail": traceback.format_exc().splitlines()[-100:],
                "verdict_explanation": "D302 blocked before completing actual-data active-lambda posterior ridge alignment.",
                "next_frontier": "repair D302 setup/runtime before interpreting actual-data ridge alignment",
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
