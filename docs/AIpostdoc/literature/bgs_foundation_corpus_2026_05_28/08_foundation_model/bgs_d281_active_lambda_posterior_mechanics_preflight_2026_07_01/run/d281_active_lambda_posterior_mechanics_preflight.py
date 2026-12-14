#!/usr/bin/env python3
"""D281 bounded posterior mechanics for D279 active-lambda surface."""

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

D248_SCRIPT = BASE / "bgs_d248_paper_shadow_zero_shock_synthetic_known_truth_preflight_2026_06_30/run/d248_paper_shadow_zero_shock_synthetic_preflight.py"
D279 = BASE / "bgs_d279_paper_shadow_active_lambda_runtime_preflight_2026_07_01"
D280 = BASE / "bgs_d280_active_lambda_clean_dynare_objective_extraction_2026_07_01"
D279_YAML = D279 / "local_inputs/bgs_rnk_exo_l68a_d279_paper_shadow_active_lambda.yaml"
D279_DATA = D279 / "local_inputs/BGS_est_data_d279_b16.csv"
D279_MODE = D279 / "local_inputs/d279_paper_shadow_active_lambda_mode.mat"
D279_MOD = D279 / "local_inputs/d279_paper_shadow_active_lambda_runtime.mod"
D279_RESULT = D279 / "run/d279_paper_shadow_active_lambda_result.json"
D280_RESULT = D280 / "run/d280_active_lambda_clean_dynare_objective_result.json"
PLAN = ROOT / "docs/plans/bgs_d281_active_lambda_posterior_mechanics_preflight_plan_2026_07_01.md"

LOCAL_YAML = LOCAL / "bgs_rnk_exo_l68a_d281_active_lambda_copy.yaml"
LOCAL_DATA = LOCAL / "BGS_est_data_d281_b16.csv"
LOCAL_MODE = LOCAL / "d281_active_lambda_mode.mat"

RESULT_JSON = RUN / "d281_active_lambda_posterior_mechanics_result.json"
STARTS_TSV = RUN / "d281_finite_starts.tsv"
PARAM_TSV = RUN / "d281_parameter_summary.tsv"
REPLICATE_TSV = RUN / "d281_smoke_replicate_summary.tsv"
LAMBDA_TSV = RUN / "d281_lambda_boundary_diagnostics.tsv"
PHASE_RESULT = PKG / "d281_phase_result.md"
GAP_LEDGER = PKG / "d281_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d281.md"
NODE_CARD = NODE_DIR / "d281_node_001_active_lambda_posterior_mechanics.md"

EXPECTED_NDIM = 46
PASS_MIN_ACCEPTANCE = 0.02
LAMBDA_MEDIAN_MIN = 0.02
LAMBDA_Q95_MIN = 0.05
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


def setup_active_lambda_model() -> tuple[Any, Any, list[str], np.ndarray, Any]:
    d248 = load_module(D248_SCRIPT, "d281_d248")
    d248.SYNTH_YAML = LOCAL_YAML
    d248.SYNTH_MODE = LOCAL_MODE
    d248.D246_DATA = LOCAL_DATA
    d248.RUN = RUN
    d248.LOCAL = LOCAL
    d248.LOGS = RUN / "logs"
    d248.LOGS.mkdir(parents=True, exist_ok=True)
    mod, loaded, names, raw_mode, d139a = d248.setup_d246_model()
    mod.prep_estim(N=350, seed=0, verbose=False, linear=True)
    d248.set_fixed_R_from_dynare(mod, D279_MOD.read_text(encoding="utf-8"))
    return mod, loaded, names, raw_mode, d139a


def support_adjust(vec: np.ndarray, names: list[str]) -> np.ndarray:
    out = vec.copy()
    for idx, name in enumerate(names):
        if name.startswith("sig") or name == "lamb_cbl":
            out[idx] = max(float(out[idx]), 1e-8)
        if name.startswith("rho") or name in {"h", "i_p", "i_w", "zeta_p", "zeta_w"}:
            out[idx] = min(max(float(out[idx]), 0.011), 0.989)
    return out


def finite_starts(mod: Any, names: list[str], center: np.ndarray, walkers: int, radius: float, seed: int, max_attempts: int) -> tuple[np.ndarray, list[dict[str, Any]]]:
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
        rows.append({"attempt": attempts, "accepted_as_start": finite and len(starts) < walkers, "lprob": value, "error": error})
        if finite:
            starts.append(proposal)
    if len(starts) < walkers:
        raise RuntimeError(f"constructed only {len(starts)} finite starts out of {walkers} after {attempts} attempts")
    return np.asarray(starts, dtype=float), rows


def active_hdf_steps(path: Path, fallback_steps: int) -> int:
    with h5py.File(path, "r") as handle:
        return int(handle["mcmc"].attrs.get("iteration", fallback_steps))


def summarize_chain(path: Path, names: list[str], active_steps: int) -> tuple[dict[str, Any], list[dict[str, Any]], dict[str, Any]]:
    with h5py.File(path, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"][:active_steps])
        log_prob = np.asarray(handle["mcmc/log_prob"][:active_steps])
        accepted = np.asarray(handle["mcmc/accepted"][:active_steps])
    param_rows: list[dict[str, Any]] = []
    tau_values: list[float] = []
    for idx, name in enumerate(names):
        series = chain[:, :, idx]
        tau = rough_integrated_time(series)
        tau_values.append(tau)
        param_rows.append(
            {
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
    lambda_idx = names.index("lamb_cbl")
    lamb = chain[:, :, lambda_idx].reshape(-1)
    lambda_diag = {
        "lambda_q01": float(np.nanquantile(lamb, 0.01)),
        "lambda_q05": float(np.nanquantile(lamb, 0.05)),
        "lambda_q50": float(np.nanquantile(lamb, 0.50)),
        "lambda_q95": float(np.nanquantile(lamb, 0.95)),
        "lambda_share_below_0p02": float(np.nanmean(lamb < 0.02)),
        "lambda_share_below_0p05": float(np.nanmean(lamb < 0.05)),
        "lambda_share_above_0p05": float(np.nanmean(lamb > 0.05)),
    }
    finite_tau = [value for value in tau_values if math.isfinite(value) and value > 0]
    summary = {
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
        **lambda_diag,
    }
    return summary, param_rows, lambda_diag


def write_markdown(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    PHASE_RESULT.write_text(
        "# D281 Active-Lambda Posterior Mechanics Preflight Phase Result\n\n"
        "Date: 2026-07-01\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "D281 is a bounded mechanics and boundary diagnostic for the D279/D280 active-lambda surface. "
        "It is not posterior convergence, final BGS truth, exact OBC validation, QE/CBL effect-size validation, or a paper-error claim.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text("# D281 Gap Ledger Update\n\n" f"Verdict: `{verdict}`.\n\nNext frontier: `{result.get('next_frontier', 'UNKNOWN')}`.\n", encoding="utf-8")
    SENIOR_READOUT.write_text("# Senior-PI Readout D281\n\n" f"Verdict: `{verdict}`.\n\n{explanation}\n", encoding="utf-8")
    NODE_CARD.write_text("# D281 Node 001: Active-Lambda Posterior Mechanics\n\n" f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--walkers", type=int, default=96)
    parser.add_argument("--steps", type=int, default=96)
    parser.add_argument("--seed", type=int, default=28101)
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
        "phase": "D281",
        "objective": "D279/D280 active-lambda posterior mechanics preflight",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "runtime": vars(args),
        "pass_thresholds": {
            "min_acceptance_fraction": PASS_MIN_ACCEPTANCE,
            "lambda_median_min": LAMBDA_MEDIAN_MIN,
            "lambda_q95_min": LAMBDA_Q95_MIN,
        },
        "nonclaims": [
            "no_publication_grade_convergence",
            "no_final_bgs",
            "no_exact_obc",
            "no_effect_size_validation",
            "no_paper_error_claim",
        ],
    }
    try:
        required = [PLAN, D248_SCRIPT, D279_YAML, D279_DATA, D279_MODE, D279_MOD, D279_RESULT, D280_RESULT]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result.update({"verdict": "D281_ACTIVE_LAMBDA_POSTERIOR_MECHANICS_RUNTIME_BLOCKED", "missing": missing, "verdict_explanation": "Required inputs missing.", "next_frontier": "restore D279/D280 inputs"})
            return 1
        prepare_local_inputs()
        mod, loaded, names, raw_mode, _d139a = setup_active_lambda_model()
        ndim = int(getattr(mod, "ndim", len(names)))
        raw_lprior = float(mod.lprior(raw_mode))
        raw_llike = float(mod.llike(raw_mode, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
        raw_lprob = float(mod.lprob(raw_mode, linear=True, verbose=False, lprob_seed="set"))
        if ndim != EXPECTED_NDIM or len(names) != EXPECTED_NDIM or "lamb_cbl" not in names or not np.isfinite([raw_lprior, raw_llike, raw_lprob]).all():
            result.update({"verdict": "D281_ACTIVE_LAMBDA_POSTERIOR_MECHANICS_RUNTIME_BLOCKED", "verdict_explanation": "Active-lambda setup or raw mode finite gate failed.", "next_frontier": "repair D281 setup"})
            return 1
        starts, start_rows = finite_starts(mod, names, raw_mode, args.walkers, args.radius, args.seed, args.max_attempts)
        write_tsv(STARTS_TSV, start_rows, ["attempt", "accepted_as_start", "lprob", "error"])
        import emcee

        backend_path = OUTPUT / f"d281_active_lambda_smoke_seed{args.seed}_{args.walkers}w{args.steps}_{args.processes}p.h5"
        if backend_path.exists():
            raise RuntimeError(f"artifact overwrite ambiguity: {backend_path}")
        backend = emcee.backends.HDFBackend(str(backend_path))
        backend.reset(args.walkers, EXPECTED_NDIM)
        install_global_mod(mod)
        pool_obj = mp.get_context("fork").Pool(processes=args.processes)
        smoke_started = time.time()
        try:
            sampler = emcee.EnsembleSampler(args.walkers, EXPECTED_NDIM, pool_lprob, backend=backend, pool=pool_obj)
            sampler.run_mcmc(starts, args.steps, progress=False, skip_initial_state_check=True)
        finally:
            pool_obj.close()
            pool_obj.join()
        active_steps = active_hdf_steps(backend_path, args.steps)
        summary, param_rows, lambda_diag = summarize_chain(backend_path, names, active_steps)
        summary["elapsed_seconds"] = round(time.time() - smoke_started, 6)
        write_tsv(REPLICATE_TSV, [summary], list(summary.keys()))
        write_tsv(PARAM_TSV, param_rows, ["parameter", "mean", "sd", "q01", "q05", "q50", "q95", "rough_tau", "nsteps_over_50tau"])
        write_tsv(LAMBDA_TSV, [lambda_diag], list(lambda_diag.keys()))
        finite_moving = bool(summary["log_prob_all_finite"]) and int(summary["accepted_moves"]) > 0
        acceptance_ok = float(summary["acceptance_fraction"]) >= PASS_MIN_ACCEPTANCE
        lambda_not_boundary = float(lambda_diag["lambda_q50"]) >= LAMBDA_MEDIAN_MIN and float(lambda_diag["lambda_q95"]) >= LAMBDA_Q95_MIN
        if finite_moving and acceptance_ok and lambda_not_boundary:
            verdict = "D281_ACTIVE_LAMBDA_POSTERIOR_MECHANICS_PASS_WITH_LIMITS"
            explanation = (
                f"Active-lambda smoke passed mechanics and boundary gates: acceptance={summary['acceptance_fraction']:.4g}, "
                f"lambda median={lambda_diag['lambda_q50']:.4g}, lambda q95={lambda_diag['lambda_q95']:.4g}."
            )
            next_frontier = "D282_ACTIVE_LAMBDA_TWO_REPLICATE_POSTERIOR_BOUNDARY_DIAGNOSTIC"
        elif finite_moving and acceptance_ok:
            verdict = "D281_ACTIVE_LAMBDA_POSTERIOR_MECHANICS_BOUNDARY_BLOCKED"
            explanation = (
                f"Active-lambda smoke moves, but lambda_CBL is boundary-dominated: "
                f"median={lambda_diag['lambda_q50']:.4g}, q95={lambda_diag['lambda_q95']:.4g}, "
                f"share below 0.05={lambda_diag['lambda_share_below_0p05']:.4g}."
            )
            next_frontier = "write boundary-aware active-lambda posterior contract or demote active lambda to restricted/boundary interpretation"
        else:
            verdict = "D281_ACTIVE_LAMBDA_POSTERIOR_MECHANICS_RUNTIME_BLOCKED"
            explanation = f"Active-lambda smoke blocked: acceptance={summary['acceptance_fraction']:.4g}, accepted moves={summary['accepted_moves']}."
            next_frontier = "repair active-lambda starts/proposal/posterior mechanics before longer diagnostics"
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
                "smoke_summary": summary,
                "lambda_boundary": lambda_diag,
                "decision": {"finite_moving": finite_moving, "acceptance_ok": acceptance_ok, "lambda_not_boundary": lambda_not_boundary},
                "artifacts": {
                    "starts_tsv": rel(STARTS_TSV),
                    "replicate_tsv": rel(REPLICATE_TSV),
                    "parameter_tsv": rel(PARAM_TSV),
                    "lambda_tsv": rel(LAMBDA_TSV),
                    "backend": rel(backend_path),
                    "phase_result": rel(PHASE_RESULT),
                },
                "next_frontier": next_frontier,
            }
        )
        return 0 if finite_moving else 1
    except Exception as exc:  # noqa: BLE001
        result.update({"verdict": "D281_ACTIVE_LAMBDA_POSTERIOR_MECHANICS_RUNTIME_BLOCKED", "error_type": type(exc).__name__, "error": str(exc), "traceback_tail": traceback.format_exc().splitlines()[-100:], "verdict_explanation": "D281 blocked before completing active-lambda posterior mechanics smoke.", "next_frontier": "repair D281 setup/runtime"})
        return 1
    finally:
        result["elapsed_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_markdown(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
