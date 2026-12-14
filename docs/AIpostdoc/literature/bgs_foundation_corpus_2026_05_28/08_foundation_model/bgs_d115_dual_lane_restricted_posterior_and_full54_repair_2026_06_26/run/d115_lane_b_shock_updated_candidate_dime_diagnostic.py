#!/usr/bin/env python3
"""D115-B5 shock-updated restricted-candidate DIME diagnostic.

Lane B bounded diagnostic. This runner tests the B4 nominated shock block
``rho_g=0.993, rho_z=0.9676, rho_gz=0.5`` as a package-local restricted
candidate under the same author-style pydsge/DIME mechanics used by D115-A1.
It is not a full-54 restoration, active lamb_cbl repair, or posterior-validity
claim.
"""

from __future__ import annotations

import argparse
import csv
import importlib.util
import json
import math
import os
import platform
import re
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
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
OUTPUT = RUN / "output"
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D76 = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23"
D91 = FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26"
D110 = FOUNDATION / "bgs_d110_d107_confirmatory_longer_protocol_2026_06_26"

D76_YAML = D76 / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml"
D76_DATA = D76 / "local_inputs/BGS_est_data_d76_copy.csv"
D76_MODE = D76 / "local_inputs/d76_d75d_mode.mat"
D91_RUNNER = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D110_RUNNER = D110 / "run/d110_d107_confirmatory_longer_protocol.py"
B4_RESULT = RUN / "d115_lane_b_joint_shock_block_profile_result.json"
A1_RESULT = RUN / "d115_lane_a_restricted_dime_posterior_protocol_result.json"

LOCAL_YAML = LOCAL / "bgs_rnk_exo_l68a_d75d_d115_b5_sw_prior_center_coupling.yaml"
LOCAL_DATA = LOCAL / "BGS_est_data_d115_lane_b5.csv"
LOCAL_MODE = LOCAL / "d115_lane_b5_d75d_mode.mat"

RESULT_JSON = RUN / "d115_lane_b_shock_updated_candidate_dime_diagnostic_result.json"
SOURCE_AUDIT = RUN / "d115_lane_b5_source_artifact_audit.tsv"
YAML_PATCH_TSV = RUN / "d115_lane_b5_yaml_variant_patch.tsv"
COMPAT_PATH = RUN / "d115_lane_b5_compatibility_shim_report.tsv"
SETUP_TSV = RUN / "d115_lane_b5_setup_summary.tsv"
STARTS_TSV = RUN / "d115_lane_b5_start_diagnostics.tsv"
SUMMARY_TSV = RUN / "d115_lane_b5_variant_summary.tsv"
WATCHED_TSV = RUN / "d115_lane_b5_watched_parameter_summary.tsv"
RHAT_TSV = RUN / "d115_lane_b5_split_rhat.tsv"
COORD_RHAT_TSV = RUN / "d115_lane_b5_coordinate_rhat.tsv"
ESS_TSV = RUN / "d115_lane_b5_rough_ess.tsv"
COMPARISON_TSV = RUN / "d115_lane_b5_comparison_summary.tsv"
NODE_CARD = NODE_CARDS / "d115_node_b5_shock_updated_candidate_dime_diagnostic.md"

EXPECTED_NDIM = 45
DEFAULT_WALKERS = 64
DEFAULT_STEPS = 256
DEFAULT_RADIUS = 0.06
DEFAULT_SEED = 11505
VARIANT = "d115_lane_b5_shock_updated_dime"
PASS_RHAT_MAX = 1.20
PASS_MIN_ESS = 64.0
SHOCK_BLOCK = {"rho_g": 0.993, "rho_z": 0.9676, "rho_gz": 0.5}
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
    "sig_g",
    "sig_z",
    "sig_qe_b",
    "sig_qe_k",
    "sig_cbl",
]


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def sha256(path: Path) -> str:
    import hashlib

    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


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


def numeric_text(value: float) -> str:
    out = f"{value:.12f}".rstrip("0").rstrip(".")
    if out in {"", "-0"}:
        out = "0"
    if "." not in out and "e" not in out.lower():
        out = f"{out}.0"
    return out


def patch_yaml() -> list[dict[str, Any]]:
    text = D76_YAML.read_text(encoding="utf-8")
    rows: list[dict[str, Any]] = []
    old = "(1+betabar*gamma)*k_1*gamma^2*phiss*eps_i"
    new = "k_1*gamma^2*phiss*eps_i"
    count = text.count(old)
    if count < 2:
        raise RuntimeError(f"expected two capital-shock terms, found {count}")
    for role in ("sticky_capital_accumulation", "flex_capital_accumulation"):
        text = text.replace(old, new, 1)
        rows.append({"role": role, "parameter": "capital_shock_term", "old": old, "new": new, "status": "REPLACED_ONE_OCCURRENCE"})
    for parameter, value in SHOCK_BLOCK.items():
        value_text = numeric_text(value)
        pattern = rf"(?m)^(\s*{re.escape(parameter)}\s*:\s*)([-+0-9.eE]+)(\s*(?:#.*)?)$"
        match = re.search(pattern, text)
        if match is None:
            raise RuntimeError(f"could not find calibration row for {parameter}")
        old_value = match.group(2)
        text, sub_count = re.subn(pattern, rf"\g<1>{value_text}\g<3>", text, count=1)
        if sub_count != 1:
            raise RuntimeError(f"could not patch calibration row for {parameter}")
        rows.append({"role": "shock_block_update", "parameter": parameter, "old": old_value, "new": value_text, "status": "PATCHED_B4_BEST_POINT"})
    LOCAL_YAML.write_text(text, encoding="utf-8")
    write_tsv(YAML_PATCH_TSV, rows, ["role", "parameter", "old", "new", "status"])
    return rows


def copy_inputs() -> dict[str, Any]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    shutil.copy2(D76_DATA, LOCAL_DATA)
    shutil.copy2(D76_MODE, LOCAL_MODE)
    patch_rows = patch_yaml()
    return {
        "yaml": rel(LOCAL_YAML),
        "data": rel(LOCAL_DATA),
        "mode": rel(LOCAL_MODE),
        "yaml_sha256": sha256(LOCAL_YAML),
        "data_sha256": sha256(LOCAL_DATA),
        "mode_sha256": sha256(LOCAL_MODE),
        "patch_rows": patch_rows,
    }


def source_artifact_audit() -> dict[str, Any]:
    artifacts = [
        ("d76_yaml", D76_YAML),
        ("d76_data", D76_DATA),
        ("d76_mode", D76_MODE),
        ("d91_runner", D91_RUNNER),
        ("d110_runner", D110_RUNNER),
        ("b4_result", B4_RESULT),
        ("a1_result", A1_RESULT),
    ]
    rows = [
        {
            "role": role,
            "path": rel(path),
            "exists": path.exists(),
            "sha256": sha256(path) if path.exists() else "",
        }
        for role, path in artifacts
    ]
    write_tsv(SOURCE_AUDIT, rows, ["role", "path", "exists", "sha256"])
    missing = [row["role"] for row in rows if not row["exists"]]
    return {"status": "OK" if not missing else "MISSING", "missing": missing, "rows": rows}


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
    d110.COMPAT_PATH = COMPAT_PATH
    d110.SETUP_TSV = SETUP_TSV
    d110.STARTS_TSV = STARTS_TSV
    d110.SUMMARY_TSV = SUMMARY_TSV
    d110.WATCHED_TSV = WATCHED_TSV
    d110.RHAT_TSV = RHAT_TSV
    d110.COORD_RHAT_TSV = COORD_RHAT_TSV
    d110.COMPARISON_TSV = COMPARISON_TSV
    d110.VARIANT = VARIANT
    d110.N_WALKERS = walkers
    d110.TARGET_STEPS = steps
    d110.RADIUS = radius
    d110.SEED = seed
    d110.WATCHED_PARAMS = WATCHED_PARAMS


def run_variant(d110, wrapper, ew, coord_mode: np.ndarray, *, walkers: int, steps: int, radius: float, seed: int):
    import emcee

    starts, start_rows = d110.mode_centered_starts(wrapper, coord_mode, target_n=walkers, radius=radius, seed=seed)
    if len(starts) != walkers:
        raise RuntimeError(f"{VARIANT} constructed only {len(starts)} finite starts out of {walkers}")

    backend_path = OUTPUT / f"d115_lane_b5_shock_updated_dime_{walkers}w{steps}.h5"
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
        "phase": "D115-B5",
        "lane": "Lane B active lamb_cbl / full-54 repair",
        "objective": "bounded author-style DIME mechanics diagnostic for B4 shock-updated restricted candidate",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "runtime": {"walkers": args.walkers, "steps": args.steps, "radius": args.radius, "seed": args.seed},
        "shock_block": SHOCK_BLOCK,
        "pass_thresholds": {"split_rhat_max": PASS_RHAT_MAX, "rough_ess_min": PASS_MIN_ESS},
        "non_claims": [
            "restricted_candidate_shock_update_only",
            "no_full_54_parameter_model",
            "no_active_lamb_cbl_repair",
            "no_source_yaml_or_model_edit",
            "no_posterior_validity_from_short_mechanics",
            "no_shock_extraction",
            "no_counterfactual",
            "no_final_bgs_truth",
        ],
    }

    try:
        audit = source_artifact_audit()
        result["source_artifact_audit"] = audit
        if audit["missing"]:
            result["verdict"] = "D115_B5_BLOCKED_MISSING_INPUTS"
            result["blocker"] = f"missing inputs: {audit['missing']}"
            return

        if B4_RESULT.exists():
            b4 = json.loads(B4_RESULT.read_text(encoding="utf-8"))
            result["b4_verdict"] = b4.get("verdict")
            result["b4_best_label"] = b4.get("best_label")
            result["b4_best_minus_source"] = b4.get("best_minus_source")
        if A1_RESULT.exists():
            a1 = json.loads(A1_RESULT.read_text(encoding="utf-8"))
            result["a1_verdict"] = a1.get("verdict")
            result["a1_summary"] = a1.get("summary", {})

        result["local_input_copy"] = copy_inputs()
        d110 = load_module(D110_RUNNER, "d115_b5_d110_runner")
        configure_d110(d110, walkers=args.walkers, steps=args.steps, radius=args.radius, seed=args.seed)
        d91 = load_module(D91_RUNNER, "d115_b5_d91_runner")
        d91.LOCAL_YAML = LOCAL_YAML
        d91.LOCAL_DATA = LOCAL_DATA
        d91.LOCAL_MODE = LOCAL_MODE
        d91.COMPAT_PATH = COMPAT_PATH
        d91.COMPAT_ROWS = []
        d91.install_numba_cache_shim()
        d91.install_compat_shims()
        d91.install_pydsge_symbol_shim()
        write_tsv(COMPAT_PATH, d91.COMPAT_ROWS, ["shim", "status", "reason"])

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
        write_tsv(SETUP_TSV, [setup_row], list(setup_row.keys()))
        result["setup"] = setup_row
        result["prior_names"] = names
        if int(getattr(mod, "ndim")) != EXPECTED_NDIM or len(names) != EXPECTED_NDIM or not projection_complete or setup_row["roundtrip_max_abs"] >= 1e-10:
            result["verdict"] = "D115_B5_BLOCKED_SETUP_GATE_FAILED"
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
        a1_summary = result.get("a1_summary", {}) or {}
        comparison = {
            "a1_split_rhat_max": a1_summary.get("split_rhat_max", math.nan),
            "b5_split_rhat_max": summary["split_rhat_max"],
            "b5_minus_a1_split_rhat_max": summary["split_rhat_max"] - float(a1_summary.get("split_rhat_max", math.nan)) if a1_summary.get("split_rhat_max") is not None else math.nan,
            "a1_rough_ess_min": a1_summary.get("rough_ess_min", math.nan),
            "b5_rough_ess_min": summary["rough_ess_min"],
            "a1_acceptance_fraction": a1_summary.get("acceptance_fraction", math.nan),
            "b5_acceptance_fraction": summary["acceptance_fraction"],
            "b4_best_minus_source": result.get("b4_best_minus_source", math.nan),
            "finite_and_moved": finite_and_moved,
            "rhat_pass": rhat_pass,
            "ess_pass": ess_pass,
            "primary_gate_pass": finite_and_moved and rhat_pass and ess_pass,
        }
        write_tsv(COMPARISON_TSV, [comparison], list(comparison.keys()))
        result["summary"] = summary
        result["comparison"] = comparison

        if comparison["primary_gate_pass"]:
            result["verdict"] = "D115_B5_SHOCK_UPDATED_RESTRICTED_CANDIDATE_ACCEPTED_DIAGNOSTICALLY"
            result["next_frontier"] = "D115_B6_CONFIRMATORY_LONGER_OR_ACTIVE_FULL54_REPAIR"
        elif finite_and_moved:
            result["verdict"] = "D115_B5_SHOCK_UPDATED_CANDIDATE_RUNNABLE_BUT_MIXING_BLOCKED"
            result["next_frontier"] = "D115_B6_LOCALIZE_SHOCK_UPDATED_MIXING_OR_ACTIVE_FULL54_INTERACTION"
        else:
            result["verdict"] = "D115_B5_SHOCK_UPDATED_CANDIDATE_RUNTIME_BLOCKED"
            result["next_frontier"] = "LANE_B_REPAIR_B5_RUNTIME"

        NODE_CARD.write_text(
            "# D115 Node B5: Shock-Updated Restricted Candidate DIME Diagnostic\n\n"
            f"Verdict: `{result['verdict']}`.\n\n"
            f"Shock block: `rho_g={SHOCK_BLOCK['rho_g']}`, `rho_z={SHOCK_BLOCK['rho_z']}`, "
            f"`rho_gz={SHOCK_BLOCK['rho_gz']}`.\n\n"
            f"Runtime: `{args.walkers}` walkers x `{args.steps}` steps.\n\n"
            f"Max split R-hat: `{summary['split_rhat_max']}`. Rough min ESS: `{summary['rough_ess_min']}`.\n\n"
            "This node is Lane B and restricted-candidate only. It does not repair active "
            "`lamb_cbl`, restore the full 54-row model, or certify final BGS truth.\n",
            encoding="utf-8",
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d115_b5", exc)
        result["verdict"] = "D115_B5_RUNTIME_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "LANE_B_EXPAND_NOW_B5_REPAIR"
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
