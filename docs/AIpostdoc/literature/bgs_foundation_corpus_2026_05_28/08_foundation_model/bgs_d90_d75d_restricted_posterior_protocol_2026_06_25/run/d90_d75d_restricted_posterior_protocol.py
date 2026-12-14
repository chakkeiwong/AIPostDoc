#!/usr/bin/env python3
"""D90 D75-D restricted posterior-protocol diagnostics.

This runner creates package-local D90 copies of the D75-D candidate and runs
bounded Dynare posterior diagnostics. It never edits source YAML, source data,
source model files, installed Dynare, or predecessor phase artifacts.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
import re
import shutil
import signal
import subprocess
import time
from pathlib import Path
from typing import Any

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D75 = FOUNDATION / "bgs_d75_remaining_blocker_resolution_2026_06_23"
D76 = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23"
D77 = FOUNDATION / "bgs_d77_leading_d75d_candidate_consolidation_and_posterior_preflight_2026_06_23"
D80 = FOUNDATION / "bgs_d80_option_c_rank_aware_lamb_cbl_and_option_b_posterior_protocol_2026_06_23"
D89 = FOUNDATION / "bgs_d89_posterior_geometry_source_model_identification_repair_gate_2026_06_25"

SOURCE_MOD = D75 / "local_inputs/d75d_joint.mod"
SOURCE_MODE = D75 / "local_inputs/d75d_joint/Output/d75d_joint_mode.mat"
SOURCE_MODE_COPY = D75 / "local_inputs/d75d_joint_mode.mat"
SOURCE_DATA = D75 / "local_inputs/BGS_est_data_d75d_joint.csv"
SOURCE_YAML = D76 / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml"
D76_RESULT = D76 / "run/d76_d75d_mapping_objective_accounting_result.json"
D77_CHAIN = D77 / "local_inputs/d77_d75d_mh200/metropolis/d77_d75d_mh200_mh1_blck1.mat"
D80_PROTOCOL = D80 / "option_b_posterior_protocol_d80.md"
D89_CLOSE = D89 / "d89_phase_close_record.md"

RESULT_JSON = RUN / "d90_d75d_restricted_posterior_protocol_result.json"
SOURCE_AUDIT_TSV = RUN / "d90_source_artifact_audit.tsv"
STAGE_TSV = RUN / "d90_stage_diagnostics.tsv"
OFFENDERS_TSV = RUN / "d90_top_rhat_offenders.tsv"
NODE_CARD = NODE_CARDS / "d90_node_001_d75d_restricted_posterior_protocol.md"

KEY_PARAMETERS = {"phi_y", "LEV", "pac", "theta", "rho_cbl", "e_cbl", "e_lk", "phiss"}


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
    raise TypeError(f"Object of type {obj.__class__.__name__} is not JSON serializable")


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


def run_logged_process_group(cmd: list[str], label: str, timeout_seconds: int, cwd: Path) -> dict[str, Any]:
    LOGS.mkdir(parents=True, exist_ok=True)
    start = time.time()
    proc = subprocess.Popen(
        cmd,
        cwd=cwd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        start_new_session=True,
    )
    timed_out = False
    killed_group = False
    try:
        stdout, stderr = proc.communicate(timeout=timeout_seconds)
    except subprocess.TimeoutExpired:
        timed_out = True
        try:
            os.killpg(proc.pid, signal.SIGTERM)
            killed_group = True
        except ProcessLookupError:
            killed_group = False
        try:
            stdout, stderr = proc.communicate(timeout=20)
        except subprocess.TimeoutExpired:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
                killed_group = True
            except ProcessLookupError:
                pass
            stdout, stderr = proc.communicate()
    rc = proc.returncode
    if timed_out and (rc is None or rc == 0):
        rc = 124
    stdout_path = LOGS / f"{label}_stdout.log"
    stderr_path = LOGS / f"{label}_stderr.log"
    stdout_path.write_text(stdout or "", encoding="utf-8")
    stderr_path.write_text((stderr or "") + ("\nD90_PROCESS_GROUP_TIMEOUT\n" if timed_out else ""), encoding="utf-8")
    return {
        "returncode": rc,
        "seconds": round(time.time() - start, 3),
        "timed_out": timed_out,
        "killed_process_group": killed_group,
        "stdout_log": rel(stdout_path),
        "stderr_log": rel(stderr_path),
    }


def fresh(path: Path, run_start: float) -> bool:
    return path.exists() and path.stat().st_mtime >= run_start - 1.0


def load_mat(path: Path) -> dict[str, Any]:
    return {k: v for k, v in sio.loadmat(path).items() if not k.startswith("__")}


def finite_count(array: np.ndarray) -> str:
    return f"{int(np.isfinite(array).sum())}/{int(array.size)}"


def finite_ratio_ok(value: str) -> bool:
    if "/" not in value:
        return False
    left, right = value.split("/", 1)
    return left == right and left != "0"


def scalar_float(value: Any) -> float:
    arr = np.asarray(value)
    if arr.size == 0:
        return math.nan
    return float(arr.squeeze())


def mat_names(values: np.ndarray) -> list[str]:
    arr = np.asarray(values)
    iterable = arr.ravel(order="F")
    out: list[str] = []
    for item in iterable:
        if isinstance(item, np.ndarray):
            flat = item.reshape(-1)
            out.append(str(flat[0]).strip() if flat.size else "")
        else:
            out.append(str(item).strip())
    return out


def mode_info(path: Path) -> dict[str, Any]:
    data = load_mat(path)
    xparam = np.asarray(data["xparam1"], dtype=float).reshape(-1)
    hh = np.asarray(data["hh"], dtype=float)
    eigvals = np.linalg.eigvalsh(0.5 * (hh + hh.T)) if hh.ndim == 2 and hh.shape[0] == hh.shape[1] else np.array([])
    try:
        np.linalg.cholesky(hh)
        chol = "pass"
    except Exception:
        chol = "fail"
    return {
        "path": rel(path),
        "parameter_count": int(xparam.size),
        "xparam_finite": finite_count(xparam),
        "hh_shape": "x".join(str(d) for d in hh.shape),
        "hh_finite": finite_count(hh),
        "hh_cholesky": chol,
        "hh_min_eig": float(np.min(eigvals)) if eigvals.size else math.nan,
        "hh_max_eig": float(np.max(eigvals)) if eigvals.size else math.nan,
        "hh_condition": float(np.max(eigvals) / np.min(eigvals[eigvals > 0])) if eigvals.size and np.any(eigvals > 0) else math.inf,
        "fval": float(np.asarray(data["fval"]).reshape(-1)[0]),
        "names": mat_names(data["parameter_names"]),
    }


def source_artifact_audit() -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    paths = [
        ("d75d_joint_mod", SOURCE_MOD),
        ("d75d_mode", SOURCE_MODE),
        ("d75d_mode_copy", SOURCE_MODE_COPY),
        ("d75d_data", SOURCE_DATA),
        ("d76_restricted_yaml", SOURCE_YAML),
        ("d76_objective_result", D76_RESULT),
        ("d77_mh200_chain", D77_CHAIN),
        ("d80_option_b_protocol", D80_PROTOCOL),
        ("d89_close_record", D89_CLOSE),
    ]
    rows = [
        {
            "role": role,
            "path": rel(path),
            "exists": path.exists(),
            "sha256": sha256(path) if path.exists() and path.is_file() else "",
        }
        for role, path in paths
    ]
    missing = [row for row in rows if not row["exists"]]
    write_tsv(SOURCE_AUDIT_TSV, rows, ["role", "path", "exists", "sha256"])
    return rows, missing


def d76_objective_gate() -> dict[str, Any]:
    if not D76_RESULT.exists():
        return {"status": "missing_d76_result", "gate_pass": False}
    data = json.loads(D76_RESULT.read_text(encoding="utf-8"))
    obj = data.get("objective_accounting", {})
    classification = obj.get("classification", "")
    gap = float(obj.get("pydsge_lprob_minus_dynare_objective", math.nan))
    like_gap = float(obj.get("pydsge_llike_minus_dynare_implied_llike", math.nan))
    gate = bool(
        classification == "D75D_OBJECTIVE_ACCOUNTING_NEAR_D73_D74_BRIDGE"
        and np.isfinite(gap)
        and abs(gap - 2.0115173295066597) < 1e-6
        and np.isfinite(like_gap)
        and abs(like_gap - 0.24187429993378373) < 1e-6
    )
    return {
        "status": classification or "missing_classification",
        "gate_pass": gate,
        "pydsge_minus_dynare_objective": gap,
        "likelihood_residual": like_gap,
        "restricted_prior_count": data.get("mapping_gate", {}).get("restricted_prior_count"),
        "removed_names": data.get("mapping_gate", {}).get("removed_names"),
    }


def patch_estimation(source: str, *, stem: str, mh_replic: int, mh_nblocks: int, mh_drop: float, mh_jscale: float, lik_init: int) -> str:
    match = re.search(r"estimation\s*\((.*?)\)\s*(?:[A-Za-z_][A-Za-z0-9_ ]*)?;", source, flags=re.S)
    if not match:
        raise RuntimeError("estimation command not found")
    replacement = (
        f"estimation(mode_file='{stem}_mode', datafile='BGS_est_data_{stem}.csv', "
        f"first_obs=1, nobs=187, mode_compute=0, mh_replic={mh_replic}, "
        f"mh_nblocks={mh_nblocks}, mh_drop={mh_drop:.16g}, mh_jscale={mh_jscale:.16g}, "
        f"cova_compute=1, lik_init={lik_init}, prefilter=0, sub_draws=0, "
        "posterior_sampling_method='random_walk_metropolis_hastings', "
        "nodisplay, nograph, nodiagnostic);"
    )
    return source[: match.start()] + replacement + source[match.end() :]


def build_mod(*, stage: str, run_tag: str, mh_replic: int, mh_nblocks: int, mh_drop: float, mh_jscale: float, lik_init: int) -> tuple[str, Path]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    stem = f"d90{run_tag}_{stage}_d75d_j{str(mh_jscale).replace('.', 'p')}"
    stem = re.sub(r"[^A-Za-z0-9_]", "_", stem)
    shutil.copy2(SOURCE_MODE, LOCAL / f"{stem}_mode.mat")
    shutil.copy2(SOURCE_DATA, LOCAL / f"BGS_est_data_{stem}.csv")
    source = SOURCE_MOD.read_text(encoding="utf-8")
    patched = patch_estimation(
        source,
        stem=stem,
        mh_replic=mh_replic,
        mh_nblocks=mh_nblocks,
        mh_drop=mh_drop,
        mh_jscale=mh_jscale,
        lik_init=lik_init,
    )
    header = (
        "// D90 package-local D75-D restricted posterior protocol diagnostic.\n"
        f"// stage = {stage}; stem = {stem}\n"
        "// candidate = D75-D restricted; active key dimensions phi_y, LEV, pac, theta.\n"
        "// fixed/profiled nonclaim boundary: lamb_cbl = 0.149 is not estimated.\n"
        f"// mh_replic = {mh_replic}; mh_nblocks = {mh_nblocks}; mh_drop = {mh_drop:.16g}; mh_jscale = {mh_jscale:.16g}; lik_init = {lik_init}.\n"
        "// No source YAML/data/model edits. No shock/counterfactual/final BGS truth claim.\n"
    )
    path = LOCAL / f"{stem}.mod"
    path.write_text(header + patched, encoding="utf-8")
    return stem, path


def patch_driver(stem: str) -> Path:
    driver_path = LOCAL / f"+{stem}" / "driver.m"
    text = driver_path.read_text(encoding="utf-8")
    marker = "options_.order = 1;\n"
    patch = (
        marker
        + "options_.lyapunov_fp = false;\n"
        + "options_.lyapunov_db = true;\n"
        + "options_.lyapunov_srs = false;\n"
    )
    if marker not in text:
        raise RuntimeError(f"driver patch marker not found in {driver_path}")
    text = text.replace(marker, patch, 1)
    driver_path.write_text(text, encoding="utf-8")
    return driver_path


def run_dynare(stem: str, seed: int, timeout_seconds: int) -> dict[str, Any]:
    parser = run_logged_process_group(
        ["/usr/bin/dynare-preprocessor", f"{stem}.mod", "notime"],
        f"{stem}_preprocessor",
        180,
        LOCAL,
    )
    driver_path = ""
    dynare: dict[str, Any] = {"returncode": "SKIPPED_PREPROCESSOR_FAILED", "seconds": "SKIPPED"}
    if parser["returncode"] == 0:
        driver_path = rel(patch_driver(stem))
        code = (
            f"setenv('XDG_RUNTIME_DIR','/tmp/d90-{stem}-runtime'); "
            "addpath('/usr/lib/dynare/matlab'); "
            "dynare_config(); "
            "save_default_options('-mat'); "
            f"rand('seed',{seed}); randn('seed',{seed}); "
            f"{stem}.driver"
        )
        dynare = run_logged_process_group(
            ["/usr/bin/octave", "--no-gui", "--quiet", "--eval", code],
            f"{stem}_dynare",
            timeout_seconds,
            LOCAL,
        )
    return {
        "preprocessor_returncode": parser["returncode"],
        "preprocessor_seconds": parser["seconds"],
        "preprocessor_timed_out": parser["timed_out"],
        "preprocessor_stdout_log": parser["stdout_log"],
        "preprocessor_stderr_log": parser["stderr_log"],
        "dynare_returncode": dynare["returncode"],
        "dynare_seconds": dynare["seconds"],
        "dynare_timed_out": dynare.get("timed_out", False),
        "dynare_killed_process_group": dynare.get("killed_process_group", False),
        "dynare_stdout_log": dynare.get("stdout_log", ""),
        "dynare_stderr_log": dynare.get("stderr_log", ""),
        "driver_path": driver_path,
        "runtime_backend": "direct_generated_driver_lyapunov_db",
        "backend_flags": "lyapunov_fp=false; lyapunov_db=true; lyapunov_srs=false",
    }


def chain_paths(stem: str) -> list[Path]:
    return sorted((LOCAL / stem / "metropolis").glob(f"{stem}_mh*_blck*.mat"))


def output_results_path(stem: str) -> Path:
    return LOCAL / stem / "Output" / f"{stem}_results.mat"


def mh_mode_path(stem: str) -> Path:
    return LOCAL / stem / "Output" / f"{stem}_mh_mode.mat"


def mh_history_path(stem: str) -> Path:
    return LOCAL / stem / "metropolis" / f"{stem}_mh_history_0.mat"


def split_arrays(chains: list[np.ndarray], drop_fraction: float) -> np.ndarray | None:
    splits: list[np.ndarray] = []
    for chain in chains:
        start = int(math.floor(chain.shape[0] * drop_fraction))
        kept = chain[start:, :]
        if kept.shape[0] < 4:
            continue
        half = kept.shape[0] // 2
        splits.append(kept[:half, :])
        splits.append(kept[-half:, :])
    if len(splits) < 4:
        return None
    n = min(split.shape[0] for split in splits)
    if n < 2:
        return None
    return np.stack([split[:n, :] for split in splits], axis=0)


def split_rhat_from_splits(splits: np.ndarray) -> np.ndarray:
    _, n, _ = splits.shape
    means = splits.mean(axis=1)
    within = splits.var(axis=1, ddof=1).mean(axis=0)
    between = n * means.var(axis=0, ddof=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        var_hat = ((n - 1) / n) * within + between / n
        return np.sqrt(var_hat / within)


def autocorr_ess_one(series: np.ndarray, max_lag: int) -> float:
    x = np.asarray(series, dtype=float)
    x = x[np.isfinite(x)]
    n = x.size
    if n < 4:
        return math.nan
    x = x - np.mean(x)
    var = float(np.dot(x, x) / n)
    if not np.isfinite(var) or var <= 0:
        return math.nan
    total = 0.0
    for lag in range(1, min(max_lag, n - 1) + 1):
        ac = float(np.dot(x[:-lag], x[lag:]) / ((n - lag) * var))
        if not np.isfinite(ac) or ac <= 0:
            break
        total += ac
    tau = 1.0 + 2.0 * total
    return float(n / tau) if tau > 0 else math.nan


def simple_ess(chains: list[np.ndarray], drop_fraction: float, names: list[str]) -> dict[str, Any]:
    kept = []
    for chain in chains:
        start = int(math.floor(chain.shape[0] * drop_fraction))
        if chain.shape[0] - start >= 4:
            kept.append(chain[start:, :])
    if not kept:
        return {"ess_status": "insufficient_chains"}
    max_lag = min(200, min(arr.shape[0] for arr in kept) // 2)
    ess_values: list[float] = []
    for j in range(kept[0].shape[1]):
        per_chain = [autocorr_ess_one(arr[:, j], max_lag) for arr in kept]
        finite = [x for x in per_chain if np.isfinite(x)]
        ess_values.append(float(np.sum(finite)) if finite else math.nan)
    ess = np.asarray(ess_values, dtype=float)
    finite = np.isfinite(ess)
    low_idx = np.argsort(np.where(finite, ess, math.inf))[:8]
    return {
        "ess_status": "computed",
        "ess_max_lag": max_lag,
        "ess_finite": f"{int(finite.sum())}/{int(ess.size)}",
        "ess_min": float(np.nanmin(ess)) if np.any(finite) else math.nan,
        "ess_median": float(np.nanmedian(ess)) if np.any(finite) else math.nan,
        "ess_top_low": "; ".join(f"{names[idx]}={ess[idx]:.1f}" for idx in low_idx if idx < len(names) and np.isfinite(ess[idx])),
    }


def inspect_stage(
    *,
    stem: str,
    stage: str,
    run_start: float,
    expected_chains: int,
    expected_draws: int,
    expected_dim: int,
    diagnostic_drop: float,
    names: list[str],
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    chains = chain_paths(stem)
    fresh_chains = [path for path in chains if fresh(path, run_start)]
    row: dict[str, Any] = {
        "stage": stage,
        "stem": stem,
        "chain_file_count": len(chains),
        "fresh_chain_file_count": len(fresh_chains),
        "chain_files": ",".join(rel(path) for path in chains),
        "history_file": rel(mh_history_path(stem)),
        "history_fresh": fresh(mh_history_path(stem), run_start),
        "results_mat": rel(output_results_path(stem)),
        "results_fresh": fresh(output_results_path(stem), run_start),
        "mh_mode_file": rel(mh_mode_path(stem)),
        "mh_mode_fresh": fresh(mh_mode_path(stem), run_start),
        "expected_chains": expected_chains,
        "generated_draws_per_chain": expected_draws,
        "expected_dim": expected_dim,
    }
    chain_arrays: list[np.ndarray] = []
    logpo_arrays: list[np.ndarray] = []
    x_finite: list[str] = []
    log_finite: list[str] = []
    shape_ok = True
    acceptances: list[float] = []
    unique_rates: list[float] = []
    log_values: list[float] = []
    for path in fresh_chains:
        data = load_mat(path)
        x2 = np.asarray(data.get("x2", np.array([])), dtype=float)
        logpo2 = np.asarray(data.get("logpo2", np.array([])), dtype=float).reshape(-1)
        if x2.ndim == 2:
            chain_arrays.append(x2)
            if x2.shape != (expected_draws, expected_dim):
                shape_ok = False
            unique = int(np.unique(x2, axis=0).shape[0]) if x2.size else 0
            if x2.shape[0] > 0:
                unique_rates.append(unique / float(x2.shape[0]))
        else:
            shape_ok = False
        if logpo2.size:
            logpo_arrays.append(logpo2)
            if logpo2.shape[0] != expected_draws:
                shape_ok = False
            finite_log = logpo2[np.isfinite(logpo2)]
            log_values.extend(float(x) for x in finite_log)
        else:
            shape_ok = False
        x_finite.append(f"{path.name}:{finite_count(x2)}:{'x'.join(str(d) for d in x2.shape)}")
        log_finite.append(f"{path.name}:{finite_count(logpo2)}:{logpo2.shape[0]}x1")
        if "accepted_draws_this_chain" in data and x2.ndim == 2 and x2.shape[0] > 0:
            accepted = scalar_float(data["accepted_draws_this_chain"])
            if np.isfinite(accepted):
                acceptances.append(accepted / float(x2.shape[0]))
    row["x2_finite_all"] = ";".join(x_finite)
    row["logpo2_finite_all"] = ";".join(log_finite)
    row["shape_gate_pass"] = bool(shape_ok and len(fresh_chains) >= expected_chains)
    row["all_x2_finite"] = bool(chain_arrays) and all(np.isfinite(arr).all() for arr in chain_arrays)
    row["all_logpo2_finite"] = bool(logpo_arrays) and all(np.isfinite(arr).all() for arr in logpo_arrays)
    row["acceptance_min"] = float(min(acceptances)) if acceptances else math.nan
    row["acceptance_max"] = float(max(acceptances)) if acceptances else math.nan
    row["unique_rate_min"] = float(min(unique_rates)) if unique_rates else math.nan
    row["unique_rate_max"] = float(max(unique_rates)) if unique_rates else math.nan
    row["logpo2_min"] = float(min(log_values)) if log_values else math.nan
    row["logpo2_max"] = float(max(log_values)) if log_values else math.nan
    row["logpo2_median"] = float(np.median(log_values)) if log_values else math.nan
    row["finite_chain_gate_pass"] = bool(
        row["fresh_chain_file_count"] >= expected_chains
        and row["results_fresh"]
        and row["mh_mode_fresh"]
        and row["shape_gate_pass"]
        and row["all_x2_finite"]
        and row["all_logpo2_finite"]
    )
    acceptance_values = acceptances or unique_rates
    if acceptance_values:
        row["acceptance_proxy_min"] = float(min(acceptance_values))
        row["acceptance_proxy_max"] = float(max(acceptance_values))
        row["acceptance_nondegenerate_gate_pass"] = bool(min(acceptance_values) >= 0.01 and max(acceptance_values) <= 0.95)
        row["acceptance_target_gate_pass"] = bool(min(acceptance_values) >= 0.15 and max(acceptance_values) <= 0.60)
    else:
        row["acceptance_proxy_min"] = math.nan
        row["acceptance_proxy_max"] = math.nan
        row["acceptance_nondegenerate_gate_pass"] = False
        row["acceptance_target_gate_pass"] = False

    offenders: list[dict[str, Any]] = []
    if len(chain_arrays) >= 2 and row["all_x2_finite"]:
        splits = split_arrays(chain_arrays, diagnostic_drop)
        if splits is not None:
            rhat = split_rhat_from_splits(splits)
            finite = np.isfinite(rhat)
            row["rhat_status"] = "computed"
            row["rhat_drop_fraction"] = diagnostic_drop
            row["rhat_draws_per_split"] = int(splits.shape[1])
            row["rhat_finite"] = f"{int(finite.sum())}/{int(rhat.size)}"
            row["rhat_max"] = float(np.nanmax(rhat)) if np.any(finite) else math.inf
            row["rhat_gt_1_1_count"] = int(np.sum(rhat > 1.1))
            row["rhat_gt_1_2_count"] = int(np.sum(rhat > 1.2))
            for idx in np.argsort(-np.nan_to_num(rhat, nan=-math.inf))[:12]:
                if idx < len(names):
                    offenders.append(
                        {
                            "stage": stage,
                            "stem": stem,
                            "rank": len(offenders) + 1,
                            "parameter": names[idx],
                            "rhat": float(rhat[idx]),
                            "is_key_parameter": names[idx] in KEY_PARAMETERS,
                        }
                    )
            row["top_rhat_offenders"] = "; ".join(f"{item['parameter']}={item['rhat']:.3f}" for item in offenders[:8])
        else:
            row["rhat_status"] = "insufficient_splits"
    else:
        row["rhat_status"] = "insufficient_chains"

    row.update(simple_ess(chain_arrays, diagnostic_drop, names) if chain_arrays else {"ess_status": "insufficient_chains"})
    row["b1_gate_pass"] = bool(
        stage.startswith("b1")
        and row["finite_chain_gate_pass"]
        and row["acceptance_nondegenerate_gate_pass"]
        and row.get("rhat_status") == "computed"
    )
    row["posterior_diagnostic_readiness_pass"] = bool(
        stage.startswith("b2")
        and row["finite_chain_gate_pass"]
        and row["acceptance_target_gate_pass"]
        and row.get("rhat_status") == "computed"
        and float(row.get("rhat_max", math.inf)) <= 1.1
        and int(row.get("rhat_gt_1_1_count", 999)) == 0
        and float(row.get("ess_min", 0.0) or 0.0) >= 400.0
    )
    return row, offenders


def run_stage(
    *,
    stage: str,
    run_tag: str,
    seed: int,
    mh_replic: int,
    retained_draws: int,
    mh_nblocks: int,
    mh_drop: float,
    diagnostic_drop: float,
    mh_jscale: float,
    lik_init: int,
    timeout_seconds: int,
    names: list[str],
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    stem, mod_path = build_mod(
        stage=stage,
        run_tag=run_tag,
        mh_replic=mh_replic,
        mh_nblocks=mh_nblocks,
        mh_drop=mh_drop,
        mh_jscale=mh_jscale,
        lik_init=lik_init,
    )
    run_start = time.time()
    runtime = run_dynare(stem, seed, timeout_seconds)
    row, offenders = inspect_stage(
        stem=stem,
        stage=stage,
        run_start=run_start,
        expected_chains=mh_nblocks,
        expected_draws=mh_replic,
        expected_dim=len(names),
        diagnostic_drop=diagnostic_drop,
        names=names,
    )
    row.update(
        {
            "mod_path": rel(mod_path),
            "seed": seed,
            "mh_replic": mh_replic,
            "retained_draws_after_runner_burnin": retained_draws,
            "mh_nblocks": mh_nblocks,
            "mh_drop": mh_drop,
            "diagnostic_drop": diagnostic_drop,
            "mh_jscale": mh_jscale,
            "lik_init": lik_init,
            **runtime,
        }
    )
    return row, offenders


def choose_grid_candidate(rows: list[dict[str, Any]]) -> dict[str, Any] | None:
    finite = [
        row
        for row in rows
        if row.get("finite_chain_gate_pass")
        and row.get("acceptance_nondegenerate_gate_pass")
        and np.isfinite(float(row.get("acceptance_proxy_min", math.nan)))
        and np.isfinite(float(row.get("acceptance_proxy_max", math.nan)))
    ]
    if not finite:
        return None
    return min(
        finite,
        key=lambda row: abs(((float(row["acceptance_proxy_min"]) + float(row["acceptance_proxy_max"])) / 2.0) - 0.30),
    )


def append_existing_results(new_rows: list[dict[str, Any]], new_offenders: list[dict[str, Any]]) -> None:
    fields = [
        "stage",
        "stem",
        "mod_path",
        "seed",
        "mh_replic",
        "mh_nblocks",
        "mh_drop",
        "diagnostic_drop",
        "mh_jscale",
        "lik_init",
        "preprocessor_returncode",
        "dynare_returncode",
        "dynare_seconds",
        "dynare_timed_out",
        "fresh_chain_file_count",
        "expected_chains",
        "generated_draws_per_chain",
        "retained_draws_after_runner_burnin",
        "expected_dim",
        "shape_gate_pass",
        "finite_chain_gate_pass",
        "x2_finite_all",
        "logpo2_finite_all",
        "acceptance_min",
        "acceptance_max",
        "unique_rate_min",
        "unique_rate_max",
        "acceptance_proxy_min",
        "acceptance_proxy_max",
        "acceptance_nondegenerate_gate_pass",
        "acceptance_target_gate_pass",
        "logpo2_min",
        "logpo2_median",
        "logpo2_max",
        "rhat_status",
        "rhat_draws_per_split",
        "rhat_finite",
        "rhat_max",
        "rhat_gt_1_1_count",
        "rhat_gt_1_2_count",
        "top_rhat_offenders",
        "ess_status",
        "ess_min",
        "ess_median",
        "ess_top_low",
        "b1_gate_pass",
        "posterior_diagnostic_readiness_pass",
        "results_fresh",
        "mh_mode_fresh",
        "history_fresh",
        "dynare_stdout_log",
        "dynare_stderr_log",
    ]
    write_tsv(STAGE_TSV, new_rows, fields)
    write_tsv(OFFENDERS_TSV, new_offenders, ["stage", "stem", "rank", "parameter", "rhat", "is_key_parameter"])


def write_node_card(verdict: str, rows: list[dict[str, Any]], objective_gate: dict[str, Any]) -> None:
    NODE_CARDS.mkdir(parents=True, exist_ok=True)
    best = rows[-1] if rows else {}
    text = f"""# D90 Node 001: D75-D Restricted Posterior Protocol

## Verdict

```text
{verdict}
```

## Scope

This node tests the D80 Option B restricted posterior protocol for D75-D after
D89 returned from H2/H3 sampler branching. It is restricted to the 45-row
D75-D candidate with fixed/profiled `lamb_cbl=0.149`.

## Main Evidence

| item | value |
| --- | --- |
| D76 objective gate | {objective_gate.get('status')} / pass={objective_gate.get('gate_pass')} |
| latest stage | {best.get('stage', 'N/A')} |
| latest stem | {best.get('stem', 'N/A')} |
| finite chain gate | {best.get('finite_chain_gate_pass', 'N/A')} |
| acceptance proxy range | {best.get('acceptance_proxy_min', 'N/A')} to {best.get('acceptance_proxy_max', 'N/A')} |
| max split R-hat | {best.get('rhat_max', 'N/A')} |
| R-hat > 1.1 count | {best.get('rhat_gt_1_1_count', 'N/A')} |
| ESS min | {best.get('ess_min', 'N/A')} |

## Nonclaims

No active `lamb_cbl` posterior, no full 54-row BGS model, no H2/H3 model
selection, no pydsge-Dynare equivalence, no shock extraction, no
counterfactual readiness, no QE/CBL headline replication, and no final unique
BGS truth claim.
"""
    NODE_CARD.write_text(text, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["b1", "grid", "auto", "b2"], default="auto")
    parser.add_argument("--run-tag", default=time.strftime("%H%M%S"))
    parser.add_argument("--b1-timeout", type=int, default=2400)
    parser.add_argument("--grid-timeout", type=int, default=1800)
    parser.add_argument("--b2-timeout", type=int, default=10800)
    parser.add_argument("--b2-jscale", type=float, default=0.05)
    parser.add_argument("--run-b2", action="store_true", help="Allow auto mode to run B2 after B1/grid gates.")
    args = parser.parse_args()

    started = time.time()
    LOCAL.mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)

    source_rows, missing = source_artifact_audit()
    result: dict[str, Any] = {
        "phase": "D90",
        "goal": "D75-D restricted posterior protocol or source-backed CBL repair decision",
        "git_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "started_epoch": started,
        "run_tag": args.run_tag,
        "mode": args.mode,
        "source_artifact_audit": rel(SOURCE_AUDIT_TSV),
        "source_missing": missing,
        "non_claims": [
            "no_source_edit",
            "no_active_lamb_cbl_estimation",
            "no_full_54_parameter_model",
            "no_posterior_validity_unless_b2_gate_passes",
            "no_pydsge_dynare_equivalence",
            "no_h2_h3_model_choice",
            "no_shock_extraction",
            "no_counterfactual",
            "no_qe_cbl_headline",
            "no_final_bgs_truth",
        ],
    }
    if missing:
        result["verdict"] = "D90_BLOCKED_SOURCE_ARTIFACT_MISSING"
        RESULT_JSON.write_text(json.dumps(result, indent=2, default=json_default, sort_keys=True) + "\n", encoding="utf-8")
        return

    source_mode = mode_info(SOURCE_MODE)
    names = source_mode["names"]
    result["source_mode_info"] = {k: v for k, v in source_mode.items() if k != "names"}
    result["source_mode_names"] = names
    result["d76_objective_gate"] = d76_objective_gate()
    if not result["d76_objective_gate"].get("gate_pass"):
        result["verdict"] = "D90_BLOCKED_D76_OBJECTIVE_GATE_DRIFT_OR_MISSING"
        RESULT_JSON.write_text(json.dumps(result, indent=2, default=json_default, sort_keys=True) + "\n", encoding="utf-8")
        return

    rows: list[dict[str, Any]] = []
    offenders: list[dict[str, Any]] = []

    if args.mode in {"b1", "auto"}:
        row, off = run_stage(
            stage="b1",
            run_tag=args.run_tag,
            seed=900101,
            mh_replic=2500,
            retained_draws=2000,
            mh_nblocks=2,
            mh_drop=0.0,
            diagnostic_drop=0.2,
            mh_jscale=0.05,
            lik_init=1,
            timeout_seconds=args.b1_timeout,
            names=names,
        )
        rows.append(row)
        offenders.extend(off)

    if args.mode == "grid" or (
        args.mode == "auto"
        and rows
        and rows[-1].get("finite_chain_gate_pass")
        and not rows[-1].get("acceptance_target_gate_pass")
    ):
        for idx, scale in enumerate([0.10, 0.15, 0.20], start=1):
            row, off = run_stage(
                stage=f"b1grid{idx}",
                run_tag=args.run_tag,
                seed=900200 + idx,
                mh_replic=1250,
                retained_draws=1000,
                mh_nblocks=2,
                mh_drop=0.0,
                diagnostic_drop=0.2,
                mh_jscale=scale,
                lik_init=1,
                timeout_seconds=args.grid_timeout,
                names=names,
            )
            rows.append(row)
            offenders.extend(off)

    b2_scale: float | None = None
    if args.mode == "b2":
        b2_scale = args.b2_jscale
    elif args.mode == "auto" and args.run_b2 and rows:
        candidate = choose_grid_candidate(rows)
        if candidate is not None:
            b2_scale = float(candidate["mh_jscale"])
    if b2_scale is not None:
        row, off = run_stage(
            stage="b2",
            run_tag=args.run_tag,
            seed=900401,
            mh_replic=28572,
            retained_draws=20000,
            mh_nblocks=4,
            mh_drop=0.0,
            diagnostic_drop=0.3,
            mh_jscale=b2_scale,
            lik_init=1,
            timeout_seconds=args.b2_timeout,
            names=names,
        )
        rows.append(row)
        offenders.extend(off)

    append_existing_results(rows, offenders)

    any_b2_pass = any(row.get("posterior_diagnostic_readiness_pass") for row in rows)
    any_b1_pass = any(row.get("b1_gate_pass") for row in rows)
    any_finite = any(row.get("finite_chain_gate_pass") for row in rows)
    if any_b2_pass:
        verdict = "D90_RESTRICTED_D75D_POSTERIOR_DIAGNOSTIC_READY_WITH_NONCLAIMS"
    elif any(row.get("stage") == "b2" and row.get("finite_chain_gate_pass") for row in rows):
        verdict = "D90_B2_FINITE_TARGET_ACCEPTANCE_BUT_POSTERIOR_DIAGNOSTIC_GATE_BLOCKED"
    elif any_b1_pass:
        verdict = "D90_B1_FINITE_REPRODUCIBLE_RESTRICTED_CHAINS_B2_STILL_REQUIRED"
    elif any_finite:
        verdict = "D90_FINITE_CHAINS_BUT_B1_ACCEPTANCE_OR_DIAGNOSTIC_GATE_BLOCKED"
    else:
        verdict = "D90_RESTRICTED_D75D_POSTERIOR_PROTOCOL_BLOCKED_WITH_EXACT_RUNTIME_OR_GEOMETRY_BLOCKER"

    write_node_card(verdict, rows, result["d76_objective_gate"])
    result.update(
        {
            "verdict": verdict,
            "stage_diagnostics": rel(STAGE_TSV),
            "top_rhat_offenders": rel(OFFENDERS_TSV),
            "node_card": rel(NODE_CARD),
            "rows": rows,
            "wall_seconds": round(time.time() - started, 3),
        }
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, default=json_default, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
