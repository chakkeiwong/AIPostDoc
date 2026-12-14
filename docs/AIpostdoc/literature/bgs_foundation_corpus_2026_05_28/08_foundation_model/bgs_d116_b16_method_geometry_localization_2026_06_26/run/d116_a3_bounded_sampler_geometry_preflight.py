#!/usr/bin/env python3
"""D116-A3 bounded sampler-geometry preflight around the B16 best point.

This diagnostic uses short, predeclared DIME runs to test whether B16's
method geometry is sensitive to start radius or AIMH mixture. It is not a
posterior protocol and cannot certify convergence.
"""

from __future__ import annotations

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

B5_YAML = D115 / "local_inputs/bgs_rnk_exo_l68a_d75d_d115_b5_sw_prior_center_coupling.yaml"
B5_DATA = D115 / "local_inputs/BGS_est_data_d115_lane_b5.csv"
B5_MODE = D115 / "local_inputs/d115_lane_b5_d75d_mode.mat"
B16_RESULT = D115 / "run/d115_lane_b16_b11_best_recenter_sensitivity_probe_result.json"
B16_BACKEND = D115 / "run/output/d115_lane_b16_b11_best_recenter_dime_64w256.h5"
A1_RESULT = RUN / "d116_a1_b16_window_representation_localization_result.json"
A2_RESULT = RUN / "d116_a2_terminal_cluster_drift_decomposition_result.json"

RESULT_JSON = RUN / "d116_a3_bounded_sampler_geometry_preflight_result.json"
SUMMARY_TSV = RUN / "d116_a3_sampler_geometry_summary.tsv"
RHAT_TSV = RUN / "d116_a3_sampler_geometry_rhat.tsv"
ESS_TSV = RUN / "d116_a3_sampler_geometry_ess.tsv"
STARTS_TSV = RUN / "d116_a3_sampler_geometry_starts.tsv"
WINDOW_TSV = RUN / "d116_a3_sampler_geometry_windows.tsv"
NODE_CARD = NODE_CARDS / "d116_node_a3_bounded_sampler_geometry_preflight.md"

EXPECTED_NDIM = 45
PASS_RHAT_MAX = 1.20
PASS_MIN_ESS = 64.0
MATERIAL_RHAT_IMPROVEMENT = 0.10
WINDOWS = [
    ("full", 0.0, 1.0),
    ("drop50", 0.50, 1.0),
    ("last25", 0.75, 1.0),
]
CONFIGS = [
    {"config": "baseline_short", "walkers": 64, "steps": 128, "radius": 0.04, "aimh_prob": 0.10, "seed": 11631},
    {"config": "tight_radius", "walkers": 64, "steps": 128, "radius": 0.015, "aimh_prob": 0.10, "seed": 11632},
    {"config": "wide_radius", "walkers": 64, "steps": 128, "radius": 0.08, "aimh_prob": 0.10, "seed": 11633},
    {"config": "high_aimh", "walkers": 64, "steps": 128, "radius": 0.04, "aimh_prob": 0.30, "seed": 11634},
]
WATCHED_PARAMS = [
    "phiss",
    "rho_p",
    "tpr_beta",
    "rho_u",
    "psi",
    "rho_lk",
    "mu_p",
    "mean_Pi",
    "rootb1",
    "rootb2",
    "sig_z",
    "sig_qe_b",
    "LEV",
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


def split_rhat(values: np.ndarray) -> float:
    values = np.asarray(values, dtype=float)
    if values.ndim != 2 or values.shape[0] < 4 or values.shape[1] < 2:
        return math.nan
    half = values.shape[0] // 2
    split = np.concatenate([values[:half, :].T, values[-half:, :].T], axis=0)
    n = split.shape[1]
    if n < 2:
        return math.nan
    chain_means = split.mean(axis=1)
    chain_vars = split.var(axis=1, ddof=1)
    w = chain_vars.mean()
    if not math.isfinite(w) or w <= 0:
        return math.nan
    b = n * chain_means.var(ddof=1)
    var_hat = ((n - 1) / n) * w + b / n
    return float(math.sqrt(max(var_hat / w, 0.0)))


def rough_ess_1d(values: np.ndarray, max_lag: int = 80) -> float:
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


def window_slice(n_steps: int, start_frac: float, end_frac: float) -> slice:
    start = int(math.floor(n_steps * start_frac))
    end = int(math.floor(n_steps * end_frac))
    start = max(0, min(start, n_steps - 2))
    end = max(start + 2, min(end, n_steps))
    return slice(start, end)


def setup_wrapper(d91, d110):
    d91.LOCAL_YAML = B5_YAML
    d91.LOCAL_DATA = B5_DATA
    d91.LOCAL_MODE = B5_MODE
    d91.COMPAT_PATH = RUN / "d116_a3_compatibility.tsv"
    d91.COMPAT_ROWS = []
    d91.install_numba_cache_shim()
    d91.install_compat_shims()
    d91.install_pydsge_symbol_shim()

    from emcwrap.tools import get_prior as get_emc_prior
    from pydsge import DSGE

    mod, loaded = d91.setup_model(DSGE)
    names = d91.prior_names(mod)
    if int(getattr(mod, "ndim")) != EXPECTED_NDIM or len(names) != EXPECTED_NDIM:
        raise RuntimeError(f"dimension gate failed: ndim={getattr(mod, 'ndim')} priors={len(names)}")
    frozen, log_prior, bptrans, initv, bounds = get_emc_prior(mod.prior, verbose=False)
    wrapper = d110.DualSortedRootWrapper(mod=mod, bptrans=bptrans, prior_names=names, prior_specs=mod.prior)
    return wrapper, names, loaded


def reconstruct_b16_best(wrapper) -> tuple[np.ndarray, dict[str, Any]]:
    with h5py.File(B16_BACKEND, "r") as handle:
        coord_chain = np.asarray(handle["mcmc/chain"])
        log_prob = np.asarray(handle["mcmc/log_prob"])
    if coord_chain.shape[-1] != EXPECTED_NDIM or not np.isfinite(log_prob).all():
        raise RuntimeError("B16 backend failed finite/dimension gate")
    flat = int(np.nanargmax(log_prob.reshape(-1)))
    step, walker = np.unravel_index(flat, log_prob.shape)
    center = np.asarray(coord_chain[step, walker, :], dtype=float)
    return center, {
        "best_step": int(step),
        "best_walker": int(walker),
        "best_log_prob": float(log_prob[step, walker]),
        "target_at_center": float(wrapper.target(center)),
    }


def run_config(d110, wrapper, ew, center: np.ndarray, names: list[str], config: dict[str, Any]):
    import emcee

    starts, start_rows = d110.mode_centered_starts(
        wrapper,
        center,
        target_n=int(config["walkers"]),
        radius=float(config["radius"]),
        seed=int(config["seed"]),
    )
    if len(starts) != int(config["walkers"]):
        raise RuntimeError(f"{config['config']} constructed only {len(starts)} finite starts")
    backend_path = OUTPUT / f"d116_a3_{config['config']}_{config['walkers']}w{config['steps']}.h5"
    if backend_path.exists():
        raise RuntimeError(f"artifact overwrite ambiguity: {backend_path}")
    backend = emcee.backends.HDFBackend(str(backend_path))
    backend.reset(int(config["walkers"]), EXPECTED_NDIM)
    moves = ew.DIMEMove(aimh_prob=float(config["aimh_prob"]), live_dangerously=True)
    sampler = emcee.EnsembleSampler(int(config["walkers"]), EXPECTED_NDIM, wrapper.target, moves=moves, backend=backend)
    sampler.run_mcmc(starts, int(config["steps"]), progress=True, skip_initial_state_check=True)
    with h5py.File(backend_path, "r") as handle:
        coord_chain = np.asarray(handle["mcmc/chain"])
        log_prob = np.asarray(handle["mcmc/log_prob"])
        accepted = np.asarray(handle["mcmc/accepted"])
    raw_chain, coord_series = wrapper.raw_chain_from_coord_chain(coord_chain)
    rhat_rows: list[dict[str, Any]] = []
    ess_rows: list[dict[str, Any]] = []
    for idx, name in enumerate(names):
        rhat_rows.append({"config": config["config"], "parameter": name, "split_rhat": split_rhat(raw_chain[:, :, idx])})
        ess_rows.append({"config": config["config"], "parameter": name, "rough_ess": rough_ess_1d(raw_chain[:, :, idx])})
    finite_rhats = [row["split_rhat"] for row in rhat_rows if math.isfinite(row["split_rhat"])]
    finite_ess = [row["rough_ess"] for row in ess_rows if math.isfinite(row["rough_ess"])]
    window_rows: list[dict[str, Any]] = []
    for window, start_frac, end_frac in WINDOWS:
        sl = window_slice(raw_chain.shape[0], start_frac, end_frac)
        vals = [split_rhat(raw_chain[sl, :, idx]) for idx in range(raw_chain.shape[2])]
        finite = [v for v in vals if math.isfinite(v)]
        lp = log_prob[sl, :]
        window_rows.append(
            {
                "config": config["config"],
                "window": window,
                "split_rhat_max": max(finite) if finite else math.nan,
                "split_rhat_above_1p2_count": int(sum(1 for v in finite if v > PASS_RHAT_MAX)),
                "log_prob_min": float(np.nanmin(lp)),
                "log_prob_max": float(np.nanmax(lp)),
            }
        )
    top_rhat = sorted(rhat_rows, key=lambda row: row["split_rhat"] if math.isfinite(row["split_rhat"]) else -math.inf, reverse=True)[:12]
    low_ess = sorted(ess_rows, key=lambda row: row["rough_ess"] if math.isfinite(row["rough_ess"]) else math.inf)[:12]
    summary = {
        "config": config["config"],
        "walkers": int(config["walkers"]),
        "steps": int(config["steps"]),
        "radius": float(config["radius"]),
        "aimh_prob": float(config["aimh_prob"]),
        "seed": int(config["seed"]),
        "backend": rel(backend_path),
        "chain_shape": json.dumps(list(coord_chain.shape)),
        "log_prob_all_finite": bool(np.isfinite(log_prob).all()),
        "log_prob_min": float(np.nanmin(log_prob)),
        "log_prob_max": float(np.nanmax(log_prob)),
        "accepted_moves": int(np.asarray(accepted).sum()),
        "acceptance_fraction": float(np.asarray(accepted).sum() / max(1, coord_chain.shape[0] * coord_chain.shape[1])),
        "split_rhat_max": max(finite_rhats) if finite_rhats else math.nan,
        "split_rhat_above_1p2_count": int(sum(1 for v in finite_rhats if v > PASS_RHAT_MAX)),
        "rough_ess_min": min(finite_ess) if finite_ess else math.nan,
        "rough_ess_below_gate_count": int(sum(1 for v in finite_ess if v < PASS_MIN_ESS)),
        "top_rhat_parameters": ",".join(row["parameter"] for row in top_rhat),
        "low_ess_parameters": ",".join(row["parameter"] for row in low_ess),
    }
    for row in start_rows:
        row["config"] = config["config"]
    return summary, rhat_rows, ess_rows, start_rows, window_rows


def main() -> None:
    started = time.time()
    for path in (RUN, OUTPUT, NODE_CARDS):
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D116-A3",
        "objective": "bounded sampler-geometry preflight around B16 best point",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "configs": CONFIGS,
        "pass_thresholds": {"split_rhat_max": PASS_RHAT_MAX, "rough_ess_min": PASS_MIN_ESS, "material_rhat_improvement": MATERIAL_RHAT_IMPROVEMENT},
        "non_claims": [
            "short_bounded_sampler_preflight_only",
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
        missing = [rel(path) for path in (D91_RUNNER, D110_RUNNER, B5_YAML, B5_DATA, B5_MODE, B16_RESULT, B16_BACKEND, A1_RESULT, A2_RESULT) if not path.exists()]
        if missing:
            result["verdict"] = "D116_A3_BLOCKED_MISSING_INPUTS"
            result["missing"] = missing
            return
        b16 = json.loads(B16_RESULT.read_text(encoding="utf-8"))
        a1 = json.loads(A1_RESULT.read_text(encoding="utf-8"))
        a2 = json.loads(A2_RESULT.read_text(encoding="utf-8"))
        result["b16_verdict"] = b16.get("verdict")
        result["a1_verdict"] = a1.get("verdict")
        result["a2_verdict"] = a2.get("verdict")
        d91 = load_module(D91_RUNNER, "d116_a3_d91_runner")
        d110 = load_module(D110_RUNNER, "d116_a3_d110_runner")
        wrapper, names, loaded = setup_wrapper(d91, d110)
        result["setup"] = {
            "loaded_rows": int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0,
            "ndim": EXPECTED_NDIM,
            "n_priors": len(names),
        }
        center, center_manifest = reconstruct_b16_best(wrapper)
        result["center_manifest"] = center_manifest
        import emcwrap as ew

        summaries: list[dict[str, Any]] = []
        rhat_rows: list[dict[str, Any]] = []
        ess_rows: list[dict[str, Any]] = []
        start_rows: list[dict[str, Any]] = []
        window_rows: list[dict[str, Any]] = []
        for config in CONFIGS:
            summary, rhats, ess, starts, windows = run_config(d110, wrapper, ew, center, names, config)
            summaries.append(summary)
            rhat_rows.extend(rhats)
            ess_rows.extend(ess)
            start_rows.extend(starts)
            window_rows.extend(windows)
        write_tsv(SUMMARY_TSV, summaries, list(summaries[0].keys()))
        write_tsv(RHAT_TSV, rhat_rows, ["config", "parameter", "split_rhat"])
        write_tsv(ESS_TSV, ess_rows, ["config", "parameter", "rough_ess"])
        write_tsv(
            STARTS_TSV,
            start_rows,
            [
                "config",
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
        write_tsv(WINDOW_TSV, window_rows, ["config", "window", "split_rhat_max", "split_rhat_above_1p2_count", "log_prob_min", "log_prob_max"])
        b16_rhat = float((b16.get("summary") or {}).get("split_rhat_max", math.nan))
        best = min(summaries, key=lambda row: row["split_rhat_max"] if math.isfinite(row["split_rhat_max"]) else math.inf)
        result["summary_rows"] = summaries
        result["artifacts"] = {
            "summary_tsv": rel(SUMMARY_TSV),
            "rhat_tsv": rel(RHAT_TSV),
            "ess_tsv": rel(ESS_TSV),
            "starts_tsv": rel(STARTS_TSV),
            "window_tsv": rel(WINDOW_TSV),
        }
        result["decision"] = {
            "b16_split_rhat_max": b16_rhat,
            "best_config": best["config"],
            "best_config_split_rhat_max": best["split_rhat_max"],
            "best_minus_b16_split_rhat_max": best["split_rhat_max"] - b16_rhat if math.isfinite(b16_rhat) else math.nan,
            "best_config_rough_ess_min": best["rough_ess_min"],
            "best_config_acceptance_fraction": best["acceptance_fraction"],
        }
        late_by_config = {row["config"]: row for row in window_rows if row["window"] == "last25"}
        best_late = late_by_config.get(best["config"], {})
        material_improvement = math.isfinite(b16_rhat) and best["split_rhat_max"] <= b16_rhat - MATERIAL_RHAT_IMPROVEMENT
        late_ok = bool(best_late) and math.isfinite(float(best_late["split_rhat_max"])) and float(best_late["split_rhat_max"]) <= max(best["split_rhat_max"] + 0.25, PASS_RHAT_MAX)
        finite_moved = bool(best["log_prob_all_finite"]) and best["accepted_moves"] > 0
        if finite_moved and best["split_rhat_max"] <= PASS_RHAT_MAX and best["rough_ess_min"] >= PASS_MIN_ESS:
            result["verdict"] = "D116_A3_SHORT_METHOD_CONFIG_PASSES_DIAGNOSTICALLY_NEEDS_CONFIRMATION"
            result["next_frontier"] = "D116_A4_CONFIRMATORY_METHOD_PROTOCOL_PREP"
        elif finite_moved and material_improvement and late_ok:
            result["verdict"] = "D116_A3_METHOD_CONFIG_MATERIALLY_IMPROVES_RHAT_NEEDS_CONFIRMATION"
            result["next_frontier"] = "D116_A4_CONFIRMATORY_METHOD_PROTOCOL_PREP"
        else:
            result["verdict"] = "D116_A3_SAMPLER_GEOMETRY_PREFLIGHT_NO_SAFE_PROMOTION"
            result["next_frontier"] = "D116_CLOSE_METHOD_GEOMETRY_BLOCKER"

        NODE_CARD.write_text(
            "# D116 Node A3: Bounded Sampler-Geometry Preflight\n\n"
            f"Verdict: `{result['verdict']}`.\n\n"
            f"Best config: `{best['config']}` with max R-hat `{best['split_rhat_max']}` and rough min ESS `{best['rough_ess_min']}`.\n\n"
            f"B16 max R-hat comparator: `{b16_rhat}`.\n\n"
            "These are short method diagnostics only. They do not certify posterior validity, final code/doc readiness, active `lamb_cbl`, full-54 truth, shock extraction, or counterfactual readiness.\n",
            encoding="utf-8",
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d116_a3", exc)
        result["verdict"] = "D116_A3_RUNTIME_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "D116_A3_REPAIR"
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
