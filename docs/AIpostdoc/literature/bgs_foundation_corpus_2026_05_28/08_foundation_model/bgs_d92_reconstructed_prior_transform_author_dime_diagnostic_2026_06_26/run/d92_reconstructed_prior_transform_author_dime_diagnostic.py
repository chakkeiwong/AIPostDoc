#!/usr/bin/env python3
"""D92 reconstructed prior-transform author-DIME diagnostic.

This runner is deliberately diagnostic. The local BGS pydsge build does not
expose native author-script ``bptrans``. D92 reconstructs the prior-coordinate
map from installed emcwrap primitives and tests whether transformed-coordinate
DIME mechanics are viable for the D75-D restricted pydsge surface.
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
import scipy.io as sio
from scipy.special import expit


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
OUTPUT = RUN / "output"
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D91 = FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26"
D91_RUNNER = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D91_YAML = D91 / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted_copy.yaml"
D91_DATA = D91 / "local_inputs/BGS_est_data_d91_copy.csv"
D91_MODE = D91 / "local_inputs/d91_d75d_mode.mat"
D91_RESULT = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_result.json"

LOCAL_YAML = LOCAL / "bgs_rnk_exo_l68a_d75d_restricted_copy.yaml"
LOCAL_DATA = LOCAL / "BGS_est_data_d92_copy.csv"
LOCAL_MODE = LOCAL / "d92_d75d_mode.mat"

RESULT_JSON = RUN / "d92_reconstructed_prior_transform_author_dime_diagnostic_result.json"
SOURCE_AUDIT = RUN / "d92_source_artifact_audit.tsv"
COMPAT_PATH = RUN / "d92_compatibility_shim_report.tsv"
TRANSFORM_STATUS_TSV = RUN / "d92_transform_status.tsv"
STARTS_TSV = RUN / "d92_transformed_start_diagnostics.tsv"
VARIANT_SUMMARY_TSV = RUN / "d92_variant_summary.tsv"
WATCHED_TSV = RUN / "d92_watched_parameter_summary.tsv"
SMOKE_RHAT_TSV = RUN / "d92_smoke_rhat.tsv"
NODE_CARD = NODE_CARDS / "d92_node_001_reconstructed_prior_transform_author_dime.md"

PY38 = Path("/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python")
EXPECTED_NDIM = 45
TARGET_STARTS = 32
TARGET_STEPS = 12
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
    result[f"{step}_traceback_tail"] = traceback.format_exc().splitlines()[-40:]


def load_d91_module():
    spec = importlib.util.spec_from_file_location("d91_runner", D91_RUNNER)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load D91 runner from {D91_RUNNER}")
    module = importlib.util.module_from_spec(spec)
    sys.modules["d91_runner"] = module
    spec.loader.exec_module(module)
    return module


def copy_inputs() -> dict[str, Any]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    rows = [
        {"role": "d91_yaml", "path": str(D91_YAML), "exists": D91_YAML.exists(), "sha256": sha256(D91_YAML) if D91_YAML.exists() else ""},
        {"role": "d91_data", "path": str(D91_DATA), "exists": D91_DATA.exists(), "sha256": sha256(D91_DATA) if D91_DATA.exists() else ""},
        {"role": "d91_mode", "path": str(D91_MODE), "exists": D91_MODE.exists(), "sha256": sha256(D91_MODE) if D91_MODE.exists() else ""},
        {"role": "d91_result", "path": str(D91_RESULT), "exists": D91_RESULT.exists(), "sha256": sha256(D91_RESULT) if D91_RESULT.exists() else ""},
    ]
    write_tsv(SOURCE_AUDIT, rows, ["role", "path", "exists", "sha256"])
    missing = [row for row in rows if not row["exists"]]
    if missing:
        return {"status": "MISSING", "missing": missing}
    shutil.copy2(D91_YAML, LOCAL_YAML)
    shutil.copy2(D91_DATA, LOCAL_DATA)
    shutil.copy2(D91_MODE, LOCAL_MODE)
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


def mode_vector(d91, mod, prior_names: list[str]) -> tuple[np.ndarray, list[str]]:
    vector, rows, complete, missing = d91.mode_projection(mod, prior_names)
    if not complete:
        raise RuntimeError(f"D91 mode projection incomplete under D92: {missing}")
    return vector, [row["pydsge_prior_name"] for row in rows]


def json_default(obj):
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.bool_):
        return bool(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    return str(obj)


def stable_log_sigmoid_jac(z: np.ndarray) -> np.ndarray:
    return -np.logaddexp(0, -z) - np.logaddexp(0, z)


def transform_log_jacobian(z: np.ndarray, prior_specs: dict[str, Any], prior_names: list[str]) -> float:
    total = 0.0
    z = np.asarray(z, dtype=float)
    for idx, name in enumerate(prior_names):
        spec = prior_specs[name]
        ptype = str(spec[0] if len(spec) == 3 else spec[-3])
        if ptype in {"gamma", "inv_gamma", "inv_gamma_dynare"}:
            total += float(z[idx])
        elif ptype == "beta":
            total += float(stable_log_sigmoid_jac(z[idx]))
        elif ptype in {"normal", "uniform"}:
            total += 0.0
        else:
            raise RuntimeError(f"unknown prior transform type for {name}: {ptype}")
    return total


def finite_raw_starts(mod, target_n: int) -> tuple[np.ndarray, list[dict[str, Any]], int]:
    finite: list[np.ndarray] = []
    rows: list[dict[str, Any]] = []
    attempted = 0
    while len(finite) < target_n and attempted < 256:
        draws = mod.get_par("prior", nsamples=min(64, target_n * 4), full=False, verbose=False)
        for draw in draws:
            attempted += 1
            try:
                lp = float(mod.lprob(draw, linear=True, verbose=False, lprob_seed="set"))
                ok = bool(math.isfinite(lp))
                status = "OK"
                error = ""
            except Exception as exc:  # noqa: BLE001
                lp = math.nan
                ok = False
                status = f"ERROR:{type(exc).__name__}"
                error = str(exc)
            rows.append({
                "attempt_index": attempted,
                "finite": ok,
                "raw_log_prob": lp,
                "status": status,
                "error": error,
                "raw_min": float(np.nanmin(draw)),
                "raw_max": float(np.nanmax(draw)),
            })
            if ok:
                finite.append(np.asarray(draw, dtype=float))
            if len(finite) >= target_n or attempted >= 256:
                break
    return np.asarray(finite, dtype=float), rows, attempted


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


def summarize_hdf(path: Path, bptrans, prior_names: list[str], variant: str) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]:
    with h5py.File(path, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"])
        log_prob = np.asarray(handle["mcmc/log_prob"])
        accepted = np.asarray(handle["mcmc/accepted"])
    raw_chain = bptrans(chain, True)
    flat_raw = raw_chain.reshape(-1, raw_chain.shape[-1])
    flat_z = chain.reshape(-1, chain.shape[-1])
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
    }
    watched_rows: list[dict[str, Any]] = []
    rhat_rows: list[dict[str, Any]] = []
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
    for idx, name in enumerate(prior_names):
        rhat_rows.append({"variant": variant, "parameter": name, "smoke_split_rhat": split_rhat(raw_chain[:, :, idx])})
    return summary, watched_rows, rhat_rows


def run_transformed_variant(
    mod,
    ew,
    bptrans,
    prior_specs: dict[str, Any],
    prior_names: list[str],
    z_starts: np.ndarray,
    variant: str,
    include_jacobian: bool,
) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]:
    import emcee

    def target(z):
        try:
            raw = bptrans(np.asarray(z, dtype=float), True)
            val = float(mod.lprob(raw, linear=True, verbose=False, lprob_seed="set"))
            if include_jacobian and math.isfinite(val):
                val += transform_log_jacobian(np.asarray(z, dtype=float), prior_specs, prior_names)
            return val
        except Exception:  # noqa: BLE001
            return -np.inf

    backend_path = OUTPUT / f"d92_{variant}_author_transform_dime.h5"
    OUTPUT.mkdir(parents=True, exist_ok=True)
    if backend_path.exists():
        backend_path.unlink()
    backend = emcee.backends.HDFBackend(str(backend_path))
    backend.reset(z_starts.shape[0], z_starts.shape[1])
    moves = ew.DIMEMove(aimh_prob=0.1, live_dangerously=True)
    sampler = emcee.EnsembleSampler(z_starts.shape[0], z_starts.shape[1], target, moves=moves, backend=backend)
    sampler.run_mcmc(z_starts, TARGET_STEPS, progress=True, skip_initial_state_check=True)
    return summarize_hdf(backend_path, bptrans, prior_names, variant)


def main() -> None:
    started = time.time()
    LOGS.mkdir(parents=True, exist_ok=True)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D92",
        "goal": "D92_RECONSTRUCTED_PRIOR_TRANSFORM_AUTHOR_DIME_DIAGNOSTIC",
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
            result["verdict"] = "D92_RECONSTRUCTED_PRIOR_TRANSFORM_DIME_BLOCKED_WITH_EXACT_REASON"
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return

        d91 = load_d91_module()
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
        vector, _ = mode_vector(d91, mod, prior_names)
        raw_mode_lp = float(mod.lprob(vector, linear=True, verbose=False, lprob_seed="set"))

        native_rows = [
            {"probe": "hasattr_bptrans_after_setup", "status": str(hasattr(mod, "bptrans")), "detail": "local pydsge object after D91-compatible setup"},
            {"probe": "source_witness_use_prior_transform", "status": "present_in_projectlib_script", "detail": rel(ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/projectlib_bgs_estimation_script_raw.py")},
            {"probe": "prior_D38_D44_D59_native_transform_evidence", "status": "unsupported_or_absent", "detail": "D38 rejects use_prior_transform in native author path; D44/D59 record no installed bptrans implementation"},
        ]
        write_tsv(TRANSFORM_STATUS_TSV, native_rows, ["probe", "status", "detail"])

        frozen, log_prior, bptrans, initv, bounds = get_emc_prior(mod.prior, verbose=False)
        z_mode = bptrans(vector, False)
        raw_roundtrip = bptrans(z_mode, True)
        roundtrip_max_abs = float(np.nanmax(np.abs(raw_roundtrip - vector)))
        z_mode_no_jac = float(mod.lprob(bptrans(z_mode, True), linear=True, verbose=False, lprob_seed="set"))
        z_mode_with_jac = z_mode_no_jac + transform_log_jacobian(z_mode, mod.prior, prior_names)

        raw_starts, start_rows, attempted = finite_raw_starts(mod, TARGET_STARTS)
        z_starts = bptrans(raw_starts, False)
        for idx, row in enumerate(start_rows[: len(z_starts)]):
            row["z_min"] = float(np.nanmin(z_starts[idx]))
            row["z_max"] = float(np.nanmax(z_starts[idx]))
            row["z_no_jac_log_prob"] = float(mod.lprob(bptrans(z_starts[idx], True), linear=True, verbose=False, lprob_seed="set"))
            row["z_with_jac_log_prob"] = row["z_no_jac_log_prob"] + transform_log_jacobian(z_starts[idx], mod.prior, prior_names)
        write_tsv(
            STARTS_TSV,
            start_rows,
            ["attempt_index", "finite", "raw_log_prob", "status", "error", "raw_min", "raw_max", "z_min", "z_max", "z_no_jac_log_prob", "z_with_jac_log_prob"],
        )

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
            "finite_raw_starts": int(len(raw_starts)),
            "finite_raw_start_attempts": attempted,
            "dimension_gate_pass": int(getattr(mod, "ndim")) == EXPECTED_NDIM and len(prior_names) == EXPECTED_NDIM,
            "roundtrip_gate_pass": roundtrip_max_abs < 1e-10,
        })

        if len(raw_starts) < TARGET_STARTS or not result["dimension_gate_pass"] or not result["roundtrip_gate_pass"]:
            result["verdict"] = "D92_RECONSTRUCTED_PRIOR_TRANSFORM_DIME_BLOCKED_WITH_EXACT_REASON"
            result["wall_seconds"] = round(time.time() - started, 6)
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return

        variant_rows: list[dict[str, Any]] = []
        watched_rows: list[dict[str, Any]] = []
        rhat_rows: list[dict[str, Any]] = []
        for variant, include_jacobian in [("no_jacobian", False), ("with_jacobian", True)]:
            summary, watched, rhats = run_transformed_variant(
                mod, ew, bptrans, mod.prior, prior_names, z_starts, variant, include_jacobian
            )
            variant_rows.append(summary)
            watched_rows.extend(watched)
            rhat_rows.extend(rhats)

        write_tsv(
            VARIANT_SUMMARY_TSV,
            variant_rows,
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
            ],
        )
        write_tsv(WATCHED_TSV, watched_rows, ["variant", "parameter", "raw_mean", "raw_sd", "raw_min", "raw_max", "smoke_split_rhat"])
        write_tsv(SMOKE_RHAT_TSV, rhat_rows, ["variant", "parameter", "smoke_split_rhat"])

        result["variant_summaries"] = variant_rows
        result["all_hdf_finite"] = all(row["log_prob_all_finite"] for row in variant_rows)
        result["verdict"] = (
            "D92_RECONSTRUCTED_PRIOR_TRANSFORM_DIME_DIAGNOSTIC_READY_WITH_LIMITS"
            if result["all_hdf_finite"]
            else "D92_RECONSTRUCTED_PRIOR_TRANSFORM_DIME_BLOCKED_WITH_EXACT_REASON"
        )

        NODE_CARD.write_text(
            "# D92 Node 001: Reconstructed Prior-Transform Author-DIME Diagnostic\n\n"
            "This node tests a package-local reconstructed prior-coordinate DIME diagnostic for the D75-D restricted surface. "
            "It is not native author `bptrans` replication and does not claim posterior convergence or validity.\n",
            encoding="utf-8",
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d92", exc)
        result["verdict"] = "D92_RECONSTRUCTED_PRIOR_TRANSFORM_DIME_BLOCKED_WITH_EXACT_REASON"

    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
