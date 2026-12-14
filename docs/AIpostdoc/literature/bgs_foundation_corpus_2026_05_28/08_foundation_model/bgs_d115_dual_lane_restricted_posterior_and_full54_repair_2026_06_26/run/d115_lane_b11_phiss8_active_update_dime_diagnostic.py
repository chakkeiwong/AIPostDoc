#!/usr/bin/env python3
"""D115-B11 joint phiss active-mode update DIME diagnostic.

This runner tests the B10-nominated active-mode update
``phi_y=0``, ``rho_lk=0.95``, ``phiss=8.0`` under the B4/B5
shock-updated restricted candidate. It records the override as package-local
candidate-vector evidence, not as a source YAML calibration change.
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
LOCAL = PKG / "local_inputs"
OUTPUT = RUN / "output"
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D91 = FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26"
D110 = FOUNDATION / "bgs_d110_d107_confirmatory_longer_protocol_2026_06_26"
D91_RUNNER = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D110_RUNNER = D110 / "run/d110_d107_confirmatory_longer_protocol.py"
B5_YAML = LOCAL / "bgs_rnk_exo_l68a_d75d_d115_b5_sw_prior_center_coupling.yaml"
B5_DATA = LOCAL / "BGS_est_data_d115_lane_b5.csv"
B5_MODE = LOCAL / "d115_lane_b5_d75d_mode.mat"
B8_RESULT = RUN / "d115_lane_b8_joint_active_update_dime_diagnostic_result.json"
B10_RESULT = RUN / "d115_lane_b10_b8_active_geometry_profiles_result.json"

RESULT_JSON = RUN / "d115_lane_b11_phiss8_active_update_dime_diagnostic_result.json"
PROFILE_TSV = RUN / "d115_lane_b11_phiss8_active_update_profile.tsv"
OVERRIDE_JSON = RUN / "d115_lane_b11_phiss8_active_mode_override_manifest.json"
SETUP_TSV = RUN / "d115_lane_b11_setup_summary.tsv"
STARTS_TSV = RUN / "d115_lane_b11_start_diagnostics.tsv"
SUMMARY_TSV = RUN / "d115_lane_b11_variant_summary.tsv"
WATCHED_TSV = RUN / "d115_lane_b11_watched_parameter_summary.tsv"
RHAT_TSV = RUN / "d115_lane_b11_split_rhat.tsv"
COORD_RHAT_TSV = RUN / "d115_lane_b11_coordinate_rhat.tsv"
ESS_TSV = RUN / "d115_lane_b11_rough_ess.tsv"
COMPARISON_TSV = RUN / "d115_lane_b11_comparison_summary.tsv"
NODE_CARD = NODE_CARDS / "d115_node_b11_phiss8_active_update_dime_diagnostic.md"

EXPECTED_NDIM = 45
DEFAULT_WALKERS = 64
DEFAULT_STEPS = 256
DEFAULT_RADIUS = 0.06
DEFAULT_SEED = 11511
VARIANT = "d115_lane_b11_phi0_rholk095_phiss8_dime"
BACKEND_NAME = "d115_lane_b11_phi0_rholk095_phiss8_dime"
PASS_RHAT_MAX = 1.20
PASS_MIN_ESS = 64.0
PROFILE_IMPROVEMENT_GATE = 1.0
JOINT_OVERRIDE = {"phi_y": 0.0, "rho_lk": 0.95, "phiss": 8.0}
PROFILE_POINTS = [
    ("b5_projected_mode", {}),
    ("b8_phi0_rholk095", {"phi_y": 0.0, "rho_lk": 0.95}),
    ("phiss8_only", {"phiss": 8.0}),
    ("joint_phi0_rholk095_phiss8", {"phi_y": 0.0, "rho_lk": 0.95, "phiss": 8.0}),
    ("b8_with_source_phiss6", {"phi_y": 0.0, "rho_lk": 0.95, "phiss": 6.0}),
    ("b8_with_prior_phiss4", {"phi_y": 0.0, "rho_lk": 0.95, "phiss": 4.0}),
    ("b8_with_phiss10", {"phi_y": 0.0, "rho_lk": 0.95, "phiss": 10.0}),
]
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
    "sig_g",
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


def setup_model(d91):
    d91.LOCAL_YAML = B5_YAML
    d91.LOCAL_DATA = B5_DATA
    d91.LOCAL_MODE = B5_MODE
    from pydsge import DSGE

    mod, loaded = d91.setup_model(DSGE)
    names = d91.prior_names(mod)
    raw_mode, projection_rows, projection_complete, projection_missing = d91.mode_projection(mod, names)
    if int(getattr(mod, "ndim")) != EXPECTED_NDIM or len(names) != EXPECTED_NDIM:
        raise RuntimeError(f"dimension gate failed: ndim={getattr(mod, 'ndim')} priors={len(names)}")
    if not projection_complete:
        raise RuntimeError(f"mode projection missing {projection_missing}")
    return mod, loaded, names, raw_mode


def vector_with_overrides(raw_mode: np.ndarray, names: list[str], overrides: dict[str, float]) -> tuple[np.ndarray, dict[str, Any]]:
    vector = np.array(raw_mode, dtype=float, copy=True)
    manifest: dict[str, Any] = {"overrides": {}, "missing": []}
    for name, value in overrides.items():
        if name not in names:
            manifest["missing"].append(name)
            continue
        idx = names.index(name)
        manifest["overrides"][name] = {
            "index": idx,
            "old_value": float(vector[idx]),
            "new_value": float(value),
        }
        vector[idx] = float(value)
    return vector, manifest


def evaluate_profile(mod, names: list[str], raw_mode: np.ndarray) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    b8_vector, b8_manifest = vector_with_overrides(raw_mode, names, {"phi_y": 0.0, "rho_lk": 0.95})
    b8_lprob = float(mod.lprob(b8_vector, linear=True, verbose=False, lprob_seed="set"))
    rows: list[dict[str, Any]] = []
    for label, overrides in PROFILE_POINTS:
        vector, manifest = vector_with_overrides(raw_mode, names, overrides)
        try:
            lprob = float(mod.lprob(vector, linear=True, verbose=False, lprob_seed="set"))
            try:
                lprior = float(mod.lprior(vector))
            except Exception:
                lprior = math.nan
            status = "OK"
            error = ""
        except Exception as exc:  # noqa: BLE001
            lprob = math.nan
            lprior = math.nan
            status = f"ERROR:{type(exc).__name__}"
            error = str(exc)
        rows.append(
            {
                "label": label,
                "phiss": float(vector[names.index("phiss")]) if "phiss" in names else math.nan,
                "phi_y": float(vector[names.index("phi_y")]) if "phi_y" in names else math.nan,
                "rho_lk": float(vector[names.index("rho_lk")]) if "rho_lk" in names else math.nan,
                "status": status,
                "pydsge_lprob": lprob,
                "pydsge_lprior": lprior,
                "pydsge_llike": lprob - lprior if math.isfinite(lprob) and math.isfinite(lprior) else math.nan,
                "delta_vs_b8_base": lprob - b8_lprob if math.isfinite(lprob) else math.nan,
                "override_manifest": json.dumps(manifest, sort_keys=True),
                "error": error,
            }
        )
    joint = next(row for row in rows if row["label"] == "joint_phi0_rholk095_phiss8")
    profile_gate = joint["status"] == "OK" and math.isfinite(float(joint["pydsge_lprob"])) and float(joint["delta_vs_b8_base"]) > PROFILE_IMPROVEMENT_GATE
    return rows, {
        "b8_lprob": b8_lprob,
        "b8_manifest": b8_manifest,
        "joint_lprob": joint["pydsge_lprob"],
        "joint_delta_vs_b8_base": joint["delta_vs_b8_base"],
        "profile_gate_pass": profile_gate,
    }


def run_variant(d110, wrapper, ew, coord_mode: np.ndarray, *, walkers: int, steps: int, radius: float, seed: int):
    import emcee

    starts, start_rows = d110.mode_centered_starts(wrapper, coord_mode, target_n=walkers, radius=radius, seed=seed)
    if len(starts) != walkers:
        raise RuntimeError(f"{VARIANT} constructed only {len(starts)} finite starts out of {walkers}")

    backend_path = OUTPUT / f"{BACKEND_NAME}_{walkers}w{steps}.h5"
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
        "rough_ess_below_gate_count": int(sum(1 for value in finite_ess if value < PASS_MIN_ESS)),
        "top_rhat_parameters": ",".join(row["parameter"] for row in top_rhat),
        "low_ess_parameters": ",".join(row["parameter"] for row in low_ess),
    }
    return summary, watched_rows, rhat_rows, coord_rows, ess_rows, start_rows


def configure_d110(d110, *, walkers: int, steps: int, radius: float, seed: int) -> None:
    d110.PKG = PKG
    d110.RUN = RUN
    d110.LOCAL = LOCAL
    d110.OUTPUT = OUTPUT
    d110.VARIANT = VARIANT
    d110.N_WALKERS = walkers
    d110.TARGET_STEPS = steps
    d110.RADIUS = radius
    d110.SEED = seed
    d110.WATCHED_PARAMS = WATCHED_PARAMS


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--walkers", type=int, default=DEFAULT_WALKERS)
    parser.add_argument("--steps", type=int, default=DEFAULT_STEPS)
    parser.add_argument("--radius", type=float, default=DEFAULT_RADIUS)
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    parser.add_argument("--profile-only", action="store_true")
    args = parser.parse_args()

    started = time.time()
    for path in (RUN, OUTPUT, NODE_CARDS):
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D115-B11",
        "lane": "Lane B active lamb_cbl / full-54 repair",
        "objective": "joint phiss active-mode override and bounded DIME diagnostic",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "runtime": {"walkers": args.walkers, "steps": args.steps, "radius": args.radius, "seed": args.seed, "profile_only": args.profile_only},
        "joint_override": JOINT_OVERRIDE,
        "pass_thresholds": {"profile_improvement_gate": PROFILE_IMPROVEMENT_GATE, "split_rhat_max": PASS_RHAT_MAX, "rough_ess_min": PASS_MIN_ESS},
        "non_claims": [
            "active_mode_override_only",
            "not_an_optimized_mode",
            "not_a_final_parameter_default",
            "no_full_54_parameter_model",
            "no_active_lamb_cbl_repair",
            "no_posterior_validity_from_short_mechanics",
            "no_source_yaml_or_model_edit",
            "no_shock_extraction",
            "no_counterfactual",
            "no_final_bgs_truth",
        ],
    }
    try:
        missing = [str(path) for path in (D91_RUNNER, D110_RUNNER, B8_RESULT, B10_RESULT, B5_YAML, B5_DATA, B5_MODE) if not path.exists()]
        if missing:
            result["verdict"] = "D115_B11_BLOCKED_MISSING_INPUTS"
            result["missing"] = missing
            return
        b8 = json.loads(B8_RESULT.read_text(encoding="utf-8"))
        b10 = json.loads(B10_RESULT.read_text(encoding="utf-8"))
        result["b8_verdict"] = b8.get("verdict")
        result["b8_summary"] = b8.get("summary", {})
        result["b10_verdict"] = b10.get("verdict")
        result["b10_nominated_rows"] = b10.get("nominated_rows", [])

        d91 = load_module(D91_RUNNER, "d115_b11_d91_runner")
        d91.COMPAT_PATH = RUN / "d115_lane_b11_compatibility.tsv"
        d91.COMPAT_ROWS = []
        d91.install_numba_cache_shim()
        d91.install_compat_shims()
        d91.install_pydsge_symbol_shim()
        mod, loaded, names, raw_mode = setup_model(d91)
        profile_rows, profile_decision = evaluate_profile(mod, names, raw_mode)
        write_tsv(PROFILE_TSV, profile_rows, ["label", "phiss", "phi_y", "rho_lk", "status", "pydsge_lprob", "pydsge_lprior", "pydsge_llike", "delta_vs_b8_base", "override_manifest", "error"])
        result["profile_decision"] = profile_decision
        result["profile_tsv"] = rel(PROFILE_TSV)

        candidate_raw, override_manifest = vector_with_overrides(raw_mode, names, JOINT_OVERRIDE)
        override_manifest.update({
            "base_yaml": rel(B5_YAML),
            "base_data": rel(B5_DATA),
            "base_mode": rel(B5_MODE),
            "b8_lprob": profile_decision["b8_lprob"],
            "candidate_lprob": profile_decision["joint_lprob"],
            "candidate_delta_vs_b8": profile_decision["joint_delta_vs_b8_base"],
            "warning": "active raw-vector override; source YAML/data/model files are not edited and this is not an optimized mode",
        })
        OVERRIDE_JSON.write_text(json.dumps(override_manifest, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        result["override_manifest"] = rel(OVERRIDE_JSON)
        setup_row = {
            "yaml": rel(B5_YAML),
            "loaded_rows": int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0,
            "ndim": int(getattr(mod, "ndim")),
            "n_priors": len(names),
            "b8_lprob": profile_decision["b8_lprob"],
            "candidate_lprob": profile_decision["joint_lprob"],
            "candidate_delta_vs_b8": profile_decision["joint_delta_vs_b8_base"],
            "profile_gate_pass": profile_decision["profile_gate_pass"],
            "prior_names": ",".join(names),
        }
        write_tsv(SETUP_TSV, [setup_row], list(setup_row.keys()))
        result["setup"] = setup_row

        if not profile_decision["profile_gate_pass"]:
            result["verdict"] = "D115_B11_PHISS8_PROFILE_GATE_FAILED"
            result["next_frontier"] = "D115_CLOSE_OR_ALTERNATIVE_ACTIVE_GEOMETRY_NODE"
            return
        if args.profile_only:
            result["verdict"] = "D115_B11_PHISS8_PROFILE_GATE_PASSED_DIME_NOT_RUN"
            result["next_frontier"] = "D115_B11_RUN_BOUNDED_DIME_DIAGNOSTIC"
            return

        d110 = load_module(D110_RUNNER, "d115_b11_d110_runner")
        configure_d110(d110, walkers=args.walkers, steps=args.steps, radius=args.radius, seed=args.seed)
        from emcwrap.tools import get_prior as get_emc_prior
        import emcwrap as ew

        frozen, log_prior, bptrans, initv, bounds = get_emc_prior(mod.prior, verbose=False)
        wrapper = d110.DualSortedRootWrapper(mod=mod, bptrans=bptrans, prior_names=names, prior_specs=mod.prior)
        coord_mode = wrapper.raw_to_coord(candidate_raw)
        roundtrip = bptrans(coord_mode, True)
        result["candidate_roundtrip_max_abs"] = float(np.nanmax(np.abs(roundtrip - candidate_raw)))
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
        write_tsv(SUMMARY_TSV, [summary], list(summary.keys()))
        write_tsv(WATCHED_TSV, watched_rows, ["variant", "parameter", "raw_mean", "raw_sd", "raw_min", "raw_max", "split_rhat", "rough_ess"])
        write_tsv(RHAT_TSV, rhat_rows, ["variant", "parameter", "split_rhat"])
        write_tsv(COORD_RHAT_TSV, coord_rows, ["variant", "coordinate", "split_rhat"])
        write_tsv(ESS_TSV, ess_rows, ["variant", "parameter", "rough_ess"])
        write_tsv(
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
        b8_summary = result.get("b8_summary", {}) or {}
        comparison = {
            "b8_split_rhat_max": b8_summary.get("split_rhat_max", math.nan),
            "b11_split_rhat_max": summary["split_rhat_max"],
            "b11_minus_b8_split_rhat_max": summary["split_rhat_max"] - float(b8_summary.get("split_rhat_max", math.nan)) if b8_summary.get("split_rhat_max") is not None else math.nan,
            "b8_rough_ess_min": b8_summary.get("rough_ess_min", math.nan),
            "b11_rough_ess_min": summary["rough_ess_min"],
            "b8_acceptance_fraction": b8_summary.get("acceptance_fraction", math.nan),
            "b11_acceptance_fraction": summary["acceptance_fraction"],
            "candidate_delta_vs_b8": profile_decision["joint_delta_vs_b8_base"],
            "finite_and_moved": finite_and_moved,
            "rhat_pass": rhat_pass,
            "ess_pass": ess_pass,
            "primary_gate_pass": finite_and_moved and rhat_pass and ess_pass,
        }
        write_tsv(COMPARISON_TSV, [comparison], list(comparison.keys()))
        result["summary"] = summary
        result["comparison"] = comparison
        if comparison["primary_gate_pass"]:
            result["verdict"] = "D115_B11_PHISS8_ACTIVE_UPDATE_ACCEPTED_DIAGNOSTICALLY"
            result["next_frontier"] = "D115_B12_CONFIRMATORY_OR_FULL54_INTERACTION"
        elif finite_and_moved:
            result["verdict"] = "D115_B11_PHISS8_ACTIVE_UPDATE_RUNNABLE_BUT_MIXING_BLOCKED"
            result["next_frontier"] = "D115_B12_LOCALIZE_B11_MIXING_OR_INTERACTION_PROFILE"
        else:
            result["verdict"] = "D115_B11_PHISS8_ACTIVE_UPDATE_RUNTIME_BLOCKED"
            result["next_frontier"] = "LANE_B_REPAIR_B11_RUNTIME"

        NODE_CARD.write_text(
            "# D115 Node B11: Joint phiss Active-Mode Update DIME Diagnostic\n\n"
            f"Verdict: `{result['verdict']}`.\n\n"
            f"Override: `phi_y=0`, `rho_lk=0.95`, `phiss=8.0`.\n\n"
            f"Profile delta vs B8: `{profile_decision['joint_delta_vs_b8_base']}`.\n\n"
            f"Max split R-hat: `{summary['split_rhat_max']}`. Rough min ESS: `{summary['rough_ess_min']}`.\n\n"
            "This node uses a package-local active-mode override. It is not an optimized "
            "mode, a final default, posterior validity, active `lamb_cbl` repair, or "
            "full-54 BGS truth.\n",
            encoding="utf-8",
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d115_b11", exc)
        result["verdict"] = "D115_B11_RUNTIME_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "LANE_B_EXPAND_NOW_B11_REPAIR"
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
