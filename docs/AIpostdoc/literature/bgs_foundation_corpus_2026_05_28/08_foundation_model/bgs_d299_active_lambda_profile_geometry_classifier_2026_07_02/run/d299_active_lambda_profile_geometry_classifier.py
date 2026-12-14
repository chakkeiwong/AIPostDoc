#!/usr/bin/env python3
"""D299 active-lambda profile geometry classifier."""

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


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
NODE_DIR = PKG / "node_cards"

D297_SCRIPT = BASE / "bgs_d297_active_lambda_synthetic_recovery_profile_localizer_2026_07_02/run/d297_active_lambda_synthetic_recovery_profile_localizer.py"
D298 = BASE / "bgs_d298_active_lambda_recovery_reference_distribution_2026_07_02"
D298_RESULT = D298 / "run/d298_active_lambda_recovery_reference_distribution_result.json"
D298_PATHS = D298 / "run/d298_generated_path_summary.tsv"
D298_PROFILE = D298 / "run/d298_profile_grid.tsv"
D298_WINNERS = D298 / "run/d298_profile_winners.tsv"
D298_YAML = D298 / "local_inputs/bgs_rnk_exo_l68a_d298_active_lambda_copy.yaml"
D298_MODE = D298 / "local_inputs/d298_active_lambda_true_mode.mat"
D298_MOD = D298 / "local_inputs/d298_active_lambda_runtime_source.mod"

PLAN = ROOT / "docs/plans/bgs_d299_active_lambda_profile_geometry_classifier_plan_2026_07_02.md"
RESULT_JSON = RUN / "d299_active_lambda_profile_geometry_classifier_result.json"
MANIFEST_JSON = RUN / "d299_run_manifest.json"
COMPONENT_TSV = RUN / "d299_one_dimensional_components.tsv"
TWOD_TSV = RUN / "d299_two_dimensional_profile_grid.tsv"
WINNER_TSV = RUN / "d299_two_dimensional_winners.tsv"
CLASS_TSV = RUN / "d299_profile_geometry_classification.tsv"

LOCAL_YAML = LOCAL / "bgs_rnk_exo_l68a_d299_active_lambda_copy.yaml"
LOCAL_MODE = LOCAL / "d299_active_lambda_true_mode.mat"
LOCAL_MOD = LOCAL / "d299_active_lambda_runtime_source.mod"

PHASE_RESULT = PKG / "d299_phase_result.md"
GAP_LEDGER = PKG / "d299_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d299.md"
NODE_CARD = NODE_DIR / "d299_node_001_active_lambda_profile_geometry_classifier.md"

EXPECTED_NDIM = 46
SCALE = 0.15
MATERIAL_TOL = 0.50
RIDGE_INCREMENT_TOL = 0.50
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
    d297 = load_module(D297_SCRIPT, "d299_d297")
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
    shutil.copy2(D298_YAML, LOCAL_YAML)
    shutil.copy2(D298_MODE, LOCAL_MODE)
    shutil.copy2(D298_MOD, LOCAL_MOD)


def phase_text(result: dict[str, Any]) -> str:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    return (
        "# D299 Active-Lambda Profile Geometry Classifier Phase Result\n\n"
        "Date: 2026-07-02\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "D299 classifies bounded local profile geometry. It is not publication-grade known-truth recovery, posterior convergence, exact OBC validation, structural QE/CBL effect-size validation, final full-BGS validation, or paper-error evidence.\n"
    )


def write_markdown(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    PHASE_RESULT.write_text(phase_text(result), encoding="utf-8")
    GAP_LEDGER.write_text(
        "# D299 Gap Ledger Update\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Dominant geometry: `{result.get('dominant_geometry', 'UNKNOWN')}`.\n\n"
        f"Next frontier: `{result.get('next_frontier', 'UNKNOWN')}`.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout D299\n\n" f"Verdict: `{verdict}`.\n\n{explanation}\n", encoding="utf-8")
    NODE_CARD.write_text(
        "# D299 Node 001: Active-Lambda Profile Geometry Classifier\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def accepted_paths() -> list[dict[str, Any]]:
    rows = [row for row in read_tsv(D298_PATHS) if row.get("status") == "ACCEPT_FINITE_NONZERO"]
    out: list[dict[str, Any]] = []
    for row in rows:
        csv_path = ROOT / row["synthetic_csv"]
        if not csv_path.exists():
            raise RuntimeError(f"missing D298 synthetic CSV: {row['synthetic_csv']}")
        local_csv = LOCAL / csv_path.name
        shutil.copy2(csv_path, local_csv)
        out.append({"label": row["label"], "seed": int(row["seed"]), "csv": local_csv})
    return out


def d298_component_rows() -> list[dict[str, Any]]:
    rows = read_tsv(D298_PROFILE)
    out: list[dict[str, Any]] = []
    for label in sorted({row["label"] for row in rows}):
        for param in ["theta", "sig_i", "sig_r"]:
            sub = [row for row in rows if row["label"] == label and row["param"] == param and row["finite"] == "True"]
            if not sub:
                continue
            best = max(sub, key=lambda row: float(row["lprob_gap_vs_scale_truth"]))
            out.append(
                {
                    "label": label,
                    "param": param,
                    "best_frac": best["frac"],
                    "best_lprob_gap_vs_scale_truth": best["lprob_gap_vs_scale_truth"],
                    "best_lprior_gap_vs_scale_truth": best["lprior_gap_vs_scale_truth"],
                    "best_llike_gap_vs_scale_truth": best["llike_gap_vs_scale_truth"],
                    "boundary_best": float(best["frac"]) in {-0.20, 0.20},
                    "material_best": float(best["lprob_gap_vs_scale_truth"]) > MATERIAL_TOL,
                }
            )
    return out


def support_combo(d297: Any, raw_base: np.ndarray, names: list[str], theta_frac: float, sig_i_frac: float, sig_r_frac: float) -> np.ndarray:
    raw = raw_base.copy()
    for param, frac in [("theta", theta_frac), ("sig_i", sig_i_frac), ("sig_r", sig_r_frac)]:
        idx = names.index(param)
        raw[idx] = float(raw_base[idx]) * (1.0 + frac)
        d297.support_adjust(raw, names, idx)
    return raw


def classify_path(d297: Any, item: dict[str, Any], component_by_label: dict[str, dict[str, dict[str, Any]]]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    label = item["label"]
    mod, names, raw_full, d139a, _observables = d297.setup_model_for_csv(item["csv"])
    if len(names) != EXPECTED_NDIM or len(raw_full) != EXPECTED_NDIM:
        raise RuntimeError(f"unexpected active parameter count for {label}: names={len(names)} raw={len(raw_full)}")
    shock_sigmas = sorted(set(d139a.SHOCK_NAME_MAP.values()))
    raw_scale = d297.scale_consistent_truth(raw_full, names, SCALE, shock_sigmas)
    ev_scale = d297.evaluate(mod, raw_scale)
    if not ev_scale["finite"]:
        raise RuntimeError(f"nonfinite scale-consistent truth for {label}: {ev_scale.get('error', '')}")

    rows: list[dict[str, Any]] = []
    finite_rows: list[dict[str, Any]] = []
    for theta_frac in THETA_FRACS:
        for sig_i_frac in SIGMA_FRACS:
            for sig_r_frac in SIGMA_FRACS:
                raw = support_combo(d297, raw_scale, names, theta_frac, sig_i_frac, sig_r_frac)
                ev = d297.evaluate(mod, raw)
                row = {
                    "label": label,
                    "seed": item["seed"],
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
                    "lprior_gap_vs_scale_truth": ev["lprior"] - ev_scale["lprior"],
                    "llike_gap_vs_scale_truth": ev["llike"] - ev_scale["llike"],
                    "lprob_gap_vs_scale_truth": ev["lprob"] - ev_scale["lprob"],
                    "lprob_gap_vs_scale_truth_per_obs": (ev["lprob"] - ev_scale["lprob"]) / 186.0,
                    "error": ev.get("error", ""),
                }
                rows.append(row)
                if row["finite"]:
                    finite_rows.append(row)
    if not finite_rows:
        raise RuntimeError(f"all two-dimensional profile rows nonfinite for {label}")
    best = max(finite_rows, key=lambda row: float(row["lprob"]))
    comp = component_by_label[label]
    best_1d_param, best_1d = max(comp.items(), key=lambda kv: float(kv[1]["best_lprob_gap_vs_scale_truth"]))
    increment = float(best["lprob_gap_vs_scale_truth"]) - float(best_1d["best_lprob_gap_vs_scale_truth"])
    theta_active = abs(float(best["theta_frac"])) > 1e-12
    sig_i_active = abs(float(best["sig_i_frac"])) > 1e-12
    sig_r_active = abs(float(best["sig_r_frac"])) > 1e-12
    sigma_active = sig_i_active or sig_r_active
    if increment > RIDGE_INCREMENT_TOL and theta_active and sigma_active:
        geometry = "combined_theta_sigma_ridge"
    elif best_1d_param == "theta" and not bool(best_1d["boundary_best"]):
        geometry = "interior_theta_dominant"
    elif best_1d_param in {"sig_i", "sig_r"} and bool(best_1d["boundary_best"]):
        geometry = "lower_sigma_boundary_dominant"
    else:
        geometry = f"{best_1d_param}_dominant"
    winner = {
        "label": label,
        "seed": item["seed"],
        "best_1d_param": best_1d_param,
        "best_1d_frac": best_1d["best_frac"],
        "best_1d_gain": best_1d["best_lprob_gap_vs_scale_truth"],
        "best_2d_theta_frac": best["theta_frac"],
        "best_2d_sig_i_frac": best["sig_i_frac"],
        "best_2d_sig_r_frac": best["sig_r_frac"],
        "best_2d_lprior_gap": best["lprior_gap_vs_scale_truth"],
        "best_2d_llike_gap": best["llike_gap_vs_scale_truth"],
        "best_2d_lprob_gap": best["lprob_gap_vs_scale_truth"],
        "best_2d_gain_increment_over_1d": increment,
        "best_2d_boundary": float(best["theta_frac"]) in {min(THETA_FRACS), max(THETA_FRACS)} or float(best["sig_i_frac"]) in {min(SIGMA_FRACS), max(SIGMA_FRACS)} or float(best["sig_r_frac"]) in {min(SIGMA_FRACS), max(SIGMA_FRACS)},
        "geometry_class": geometry,
    }
    try:
        if hasattr(mod, "pool"):
            mod.pool.close()
    except Exception:
        pass
    return rows, winner


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-paths", type=int, default=8)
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
        "phase": "D299",
        "objective": "active-lambda theta/sigma profile geometry classification after D298",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "theta_fracs": THETA_FRACS,
        "sigma_fracs": SIGMA_FRACS,
        "material_tolerance": MATERIAL_TOL,
        "ridge_increment_tolerance": RIDGE_INCREMENT_TOL,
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
        required = [PLAN, D297_SCRIPT, D298_RESULT, D298_PATHS, D298_PROFILE, D298_WINNERS, D298_YAML, D298_MODE, D298_MOD]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            raise RuntimeError(f"missing required inputs: {missing}")
        d298_result = json.loads(D298_RESULT.read_text(encoding="utf-8"))
        if d298_result.get("verdict") != "D298_ACTIVE_LAMBDA_REFERENCE_DISTRIBUTION_SYSTEMATIC_PROFILE_WINNERS":
            raise RuntimeError(f"D298 precondition failed: {d298_result.get('verdict')}")
        copy_inputs()
        d297 = configure_d297()
        paths = accepted_paths()[: args.max_paths]
        if len(paths) < 4:
            raise RuntimeError(f"fewer than 4 D298 accepted paths: {len(paths)}")
        component_rows = d298_component_rows()
        component_by_label: dict[str, dict[str, dict[str, Any]]] = {}
        for row in component_rows:
            component_by_label.setdefault(row["label"], {})[row["param"]] = row
        missing_components = [item["label"] for item in paths if set(component_by_label.get(item["label"], {})) != {"theta", "sig_i", "sig_r"}]
        if missing_components:
            raise RuntimeError(f"missing D298 component rows for labels: {missing_components}")

        twod_rows: list[dict[str, Any]] = []
        winner_rows: list[dict[str, Any]] = []
        for item in paths:
            rows, winner = classify_path(d297, item, component_by_label)
            twod_rows.extend(rows)
            winner_rows.append(winner)

        geometry_counts = Counter(row["geometry_class"] for row in winner_rows)
        dominant_geometry, dominant_count = geometry_counts.most_common(1)[0]
        combined_count = geometry_counts.get("combined_theta_sigma_ridge", 0)
        interior_theta_count = geometry_counts.get("interior_theta_dominant", 0)
        lower_sigma_boundary_count = geometry_counts.get("lower_sigma_boundary_dominant", 0)
        max_increment = max(float(row["best_2d_gain_increment_over_1d"]) for row in winner_rows)
        mean_increment = float(np.mean([float(row["best_2d_gain_increment_over_1d"]) for row in winner_rows]))
        max_2d_gain = max(float(row["best_2d_lprob_gap"]) for row in winner_rows)
        boundary_2d_count = sum(1 for row in winner_rows if bool(row["best_2d_boundary"]))
        class_row = {
            "path_count": len(winner_rows),
            "dominant_geometry": dominant_geometry,
            "dominant_geometry_count": dominant_count,
            "combined_theta_sigma_ridge_count": combined_count,
            "interior_theta_dominant_count": interior_theta_count,
            "lower_sigma_boundary_dominant_count": lower_sigma_boundary_count,
            "max_2d_gain": max_2d_gain,
            "max_increment_over_1d": max_increment,
            "mean_increment_over_1d": mean_increment,
            "boundary_2d_count": boundary_2d_count,
            "ridge_increment_tolerance": RIDGE_INCREMENT_TOL,
        }

        write_tsv(COMPONENT_TSV, component_rows, ["label", "param", "best_frac", "best_lprob_gap_vs_scale_truth", "best_lprior_gap_vs_scale_truth", "best_llike_gap_vs_scale_truth", "boundary_best", "material_best"])
        write_tsv(
            TWOD_TSV,
            twod_rows,
            ["label", "seed", "theta_frac", "sig_i_frac", "sig_r_frac", "theta_value", "sig_i_value", "sig_r_value", "lprior", "llike", "lprob", "finite", "lprior_gap_vs_scale_truth", "llike_gap_vs_scale_truth", "lprob_gap_vs_scale_truth", "lprob_gap_vs_scale_truth_per_obs", "error"],
        )
        write_tsv(
            WINNER_TSV,
            winner_rows,
            ["label", "seed", "best_1d_param", "best_1d_frac", "best_1d_gain", "best_2d_theta_frac", "best_2d_sig_i_frac", "best_2d_sig_r_frac", "best_2d_lprior_gap", "best_2d_llike_gap", "best_2d_lprob_gap", "best_2d_gain_increment_over_1d", "best_2d_boundary", "geometry_class"],
        )
        write_tsv(CLASS_TSV, [class_row], list(class_row.keys()))

        verdict = "D299_ACTIVE_LAMBDA_PROFILE_GEOMETRY_CLASSIFIED"
        explanation = (
            f"D299 classifies {len(winner_rows)} D298 active-lambda paths. Dominant geometry is {dominant_geometry} "
            f"({dominant_count}/{len(winner_rows)} paths). Combined theta/sigma ridge count is {combined_count}; "
            f"interior-theta count is {interior_theta_count}; lower-sigma-boundary count is {lower_sigma_boundary_count}. "
            f"Max two-dimensional gain is {max_2d_gain:.6g}, with max increment over the best one-dimensional profile {max_increment:.6g}."
        )
        if combined_count >= max(interior_theta_count, lower_sigma_boundary_count) and combined_count > 0:
            next_frontier = "investigate active-lambda theta-sigma ridge by longer-sample recovery or posterior validation"
        elif lower_sigma_boundary_count > interior_theta_count:
            next_frontier = "investigate shock-variance scaling/measurement covariance and longer-sample recovery before model revision"
        else:
            next_frontier = "investigate theta/timing identification and posterior validation before model revision"

        result.update(
            {
                "verdict": verdict,
                "verdict_explanation": explanation,
                "path_count": len(winner_rows),
                "dominant_geometry": dominant_geometry,
                "dominant_geometry_count": dominant_count,
                "combined_theta_sigma_ridge_count": combined_count,
                "interior_theta_dominant_count": interior_theta_count,
                "lower_sigma_boundary_dominant_count": lower_sigma_boundary_count,
                "max_2d_gain": max_2d_gain,
                "max_increment_over_1d": max_increment,
                "mean_increment_over_1d": mean_increment,
                "boundary_2d_count": boundary_2d_count,
                "artifacts": {
                    "manifest": rel(MANIFEST_JSON),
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
                    "d298_result_sha256": sha256(D298_RESULT),
                    "d298_profile_sha256": sha256(D298_PROFILE),
                    "d298_winners_sha256": sha256(D298_WINNERS),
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
                    "phase": "D299",
                    "git_commit": result["git_commit"],
                    "plan": rel(PLAN),
                    "d298_result": rel(D298_RESULT),
                    "theta_fracs": THETA_FRACS,
                    "sigma_fracs": SIGMA_FRACS,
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
                "verdict": "D299_ACTIVE_LAMBDA_PROFILE_GEOMETRY_BLOCKED",
                "error_type": type(exc).__name__,
                "error": str(exc),
                "traceback_tail": traceback.format_exc().splitlines()[-80:],
                "verdict_explanation": "D299 blocked before completing active-lambda profile geometry classification.",
                "next_frontier": "repair D299 setup/runtime before interpreting active-lambda profile geometry",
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
