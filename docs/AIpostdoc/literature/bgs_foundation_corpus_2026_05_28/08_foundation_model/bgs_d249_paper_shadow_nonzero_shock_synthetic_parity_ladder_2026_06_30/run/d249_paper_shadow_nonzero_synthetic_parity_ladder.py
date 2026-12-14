#!/usr/bin/env python3
"""D249 nonzero-shock synthetic parity ladder for D246 paper-shadow."""

from __future__ import annotations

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

D248_SCRIPT = BASE / "bgs_d248_paper_shadow_zero_shock_synthetic_known_truth_preflight_2026_06_30/run/d248_paper_shadow_zero_shock_synthetic_preflight.py"
D247_RESULT = BASE / "bgs_d247_paper_shadow_candidate_comparison_and_promotion_gate_2026_06_30/run/d247_comparison_result.json"
D248_RESULT = BASE / "bgs_d248_paper_shadow_zero_shock_synthetic_known_truth_preflight_2026_06_30/run/d248_zero_shock_synthetic_result.json"
D246 = BASE / "bgs_d246_paper_shadow_omission_bounded_runtime_preflight_2026_06_30"
D246_YAML = D246 / "local_inputs/bgs_rnk_exo_l68a_d246_paper_shadow_omission.yaml"
D246_MODE = D246 / "local_inputs/d246_paper_shadow_mode.mat"
D246_MOD = D246 / "local_inputs/d246_paper_shadow_omission_runtime.mod"
PLAN = ROOT / "docs/plans/bgs_d249_paper_shadow_nonzero_shock_synthetic_parity_ladder_plan_2026_06_30.md"
PROBE = RUN / "d249_simulate_probe.py"

SYNTH_YAML = LOCAL / "bgs_rnk_exo_l68a_d249_paper_shadow_copy.yaml"
SYNTH_MODE = LOCAL / "d249_paper_shadow_true_mode.mat"
RESULT_JSON = RUN / "d249_nonzero_synthetic_parity_result.json"
SCALE_TSV = RUN / "d249_scale_attempts.tsv"
SHOCK_TSV = RUN / "d249_shock_sigma_mapping_and_draws.tsv"
OBS_TSV = RUN / "d249_observable_summary.tsv"
R_TSV = RUN / "d249_measurement_covariance_contract.tsv"
PYDSGE_TSV = RUN / "d249_pydsge_nonzero_fixed_R_accounting.tsv"
DYNA_TSV = RUN / "d249_dynare_nonzero_replay.tsv"
SUMMARY_TSV = RUN / "d249_nonzero_synthetic_parity_summary.tsv"
PHASE_RESULT = PKG / "d249_phase_result.md"
GAP_LEDGER = PKG / "d249_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d249.md"
NODE_CARD = NODE_DIR / "d249_node_001_nonzero_synthetic_parity.md"

OBSERVABLES = [
    "GDP",
    "Cons",
    "Inv",
    "Lab",
    "Infl",
    "Wage",
    "FFR",
    "CB_Bonds_10Y",
    "CBL",
    "CB_Loans",
    "GZSpread",
]
SEEDS = [24901, 24902]
SHOCK_SCALE_LADDER = [0.15, 0.10, 0.05, 0.02, 0.01]
PARITY_TOL = 1.0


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
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    return proc.stdout.strip() or "UNKNOWN"


def run_logged(cmd: list[str], label: str, timeout_seconds: int, cwd: Path) -> tuple[int, float]:
    LOGS.mkdir(parents=True, exist_ok=True)
    started = time.time()
    try:
        proc = subprocess.run(cmd, cwd=str(cwd), capture_output=True, text=True, timeout=timeout_seconds, check=False)
        (LOGS / f"{label}_stdout.log").write_text(proc.stdout, encoding="utf-8")
        (LOGS / f"{label}_stderr.log").write_text(proc.stderr, encoding="utf-8")
        return proc.returncode, time.time() - started
    except subprocess.TimeoutExpired as exc:
        stdout = exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        stderr = exc.stderr.decode() if isinstance(exc.stderr, bytes) else (exc.stderr or "")
        (LOGS / f"{label}_stdout.log").write_text(stdout, encoding="utf-8")
        (LOGS / f"{label}_stderr.log").write_text(stderr + "\nTIMEOUT_EXPIRED\n", encoding="utf-8")
        return 124, time.time() - started


def configure_d248(d248: Any) -> None:
    d248.LOCAL = LOCAL
    d248.RUN = RUN
    d248.LOGS = LOGS
    d248.SYNTH_YAML = SYNTH_YAML
    d248.SYNTH_MODE = SYNTH_MODE


def evaluate(mod: Any, raw: np.ndarray, label: str) -> dict[str, Any]:
    lprior = float(mod.lprior(raw))
    llike = float(mod.llike(raw, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
    lprob = float(mod.lprob(raw, linear=True, verbose=False, lprob_seed="set"))
    return {
        "label": label,
        "pydsge_lprior": lprior,
        "pydsge_llike": llike,
        "pydsge_raw_lprob": lprob,
        "finite": bool(np.isfinite([lprior, llike, lprob]).all()),
    }


def finite_simulation_for_seed(seed: int, nobs: int) -> tuple[float | None, dict[str, Any] | None, list[dict[str, Any]]]:
    attempt_rows: list[dict[str, Any]] = []
    for scale in SHOCK_SCALE_LADDER:
        label = f"d249_seed{seed}_scale{scale:g}".replace(".", "p")
        out_npz = LOCAL / f"{label}_probe_arrays.npz"
        out_json = LOCAL / f"{label}_probe_result.json"
        rc, seconds = run_logged(
            [sys.executable, str(PROBE), str(seed), str(nobs), str(scale), str(out_npz), str(out_json)],
            f"{label}_simulate_probe",
            360,
            ROOT,
        )
        if out_json.exists():
            probe = json.loads(out_json.read_text(encoding="utf-8"))
        else:
            probe = {
                "seed": seed,
                "scale": scale,
                "status": "REJECT_CRASH_NO_JSON",
                "finite": False,
                "flag_any": "UNKNOWN",
                "nonzero": "UNKNOWN",
                "max_abs_resid": math.nan,
                "max_abs_obs": math.nan,
                "error_type": "PROCESS_EXIT",
                "error": f"returncode={rc}",
            }
        attempt_rows.append(
            {
                "seed": seed,
                "scale": scale,
                "status": probe.get("status", "UNKNOWN"),
                "finite": probe.get("finite", False),
                "flag_any": probe.get("flag_any", "UNKNOWN"),
                "nonzero": probe.get("nonzero", "UNKNOWN"),
                "max_abs_resid": probe.get("max_abs_resid", math.nan),
                "max_abs_obs": probe.get("max_abs_obs", math.nan),
                "error_type": probe.get("error_type", ""),
                "error": probe.get("error", ""),
                "returncode": rc,
                "seconds": round(seconds, 3),
                "npz_path": rel(out_npz),
                "json_path": rel(out_json),
            }
        )
        if rc == 0 and probe.get("status") == "ACCEPT_FINITE_NONZERO" and out_npz.exists():
            return scale, {"npz": out_npz, "json": out_json, "probe": probe}, attempt_rows
    return None, None, attempt_rows


def patch_dynare_mod(d248: Any, source_text: str, data_stem: str, mode_stem: str, nobs: int) -> str:
    return (
        "// D249 nonzero-shock synthetic replay for D246 paper-shadow candidate.\n"
        "// Package-local bounded no-MCMC objective replay.\n"
        + d248.patch_dynare_mod(source_text, data_stem=data_stem, mode_stem=mode_stem, nobs=nobs)
    )


def write_markdown(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    worst = result.get("worst_abs_likelihood_residual", math.nan)
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D249 Phase Result: Paper-Shadow Nonzero Synthetic Parity",
                "",
                "Date: 2026-06-30",
                "",
                f"Verdict: `{verdict}`",
                "",
                f"Worst absolute pydsge-Dynare likelihood residual: `{worst}`.",
                "",
                result.get("interpretation", ""),
                "",
                "Nonclaims: no publication-grade synthetic recovery, no posterior/MCMC validity, no final candidate decision, no exact OBC, no effect-size validation, no independent regeneration pipeline, no paper-error accusation, and no committee-ready final report.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D249 Gap Ledger Update",
                "",
                result.get("gap_ledger_text", f"D249 verdict `{verdict}`."),
                "",
                f"Next frontier: `{result.get('next_frontier', 'UNKNOWN')}`.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(["# Senior-PI Readout: D249", "", result.get("senior_pi_readout", ""), ""]),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "\n".join(
            [
                "# D249 Node 001: Nonzero Synthetic Parity For D246",
                "",
                "Question: does the promoted D246 paper-shadow candidate preserve same-object likelihood parity on nonzero synthetic paths?",
                "",
                f"Verdict: `{verdict}`.",
                "",
                f"Evidence: `{rel(RESULT_JSON)}`.",
                "",
            ]
        ),
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D249",
        "objective": "nonzero-shock synthetic parity ladder for D246 paper-shadow",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "seeds": SEEDS,
        "shock_scale_ladder": SHOCK_SCALE_LADDER,
        "parity_tolerance_log_units": PARITY_TOL,
        "nonclaims": [
            "no_publication_grade_synthetic_recovery",
            "no_posterior_mcmc_validity",
            "no_final_candidate_decision",
            "no_exact_obc",
            "no_effect_size_validation",
            "no_independent_regeneration_pipeline",
            "no_paper_error_accusation",
            "no_committee_ready_final_report",
        ],
    }
    try:
        required = [PLAN, D248_SCRIPT, D247_RESULT, D248_RESULT, D246_YAML, D246_MODE, D246_MOD, PROBE]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result.update(
                {
                    "verdict": "D249_BLOCKED_MISSING_REQUIRED_INPUTS",
                    "missing": missing,
                    "interpretation": "D249 did not run because required inputs were missing.",
                    "next_frontier": "restore missing D247/D248/D246/D249 inputs",
                    "gap_ledger_text": "D249 blocked before narrowing the synthetic known-truth blocker.",
                    "senior_pi_readout": "D249 blocked before runtime because required inputs were missing.",
                }
            )
            return 1
        d247 = json.loads(D247_RESULT.read_text(encoding="utf-8"))
        d248_result = json.loads(D248_RESULT.read_text(encoding="utf-8"))
        if not d247.get("promoted") or d248_result.get("verdict") != "D248_D246_ZERO_SHOCK_SYNTHETIC_PREFLIGHT_PASS_WITH_LIMITS":
            result.update(
                {
                    "verdict": "D249_BLOCKED_D247_OR_D248_GATE_NOT_PASSED",
                    "d247_verdict": d247.get("verdict"),
                    "d248_verdict": d248_result.get("verdict"),
                    "interpretation": "D249 did not run because the D247/D248 preconditions were not satisfied.",
                    "next_frontier": "repair D247 promotion or D248 zero-shock preflight first",
                    "gap_ledger_text": "D249 blocked before narrowing the synthetic known-truth blocker.",
                    "senior_pi_readout": "D249 blocked before runtime because D247 or D248 did not pass.",
                }
            )
            return 1

        d248 = load_module(D248_SCRIPT, "d249_d248")
        configure_d248(d248)
        shutil.copy2(D246_YAML, SYNTH_YAML)
        shutil.copy2(D246_MODE, SYNTH_MODE)
        mod_eval, loaded, prior_names, raw_mode, _d139a = d248.setup_d246_model()
        nobs = int(getattr(loaded, "shape", [186])[0])
        d246_mod_text = D246_MOD.read_text(encoding="utf-8")
        _fixed_R, r_rows = d248.set_fixed_R_from_dynare(mod_eval, d246_mod_text)
        write_tsv(R_TSV, r_rows, ["observable", "default_R_diag", "fixed_R_diag", "dynare_stderr", "source"])

        scale_rows: list[dict[str, Any]] = []
        shock_rows: list[dict[str, Any]] = []
        obs_rows: list[dict[str, Any]] = []
        pydsge_rows: list[dict[str, Any]] = []
        dynare_rows: list[dict[str, Any]] = []
        summary_rows: list[dict[str, Any]] = []
        accepted_hashes: dict[str, str] = {}

        for run_index, seed in enumerate(SEEDS, start=1):
            selected_scale, accepted, attempts = finite_simulation_for_seed(seed, nobs)
            scale_rows.extend(attempts)
            if accepted is None or selected_scale is None:
                summary_rows.append(
                    {
                        "seed": seed,
                        "selected_scale": "NONE",
                        "simulate_flags_any": "UNKNOWN",
                        "simulate_all_finite": False,
                        "pydsge_llike": math.nan,
                        "dynare_implied_likelihood": math.nan,
                        "abs_likelihood_residual": math.nan,
                        "status": "NO_ACCEPTED_NONZERO_PATH",
                    }
                )
                continue
            arrays = np.load(accepted["npz"], allow_pickle=True)
            resid = np.asarray(arrays["resid"], dtype=float)
            sim_arr = np.asarray(arrays["sim"], dtype=float)
            obs_arr = np.asarray(arrays["obs"], dtype=float)
            flags = np.asarray(arrays["flags"])
            mapping_json = str(np.asarray(arrays["mapping"], dtype=object).reshape(-1)[0])
            mapping_rows = json.loads(mapping_json)
            for idx, row in enumerate(mapping_rows):
                values = resid[0, :, idx]
                shock_rows.append(
                    {
                        "seed": seed,
                        "selected_scale": selected_scale,
                        "shock": row["shock"],
                        "sigma_parameter": row["sigma_parameter"],
                        "sigma_value": row["sigma_value"],
                        "draw_mean": float(np.mean(values)),
                        "draw_std": float(np.std(values)),
                        "draw_min": float(np.min(values)),
                        "draw_max": float(np.max(values)),
                    }
                )
            label = f"d249s{run_index}"
            synth_csv = LOCAL / f"{label}_synthetic.csv"
            dynare_csv_obs = np.vstack([obs_arr[0, :1, :], obs_arr[0]])
            synth_dates = pd.period_range("1973Q1", periods=nobs + 1, freq="Q").astype(str)
            synth_df = pd.DataFrame(dynare_csv_obs, columns=OBSERVABLES)
            synth_df.insert(0, "date", synth_dates)
            synth_df.to_csv(synth_csv, index=False)
            accepted_hashes[f"{label}_synthetic_csv_sha256"] = sha256(synth_csv)
            for idx, obs in enumerate(OBSERVABLES):
                values = obs_arr[0, :, idx]
                obs_rows.append(
                    {
                        "seed": seed,
                        "selected_scale": selected_scale,
                        "observable": obs,
                        "mean": float(np.mean(values)),
                        "std": float(np.std(values)),
                        "min": float(np.min(values)),
                        "max": float(np.max(values)),
                        "all_finite": bool(np.isfinite(values).all()),
                    }
                )

            synthetic_data = pd.DataFrame(obs_arr[0], columns=OBSERVABLES)
            synthetic_data.index = mod_eval.data.index[:nobs]
            loaded_synth = mod_eval.load_data(
                synthetic_data,
                start=str(synthetic_data.index[0].date()),
                end=str(synthetic_data.index[-1].date()),
            )
            mod_eval.prep_estim(N=350, seed=0, verbose=False, linear=True)
            d248.set_fixed_R_from_dynare(mod_eval, d246_mod_text)
            pydsge_row = evaluate(mod_eval, raw_mode, f"{label}_true_fixed_R")
            pydsge_row.update(
                {
                    "seed": seed,
                    "selected_scale": selected_scale,
                    "loaded_rows": int(getattr(loaded_synth, "shape", [0])[0]),
                    "simulate_flags_any": bool(flags.any()),
                    "simulate_all_finite": bool(np.isfinite(sim_arr).all() and np.isfinite(obs_arr).all()),
                }
            )
            pydsge_rows.append(pydsge_row)

            mod_path = LOCAL / f"{label}.mod"
            mod_path.write_text(patch_dynare_mod(d248, d246_mod_text, synth_csv.stem, SYNTH_MODE.stem, nobs), encoding="utf-8")
            drow = d248.run_dynare(label, mod_path, float(pydsge_row["pydsge_llike"]))
            drow.update({"seed": seed, "selected_scale": selected_scale, "synthetic_csv": rel(synth_csv), "mod_path": rel(mod_path)})
            dynare_rows.append(drow)
            summary_rows.append(
                {
                    "seed": seed,
                    "selected_scale": selected_scale,
                    "simulate_flags_any": bool(flags.any()),
                    "simulate_all_finite": bool(np.isfinite(sim_arr).all() and np.isfinite(obs_arr).all()),
                    "pydsge_llike": pydsge_row["pydsge_llike"],
                    "dynare_implied_likelihood": drow["dynare_implied_likelihood"],
                    "abs_likelihood_residual": drow["abs_likelihood_residual"],
                    "status": "EVALUATED",
                }
            )

        write_tsv(SCALE_TSV, scale_rows, ["seed", "scale", "status", "finite", "flag_any", "nonzero", "max_abs_resid", "max_abs_obs", "error_type", "error", "returncode", "seconds", "npz_path", "json_path"])
        write_tsv(SHOCK_TSV, shock_rows, ["seed", "selected_scale", "shock", "sigma_parameter", "sigma_value", "draw_mean", "draw_std", "draw_min", "draw_max"])
        write_tsv(OBS_TSV, obs_rows, ["seed", "selected_scale", "observable", "mean", "std", "min", "max", "all_finite"])
        write_tsv(PYDSGE_TSV, pydsge_rows, ["seed", "selected_scale", "label", "loaded_rows", "pydsge_lprior", "pydsge_llike", "pydsge_raw_lprob", "finite", "simulate_flags_any", "simulate_all_finite"])
        write_tsv(
            DYNA_TSV,
            dynare_rows,
            [
                "seed",
                "selected_scale",
                "label",
                "parser_returncode",
                "parser_seconds",
                "dynare_returncode",
                "dynare_seconds",
                "dynare_initial_log_posterior_or_likelihood",
                "prior_definition_exists",
                "dynare_prior_returncode",
                "dynare_prior_seconds",
                "dynare_prior_dim",
                "dynare_prior_logdensity",
                "dynare_prior_info",
                "dynare_prior_status",
                "dynare_implied_likelihood",
                "pydsge_llike",
                "pydsge_minus_dynare_likelihood",
                "abs_likelihood_residual",
                "synthetic_csv",
                "mod_path",
                "stdout_log",
                "stderr_log",
            ],
        )
        write_tsv(SUMMARY_TSV, summary_rows, ["seed", "selected_scale", "simulate_flags_any", "simulate_all_finite", "pydsge_llike", "dynare_implied_likelihood", "abs_likelihood_residual", "status"])

        accepted_count = sum(1 for row in summary_rows if row["status"] == "EVALUATED")
        generation_pass = accepted_count == len(SEEDS) and all(bool(row["simulate_all_finite"]) and not bool(row["simulate_flags_any"]) for row in summary_rows)
        pydsge_pass = accepted_count == len(SEEDS) and all(bool(row["finite"]) for row in pydsge_rows)
        dynare_pass = accepted_count == len(SEEDS) and all(row["parser_returncode"] == 0 and row["dynare_prior_status"] == "OK" and math.isfinite(float(row["dynare_implied_likelihood"])) for row in dynare_rows)
        residuals = [float(row["abs_likelihood_residual"]) for row in summary_rows if row["status"] == "EVALUATED"]
        worst_residual = max(residuals) if residuals else math.nan
        parity_pass = bool(math.isfinite(worst_residual) and worst_residual <= PARITY_TOL)
        if not generation_pass:
            verdict = "D249_BLOCKED_NONZERO_SIMULATION"
            interpretation = "D249 could not obtain the required two finite nonzero D246 synthetic paths."
            next_frontier = "localize failed D246 nonzero simulation scale/path before posterior or recovery validation"
            exit_code = 1
        elif not pydsge_pass:
            verdict = "D249_BLOCKED_PYDSGE_EVALUATION"
            interpretation = "D249 generated nonzero paths but pydsge fixed-R evaluation was nonfinite."
            next_frontier = "repair pydsge fixed-R synthetic evaluation"
            exit_code = 1
        elif not dynare_pass:
            verdict = "D249_BLOCKED_DYNARE_REPLAY"
            interpretation = "D249 generated and evaluated nonzero paths in pydsge but Dynare replay or prior extraction blocked."
            next_frontier = "repair D249 Dynare replay/prior extraction"
            exit_code = 1
        elif not parity_pass:
            verdict = "D249_NONZERO_SYNTHETIC_PARITY_FAIL"
            interpretation = "D249 generated nonzero paths but pydsge-Dynare same-object likelihood parity failed."
            next_frontier = "audit D249 data window, fixed-R contract, and Dynare observable constants"
            exit_code = 2
        else:
            verdict = "D249_D246_NONZERO_SYNTHETIC_PARITY_PASS_RECOVERY_STILL_OPEN"
            interpretation = "D249 generated two finite nonzero D246 synthetic paths and replayed them in Dynare with bridge-scale likelihood parity."
            next_frontier = "run D246 synthetic recovery or accepted equivalent-validation ladder before posterior/MCMC claims"
            exit_code = 0

        result.update(
            {
                "verdict": verdict,
                "interpretation": interpretation,
                "nobs": nobs,
                "accepted_count": accepted_count,
                "generation_pass": generation_pass,
                "pydsge_pass": pydsge_pass,
                "dynare_pass": dynare_pass,
                "parity_pass": parity_pass,
                "worst_abs_likelihood_residual": worst_residual,
                "selected_scales": {str(row["seed"]): row.get("selected_scale") for row in summary_rows},
                "summary_rows": summary_rows,
                "artifacts": {
                    "scale_attempts": rel(SCALE_TSV),
                    "shock_sigma_mapping_and_draws": rel(SHOCK_TSV),
                    "observable_summary": rel(OBS_TSV),
                    "measurement_covariance_contract": rel(R_TSV),
                    "pydsge_accounting": rel(PYDSGE_TSV),
                    "dynare_accounting": rel(DYNA_TSV),
                    "summary": rel(SUMMARY_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "senior_pi_readout": rel(SENIOR_READOUT),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d246_yaml_sha256": sha256(D246_YAML),
                    "d246_mode_sha256": sha256(D246_MODE),
                    "d246_mod_sha256": sha256(D246_MOD),
                    **accepted_hashes,
                },
                "next_frontier": next_frontier,
                "gap_ledger_text": (
                    f"D249 verdict `{verdict}`. The independent synthetic/known-truth blocker is narrowed for D246 only if the pass verdict holds; it remains open for recovery/posterior or accepted-equivalent validation."
                ),
                "senior_pi_readout": (
                    f"{interpretation} This is the nonzero parity rung for the promoted D246 paper-shadow candidate. It does not close the committee-submission package because recovery/posterior validation and the other blocker families remain open."
                ),
            }
        )
        return exit_code
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D249_BLOCKED_PYDSGE_EVALUATION",
                "error_type": type(exc).__name__,
                "error": str(exc),
                "traceback_tail": traceback.format_exc().splitlines()[-40:],
                "interpretation": "D249 blocked before completing nonzero synthetic parity.",
                "next_frontier": "repair D249 setup/runtime before interpreting synthetic validation",
                "gap_ledger_text": "D249 blocked before narrowing the synthetic known-truth blocker.",
                "senior_pi_readout": "D249 blocked before completing the nonzero synthetic parity ladder.",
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
