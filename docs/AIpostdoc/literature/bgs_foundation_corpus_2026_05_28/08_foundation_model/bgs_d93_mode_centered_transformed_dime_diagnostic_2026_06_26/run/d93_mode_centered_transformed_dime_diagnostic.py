#!/usr/bin/env python3
"""D93 mode-centered transformed-coordinate DIME diagnostic.

D92 established that the reconstructed prior-transform lane can run from broad
finite prior starts, but the smoke diagnostics remained poor. D93 changes only
the start geometry: it initializes transformed-coordinate walkers near the
projected D75-D/D91 mode and records whether the local surface moves cleanly.
"""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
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
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
OUTPUT = RUN / "output"
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D91 = FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26"
D92 = FOUNDATION / "bgs_d92_reconstructed_prior_transform_author_dime_diagnostic_2026_06_26"
D92_RUNNER = D92 / "run/d92_reconstructed_prior_transform_author_dime_diagnostic.py"
D92_YAML = D92 / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted_copy.yaml"
D92_DATA = D92 / "local_inputs/BGS_est_data_d92_copy.csv"
D92_MODE = D92 / "local_inputs/d92_d75d_mode.mat"
D92_RESULT = D92 / "run/d92_reconstructed_prior_transform_author_dime_diagnostic_result.json"

LOCAL_YAML = LOCAL / "bgs_rnk_exo_l68a_d75d_restricted_copy.yaml"
LOCAL_DATA = LOCAL / "BGS_est_data_d93_copy.csv"
LOCAL_MODE = LOCAL / "d93_d75d_mode.mat"

RESULT_JSON = RUN / "d93_mode_centered_transformed_dime_diagnostic_result.json"
SOURCE_AUDIT = RUN / "d93_source_artifact_audit.tsv"
COMPAT_PATH = RUN / "d93_compatibility_shim_report.tsv"
TRANSFORM_STATUS_TSV = RUN / "d93_transform_status.tsv"
RADIUS_PREFLIGHT_TSV = RUN / "d93_mode_centered_radius_preflight.tsv"
STARTS_TSV = RUN / "d93_mode_centered_start_diagnostics.tsv"
VARIANT_SUMMARY_TSV = RUN / "d93_variant_summary.tsv"
WATCHED_TSV = RUN / "d93_watched_parameter_summary.tsv"
SMOKE_RHAT_TSV = RUN / "d93_smoke_rhat.tsv"
NODE_CARD = NODE_CARDS / "d93_node_001_mode_centered_transformed_dime.md"

EXPECTED_NDIM = 45
N_WALKERS = 48
TARGET_STEPS = 64
PREFLIGHT_RADII = [0.01, 0.03, 0.08, 0.15]
WATCHED_PARAMS = [
    "rootb1",
    "rootb2",
    "rho_lk",
    "sig_lk",
    "phi_y",
    "LEV",
    "pac",
    "theta",
    "rho_p",
    "sig_cbl",
    "sig_qe_b",
    "sig_qe_k",
]
RUN_VARIANTS = [
    ("zmode_tight_no_jacobian", 0.03, False, 9301),
    ("zmode_tight_with_jacobian", 0.03, True, 9302),
    ("zmode_medium_with_jacobian", 0.08, True, 9303),
]


def rel(path: Path) -> str:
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


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def fail_result(result: dict[str, Any], step: str, exc: BaseException) -> None:
    result[f"{step}_status"] = "ERROR"
    result[f"{step}_error_type"] = type(exc).__name__
    result[f"{step}_error"] = str(exc)
    result[f"{step}_traceback_tail"] = traceback.format_exc().splitlines()[-50:]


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


def load_d92_module():
    spec = importlib.util.spec_from_file_location("d92_runner", D92_RUNNER)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load D92 runner from {D92_RUNNER}")
    module = importlib.util.module_from_spec(spec)
    sys.modules["d92_runner"] = module
    spec.loader.exec_module(module)
    return module


def copy_inputs() -> dict[str, Any]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    rows = [
        {"role": "d92_yaml", "path": str(D92_YAML), "exists": D92_YAML.exists(), "sha256": sha256(D92_YAML) if D92_YAML.exists() else ""},
        {"role": "d92_data", "path": str(D92_DATA), "exists": D92_DATA.exists(), "sha256": sha256(D92_DATA) if D92_DATA.exists() else ""},
        {"role": "d92_mode", "path": str(D92_MODE), "exists": D92_MODE.exists(), "sha256": sha256(D92_MODE) if D92_MODE.exists() else ""},
        {"role": "d92_result", "path": str(D92_RESULT), "exists": D92_RESULT.exists(), "sha256": sha256(D92_RESULT) if D92_RESULT.exists() else ""},
    ]
    write_tsv(SOURCE_AUDIT, rows, ["role", "path", "exists", "sha256"])
    missing = [row for row in rows if not row["exists"]]
    if missing:
        return {"status": "MISSING", "missing": missing}
    shutil.copy2(D92_YAML, LOCAL_YAML)
    shutil.copy2(D92_DATA, LOCAL_DATA)
    shutil.copy2(D92_MODE, LOCAL_MODE)
    return {
        "status": "OK",
        "hashes": {
            "yaml": sha256(LOCAL_YAML),
            "data": sha256(LOCAL_DATA),
            "mode": sha256(LOCAL_MODE),
        },
    }


def patch_d91_paths(d91) -> None:
    d91.LOCAL_YAML = LOCAL_YAML
    d91.LOCAL_DATA = LOCAL_DATA
    d91.LOCAL_MODE = LOCAL_MODE
    d91.COMPAT_PATH = COMPAT_PATH


def transformed_target(mod, bptrans, d92, prior_specs: dict[str, Any], prior_names: list[str], include_jacobian: bool, z: np.ndarray) -> float:
    try:
        raw = bptrans(np.asarray(z, dtype=float), True)
        val = float(mod.lprob(raw, linear=True, verbose=False, lprob_seed="set"))
        if include_jacobian and math.isfinite(val):
            val += d92.transform_log_jacobian(np.asarray(z, dtype=float), prior_specs, prior_names)
        return val
    except Exception:  # noqa: BLE001
        return -np.inf


def mode_centered_starts(
    mod,
    bptrans,
    d92,
    prior_specs: dict[str, Any],
    prior_names: list[str],
    z_mode: np.ndarray,
    target_n: int,
    radius: float,
    seed: int,
    include_jacobian: bool,
) -> tuple[np.ndarray, list[dict[str, Any]]]:
    rng = np.random.default_rng(seed)
    starts: list[np.ndarray] = []
    rows: list[dict[str, Any]] = []
    attempts = 0
    while len(starts) < target_n and attempts < target_n * 40:
        draw = np.asarray(z_mode, dtype=float) + rng.normal(loc=0.0, scale=radius, size=len(z_mode))
        attempts += 1
        raw = bptrans(draw, True)
        raw_lp = float(mod.lprob(raw, linear=True, verbose=False, lprob_seed="set"))
        jac = d92.transform_log_jacobian(draw, prior_specs, prior_names)
        target_lp = raw_lp + jac if include_jacobian and math.isfinite(raw_lp) else raw_lp
        finite = bool(np.isfinite(target_lp))
        rows.append({
            "seed": seed,
            "radius": radius,
            "attempt_index": attempts,
            "accepted_start_index": len(starts) if finite else "",
            "finite": finite,
            "raw_logprob": raw_lp,
            "log_jacobian": jac,
            "target_logprob": target_lp,
            "z_min": float(np.nanmin(draw)),
            "z_max": float(np.nanmax(draw)),
            "raw_min": float(np.nanmin(raw)),
            "raw_max": float(np.nanmax(raw)),
            "z_distance_from_mode": float(np.linalg.norm(draw - z_mode)),
        })
        if finite:
            starts.append(draw)
    return np.asarray(starts, dtype=float), rows


def radius_preflight(mod, bptrans, d92, prior_specs: dict[str, Any], prior_names: list[str], z_mode: np.ndarray) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for idx, radius in enumerate(PREFLIGHT_RADII):
        starts, start_rows = mode_centered_starts(
            mod,
            bptrans,
            d92,
            prior_specs,
            prior_names,
            z_mode,
            target_n=16,
            radius=radius,
            seed=9200 + idx,
            include_jacobian=True,
        )
        finite_lps = [float(row["target_logprob"]) for row in start_rows if row["finite"]]
        rows.append({
            "radius": radius,
            "finite_starts": int(len(starts)),
            "attempts": int(len(start_rows)),
            "target_logprob_min": min(finite_lps) if finite_lps else math.nan,
            "target_logprob_median": float(np.median(finite_lps)) if finite_lps else math.nan,
            "target_logprob_max": max(finite_lps) if finite_lps else math.nan,
            "z_distance_median": float(np.median([row["z_distance_from_mode"] for row in start_rows if row["finite"]])) if finite_lps else math.nan,
        })
    return rows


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


def summarize_hdf(path: Path, bptrans, prior_names: list[str], variant: str, z_mode: np.ndarray, z_starts: np.ndarray) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]:
    with h5py.File(path, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"])
        log_prob = np.asarray(handle["mcmc/log_prob"])
        accepted = np.asarray(handle["mcmc/accepted"])
    raw_chain = bptrans(chain, True)
    flat_raw = raw_chain.reshape(-1, raw_chain.shape[-1])
    flat_z = chain.reshape(-1, chain.shape[-1])
    step_delta = np.diff(chain, axis=0)
    initial_dist = np.linalg.norm(z_starts - z_mode, axis=1)
    final_dist = np.linalg.norm(chain[-1] - z_mode, axis=1)
    rhat_rows: list[dict[str, Any]] = []
    for idx, name in enumerate(prior_names):
        rhat_rows.append({"variant": variant, "parameter": name, "smoke_split_rhat": split_rhat(raw_chain[:, :, idx])})
    finite_rhats = [row["smoke_split_rhat"] for row in rhat_rows if math.isfinite(row["smoke_split_rhat"])]
    summary = {
        "variant": variant,
        "backend_path": str(path),
        "backend_exists": path.exists(),
        "backend_size_bytes": path.stat().st_size if path.exists() else 0,
        "chain_shape": list(chain.shape),
        "log_prob_shape": list(log_prob.shape),
        "log_prob_finite_count": int(np.isfinite(log_prob).sum()),
        "log_prob_total_count": int(log_prob.size),
        "log_prob_all_finite": bool(np.isfinite(log_prob).all()),
        "accepted_moves": int(np.asarray(accepted).sum()),
        "accepted_shape": list(accepted.shape),
        "transformed_min": float(np.nanmin(flat_z)),
        "transformed_max": float(np.nanmax(flat_z)),
        "raw_min": float(np.nanmin(flat_raw)),
        "raw_max": float(np.nanmax(flat_raw)),
        "max_log_prob": float(np.nanmax(log_prob)),
        "min_log_prob": float(np.nanmin(log_prob)),
        "initial_z_distance_mean": float(np.nanmean(initial_dist)),
        "final_z_distance_mean": float(np.nanmean(final_dist)),
        "final_z_distance_max": float(np.nanmax(final_dist)),
        "mean_abs_delta_z_per_step": float(np.nanmean(np.abs(step_delta))) if step_delta.size else math.nan,
        "max_abs_delta_z_per_step": float(np.nanmax(np.abs(step_delta))) if step_delta.size else math.nan,
        "smoke_rhat_max": max(finite_rhats) if finite_rhats else math.nan,
        "smoke_rhat_above_1p1_count": int(sum(1 for value in finite_rhats if value > 1.1)),
    }
    watched_rows: list[dict[str, Any]] = []
    for name in WATCHED_PARAMS:
        if name not in prior_names:
            continue
        idx = prior_names.index(name)
        series = raw_chain[:, :, idx]
        watched_rows.append({
            "variant": variant,
            "parameter": name,
            "raw_mean": float(np.nanmean(series)),
            "raw_sd": float(np.nanstd(series)),
            "raw_min": float(np.nanmin(series)),
            "raw_max": float(np.nanmax(series)),
            "smoke_split_rhat": split_rhat(series),
        })
    return summary, watched_rows, rhat_rows


def run_variant(
    mod,
    ew,
    bptrans,
    d92,
    prior_specs: dict[str, Any],
    prior_names: list[str],
    z_mode: np.ndarray,
    variant: str,
    radius: float,
    include_jacobian: bool,
    seed: int,
) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    import emcee

    z_starts, start_rows = mode_centered_starts(
        mod,
        bptrans,
        d92,
        prior_specs,
        prior_names,
        z_mode,
        target_n=N_WALKERS,
        radius=radius,
        seed=seed,
        include_jacobian=include_jacobian,
    )
    if len(z_starts) != N_WALKERS:
        raise RuntimeError(f"{variant} constructed only {len(z_starts)} finite starts out of {N_WALKERS}")

    def target(z):
        return transformed_target(mod, bptrans, d92, prior_specs, prior_names, include_jacobian, z)

    backend_path = OUTPUT / f"d93_{variant}_author_transform_dime.h5"
    OUTPUT.mkdir(parents=True, exist_ok=True)
    if backend_path.exists():
        backend_path.unlink()
    backend = emcee.backends.HDFBackend(str(backend_path))
    backend.reset(z_starts.shape[0], z_starts.shape[1])
    moves = ew.DIMEMove(aimh_prob=0.1, live_dangerously=True)
    sampler = emcee.EnsembleSampler(z_starts.shape[0], z_starts.shape[1], target, moves=moves, backend=backend)
    sampler.run_mcmc(z_starts, TARGET_STEPS, progress=True, skip_initial_state_check=True)
    summary, watched, rhats = summarize_hdf(backend_path, bptrans, prior_names, variant, z_mode, z_starts)
    summary.update({
        "radius": radius,
        "seed": seed,
        "include_jacobian": include_jacobian,
        "n_walkers": N_WALKERS,
        "target_steps": TARGET_STEPS,
    })
    return summary, watched, rhats, start_rows


def main() -> None:
    started = time.time()
    LOGS.mkdir(parents=True, exist_ok=True)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D93",
        "goal": "D93_MODE_CENTERED_TRANSFORMED_DIME_DIAGNOSTIC",
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "non_claims": [
            "no_posterior_convergence",
            "no_posterior_validity",
            "no_exact_native_bptrans_replication",
            "no_full_54_parameter_model",
            "no_active_lamb_cbl_posterior",
            "no_pydsge_dynare_equivalence",
            "no_shock_extraction",
            "no_counterfactual",
            "no_final_bgs_truth",
        ],
    }
    try:
        copy_status = copy_inputs()
        result["local_input_copy"] = copy_status
        if copy_status["status"] != "OK":
            result["verdict"] = "D93_MODE_CENTERED_TRANSFORMED_DIME_BLOCKED_WITH_EXACT_REASON"
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return

        d92 = load_d92_module()
        d91 = d92.load_d91_module()
        patch_d91_paths(d91)
        d91.install_numba_cache_shim()
        d91.install_compat_shims()
        d91.install_pydsge_symbol_shim()
        write_tsv(COMPAT_PATH, d91.COMPAT_ROWS, ["shim", "status", "reason"])

        from pydsge import DSGE
        import emcwrap as ew
        from emcwrap.tools import get_prior as get_emc_prior

        mod, loaded = d91.setup_model(DSGE)
        prior_names = d91.prior_names(mod)
        vector, _ = d92.mode_vector(d91, mod, prior_names)
        raw_mode_lp = float(mod.lprob(vector, linear=True, verbose=False, lprob_seed="set"))
        frozen, log_prior, bptrans, initv, bounds = get_emc_prior(mod.prior, verbose=False)
        z_mode = bptrans(vector, False)
        raw_roundtrip = bptrans(z_mode, True)
        roundtrip_max_abs = float(np.nanmax(np.abs(raw_roundtrip - vector)))
        z_mode_no_jac = transformed_target(mod, bptrans, d92, mod.prior, prior_names, False, z_mode)
        z_mode_with_jac = transformed_target(mod, bptrans, d92, mod.prior, prior_names, True, z_mode)

        transform_rows = [
            {"probe": "hasattr_bptrans_after_setup", "status": str(hasattr(mod, "bptrans")), "detail": "local pydsge object after D91-compatible setup"},
            {"probe": "d92_roundtrip_reference", "status": "reconstructed_transform_reused", "detail": rel(D92_RESULT)},
            {"probe": "d93_mode_centered_only", "status": "diagnostic_not_author_native", "detail": "changes D92 start geometry only"},
        ]
        write_tsv(TRANSFORM_STATUS_TSV, transform_rows, ["probe", "status", "detail"])

        result.update({
            "setup_status": "OK",
            "loaded_rows": int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0,
            "ndim": int(getattr(mod, "ndim")),
            "n_priors": len(prior_names),
            "prior_names": prior_names,
            "raw_mode_logprob": raw_mode_lp,
            "z_mode_no_jac_logprob": z_mode_no_jac,
            "z_mode_with_jac_logprob": z_mode_with_jac,
            "transform_roundtrip_max_abs": roundtrip_max_abs,
            "native_bptrans_present": hasattr(mod, "bptrans"),
            "dimension_gate_pass": int(getattr(mod, "ndim")) == EXPECTED_NDIM and len(prior_names) == EXPECTED_NDIM,
            "roundtrip_gate_pass": roundtrip_max_abs < 1e-10,
            "n_walkers": N_WALKERS,
            "target_steps": TARGET_STEPS,
        })
        if not result["dimension_gate_pass"] or not result["roundtrip_gate_pass"] or not math.isfinite(z_mode_with_jac):
            result["verdict"] = "D93_MODE_CENTERED_TRANSFORMED_DIME_BLOCKED_WITH_EXACT_REASON"
            result["wall_seconds"] = round(time.time() - started, 6)
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return

        radius_rows = radius_preflight(mod, bptrans, d92, mod.prior, prior_names, z_mode)
        write_tsv(
            RADIUS_PREFLIGHT_TSV,
            radius_rows,
            ["radius", "finite_starts", "attempts", "target_logprob_min", "target_logprob_median", "target_logprob_max", "z_distance_median"],
        )
        result["radius_preflight"] = radius_rows

        variant_rows: list[dict[str, Any]] = []
        watched_rows: list[dict[str, Any]] = []
        rhat_rows: list[dict[str, Any]] = []
        all_start_rows: list[dict[str, Any]] = []
        for variant, radius, include_jacobian, seed in RUN_VARIANTS:
            summary, watched, rhats, start_rows = run_variant(
                mod,
                ew,
                bptrans,
                d92,
                mod.prior,
                prior_names,
                z_mode,
                variant,
                radius,
                include_jacobian,
                seed,
            )
            variant_rows.append(summary)
            watched_rows.extend(watched)
            rhat_rows.extend(rhats)
            for row in start_rows:
                row["variant"] = variant
            all_start_rows.extend(start_rows)

        write_tsv(
            STARTS_TSV,
            all_start_rows,
            [
                "variant",
                "seed",
                "radius",
                "attempt_index",
                "accepted_start_index",
                "finite",
                "raw_logprob",
                "log_jacobian",
                "target_logprob",
                "z_min",
                "z_max",
                "raw_min",
                "raw_max",
                "z_distance_from_mode",
            ],
        )
        write_tsv(
            VARIANT_SUMMARY_TSV,
            variant_rows,
            [
                "variant",
                "radius",
                "seed",
                "include_jacobian",
                "n_walkers",
                "target_steps",
                "backend_path",
                "backend_exists",
                "backend_size_bytes",
                "chain_shape",
                "log_prob_shape",
                "log_prob_finite_count",
                "log_prob_total_count",
                "log_prob_all_finite",
                "accepted_moves",
                "accepted_shape",
                "transformed_min",
                "transformed_max",
                "raw_min",
                "raw_max",
                "max_log_prob",
                "min_log_prob",
                "initial_z_distance_mean",
                "final_z_distance_mean",
                "final_z_distance_max",
                "mean_abs_delta_z_per_step",
                "max_abs_delta_z_per_step",
                "smoke_rhat_max",
                "smoke_rhat_above_1p1_count",
            ],
        )
        write_tsv(WATCHED_TSV, watched_rows, ["variant", "parameter", "raw_mean", "raw_sd", "raw_min", "raw_max", "smoke_split_rhat"])
        write_tsv(SMOKE_RHAT_TSV, rhat_rows, ["variant", "parameter", "smoke_split_rhat"])

        result["variant_summaries"] = variant_rows
        result["all_hdf_finite"] = all(row["log_prob_all_finite"] for row in variant_rows)
        result["all_variants_moved"] = all(row["accepted_moves"] > 0 and row["mean_abs_delta_z_per_step"] > 0 for row in variant_rows)
        result["smoke_rhat_max_by_variant"] = {row["variant"]: row["smoke_rhat_max"] for row in variant_rows}
        result["smoke_rhat_above_1p1_by_variant"] = {row["variant"]: row["smoke_rhat_above_1p1_count"] for row in variant_rows}
        worst_rhat = max(row["smoke_rhat_max"] for row in variant_rows if math.isfinite(row["smoke_rhat_max"]))
        result["worst_smoke_rhat"] = worst_rhat

        if result["all_hdf_finite"] and result["all_variants_moved"] and worst_rhat <= 1.5:
            result["verdict"] = "D93_MODE_CENTERED_TRANSFORMED_DIME_DIAGNOSTIC_READY_WITH_LIMITS"
        elif result["all_hdf_finite"] and result["all_variants_moved"]:
            result["verdict"] = "D93_LOCAL_TRANSFORMED_GEOMETRY_STILL_BLOCKED_WITH_EVIDENCE"
        else:
            result["verdict"] = "D93_MODE_CENTERED_TRANSFORMED_DIME_BLOCKED_WITH_EXACT_REASON"

        NODE_CARD.write_text(
            "# D93 Node 001: Mode-Centered Transformed-DIME Diagnostic\n\n"
            "This node tests whether D92's high smoke diagnostics came primarily from broad finite-prior starts. "
            "It reuses the reconstructed transform and changes only start geometry. "
            "It is not posterior convergence, author-native bptrans parity, or final BGS truth.\n",
            encoding="utf-8",
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d93", exc)
        result["verdict"] = "D93_MODE_CENTERED_TRANSFORMED_DIME_BLOCKED_WITH_EXACT_REASON"

    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
