#!/usr/bin/env python3
"""D88 staged sampler-option syntax and bounded protocol debug.

This script creates package-local copies of the D86 H2/H3 paper-zero inputs,
probes Dynare sampler-option syntax under the same direct Octave driver style
used in D86, and runs bounded diagnostics only for sampler families that pass
the syntax/runtime gate. It does not edit source model/data/YAML files or
installed Dynare source.
"""

from __future__ import annotations

import csv
import json
import math
import os
import re
import shutil
import signal
import subprocess
import time
from dataclasses import dataclass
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
D86 = FOUNDATION / "bgs_d86_h2_h3_posterior_protocol_preflight_2026_06_24"
D86_LOCAL = D86 / "local_inputs"

RESULT_JSON = RUN / "d88_staged_sampler_protocol_debug_result.json"
STAGE_A0_TSV = RUN / "d88_stage_a0_preprocessor_syntax_summary.tsv"
STAGE_A_TSV = RUN / "d88_stage_a_syntax_probe_summary.tsv"
STAGE_B_TSV = RUN / "d88_stage_b_bounded_diagnostic_summary.tsv"
OFFENDERS_TSV = RUN / "d88_top_offenders.tsv"
EIGEN_TSV = RUN / "d88_top_whitened_eigendirections.tsv"
NODE_CARD = NODE_CARDS / "d88_node_001_sampler_protocol_debug.md"

D86_BASELINE = {
    "H2_total_incentive_zero": {
        "raw_max_rhat": 1.8773479144548897,
        "whitened_max_rhat": 1.5156,
        "raw_gt_1_1": 26,
        "whitened_gt_1_1": 6,
    },
    "H3_full_bank_dynamics_zero": {
        "raw_max_rhat": 1.876851259925212,
        "whitened_max_rhat": 1.7553,
        "raw_gt_1_1": 27,
        "whitened_gt_1_1": 5,
    },
}


@dataclass(frozen=True)
class Candidate:
    probe_id: str
    candidate_id: str
    interpretation: str
    template_mod: Path
    source_mode: Path
    source_data: Path


@dataclass(frozen=True)
class SamplerVariant:
    family: str
    variant_id: str
    method: str
    sampling_opt: str
    preprocessor_style: str
    stage_a_nblocks: int
    stage_b_nblocks: int
    mh_jscale: float
    purpose: str


CANDIDATES = [
    Candidate(
        "h2",
        "H2_total_incentive_zero",
        "lamb_cbl=0 and NU_CBL=0; lagged CBL cashflow retained",
        D86_LOCAL / "d86053240f15_h2_mh4000.mod",
        D86_LOCAL / "d86053240f15_h2_mh4000_mode.mat",
        D86_LOCAL / "BGS_est_data_d86053240f15_h2_mh4000.csv",
    ),
    Candidate(
        "h3",
        "H3_full_bank_dynamics_zero",
        "lamb_cbl=0 and NU_CBL=0; lagged CBL cashflow removed",
        D86_LOCAL / "d86053240f15_h3_mh4000.mod",
        D86_LOCAL / "d86053240f15_h3_mh4000_mode.mat",
        D86_LOCAL / "BGS_est_data_d86053240f15_h3_mh4000.csv",
    ),
]


# Dynare source and the preprocessor binary expose the option names, but local
# examples did not include them. Probe bounded spellings and preserve failures.
# The installed MATLAB side reads options_.posterior_sampler_options.sampling_opt
# via read_key_value_string(). Dynare's preprocessor syntax for that channel is
# posterior_sampler_options=(NAME, VALUE, ...), while posterior_sampling_method
# remains a separate quoted estimation option.
SAMPLER_VARIANTS = [
    SamplerVariant(
        family="rwmh_student",
        variant_id="rwmh_student_manual_quoted",
        method="random_walk_metropolis_hastings",
        sampling_opt="posterior_sampler_options=('proposal_distribution','rand_multivariate_student','student_degrees_of_freedom',5)",
        preprocessor_style="manual_parenthesized_quoted",
        stage_a_nblocks=2,
        stage_b_nblocks=4,
        mh_jscale=0.15,
        purpose="heavy-tailed RWMH proposal diagnostic",
    ),
    SamplerVariant(
        family="rwmh_student",
        variant_id="rwmh_student_manual_bare_keys",
        method="random_walk_metropolis_hastings",
        sampling_opt="posterior_sampler_options=(proposal_distribution,'rand_multivariate_student',student_degrees_of_freedom,5)",
        preprocessor_style="manual_parenthesized_bare_keys",
        stage_a_nblocks=2,
        stage_b_nblocks=4,
        mh_jscale=0.15,
        purpose="heavy-tailed RWMH spelling repair",
    ),
    SamplerVariant(
        family="tarb",
        variant_id="tarb_manual_quoted",
        method="tailored_random_block_metropolis_hastings",
        sampling_opt="posterior_sampler_options=('proposal_distribution','rand_multivariate_normal','new_block_probability',0.25,'mode_compute',4)",
        preprocessor_style="manual_parenthesized_quoted",
        stage_a_nblocks=2,
        stage_b_nblocks=4,
        mh_jscale=0.15,
        purpose="tailored random block MH for ridge movement",
    ),
    SamplerVariant(
        family="tarb",
        variant_id="tarb_default_opt",
        method="tailored_random_block_metropolis_hastings",
        sampling_opt="",
        preprocessor_style="method_only_defaults",
        stage_a_nblocks=2,
        stage_b_nblocks=4,
        mh_jscale=0.15,
        purpose="tailored random block MH with Dynare defaults",
    ),
    SamplerVariant(
        family="rotated_slice",
        variant_id="rotated_slice_manual_quoted",
        method="slice",
        sampling_opt="posterior_sampler_options=('rotated',1,'slice_initialize_with_mode',1,'initial_step_size',0.4)",
        preprocessor_style="manual_parenthesized_quoted",
        stage_a_nblocks=2,
        stage_b_nblocks=4,
        mh_jscale=0.15,
        purpose="rotated slice sampler for ridges",
    ),
    SamplerVariant(
        family="rotated_slice",
        variant_id="rotated_slice_manual_bare_keys",
        method="slice",
        sampling_opt="posterior_sampler_options=(rotated,1,slice_initialize_with_mode,1,initial_step_size,0.4)",
        preprocessor_style="manual_parenthesized_bare_keys",
        stage_a_nblocks=2,
        stage_b_nblocks=4,
        mh_jscale=0.15,
        purpose="rotated slice spelling repair",
    ),
    SamplerVariant(
        family="imh_student",
        variant_id="imh_student_manual_quoted",
        method="independent_metropolis_hastings",
        sampling_opt="posterior_sampler_options=('proposal_distribution','rand_multivariate_student','student_degrees_of_freedom',5)",
        preprocessor_style="manual_parenthesized_quoted",
        stage_a_nblocks=2,
        stage_b_nblocks=4,
        mh_jscale=0.15,
        purpose="independent MH heavy-tailed proposal diagnostic",
    ),
    SamplerVariant(
        family="rwmh_normal_4block",
        variant_id="rwmh_normal_4block",
        method="random_walk_metropolis_hastings",
        sampling_opt="",
        preprocessor_style="control_defaults",
        stage_a_nblocks=4,
        stage_b_nblocks=4,
        mh_jscale=0.15,
        purpose="more-chain RWMH control using D86 best jscale",
    ),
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
    raise TypeError(f"Object of type {obj.__class__.__name__} is not JSON serializable")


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
    stderr_path.write_text((stderr or "") + ("\nD88_PROCESS_GROUP_TIMEOUT\n" if timed_out else ""), encoding="utf-8")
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
    if not value or "/" not in value:
        return False
    left, right = value.split("/", 1)
    return left == right and left != "0"


def parse_text_value(text: str, pattern: str) -> float | str:
    match = re.search(pattern, text)
    if not match:
        return "MISSING_VALUE"
    value = match.group(1).strip().rstrip(".")
    if value in {"Inf", "+Inf"}:
        return math.inf
    if value == "-Inf":
        return -math.inf
    return float(value)


def stderr_excerpt(path_text: str, max_chars: int = 700) -> str:
    if not path_text:
        return ""
    path = ROOT / path_text if path_text else Path("")
    if not path.exists() or not path.is_file():
        return ""
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return " | ".join(lines[-8:])[:max_chars]


def sampler_options_text(variant: SamplerVariant) -> str:
    method = f"posterior_sampling_method='{variant.method}'"
    if variant.sampling_opt:
        return f"{method}, {variant.sampling_opt}"
    return method


def build_mod(
    candidate: Candidate,
    variant: SamplerVariant,
    stem: str,
    stage: str,
    mh_replic: int,
    mh_nblocks: int,
    timeout_label: str,
) -> Path:
    LOCAL.mkdir(parents=True, exist_ok=True)
    data_name = f"BGS_est_data_{stem}.csv"
    mode_name = f"{stem}_mode"
    shutil.copy2(candidate.source_data, LOCAL / data_name)
    shutil.copy2(candidate.source_mode, LOCAL / f"{mode_name}.mat")
    text = candidate.template_mod.read_text(encoding="utf-8")
    sampler = sampler_options_text(variant)
    estimation = (
        f"estimation(mode_file='{mode_name}', datafile='{data_name}', first_obs=1, "
        f"nobs=187, mode_compute=0, mh_replic={mh_replic}, mh_nblocks={mh_nblocks}, "
        f"mh_drop=0, mh_jscale={variant.mh_jscale:.16g}, cova_compute=1, lik_init=2, "
        f"prefilter=0, sub_draws=0, {sampler}, nodisplay, nograph, nodiagnostic) GDP;"
    )
    text, count = re.subn(r"estimation\s*\(.*?\)\s*(?:[A-Za-z_][A-Za-z0-9_ ]*)?;", estimation, text, count=1, flags=re.S)
    if count != 1:
        raise RuntimeError(f"expected one estimation command, found {count}")
    header = (
        "// D88 staged sampler/proposal protocol debug.\n"
        f"// stem = {stem}\n"
        f"// candidate_id = {candidate.candidate_id}\n"
        f"// interpretation = {candidate.interpretation}\n"
        f"// sampler_family = {variant.family}; variant = {variant.variant_id}; method = {variant.method}.\n"
        f"// sampler_purpose = {variant.purpose}\n"
        f"// stage = {stage}; mh_replic = {mh_replic}; mh_nblocks = {mh_nblocks}; mh_jscale = {variant.mh_jscale:.16g}.\n"
        f"// timeout_label = {timeout_label}\n"
        "// backend = lyapunov_db documented doubling backend from D85.\n"
        "// No source YAML/data/model edits. No shock/counterfactual/final BGS truth claim.\n"
    )
    mod_path = LOCAL / f"{stem}.mod"
    mod_path.write_text(header + text, encoding="utf-8")
    return mod_path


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


def run_preprocessor_only(stem: str) -> dict[str, Any]:
    preprocessor = run_logged_process_group(
        ["/usr/bin/dynare-preprocessor", f"{stem}.mod", "notime"],
        f"d88_{stem}_preprocessor",
        180,
        LOCAL,
    )
    return {
        "preprocessor_returncode": preprocessor["returncode"],
        "preprocessor_seconds": preprocessor["seconds"],
        "preprocessor_stdout_log": preprocessor.get("stdout_log", ""),
        "preprocessor_stderr_log": preprocessor.get("stderr_log", ""),
    }


def run_direct_driver(stem: str, timeout_seconds: int) -> dict[str, Any]:
    preprocessor = run_preprocessor_only(stem)
    driver_path = ""
    run: dict[str, Any] = {"returncode": "SKIPPED_PREPROCESSOR_FAILED", "seconds": "SKIPPED"}
    if preprocessor["preprocessor_returncode"] == 0:
        driver_path = rel(patch_driver(stem))
        code = (
            f"setenv('XDG_RUNTIME_DIR','/tmp/d88-{stem}-runtime'); "
            "addpath('/usr/lib/dynare/matlab'); "
            "dynare_config(); "
            "save_default_options('-mat'); "
            f"{stem}.driver"
        )
        run = run_logged_process_group(
            ["/usr/bin/octave", "--no-gui", "--quiet", "--eval", code],
            f"d88_{stem}_direct_driver",
            timeout_seconds,
            LOCAL,
        )
    return {
        "preprocessor_returncode": preprocessor["preprocessor_returncode"],
        "preprocessor_seconds": preprocessor["preprocessor_seconds"],
        "preprocessor_stdout_log": preprocessor.get("preprocessor_stdout_log", ""),
        "preprocessor_stderr_log": preprocessor.get("preprocessor_stderr_log", ""),
        "direct_returncode": run["returncode"],
        "direct_seconds": run["seconds"],
        "direct_timed_out": run.get("timed_out", False),
        "driver_path": driver_path,
        "stdout_log": run.get("stdout_log", ""),
        "stderr_log": run.get("stderr_log", ""),
    }


def chain_paths(stem: str) -> list[Path]:
    return sorted((LOCAL / stem / "metropolis").glob(f"{stem}_mh*_blck*.mat"))


def mode_path(stem: str) -> Path:
    return LOCAL / stem / "Output" / f"{stem}_mh_mode.mat"


def output_results_path(stem: str) -> Path:
    return LOCAL / stem / "Output" / f"{stem}_results.mat"


def parameter_names(stem: str) -> list[str]:
    data = load_mat(mode_path(stem))
    names = data.get("parameter_names")
    if names is None:
        return [f"param_{idx + 1}" for idx in range(np.asarray(data["xparam1"]).size)]
    out: list[str] = []
    for item in names.ravel(order="F"):
        if isinstance(item, np.ndarray):
            out.append("".join(str(x) for x in item.ravel()).strip())
        else:
            out.append(str(item).strip())
    return out


def scalar_float(value: Any) -> float:
    arr = np.asarray(value)
    if arr.size == 0:
        return math.nan
    return float(arr.squeeze())


def inspect_mechanics(stem: str, run_start: float) -> dict[str, Any]:
    chains = chain_paths(stem)
    history = LOCAL / stem / "metropolis" / f"{stem}_mh_history_0.mat"
    results = output_results_path(stem)
    mh_mode = mode_path(stem)
    out: dict[str, Any] = {
        "chain_file_count": len(chains),
        "chain_files": ",".join(rel(path) for path in chains),
        "chain_all_fresh": bool(chains) and all(fresh(path, run_start) for path in chains),
        "history_file": rel(history),
        "history_fresh": fresh(history, run_start),
        "results_mat": rel(results),
        "results_fresh": fresh(results, run_start),
        "mh_mode_file": rel(mh_mode),
        "mh_mode_fresh": fresh(mh_mode, run_start),
        "x2_finite_all": "",
        "logpo2_finite_all": "",
        "acceptance_min": "",
        "acceptance_max": "",
        "logpo2_min": "",
        "logpo2_max": "",
    }
    x_finite: list[str] = []
    l_finite: list[str] = []
    acceptances: list[float] = []
    logpo_minmax: list[float] = []
    for path in chains:
        if not fresh(path, run_start):
            continue
        data = load_mat(path)
        if "x2" in data:
            arr = np.asarray(data["x2"], dtype=float)
            x_finite.append(f"{path.name}:{finite_count(arr)}:{'x'.join(str(d) for d in arr.shape)}")
        if "logpo2" in data:
            logpo = np.asarray(data["logpo2"], dtype=float).reshape(-1)
            l_finite.append(f"{path.name}:{finite_count(logpo)}:{'x'.join(str(d) for d in np.asarray(data['logpo2']).shape)}")
            finite_logpo = logpo[np.isfinite(logpo)]
            if finite_logpo.size:
                logpo_minmax.extend([float(np.min(finite_logpo)), float(np.max(finite_logpo))])
        if "accepted_draws_this_chain" in data and "x2" in data:
            accepted = scalar_float(data["accepted_draws_this_chain"])
            draws = float(np.asarray(data["x2"]).shape[0])
            if draws > 0 and np.isfinite(accepted):
                acceptances.append(accepted / draws)
    out["x2_finite_all"] = ";".join(x_finite)
    out["logpo2_finite_all"] = ";".join(l_finite)
    if acceptances:
        out["acceptance_min"] = float(min(acceptances))
        out["acceptance_max"] = float(max(acceptances))
    if logpo_minmax:
        out["logpo2_min"] = float(min(logpo_minmax))
        out["logpo2_max"] = float(max(logpo_minmax))
    return out


def split_rhat_from_splits(splits: np.ndarray) -> np.ndarray:
    _, n, _ = splits.shape
    means = splits.mean(axis=1)
    within = splits.var(axis=1, ddof=1).mean(axis=0)
    between = n * means.var(axis=0, ddof=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        var_hat = ((n - 1) / n) * within + between / n
        return np.sqrt(var_hat / within)


def split_arrays(chains: list[np.ndarray], drop_fraction: float) -> np.ndarray | None:
    splits: list[np.ndarray] = []
    for chain in chains:
        if chain.ndim != 2:
            continue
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


def load_covariance_from_mode(stem: str) -> np.ndarray | None:
    path = mode_path(stem)
    if not path.exists():
        return None
    data = load_mat(path)
    if "hh" not in data:
        return None
    hh = np.asarray(data["hh"], dtype=float)
    if hh.ndim != 2 or hh.shape[0] != hh.shape[1]:
        return None
    return 0.5 * (hh + hh.T)


def compute_rhat_diagnostics(stem: str, run_start: float) -> dict[str, Any]:
    paths = [path for path in chain_paths(stem) if fresh(path, run_start)]
    chains: list[np.ndarray] = []
    for path in paths:
        data = load_mat(path)
        if "x2" in data:
            arr = np.asarray(data["x2"], dtype=float)
            if arr.ndim == 2 and arr.shape[0] >= 4 and np.all(np.isfinite(arr)):
                chains.append(arr)
    if len(chains) < 2:
        return {"rhat_status": "insufficient_chains", "rhat_chain_count": len(chains)}

    cov = load_covariance_from_mode(stem)
    if cov is not None:
        eigvals, eigvecs = np.linalg.eigh(cov)
        order = np.argsort(eigvals)
        eigvals = eigvals[order]
        eigvecs = eigvecs[:, order]
        sqrt_eig = np.sqrt(np.maximum(eigvals, np.finfo(float).tiny))
    else:
        eigvals = np.array([])
        eigvecs = np.array([])
        sqrt_eig = np.array([])

    out: dict[str, Any] = {
        "rhat_status": "computed",
        "rhat_chain_count": len(chains),
        "covariance_available": cov is not None,
    }
    names = parameter_names(stem) if mode_path(stem).exists() else [f"param_{idx + 1}" for idx in range(chains[0].shape[1])]
    for label, drop in (("full", 0.0), ("drop25", 0.25), ("drop50", 0.5)):
        splits = split_arrays(chains, drop)
        if splits is None:
            out[f"{label}_status"] = "insufficient_splits"
            continue
        rhat = split_rhat_from_splits(splits)
        finite = np.isfinite(rhat)
        out[f"{label}_draws_per_split"] = int(splits.shape[1])
        out[f"{label}_raw_rhat_finite"] = f"{int(finite.sum())}/{int(rhat.size)}"
        out[f"{label}_raw_max_rhat"] = float(np.nanmax(rhat)) if np.any(finite) else math.inf
        out[f"{label}_raw_gt_1_1_count"] = int(np.sum(rhat > 1.1))
        out[f"{label}_raw_gt_1_2_count"] = int(np.sum(rhat > 1.2))
        top_raw_idx = np.argsort(-np.nan_to_num(rhat, nan=-math.inf))[:8]
        out[f"{label}_top_raw_offenders"] = "; ".join(
            f"{names[idx]}={rhat[idx]:.3f}" for idx in top_raw_idx if idx < len(names)
        )
        if cov is not None and eigvecs.shape[0] == splits.shape[2]:
            projected = splits @ eigvecs
            whitened = projected / sqrt_eig
            wrhat = split_rhat_from_splits(whitened)
            wfinite = np.isfinite(wrhat)
            out[f"{label}_whitened_rhat_finite"] = f"{int(wfinite.sum())}/{int(wrhat.size)}"
            out[f"{label}_whitened_max_rhat"] = float(np.nanmax(wrhat)) if np.any(wfinite) else math.inf
            out[f"{label}_whitened_gt_1_1_count"] = int(np.sum(wrhat > 1.1))
            out[f"{label}_whitened_gt_1_2_count"] = int(np.sum(wrhat > 1.2))
            top_eig_idx = np.argsort(-np.nan_to_num(wrhat, nan=-math.inf))[:8]
            eig_bits: list[str] = []
            for eig_idx in top_eig_idx:
                vector = eigvecs[:, eig_idx]
                top_load_idx = np.argsort(-np.abs(vector))[:4]
                loads = "/".join(names[j] for j in top_load_idx if j < len(names))
                eig_bits.append(f"eig{eig_idx + 1}={wrhat[eig_idx]:.3f}:{loads}")
            out[f"{label}_top_whitened_eigendirections"] = "; ".join(eig_bits)
    if cov is not None and eigvals.size:
        pos = eigvals[eigvals > 0]
        out["covariance_min_eig"] = float(np.min(eigvals))
        out["covariance_max_eig"] = float(np.max(eigvals))
        out["covariance_nonpositive_eig_count"] = int(np.sum(eigvals <= 0))
        out["covariance_condition_positive"] = float(np.max(pos) / np.min(pos)) if pos.size else math.inf
    return out


def mh_finite_gate_pass(row: dict[str, Any], expected_min_chains: int) -> bool:
    all_x = str(row.get("x2_finite_all", ""))
    all_l = str(row.get("logpo2_finite_all", ""))
    x_ok = bool(all_x) and all(
        finite_ratio_ok(part.split(":")[1])
        for part in all_x.split(";")
        if ":" in part
    )
    l_ok = bool(all_l) and all(
        finite_ratio_ok(part.split(":")[1])
        for part in all_l.split(";")
        if ":" in part
    )
    return bool(
        row.get("preprocessor_returncode") == 0
        and row.get("direct_returncode") == 0
        and row.get("results_fresh")
        and row.get("mh_mode_fresh")
        and int(row.get("chain_file_count") or 0) >= expected_min_chains
        and row.get("chain_all_fresh")
        and x_ok
        and l_ok
    )


def diagnostic_pass(row: dict[str, Any]) -> bool:
    return bool(
        row.get("finite_mh_gate_pass")
        and row.get("rhat_status") == "computed"
        and float(row.get("full_raw_max_rhat") or math.inf) <= 1.1
        and int(row.get("full_raw_gt_1_1_count") or 999) == 0
        and float(row.get("full_whitened_max_rhat") or math.inf) <= 1.1
        and int(row.get("full_whitened_gt_1_1_count") or 999) == 0
    )


def build_row(
    candidate: Candidate,
    variant: SamplerVariant,
    stem: str,
    stage: str,
    mh_replic: int,
    mh_nblocks: int,
    mod_path: Path,
    run_start: float,
    run: dict[str, Any],
    expected_min_chains: int,
) -> dict[str, Any]:
    stdout_log = run.get("stdout_log", "")
    stdout_path = ROOT / stdout_log if stdout_log else Path("")
    stdout = stdout_path.read_text(encoding="utf-8", errors="replace") if stdout_path.exists() and stdout_path.is_file() else ""
    row: dict[str, Any] = {
        "stage": stage,
        "candidate_id": candidate.candidate_id,
        "interpretation": candidate.interpretation,
        "family": variant.family,
        "variant_id": variant.variant_id,
        "purpose": variant.purpose,
        "preprocessor_style": variant.preprocessor_style,
        "method": variant.method,
        "sampling_opt": variant.sampling_opt,
        "stem": stem,
        "backend": "lyapunov_db",
        "mh_replic": mh_replic,
        "mh_nblocks": mh_nblocks,
        "mh_jscale": variant.mh_jscale,
        "preprocessor_returncode": run["preprocessor_returncode"],
        "direct_returncode": run["direct_returncode"],
        "direct_seconds": run["direct_seconds"],
        "direct_timed_out": run.get("direct_timed_out", False),
        "initial_log_posterior": parse_text_value(stdout, r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)"),
        "log_data_density": parse_text_value(stdout, r"Log data density (?:is|=)\s*([-+0-9.eEInf]+)"),
        "mod_path": rel(mod_path),
        "driver_path": run.get("driver_path", ""),
        "preprocessor_stdout_log": run.get("preprocessor_stdout_log", ""),
        "preprocessor_stderr_log": run.get("preprocessor_stderr_log", ""),
        "stdout_log": run.get("stdout_log", ""),
        "stderr_log": run.get("stderr_log", ""),
        "preprocessor_stdout_excerpt": stderr_excerpt(run.get("preprocessor_stdout_log", "")),
        "preprocessor_stderr_excerpt": stderr_excerpt(run.get("preprocessor_stderr_log", "")),
        "driver_stderr_excerpt": stderr_excerpt(run.get("stderr_log", "")),
    }
    row.update(inspect_mechanics(stem, run_start))
    row.update(compute_rhat_diagnostics(stem, run_start))
    row["finite_mh_gate_pass"] = mh_finite_gate_pass(row, expected_min_chains=expected_min_chains)
    row["diagnostic_readiness_pass"] = diagnostic_pass(row)
    return row


def build_preprocessor_row(
    candidate: Candidate,
    variant: SamplerVariant,
    stem: str,
    stage: str,
    mh_replic: int,
    mh_nblocks: int,
    mod_path: Path,
    run: dict[str, Any],
) -> dict[str, Any]:
    return {
        "stage": stage,
        "candidate_id": candidate.candidate_id,
        "interpretation": candidate.interpretation,
        "family": variant.family,
        "variant_id": variant.variant_id,
        "purpose": variant.purpose,
        "preprocessor_style": variant.preprocessor_style,
        "method": variant.method,
        "sampling_opt": variant.sampling_opt,
        "stem": stem,
        "backend": "lyapunov_db",
        "mh_replic": mh_replic,
        "mh_nblocks": mh_nblocks,
        "mh_jscale": variant.mh_jscale,
        "mod_path": rel(mod_path),
        "preprocessor_returncode": run["preprocessor_returncode"],
        "preprocessor_seconds": run["preprocessor_seconds"],
        "preprocessor_stdout_log": run.get("preprocessor_stdout_log", ""),
        "preprocessor_stderr_log": run.get("preprocessor_stderr_log", ""),
        "preprocessor_stdout_excerpt": stderr_excerpt(run.get("preprocessor_stdout_log", "")),
        "preprocessor_stderr_excerpt": stderr_excerpt(run.get("preprocessor_stderr_log", "")),
        "preprocessor_pass": run["preprocessor_returncode"] == 0,
    }


def run_preprocessor_variant(
    candidate: Candidate,
    variant: SamplerVariant,
    run_tag: str,
    stage: str,
    mh_replic: int,
    mh_nblocks: int,
) -> dict[str, Any]:
    stem = f"d88{run_tag}_{candidate.probe_id}_{variant.variant_id}_{stage}"
    stem = re.sub(r"[^A-Za-z0-9_]", "_", stem)
    mod_path = build_mod(candidate, variant, stem, stage, mh_replic, mh_nblocks, timeout_label="preprocessor_only")
    run = run_preprocessor_only(stem)
    row = build_preprocessor_row(candidate, variant, stem, stage, mh_replic, mh_nblocks, mod_path, run)
    detail = {"row": row, "run": run}
    (RUN / f"d88_{stem}_detail.json").write_text(json.dumps(detail, indent=2, default=json_default) + "\n", encoding="utf-8")
    return detail


def run_variant(
    candidate: Candidate,
    variant: SamplerVariant,
    run_tag: str,
    stage: str,
    mh_replic: int,
    mh_nblocks: int,
    timeout_seconds: int,
) -> dict[str, Any]:
    run_start = time.time()
    stem = f"d88{run_tag}_{candidate.probe_id}_{variant.variant_id}_{stage}"
    stem = re.sub(r"[^A-Za-z0-9_]", "_", stem)
    mod_path = build_mod(candidate, variant, stem, stage, mh_replic, mh_nblocks, timeout_label=str(timeout_seconds))
    run = run_direct_driver(stem, timeout_seconds)
    row = build_row(candidate, variant, stem, stage, mh_replic, mh_nblocks, mod_path, run_start, run, expected_min_chains=mh_nblocks)
    detail = {"row": row, "run": run}
    (RUN / f"d88_{stem}_detail.json").write_text(json.dumps(detail, indent=2, default=json_default) + "\n", encoding="utf-8")
    return detail


def select_stage_a_passes(rows: list[dict[str, Any]]) -> list[SamplerVariant]:
    by_variant: dict[str, list[dict[str, Any]]] = {}
    for row in rows:
        by_variant.setdefault(str(row["variant_id"]), []).append(row)
    passed: list[SamplerVariant] = []
    for variant in SAMPLER_VARIANTS:
        rows_for_variant = by_variant.get(variant.variant_id, [])
        candidates = {row["candidate_id"] for row in rows_for_variant if row.get("finite_mh_gate_pass")}
        if candidates == {candidate.candidate_id for candidate in CANDIDATES}:
            passed.append(variant)
    best_by_family: dict[str, SamplerVariant] = {}
    for variant in passed:
        best_by_family.setdefault(variant.family, variant)
    return list(best_by_family.values())


def select_stage_a0_syntax_passes(rows: list[dict[str, Any]]) -> list[SamplerVariant]:
    by_variant: dict[str, list[dict[str, Any]]] = {}
    for row in rows:
        by_variant.setdefault(str(row["variant_id"]), []).append(row)
    passed: list[SamplerVariant] = []
    required = {candidate.candidate_id for candidate in CANDIDATES}
    for variant in SAMPLER_VARIANTS:
        rows_for_variant = by_variant.get(variant.variant_id, [])
        candidates = {row["candidate_id"] for row in rows_for_variant if row.get("preprocessor_pass")}
        if candidates == required:
            passed.append(variant)
    best_by_family: dict[str, SamplerVariant] = {}
    for variant in passed:
        best_by_family.setdefault(variant.family, variant)
    return list(best_by_family.values())


def tarb_runtime_cost_blocked(stage_a_rows: list[dict[str, Any]]) -> bool:
    return any(
        row.get("family") == "tarb"
        and (
            bool(row.get("direct_timed_out"))
            or row.get("direct_returncode") == "SKIPPED_D88_TARB_RUNTIME_COST_BLOCKED"
            or row.get("direct_returncode") == "SKIPPED_D88_FAMILY_RUNTIME_COST_BLOCKED"
        )
        for row in stage_a_rows
    )


def stage_a_runtime_skip_row(candidate: Candidate, variant: SamplerVariant, reason: str) -> dict[str, Any]:
    return {
        "stage": "stageA",
        "candidate_id": candidate.candidate_id,
        "interpretation": candidate.interpretation,
        "family": variant.family,
        "variant_id": variant.variant_id,
        "purpose": variant.purpose,
        "preprocessor_style": variant.preprocessor_style,
        "method": variant.method,
        "sampling_opt": variant.sampling_opt,
        "stem": "SKIPPED_D88_FAMILY_RUNTIME_COST_BLOCKED",
        "backend": "lyapunov_db",
        "mh_replic": 40,
        "mh_nblocks": variant.stage_a_nblocks,
        "mh_jscale": variant.mh_jscale,
        "preprocessor_returncode": "SKIPPED_AFTER_A0_PASS",
        "direct_returncode": "SKIPPED_D88_FAMILY_RUNTIME_COST_BLOCKED",
        "direct_seconds": "SKIPPED",
        "direct_timed_out": False,
        "driver_stderr_excerpt": reason,
        "chain_file_count": 0,
        "finite_mh_gate_pass": False,
        "diagnostic_readiness_pass": False,
        "rhat_status": "not_run_family_runtime_cost_blocked",
        "rhat_chain_count": 0,
    }


def family_nomination(stage_b_rows: list[dict[str, Any]], family: str) -> bool:
    rows = [row for row in stage_b_rows if row["family"] == family and row.get("finite_mh_gate_pass")]
    if {row["candidate_id"] for row in rows} != {candidate.candidate_id for candidate in CANDIDATES}:
        return False
    for row in rows:
        baseline = D86_BASELINE[str(row["candidate_id"])]
        raw = float(row.get("full_raw_max_rhat") or math.inf)
        white = float(row.get("full_whitened_max_rhat") or math.inf)
        raw_improves = raw <= 0.8 * float(baseline["raw_max_rhat"])
        white_good = white < 1.2
        if not (raw_improves or white_good):
            return False
    return True


def classify(
    stage_a0_rows: list[dict[str, Any]],
    stage_a_rows: list[dict[str, Any]],
    stage_b_rows: list[dict[str, Any]],
    stage_c_rows: list[dict[str, Any]],
) -> str:
    if stage_c_rows and all(row.get("diagnostic_readiness_pass") for row in stage_c_rows):
        return "D88_H2_H3_POSTERIOR_PROTOCOL_DIAGNOSTIC_PASS_WITH_NONCLAIMS"
    if stage_b_rows and all(row.get("finite_mh_gate_pass") for row in stage_b_rows):
        return "D88_FINITE_BUT_POSTERIOR_GEOMETRY_REMAINS_BLOCKED"
    stage_a_passes = select_stage_a_passes(stage_a_rows)
    stage_a0_passes = select_stage_a0_syntax_passes(stage_a0_rows)
    if not stage_a0_passes:
        return "D88_SAMPLER_OPTION_SYNTAX_BLOCKED"
    if not stage_a_passes and tarb_runtime_cost_blocked(stage_a_rows):
        return "D88_RUNTIME_BLOCKED_WITH_EXACT_NEXT_NODES"
    return "D88_RUNTIME_BLOCKED_WITH_EXACT_NEXT_NODES"


def collect_top_tables(rows: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    offender_rows: list[dict[str, Any]] = []
    eigen_rows: list[dict[str, Any]] = []
    for row in rows:
        for label in ("full", "drop25", "drop50"):
            raw = str(row.get(f"{label}_top_raw_offenders", ""))
            for rank, item in enumerate([part.strip() for part in raw.split(";") if part.strip()], start=1):
                offender_rows.append({
                    "stage": row["stage"],
                    "candidate_id": row["candidate_id"],
                    "family": row["family"],
                    "variant_id": row["variant_id"],
                    "drop_label": label,
                    "rank": rank,
                    "offender": item,
                })
            eig = str(row.get(f"{label}_top_whitened_eigendirections", ""))
            for rank, item in enumerate([part.strip() for part in eig.split(";") if part.strip()], start=1):
                eigen_rows.append({
                    "stage": row["stage"],
                    "candidate_id": row["candidate_id"],
                    "family": row["family"],
                    "variant_id": row["variant_id"],
                    "drop_label": label,
                    "rank": rank,
                    "eigendirection": item,
                })
    return offender_rows, eigen_rows


def write_node_card(result: dict[str, Any]) -> None:
    lines = [
        "# D88 Node 001: Staged Sampler Protocol Debug",
        "",
        f"Verdict: `{result['verdict']}`.",
        "",
        "Stage A0 tested package-local sampler-option parser support. Stage A",
        "ran runtime only for sampler families that passed syntax on both H2 and",
        "H3. Stage B ran bounded diagnostics only for families that passed Stage",
        "A. This node is diagnostic only.",
        "",
        "## Stage A0 Syntax Summary",
        "",
        "| family | variant | H2 parse | H3 parse |",
        "| --- | --- | --- | --- |",
    ]
    for variant in SAMPLER_VARIANTS:
        rows = [row for row in result["stage_a0_rows"] if row["variant_id"] == variant.variant_id]
        pass_by_candidate = {row["candidate_id"]: row.get("preprocessor_pass") for row in rows}
        lines.append(
            f"| {variant.family} | {variant.variant_id} | "
            f"{pass_by_candidate.get('H2_total_incentive_zero', False)} | "
            f"{pass_by_candidate.get('H3_full_bank_dynamics_zero', False)} |"
        )
    lines.extend([
        "",
        "## Stage A Summary",
        "",
        "| family | variant | H2 pass | H3 pass |",
        "| --- | --- | --- | --- |",
    ])
    for variant in SAMPLER_VARIANTS:
        rows = [row for row in result["stage_a_rows"] if row["variant_id"] == variant.variant_id]
        pass_by_candidate = {row["candidate_id"]: row.get("finite_mh_gate_pass") for row in rows}
        lines.append(
            f"| {variant.family} | {variant.variant_id} | "
            f"{pass_by_candidate.get('H2_total_incentive_zero', False)} | "
            f"{pass_by_candidate.get('H3_full_bank_dynamics_zero', False)} |"
        )
    if result["stage_b_rows"]:
        lines.extend([
            "",
            "## Stage B Summary",
            "",
            "| family | candidate | finite | raw Rhat | raw >1.1 | whitened Rhat | whitened >1.1 | pass |",
            "| --- | --- | --- | ---: | ---: | ---: | ---: | --- |",
        ])
        for row in result["stage_b_rows"]:
            lines.append(
                f"| {row['family']} | {row['candidate_id']} | {row.get('finite_mh_gate_pass')} | "
                f"{row.get('full_raw_max_rhat', 'NA')} | {row.get('full_raw_gt_1_1_count', 'NA')} | "
                f"{row.get('full_whitened_max_rhat', 'NA')} | {row.get('full_whitened_gt_1_1_count', 'NA')} | "
                f"{row.get('diagnostic_readiness_pass')} |"
            )
    lines.extend([
        "",
        "Nonclaims: no posterior validity, no H2/H3 model choice, no economic",
        "comparison, no shock/counterfactual readiness, no final BGS truth, and no",
        "overall project completion follows from D88 unless the declared gates pass.",
        "",
    ])
    NODE_CARD.write_text("\n".join(lines), encoding="utf-8")


def run_stage_a0(run_tag: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for variant in SAMPLER_VARIANTS:
        for candidate in CANDIDATES:
            detail = run_preprocessor_variant(
                candidate,
                variant,
                run_tag,
                stage="stageA0",
                mh_replic=40,
                mh_nblocks=variant.stage_a_nblocks,
            )
            rows.append(detail["row"])
    return rows


def run_stage_a_runtime(run_tag: str, variants: list[SamplerVariant]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    family_runtime_blocks: dict[str, str] = {}
    if (RUN / "d88_d88204223_h2_tarb_default_opt_stageA_detail.json").exists():
        family_runtime_blocks["tarb"] = (
            "D88_TARB_RUNTIME_COST_BLOCKED: previous H2 method-only TaRB "
            "mh_replic=40 run timed out after writing only a temp chain."
        )
    for variant in variants:
        if variant.family in family_runtime_blocks:
            for candidate in CANDIDATES:
                rows.append(stage_a_runtime_skip_row(candidate, variant, family_runtime_blocks[variant.family]))
            continue
        for candidate in CANDIDATES:
            detail = run_variant(
                candidate,
                variant,
                run_tag,
                stage="stageA",
                mh_replic=40,
                mh_nblocks=variant.stage_a_nblocks,
                timeout_seconds=900 if variant.family != "tarb" else 1200,
            )
            rows.append(detail["row"])
            if detail["row"].get("direct_timed_out"):
                family_runtime_blocks[variant.family] = (
                    f"D88_{variant.family.upper()}_RUNTIME_COST_BLOCKED: "
                    f"{candidate.candidate_id} mh_replic=40 run timed out; "
                    "remaining Stage-A candidates skipped to preserve bounded evidence budget."
                )
                break
    return rows


def run_stage_b(run_tag: str, variants: list[SamplerVariant]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for variant in variants:
        for candidate in CANDIDATES:
            detail = run_variant(
                candidate,
                variant,
                run_tag,
                stage="stageB",
                mh_replic=1200,
                mh_nblocks=variant.stage_b_nblocks,
                timeout_seconds=7200,
            )
            rows.append(detail["row"])
    return rows


def run_stage_c(run_tag: str, variants: list[SamplerVariant]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for variant in variants[:1]:
        for candidate in CANDIDATES:
            detail = run_variant(
                candidate,
                variant,
                run_tag,
                stage="stageC",
                mh_replic=6000,
                mh_nblocks=4,
                timeout_seconds=21600,
            )
            rows.append(detail["row"])
    return rows


def main() -> None:
    started = time.time()
    run_tag = time.strftime("%H%M%S")
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)

    stage_a0_rows = run_stage_a0(run_tag)
    stage_a0_fields = sorted({key for row in stage_a0_rows for key in row})
    write_tsv(STAGE_A0_TSV, stage_a0_rows, stage_a0_fields)

    stage_a0_passes = select_stage_a0_syntax_passes(stage_a0_rows)
    stage_a_rows = run_stage_a_runtime(run_tag, stage_a0_passes)
    stage_a_fields = sorted({key for row in stage_a_rows for key in row})
    write_tsv(STAGE_A_TSV, stage_a_rows, stage_a_fields)

    stage_a_passes = select_stage_a_passes(stage_a_rows)
    stage_b_rows: list[dict[str, Any]] = []
    stage_c_rows: list[dict[str, Any]] = []
    nominated: list[SamplerVariant] = []
    if stage_a_passes:
        stage_b_variants = [variant for variant in stage_a_passes if variant.family != "tarb"]
        stage_b_rows = run_stage_b(run_tag, stage_b_variants)
        if stage_b_rows:
            stage_b_fields = sorted({key for row in stage_b_rows for key in row})
            write_tsv(STAGE_B_TSV, stage_b_rows, stage_b_fields)
        nominated = [variant for variant in stage_b_variants if family_nomination(stage_b_rows, variant.family)]
        if nominated:
            stage_c_rows = run_stage_c(run_tag, nominated)

    top_source_rows = stage_b_rows + stage_c_rows if (stage_b_rows or stage_c_rows) else stage_a_rows
    offender_rows, eigen_rows = collect_top_tables(top_source_rows)
    if offender_rows:
        write_tsv(OFFENDERS_TSV, offender_rows, ["stage", "candidate_id", "family", "variant_id", "drop_label", "rank", "offender"])
    if eigen_rows:
        write_tsv(EIGEN_TSV, eigen_rows, ["stage", "candidate_id", "family", "variant_id", "drop_label", "rank", "eigendirection"])

    result = {
        "phase": "D88",
        "verdict": classify(stage_a0_rows, stage_a_rows, stage_b_rows, stage_c_rows),
        "elapsed_seconds": round(time.time() - started, 3),
        "run_tag": run_tag,
        "baseline": D86_BASELINE,
        "stage_a0_summary_tsv": rel(STAGE_A0_TSV),
        "stage_a_summary_tsv": rel(STAGE_A_TSV),
        "stage_b_summary_tsv": rel(STAGE_B_TSV) if stage_b_rows else "",
        "offenders_tsv": rel(OFFENDERS_TSV) if offender_rows else "",
        "eigen_tsv": rel(EIGEN_TSV) if eigen_rows else "",
        "stage_a0_pass_variants": [variant.variant_id for variant in stage_a0_passes],
        "stage_a_pass_variants": [variant.variant_id for variant in stage_a_passes],
        "nominated_stage_c_variants": [variant.variant_id for variant in nominated],
        "stage_a0_rows": stage_a0_rows,
        "stage_a_rows": stage_a_rows,
        "stage_b_rows": stage_b_rows,
        "stage_c_rows": stage_c_rows,
        "nonclaims": [
            "bounded sampler/proposal diagnostic only",
            "no posterior validity if convergence vetoes fail",
            "no H2/H3 model choice",
            "no economic comparison",
            "no shock extraction or counterfactual readiness",
            "no final BGS truth",
            "no overall project completion",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, default=json_default) + "\n", encoding="utf-8")
    write_node_card(result)
    print(json.dumps({
        "verdict": result["verdict"],
        "elapsed_seconds": result["elapsed_seconds"],
        "stage_a0_pass_variants": result["stage_a0_pass_variants"],
        "stage_a_pass_variants": result["stage_a_pass_variants"],
        "nominated_stage_c_variants": result["nominated_stage_c_variants"],
    }, indent=2))


if __name__ == "__main__":
    main()
