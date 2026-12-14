#!/usr/bin/env python3
"""D82 symmetric fixed-lambda_CBL candidate diagnostics."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import re
import shutil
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
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D75_DIR = FOUNDATION / "bgs_d75_remaining_blocker_resolution_2026_06_23"
D76_DIR = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23"
D77_DIR = FOUNDATION / "bgs_d77_leading_d75d_candidate_consolidation_and_posterior_preflight_2026_06_23"

D75_MODE_MOD = D75_DIR / "local_inputs/d75d_joint.mod"
D75_MODE = D75_DIR / "local_inputs/d75d_joint/Output/d75d_joint_mode.mat"
D75_DATA = D75_DIR / "local_inputs/BGS_est_data_d75d_joint.csv"
D76_REPLAY_MOD = D76_DIR / "local_inputs/d76_d75d_matchedH_replay.mod"
D77_MH_MOD = D77_DIR / "local_inputs/d77_d75d_mh200.mod"

SUMMARY_TSV = RUN / "d82_two_candidate_summary.tsv"
RESULT_JSON = RUN / "d82_two_candidate_build_and_diagnostics_result.json"
SOURCE_AUDIT_TSV = RUN / "d82_source_artifact_audit.tsv"


@dataclass(frozen=True)
class Candidate:
    candidate_id: str
    short_name: str
    lambda_cbl: float
    interpretation: str

    @property
    def mode_variant(self) -> str:
        return f"{self.short_name}m"

    @property
    def replay_variant(self) -> str:
        return f"{self.short_name}r"

    @property
    def mh_variant(self) -> str:
        return f"{self.short_name}mh"

    @property
    def data_name(self) -> str:
        return f"BGS_est_data_{self.short_name}.csv"


CANDIDATES = [
    Candidate(
        candidate_id="lambda_CBL_0_current_code",
        short_name="d82a0",
        lambda_cbl=0.0,
        interpretation=(
            "current-code mechanical zero: set lamb_cbl=0 but leave the "
            "existing NU_CBL formula untouched"
        ),
    ),
    Candidate(
        candidate_id="lambda_CBL_0_149_current_code",
        short_name="d82b149",
        lambda_cbl=0.149,
        interpretation="current-code low positive anchor matching D75-D",
    ),
]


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
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def run_logged(cmd: list[str], label: str, timeout_seconds: int, cwd: Path) -> tuple[int, float]:
    LOGS.mkdir(parents=True, exist_ok=True)
    start = time.time()
    try:
        proc = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout_seconds, check=False)
        (LOGS / f"{label}_stdout.log").write_text(proc.stdout, encoding="utf-8")
        (LOGS / f"{label}_stderr.log").write_text(proc.stderr, encoding="utf-8")
        return proc.returncode, time.time() - start
    except subprocess.TimeoutExpired as exc:
        stdout = exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        stderr = exc.stderr.decode() if isinstance(exc.stderr, bytes) else (exc.stderr or "")
        (LOGS / f"{label}_stdout.log").write_text(stdout, encoding="utf-8")
        (LOGS / f"{label}_stderr.log").write_text(stderr + "\nTIMEOUT_EXPIRED\n", encoding="utf-8")
        return 124, time.time() - start


def mat_names(values: np.ndarray) -> list[str]:
    arr = np.asarray(values)
    iterable = arr if arr.ndim == 1 else arr[:, 0]
    names: list[str] = []
    for item in iterable:
        if isinstance(item, np.ndarray):
            flat = item.reshape(-1)
            names.append(str(flat[0]) if flat.size else "")
        else:
            names.append(str(item))
    return names


def finite_count(array: np.ndarray) -> str:
    return f"{int(np.isfinite(array).sum())}/{int(array.size)}"


def cholesky_status(matrix: np.ndarray) -> str:
    if matrix.ndim != 2 or matrix.shape[0] != matrix.shape[1]:
        return "fail:nonsquare"
    if not np.isfinite(matrix).all():
        return "fail:nonfinite"
    try:
        np.linalg.cholesky(matrix)
        return "pass"
    except Exception as exc:  # noqa: BLE001
        return f"fail:{type(exc).__name__}"


def patch_lamb_cbl_assignment(text: str, candidate: Candidate, context: str) -> str:
    replacement = f"lamb_cbl = {candidate.lambda_cbl:.16g}; // D82 {context}: {candidate.candidate_id}"
    text, count = re.subn(
        r"lamb_cbl\s*=\s*[-+0-9.eE]+;\s*(?://[^\n]*)?",
        replacement,
        text,
        count=1,
    )
    if count != 1:
        raise RuntimeError(f"expected one lamb_cbl assignment, found {count}")
    return text


def patch_estimation(
    text: str,
    *,
    mode_file_stem: str,
    datafile: str,
    mode_compute: int,
    mh_replic: int,
    mh_nblocks: int,
    mh_jscale: float = 0.05,
) -> str:
    command = (
        f"estimation(mode_file='{mode_file_stem}', datafile='{datafile}', "
        f"first_obs=1, nobs=187, mode_compute={mode_compute}, mh_replic={mh_replic}, "
        f"mh_nblocks={mh_nblocks}, mh_drop=0, mh_jscale={mh_jscale}, cova_compute=1, "
        "lik_init=1, prefilter=0, sub_draws=0, nodisplay, nograph, nodiagnostic);"
    )
    text, count = re.subn(r"estimation\s*\(.*?\)\s*;", command, text, count=1, flags=re.S)
    if count != 1:
        raise RuntimeError(f"expected one estimation command, found {count}")
    return text


def write_mod(path: Path, text: str, candidate: Candidate, stage: str) -> None:
    header = (
        f"// D82 {stage} package-local candidate.\n"
        f"// candidate_id = {candidate.candidate_id}\n"
        f"// lambda_CBL = {candidate.lambda_cbl:.16g}\n"
        f"// interpretation = {candidate.interpretation}\n"
        "// Source YAML/data/model files are not edited. No final BGS truth claim.\n"
    )
    path.write_text(header + text, encoding="utf-8")


def build_candidate_files(candidate: Candidate) -> dict[str, Any]:
    data_path = LOCAL / candidate.data_name
    shutil.copy2(D75_DATA, data_path)

    mode_start = LOCAL / f"{candidate.mode_variant}_start_mode.mat"
    shutil.copy2(D75_MODE, mode_start)

    mode_text = D75_MODE_MOD.read_text(encoding="utf-8")
    mode_text = patch_lamb_cbl_assignment(mode_text, candidate, "mode-covariance candidate")
    mode_text = patch_estimation(
        mode_text,
        mode_file_stem=f"{candidate.mode_variant}_start_mode",
        datafile=candidate.data_name,
        mode_compute=4,
        mh_replic=0,
        mh_nblocks=1,
    )
    mode_mod = LOCAL / f"{candidate.mode_variant}.mod"
    write_mod(mode_mod, mode_text, candidate, "mode-covariance")

    replay_text = D76_REPLAY_MOD.read_text(encoding="utf-8")
    replay_text = patch_lamb_cbl_assignment(replay_text, candidate, "matched-H replay")
    replay_text = patch_estimation(
        replay_text,
        mode_file_stem=f"{candidate.replay_variant}_mode",
        datafile=candidate.data_name,
        mode_compute=0,
        mh_replic=0,
        mh_nblocks=1,
    )
    replay_mod = LOCAL / f"{candidate.replay_variant}.mod"
    write_mod(replay_mod, replay_text, candidate, "matched-H replay")

    mh_text = D77_MH_MOD.read_text(encoding="utf-8")
    mh_text = patch_lamb_cbl_assignment(mh_text, candidate, "MH mechanics")
    mh_text = patch_estimation(
        mh_text,
        mode_file_stem=f"{candidate.mh_variant}_mode",
        datafile=candidate.data_name,
        mode_compute=0,
        mh_replic=400,
        mh_nblocks=2,
    )
    mh_mod = LOCAL / f"{candidate.mh_variant}.mod"
    write_mod(mh_mod, mh_text, candidate, "two-block MH400 mechanics")

    manifest = {
        "candidate_id": candidate.candidate_id,
        "lambda_cbl": candidate.lambda_cbl,
        "interpretation": candidate.interpretation,
        "source_mode_mod": rel(D75_MODE_MOD),
        "source_mode": rel(D75_MODE),
        "source_data": rel(D75_DATA),
        "source_replay_mod": rel(D76_REPLAY_MOD),
        "source_mh_mod": rel(D77_MH_MOD),
        "data_path": rel(data_path),
        "mode_start": rel(mode_start),
        "mode_mod": rel(mode_mod),
        "replay_mod": rel(replay_mod),
        "mh_mod": rel(mh_mod),
        "hashes": {
            "source_mode_mod_sha256": sha256(D75_MODE_MOD),
            "source_mode_sha256": sha256(D75_MODE),
            "source_data_sha256": sha256(D75_DATA),
            "source_replay_mod_sha256": sha256(D76_REPLAY_MOD),
            "source_mh_mod_sha256": sha256(D77_MH_MOD),
            "data_sha256": sha256(data_path),
            "mode_start_sha256": sha256(mode_start),
            "mode_mod_sha256": sha256(mode_mod),
            "replay_mod_sha256": sha256(replay_mod),
            "mh_mod_sha256": sha256(mh_mod),
        },
    }
    (RUN / f"{candidate.short_name}_manifest.json").write_text(
        json.dumps(manifest, indent=2, default=json_default) + "\n",
        encoding="utf-8",
    )
    return manifest


def parse_log_value(log_path: Path, pattern: str) -> float | str:
    if not log_path.exists():
        return "MISSING_LOG"
    text = log_path.read_text(encoding="utf-8", errors="replace")
    match = re.search(pattern, text)
    return float(match.group(1)) if match else "MISSING_VALUE"


def run_dynare_mod(variant: str, timeout_seconds: int) -> dict[str, Any]:
    parser_rc, parser_seconds = run_logged(
        ["/usr/bin/dynare-preprocessor", f"{variant}.mod", "onlyjson", "json=parse", "notime"],
        f"{variant}_parser",
        90,
        LOCAL,
    )
    dynare_rc: int | str = "SKIPPED"
    dynare_seconds: float | str = "SKIPPED"
    if parser_rc == 0:
        dynare_rc, dynare_seconds = run_logged(
            [
                "/usr/bin/octave",
                "--no-gui",
                "--quiet",
                "--eval",
                (
                    f"setenv('XDG_RUNTIME_DIR','/tmp/{variant}-runtime'); "
                    "addpath('/usr/lib/dynare/matlab'); "
                    f"dynare {variant}.mod noclearall nograph nointeractive"
                ),
            ],
            f"{variant}_dynare",
            timeout_seconds,
            LOCAL,
        )
    return {
        "parser_returncode": parser_rc,
        "parser_seconds": round(parser_seconds, 3),
        "dynare_returncode": dynare_rc,
        "dynare_seconds": round(dynare_seconds, 3) if isinstance(dynare_seconds, float) else dynare_seconds,
        "stdout_log": rel(LOGS / f"{variant}_dynare_stdout.log"),
        "stderr_log": rel(LOGS / f"{variant}_dynare_stderr.log"),
    }


def inspect_mode(mode_path: Path) -> dict[str, Any]:
    out: dict[str, Any] = {
        "mode_path": rel(mode_path),
        "mode_file_exists": mode_path.exists(),
        "finite_pd_covariance_gate": False,
    }
    if not mode_path.exists():
        return out
    data = sio.loadmat(mode_path)
    names = mat_names(data["parameter_names"]) if "parameter_names" in data else []
    xparam = np.asarray(data.get("xparam1", np.array([])), dtype=float).reshape(-1)
    hh = np.asarray(data.get("hh", np.array([[]])), dtype=float)
    out.update(
        {
            "parameter_count": len(names),
            "parameter_names": names,
            "xparam_shape": list(xparam.shape),
            "xparam_finite": finite_count(xparam),
            "hh_shape": list(hh.shape),
            "hh_finite": finite_count(hh) if hh.size else "0/0",
            "hh_cholesky": cholesky_status(hh) if hh.size else "fail:missing",
            "fval": float(np.asarray(data["fval"]).reshape(-1)[0]) if "fval" in data else math.nan,
        }
    )
    if names and xparam.size == len(names):
        out["xparam_by_name"] = {name: float(value) for name, value in zip(names, xparam)}
    if names and hh.size and hh.shape[0] == len(names) and not np.isfinite(hh).all():
        bad_mask = ~np.isfinite(hh)
        rows: list[dict[str, Any]] = []
        for idx, name in enumerate(names):
            row_bad = int(bad_mask[idx, :].sum())
            col_bad = int(bad_mask[:, idx].sum())
            if row_bad or col_bad:
                rows.append({"parameter": name, "row_nonfinite": row_bad, "col_nonfinite": col_bad})
        out["hessian_nonfinite_rowcol"] = rows
        out["hessian_nonfinite_parameter_names"] = sorted({row["parameter"] for row in rows})
    x_ok = xparam.size > 0 and np.isfinite(xparam).all()
    h_ok = hh.size > 0 and hh.shape[0] == hh.shape[1] and np.isfinite(hh).all() and cholesky_status(hh) == "pass"
    out["finite_pd_covariance_gate"] = bool(x_ok and h_ok)
    return out


def copy_mode_for_stage(source_mode: Path, target_stem: str) -> Path:
    target = LOCAL / f"{target_stem}_mode.mat"
    shutil.copy2(source_mode, target)
    return target


def inspect_results_mat(variant: str) -> dict[str, Any]:
    mat_path = LOCAL / variant / "Output" / f"{variant}_results.mat"
    out: dict[str, Any] = {"results_mat": rel(mat_path), "results_mat_exists": mat_path.exists()}
    if not mat_path.exists():
        return out
    code = (
        f"load('{mat_path}'); "
        "printf('H_DIM %dx%d\\n', rows(M_.H), columns(M_.H)); "
        "printf('H_DIAG_SUM %.17g\\n', sum(diag(M_.H))); "
        "printf('EST_NVX %d\\n', estim_params_.nvx); "
        "printf('EST_NVN %d\\n', estim_params_.nvn); "
        "printf('EST_NP %d\\n', estim_params_.np); "
        "names=cellstr(M_.param_names); "
        "idx=find(strcmp(names,'lamb_cbl')); if ~isempty(idx); printf('PARAM_lamb_cbl %.17g\\n', M_.params(idx(1))); end; "
        "idx=find(strcmp(names,'NU_CBL')); if ~isempty(idx); printf('PARAM_NU_CBL %.17g\\n', M_.params(idx(1))); end; "
        "idx1=find(strcmp(names,'lamb_cbl')); idx2=find(strcmp(names,'NU_CBL')); "
        "if ~isempty(idx1) && ~isempty(idx2); printf('PARAM_lamb_plus_NU_CBL %.17g\\n', M_.params(idx1(1))+M_.params(idx2(1))); end;"
    )
    rc, seconds = run_logged(["/usr/bin/octave", "--no-gui", "--quiet", "--eval", code], f"{variant}_inspect_results", 120, ROOT)
    stdout_path = LOGS / f"{variant}_inspect_results_stdout.log"
    stdout = stdout_path.read_text(encoding="utf-8", errors="replace") if stdout_path.exists() else ""
    out["inspect_returncode"] = rc
    out["inspect_seconds"] = round(seconds, 3)
    for line in stdout.splitlines():
        parts = line.strip().split(maxsplit=1)
        if len(parts) == 2:
            out[parts[0]] = parts[1]
    return out


def chain_file_infos(variant: str, expected_blocks: int) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for block in range(1, expected_blocks + 1):
        path = LOCAL / variant / "metropolis" / f"{variant}_mh1_blck{block}.mat"
        row: dict[str, Any] = {"block": block, "chain_path": rel(path), "exists": path.exists()}
        if path.exists():
            data = sio.loadmat(path)
            x2 = np.asarray(data.get("x2", np.array([])), dtype=float)
            logpo2 = np.asarray(data.get("logpo2", np.array([])), dtype=float).reshape(-1)
            row.update(
                {
                    "x2_shape": list(x2.shape),
                    "x2_finite": finite_count(x2),
                    "logpo2_shape": list(logpo2.shape),
                    "logpo2_finite": finite_count(logpo2),
                    "logpo2_min": float(np.min(logpo2)) if logpo2.size else math.nan,
                    "logpo2_max": float(np.max(logpo2)) if logpo2.size else math.nan,
                    "logpo2_median": float(np.median(logpo2)) if logpo2.size else math.nan,
                    "acceptance_proxy_unique_rows": int(np.unique(x2, axis=0).shape[0]) if x2.ndim == 2 and x2.size else 0,
                }
            )
        rows.append(row)
    return rows


def split_rhat(chain_paths: list[Path]) -> dict[str, Any]:
    chains: list[np.ndarray] = []
    for path in chain_paths:
        if not path.exists():
            continue
        x2 = np.asarray(sio.loadmat(path).get("x2", np.array([])), dtype=float)
        if x2.ndim == 2 and x2.shape[0] >= 20 and np.isfinite(x2).all():
            half = x2.shape[0] // 2
            chains.extend([x2[:half, :], x2[-half:, :]])
    if len(chains) < 4:
        return {"rhat_status": "insufficient_chains", "split_chain_count": len(chains)}
    n = min(chain.shape[0] for chain in chains)
    arr = np.stack([chain[-n:, :] for chain in chains], axis=0)
    m, _, d = arr.shape
    means = arr.mean(axis=1)
    variances = arr.var(axis=1, ddof=1)
    within = variances.mean(axis=0)
    between = n * means.var(axis=0, ddof=1)
    var_hat = ((n - 1) / n) * within + between / n
    with np.errstate(divide="ignore", invalid="ignore"):
        rhat = np.sqrt(var_hat / within)
    finite = np.isfinite(rhat)
    if not finite.any():
        return {"rhat_status": "nonfinite", "split_chain_count": m, "parameter_count": d}
    return {
        "rhat_status": "computed",
        "split_chain_count": m,
        "draws_per_split": n,
        "parameter_count": d,
        "rhat_finite": f"{int(finite.sum())}/{int(rhat.size)}",
        "rhat_max": float(np.nanmax(rhat)),
        "rhat_gt_1_1_count": int(np.sum(rhat[finite] > 1.1)),
        "rhat_gt_1_2_count": int(np.sum(rhat[finite] > 1.2)),
    }


def run_candidate(candidate: Candidate) -> dict[str, Any]:
    manifest = build_candidate_files(candidate)

    mode_run = run_dynare_mod(candidate.mode_variant, 1800)
    mode_path = LOCAL / candidate.mode_variant / "Output" / f"{candidate.mode_variant}_mode.mat"
    mode_inspection = inspect_mode(mode_path)
    (RUN / f"{candidate.short_name}_mode_inspection.json").write_text(
        json.dumps(mode_inspection, indent=2, default=json_default) + "\n",
        encoding="utf-8",
    )

    replay_run: dict[str, Any] = {"status": "SKIPPED_MODE_GATE_FAILED"}
    replay_results: dict[str, Any] = {"results_mat_exists": False}
    mh_run: dict[str, Any] = {"status": "SKIPPED_REPLAY_OR_MODE_GATE_FAILED"}
    mh_chains: list[dict[str, Any]] = []
    rhat: dict[str, Any] = {"rhat_status": "SKIPPED"}

    if mode_inspection.get("finite_pd_covariance_gate"):
        copy_mode_for_stage(mode_path, candidate.replay_variant)
        replay_run = run_dynare_mod(candidate.replay_variant, 1200)
        replay_results = inspect_results_mat(candidate.replay_variant)

        copy_mode_for_stage(mode_path, candidate.mh_variant)
        mh_run = run_dynare_mod(candidate.mh_variant, 2400)
        mh_chains = chain_file_infos(candidate.mh_variant, expected_blocks=2)
        chain_paths = [LOCAL / candidate.mh_variant / "metropolis" / f"{candidate.mh_variant}_mh1_blck{block}.mat" for block in (1, 2)]
        rhat = split_rhat(chain_paths)

    log_mode = LOCAL / f"{candidate.mode_variant}.log"
    log_replay = LOCAL / f"{candidate.replay_variant}.log"
    row = {
        "candidate_id": candidate.candidate_id,
        "lambda_CBL": candidate.lambda_cbl,
        "interpretation": candidate.interpretation,
        "mode_variant": candidate.mode_variant,
        "mode_parser_returncode": mode_run.get("parser_returncode"),
        "mode_dynare_returncode": mode_run.get("dynare_returncode"),
        "mode_seconds": mode_run.get("dynare_seconds"),
        "mode_file_exists": mode_inspection.get("mode_file_exists"),
        "finite_pd_covariance_gate": mode_inspection.get("finite_pd_covariance_gate"),
        "mode_parameter_count": mode_inspection.get("parameter_count"),
        "mode_fval": mode_inspection.get("fval"),
        "mode_hh_finite": mode_inspection.get("hh_finite"),
        "mode_hh_cholesky": mode_inspection.get("hh_cholesky"),
        "mode_initial_objective_printed": parse_log_value(log_mode, r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)"),
        "replay_variant": candidate.replay_variant,
        "replay_parser_returncode": replay_run.get("parser_returncode", replay_run.get("status")),
        "replay_dynare_returncode": replay_run.get("dynare_returncode", replay_run.get("status")),
        "replay_results_mat_exists": replay_results.get("results_mat_exists"),
        "replay_initial_objective_printed": parse_log_value(log_replay, r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)"),
        "replay_laplace_log_data_density": parse_log_value(log_replay, r"Log data density \[Laplace approximation\] is\s*([-+0-9.eE]+)\."),
        "replay_H_DIM": replay_results.get("H_DIM"),
        "replay_PARAM_lamb_cbl": replay_results.get("PARAM_lamb_cbl"),
        "replay_PARAM_NU_CBL": replay_results.get("PARAM_NU_CBL"),
        "replay_PARAM_lamb_plus_NU_CBL": replay_results.get("PARAM_lamb_plus_NU_CBL"),
        "mh_variant": candidate.mh_variant,
        "mh_parser_returncode": mh_run.get("parser_returncode", mh_run.get("status")),
        "mh_dynare_returncode": mh_run.get("dynare_returncode", mh_run.get("status")),
        "mh_chain_files_present": f"{sum(1 for item in mh_chains if item.get('exists'))}/{len(mh_chains)}" if mh_chains else "0/0",
        "mh_all_chain_values_finite": all(
            item.get("x2_finite", "0/1").split("/")[-1] == item.get("x2_finite", "0/1").split("/")[0]
            and item.get("logpo2_finite", "0/1").split("/")[-1] == item.get("logpo2_finite", "0/1").split("/")[0]
            for item in mh_chains
            if item.get("exists")
        )
        if mh_chains
        else False,
        "rhat_status": rhat.get("rhat_status"),
        "rhat_max": rhat.get("rhat_max"),
        "rhat_gt_1_1_count": rhat.get("rhat_gt_1_1_count"),
    }
    detail = {
        "candidate": row,
        "manifest": manifest,
        "mode_run": mode_run,
        "mode_inspection": mode_inspection,
        "replay_run": replay_run,
        "replay_results": replay_results,
        "mh_run": mh_run,
        "mh_chains": mh_chains,
        "rhat": rhat,
    }
    (RUN / f"{candidate.short_name}_detail.json").write_text(
        json.dumps(detail, indent=2, default=json_default) + "\n",
        encoding="utf-8",
    )
    if mh_chains:
        write_tsv(
            RUN / f"{candidate.short_name}_mh_chain_summary.tsv",
            mh_chains,
            [
                "block",
                "chain_path",
                "exists",
                "x2_shape",
                "x2_finite",
                "logpo2_shape",
                "logpo2_finite",
                "logpo2_min",
                "logpo2_max",
                "logpo2_median",
                "acceptance_proxy_unique_rows",
            ],
        )
    return detail


def source_audit_rows() -> list[dict[str, Any]]:
    paths = [
        ("d75_mode_mod", D75_MODE_MOD),
        ("d75_mode", D75_MODE),
        ("d75_data", D75_DATA),
        ("d76_replay_mod", D76_REPLAY_MOD),
        ("d77_mh_mod", D77_MH_MOD),
    ]
    return [
        {"role": role, "path": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else ""}
        for role, path in paths
    ]


def classify_phase(details: list[dict[str, Any]]) -> str:
    rows = [item["candidate"] for item in details]
    if any(not row.get("finite_pd_covariance_gate") for row in rows):
        return "D82_CODE_MODE_COVARIANCE_GATE_BLOCKED"
    if any(not row.get("replay_results_mat_exists") for row in rows):
        return "D82_REPLAY_RESULTS_GATE_BLOCKED"
    if any(row.get("mh_chain_files_present") != "2/2" or not row.get("mh_all_chain_values_finite") for row in rows):
        return "D82_POSTERIOR_MECHANICS_GATE_BLOCKED"
    if any(row.get("rhat_status") != "computed" or float(row.get("rhat_max") or math.inf) > 1.1 for row in rows):
        return "D82_POSTERIOR_CONVERGENCE_NOT_ESTABLISHED"
    return "D82_TWO_CANDIDATE_POSTERIOR_MECHANICS_AND_SPLIT_RHAT_PASS_WITH_LIMITS"


def main() -> None:
    started = time.time()
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)

    audit_rows = source_audit_rows()
    write_tsv(SOURCE_AUDIT_TSV, audit_rows, ["role", "path", "exists", "sha256"])

    details = [run_candidate(candidate) for candidate in CANDIDATES]
    rows = [item["candidate"] for item in details]
    fields = list(rows[0].keys())
    write_tsv(SUMMARY_TSV, rows, fields)

    result = {
        "phase": "D82",
        "verdict": classify_phase(details),
        "elapsed_seconds": round(time.time() - started, 3),
        "source_audit": audit_rows,
        "candidate_rows": rows,
        "detail_files": [rel(RUN / f"{candidate.short_name}_detail.json") for candidate in CANDIDATES],
        "nonclaims": [
            "no_source_yaml_data_model_edit",
            "no_active_lamb_cbl_estimation_repair",
            "no_full_54_parameter_bgs_model",
            "no_unbounded_posterior_mcmc",
            "no_shock_counterfactual_runtime",
            "no_final_bgs_truth_claim",
            "no_qe_cbl_headline_claim",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, default=json_default))


if __name__ == "__main__":
    main()
