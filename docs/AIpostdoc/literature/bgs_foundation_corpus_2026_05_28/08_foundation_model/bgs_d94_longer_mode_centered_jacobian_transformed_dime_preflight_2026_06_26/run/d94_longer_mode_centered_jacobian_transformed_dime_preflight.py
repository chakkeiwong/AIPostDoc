#!/usr/bin/env python3
"""D94 longer mode-centered Jacobian transformed-DIME preflight."""

from __future__ import annotations

import csv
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

D92 = FOUNDATION / "bgs_d92_reconstructed_prior_transform_author_dime_diagnostic_2026_06_26"
D93 = FOUNDATION / "bgs_d93_mode_centered_transformed_dime_diagnostic_2026_06_26"
D93_RUNNER = D93 / "run/d93_mode_centered_transformed_dime_diagnostic.py"
D93_YAML = D93 / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted_copy.yaml"
D93_DATA = D93 / "local_inputs/BGS_est_data_d93_copy.csv"
D93_MODE = D93 / "local_inputs/d93_d75d_mode.mat"
D93_RESULT = D93 / "run/d93_mode_centered_transformed_dime_diagnostic_result.json"

LOCAL_YAML = LOCAL / "bgs_rnk_exo_l68a_d75d_restricted_copy.yaml"
LOCAL_DATA = LOCAL / "BGS_est_data_d94_copy.csv"
LOCAL_MODE = LOCAL / "d94_d75d_mode.mat"

RESULT_JSON = RUN / "d94_longer_mode_centered_jacobian_transformed_dime_preflight_result.json"
SOURCE_AUDIT = RUN / "d94_source_artifact_audit.tsv"
COMPAT_PATH = RUN / "d94_compatibility_shim_report.tsv"
STARTS_TSV = RUN / "d94_start_diagnostics.tsv"
SUMMARY_TSV = RUN / "d94_variant_summary.tsv"
WATCHED_TSV = RUN / "d94_watched_parameter_summary.tsv"
RHAT_TSV = RUN / "d94_smoke_rhat.tsv"
COV_TSV = RUN / "d94_transformed_covariance_eigenspectrum.tsv"
TOP_BLOCKERS_TSV = RUN / "d94_top_rhat_blockers.tsv"
NODE_CARD = NODE_CARDS / "d94_node_001_longer_mode_centered_jacobian_transformed_dime.md"

EXPECTED_NDIM = 45
N_WALKERS = 128
TARGET_STEPS = 256
RADIUS = 0.08
SEED = 9401
VARIANT = "d94_medium_radius_jacobian_128w256"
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


def fail_result(result: dict[str, Any], step: str, exc: BaseException) -> None:
    result[f"{step}_status"] = "ERROR"
    result[f"{step}_error_type"] = type(exc).__name__
    result[f"{step}_error"] = str(exc)
    result[f"{step}_traceback_tail"] = traceback.format_exc().splitlines()[-60:]


def load_d93_module():
    spec = importlib.util.spec_from_file_location("d93_runner", D93_RUNNER)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load D93 runner from {D93_RUNNER}")
    module = importlib.util.module_from_spec(spec)
    sys.modules["d93_runner"] = module
    spec.loader.exec_module(module)
    return module


def copy_inputs() -> dict[str, Any]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    rows = [
        {"role": "d93_yaml", "path": str(D93_YAML), "exists": D93_YAML.exists(), "sha256": sha256(D93_YAML) if D93_YAML.exists() else ""},
        {"role": "d93_data", "path": str(D93_DATA), "exists": D93_DATA.exists(), "sha256": sha256(D93_DATA) if D93_DATA.exists() else ""},
        {"role": "d93_mode", "path": str(D93_MODE), "exists": D93_MODE.exists(), "sha256": sha256(D93_MODE) if D93_MODE.exists() else ""},
        {"role": "d93_result", "path": str(D93_RESULT), "exists": D93_RESULT.exists(), "sha256": sha256(D93_RESULT) if D93_RESULT.exists() else ""},
    ]
    write_tsv(SOURCE_AUDIT, rows, ["role", "path", "exists", "sha256"])
    missing = [row for row in rows if not row["exists"]]
    if missing:
        return {"status": "MISSING", "missing": missing}
    shutil.copy2(D93_YAML, LOCAL_YAML)
    shutil.copy2(D93_DATA, LOCAL_DATA)
    shutil.copy2(D93_MODE, LOCAL_MODE)
    return {
        "status": "OK",
        "hashes": {
            "yaml": sha256(LOCAL_YAML),
            "data": sha256(LOCAL_DATA),
            "mode": sha256(LOCAL_MODE),
        },
    }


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


def main() -> None:
    started = time.time()
    LOGS.mkdir(parents=True, exist_ok=True)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D94",
        "goal": "D94_LONGER_MODE_CENTERED_JACOBIAN_TRANSFORMED_DIME_PREFLIGHT",
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "non_claims": [
            "no_posterior_convergence_unless_declared_gate_passes",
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
            result["verdict"] = "D94_LONGER_TRANSFORMED_DIME_RUNTIME_BLOCKED_WITH_EXACT_REASON"
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return

        d93 = load_d93_module()
        d92 = d93.load_d92_module()
        d91 = d92.load_d91_module()
        d91.LOCAL_YAML = LOCAL_YAML
        d91.LOCAL_DATA = LOCAL_DATA
        d91.LOCAL_MODE = LOCAL_MODE
        d91.COMPAT_PATH = COMPAT_PATH
        d91.install_numba_cache_shim()
        d91.install_compat_shims()
        d91.install_pydsge_symbol_shim()
        write_tsv(COMPAT_PATH, d91.COMPAT_ROWS, ["shim", "status", "reason"])

        from pydsge import DSGE
        import emcee
        import emcwrap as ew
        from emcwrap.tools import get_prior as get_emc_prior

        mod, loaded = d91.setup_model(DSGE)
        prior_names = d91.prior_names(mod)
        vector, _ = d92.mode_vector(d91, mod, prior_names)
        raw_mode_lp = float(mod.lprob(vector, linear=True, verbose=False, lprob_seed="set"))
        frozen, log_prior, bptrans, initv, bounds = get_emc_prior(mod.prior, verbose=False)
        z_mode = bptrans(vector, False)
        roundtrip_max_abs = float(np.nanmax(np.abs(bptrans(z_mode, True) - vector)))
        z_mode_with_jac = d93.transformed_target(mod, bptrans, d92, mod.prior, prior_names, True, z_mode)

        result.update({
            "setup_status": "OK",
            "loaded_rows": int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0,
            "ndim": int(getattr(mod, "ndim")),
            "n_priors": len(prior_names),
            "prior_names": prior_names,
            "raw_mode_logprob": raw_mode_lp,
            "z_mode_with_jac_logprob": z_mode_with_jac,
            "transform_roundtrip_max_abs": roundtrip_max_abs,
            "native_bptrans_present": hasattr(mod, "bptrans"),
            "dimension_gate_pass": int(getattr(mod, "ndim")) == EXPECTED_NDIM and len(prior_names) == EXPECTED_NDIM,
            "roundtrip_gate_pass": roundtrip_max_abs < 1e-10,
            "n_walkers": N_WALKERS,
            "target_steps": TARGET_STEPS,
            "radius": RADIUS,
            "seed": SEED,
        })
        if not result["dimension_gate_pass"] or not result["roundtrip_gate_pass"] or not math.isfinite(z_mode_with_jac):
            result["verdict"] = "D94_LONGER_TRANSFORMED_DIME_RUNTIME_BLOCKED_WITH_EXACT_REASON"
            result["wall_seconds"] = round(time.time() - started, 6)
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return

        z_starts, start_rows = d93.mode_centered_starts(
            mod,
            bptrans,
            d92,
            mod.prior,
            prior_names,
            z_mode,
            target_n=N_WALKERS,
            radius=RADIUS,
            seed=SEED,
            include_jacobian=True,
        )
        write_tsv(
            STARTS_TSV,
            start_rows,
            ["seed", "radius", "attempt_index", "accepted_start_index", "finite", "raw_logprob", "log_jacobian", "target_logprob", "z_min", "z_max", "raw_min", "raw_max", "z_distance_from_mode"],
        )
        if len(z_starts) != N_WALKERS:
            result["finite_starts"] = int(len(z_starts))
            result["verdict"] = "D94_LONGER_TRANSFORMED_DIME_RUNTIME_BLOCKED_WITH_EXACT_REASON"
            result["wall_seconds"] = round(time.time() - started, 6)
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return

        def target(z):
            return d93.transformed_target(mod, bptrans, d92, mod.prior, prior_names, True, z)

        backend_path = OUTPUT / f"{VARIANT}.h5"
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
        flat_z = chain.reshape(-1, chain.shape[-1])
        flat_raw = raw_chain.reshape(-1, raw_chain.shape[-1])
        step_delta = np.diff(chain, axis=0)
        initial_dist = np.linalg.norm(z_starts - z_mode, axis=1)
        final_dist = np.linalg.norm(chain[-1] - z_mode, axis=1)

        rhat_rows: list[dict[str, Any]] = []
        watched_rows: list[dict[str, Any]] = []
        for idx, name in enumerate(prior_names):
            rhat_rows.append({"variant": VARIANT, "parameter": name, "smoke_split_rhat": split_rhat(raw_chain[:, :, idx])})
        for name in WATCHED_PARAMS:
            if name not in prior_names:
                continue
            idx = prior_names.index(name)
            series = raw_chain[:, :, idx]
            watched_rows.append({
                "variant": VARIANT,
                "parameter": name,
                "raw_mean": float(np.nanmean(series)),
                "raw_sd": float(np.nanstd(series)),
                "raw_min": float(np.nanmin(series)),
                "raw_max": float(np.nanmax(series)),
                "smoke_split_rhat": split_rhat(series),
            })
        finite_rhats = [row["smoke_split_rhat"] for row in rhat_rows if math.isfinite(row["smoke_split_rhat"])]
        top_blockers = sorted(rhat_rows, key=lambda row: float(row["smoke_split_rhat"]), reverse=True)[:15]

        cov = np.cov(flat_z, rowvar=False)
        eigvals = np.linalg.eigvalsh(cov)
        cov_rows = [
            {"rank_order": rank + 1, "eigenvalue": float(value), "tail": "ascending"}
            for rank, value in enumerate(eigvals[:10])
        ] + [
            {"rank_order": rank + 1, "eigenvalue": float(value), "tail": "descending"}
            for rank, value in enumerate(eigvals[::-1][:10])
        ]
        summary = {
            "variant": VARIANT,
            "backend_path": str(backend_path),
            "backend_exists": backend_path.exists(),
            "backend_size_bytes": backend_path.stat().st_size if backend_path.exists() else 0,
            "chain_shape": list(chain.shape),
            "log_prob_shape": list(log_prob.shape),
            "log_prob_finite_count": int(np.isfinite(log_prob).sum()),
            "log_prob_total_count": int(log_prob.size),
            "log_prob_all_finite": bool(np.isfinite(log_prob).all()),
            "accepted_moves": int(accepted.sum()),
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
            "cov_eig_min": float(eigvals.min()),
            "cov_eig_max": float(eigvals.max()),
            "cov_condition": float(eigvals.max() / eigvals.min()),
        }
        write_tsv(
            SUMMARY_TSV,
            [summary],
            [
                "variant",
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
                "cov_eig_min",
                "cov_eig_max",
                "cov_condition",
            ],
        )
        write_tsv(WATCHED_TSV, watched_rows, ["variant", "parameter", "raw_mean", "raw_sd", "raw_min", "raw_max", "smoke_split_rhat"])
        write_tsv(RHAT_TSV, rhat_rows, ["variant", "parameter", "smoke_split_rhat"])
        write_tsv(COV_TSV, cov_rows, ["rank_order", "eigenvalue", "tail"])
        write_tsv(TOP_BLOCKERS_TSV, top_blockers, ["variant", "parameter", "smoke_split_rhat"])

        result["summary"] = summary
        result["top_rhat_blockers"] = top_blockers
        result["finite_starts"] = int(len(z_starts))
        result["all_hdf_finite"] = summary["log_prob_all_finite"]
        result["all_variants_moved"] = summary["accepted_moves"] > 0 and summary["mean_abs_delta_z_per_step"] > 0
        d93_best_max = 1.6377240629428005
        result["d93_best_smoke_rhat_max"] = d93_best_max
        result["improved_vs_d93_best"] = bool(summary["smoke_rhat_max"] < d93_best_max)
        if summary["log_prob_all_finite"] and summary["accepted_moves"] > 0 and summary["smoke_rhat_max"] < 1.2 and summary["smoke_rhat_above_1p1_count"] <= 5:
            result["verdict"] = "D94_LONGER_TRANSFORMED_DIME_PREFLIGHT_IMPROVES_AND_POSTERIOR_PROTOCOL_NOMINATED"
        elif summary["log_prob_all_finite"] and summary["accepted_moves"] > 0:
            result["verdict"] = "D94_LONGER_TRANSFORMED_DIME_GEOMETRY_STILL_BLOCKED_WITH_EVIDENCE"
        else:
            result["verdict"] = "D94_LONGER_TRANSFORMED_DIME_RUNTIME_BLOCKED_WITH_EXACT_REASON"

        NODE_CARD.write_text(
            "# D94 Node 001: Longer Mode-Centered Jacobian Transformed-DIME Preflight\n\n"
            "This node extends the best D93 branch with 128 walkers and 256 steps. "
            "It remains a bounded preflight and cannot certify posterior validity, author-native transform parity, or final BGS truth.\n",
            encoding="utf-8",
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d94", exc)
        result["verdict"] = "D94_LONGER_TRANSFORMED_DIME_RUNTIME_BLOCKED_WITH_EXACT_REASON"

    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
