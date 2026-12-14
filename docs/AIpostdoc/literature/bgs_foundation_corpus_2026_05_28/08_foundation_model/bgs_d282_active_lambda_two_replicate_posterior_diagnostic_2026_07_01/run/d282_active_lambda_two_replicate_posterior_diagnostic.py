#!/usr/bin/env python3
"""D282 bounded two-replicate active-lambda posterior diagnostic."""

from __future__ import annotations

import argparse
import csv
import hashlib
import importlib.util
import json
import math
import multiprocessing as mp
import os
import platform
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
OUTPUT = RUN / "output"
NODE_DIR = PKG / "node_cards"

D281_SCRIPT = BASE / "bgs_d281_active_lambda_posterior_mechanics_preflight_2026_07_01/run/d281_active_lambda_posterior_mechanics_preflight.py"
D279 = BASE / "bgs_d279_paper_shadow_active_lambda_runtime_preflight_2026_07_01"
D280 = BASE / "bgs_d280_active_lambda_clean_dynare_objective_extraction_2026_07_01"
D281 = BASE / "bgs_d281_active_lambda_posterior_mechanics_preflight_2026_07_01"
D279_YAML = D279 / "local_inputs/bgs_rnk_exo_l68a_d279_paper_shadow_active_lambda.yaml"
D279_DATA = D279 / "local_inputs/BGS_est_data_d279_b16.csv"
D279_MODE = D279 / "local_inputs/d279_paper_shadow_active_lambda_mode.mat"
D279_MOD = D279 / "local_inputs/d279_paper_shadow_active_lambda_runtime.mod"
D279_RESULT = D279 / "run/d279_paper_shadow_active_lambda_result.json"
D280_RESULT = D280 / "run/d280_active_lambda_clean_dynare_objective_result.json"
D281_RESULT = D281 / "run/d281_active_lambda_posterior_mechanics_result.json"
PLAN = ROOT / "docs/plans/bgs_d282_active_lambda_two_replicate_posterior_diagnostic_plan_2026_07_01.md"

LOCAL_YAML = LOCAL / "bgs_rnk_exo_l68a_d282_active_lambda_copy.yaml"
LOCAL_DATA = LOCAL / "BGS_est_data_d282_b16.csv"
LOCAL_MODE = LOCAL / "d282_active_lambda_mode.mat"

RESULT_JSON = RUN / "d282_active_lambda_two_replicate_posterior_result.json"
STARTS_TSV = RUN / "d282_finite_starts.tsv"
REPLICATE_TSV = RUN / "d282_replicate_summary.tsv"
PARAM_TSV = RUN / "d282_parameter_summary.tsv"
WATCHED_TSV = RUN / "d282_watched_parameter_spread.tsv"
LAMBDA_TSV = RUN / "d282_lambda_boundary_by_replicate.tsv"
PHASE_RESULT = PKG / "d282_phase_result.md"
GAP_LEDGER = PKG / "d282_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d282.md"
NODE_CARD = NODE_DIR / "d282_node_001_active_lambda_two_replicate_posterior.md"

EXPECTED_NDIM = 46
PASS_MIN_ACCEPTANCE = 0.05
BEST_LOG_PROB_SPREAD_MAX = 10.0
WATCHED_MEDIAN_SPREAD_MAX = 2.5
LAMBDA_MEDIAN_MIN = 0.02
LAMBDA_Q95_MIN = 0.05
WATCHED_PARAMETERS = [
    "lamb_cbl",
    "phi_y",
    "LEV",
    "theta",
    "pac",
    "sig_lk",
    "sig_cbl",
    "sig_qe_b",
    "sig_qe_k",
    "rho_lk",
    "rho_cbl",
    "phi_sprd",
]
GLOBAL_MOD: Any | None = None


def install_global_mod(mod: Any) -> None:
    global GLOBAL_MOD
    GLOBAL_MOD = mod


def pool_lprob(point: np.ndarray) -> float:
    if GLOBAL_MOD is None:
        raise RuntimeError("GLOBAL_MOD is not installed")
    return float(GLOBAL_MOD.lprob(point, linear=True, verbose=False, lprob_seed="set"))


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
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), check=False, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    return proc.stdout.strip() or "UNKNOWN"


def rough_integrated_time(values: np.ndarray, max_lag: int | None = None) -> float:
    values = np.asarray(values, dtype=float)
    if values.ndim != 2:
        return math.nan
    n_steps, n_walkers = values.shape
    if n_steps < 8 or n_walkers < 2:
        return math.nan
    max_lag = min(max_lag or (n_steps // 2), n_steps - 2)
    centered = values - np.nanmean(values, axis=0, keepdims=True)
    var0 = np.nanmean(centered * centered)
    if not math.isfinite(var0) or var0 <= 0:
        return math.nan
    rho_sum = 0.0
    for lag in range(1, max_lag + 1):
        cov = np.nanmean(centered[:-lag, :] * centered[lag:, :])
        rho = float(cov / var0)
        if not math.isfinite(rho) or rho <= 0.0:
            break
        rho_sum += rho
    return float(max(1.0 + 2.0 * rho_sum, 1.0))


def prepare_local_inputs() -> None:
    LOCAL.mkdir(parents=True, exist_ok=True)
    shutil.copy2(D279_YAML, LOCAL_YAML)
    shutil.copy2(D279_DATA, LOCAL_DATA)
    shutil.copy2(D279_MODE, LOCAL_MODE)


def setup_active_lambda_model() -> tuple[Any, Any, list[str], np.ndarray]:
    d281 = load_module(D281_SCRIPT, "d282_d281")
    d281.D279_YAML = LOCAL_YAML
    d281.D279_DATA = LOCAL_DATA
    d281.D279_MODE = LOCAL_MODE
    d281.D279_MOD = D279_MOD
    d281.RUN = RUN
    d281.LOCAL = LOCAL
    d281.OUTPUT = OUTPUT
    d281.NODE_DIR = NODE_DIR
    mod, loaded, names, raw_mode, _d139a = d281.setup_active_lambda_model()
    return mod, loaded, names, raw_mode


def support_adjust(vec: np.ndarray, names: list[str]) -> np.ndarray:
    out = vec.copy()
    for idx, name in enumerate(names):
        if name.startswith("sig") or name == "lamb_cbl":
            out[idx] = max(float(out[idx]), 1e-8)
        if name.startswith("rho") or name in {"h", "i_p", "i_w", "zeta_p", "zeta_w"}:
            out[idx] = min(max(float(out[idx]), 0.011), 0.989)
    return out


def finite_starts(
    mod: Any,
    names: list[str],
    center: np.ndarray,
    walkers: int,
    radius: float,
    seed: int,
    max_attempts: int,
) -> tuple[np.ndarray, list[dict[str, Any]]]:
    rng = np.random.default_rng(seed)
    starts: list[np.ndarray] = []
    rows: list[dict[str, Any]] = []
    scales = np.maximum(np.abs(center), 0.1) * radius
    attempts = 0
    while len(starts) < walkers and attempts < max_attempts:
        attempts += 1
        proposal = support_adjust(center + rng.normal(0.0, scales, size=center.shape), names)
        try:
            value = float(mod.lprob(proposal, linear=True, verbose=False, lprob_seed="set"))
            finite = math.isfinite(value)
            error = ""
        except Exception as exc:  # noqa: BLE001
            value = math.nan
            finite = False
            error = f"{type(exc).__name__}: {exc}"
        rows.append({"seed": seed, "attempt": attempts, "accepted_as_start": finite and len(starts) < walkers, "lprob": value, "error": error})
        if finite:
            starts.append(proposal)
    if len(starts) < walkers:
        raise RuntimeError(f"constructed only {len(starts)} finite starts out of {walkers} after {attempts} attempts")
    return np.asarray(starts, dtype=float), rows


def active_hdf_steps(path: Path, fallback_steps: int) -> int:
    with h5py.File(path, "r") as handle:
        return int(handle["mcmc"].attrs.get("iteration", fallback_steps))


def summarize_chain(path: Path, names: list[str], active_steps: int, seed: int) -> tuple[dict[str, Any], list[dict[str, Any]], dict[str, Any]]:
    with h5py.File(path, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"][:active_steps])
        log_prob = np.asarray(handle["mcmc/log_prob"][:active_steps])
        accepted = np.asarray(handle["mcmc/accepted"][:])
    param_rows: list[dict[str, Any]] = []
    tau_values: list[float] = []
    for idx, name in enumerate(names):
        series = chain[:, :, idx]
        tau = rough_integrated_time(series)
        tau_values.append(tau)
        param_rows.append(
            {
                "seed": seed,
                "parameter": name,
                "mean": float(np.nanmean(series)),
                "sd": float(np.nanstd(series)),
                "q01": float(np.nanquantile(series, 0.01)),
                "q05": float(np.nanquantile(series, 0.05)),
                "q50": float(np.nanquantile(series, 0.50)),
                "q95": float(np.nanquantile(series, 0.95)),
                "rough_tau": tau,
                "nsteps_over_50tau": float(active_steps / (50.0 * tau)) if math.isfinite(tau) and tau > 0 else math.nan,
            }
        )
    finite_tau = [value for value in tau_values if math.isfinite(value) and value > 0]
    lambda_idx = names.index("lamb_cbl")
    lamb = chain[:, :, lambda_idx].reshape(-1)
    lambda_diag = {
        "seed": seed,
        "lambda_q01": float(np.nanquantile(lamb, 0.01)),
        "lambda_q05": float(np.nanquantile(lamb, 0.05)),
        "lambda_q50": float(np.nanquantile(lamb, 0.50)),
        "lambda_q95": float(np.nanquantile(lamb, 0.95)),
        "lambda_share_below_0p02": float(np.nanmean(lamb < 0.02)),
        "lambda_share_below_0p05": float(np.nanmean(lamb < 0.05)),
        "lambda_share_above_0p05": float(np.nanmean(lamb > 0.05)),
    }
    summary = {
        "seed": seed,
        "backend": rel(path),
        "active_steps": active_steps,
        "chain_shape": json.dumps(list(chain.shape)),
        "log_prob_all_finite": bool(np.isfinite(log_prob).all()),
        "log_prob_min": float(np.nanmin(log_prob)),
        "log_prob_q05": float(np.nanquantile(log_prob, 0.05)),
        "log_prob_q50": float(np.nanquantile(log_prob, 0.50)),
        "log_prob_q95": float(np.nanquantile(log_prob, 0.95)),
        "log_prob_max": float(np.nanmax(log_prob)),
        "accepted_moves": int(np.asarray(accepted).sum()),
        "acceptance_fraction": float(np.asarray(accepted).sum() / max(1, log_prob.size)),
        "rough_tau_min": min(finite_tau) if finite_tau else math.nan,
        "rough_tau_max": max(finite_tau) if finite_tau else math.nan,
        "min_nsteps_over_50tau": min((active_steps / (50.0 * value) for value in finite_tau), default=math.nan),
        **{key: value for key, value in lambda_diag.items() if key != "seed"},
    }
    return summary, param_rows, lambda_diag


def run_replicate(
    mod: Any,
    names: list[str],
    raw_mode: np.ndarray,
    seed: int,
    walkers: int,
    steps: int,
    processes: int,
    radius: float,
    max_attempts: int,
) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    starts, start_rows = finite_starts(mod, names, raw_mode, walkers, radius, seed, max_attempts)
    import emcee

    backend_path = OUTPUT / f"d282_active_lambda_replicate_seed{seed}_{walkers}w{steps}s_{processes}p.h5"
    if backend_path.exists():
        raise RuntimeError(f"artifact overwrite ambiguity: {backend_path}")
    backend = emcee.backends.HDFBackend(str(backend_path))
    backend.reset(walkers, EXPECTED_NDIM)
    install_global_mod(mod)
    pool_obj = mp.get_context("fork").Pool(processes=processes)
    replicate_started = time.time()
    try:
        sampler = emcee.EnsembleSampler(walkers, EXPECTED_NDIM, pool_lprob, backend=backend, pool=pool_obj)
        sampler.run_mcmc(starts, steps, progress=False, skip_initial_state_check=True)
    finally:
        pool_obj.close()
        pool_obj.join()
    active_steps = active_hdf_steps(backend_path, steps)
    summary, param_rows, lambda_diag = summarize_chain(backend_path, names, active_steps, seed)
    summary["elapsed_seconds"] = round(time.time() - replicate_started, 6)
    return summary, param_rows, start_rows, lambda_diag


def watched_spread(param_rows: list[dict[str, Any]], seeds: list[int]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    by_seed_name: dict[tuple[int, str], dict[str, Any]] = {(int(row["seed"]), str(row["parameter"])): row for row in param_rows}
    rows: list[dict[str, Any]] = []
    max_abs_z = 0.0
    any_finite = False
    for name in WATCHED_PARAMETERS:
        if any((seed, name) not in by_seed_name for seed in seeds):
            continue
        left = by_seed_name[(seeds[0], name)]
        right = by_seed_name[(seeds[1], name)]
        diff = float(left["q50"]) - float(right["q50"])
        pooled_sd = math.sqrt((float(left["sd"]) ** 2 + float(right["sd"]) ** 2) / 2.0)
        abs_z = abs(diff) / pooled_sd if pooled_sd > 0 and math.isfinite(pooled_sd) else math.inf
        if math.isfinite(abs_z):
            max_abs_z = max(max_abs_z, abs_z)
            any_finite = True
        rows.append(
            {
                "parameter": name,
                f"q50_seed_{seeds[0]}": float(left["q50"]),
                f"q50_seed_{seeds[1]}": float(right["q50"]),
                "median_difference": diff,
                "pooled_sd": pooled_sd,
                "abs_median_difference_pooled_sd": abs_z,
            }
        )
    return rows, {
        "watched_parameters": [row["parameter"] for row in rows],
        "max_abs_median_difference_pooled_sd": max_abs_z if any_finite else math.nan,
        "watched_spread_ok": bool(any_finite and max_abs_z <= WATCHED_MEDIAN_SPREAD_MAX),
    }


def write_markdown(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    decisions = result.get("decision", {})
    artifacts = result.get("artifacts", {})
    PHASE_RESULT.write_text(
        "# D282 Active-Lambda Two-Replicate Posterior Diagnostic Phase Result\n\n"
        "Date: 2026-07-01\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "Decision checks:\n\n"
        f"- finite log probabilities and accepted moves: `{decisions.get('finite_moving_ok', 'unknown')}`\n"
        f"- acceptance floor: `{decisions.get('acceptance_ok', 'unknown')}`\n"
        f"- best log-probability spread: `{decisions.get('best_log_prob_spread_ok', 'unknown')}`\n"
        f"- watched-parameter median spread: `{decisions.get('watched_spread_ok', 'unknown')}`\n"
        f"- lambda boundary gate: `{decisions.get('lambda_boundary_ok', 'unknown')}`\n\n"
        "Artifacts:\n\n"
        f"- result JSON: `{rel(RESULT_JSON)}`\n"
        f"- replicate summary: `{artifacts.get('replicate_tsv', rel(REPLICATE_TSV))}`\n"
        f"- watched spread table: `{artifacts.get('watched_tsv', rel(WATCHED_TSV))}`\n"
        f"- lambda boundary table: `{artifacts.get('lambda_tsv', rel(LAMBDA_TSV))}`\n\n"
        "D282 is active-lambda posterior diagnostic evidence only. It is not final-BGS proof, "
        "publication-grade posterior convergence, exact OBC validation, QE/CBL headline validation, "
        "Appendix robustness closure, or a paper-error claim.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text("# D282 Gap Ledger Update\n\n" f"Verdict: `{verdict}`.\n\nNext frontier: `{result.get('next_frontier', 'UNKNOWN')}`.\n", encoding="utf-8")
    SENIOR_READOUT.write_text("# Senior-PI Readout D282\n\n" f"Verdict: `{verdict}`.\n\n{explanation}\n\nNext frontier: `{result.get('next_frontier', 'UNKNOWN')}`.\n", encoding="utf-8")
    NODE_CARD.write_text("# D282 Node 001: Active-Lambda Two-Replicate Posterior Diagnostic\n\n" f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--walkers", type=int, default=96)
    parser.add_argument("--steps", type=int, default=192)
    parser.add_argument("--seeds", type=int, nargs="+", default=[28201, 28202])
    parser.add_argument("--processes", type=int, default=2)
    parser.add_argument("--radius", type=float, default=0.015)
    parser.add_argument("--max-attempts", type=int, default=700)
    args = parser.parse_args()

    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    os.environ.setdefault("XDG_CACHE_HOME", str(RUN / "xdg_cache"))
    for key in ["MPLCONFIGDIR", "NUMBA_CACHE_DIR", "XDG_CACHE_HOME"]:
        Path(os.environ[key]).mkdir(parents=True, exist_ok=True)
    for path in (RUN, LOCAL, OUTPUT, NODE_DIR):
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D282",
        "objective": "active-lambda two-replicate posterior diagnostic",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "runtime": vars(args),
        "pass_thresholds": {
            "min_acceptance_fraction": PASS_MIN_ACCEPTANCE,
            "max_best_log_prob_spread": BEST_LOG_PROB_SPREAD_MAX,
            "max_watched_median_spread_pooled_sd": WATCHED_MEDIAN_SPREAD_MAX,
            "lambda_median_min": LAMBDA_MEDIAN_MIN,
            "lambda_q95_min": LAMBDA_Q95_MIN,
        },
        "nonclaims": [
            "no_publication_grade_convergence",
            "no_final_bgs",
            "no_exact_obc",
            "no_effect_size_validation",
            "no_appendix_robustness_closure",
            "no_paper_error_claim",
        ],
    }
    try:
        if len(args.seeds) != 2:
            raise RuntimeError("D282 requires exactly two independent seeds")
        if args.walkers < 2 * EXPECTED_NDIM:
            raise RuntimeError(f"D282 requires at least {2 * EXPECTED_NDIM} walkers for {EXPECTED_NDIM} dimensions")
        required = [PLAN, D281_SCRIPT, D279_YAML, D279_DATA, D279_MODE, D279_MOD, D279_RESULT, D280_RESULT, D281_RESULT]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result.update({"verdict": "D282_ACTIVE_LAMBDA_TWO_REPLICATE_POSTERIOR_RUNTIME_BLOCKED", "missing": missing, "verdict_explanation": "Required inputs missing.", "next_frontier": "restore D279-D281 inputs"})
            return 1
        d281_result = json.loads(D281_RESULT.read_text(encoding="utf-8"))
        if d281_result.get("verdict") != "D281_ACTIVE_LAMBDA_POSTERIOR_MECHANICS_PASS_WITH_LIMITS":
            result.update({"verdict": "D282_ACTIVE_LAMBDA_TWO_REPLICATE_POSTERIOR_RUNTIME_BLOCKED", "verdict_explanation": "D281 did not pass the required active-lambda mechanics gate.", "next_frontier": "repair active-lambda mechanics before D282"})
            return 1

        prepare_local_inputs()
        mod, loaded, names, raw_mode = setup_active_lambda_model()
        ndim = int(getattr(mod, "ndim", len(names)))
        raw_lprior = float(mod.lprior(raw_mode))
        raw_llike = float(mod.llike(raw_mode, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
        raw_lprob = float(mod.lprob(raw_mode, linear=True, verbose=False, lprob_seed="set"))
        if ndim != EXPECTED_NDIM or len(names) != EXPECTED_NDIM or "lamb_cbl" not in names or not np.isfinite([raw_lprior, raw_llike, raw_lprob]).all():
            result.update({"verdict": "D282_ACTIVE_LAMBDA_TWO_REPLICATE_POSTERIOR_COHERENCE_BLOCKED", "verdict_explanation": "Active-lambda setup or raw mode finite gate failed.", "next_frontier": "repair D282 active-lambda setup"})
            return 1

        replicate_rows: list[dict[str, Any]] = []
        param_rows: list[dict[str, Any]] = []
        start_rows: list[dict[str, Any]] = []
        lambda_rows: list[dict[str, Any]] = []
        for seed in args.seeds:
            summary, seed_param_rows, seed_start_rows, lambda_diag = run_replicate(mod, names, raw_mode, int(seed), args.walkers, args.steps, args.processes, args.radius, args.max_attempts)
            replicate_rows.append(summary)
            param_rows.extend(seed_param_rows)
            start_rows.extend(seed_start_rows)
            lambda_rows.append(lambda_diag)
            write_tsv(REPLICATE_TSV, replicate_rows, list(replicate_rows[0].keys()))
            write_tsv(PARAM_TSV, param_rows, list(param_rows[0].keys()))
            write_tsv(STARTS_TSV, start_rows, list(start_rows[0].keys()))
            write_tsv(LAMBDA_TSV, lambda_rows, list(lambda_rows[0].keys()))

        spread_rows, spread_summary = watched_spread(param_rows, [int(seed) for seed in args.seeds])
        write_tsv(WATCHED_TSV, spread_rows, list(spread_rows[0].keys()) if spread_rows else ["parameter"])

        finite_moving_ok = all(bool(row["log_prob_all_finite"]) and int(row["accepted_moves"]) > 0 for row in replicate_rows)
        acceptance_ok = all(float(row["acceptance_fraction"]) >= PASS_MIN_ACCEPTANCE for row in replicate_rows)
        best_values = [float(row["log_prob_max"]) for row in replicate_rows]
        best_log_prob_spread = max(best_values) - min(best_values)
        best_log_prob_spread_ok = bool(best_log_prob_spread <= BEST_LOG_PROB_SPREAD_MAX)
        watched_ok = bool(spread_summary["watched_spread_ok"])
        lambda_boundary_ok = all(float(row["lambda_q50"]) >= LAMBDA_MEDIAN_MIN and float(row["lambda_q95"]) >= LAMBDA_Q95_MIN for row in lambda_rows)
        pass_gate = finite_moving_ok and acceptance_ok and best_log_prob_spread_ok and watched_ok and lambda_boundary_ok
        if pass_gate:
            verdict = "D282_ACTIVE_LAMBDA_TWO_REPLICATE_POSTERIOR_SUPPORT_WITH_LIMITS"
            explanation = (
                "Two independent active-lambda posterior replicates are finite and moving, "
                f"with acceptance fractions {[round(float(row['acceptance_fraction']), 4) for row in replicate_rows]}, "
                f"best-log-probability spread {best_log_prob_spread:.4g}, watched median spread "
                f"{spread_summary['max_abs_median_difference_pooled_sd']:.4g} pooled standard deviations, and "
                f"lambda medians {[round(float(row['lambda_q50']), 4) for row in lambda_rows]}."
            )
            next_frontier = "D283_FINAL_SURFACE_OF_RECORD_AND_REMAINING_REPLICATION_GATES"
        elif finite_moving_ok and acceptance_ok and not lambda_boundary_ok:
            verdict = "D282_ACTIVE_LAMBDA_TWO_REPLICATE_POSTERIOR_BOUNDARY_BLOCKED"
            explanation = (
                "Two active-lambda replicates move, but lambda_CBL fails the boundary gate: "
                f"lambda medians {[float(row['lambda_q50']) for row in lambda_rows]}, "
                f"lambda q95 {[float(row['lambda_q95']) for row in lambda_rows]}."
            )
            next_frontier = "document active-lambda boundary behavior and demote or redesign active-CBL lane"
        else:
            verdict = "D282_ACTIVE_LAMBDA_TWO_REPLICATE_POSTERIOR_COHERENCE_BLOCKED"
            explanation = (
                "D282 did not pass all posterior diagnostic gates: "
                f"finite_moving={finite_moving_ok}, acceptance_ok={acceptance_ok}, "
                f"best_log_prob_spread={best_log_prob_spread:.4g}, watched_spread_ok={watched_ok}, "
                f"lambda_boundary_ok={lambda_boundary_ok}."
            )
            next_frontier = "repair active-lambda posterior coherence before using it as surface of record"

        result.update(
            {
                "verdict": verdict,
                "verdict_explanation": explanation,
                "setup": {
                    "loaded_rows": int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0,
                    "ndim": ndim,
                    "n_priors": len(names),
                    "raw_lprior": raw_lprior,
                    "raw_llike": raw_llike,
                    "raw_lprob": raw_lprob,
                    "d279_yaml_sha256": sha256(D279_YAML),
                    "d279_mod_sha256": sha256(D279_MOD),
                },
                "replicates": replicate_rows,
                "lambda_boundary": lambda_rows,
                "watched_spread_summary": spread_summary,
                "decision": {
                    "finite_moving_ok": finite_moving_ok,
                    "acceptance_ok": acceptance_ok,
                    "best_log_prob_spread": best_log_prob_spread,
                    "best_log_prob_spread_ok": best_log_prob_spread_ok,
                    "watched_spread_ok": watched_ok,
                    "lambda_boundary_ok": lambda_boundary_ok,
                    "pass_gate": pass_gate,
                },
                "artifacts": {
                    "starts_tsv": rel(STARTS_TSV),
                    "replicate_tsv": rel(REPLICATE_TSV),
                    "parameter_tsv": rel(PARAM_TSV),
                    "watched_tsv": rel(WATCHED_TSV),
                    "lambda_tsv": rel(LAMBDA_TSV),
                    "phase_result": rel(PHASE_RESULT),
                },
                "next_frontier": next_frontier,
            }
        )
        return 0 if pass_gate else 1
    except Exception as exc:  # noqa: BLE001
        result.update({"verdict": "D282_ACTIVE_LAMBDA_TWO_REPLICATE_POSTERIOR_RUNTIME_BLOCKED", "error_type": type(exc).__name__, "error": str(exc), "traceback_tail": traceback.format_exc().splitlines()[-100:], "verdict_explanation": "D282 blocked before completing the active-lambda two-replicate posterior diagnostic.", "next_frontier": "repair D282 setup/runtime or posterior diagnostic protocol"})
        return 1
    finally:
        result["elapsed_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_markdown(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
