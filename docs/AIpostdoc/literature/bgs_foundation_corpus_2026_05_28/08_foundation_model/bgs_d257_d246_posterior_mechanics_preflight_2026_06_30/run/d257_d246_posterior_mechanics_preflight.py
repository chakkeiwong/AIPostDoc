#!/usr/bin/env python3
"""Bounded D246 posterior mechanics preflight."""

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
D246 = BASE / "bgs_d246_paper_shadow_omission_bounded_runtime_preflight_2026_06_30"
D246_YAML = D246 / "local_inputs/bgs_rnk_exo_l68a_d246_paper_shadow_omission.yaml"
D246_DATA = D246 / "local_inputs/BGS_est_data_d246_b16.csv"
D246_MODE = D246 / "local_inputs/d246_paper_shadow_mode.mat"
D246_MOD = D246 / "local_inputs/d246_paper_shadow_omission_runtime.mod"
D256_RESULT = BASE / "bgs_d256_committee_scope_and_d246_posterior_frontier_gate_2026_06_30/d256_phase_result.md"
PLAN = ROOT / "docs/plans/bgs_d257_d246_posterior_mechanics_preflight_plan_2026_06_30.md"

LOCAL_YAML = LOCAL / "bgs_rnk_exo_l68a_d257_paper_shadow_copy.yaml"
LOCAL_DATA = LOCAL / "BGS_est_data_d257_b16.csv"
LOCAL_MODE = LOCAL / "d257_paper_shadow_mode.mat"

RESULT_JSON = RUN / "d257_d246_posterior_mechanics_preflight_result.json"
STARTS_TSV = RUN / "d257_finite_starts.tsv"
PARAM_TSV = RUN / "d257_parameter_summary.tsv"
REPLICATE_TSV = RUN / "d257_smoke_replicate_summary.tsv"
PHASE_RESULT = PKG / "d257_phase_result.md"
GAP_LEDGER = PKG / "d257_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d257.md"
NODE_CARD = NODE_DIR / "d257_node_001_posterior_mechanics_preflight.md"

EXPECTED_NDIM = 45
PASS_MIN_ACCEPTANCE = 0.02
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
    shutil.copy2(D246_YAML, LOCAL_YAML)
    shutil.copy2(D246_DATA, LOCAL_DATA)
    shutil.copy2(D246_MODE, LOCAL_MODE)


def setup_d246_model() -> tuple[Any, Any, list[str], np.ndarray, Any]:
    d248 = load_module(D248_SCRIPT, "d257_d248")
    d248.SYNTH_YAML = LOCAL_YAML
    d248.SYNTH_MODE = LOCAL_MODE
    d248.D246_DATA = LOCAL_DATA
    d248.RUN = RUN
    d248.LOCAL = LOCAL
    d248.LOGS = RUN / "logs"
    d248.LOGS.mkdir(parents=True, exist_ok=True)
    mod, loaded, names, raw_mode, d139a = d248.setup_d246_model()
    mod.prep_estim(N=350, seed=0, verbose=False, linear=True)
    d248.set_fixed_R_from_dynare(mod, D246_MOD.read_text(encoding="utf-8"))
    return mod, loaded, names, raw_mode, d139a


def support_adjust(vec: np.ndarray, names: list[str]) -> np.ndarray:
    out = vec.copy()
    for idx, name in enumerate(names):
        if name.startswith("sig"):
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


def summarize_chain(path: Path, names: list[str], active_steps: int) -> tuple[dict[str, Any], list[dict[str, Any]]]:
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
                "q05": float(np.nanquantile(series, 0.05)),
                "q50": float(np.nanquantile(series, 0.50)),
                "q95": float(np.nanquantile(series, 0.95)),
                "rough_tau": tau,
                "nsteps_over_50tau": float(active_steps / (50.0 * tau)) if math.isfinite(tau) and tau > 0 else math.nan,
            }
        )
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
    }
    return summary, param_rows


def write_markdown(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    PHASE_RESULT.write_text(
        "# D257 D246 Posterior Mechanics Preflight Phase Result\n\n"
        "Date: 2026-06-30\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "D257 is a bounded posterior-mechanics preflight, not posterior convergence, final BGS, exact OBC, QE/CBL effect-size validation, independent regeneration, or committee readiness.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text("# D257 Gap Ledger Update\n\n" f"Verdict: `{verdict}`.\n\nNext frontier: `{result.get('next_frontier', 'UNKNOWN')}`.\n", encoding="utf-8")
    SENIOR_READOUT.write_text("# Senior-PI Readout D257\n\n" f"Verdict: `{verdict}`.\n\n{explanation}\n", encoding="utf-8")
    NODE_CARD.write_text("# D257 Node 001: D246 Posterior Mechanics Preflight\n\n" f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--walkers", type=int, default=96)
    parser.add_argument("--steps", type=int, default=96)
    parser.add_argument("--seed", type=int, default=25701)
    parser.add_argument("--processes", type=int, default=2)
    parser.add_argument("--radius", type=float, default=0.015)
    parser.add_argument("--max-attempts", type=int, default=500)
    args = parser.parse_args()

    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    for path in (RUN, LOCAL, OUTPUT, NODE_DIR):
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D257",
        "objective": "D246 posterior mechanics preflight",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "runtime": vars(args),
        "pass_thresholds": {"min_acceptance_fraction": PASS_MIN_ACCEPTANCE},
        "nonclaims": ["no_convergence", "no_posterior_moments", "no_final_bgs", "no_committee_ready_final_report"],
    }
    try:
        required = [PLAN, D248_SCRIPT, D246_YAML, D246_DATA, D246_MODE, D246_MOD, D256_RESULT]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result.update({"verdict": "D257_BLOCKED_MISSING_REQUIRED_INPUTS", "missing": missing, "verdict_explanation": "Required inputs missing.", "next_frontier": "restore D257 inputs"})
            return 1
        prepare_local_inputs()
        mod, loaded, names, raw_mode, _d139a = setup_d246_model()
        ndim = int(getattr(mod, "ndim", len(names)))
        raw_lprior = float(mod.lprior(raw_mode))
        raw_llike = float(mod.llike(raw_mode, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
        raw_lprob = float(mod.lprob(raw_mode, linear=True, verbose=False, lprob_seed="set"))
        if ndim != EXPECTED_NDIM or len(names) != EXPECTED_NDIM or not np.isfinite([raw_lprior, raw_llike, raw_lprob]).all():
            result.update({"verdict": "D257_D246_POSTERIOR_MECHANICS_SMOKE_BLOCKED", "verdict_explanation": "D246 setup or raw mode finite gate failed.", "next_frontier": "repair D246 posterior setup"})
            return 1
        starts, start_rows = finite_starts(mod, names, raw_mode, args.walkers, args.radius, args.seed, args.max_attempts)
        write_tsv(STARTS_TSV, start_rows, ["attempt", "accepted_as_start", "lprob", "error"])
        import emcee

        backend_path = OUTPUT / f"d257_d246_smoke_seed{args.seed}_{args.walkers}w{args.steps}_{args.processes}p.h5"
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
        summary, param_rows = summarize_chain(backend_path, names, active_steps)
        summary["elapsed_seconds"] = round(time.time() - smoke_started, 6)
        write_tsv(REPLICATE_TSV, [summary], list(summary.keys()))
        write_tsv(PARAM_TSV, param_rows, ["parameter", "mean", "sd", "q05", "q50", "q95", "rough_tau", "nsteps_over_50tau"])
        finite_moving = bool(summary["log_prob_all_finite"]) and int(summary["accepted_moves"]) > 0
        acceptance_ok = float(summary["acceptance_fraction"]) >= PASS_MIN_ACCEPTANCE
        if finite_moving and acceptance_ok:
            verdict = "D257_D246_POSTERIOR_MECHANICS_SMOKE_PASS_LONG_PROTOCOL_NOMINATED"
            explanation = f"D246 posterior smoke passed: acceptance={summary['acceptance_fraction']:.4g}, accepted moves={summary['accepted_moves']}."
            next_frontier = "D258_D246_TWO_REPLICATE_POSTERIOR_DIAGNOSTIC_PROTOCOL"
        else:
            verdict = "D257_D246_POSTERIOR_MECHANICS_SMOKE_BLOCKED"
            explanation = f"D246 posterior smoke blocked: acceptance={summary['acceptance_fraction']:.4g}, accepted moves={summary['accepted_moves']}."
            next_frontier = "repair D246 starts/proposal/posterior mechanics before long posterior"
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
                    "d246_yaml_sha256": sha256(D246_YAML),
                    "d246_mod_sha256": sha256(D246_MOD),
                },
                "smoke_summary": summary,
                "decision": {"finite_moving": finite_moving, "acceptance_ok": acceptance_ok},
                "artifacts": {"starts_tsv": rel(STARTS_TSV), "replicate_tsv": rel(REPLICATE_TSV), "parameter_tsv": rel(PARAM_TSV), "backend": rel(backend_path), "phase_result": rel(PHASE_RESULT)},
                "next_frontier": next_frontier,
            }
        )
        return 0 if finite_moving else 1
    except Exception as exc:  # noqa: BLE001
        result.update({"verdict": "D257_D246_POSTERIOR_MECHANICS_SMOKE_BLOCKED", "error_type": type(exc).__name__, "error": str(exc), "traceback_tail": traceback.format_exc().splitlines()[-80:], "verdict_explanation": "D257 blocked before completing posterior mechanics smoke.", "next_frontier": "repair D257 setup/runtime"})
        return 1
    finally:
        result["elapsed_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_markdown(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
