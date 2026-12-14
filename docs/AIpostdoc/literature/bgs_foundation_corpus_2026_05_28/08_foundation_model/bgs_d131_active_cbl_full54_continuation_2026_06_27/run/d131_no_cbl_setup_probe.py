#!/usr/bin/env python3
"""Bounded setup/loglike probe for the D131 no-CBL robustness variant."""

from __future__ import annotations

import csv
import importlib.util
import json
import math
import os
import platform
import sys
import traceback
from pathlib import Path
from typing import Any

import numpy as np
import h5py


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
LOCAL = PKG / "local_inputs"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
D91_RUNNER = FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26/run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D76_MODE = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/d76_d75d_mode.mat"
NO_CBL_YAML = LOCAL / "bgs_rnk_exo_l68a_d131_no_cbl_observable_robustness.yaml"
NO_CBL_DATA = LOCAL / "BGS_est_data_d131_no_cbl.csv"
RESULT_JSON = RUN / "d131_no_cbl_setup_probe_result.json"
SETUP_TSV = RUN / "d131_no_cbl_setup_summary.tsv"
MODE_TSV = RUN / "d131_no_cbl_mode_projection.tsv"
PRIOR_TSV = RUN / "d131_no_cbl_prior_component.tsv"
START_TSV = RUN / "d131_no_cbl_start_logprob.tsv"
MECH_TSV = RUN / "d131_no_cbl_tiny_mechanics_summary.tsv"
HDF_PATH = RUN / "output/d131_no_cbl_tiny_dime_32w16.h5"
EXPECTED_WALKERS = 32
EXPECTED_STEPS = 16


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


def prior_component_rows(mod, vector: np.ndarray, names: list[str]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for idx, name in enumerate(names):
        value = float(vector[idx])
        lp = math.nan
        finite = "N/A"
        error = "component_logpdf_unavailable_from_raw_pydsge_prior_spec; scalar_mod_lprior_used"
        rows.append(
            {
                "prior_index": idx,
                "parameter": name,
                "value": value,
                "pydsge_prior_spec": str(getattr(mod, "prior", {}).get(name, "")),
                "pydsge_prior_logpdf": lp,
                "finite": finite,
                "error": error,
            }
        )
    return rows


def finite_prior_starts(mod, target_n: int) -> tuple[np.ndarray, list[dict[str, Any]], int]:
    finite: list[np.ndarray] = []
    rows: list[dict[str, Any]] = []
    attempted = 0
    while len(finite) < target_n and attempted < 256:
        draws = mod.get_par("prior", nsamples=min(64, target_n * 4), full=False, verbose=False)
        for draw in draws:
            attempted += 1
            try:
                lp = float(mod.lprob(draw, linear=True, verbose=False, lprob_seed="set"))
                status = "OK"
                error = ""
                is_finite = bool(math.isfinite(lp))
            except Exception as exc:  # noqa: BLE001
                lp = math.nan
                status = f"ERROR:{type(exc).__name__}"
                error = str(exc)
                is_finite = False
            rows.append(
                {
                    "attempt": attempted,
                    "accepted_as_start": is_finite and len(finite) < target_n,
                    "finite_lprob": is_finite,
                    "log_prob": lp,
                    "status": status,
                    "error": error,
                    "draw_min": float(np.nanmin(draw)),
                    "draw_max": float(np.nanmax(draw)),
                }
            )
            if is_finite and len(finite) < target_n:
                finite.append(np.asarray(draw, dtype=float))
            if len(finite) >= target_n:
                break
    return np.asarray(finite), rows, attempted


def main() -> int:
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / ".numba_cache"))
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / ".mplconfig"))
    os.environ.setdefault("NUMBA_DISABLE_CACHE", "1")
    (RUN / ".numba_cache").mkdir(exist_ok=True)
    (RUN / ".mplconfig").mkdir(exist_ok=True)

    result: dict[str, Any] = {
        "question": "Does the source-backed D131 no-CBL robustness variant survive bounded pydsge setup/loglike?",
        "yaml": rel(NO_CBL_YAML),
        "data": rel(NO_CBL_DATA),
        "python": sys.executable,
        "platform": platform.platform(),
        "nonclaims": [
            "robustness_target_only_not_main_section5",
            "no_active_lamb_cbl_repair",
            "no_full54_restoration",
            "no_posterior_validity",
            "no_final_bgs_truth",
        ],
    }
    try:
        d91 = load_module(D91_RUNNER, "d91_runner_for_d131")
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
        prior_rows = prior_component_rows(mod, raw_mode, names) if projection_complete else []
        lprob = float(mod.lprob(raw_mode, linear=True, verbose=False, lprob_seed="set")) if projection_complete else math.nan
        lprior = float(mod.lprior(raw_mode)) if projection_complete else math.nan
        write_tsv(MODE_TSV, projection_rows, ["prior_index", "pydsge_prior_name", "dynare_mode_value", "projection_status"])
        write_tsv(PRIOR_TSV, prior_rows, ["prior_index", "parameter", "value", "pydsge_prior_spec", "pydsge_prior_logpdf", "finite", "error"])
        setup_rows = [
            {
                "status": "OK",
                "ndim": int(getattr(mod, "ndim")),
                "prior_count": len(names),
                "observables": ",".join(mod.observables),
                "data_rows": int(len(data)),
                "loaded_type": type(loaded).__name__,
                "projection_complete": projection_complete,
                "projection_missing": ",".join(projection_missing),
                "mode_lprob": lprob,
                "mode_lprior": lprior,
                "mode_llike_explanatory": lprob - lprior if math.isfinite(lprob) and math.isfinite(lprior) else math.nan,
            }
        ]
        mechanics_status = "SKIPPED"
        mechanics_error = ""
        mechanics_summary: dict[str, Any] = {}
        if projection_complete and math.isfinite(lprob) and math.isfinite(lprior):
            import emcee
            import emcwrap as ew

            HDF_PATH.parent.mkdir(parents=True, exist_ok=True)
            if HDF_PATH.exists():
                HDF_PATH.unlink()
            starts, start_rows, attempted = finite_prior_starts(mod, EXPECTED_WALKERS)
            write_tsv(
                START_TSV,
                start_rows,
                ["attempt", "accepted_as_start", "finite_lprob", "log_prob", "status", "error", "draw_min", "draw_max"],
            )
            if len(starts) == EXPECTED_WALKERS:
                backend = emcee.backends.HDFBackend(str(HDF_PATH))
                backend.reset(EXPECTED_WALKERS, int(getattr(mod, "ndim")))
                moves = ew.DIMEMove(aimh_prob=0.1, live_dangerously=True)
                sampler = emcee.EnsembleSampler(EXPECTED_WALKERS, int(getattr(mod, "ndim")), lambda x: mod.lprob(x, linear=True, verbose=False, lprob_seed="set"), moves=moves, backend=backend)
                sampler.run_mcmc(starts, EXPECTED_STEPS, progress=False, skip_initial_state_check=True)
                with h5py.File(HDF_PATH, "r") as handle:
                    chain = np.asarray(handle["mcmc/chain"])
                    log_prob = np.asarray(handle["mcmc/log_prob"])
                    accepted = np.asarray(handle["mcmc/accepted"])
                mechanics_status = "OK"
                mechanics_summary = {
                    "backend": rel(HDF_PATH),
                    "attempted_starts": attempted,
                    "finite_starts": len(starts),
                    "chain_shape": list(chain.shape),
                    "log_prob_all_finite": bool(np.isfinite(log_prob).all()),
                    "log_prob_min": float(np.nanmin(log_prob)),
                    "log_prob_max": float(np.nanmax(log_prob)),
                    "accepted_moves": int(np.asarray(accepted).sum()),
                    "acceptance_fraction": float(np.asarray(accepted).sum() / max(1, log_prob.size)),
                }
                write_tsv(MECH_TSV, [mechanics_summary], ["backend", "attempted_starts", "finite_starts", "chain_shape", "log_prob_all_finite", "log_prob_min", "log_prob_max", "accepted_moves", "acceptance_fraction"])
            else:
                mechanics_status = "BLOCKED"
                mechanics_error = f"only {len(starts)} finite starts after {attempted} attempts"
        write_tsv(
            SETUP_TSV,
            setup_rows,
            [
                "status",
                "ndim",
                "prior_count",
                "observables",
                "data_rows",
                "loaded_type",
                "projection_complete",
                "projection_missing",
                "mode_lprob",
                "mode_lprior",
                "mode_llike_explanatory",
            ],
        )
        result.update(
            {
                "status": "OK",
                "verdict": "D131_NO_CBL_ROBUSTNESS_SETUP_LOGLIKE_PASS",
                "ndim": int(getattr(mod, "ndim")),
                "prior_count": len(names),
                "observables": mod.observables,
                "data_rows": int(len(data)),
                "projection_complete": projection_complete,
                "projection_missing": projection_missing,
                "mode_lprob": lprob,
                "mode_lprior": lprior,
                "setup_summary": rel(SETUP_TSV),
                "mode_projection": rel(MODE_TSV),
                "prior_components": rel(PRIOR_TSV),
                "mechanics_status": mechanics_status,
                "mechanics_error": mechanics_error,
                "mechanics_summary": mechanics_summary,
                "start_logprob": rel(START_TSV) if START_TSV.exists() else "",
                "tiny_mechanics_summary": rel(MECH_TSV) if MECH_TSV.exists() else "",
            }
        )
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "status": "ERROR",
                "verdict": "D131_NO_CBL_ROBUSTNESS_SETUP_LOGLIKE_BLOCKED",
                "error_type": type(exc).__name__,
                "error": str(exc),
                "traceback_tail": traceback.format_exc().splitlines()[-80:],
            }
        )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default), encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0 if result.get("status") == "OK" else 1


if __name__ == "__main__":
    raise SystemExit(main())
