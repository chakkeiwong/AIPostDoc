#!/usr/bin/env python3
"""D117-B2 B16 independent-replicate preflight.

This is a bounded Lane-B repaired-contract diagnostic. It starts from the best
sampled coordinate in the existing D115-B16 backend and runs two independent
short DIME ensembles. It does not certify posterior convergence or repair
active lamb_cbl.
"""

from __future__ import annotations

import argparse
import csv
import importlib.util
import json
import math
import os
import platform
import subprocess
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
OUTPUT = RUN / "output"
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D91 = FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26"
D110 = FOUNDATION / "bgs_d110_d107_confirmatory_longer_protocol_2026_06_26"
D115 = FOUNDATION / "bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26"
D91_RUNNER = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D110_RUNNER = D110 / "run/d110_d107_confirmatory_longer_protocol.py"
D117_B1_RESULT = RUN / "d117_b1_b16_repaired_contract_existing_backend_audit_result.json"

B5_YAML = D115 / "local_inputs/bgs_rnk_exo_l68a_d75d_d115_b5_sw_prior_center_coupling.yaml"
B5_DATA = D115 / "local_inputs/BGS_est_data_d115_lane_b5.csv"
B5_MODE = D115 / "local_inputs/d115_lane_b5_d75d_mode.mat"
B16_BACKEND = D115 / "run/output/d115_lane_b16_b11_best_recenter_dime_64w256.h5"
B16_RESULT = D115 / "run/d115_lane_b16_b11_best_recenter_sensitivity_probe_result.json"

RESULT_JSON = RUN / "d117_b2_b16_independent_replicate_preflight_result.json"
REPLICATE_TSV = RUN / "d117_b2_b16_replicate_summary.tsv"
PARAM_TSV = RUN / "d117_b2_b16_parameter_replicate_summary.tsv"
WATCHED_TSV = RUN / "d117_b2_b16_watched_spread_summary.tsv"
NODE_CARD = NODE_CARDS / "d117_node_b2_b16_independent_replicate_preflight.md"

EXPECTED_NDIM = 45
DEFAULT_WALKERS = 64
DEFAULT_STEPS = 192
DEFAULT_RADIUS = 0.04
DEFAULT_AIMH = 0.10
DEFAULT_SEEDS = [11741, 11742]
PASS_MIN_ACCEPTANCE = 0.05
PREFLIGHT_TAU_RATIO_FLOOR = 0.05
MAX_WATCHED_MEDIAN_SPREAD_SD = 2.5
WATCHED_PARAMS = [
    "phiss",
    "phi_y",
    "rho_lk",
    "i_p",
    "rho_r",
    "mu_p",
    "theta",
    "rho",
    "kap_tau",
    "psi",
    "rho_u",
    "rho_cbl",
    "phi_dy",
    "phi_pi",
    "zeta_p",
    "LEV",
    "mean_l",
    "rootb1",
    "rootb2",
    "rootk1",
    "rootk2",
    "sig_z",
    "sig_i",
    "sig_lk",
    "sig_g",
    "sig_cbl",
    "pac",
]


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


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def fail_result(result: dict[str, Any], step: str, exc: BaseException) -> None:
    result[f"{step}_status"] = "ERROR"
    result[f"{step}_error_type"] = type(exc).__name__
    result[f"{step}_error"] = str(exc)
    result[f"{step}_traceback_tail"] = traceback.format_exc().splitlines()[-60:]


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


def setup_wrapper(d91, d110):
    d91.LOCAL_YAML = B5_YAML
    d91.LOCAL_DATA = B5_DATA
    d91.LOCAL_MODE = B5_MODE
    d91.COMPAT_PATH = RUN / "d117_b2_compatibility.tsv"
    d91.COMPAT_ROWS = []
    d91.install_numba_cache_shim()
    d91.install_compat_shims()
    d91.install_pydsge_symbol_shim()

    from emcwrap.tools import get_prior as get_emc_prior
    from pydsge import DSGE

    mod, loaded = d91.setup_model(DSGE)
    names = d91.prior_names(mod)
    raw_mode, projection_rows, projection_complete, projection_missing = d91.mode_projection(mod, names)
    if int(getattr(mod, "ndim")) != EXPECTED_NDIM or len(names) != EXPECTED_NDIM or not projection_complete:
        raise RuntimeError(f"setup gate failed: ndim={getattr(mod, 'ndim')} names={len(names)} missing={projection_missing}")
    frozen, log_prior, bptrans, initv, bounds = get_emc_prior(mod.prior, verbose=False)
    wrapper = d110.DualSortedRootWrapper(mod=mod, bptrans=bptrans, prior_names=names, prior_specs=mod.prior)
    return wrapper, names, loaded


def reconstruct_b16_center(wrapper) -> tuple[np.ndarray, dict[str, Any]]:
    with h5py.File(B16_BACKEND, "r") as handle:
        coord_chain = np.asarray(handle["mcmc/chain"])
        log_prob = np.asarray(handle["mcmc/log_prob"])
    if coord_chain.shape[-1] != EXPECTED_NDIM or not np.isfinite(log_prob).all():
        raise RuntimeError(f"B16 backend failed finite/dimension gate: {coord_chain.shape}")
    flat = int(np.nanargmax(log_prob.reshape(-1)))
    step, walker = np.unravel_index(flat, log_prob.shape)
    center = np.asarray(coord_chain[step, walker, :], dtype=float)
    return center, {
        "best_step": int(step),
        "best_walker": int(walker),
        "best_log_prob": float(log_prob[step, walker]),
        "target_at_center": float(wrapper.target(center)),
    }


def run_replicate(d110, wrapper, ew, center: np.ndarray, names: list[str], *, seed: int, walkers: int, steps: int, radius: float, aimh_prob: float):
    import emcee

    starts, start_rows = d110.mode_centered_starts(wrapper, center, target_n=walkers, radius=radius, seed=seed)
    if len(starts) != walkers:
        raise RuntimeError(f"seed {seed} constructed only {len(starts)} finite starts")
    backend_path = OUTPUT / f"d117_b2_b16_seed{seed}_{walkers}w{steps}.h5"
    if backend_path.exists():
        raise RuntimeError(f"artifact overwrite ambiguity: {backend_path}")
    backend = emcee.backends.HDFBackend(str(backend_path))
    backend.reset(walkers, EXPECTED_NDIM)
    moves = ew.DIMEMove(aimh_prob=aimh_prob, live_dangerously=True)
    sampler = emcee.EnsembleSampler(walkers, EXPECTED_NDIM, wrapper.target, moves=moves, backend=backend)
    sampler.run_mcmc(starts, steps, progress=True, skip_initial_state_check=True)
    with h5py.File(backend_path, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"])
        log_prob = np.asarray(handle["mcmc/log_prob"])
        accepted = np.asarray(handle["mcmc/accepted"])
    raw_chain, coord_series = wrapper.raw_chain_from_coord_chain(chain)
    param_rows: list[dict[str, Any]] = []
    tau_values: list[float] = []
    for idx, name in enumerate(names):
        series = raw_chain[:, :, idx]
        tau = rough_integrated_time(series)
        tau_values.append(tau)
        param_rows.append(
            {
                "seed": seed,
                "parameter": name,
                "mean": float(np.nanmean(series)),
                "sd": float(np.nanstd(series)),
                "q05": float(np.nanquantile(series, 0.05)),
                "q50": float(np.nanquantile(series, 0.50)),
                "q95": float(np.nanquantile(series, 0.95)),
                "rough_tau": tau,
                "nsteps_over_50tau": float(steps / (50.0 * tau)) if math.isfinite(tau) and tau > 0 else math.nan,
            }
        )
    finite_tau = [value for value in tau_values if math.isfinite(value) and value > 0]
    summary = {
        "seed": seed,
        "walkers": walkers,
        "steps": steps,
        "radius": radius,
        "aimh_prob": aimh_prob,
        "backend": rel(backend_path),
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
        "min_nsteps_over_50tau": min((steps / (50.0 * value) for value in finite_tau), default=math.nan),
        "rough_tau_over_nsteps_max": max((value / steps for value in finite_tau), default=math.nan),
    }
    return summary, param_rows, start_rows


def watched_spread(param_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    by_param: dict[str, list[dict[str, Any]]] = {}
    for row in param_rows:
        by_param.setdefault(str(row["parameter"]), []).append(row)
    for name in WATCHED_PARAMS:
        items = by_param.get(name, [])
        if len(items) < 2:
            continue
        medians = np.asarray([float(row["q50"]) for row in items], dtype=float)
        widths = np.asarray([max(float(row["sd"]), 1e-12) for row in items], dtype=float)
        pooled_sd = float(np.sqrt(np.nanmean(widths * widths)))
        median_spread = float(np.nanmax(medians) - np.nanmin(medians))
        rows.append(
            {
                "parameter": name,
                "replicates": len(items),
                "median_min": float(np.nanmin(medians)),
                "median_max": float(np.nanmax(medians)),
                "median_spread": median_spread,
                "pooled_sd": pooled_sd,
                "median_spread_over_pooled_sd": median_spread / pooled_sd if pooled_sd > 0 else math.inf,
                "replicate_medians": ",".join(f"{value:.8g}" for value in medians),
            }
        )
    return sorted(rows, key=lambda row: float(row["median_spread_over_pooled_sd"]), reverse=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--walkers", type=int, default=DEFAULT_WALKERS)
    parser.add_argument("--steps", type=int, default=DEFAULT_STEPS)
    parser.add_argument("--radius", type=float, default=DEFAULT_RADIUS)
    parser.add_argument("--aimh-prob", type=float, default=DEFAULT_AIMH)
    parser.add_argument("--seeds", default=",".join(str(seed) for seed in DEFAULT_SEEDS))
    args = parser.parse_args()
    seeds = [int(item.strip()) for item in args.seeds.split(",") if item.strip()]
    started = time.time()
    for path in (RUN, OUTPUT, NODE_CARDS):
        path.mkdir(parents=True, exist_ok=True)

    result: dict[str, Any] = {
        "phase": "D117-B2",
        "objective": "B16 independent-replicate DIME repaired-contract preflight",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "runtime": {"walkers": args.walkers, "steps": args.steps, "radius": args.radius, "aimh_prob": args.aimh_prob, "seeds": seeds},
        "pass_thresholds": {
            "min_acceptance_fraction": PASS_MIN_ACCEPTANCE,
            "preflight_min_nsteps_over_50tau_floor": PREFLIGHT_TAU_RATIO_FLOOR,
            "max_watched_median_spread_over_pooled_sd": MAX_WATCHED_MEDIAN_SPREAD_SD,
        },
        "non_claims": [
            "preflight_only",
            "no_posterior_validity",
            "no_final_bgs_code",
            "no_final_bgs_doc",
            "no_active_lamb_cbl_repair",
            "no_full_54_parameter_model",
            "no_shock_extraction",
            "no_counterfactual",
            "no_final_bgs_truth",
        ],
    }
    try:
        missing = [rel(path) for path in [D117_B1_RESULT, B5_YAML, B5_DATA, B5_MODE, B16_BACKEND, B16_RESULT] if not path.exists()]
        if missing:
            result["verdict"] = "D117_B2_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            return
        b1 = load_json(D117_B1_RESULT)
        if b1.get("verdict") != "D117_B1_B16_REPAIRED_CONTRACT_COMPARABLE_NOMINATES_BOUNDED_REPLICATE_PREFLIGHT":
            result["verdict"] = "D117_B2_BLOCKED_B1_DID_NOT_NOMINATE_REPLICATE_PREFLIGHT"
            result["b1_verdict"] = b1.get("verdict")
            return
        d91 = load_module(D91_RUNNER, "d117_b2_d91")
        d110 = load_module(D110_RUNNER, "d117_b2_d110")
        wrapper, names, loaded = setup_wrapper(d91, d110)
        center, center_manifest = reconstruct_b16_center(wrapper)

        import emcwrap as ew

        replicate_rows: list[dict[str, Any]] = []
        param_rows: list[dict[str, Any]] = []
        for seed in seeds:
            summary, rows, starts = run_replicate(
                d110,
                wrapper,
                ew,
                center,
                names,
                seed=seed,
                walkers=args.walkers,
                steps=args.steps,
                radius=args.radius,
                aimh_prob=args.aimh_prob,
            )
            replicate_rows.append(summary)
            param_rows.extend(rows)
        spread_rows = watched_spread(param_rows)
        write_tsv(REPLICATE_TSV, replicate_rows, list(replicate_rows[0].keys()))
        write_tsv(PARAM_TSV, param_rows, ["seed", "parameter", "mean", "sd", "q05", "q50", "q95", "rough_tau", "nsteps_over_50tau"])
        write_tsv(
            WATCHED_TSV,
            spread_rows,
            ["parameter", "replicates", "median_min", "median_max", "median_spread", "pooled_sd", "median_spread_over_pooled_sd", "replicate_medians"],
        )
        finite_moving = all(row["log_prob_all_finite"] and int(row["accepted_moves"]) > 0 for row in replicate_rows)
        acceptance_ok = all(float(row["acceptance_fraction"]) >= PASS_MIN_ACCEPTANCE for row in replicate_rows)
        tau_interpretable = all(math.isfinite(float(row["min_nsteps_over_50tau"])) and float(row["min_nsteps_over_50tau"]) >= PREFLIGHT_TAU_RATIO_FLOOR for row in replicate_rows)
        worst_spread = max((float(row["median_spread_over_pooled_sd"]) for row in spread_rows), default=math.nan)
        spread_ok = math.isfinite(worst_spread) and worst_spread <= MAX_WATCHED_MEDIAN_SPREAD_SD
        best_log_prob_spread = float(max(row["log_prob_max"] for row in replicate_rows) - min(row["log_prob_max"] for row in replicate_rows))
        result["setup"] = {
            "loaded_rows": int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0,
            "ndim": EXPECTED_NDIM,
            "n_priors": len(names),
        }
        result["center_manifest"] = center_manifest
        result["replicate_summaries"] = replicate_rows
        result["top_watched_spreads"] = spread_rows[:12]
        result["decision"] = {
            "finite_moving": finite_moving,
            "acceptance_ok": acceptance_ok,
            "tau_interpretable_preflight": tau_interpretable,
            "watched_spread_ok": spread_ok,
            "worst_watched_median_spread_over_pooled_sd": worst_spread,
            "best_log_prob_spread": best_log_prob_spread,
            "preflight_pass": finite_moving and acceptance_ok and tau_interpretable and spread_ok,
        }
        result["artifacts"] = {
            "replicate_tsv": rel(REPLICATE_TSV),
            "parameter_tsv": rel(PARAM_TSV),
            "watched_tsv": rel(WATCHED_TSV),
        }
        if result["decision"]["preflight_pass"]:
            result["verdict"] = "D117_B2_B16_REPLICATE_PREFLIGHT_NOMINATES_LONGER_REPLACEMENT_PROTOCOL"
            result["next_frontier"] = "D117_CLOSE_REPAIRED_DIAGNOSTIC_CONTRACT_WITH_ACTIVE_LAMBCBL_MODEL_DESIGN_BLOCKER"
        else:
            result["verdict"] = "D117_B2_B16_REPLICATE_PREFLIGHT_BLOCKED_BY_REPLICATE_INCOMPATIBILITY"
            result["next_frontier"] = "D117_B3_LOCALIZE_B16_REPLICATE_INCOMPATIBILITY"
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d117_b2", exc)
        result["verdict"] = "D117_B2_RUNTIME_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "D117_B2_RUNTIME_REPAIR"
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        NODE_CARD.write_text(
            "# D117 Node B2: B16 Independent-Replicate Preflight\n\n"
            f"Verdict: `{result.get('verdict', 'UNKNOWN')}`.\n\n"
            f"Next frontier: `{result.get('next_frontier', 'UNKNOWN')}`.\n\n"
            "This bounded Lane-B preflight does not certify posterior validity, final BGS code/doc, "
            "active `lamb_cbl`, full-54 truth, shock extraction, or counterfactual readiness.\n",
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()
