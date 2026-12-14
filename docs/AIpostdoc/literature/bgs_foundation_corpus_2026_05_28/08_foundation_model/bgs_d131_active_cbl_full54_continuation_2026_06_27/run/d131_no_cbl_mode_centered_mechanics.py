#!/usr/bin/env python3
"""Mode-centered bounded mechanics for D131 no-CBL robustness branch.

This is a runtime diagnostic only. It tests whether the package-local no-CBL
robustness branch can support a finite, moving, mode-neighborhood sampler. It
does not claim posterior convergence or main BGS truth.
"""

from __future__ import annotations

import csv
import importlib.util
import json
import math
import os
import platform
import sys
import time
import traceback
from pathlib import Path
from typing import Any

import h5py
import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
LOCAL = PKG / "local_inputs"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
D91_RUNNER = FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26/run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D76_MODE = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/d76_d75d_mode.mat"
NO_CBL_YAML = LOCAL / "bgs_rnk_exo_l68a_d131_no_cbl_observable_robustness.yaml"
NO_CBL_DATA = LOCAL / "BGS_est_data_d131_no_cbl.csv"

OUTPUT = RUN / "output"
RESULT_JSON = RUN / "d131_no_cbl_mode_centered_mechanics_result.json"
START_TSV = RUN / "d131_no_cbl_mode_centered_start_diagnostics.tsv"
PARAM_TSV = RUN / "d131_no_cbl_mode_centered_parameter_summary.tsv"
SUMMARY_TSV = RUN / "d131_no_cbl_mode_centered_mechanics_summary.tsv"
HDF_PATH = OUTPUT / "d131_no_cbl_mode_centered_dime_64w256.h5"

WALKERS = 64
STEPS = 256
SEED = 13143
RADIUS = 0.025
PASS_MIN_ACCEPTANCE = 0.05


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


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


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def setup_model():
    d91 = load_module(D91_RUNNER, "d91_runner_for_d131_mode_centered")
    d91.LOCAL_DATA = NO_CBL_DATA
    d91.LOCAL_MODE = D76_MODE
    d91.install_numba_cache_shim()
    d91.install_compat_shims()
    d91.install_pydsge_symbol_shim()

    from pydsge import DSGE

    mod = DSGE.read(str(NO_CBL_YAML))
    data = d91.read_bgs_data()
    zlb = float(mod.get_par("elb_level"))
    data = data.copy()
    data["FFR"] = np.maximum(data["FFR"], zlb)
    loaded = mod.load_data(data, start="1973-04-01", end="2019-10-01")
    mod.prep_estim(N=350, seed=0, verbose=False, linear=True)
    obs_cov = mod.create_obs_cov(1e-1)
    for obs in ["FFR", "CB_Bonds_10Y", "CB_Loans", "CBL"]:
        if obs in mod.observables:
            idx = mod.observables.index(obs)
            obs_cov[idx, idx] /= 1e1
    mod.filter.R = obs_cov
    names = d91.prior_names(mod)
    raw_mode, projection_rows, projection_complete, projection_missing = d91.mode_projection(mod, names)
    if not projection_complete:
        raise RuntimeError(f"mode projection missing: {projection_missing}")
    return mod, names, raw_mode, loaded


def bounds_for_prior(spec: Any) -> tuple[float, float]:
    if isinstance(spec, (list, tuple)) and spec:
        dist = str(spec[0]).lower()
        if dist == "beta":
            return 1e-5, 0.99999
        if dist in {"gamma", "inv_gamma"}:
            return 1e-8, math.inf
    return -math.inf, math.inf


def mode_centered_starts(mod, names: list[str], center: np.ndarray) -> tuple[np.ndarray, list[dict[str, Any]]]:
    rng = np.random.default_rng(SEED)
    starts: list[np.ndarray] = []
    rows: list[dict[str, Any]] = []
    priors = getattr(mod, "prior", {})
    attempts = 0
    while len(starts) < WALKERS and attempts < 5000:
        attempts += 1
        cand = np.array(center, dtype=float)
        for idx, name in enumerate(names):
            lo, hi = bounds_for_prior(priors.get(name))
            scale = RADIUS * max(abs(float(center[idx])), 0.2)
            cand[idx] += rng.normal(0.0, scale)
            if math.isfinite(lo):
                cand[idx] = max(cand[idx], lo)
            if math.isfinite(hi):
                cand[idx] = min(cand[idx], hi)
        try:
            lp = float(mod.lprob(cand, linear=True, verbose=False, lprob_seed="set"))
            lprior = float(mod.lprior(cand))
            finite = bool(math.isfinite(lp) and math.isfinite(lprior))
            status = "OK"
            error = ""
        except Exception as exc:  # noqa: BLE001
            lp = math.nan
            lprior = math.nan
            finite = False
            status = f"ERROR:{type(exc).__name__}"
            error = str(exc)
        rows.append(
            {
                "attempt": attempts,
                "accepted_as_start": finite and len(starts) < WALKERS,
                "finite": finite,
                "lprob": lp,
                "lprior": lprior,
                "status": status,
                "error": error,
                "max_abs_delta": float(np.nanmax(np.abs(cand - center))),
            }
        )
        if finite:
            starts.append(cand)
    return np.asarray(starts), rows


def split_rhat(values: np.ndarray) -> float:
    arr = np.asarray(values, dtype=float)
    if arr.ndim != 2:
        return math.nan
    n, m = arr.shape
    if n < 4 or m < 2:
        return math.nan
    half = n // 2
    split = np.concatenate([arr[:half, :], arr[-half:, :]], axis=1)
    n2, m2 = split.shape
    chain_means = np.mean(split, axis=0)
    chain_vars = np.var(split, axis=0, ddof=1)
    W = float(np.mean(chain_vars))
    B = float(n2 * np.var(chain_means, ddof=1))
    if W <= 0 or not math.isfinite(W):
        return math.nan
    var_hat = (n2 - 1) / n2 * W + B / n2
    return float(math.sqrt(max(var_hat / W, 0.0)))


def main() -> int:
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / ".numba_cache"))
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / ".mplconfig"))
    os.environ.setdefault("NUMBA_DISABLE_CACHE", "1")
    (RUN / ".numba_cache").mkdir(exist_ok=True)
    (RUN / ".mplconfig").mkdir(exist_ok=True)
    OUTPUT.mkdir(exist_ok=True)

    result: dict[str, Any] = {
        "question": "Does the D131 no-CBL robustness branch support a finite moving mode-centered bounded mechanics run?",
        "yaml": rel(NO_CBL_YAML),
        "data": rel(NO_CBL_DATA),
        "python": sys.executable,
        "platform": platform.platform(),
        "walkers": WALKERS,
        "steps": STEPS,
        "seed": SEED,
        "radius": RADIUS,
        "nonclaims": [
            "robustness_target_only_not_main_section5",
            "no_posterior_validity",
            "no_active_lamb_cbl_repair",
            "no_full54_restoration",
            "no_final_bgs_truth",
        ],
    }
    start_time = time.time()
    try:
        mod, names, raw_mode, loaded = setup_model()
        import emcee
        import emcwrap as ew
        mode_lprob = float(mod.lprob(raw_mode, linear=True, verbose=False, lprob_seed="set"))
        mode_lprior = float(mod.lprior(raw_mode))
        starts, start_rows = mode_centered_starts(mod, names, raw_mode)
        write_tsv(START_TSV, start_rows, ["attempt", "accepted_as_start", "finite", "lprob", "lprior", "status", "error", "max_abs_delta"])
        if len(starts) != WALKERS:
            raise RuntimeError(f"constructed only {len(starts)} finite starts after {len(start_rows)} attempts")
        if HDF_PATH.exists():
            HDF_PATH.unlink()
        backend = emcee.backends.HDFBackend(str(HDF_PATH))
        backend.reset(WALKERS, int(getattr(mod, "ndim")))
        moves = ew.DIMEMove(aimh_prob=0.1, live_dangerously=True)
        sampler = emcee.EnsembleSampler(WALKERS, int(getattr(mod, "ndim")), lambda x: mod.lprob(x, linear=True, verbose=False, lprob_seed="set"), moves=moves, backend=backend)
        sampler.run_mcmc(starts, STEPS, progress=True, skip_initial_state_check=True)
        with h5py.File(HDF_PATH, "r") as handle:
            chain = np.asarray(handle["mcmc/chain"])
            log_prob = np.asarray(handle["mcmc/log_prob"])
            accepted = np.asarray(handle["mcmc/accepted"])
        param_rows: list[dict[str, Any]] = []
        rhats: list[float] = []
        for idx, name in enumerate(names):
            series = chain[:, :, idx]
            rhat = split_rhat(series)
            rhats.append(rhat)
            param_rows.append(
                {
                    "parameter": name,
                    "mean": float(np.nanmean(series)),
                    "sd": float(np.nanstd(series)),
                    "q05": float(np.nanquantile(series, 0.05)),
                    "q50": float(np.nanquantile(series, 0.50)),
                    "q95": float(np.nanquantile(series, 0.95)),
                    "split_rhat_explanatory": rhat,
                }
            )
        write_tsv(PARAM_TSV, param_rows, ["parameter", "mean", "sd", "q05", "q50", "q95", "split_rhat_explanatory"])
        acc = float(np.asarray(accepted).sum() / max(1, log_prob.size))
        max_rhat = max([x for x in rhats if math.isfinite(x)], default=math.nan)
        summary = {
            "status": "OK",
            "ndim": int(getattr(mod, "ndim")),
            "observables": ",".join(mod.observables),
            "data_rows": int(len(getattr(mod, "data", []))) if hasattr(mod, "data") else "N/A",
            "mode_lprob": mode_lprob,
            "mode_lprior": mode_lprior,
            "finite_starts": len(starts),
            "attempted_starts": len(start_rows),
            "backend": rel(HDF_PATH),
            "chain_shape": json.dumps(list(chain.shape)),
            "log_prob_all_finite": bool(np.isfinite(log_prob).all()),
            "log_prob_start_max": float(np.nanmax([row["lprob"] for row in start_rows if row["accepted_as_start"]])),
            "log_prob_min": float(np.nanmin(log_prob)),
            "log_prob_median": float(np.nanmedian(log_prob)),
            "log_prob_max": float(np.nanmax(log_prob)),
            "accepted_moves": int(np.asarray(accepted).sum()),
            "acceptance_fraction": acc,
            "max_split_rhat_explanatory": max_rhat,
            "mechanics_gate": "PASS" if bool(np.isfinite(log_prob).all()) and acc >= PASS_MIN_ACCEPTANCE else "BLOCK",
        }
        write_tsv(
            SUMMARY_TSV,
            [summary],
            [
                "status",
                "ndim",
                "observables",
                "data_rows",
                "mode_lprob",
                "mode_lprior",
                "finite_starts",
                "attempted_starts",
                "backend",
                "chain_shape",
                "log_prob_all_finite",
                "log_prob_start_max",
                "log_prob_min",
                "log_prob_median",
                "log_prob_max",
                "accepted_moves",
                "acceptance_fraction",
                "max_split_rhat_explanatory",
                "mechanics_gate",
            ],
        )
        result.update(summary)
        result.update(
            {
                "verdict": "D131_NO_CBL_MODE_CENTERED_MECHANICS_PASS_WITH_NONCLAIMS" if summary["mechanics_gate"] == "PASS" else "D131_NO_CBL_MODE_CENTERED_MECHANICS_BLOCKED",
                "summary": rel(SUMMARY_TSV),
                "start_diagnostics": rel(START_TSV),
                "parameter_summary": rel(PARAM_TSV),
                "wall_seconds": time.time() - start_time,
            }
        )
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "status": "ERROR",
                "verdict": "D131_NO_CBL_MODE_CENTERED_MECHANICS_BLOCKED",
                "error_type": type(exc).__name__,
                "error": str(exc),
                "traceback_tail": traceback.format_exc().splitlines()[-80:],
                "wall_seconds": time.time() - start_time,
            }
        )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default), encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0 if result.get("status") == "OK" else 1


if __name__ == "__main__":
    raise SystemExit(main())
