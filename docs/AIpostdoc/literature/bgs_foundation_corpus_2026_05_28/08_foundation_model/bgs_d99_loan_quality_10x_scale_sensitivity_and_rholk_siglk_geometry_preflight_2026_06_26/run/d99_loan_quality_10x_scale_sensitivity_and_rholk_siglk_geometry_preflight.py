#!/usr/bin/env python3
"""D99 package-local loan-quality scale sensitivity preflight."""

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

D76 = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23"
D91 = FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26"
D92 = FOUNDATION / "bgs_d92_reconstructed_prior_transform_author_dime_diagnostic_2026_06_26"
D93 = FOUNDATION / "bgs_d93_mode_centered_transformed_dime_diagnostic_2026_06_26"
D98 = FOUNDATION / "bgs_d98_loan_quality_spread_scale_measurement_variance_audit_2026_06_26"

D76_YAML = D76 / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml"
D76_DATA = D76 / "local_inputs/BGS_est_data_d76_copy.csv"
D76_MODE = D76 / "local_inputs/d76_d75d_mode.mat"
D91_RUNNER = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D92_RUNNER = D92 / "run/d92_reconstructed_prior_transform_author_dime_diagnostic.py"
D93_RUNNER = D93 / "run/d93_mode_centered_transformed_dime_diagnostic.py"
D98_RESULT = D98 / "run/d98_loan_quality_spread_scale_measurement_variance_audit_result.json"

LOCAL_DATA = LOCAL / "BGS_est_data_d99_copy.csv"
LOCAL_MODE = LOCAL / "d99_d75d_mode.mat"
SOURCE10_YAML = LOCAL / "bgs_rnk_exo_l68a_d75d_restricted_source10.yaml"
SCALE1_YAML = LOCAL / "bgs_rnk_exo_l68a_d75d_restricted_scale1.yaml"

RESULT_JSON = RUN / "d99_loan_quality_10x_scale_sensitivity_and_rholk_siglk_geometry_preflight_result.json"
SOURCE_AUDIT = RUN / "d99_source_artifact_audit.tsv"
VARIANT_DIFF = RUN / "d99_variant_diff.tsv"
SETUP_TSV = RUN / "d99_setup_preflight.tsv"
GRID_TSV = RUN / "d99_rholk_siglk_logprob_grid.tsv"
STARTS_TSV = RUN / "d99_mode_centered_start_diagnostics.tsv"
SUMMARY_TSV = RUN / "d99_variant_smoke_summary.tsv"
WATCHED_TSV = RUN / "d99_watched_parameter_summary.tsv"
RHAT_TSV = RUN / "d99_smoke_rhat.tsv"
NODE_CARD = NODE_CARDS / "d99_node_001_loan_quality_10x_scale_sensitivity.md"
COMPAT_PATH = RUN / "d99_compatibility_shim_report.tsv"

EXPECTED_NDIM = 45
N_WALKERS = 64
TARGET_STEPS = 128
RADIUS = 0.05
SEED_BASE = 9900
GZSPREAD_MEASUREMENT_STDERR = 0.02334678064171714
WATCHED_PARAMS = [
    "rho_lk",
    "sig_lk",
    "rootb1",
    "rootb2",
    "LEV",
    "kap_tau",
    "rho_p",
    "sig_u",
    "phiss",
    "pac",
    "theta",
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


def fail_result(result: dict[str, Any], step: str, exc: BaseException) -> None:
    result[f"{step}_status"] = "ERROR"
    result[f"{step}_error_type"] = type(exc).__name__
    result[f"{step}_error"] = str(exc)
    result[f"{step}_traceback_tail"] = traceback.format_exc().splitlines()[-60:]


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def audit_sources() -> dict[str, Any]:
    rows = []
    for role, path in [
        ("d76_yaml", D76_YAML),
        ("d76_data", D76_DATA),
        ("d76_mode", D76_MODE),
        ("d91_runner", D91_RUNNER),
        ("d92_runner", D92_RUNNER),
        ("d93_runner", D93_RUNNER),
        ("d98_result", D98_RESULT),
    ]:
        rows.append({"role": role, "path": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else ""})
    write_tsv(SOURCE_AUDIT, rows, ["role", "path", "exists", "sha256"])
    missing = [row["role"] for row in rows if not row["exists"]]
    return {"status": "OK" if not missing else "MISSING", "missing": missing}


def make_variants() -> list[dict[str, Any]]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    shutil.copy2(D76_DATA, LOCAL_DATA)
    shutil.copy2(D76_MODE, LOCAL_MODE)
    source_text = D76_YAML.read_text(encoding="utf-8")
    source_row = "    ~ lamb_k       = rho_lk*lamb_k(-1) + 10*e_lk"
    scale1_row = "    ~ lamb_k       = rho_lk*lamb_k(-1) + e_lk # D99 diagnostic: package-local 1x scale sensitivity"
    if source_row not in source_text:
        raise RuntimeError("source 10*e_lk row not found in D76 YAML")
    SOURCE10_YAML.write_text(source_text, encoding="utf-8")
    SCALE1_YAML.write_text(source_text.replace(source_row, scale1_row, 1), encoding="utf-8")
    rows = [
        {
            "variant": "source10",
            "yaml_path": rel(SOURCE10_YAML),
            "changed_row": "none",
            "old_text": source_row.strip(),
            "new_text": source_row.strip(),
            "scale_multiplier": 10.0,
            "sha256": sha256(SOURCE10_YAML),
        },
        {
            "variant": "scale1",
            "yaml_path": rel(SCALE1_YAML),
            "changed_row": "loan_quality_process_only",
            "old_text": source_row.strip(),
            "new_text": scale1_row.strip(),
            "scale_multiplier": 1.0,
            "sha256": sha256(SCALE1_YAML),
        },
    ]
    write_tsv(VARIANT_DIFF, rows, ["variant", "yaml_path", "changed_row", "old_text", "new_text", "scale_multiplier", "sha256"])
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


def patch_d91_paths(d91, yaml_path: Path) -> None:
    d91.LOCAL_YAML = yaml_path
    d91.LOCAL_DATA = LOCAL_DATA
    d91.LOCAL_MODE = LOCAL_MODE
    d91.COMPAT_PATH = COMPAT_PATH


def setup_variant(variant: str, yaml_path: Path, multiplier: float, d91, d92, d93, DSGE, get_emc_prior) -> dict[str, Any]:
    patch_d91_paths(d91, yaml_path)
    mod, loaded = d91.setup_model(DSGE)
    prior_names = d91.prior_names(mod)
    vector, projection_rows, projection_complete, projection_missing = d91.mode_projection(mod, prior_names)
    raw_mode_lp = float(mod.lprob(vector, linear=True, verbose=False, lprob_seed="set")) if projection_complete else math.nan
    frozen, log_prior, bptrans, initv, bounds = get_emc_prior(mod.prior, verbose=False)
    z_mode = bptrans(vector, False) if projection_complete else np.full(len(prior_names), math.nan)
    roundtrip = bptrans(z_mode, True) if projection_complete else np.full(len(prior_names), math.nan)
    roundtrip_max_abs = float(np.nanmax(np.abs(roundtrip - vector))) if projection_complete else math.nan
    z_mode_lp = d93.transformed_target(mod, bptrans, d92, mod.prior, prior_names, True, z_mode) if projection_complete else math.nan
    rho_idx = prior_names.index("rho_lk")
    sig_idx = prior_names.index("sig_lk")
    setup = {
        "variant": variant,
        "yaml_path": rel(yaml_path),
        "scale_multiplier": multiplier,
        "loaded_rows": int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0,
        "ndim": int(getattr(mod, "ndim")),
        "n_priors": len(prior_names),
        "projection_complete": projection_complete,
        "projection_missing": ",".join(projection_missing),
        "raw_mode_logprob": raw_mode_lp,
        "z_mode_logprob_with_jacobian": z_mode_lp,
        "roundtrip_max_abs": roundtrip_max_abs,
        "rho_lk_mode": float(vector[rho_idx]) if projection_complete else math.nan,
        "sig_lk_mode": float(vector[sig_idx]) if projection_complete else math.nan,
        "effective_lamb_k_innovation_std_at_mode": multiplier * float(vector[sig_idx]) if projection_complete else math.nan,
        "effective_to_gzspread_measurement_stderr_ratio": multiplier * float(vector[sig_idx]) / GZSPREAD_MEASUREMENT_STDERR if projection_complete else math.nan,
        "setup_gate_pass": int(getattr(mod, "ndim")) == EXPECTED_NDIM and len(prior_names) == EXPECTED_NDIM and projection_complete and math.isfinite(raw_mode_lp) and roundtrip_max_abs < 1e-10,
    }
    return {
        "variant": variant,
        "multiplier": multiplier,
        "yaml_path": yaml_path,
        "mod": mod,
        "prior_names": prior_names,
        "vector": vector,
        "bptrans": bptrans,
        "z_mode": z_mode,
        "setup": setup,
    }


def grid_rows_for_variant(ctx: dict[str, Any], d92, d93) -> list[dict[str, Any]]:
    mod = ctx["mod"]
    prior_names = ctx["prior_names"]
    vector = np.asarray(ctx["vector"], dtype=float)
    bptrans = ctx["bptrans"]
    multiplier = float(ctx["multiplier"])
    rho_idx = prior_names.index("rho_lk")
    sig_idx = prior_names.index("sig_lk")
    rho_values = sorted({0.90, 0.95, float(vector[rho_idx]), 0.99})
    sig_values = sorted({0.10, 0.20, float(vector[sig_idx]), 0.54})
    rows: list[dict[str, Any]] = []
    for rho in rho_values:
        for sig in sig_values:
            draw = vector.copy()
            draw[rho_idx] = rho
            draw[sig_idx] = sig
            try:
                raw_lp = float(mod.lprob(draw, linear=True, verbose=False, lprob_seed="set"))
                z = bptrans(draw, False)
                z_lp = d93.transformed_target(mod, bptrans, d92, mod.prior, prior_names, True, z)
                status = "OK" if math.isfinite(raw_lp) and math.isfinite(z_lp) else "NONFINITE"
                error = ""
            except Exception as exc:  # noqa: BLE001
                raw_lp = math.nan
                z_lp = math.nan
                status = f"ERROR:{type(exc).__name__}"
                error = str(exc)
            eff = multiplier * sig
            denom = max(1.0 - rho * rho, 0.0)
            uncond = eff / math.sqrt(denom) if denom > 0 else math.inf
            rows.append({
                "variant": ctx["variant"],
                "scale_multiplier": multiplier,
                "rho_lk": rho,
                "sig_lk": sig,
                "effective_lamb_k_innovation_std": eff,
                "ar1_unconditional_scale_approx": uncond,
                "effective_to_gzspread_measurement_stderr_ratio": eff / GZSPREAD_MEASUREMENT_STDERR,
                "raw_logprob": raw_lp,
                "z_logprob_with_jacobian": z_lp,
                "status": status,
                "error": error,
            })
    return rows


def run_smoke(ctx: dict[str, Any], d92, d93, ew, seed: int) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    import emcee

    mod = ctx["mod"]
    prior_names = ctx["prior_names"]
    bptrans = ctx["bptrans"]
    z_mode = ctx["z_mode"]
    z_starts, start_rows = d93.mode_centered_starts(
        mod,
        bptrans,
        d92,
        mod.prior,
        prior_names,
        z_mode,
        target_n=N_WALKERS,
        radius=RADIUS,
        seed=seed,
        include_jacobian=True,
    )
    for row in start_rows:
        row["variant"] = ctx["variant"]
    if len(z_starts) != N_WALKERS:
        raise RuntimeError(f"{ctx['variant']} produced {len(z_starts)} finite starts out of {N_WALKERS}")

    def target(z):
        return d93.transformed_target(mod, bptrans, d92, mod.prior, prior_names, True, z)

    OUTPUT.mkdir(parents=True, exist_ok=True)
    backend_path = OUTPUT / f"d99_{ctx['variant']}_mode_centered_jacobian_64w128.h5"
    if backend_path.exists():
        backend_path.unlink()
    backend = emcee.backends.HDFBackend(str(backend_path))
    backend.reset(N_WALKERS, EXPECTED_NDIM)
    moves = ew.DIMEMove(aimh_prob=0.1, live_dangerously=True)
    sampler = emcee.EnsembleSampler(N_WALKERS, EXPECTED_NDIM, target, moves=moves, backend=backend)
    sampler.run_mcmc(z_starts, TARGET_STEPS, progress=True, skip_initial_state_check=True)
    with h5py.File(backend_path, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"])
        log_prob = np.asarray(handle["mcmc/log_prob"])
        accepted = np.asarray(handle["mcmc/accepted"])
    raw_chain = bptrans(chain, True)
    flat_raw = raw_chain.reshape(-1, raw_chain.shape[-1])
    step_delta = np.diff(chain, axis=0)
    rhat_rows: list[dict[str, Any]] = []
    watched_rows: list[dict[str, Any]] = []
    for idx, name in enumerate(prior_names):
        rhat_rows.append({"variant": ctx["variant"], "parameter": name, "smoke_split_rhat": split_rhat(raw_chain[:, :, idx])})
    finite_rhats = [row["smoke_split_rhat"] for row in rhat_rows if math.isfinite(row["smoke_split_rhat"])]
    for name in WATCHED_PARAMS:
        if name not in prior_names:
            continue
        idx = prior_names.index(name)
        series = raw_chain[:, :, idx]
        watched_rows.append({
            "variant": ctx["variant"],
            "parameter": name,
            "raw_mean": float(np.nanmean(series)),
            "raw_sd": float(np.nanstd(series)),
            "raw_min": float(np.nanmin(series)),
            "raw_max": float(np.nanmax(series)),
            "smoke_split_rhat": split_rhat(series),
        })
    summary = {
        "variant": ctx["variant"],
        "backend_path": rel(backend_path),
        "backend_exists": backend_path.exists(),
        "backend_size_bytes": backend_path.stat().st_size if backend_path.exists() else 0,
        "chain_shape": list(chain.shape),
        "log_prob_finite_count": int(np.isfinite(log_prob).sum()),
        "log_prob_total_count": int(log_prob.size),
        "log_prob_all_finite": bool(np.isfinite(log_prob).all()),
        "accepted_moves": int(np.asarray(accepted).sum()),
        "mean_abs_delta_z_per_step": float(np.nanmean(np.abs(step_delta))) if step_delta.size else math.nan,
        "raw_min": float(np.nanmin(flat_raw)),
        "raw_max": float(np.nanmax(flat_raw)),
        "smoke_rhat_max": max(finite_rhats) if finite_rhats else math.nan,
        "smoke_rhat_above_1p1_count": int(sum(1 for value in finite_rhats if value > 1.1)),
        "rho_lk_smoke_rhat": next((row["smoke_split_rhat"] for row in rhat_rows if row["parameter"] == "rho_lk"), math.nan),
        "sig_lk_smoke_rhat": next((row["smoke_split_rhat"] for row in rhat_rows if row["parameter"] == "sig_lk"), math.nan),
    }
    return summary, watched_rows, rhat_rows, start_rows


def main() -> None:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D99",
        "objective": "package-local loan-quality 10x scale sensitivity and rho_lk/sig_lk geometry preflight",
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "non_claims": [
            "package_local_sensitivity_only",
            "no_source_yaml_or_model_edit",
            "no_source_truth_claim",
            "no_posterior_convergence",
            "no_posterior_validity",
            "no_pydsge_dynare_equivalence",
            "no_final_bgs_truth",
            "no_shock_or_counterfactual",
        ],
    }
    try:
        audit = audit_sources()
        result["source_artifact_audit"] = audit
        if audit["status"] != "OK":
            result["verdict"] = "D99_LOAN_QUALITY_SCALE_SENSITIVITY_BLOCKED_WITH_EXACT_REASON"
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return
        variant_rows = make_variants()
        result["variant_diff_rows"] = variant_rows

        d91 = load_module(D91_RUNNER, "d99_d91_runner")
        d92 = load_module(D92_RUNNER, "d99_d92_runner")
        d93 = load_module(D93_RUNNER, "d99_d93_runner")
        d91.install_numba_cache_shim()
        d91.install_compat_shims()
        d91.install_pydsge_symbol_shim()
        write_tsv(COMPAT_PATH, d91.COMPAT_ROWS, ["shim", "status", "reason"])

        from pydsge import DSGE
        import emcwrap as ew
        from emcwrap.tools import get_prior as get_emc_prior

        contexts = []
        setup_rows = []
        for row in variant_rows:
            ctx = setup_variant(
                row["variant"],
                Path(ROOT / row["yaml_path"]),
                float(row["scale_multiplier"]),
                d91,
                d92,
                d93,
                DSGE,
                get_emc_prior,
            )
            contexts.append(ctx)
            setup_rows.append(ctx["setup"])
        write_tsv(
            SETUP_TSV,
            setup_rows,
            [
                "variant",
                "yaml_path",
                "scale_multiplier",
                "loaded_rows",
                "ndim",
                "n_priors",
                "projection_complete",
                "projection_missing",
                "raw_mode_logprob",
                "z_mode_logprob_with_jacobian",
                "roundtrip_max_abs",
                "rho_lk_mode",
                "sig_lk_mode",
                "effective_lamb_k_innovation_std_at_mode",
                "effective_to_gzspread_measurement_stderr_ratio",
                "setup_gate_pass",
            ],
        )
        result["setup_rows"] = setup_rows
        if not all(row["setup_gate_pass"] for row in setup_rows):
            result["verdict"] = "D99_LOAN_QUALITY_SCALE_SENSITIVITY_BLOCKED_WITH_EXACT_REASON"
            result["wall_seconds"] = round(time.time() - started, 6)
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return

        grid_rows: list[dict[str, Any]] = []
        for ctx in contexts:
            grid_rows.extend(grid_rows_for_variant(ctx, d92, d93))
        write_tsv(
            GRID_TSV,
            grid_rows,
            [
                "variant",
                "scale_multiplier",
                "rho_lk",
                "sig_lk",
                "effective_lamb_k_innovation_std",
                "ar1_unconditional_scale_approx",
                "effective_to_gzspread_measurement_stderr_ratio",
                "raw_logprob",
                "z_logprob_with_jacobian",
                "status",
                "error",
            ],
        )
        result["grid_status_counts"] = {
            variant: {
                status: sum(1 for row in grid_rows if row["variant"] == variant and row["status"] == status)
                for status in sorted({row["status"] for row in grid_rows if row["variant"] == variant})
            }
            for variant in [ctx["variant"] for ctx in contexts]
        }

        summary_rows: list[dict[str, Any]] = []
        watched_rows: list[dict[str, Any]] = []
        rhat_rows: list[dict[str, Any]] = []
        start_rows: list[dict[str, Any]] = []
        for idx, ctx in enumerate(contexts):
            summary, watched, rhats, starts = run_smoke(ctx, d92, d93, ew, SEED_BASE + idx)
            summary_rows.append(summary)
            watched_rows.extend(watched)
            rhat_rows.extend(rhats)
            start_rows.extend(starts)
        write_tsv(SUMMARY_TSV, summary_rows, ["variant", "backend_path", "backend_exists", "backend_size_bytes", "chain_shape", "log_prob_finite_count", "log_prob_total_count", "log_prob_all_finite", "accepted_moves", "mean_abs_delta_z_per_step", "raw_min", "raw_max", "smoke_rhat_max", "smoke_rhat_above_1p1_count", "rho_lk_smoke_rhat", "sig_lk_smoke_rhat"])
        write_tsv(WATCHED_TSV, watched_rows, ["variant", "parameter", "raw_mean", "raw_sd", "raw_min", "raw_max", "smoke_split_rhat"])
        write_tsv(RHAT_TSV, rhat_rows, ["variant", "parameter", "smoke_split_rhat"])
        write_tsv(STARTS_TSV, start_rows, ["variant", "seed", "radius", "attempt_index", "accepted_start_index", "finite", "raw_logprob", "log_jacobian", "target_logprob", "z_min", "z_max", "raw_min", "raw_max", "z_distance_from_mode"])

        by_variant = {row["variant"]: row for row in summary_rows}
        source = by_variant["source10"]
        scale1 = by_variant["scale1"]
        rho_improvement = source["rho_lk_smoke_rhat"] - scale1["rho_lk_smoke_rhat"]
        sig_improvement = source["sig_lk_smoke_rhat"] - scale1["sig_lk_smoke_rhat"]
        max_improvement = source["smoke_rhat_max"] - scale1["smoke_rhat_max"]
        count_improvement = source["smoke_rhat_above_1p1_count"] - scale1["smoke_rhat_above_1p1_count"]
        result.update({
            "summary_rows": summary_rows,
            "rho_lk_rhat_improvement_source_minus_scale1": rho_improvement,
            "sig_lk_rhat_improvement_source_minus_scale1": sig_improvement,
            "max_rhat_improvement_source_minus_scale1": max_improvement,
            "rhat_above_1p1_count_improvement_source_minus_scale1": count_improvement,
            "all_logprob_finite": all(row["log_prob_all_finite"] for row in summary_rows),
            "all_variants_moved": all(row["accepted_moves"] > 0 and row["mean_abs_delta_z_per_step"] > 0 for row in summary_rows),
        })
        if result["all_logprob_finite"] and result["all_variants_moved"] and (rho_improvement > 0.05 or sig_improvement > 0.05 or max_improvement > 0.05):
            result["verdict"] = "D99_LOAN_QUALITY_SCALE_SENSITIVITY_REPAIR_SUPPORTED_FOR_FOLLOWUP"
            result["next_frontier"] = "D100_LOAN_QUALITY_SCALE_REPAIR_SOURCE_INTERPRETATION_AND_DYNARE_BRIDGE_VARIANT"
        elif result["all_logprob_finite"] and result["all_variants_moved"]:
            result["verdict"] = "D99_LOAN_QUALITY_SCALE_SENSITIVITY_NOT_SUPPORTED_MOVE_TO_QE_ROOT_NODE"
            result["next_frontier"] = "D97_HYP_02_QE_BOND_ROOT_MEASUREMENT_AUDIT"
        else:
            result["verdict"] = "D99_LOAN_QUALITY_SCALE_SENSITIVITY_BLOCKED_WITH_EXACT_REASON"
            result["next_frontier"] = "D99_RUNTIME_BLOCKER_REPAIR"

        NODE_CARD.write_text(
            "# D99 Node 001: Loan-Quality 10x Scale Sensitivity\n\n"
            "D99 compares the source-preserved `10*e_lk` loan-quality process with a "
            "package-local diagnostic `1*e_lk` process. The variant is a sensitivity "
            "test only; it does not edit source files and does not assert that the "
            "source equation is wrong.\n",
            encoding="utf-8",
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d99", exc)
        result["verdict"] = "D99_LOAN_QUALITY_SCALE_SENSITIVITY_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "D99_RUNTIME_BLOCKER_REPAIR"

    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
