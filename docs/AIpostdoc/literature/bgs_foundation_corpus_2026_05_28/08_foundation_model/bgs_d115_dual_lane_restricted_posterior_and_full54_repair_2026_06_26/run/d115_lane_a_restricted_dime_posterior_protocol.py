#!/usr/bin/env python3
"""D115 Lane A restricted-candidate posterior protocol.

This runner reuses the D110 current-best pydsge mechanics surface:

* D76 restricted 45-row YAML/data/mode;
* D107 executable capital-shock convention;
* D105 dual sorted-root coordinate wrapper;
* author-style ``emcwrap.DIMEMove`` sampler.

It is package-local and diagnostic. It may accept or block Lane A posterior
readiness, but it never certifies full-54 BGS, active ``lamb_cbl``, shock
counterfactuals, or final BGS truth.
"""

from __future__ import annotations

import argparse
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
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
OUTPUT = RUN / "output"
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D91 = FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26"
D110 = FOUNDATION / "bgs_d110_d107_confirmatory_longer_protocol_2026_06_26"
D110_RUNNER = D110 / "run/d110_d107_confirmatory_longer_protocol.py"
D110_RESULT = D110 / "run/d110_d107_confirmatory_longer_protocol_result.json"
D110_RHAT = D110 / "run/d110_smoke_rhat.tsv"

LOCAL_YAML = LOCAL / "bgs_rnk_exo_l68a_d75d_restricted_d115_lane_a.yaml"
LOCAL_DATA = LOCAL / "BGS_est_data_d115_lane_a.csv"
LOCAL_MODE = LOCAL / "d115_lane_a_d75d_mode.mat"

RESULT_JSON = RUN / "d115_lane_a_restricted_dime_posterior_protocol_result.json"
SOURCE_AUDIT = RUN / "d115_lane_a_source_artifact_audit.tsv"
YAML_PATCH_TSV = RUN / "d115_lane_a_yaml_variant_patch.tsv"
COMPAT_PATH = RUN / "d115_lane_a_compatibility_shim_report.tsv"
SETUP_TSV = RUN / "d115_lane_a_setup_summary.tsv"
STARTS_TSV = RUN / "d115_lane_a_start_diagnostics.tsv"
SUMMARY_TSV = RUN / "d115_lane_a_variant_summary.tsv"
WATCHED_TSV = RUN / "d115_lane_a_watched_parameter_summary.tsv"
RHAT_TSV = RUN / "d115_lane_a_split_rhat.tsv"
COORD_RHAT_TSV = RUN / "d115_lane_a_coordinate_rhat.tsv"
ESS_TSV = RUN / "d115_lane_a_rough_ess.tsv"
COMPARISON_TSV = RUN / "d115_lane_a_comparison_summary.tsv"
NODE_CARD = NODE_CARDS / "d115_node_a1_restricted_dime_posterior_protocol.md"

EXPECTED_NDIM = 45
DEFAULT_WALKERS = 96
DEFAULT_STEPS = 512
DEFAULT_RADIUS = 0.06
DEFAULT_SEED = 11501
VARIANT = "d115_lane_a_restricted_dime"
PASS_RHAT_MAX = 1.20
PASS_MIN_ESS = 96.0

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


def fail_result(result: dict[str, Any], step: str, exc: BaseException) -> None:
    result[f"{step}_status"] = "ERROR"
    result[f"{step}_error_type"] = type(exc).__name__
    result[f"{step}_error"] = str(exc)
    result[f"{step}_traceback_tail"] = traceback.format_exc().splitlines()[-50:]


def configure_d110(d110, *, walkers: int, steps: int, radius: float, seed: int) -> None:
    d110.PKG = PKG
    d110.RUN = RUN
    d110.LOCAL = LOCAL
    d110.LOGS = LOGS
    d110.OUTPUT = OUTPUT
    d110.NODE_CARDS = NODE_CARDS
    d110.LOCAL_YAML = LOCAL_YAML
    d110.LOCAL_DATA = LOCAL_DATA
    d110.LOCAL_MODE = LOCAL_MODE
    d110.RESULT_JSON = RESULT_JSON
    d110.SOURCE_AUDIT = SOURCE_AUDIT
    d110.YAML_PATCH_TSV = YAML_PATCH_TSV
    d110.COMPAT_PATH = COMPAT_PATH
    d110.SETUP_TSV = SETUP_TSV
    d110.STARTS_TSV = STARTS_TSV
    d110.SUMMARY_TSV = SUMMARY_TSV
    d110.WATCHED_TSV = WATCHED_TSV
    d110.RHAT_TSV = RHAT_TSV
    d110.COORD_RHAT_TSV = COORD_RHAT_TSV
    d110.COMPARISON_TSV = COMPARISON_TSV
    d110.NODE_CARD = NODE_CARD
    d110.VARIANT = VARIANT
    d110.N_WALKERS = walkers
    d110.TARGET_STEPS = steps
    d110.RADIUS = radius
    d110.SEED = seed
    d110.WATCHED_PARAMS = WATCHED_PARAMS


def rough_ess_1d(values: np.ndarray, max_lag: int = 150) -> float:
    values = np.asarray(values, dtype=float)
    if values.ndim != 2:
        return math.nan
    n_steps, n_chains = values.shape
    if n_steps < 8 or n_chains < 2:
        return math.nan
    centered = values - np.nanmean(values, axis=0, keepdims=True)
    var0 = np.nanmean(centered * centered)
    if not math.isfinite(var0) or var0 <= 0:
        return math.nan
    rho_sum = 0.0
    for lag in range(1, min(max_lag, n_steps - 2) + 1):
        cov = np.nanmean(centered[:-lag, :] * centered[lag:, :])
        rho = float(cov / var0)
        if not math.isfinite(rho) or rho <= 0.0:
            break
        rho_sum += rho
    tau = max(1.0 + 2.0 * rho_sum, 1.0)
    return float((n_steps * n_chains) / tau)


def run_variant(d110, wrapper, ew, coord_mode: np.ndarray, *, walkers: int, steps: int, radius: float, seed: int):
    import emcee

    starts, start_rows = d110.mode_centered_starts(wrapper, coord_mode, target_n=walkers, radius=radius, seed=seed)
    if len(starts) != walkers:
        raise RuntimeError(f"{VARIANT} constructed only {len(starts)} finite starts out of {walkers}")

    backend_path = OUTPUT / f"d115_lane_a_restricted_dime_{walkers}w{steps}.h5"
    if backend_path.exists():
        backend_path.unlink()
    backend = emcee.backends.HDFBackend(str(backend_path))
    backend.reset(walkers, EXPECTED_NDIM)
    moves = ew.DIMEMove(aimh_prob=0.1, live_dangerously=True)
    sampler = emcee.EnsembleSampler(walkers, EXPECTED_NDIM, wrapper.target, moves=moves, backend=backend)
    sampler.run_mcmc(starts, steps, progress=True, skip_initial_state_check=True)

    with h5py.File(backend_path, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"])
        log_prob = np.asarray(handle["mcmc/log_prob"])
        accepted = np.asarray(handle["mcmc/accepted"])

    raw_chain, coord_series = wrapper.raw_chain_from_coord_chain(chain)
    flat_raw = raw_chain.reshape(-1, raw_chain.shape[-1])
    flat_coord = chain.reshape(-1, chain.shape[-1])
    step_delta = np.diff(chain, axis=0)

    rhat_rows: list[dict[str, Any]] = []
    watched_rows: list[dict[str, Any]] = []
    ess_rows: list[dict[str, Any]] = []
    for idx, name in enumerate(wrapper.prior_names):
        series = raw_chain[:, :, idx]
        rhat = d110.split_rhat(series)
        ess = rough_ess_1d(series)
        rhat_rows.append({"variant": VARIANT, "parameter": name, "split_rhat": rhat})
        ess_rows.append({"variant": VARIANT, "parameter": name, "rough_ess": ess})
        if name in WATCHED_PARAMS:
            watched_rows.append(
                {
                    "variant": VARIANT,
                    "parameter": name,
                    "raw_mean": float(np.nanmean(series)),
                    "raw_sd": float(np.nanstd(series)),
                    "raw_min": float(np.nanmin(series)),
                    "raw_max": float(np.nanmax(series)),
                    "split_rhat": rhat,
                    "rough_ess": ess,
                }
            )

    coord_rows = [{"variant": VARIANT, "coordinate": name, "split_rhat": d110.split_rhat(series)} for name, series in coord_series.items()]
    finite_rhats = [row["split_rhat"] for row in rhat_rows if math.isfinite(row["split_rhat"])]
    finite_ess = [row["rough_ess"] for row in ess_rows if math.isfinite(row["rough_ess"])]
    top_rhat = sorted(rhat_rows, key=lambda row: row["split_rhat"] if math.isfinite(row["split_rhat"]) else -math.inf, reverse=True)[:10]
    low_ess = sorted(ess_rows, key=lambda row: row["rough_ess"] if math.isfinite(row["rough_ess"]) else math.inf)[:10]

    summary = {
        "variant": VARIANT,
        "backend_path": rel(backend_path),
        "backend_exists": backend_path.exists(),
        "backend_size_bytes": backend_path.stat().st_size if backend_path.exists() else 0,
        "chain_shape": list(chain.shape),
        "log_prob_finite_count": int(np.isfinite(log_prob).sum()),
        "log_prob_total_count": int(log_prob.size),
        "log_prob_all_finite": bool(np.isfinite(log_prob).all()),
        "log_prob_min": float(np.nanmin(log_prob)),
        "log_prob_max": float(np.nanmax(log_prob)),
        "accepted_moves": int(np.asarray(accepted).sum()),
        "acceptance_fraction": float(np.asarray(accepted).sum() / max(1, walkers * steps)),
        "mean_abs_delta_coord_per_step": float(np.nanmean(np.abs(step_delta))) if step_delta.size else math.nan,
        "coord_min": float(np.nanmin(flat_coord)),
        "coord_max": float(np.nanmax(flat_coord)),
        "raw_min": float(np.nanmin(flat_raw)),
        "raw_max": float(np.nanmax(flat_raw)),
        "split_rhat_max": max(finite_rhats) if finite_rhats else math.nan,
        "split_rhat_above_1p1_count": int(sum(1 for value in finite_rhats if value > 1.1)),
        "split_rhat_above_1p2_count": int(sum(1 for value in finite_rhats if value > PASS_RHAT_MAX)),
        "rough_ess_min": min(finite_ess) if finite_ess else math.nan,
        "rough_ess_below_96_count": int(sum(1 for value in finite_ess if value < PASS_MIN_ESS)),
        "top_rhat_parameters": ",".join(row["parameter"] for row in top_rhat),
        "low_ess_parameters": ",".join(row["parameter"] for row in low_ess),
    }
    return summary, watched_rows, rhat_rows, coord_rows, ess_rows, start_rows


def read_d110_baseline(d110) -> dict[str, Any]:
    baseline = json.loads(D110_RESULT.read_text(encoding="utf-8"))
    d110_rhats = d110.tsv_rhat(D110_RHAT, "d107_confirmatory_longer")
    return {
        "verdict": baseline.get("verdict"),
        "chain_shape": baseline.get("summary", {}).get("chain_shape"),
        "log_prob_finite_count": baseline.get("summary", {}).get("log_prob_finite_count"),
        "log_prob_total_count": baseline.get("summary", {}).get("log_prob_total_count"),
        "accepted_moves": baseline.get("summary", {}).get("accepted_moves"),
        "split_rhat_max": baseline.get("summary", {}).get("raw_smoke_rhat_max"),
        "top10": ",".join(name for name, _ in sorted(d110_rhats.items(), key=lambda item: item[1], reverse=True)[:10]),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--walkers", type=int, default=DEFAULT_WALKERS)
    parser.add_argument("--steps", type=int, default=DEFAULT_STEPS)
    parser.add_argument("--radius", type=float, default=DEFAULT_RADIUS)
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    args = parser.parse_args()

    started = time.time()
    for path in (RUN, LOCAL, LOGS, OUTPUT, NODE_CARDS):
        path.mkdir(parents=True, exist_ok=True)

    result: dict[str, Any] = {
        "phase": "D115-A1",
        "lane": "Lane A restricted posterior protocol",
        "objective": "longer bounded author-style DIME posterior diagnostic for current-best restricted candidate",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "runtime": {"walkers": args.walkers, "steps": args.steps, "radius": args.radius, "seed": args.seed},
        "pass_thresholds": {"split_rhat_max": PASS_RHAT_MAX, "rough_ess_min": PASS_MIN_ESS},
        "non_claims": [
            "restricted_candidate_only",
            "no_full_54_parameter_model",
            "no_active_lamb_cbl_repair",
            "no_source_yaml_or_model_edit",
            "no_shock_extraction",
            "no_counterfactual",
            "no_qe_cbl_headline_replication",
            "no_unique_final_bgs_truth",
        ],
    }

    try:
        d110 = load_module(D110_RUNNER, "d115_d110_runner")
        configure_d110(d110, walkers=args.walkers, steps=args.steps, radius=args.radius, seed=args.seed)
        result["d110_baseline"] = read_d110_baseline(d110)
        if result["d110_baseline"].get("verdict") != "D110_D107_CANDIDATE_STABLE_CURRENT_BEST_MECHANICS_SURFACE":
            result["verdict"] = "D115_LANE_A_BLOCKED_UNEXPECTED_D110_BASELINE"
            result["wall_seconds"] = round(time.time() - started, 6)
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return

        audit = d110.source_artifact_audit()
        result["source_artifact_audit"] = audit
        if audit["missing"]:
            result["verdict"] = "D115_LANE_A_BLOCKED_MISSING_INPUTS"
            result["blocker"] = f"missing inputs: {audit['missing']}"
            result["wall_seconds"] = round(time.time() - started, 6)
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return

        result["local_input_copy"] = d110.copy_inputs()
        d91 = load_module(d110.D91_RUNNER, "d115_d91_runner")
        d91.LOCAL_YAML = LOCAL_YAML
        d91.LOCAL_DATA = LOCAL_DATA
        d91.LOCAL_MODE = LOCAL_MODE
        d91.COMPAT_PATH = COMPAT_PATH
        d91.COMPAT_ROWS = []
        d91.install_numba_cache_shim()
        d91.install_compat_shims()
        d91.install_pydsge_symbol_shim()
        d110.write_tsv(COMPAT_PATH, d91.COMPAT_ROWS, ["shim", "status", "reason"])

        from pydsge import DSGE
        import emcwrap as ew
        from emcwrap.tools import get_prior as get_emc_prior

        mod, loaded = d91.setup_model(DSGE)
        names = d91.prior_names(mod)
        raw_mode, projection_rows, projection_complete, projection_missing = d91.mode_projection(mod, names)
        frozen, log_prior, bptrans, initv, bounds = get_emc_prior(mod.prior, verbose=False)
        z_mode = bptrans(raw_mode, False)
        roundtrip = bptrans(z_mode, True)
        setup_row = {
            "loaded_rows": int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0,
            "ndim": int(getattr(mod, "ndim")),
            "n_priors": len(names),
            "projection_complete": projection_complete,
            "projection_missing": ",".join(projection_missing),
            "roundtrip_max_abs": float(np.nanmax(np.abs(roundtrip - raw_mode))),
            "raw_mode_logprob": float(mod.lprob(raw_mode, linear=True, verbose=False, lprob_seed="set")),
            "seed": args.seed,
            "radius": args.radius,
            "n_walkers": args.walkers,
            "target_steps": args.steps,
        }
        d110.write_tsv(SETUP_TSV, [setup_row], list(setup_row.keys()))
        result["setup"] = setup_row
        result["prior_names"] = names
        if int(getattr(mod, "ndim")) != EXPECTED_NDIM or len(names) != EXPECTED_NDIM or not projection_complete or setup_row["roundtrip_max_abs"] >= 1e-10:
            result["verdict"] = "D115_LANE_A_BLOCKED_SETUP_GATE_FAILED"
            result["wall_seconds"] = round(time.time() - started, 6)
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return

        wrapper = d110.DualSortedRootWrapper(mod=mod, bptrans=bptrans, prior_names=names, prior_specs=mod.prior)
        coord_mode = wrapper.raw_to_coord(raw_mode)
        summary, watched_rows, rhat_rows, coord_rows, ess_rows, start_rows = run_variant(
            d110,
            wrapper,
            ew,
            coord_mode,
            walkers=args.walkers,
            steps=args.steps,
            radius=args.radius,
            seed=args.seed,
        )

        d110.write_tsv(SUMMARY_TSV, [summary], list(summary.keys()))
        d110.write_tsv(WATCHED_TSV, watched_rows, ["variant", "parameter", "raw_mean", "raw_sd", "raw_min", "raw_max", "split_rhat", "rough_ess"])
        d110.write_tsv(RHAT_TSV, rhat_rows, ["variant", "parameter", "split_rhat"])
        d110.write_tsv(COORD_RHAT_TSV, coord_rows, ["variant", "coordinate", "split_rhat"])
        d110.write_tsv(ESS_TSV, ess_rows, ["variant", "parameter", "rough_ess"])
        d110.write_tsv(
            STARTS_TSV,
            start_rows,
            [
                "variant",
                "seed",
                "radius",
                "attempt_index",
                "accepted_start_index",
                "finite",
                "status",
                "raw_logprob",
                "log_jacobian",
                "target_logprob",
                "bond_root_high",
                "bond_root_low",
                "capital_root_high",
                "capital_root_low",
                "coord_min",
                "coord_max",
                "coord_distance_from_mode",
            ],
        )

        finite_and_moved = summary["log_prob_all_finite"] and summary["accepted_moves"] > 0
        rhat_pass = math.isfinite(summary["split_rhat_max"]) and summary["split_rhat_max"] <= PASS_RHAT_MAX
        ess_pass = math.isfinite(summary["rough_ess_min"]) and summary["rough_ess_min"] >= PASS_MIN_ESS
        comparison = {
            "d110_split_rhat_max": result["d110_baseline"].get("split_rhat_max"),
            "d115_split_rhat_max": summary["split_rhat_max"],
            "d115_minus_d110_split_rhat_max": summary["split_rhat_max"] - result["d110_baseline"].get("split_rhat_max"),
            "d115_rough_ess_min": summary["rough_ess_min"],
            "finite_and_moved": finite_and_moved,
            "rhat_pass": rhat_pass,
            "ess_pass": ess_pass,
            "primary_gate_pass": finite_and_moved and rhat_pass and ess_pass,
        }
        d110.write_tsv(COMPARISON_TSV, [comparison], list(comparison.keys()))
        result["summary"] = summary
        result["comparison"] = comparison

        if comparison["primary_gate_pass"]:
            result["verdict"] = "D115_LANE_A_RESTRICTED_POSTERIOR_PROTOCOL_ACCEPTED_DIAGNOSTICALLY"
            result["next_frontier"] = "LANE_B_ACTIVE_LAMBCBL_FULL54_SOURCE_BACKED_REPAIR"
        elif finite_and_moved:
            result["verdict"] = "D115_LANE_A_RESTRICTED_POSTERIOR_PROTOCOL_BLOCKED_BY_MIXING_DIAGNOSTICS"
            result["next_frontier"] = "LANE_A_EXPAND_NOW_LOCALIZE_POSTERIOR_MIXING_BLOCKERS"
        else:
            result["verdict"] = "D115_LANE_A_RESTRICTED_POSTERIOR_PROTOCOL_BLOCKED_BY_RUNTIME"
            result["next_frontier"] = "LANE_A_EXPAND_NOW_RUNTIME_REPAIR"

        NODE_CARD.write_text(
            "# D115 Node A1: Restricted DIME Posterior Protocol\n\n"
            f"Verdict: `{result['verdict']}`.\n\n"
            f"Runtime: `{args.walkers}` walkers x `{args.steps}` steps.\n\n"
            f"Max split R-hat: `{summary['split_rhat_max']}`. Rough min ESS: `{summary['rough_ess_min']}`.\n\n"
            "This node is Lane A only. It does not certify full-54 BGS, active `lamb_cbl`, "
            "shock/counterfactual readiness, or final BGS truth.\n",
            encoding="utf-8",
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d115_lane_a", exc)
        result["verdict"] = "D115_LANE_A_RUNTIME_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "LANE_A_EXPAND_NOW_RUNTIME_REPAIR"

    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
