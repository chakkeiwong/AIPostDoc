#!/usr/bin/env python3
"""D298 active-lambda recovery reference distribution diagnostic."""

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


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
NODE_DIR = PKG / "node_cards"

D296_SCRIPT = BASE / "bgs_d296_active_lambda_same_surface_synthetic_validation_2026_07_02/run/d296_active_lambda_same_surface_synthetic_validation.py"
D296_RESULT = BASE / "bgs_d296_active_lambda_same_surface_synthetic_validation_2026_07_02/run/d296_active_lambda_same_surface_synthetic_validation_result.json"
D297_SCRIPT = BASE / "bgs_d297_active_lambda_synthetic_recovery_profile_localizer_2026_07_02/run/d297_active_lambda_synthetic_recovery_profile_localizer.py"
D297_RESULT = BASE / "bgs_d297_active_lambda_synthetic_recovery_profile_localizer_2026_07_02/run/d297_active_lambda_recovery_profile_result.json"

PLAN = ROOT / "docs/plans/bgs_d298_active_lambda_recovery_reference_distribution_plan_2026_07_02.md"
RESULT_JSON = RUN / "d298_active_lambda_recovery_reference_distribution_result.json"
MANIFEST_JSON = RUN / "d298_run_manifest.json"
PATH_TSV = RUN / "d298_generated_path_summary.tsv"
TRUTH_TSV = RUN / "d298_truth_evaluations.tsv"
PROFILE_TSV = RUN / "d298_profile_grid.tsv"
WINNER_TSV = RUN / "d298_profile_winners.tsv"
FREQ_TSV = RUN / "d298_winner_frequency.tsv"
DYNA_TSV = RUN / "d298_selected_dynare_spot_replay.tsv"
CLASS_TSV = RUN / "d298_reference_distribution_classification.tsv"

LOCAL_YAML = LOCAL / "bgs_rnk_exo_l68a_d298_active_lambda_copy.yaml"
LOCAL_DATA = LOCAL / "BGS_est_data_d298_active_lambda.csv"
LOCAL_MODE = LOCAL / "d298_active_lambda_true_mode.mat"
LOCAL_MOD = LOCAL / "d298_active_lambda_runtime_source.mod"

PHASE_RESULT = PKG / "d298_phase_result.md"
GAP_LEDGER = PKG / "d298_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d298.md"
NODE_CARD = NODE_DIR / "d298_node_001_active_lambda_recovery_reference_distribution.md"

EXPECTED_NDIM = 46
SCALE = 0.15
RECOVERY_GAP_TOL = 0.50
PARITY_TOL = 1.0
DEFAULT_SEEDS = list(range(29801, 29817))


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
    d296 = load_module(D296_SCRIPT, "d298_d296")
    d296.RUN = RUN
    d296.LOCAL = LOCAL
    d296.LOGS = LOGS
    d296.NODE_DIR = NODE_DIR
    d296.LOCAL_YAML = LOCAL_YAML
    d296.LOCAL_DATA = LOCAL_DATA
    d296.LOCAL_MODE = LOCAL_MODE
    d296.LOCAL_MOD = LOCAL_MOD
    return d296


def configure_d297():
    d297 = load_module(D297_SCRIPT, "d298_d297")
    d297.RUN = RUN
    d297.LOCAL = LOCAL
    d297.LOGS = LOGS
    d297.NODE_DIR = NODE_DIR
    d297.SYNTH_YAML = LOCAL_YAML
    d297.SYNTH_MODE = LOCAL_MODE
    d297.LOCAL_MOD = LOCAL_MOD
    return d297


def phase_text(result: dict[str, Any]) -> str:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    return (
        "# D298 Active-Lambda Recovery Reference Distribution Phase Result\n\n"
        "Date: 2026-07-02\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "D298 is a bounded reference-distribution diagnostic. It is not publication-grade known-truth recovery, posterior convergence, exact OBC validation, structural QE/CBL effect-size validation, final full-BGS validation, or paper-error evidence.\n"
    )


def write_markdown(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    PHASE_RESULT.write_text(phase_text(result), encoding="utf-8")
    GAP_LEDGER.write_text(
        "# D298 Gap Ledger Update\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Accepted paths: `{result.get('accepted_path_count', 'UNKNOWN')}`.\n\n"
        f"Material-winner fraction: `{result.get('material_winner_fraction', 'UNKNOWN')}`.\n\n"
        f"Next frontier: `{result.get('next_frontier', 'UNKNOWN')}`.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout D298\n\n" f"Verdict: `{verdict}`.\n\n{explanation}\n", encoding="utf-8")
    NODE_CARD.write_text(
        "# D298 Node 001: Active-Lambda Recovery Reference Distribution\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def profile_evaluate_for_csv(d297: Any, csv_path: Path, label: str, seed: int) -> tuple[dict[str, Any], list[dict[str, Any]], dict[str, Any], dict[str, Any]]:
    mod, names, raw_full, d139a, _observables = d297.setup_model_for_csv(csv_path)
    if len(names) != EXPECTED_NDIM or len(raw_full) != EXPECTED_NDIM:
        raise RuntimeError(f"unexpected active parameter count for {label}: names={len(names)} raw={len(raw_full)}")
    shock_sigmas = sorted(set(d139a.SHOCK_NAME_MAP.values()))
    raw_scale = d297.scale_consistent_truth(raw_full, names, SCALE, shock_sigmas)
    ev_full = d297.evaluate(mod, raw_full)
    ev_scale = d297.evaluate(mod, raw_scale)
    if not ev_scale["finite"]:
        raise RuntimeError(f"nonfinite scale-consistent truth for {label}: {ev_scale.get('error', '')}")

    truth = {
        "label": label,
        "seed": seed,
        "scale": SCALE,
        "full_lprior": ev_full["lprior"],
        "full_llike": ev_full["llike"],
        "full_lprob": ev_full["lprob"],
        "full_finite": ev_full["finite"],
        "scale_lprior": ev_scale["lprior"],
        "scale_llike": ev_scale["llike"],
        "scale_lprob": ev_scale["lprob"],
        "scale_finite": ev_scale["finite"],
        "scale_minus_full_lprob": ev_scale["lprob"] - ev_full["lprob"],
    }

    profile_rows: list[dict[str, Any]] = []
    finite_rows: list[dict[str, Any]] = []
    for param in d297.PROFILE_PARAMS:
        if param not in names:
            continue
        for frac in d297.PROFILE_FRACS:
            raw = d297.profile_vec(raw_scale, names, param, frac)
            ev = d297.evaluate(mod, raw)
            row = {
                "label": label,
                "seed": seed,
                "scale": SCALE,
                "profile": "around_scale_consistent_truth",
                "param": param,
                "frac": frac,
                "value": raw[names.index(param)],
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
            profile_rows.append(row)
            if row["finite"]:
                finite_rows.append(row)
    if not finite_rows:
        raise RuntimeError(f"all profile rows nonfinite for {label}")
    best = max(finite_rows, key=lambda item: float(item["lprob"]))
    winner = {
        "label": label,
        "seed": seed,
        "scale": SCALE,
        "best_param": best["param"],
        "best_frac": best["frac"],
        "best_value": best["value"],
        "best_lprior": best["lprior"],
        "best_llike": best["llike"],
        "best_lprob": best["lprob"],
        "best_minus_scale_truth_lprior": best["lprior_gap_vs_scale_truth"],
        "best_minus_scale_truth_llike": best["llike_gap_vs_scale_truth"],
        "best_minus_scale_truth_lprob": best["lprob_gap_vs_scale_truth"],
        "best_minus_scale_truth_lprob_per_obs": best["lprob_gap_vs_scale_truth_per_obs"],
        "material_winner": float(best["lprob_gap_vs_scale_truth"]) > RECOVERY_GAP_TOL,
        "boundary_winner": float(best["frac"]) in {min(d297.PROFILE_FRACS), max(d297.PROFILE_FRACS)},
    }
    replay_info = {
        "label": label,
        "seed": seed,
        "csv": csv_path,
        "names": names,
        "scale_raw": raw_scale,
        "scale_llike": ev_scale["llike"],
        "winner_raw": d297.profile_vec(raw_scale, names, str(best["param"]), float(best["frac"])),
        "winner_llike": best["llike"],
        "winner_point": f"profile_best_{best['param']}_{best['frac']}",
    }
    try:
        if hasattr(mod, "pool"):
            mod.pool.close()
    except Exception:
        pass
    return truth, profile_rows, winner, replay_info


def frequency_rows(winners: list[dict[str, Any]]) -> list[dict[str, Any]]:
    dims = sorted({str(row["best_param"]) for row in winners})
    out: list[dict[str, Any]] = []
    for dim in dims:
        rows = [row for row in winners if str(row["best_param"]) == dim]
        material = [row for row in rows if bool(row["material_winner"])]
        boundary = [row for row in rows if bool(row["boundary_winner"])]
        out.append(
            {
                "winner_dimension": dim,
                "winner_count": len(rows),
                "material_winner_count": len(material),
                "boundary_winner_count": len(boundary),
                "max_gain": max(float(row["best_minus_scale_truth_lprob"]) for row in rows),
                "mean_gain": float(np.mean([float(row["best_minus_scale_truth_lprob"]) for row in rows])),
            }
        )
    return out


def dynare_spot_replay(d297: Any, mod_text: str, entries: list[tuple[str, str]], replay_infos: list[dict[str, Any]], max_pairs: int) -> list[dict[str, Any]]:
    selected = sorted(replay_infos, key=lambda row: float(row["winner_llike"]) - float(row["scale_llike"]), reverse=True)[:max_pairs]
    rows: list[dict[str, Any]] = []
    for idx, info in enumerate(selected, start=1):
        for point, raw, llike in [
            ("scale_consistent_truth", info["scale_raw"], info["scale_llike"]),
            (info["winner_point"], info["winner_raw"], info["winner_llike"]),
        ]:
            label = f"d298p{idx}_{'scale' if point == 'scale_consistent_truth' else 'winner'}"
            mode_path = LOCAL / f"{label}_mode.mat"
            mod_path = LOCAL / f"{label}.mod"
            d297.write_dynare_mode(mode_path, raw, info["names"], entries, LOCAL_MODE)
            mod_path.write_text(d297.patch_dynare_mod(mod_text, label, Path(info["csv"]).stem, mode_path.stem), encoding="utf-8")
            row = d297.run_dynare_selected(label, mod_path, float(llike))
            row.update(
                {
                    "source_label": info["label"],
                    "seed": info["seed"],
                    "scale": SCALE,
                    "point": point,
                    "synthetic_csv": rel(info["csv"]),
                    "mode_path": rel(mode_path),
                    "mod_path": rel(mod_path),
                }
            )
            rows.append(row)
    return rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-paths", type=int, default=8)
    parser.add_argument("--max-dynare-pairs", type=int, default=2)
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
        "phase": "D298",
        "objective": "active-lambda recovery/profile reference distribution after D297",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "shock_scale": SCALE,
        "recovery_gap_tolerance": RECOVERY_GAP_TOL,
        "parity_tolerance_log_units": PARITY_TOL,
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
        required = [PLAN, D296_SCRIPT, D296_RESULT, D297_SCRIPT, D297_RESULT]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            raise RuntimeError(f"missing required inputs: {missing}")
        d296_result = json.loads(D296_RESULT.read_text(encoding="utf-8"))
        d297_result = json.loads(D297_RESULT.read_text(encoding="utf-8"))
        if d296_result.get("verdict") != "D296_ACTIVE_LAMBDA_SYNTHETIC_PARITY_PASS_RECOVERY_STILL_OPEN":
            raise RuntimeError(f"D296 precondition failed: {d296_result.get('verdict')}")
        if d297_result.get("verdict") != "D297_ACTIVE_LAMBDA_RECOVERY_PROFILE_GEOMETRY_OPEN":
            raise RuntimeError(f"D297 precondition failed: {d297_result.get('verdict')}")

        d296 = configure_d296()
        d297 = configure_d297()
        d296.copy_inputs()
        mod_text = LOCAL_MOD.read_text(encoding="utf-8")
        generator_mod, loaded, names, raw_mode, d139a = d296.setup_active_lambda_model()
        if len(names) != EXPECTED_NDIM or len(raw_mode) != EXPECTED_NDIM or "lamb_cbl" not in names:
            raise RuntimeError(f"active-lambda setup failed: names={len(names)} raw={len(raw_mode)} lamb_cbl={'lamb_cbl' in names}")
        observables = list(generator_mod.observables)
        nobs = int(getattr(loaded, "shape", [186])[0])
        shock_sigma, _mapping_rows = d296.sigma_mapping(generator_mod, raw_mode, names, d139a)
        entries = d297.dynare_estimated_entries(mod_text)

        path_rows: list[dict[str, Any]] = []
        accepted: list[dict[str, Any]] = []
        for seed in DEFAULT_SEEDS:
            if len(accepted) >= args.max_paths:
                break
            label = f"d298s{len(accepted) + 1}"
            try:
                path = d296.simulate_path(generator_mod, raw_mode, shock_sigma, nobs, label, seed, SCALE)
                status = "ACCEPT_FINITE_NONZERO" if path["simulate_all_finite"] and not path["simulate_flags_any"] and path["nonzero"] else "REJECT_NONFINITE_OR_FLAGGED"
                path_rows.append(
                    {
                        "label": label,
                        "seed": seed,
                        "scale": SCALE,
                        "status": status,
                        "simulate_all_finite": path["simulate_all_finite"],
                        "simulate_flags_any": path["simulate_flags_any"],
                        "nonzero": path["nonzero"],
                        "max_abs_resid": path["max_abs_resid"],
                        "max_abs_obs": path["max_abs_obs"],
                        "synthetic_csv": "",
                        "error": "",
                    }
                )
                if status == "ACCEPT_FINITE_NONZERO":
                    csv_path = LOCAL / f"{label}_synthetic.csv"
                    d296.write_synthetic_csv(csv_path, path["obs"], observables, nobs)
                    path_rows[-1]["synthetic_csv"] = rel(csv_path)
                    path_rows[-1]["synthetic_csv_sha256"] = sha256(csv_path)
                    accepted.append({"label": label, "seed": seed, "csv": csv_path})
            except Exception as exc:  # noqa: BLE001
                path_rows.append(
                    {
                        "label": label,
                        "seed": seed,
                        "scale": SCALE,
                        "status": "REJECT_EXCEPTION",
                        "simulate_all_finite": False,
                        "simulate_flags_any": "UNKNOWN",
                        "nonzero": "UNKNOWN",
                        "max_abs_resid": math.nan,
                        "max_abs_obs": math.nan,
                        "synthetic_csv": "",
                        "synthetic_csv_sha256": "",
                        "error": f"{type(exc).__name__}: {exc}",
                    }
                )

        if len(accepted) < 4:
            raise RuntimeError(f"fewer than 4 accepted finite paths: {len(accepted)}")

        truth_rows: list[dict[str, Any]] = []
        profile_rows: list[dict[str, Any]] = []
        winner_rows: list[dict[str, Any]] = []
        replay_infos: list[dict[str, Any]] = []
        for item in accepted:
            truth, profiles, winner, replay_info = profile_evaluate_for_csv(d297, item["csv"], item["label"], item["seed"])
            truth_rows.append(truth)
            profile_rows.extend(profiles)
            winner_rows.append(winner)
            replay_infos.append(replay_info)

        dynare_rows = dynare_spot_replay(d297, mod_text, entries, replay_infos, max_pairs=max(1, args.max_dynare_pairs))
        residuals = [float(row["abs_likelihood_residual"]) for row in dynare_rows if math.isfinite(float(row["abs_likelihood_residual"]))]
        worst_residual = max(residuals) if residuals else math.inf
        replay_pass = all(
            row["lower_level_returncode"] == 0
            and row["lower_level_init_ok"] == "1"
            and float(row["lower_level_info0"]) == 0
            and math.isfinite(float(row["dynare_implied_likelihood"]))
            for row in dynare_rows
        ) and worst_residual <= PARITY_TOL

        accepted_count = len(winner_rows)
        material_count = sum(1 for row in winner_rows if bool(row["material_winner"]))
        boundary_count = sum(1 for row in winner_rows if bool(row["boundary_winner"]))
        material_fraction = material_count / accepted_count if accepted_count else math.nan
        boundary_fraction = boundary_count / accepted_count if accepted_count else math.nan
        max_gain = max(float(row["best_minus_scale_truth_lprob"]) for row in winner_rows)
        mean_gain = float(np.mean([float(row["best_minus_scale_truth_lprob"]) for row in winner_rows]))
        median_gain = float(np.median([float(row["best_minus_scale_truth_lprob"]) for row in winner_rows]))
        winner_dimensions = sorted({str(row["best_param"]) for row in winner_rows})
        lower_sigma_winners = sum(1 for row in winner_rows if str(row["best_param"]).startswith("sig_") and float(row["best_frac"]) < 0.0)

        class_row = {
            "accepted_path_count": accepted_count,
            "material_winner_count": material_count,
            "material_winner_fraction": material_fraction,
            "boundary_winner_count": boundary_count,
            "boundary_winner_fraction": boundary_fraction,
            "max_profile_best_minus_scale_truth_lprob": max_gain,
            "mean_profile_best_minus_scale_truth_lprob": mean_gain,
            "median_profile_best_minus_scale_truth_lprob": median_gain,
            "winner_dimensions": ",".join(winner_dimensions),
            "lower_sigma_winner_count": lower_sigma_winners,
            "selected_dynare_replay_pass": replay_pass,
            "worst_abs_likelihood_residual": worst_residual,
            "recovery_gap_tolerance": RECOVERY_GAP_TOL,
        }

        write_tsv(
            PATH_TSV,
            path_rows,
            ["label", "seed", "scale", "status", "simulate_all_finite", "simulate_flags_any", "nonzero", "max_abs_resid", "max_abs_obs", "synthetic_csv", "synthetic_csv_sha256", "error"],
        )
        write_tsv(TRUTH_TSV, truth_rows, list(truth_rows[0].keys()))
        write_tsv(
            PROFILE_TSV,
            profile_rows,
            ["label", "seed", "scale", "profile", "param", "frac", "value", "lprior", "llike", "lprob", "finite", "lprior_gap_vs_scale_truth", "llike_gap_vs_scale_truth", "lprob_gap_vs_scale_truth", "lprob_gap_vs_scale_truth_per_obs", "error"],
        )
        write_tsv(
            WINNER_TSV,
            winner_rows,
            ["label", "seed", "scale", "best_param", "best_frac", "best_value", "best_lprior", "best_llike", "best_lprob", "best_minus_scale_truth_lprior", "best_minus_scale_truth_llike", "best_minus_scale_truth_lprob", "best_minus_scale_truth_lprob_per_obs", "material_winner", "boundary_winner"],
        )
        write_tsv(FREQ_TSV, frequency_rows(winner_rows), ["winner_dimension", "winner_count", "material_winner_count", "boundary_winner_count", "max_gain", "mean_gain"])
        write_tsv(
            DYNA_TSV,
            dynare_rows,
            ["source_label", "seed", "scale", "point", "label", "parser_returncode", "parser_seconds", "dynare_returncode", "dynare_seconds", "lower_level_returncode", "lower_level_seconds", "lower_level_init_ok", "lower_level_xparam_len", "lower_level_info0", "lower_level_direct_logpost", "lower_level_prior_logdensity", "dynare_implied_likelihood", "pydsge_llike", "pydsge_minus_dynare_likelihood", "abs_likelihood_residual", "synthetic_csv", "mode_path", "mod_path", "stdout_log", "stderr_log", "lower_level_stdout_log", "lower_level_stderr_log"],
        )
        write_tsv(CLASS_TSV, [class_row], list(class_row.keys()))

        if not replay_pass:
            verdict = "D298_ACTIVE_LAMBDA_REFERENCE_DISTRIBUTION_BLOCKED"
            explanation = f"Selected Dynare spot replay failed or exceeded tolerance; worst residual {worst_residual:.6g}."
            next_frontier = "repair D298 selected Dynare replay before interpreting reference distribution"
            exit_code = 1
        elif material_fraction > 0.5:
            verdict = "D298_ACTIVE_LAMBDA_REFERENCE_DISTRIBUTION_SYSTEMATIC_PROFILE_WINNERS"
            explanation = (
                f"Across {accepted_count} accepted active-lambda synthetic paths, {material_count} have bounded profile winners above {RECOVERY_GAP_TOL} log units "
                f"(fraction {material_fraction:.3f}). Max gain is {max_gain:.6g}; winner dimensions are {', '.join(winner_dimensions)}. "
                f"{boundary_count} winners sit on the profile-grid boundary. Selected Dynare replay passes with worst residual {worst_residual:.3g}."
            )
            next_frontier = "treat selected-surface recovery as a systematic profile-geometry blocker; decide between longer-sample recovery, posterior validation, or surface revision"
            exit_code = 0
        else:
            verdict = "D298_ACTIVE_LAMBDA_REFERENCE_DISTRIBUTION_NO_SYSTEMATIC_WINNER"
            explanation = (
                f"Across {accepted_count} accepted active-lambda synthetic paths, only {material_count} have bounded profile winners above {RECOVERY_GAP_TOL} log units "
                f"(fraction {material_fraction:.3f}). Selected Dynare replay passes with worst residual {worst_residual:.3g}."
            )
            next_frontier = "upgrade to longer active-lambda known-truth or posterior validation if committee requires recovery evidence"
            exit_code = 0

        result.update(
            {
                "verdict": verdict,
                "verdict_explanation": explanation,
                "accepted_path_count": accepted_count,
                "material_winner_count": material_count,
                "material_winner_fraction": material_fraction,
                "boundary_winner_count": boundary_count,
                "boundary_winner_fraction": boundary_fraction,
                "max_profile_best_minus_scale_truth_lprob": max_gain,
                "mean_profile_best_minus_scale_truth_lprob": mean_gain,
                "median_profile_best_minus_scale_truth_lprob": median_gain,
                "winner_dimensions": winner_dimensions,
                "lower_sigma_winner_count": lower_sigma_winners,
                "selected_dynare_replay_pass": replay_pass,
                "worst_abs_likelihood_residual": worst_residual,
                "artifacts": {
                    "manifest": rel(MANIFEST_JSON),
                    "generated_paths": rel(PATH_TSV),
                    "truth_evaluations": rel(TRUTH_TSV),
                    "profile_grid": rel(PROFILE_TSV),
                    "profile_winners": rel(WINNER_TSV),
                    "winner_frequency": rel(FREQ_TSV),
                    "selected_dynare_spot_replay": rel(DYNA_TSV),
                    "classification": rel(CLASS_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "senior_pi_readout": rel(SENIOR_READOUT),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d296_result_sha256": sha256(D296_RESULT),
                    "d297_result_sha256": sha256(D297_RESULT),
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
                    "phase": "D298",
                    "git_commit": result["git_commit"],
                    "plan": rel(PLAN),
                    "d296_result": rel(D296_RESULT),
                    "d297_result": rel(D297_RESULT),
                    "max_paths": args.max_paths,
                    "max_dynare_pairs": args.max_dynare_pairs,
                    "shock_scale": SCALE,
                    "profile_fracs": d297.PROFILE_FRACS,
                    "profile_params": d297.PROFILE_PARAMS,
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
                "verdict": "D298_ACTIVE_LAMBDA_REFERENCE_DISTRIBUTION_BLOCKED",
                "error_type": type(exc).__name__,
                "error": str(exc),
                "traceback_tail": traceback.format_exc().splitlines()[-80:],
                "verdict_explanation": "D298 blocked before completing active-lambda recovery reference distribution.",
                "next_frontier": "repair D298 setup/runtime before interpreting active-lambda recovery frequency",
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
