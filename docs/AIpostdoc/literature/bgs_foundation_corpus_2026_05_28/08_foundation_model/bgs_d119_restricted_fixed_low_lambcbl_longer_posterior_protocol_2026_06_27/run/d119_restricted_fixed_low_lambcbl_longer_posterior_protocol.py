#!/usr/bin/env python3
"""D119 restricted fixed-low lamb_cbl longer posterior protocol.

This continues the D117/D118 selected main lane. It reuses the package-local
D75-D/D76/D110 restricted surface, the D117 repaired DIME diagnostic contract,
and writes fresh D119 artifacts. It does not edit source YAML/data/model files.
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
D117 = FOUNDATION / "bgs_d117_ensemble_diagnostic_contract_and_independent_replicate_preflight_2026_06_27"
D118 = FOUNDATION / "bgs_d118_active_lamb_cbl_model_design_decision_package_2026_06_27"

D91_RUNNER = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D110_RUNNER = D110 / "run/d110_d107_confirmatory_longer_protocol.py"
D117_A1_RESULT = D117 / "run/d117_a1_ensemble_diagnostic_contract_audit_result.json"
D117_A2_RESULT = D117 / "run/d117_a2_lane_a_independent_replicate_preflight_result.json"
D118_CLOSE = D118 / "d118_phase_close_record.md"

LANE_A_YAML = D115 / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted_d115_lane_a.yaml"
LANE_A_DATA = D115 / "local_inputs/BGS_est_data_d115_lane_a.csv"
LANE_A_MODE = D115 / "local_inputs/d115_lane_a_d75d_mode.mat"

RESULT_JSON = RUN / "d119_a1_longer_lane_a_replicates_result.json"
REPLICATE_TSV = RUN / "d119_a1_longer_lane_a_replicate_summary.tsv"
PARAM_TSV = RUN / "d119_a1_longer_lane_a_parameter_replicate_summary.tsv"
WATCHED_TSV = RUN / "d119_a1_longer_lane_a_watched_spread_summary.tsv"
POOLED_TSV = RUN / "d119_a1_longer_lane_a_pooled_parameter_summary.tsv"
NODE_CARD = NODE_CARDS / "d119_node_a1_longer_lane_a_replicates.md"

EXPECTED_NDIM = 45
DEFAULT_WALKERS = 64
DEFAULT_STEPS = 2048
DEFAULT_RADIUS = 0.06
DEFAULT_AIMH = 0.10
DEFAULT_SEEDS = [11901, 11902]
PASS_MIN_ACCEPTANCE = 0.05
MIN_NSTEPS_OVER_50TAU_REPORTABLE = 0.50
MIN_NSTEPS_OVER_50TAU_STRONG = 1.00
MAX_WATCHED_MEDIAN_SPREAD_SD = 2.5
MAX_BEST_LOG_PROB_SPREAD = 10.0
WATCHED_PARAMS = [
    "rho_r",
    "rho_p",
    "mean_l",
    "rho",
    "phi_pi",
    "sig_l",
    "rho_u",
    "rho_lk",
    "phiss",
    "sig_lk",
    "sig_i",
    "rootb1",
    "rootb2",
    "rootk1",
    "rootk2",
    "LEV",
    "pac",
    "theta",
    "phi_y",
    "sig_qe_b",
    "sig_qe_k",
    "sig_cbl",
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
    result[f"{step}_traceback_tail"] = traceback.format_exc().splitlines()[-80:]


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
    d91.LOCAL_YAML = LANE_A_YAML
    d91.LOCAL_DATA = LANE_A_DATA
    d91.LOCAL_MODE = LANE_A_MODE
    d91.COMPAT_PATH = RUN / "d119_a1_compatibility.tsv"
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
    coord_mode = wrapper.raw_to_coord(raw_mode)
    return wrapper, names, loaded, raw_mode, coord_mode


def run_replicate(d110, wrapper, ew, center: np.ndarray, names: list[str], *, seed: int, walkers: int, steps: int, radius: float, aimh_prob: float):
    import emcee

    starts, start_rows = d110.mode_centered_starts(wrapper, center, target_n=walkers, radius=radius, seed=seed)
    if len(starts) != walkers:
        raise RuntimeError(f"seed {seed} constructed only {len(starts)} finite starts")
    backend_path = OUTPUT / f"d119_a1_lane_a_seed{seed}_{walkers}w{steps}.h5"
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
                "q01": float(np.nanquantile(series, 0.01)),
                "q05": float(np.nanquantile(series, 0.05)),
                "q50": float(np.nanquantile(series, 0.50)),
                "q95": float(np.nanquantile(series, 0.95)),
                "q99": float(np.nanquantile(series, 0.99)),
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
        "log_prob_q01": float(np.nanquantile(log_prob, 0.01)),
        "log_prob_q05": float(np.nanquantile(log_prob, 0.05)),
        "log_prob_q50": float(np.nanquantile(log_prob, 0.50)),
        "log_prob_q95": float(np.nanquantile(log_prob, 0.95)),
        "log_prob_q99": float(np.nanquantile(log_prob, 0.99)),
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


def pooled_parameter_summary(param_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    by_param: dict[str, list[dict[str, Any]]] = {}
    for row in param_rows:
        by_param.setdefault(str(row["parameter"]), []).append(row)
    for name, items in sorted(by_param.items()):
        means = np.asarray([float(row["mean"]) for row in items], dtype=float)
        medians = np.asarray([float(row["q50"]) for row in items], dtype=float)
        sds = np.asarray([float(row["sd"]) for row in items], dtype=float)
        tau = np.asarray([float(row["rough_tau"]) for row in items], dtype=float)
        ratios = np.asarray([float(row["nsteps_over_50tau"]) for row in items], dtype=float)
        rows.append(
            {
                "parameter": name,
                "replicates": len(items),
                "mean_of_means": float(np.nanmean(means)),
                "mean_of_medians": float(np.nanmean(medians)),
                "mean_sd": float(np.nanmean(sds)),
                "min_q05": float(np.nanmin([float(row["q05"]) for row in items])),
                "max_q95": float(np.nanmax([float(row["q95"]) for row in items])),
                "max_rough_tau": float(np.nanmax(tau)),
                "min_nsteps_over_50tau": float(np.nanmin(ratios)),
            }
        )
    return rows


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
        "phase": "D119-A1",
        "objective": "restricted fixed-low lamb_cbl longer Lane-A DIME posterior diagnostic",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "runtime": {"walkers": args.walkers, "steps": args.steps, "radius": args.radius, "aimh_prob": args.aimh_prob, "seeds": seeds},
        "pass_thresholds": {
            "min_acceptance_fraction": PASS_MIN_ACCEPTANCE,
            "min_nsteps_over_50tau_reportable": MIN_NSTEPS_OVER_50TAU_REPORTABLE,
            "min_nsteps_over_50tau_strong": MIN_NSTEPS_OVER_50TAU_STRONG,
            "max_watched_median_spread_over_pooled_sd": MAX_WATCHED_MEDIAN_SPREAD_SD,
            "max_best_log_prob_spread": MAX_BEST_LOG_PROB_SPREAD,
        },
        "non_claims": [
            "restricted_45_dimension_lane_only",
            "fixed_low_lamb_cbl_nonclaim",
            "no_active_lamb_cbl_repair",
            "no_full_54_parameter_bgs_model",
            "no_shock_extraction",
            "no_counterfactual",
            "no_qe_cbl_headline_replication",
            "no_final_unique_bgs_truth",
        ],
    }

    try:
        required = [D117_A1_RESULT, D117_A2_RESULT, D118_CLOSE, LANE_A_YAML, LANE_A_DATA, LANE_A_MODE]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result["verdict"] = "D119_A1_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            return
        a1 = load_json(D117_A1_RESULT)
        a2 = load_json(D117_A2_RESULT)
        if a1.get("verdict") != "D117_A1_WALKER_RHAT_GATE_DEMOTED_TO_EXPLANATORY_ONLY":
            result["verdict"] = "D119_A1_BLOCKED_D117_A1_GATE_NOT_REPAIRED"
            result["d117_a1_verdict"] = a1.get("verdict")
            return
        if a2.get("verdict") != "D117_A2_LANE_A_REPLICATE_PREFLIGHT_NOMINATES_LONGER_REPLACEMENT_PROTOCOL":
            result["verdict"] = "D119_A1_BLOCKED_D117_A2_DID_NOT_NOMINATE_LONGER_PROTOCOL"
            result["d117_a2_verdict"] = a2.get("verdict")
            return
        d118_text = D118_CLOSE.read_text(encoding="utf-8")
        if "D118_ACTIVE_LAMBCBL_DECISION_PACKAGE_ACCEPTS_RESTRICTED_MAIN_POSTERIOR_LANE" not in d118_text:
            result["verdict"] = "D119_A1_BLOCKED_D118_DID_NOT_ACCEPT_RESTRICTED_MAIN_LANE"
            return

        d91 = load_module(D91_RUNNER, "d119_a1_d91")
        d110 = load_module(D110_RUNNER, "d119_a1_d110")
        wrapper, names, loaded, raw_mode, coord_mode = setup_wrapper(d91, d110)

        import emcwrap as ew

        replicate_rows: list[dict[str, Any]] = []
        param_rows: list[dict[str, Any]] = []
        for seed in seeds:
            summary, rows, starts = run_replicate(
                d110,
                wrapper,
                ew,
                coord_mode,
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
        pooled_rows = pooled_parameter_summary(param_rows)
        write_tsv(REPLICATE_TSV, replicate_rows, list(replicate_rows[0].keys()))
        write_tsv(
            PARAM_TSV,
            param_rows,
            ["seed", "parameter", "mean", "sd", "q01", "q05", "q50", "q95", "q99", "rough_tau", "nsteps_over_50tau"],
        )
        write_tsv(
            WATCHED_TSV,
            spread_rows,
            ["parameter", "replicates", "median_min", "median_max", "median_spread", "pooled_sd", "median_spread_over_pooled_sd", "replicate_medians"],
        )
        write_tsv(
            POOLED_TSV,
            pooled_rows,
            ["parameter", "replicates", "mean_of_means", "mean_of_medians", "mean_sd", "min_q05", "max_q95", "max_rough_tau", "min_nsteps_over_50tau"],
        )

        finite_moving = all(row["log_prob_all_finite"] and int(row["accepted_moves"]) > 0 for row in replicate_rows)
        acceptance_ok = all(float(row["acceptance_fraction"]) >= PASS_MIN_ACCEPTANCE for row in replicate_rows)
        tau_reportable = all(math.isfinite(float(row["min_nsteps_over_50tau"])) and float(row["min_nsteps_over_50tau"]) >= MIN_NSTEPS_OVER_50TAU_REPORTABLE for row in replicate_rows)
        tau_strong = all(math.isfinite(float(row["min_nsteps_over_50tau"])) and float(row["min_nsteps_over_50tau"]) >= MIN_NSTEPS_OVER_50TAU_STRONG for row in replicate_rows)
        worst_spread = max((float(row["median_spread_over_pooled_sd"]) for row in spread_rows), default=math.nan)
        spread_ok = math.isfinite(worst_spread) and worst_spread <= MAX_WATCHED_MEDIAN_SPREAD_SD
        best_log_prob_spread = float(max(row["log_prob_max"] for row in replicate_rows) - min(row["log_prob_max"] for row in replicate_rows))
        logprob_ok = best_log_prob_spread <= MAX_BEST_LOG_PROB_SPREAD

        result["setup"] = {
            "loaded_rows": int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0,
            "ndim": EXPECTED_NDIM,
            "n_priors": len(names),
            "raw_mode_logprob": float(wrapper.mod.lprob(raw_mode, linear=True, verbose=False, lprob_seed="set")),
            "d117_a2_baseline_verdict": a2.get("verdict"),
        }
        result["replicate_summaries"] = replicate_rows
        result["top_watched_spreads"] = spread_rows[:15]
        result["pooled_parameter_summary_path"] = rel(POOLED_TSV)
        result["decision"] = {
            "finite_moving": finite_moving,
            "acceptance_ok": acceptance_ok,
            "tau_reportable": tau_reportable,
            "tau_strong": tau_strong,
            "watched_spread_ok": spread_ok,
            "logprob_neighborhood_ok": logprob_ok,
            "worst_watched_median_spread_over_pooled_sd": worst_spread,
            "best_log_prob_spread": best_log_prob_spread,
            "restricted_report_support": finite_moving and acceptance_ok and tau_reportable and spread_ok and logprob_ok,
            "posterior_validity_support": finite_moving and acceptance_ok and tau_strong and spread_ok and logprob_ok,
        }
        result["artifacts"] = {
            "replicate_tsv": rel(REPLICATE_TSV),
            "parameter_tsv": rel(PARAM_TSV),
            "watched_tsv": rel(WATCHED_TSV),
            "pooled_tsv": rel(POOLED_TSV),
        }
        if result["decision"]["posterior_validity_support"]:
            result["verdict"] = "D119_A1_RESTRICTED_LONGER_DIAGNOSTIC_STRONG_PASS_PENDING_REPORT_REVIEW"
            result["next_frontier"] = "D119_A2_RESTRICTED_CANDIDATE_REPORT_AND_FINAL_CODE_DOC_GATE_REVIEW"
        elif result["decision"]["restricted_report_support"]:
            result["verdict"] = "D119_A1_RESTRICTED_LONGER_DIAGNOSTIC_SUPPORTS_RESTRICTED_CANDIDATE_REPORT_WITH_LIMITS"
            result["next_frontier"] = "D119_A2_RESTRICTED_CANDIDATE_REPORT_WITH_EXPLICIT_POSTERIOR_LIMITS"
        else:
            result["verdict"] = "D119_A1_RESTRICTED_LONGER_DIAGNOSTIC_BLOCKED"
            result["next_frontier"] = "D119_A1_LOCALIZE_FAILED_DIAGNOSTIC_AND_EXPAND_SAFE_NODE"
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d119_a1", exc)
        result["verdict"] = "D119_A1_RUNTIME_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "D119_A1_RUNTIME_REPAIR_OR_TRUE_BOUNDARY_REVIEW"
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        NODE_CARD.write_text(
            "# D119 Node A1: Longer Lane-A Restricted Replicates\n\n"
            f"Verdict: `{result.get('verdict', 'UNKNOWN')}`.\n\n"
            f"Next frontier: `{result.get('next_frontier', 'UNKNOWN')}`.\n\n"
            "This node tests the restricted fixed-low-`lamb_cbl` main lane under the D117 repaired DIME "
            "diagnostic contract. It does not certify active `lamb_cbl`, full-54 BGS truth, shock extraction, "
            "counterfactual readiness, QE/CBL headline replication, or final unique BGS truth.\n",
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()
