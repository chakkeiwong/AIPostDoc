#!/usr/bin/env python3
"""D84 process-safe repair diagnostics for BGS paper-zero CBL variants."""

from __future__ import annotations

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

D75_DIR = FOUNDATION / "bgs_d75_remaining_blocker_resolution_2026_06_23"
D76_DIR = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23"
D77_DIR = FOUNDATION / "bgs_d77_leading_d75d_candidate_consolidation_and_posterior_preflight_2026_06_23"
D83_DIR = FOUNDATION / "bgs_d83_d86_cbl_zero_effect_repair_and_final_audit_2026_06_23"

D75_MODE_MOD = D75_DIR / "local_inputs/d75d_joint.mod"
D75_MODE = D75_DIR / "local_inputs/d75d_joint/Output/d75d_joint_mode.mat"
D75_DATA = D75_DIR / "local_inputs/BGS_est_data_d75d_joint.csv"
D76_REPLAY_MOD = D76_DIR / "local_inputs/d76_d75d_matchedH_replay.mod"
D77_MH_MOD = D77_DIR / "local_inputs/d77_d75d_mh200.mod"
D76_RESULTS = D76_DIR / "local_inputs/d76_d75d_matchedH_replay/Output/d76_d75d_matchedH_replay_results.mat"

SUMMARY_TSV = RUN / "d84_process_safe_variant_summary.tsv"
RESULT_JSON = RUN / "d84_process_safe_result.json"
SOURCE_AUDIT_TSV = RUN / "d84_source_artifact_audit.tsv"
COEFFICIENT_TSV = RUN / "d84_positive_anchor_coefficient_accounting.tsv"


@dataclass(frozen=True)
class Variant:
    variant_id: str
    short_name: str
    interpretation: str
    lamb_cbl: float
    zero_nu_cbl: bool
    zero_lagged_networth_cbl: bool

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


VARIANTS = [
    Variant(
        variant_id="H2_total_incentive_zero",
        short_name="d84h2zincent",
        interpretation="set lamb_cbl=0 and NU_CBL=0, preserving lagged CBL net-worth cashflow",
        lamb_cbl=0.0,
        zero_nu_cbl=True,
        zero_lagged_networth_cbl=False,
    ),
    Variant(
        variant_id="H3_full_bank_dynamics_zero",
        short_name="d84h3zfull",
        interpretation="set lamb_cbl=0 and NU_CBL=0, and remove lagged CBL bank net-worth cashflow",
        lamb_cbl=0.0,
        zero_nu_cbl=True,
        zero_lagged_networth_cbl=True,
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
    seconds = time.time() - start
    rc = proc.returncode
    if timed_out and rc is None:
        rc = 124
    if timed_out and rc == 0:
        rc = 124
    stdout_path = LOGS / f"{label}_stdout.log"
    stderr_path = LOGS / f"{label}_stderr.log"
    stdout_path.write_text(stdout or "", encoding="utf-8")
    timeout_note = "\nD84_PROCESS_GROUP_TIMEOUT\n" if timed_out else ""
    stderr_path.write_text((stderr or "") + timeout_note, encoding="utf-8")
    return {
        "returncode": rc,
        "seconds": round(seconds, 3),
        "timed_out": timed_out,
        "killed_process_group": killed_group,
        "stdout_log": rel(stdout_path),
        "stderr_log": rel(stderr_path),
        "command": cmd,
    }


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


def source_audit_rows() -> list[dict[str, Any]]:
    paths = [
        ("d75_mode_mod", D75_MODE_MOD),
        ("d75_mode", D75_MODE),
        ("d75_data", D75_DATA),
        ("d76_replay_mod", D76_REPLAY_MOD),
        ("d76_results_mat", D76_RESULTS),
        ("d77_mh_mod", D77_MH_MOD),
        ("d83_final_report", D83_DIR / "final_report_d83_d86.md"),
        ("d83_h2_mod", D83_DIR / "local_inputs/d83h2zincentm.mod"),
        ("d83_h3_mod", D83_DIR / "local_inputs/d83h3zfullm.mod"),
    ]
    return [
        {"role": role, "path": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else ""}
        for role, path in paths
    ]


def patch_lamb_cbl_assignment(text: str, variant: Variant, context: str) -> str:
    replacement = f"lamb_cbl = {variant.lamb_cbl:.16g}; // D84 {context}: {variant.variant_id}"
    text, count = re.subn(
        r"^lamb_cbl\s*=\s*[-+0-9.eE]+;[^\S\n]*(?://[^\n]*)?$",
        replacement,
        text,
        count=1,
        flags=re.M,
    )
    if count != 1:
        raise RuntimeError(f"expected one lamb_cbl assignment, found {count}")
    return text


def patch_nu_cbl(text: str, variant: Variant) -> str:
    if not variant.zero_nu_cbl:
        return text
    text, count1 = re.subn(
        r"^NU_CBL\s*=\s*betabar\*theta\*rho_cbl\*\(MU\*lamb_cbl\+OM\*R\)/\(1-betabar\*theta\*rho_cbl\*\(1\+MU\)\);[^\S\n]*(?://[^\n]*)?$",
        "NU_CBL = 0; // D84 paper-zero-effect hypothesis: zero liquidity shadow value parameter",
        text,
        count=1,
        flags=re.M,
    )
    text, count2 = re.subn(
        r"^([^\S\n]*)#DYN_NU_CBL\s*=\s*DYN_betabar\*theta\*rho_cbl\*\(DYN_MU\*lamb_cbl\+DYN_OM\*DYN_R\)/\(1-DYN_betabar\*theta\*rho_cbl\*\(1\+DYN_MU\)\);[^\S\n]*(?://[^\n]*)?$",
        r"\1#DYN_NU_CBL = 0; // D84 paper-zero-effect hypothesis: zero model-local CBL shadow value",
        text,
        count=1,
        flags=re.M,
    )
    if count1 != 1 or count2 != 1:
        raise RuntimeError(f"expected one NU_CBL assignment and one macro, found {count1} and {count2}")
    return text


def patch_lagged_networth_cbl(text: str, variant: Variant) -> str:
    if not variant.zero_lagged_networth_cbl:
        return text
    text, count = re.subn(
        r"\+ \(DYN_R-DYN_RCBL\)/DYN_Y\*cbl\(-1\)",
        "+ 0*cbl(-1)",
        text,
        count=1,
    )
    if count != 1:
        raise RuntimeError(f"expected one lagged CBL net-worth term, found {count}")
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


def apply_variant_patches(text: str, variant: Variant, context: str) -> str:
    text = patch_lamb_cbl_assignment(text, variant, context)
    text = patch_nu_cbl(text, variant)
    text = patch_lagged_networth_cbl(text, variant)
    return text


def write_mod(path: Path, text: str, variant: Variant, stage: str) -> None:
    header = (
        f"// D84 {stage} package-local CBL paper-zero variant.\n"
        f"// variant_id = {variant.variant_id}\n"
        f"// interpretation = {variant.interpretation}\n"
        f"// lamb_cbl = {variant.lamb_cbl:.16g}\n"
        f"// zero_nu_cbl = {variant.zero_nu_cbl}\n"
        f"// zero_lagged_networth_cbl = {variant.zero_lagged_networth_cbl}\n"
        "// Source YAML/data/model files are not edited. No final BGS truth claim.\n"
    )
    path.write_text(header + text, encoding="utf-8")


def preflight_generated_mod(path: Path, variant: Variant) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    nu_lines = [idx + 1 for idx, line in enumerate(lines) if re.match(r"\s*NU_CBL\s*=", line)]
    x_lines = [idx + 1 for idx, line in enumerate(lines) if re.match(r"\s*x_bar\s*=", line)]
    dyn_nu_lines = [idx + 1 for idx, line in enumerate(lines) if re.match(r"\s*#DYN_NU_CBL\s*=", line)]
    dyn_x_lines = [idx + 1 for idx, line in enumerate(lines) if re.match(r"\s*#DYN_x_bar\s*=", line)]
    result: dict[str, Any] = {
        "path": rel(path),
        "nu_cbl_assignment_lines": nu_lines,
        "x_bar_assignment_lines": x_lines,
        "dyn_nu_cbl_assignment_lines": dyn_nu_lines,
        "dyn_x_bar_assignment_lines": dyn_x_lines,
        "contains_collapsed_nu_xbar": "parameterx_bar" in text or "hypothesisx_bar" in text,
        "contains_collapsed_dyn_nu_xbar": "hypothesis#DYN_x_bar" in text,
        "lagged_cbl_networth_removed": "+ 0*cbl(-1)" in text,
        "lagged_cbl_networth_active": "(DYN_R-DYN_RCBL)/DYN_Y*cbl(-1)" in text,
    }
    checks = [
        len(nu_lines) == 1,
        len(x_lines) == 1,
        len(dyn_nu_lines) == 1,
        len(dyn_x_lines) == 1,
        not result["contains_collapsed_nu_xbar"],
        not result["contains_collapsed_dyn_nu_xbar"],
    ]
    if variant.zero_lagged_networth_cbl:
        checks.append(result["lagged_cbl_networth_removed"] and not result["lagged_cbl_networth_active"])
    else:
        checks.append(result["lagged_cbl_networth_active"] and not result["lagged_cbl_networth_removed"])
    result["preflight_pass"] = bool(all(checks))
    return result


def build_variant_files(variant: Variant) -> dict[str, Any]:
    data_path = LOCAL / variant.data_name
    shutil.copy2(D75_DATA, data_path)

    mode_start = LOCAL / f"{variant.mode_variant}_start_mode.mat"
    shutil.copy2(D75_MODE, mode_start)

    mode_text = D75_MODE_MOD.read_text(encoding="utf-8")
    mode_text = apply_variant_patches(mode_text, variant, "mode-covariance")
    mode_text = patch_estimation(
        mode_text,
        mode_file_stem=f"{variant.mode_variant}_start_mode",
        datafile=variant.data_name,
        mode_compute=4,
        mh_replic=0,
        mh_nblocks=1,
    )
    mode_mod = LOCAL / f"{variant.mode_variant}.mod"
    write_mod(mode_mod, mode_text, variant, "mode-covariance")

    replay_text = D76_REPLAY_MOD.read_text(encoding="utf-8")
    replay_text = apply_variant_patches(replay_text, variant, "matched-H replay")
    replay_text = patch_estimation(
        replay_text,
        mode_file_stem=f"{variant.replay_variant}_mode",
        datafile=variant.data_name,
        mode_compute=0,
        mh_replic=0,
        mh_nblocks=1,
    )
    replay_mod = LOCAL / f"{variant.replay_variant}.mod"
    write_mod(replay_mod, replay_text, variant, "matched-H replay")

    mh_text = D77_MH_MOD.read_text(encoding="utf-8")
    mh_text = apply_variant_patches(mh_text, variant, "MH mechanics")
    mh_text = patch_estimation(
        mh_text,
        mode_file_stem=f"{variant.mh_variant}_mode",
        datafile=variant.data_name,
        mode_compute=0,
        mh_replic=200,
        mh_nblocks=1,
    )
    mh_mod = LOCAL / f"{variant.mh_variant}.mod"
    write_mod(mh_mod, mh_text, variant, "MH200 mechanics")

    preflight = {
        "mode": preflight_generated_mod(mode_mod, variant),
        "replay": preflight_generated_mod(replay_mod, variant),
        "mh": preflight_generated_mod(mh_mod, variant),
    }
    manifest = {
        "variant_id": variant.variant_id,
        "interpretation": variant.interpretation,
        "lamb_cbl": variant.lamb_cbl,
        "zero_nu_cbl": variant.zero_nu_cbl,
        "zero_lagged_networth_cbl": variant.zero_lagged_networth_cbl,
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
        "preflight": preflight,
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
    (RUN / f"{variant.short_name}_manifest.json").write_text(
        json.dumps(manifest, indent=2, default=json_default) + "\n",
        encoding="utf-8",
    )
    return manifest


def run_dynare_mod(variant_name: str, timeout_seconds: int) -> dict[str, Any]:
    parser = run_logged_process_group(
        ["/usr/bin/dynare-preprocessor", f"{variant_name}.mod", "onlyjson", "json=parse", "notime"],
        f"{variant_name}_parser",
        90,
        LOCAL,
    )
    dynare: dict[str, Any] = {"returncode": "SKIPPED_PARSER_FAILED", "seconds": "SKIPPED"}
    if parser["returncode"] == 0:
        dynare = run_logged_process_group(
            [
                "/usr/bin/octave",
                "--no-gui",
                "--quiet",
                "--eval",
                (
                    f"setenv('XDG_RUNTIME_DIR','/tmp/{variant_name}-runtime'); "
                    "addpath('/usr/lib/dynare/matlab'); "
                    f"dynare {variant_name}.mod noclearall nograph nointeractive"
                ),
            ],
            f"{variant_name}_dynare",
            timeout_seconds,
            LOCAL,
        )
    return {
        "parser_returncode": parser["returncode"],
        "parser_seconds": parser["seconds"],
        "parser_timed_out": parser["timed_out"],
        "parser_stdout_log": parser["stdout_log"],
        "parser_stderr_log": parser["stderr_log"],
        "dynare_returncode": dynare["returncode"],
        "dynare_seconds": dynare["seconds"],
        "dynare_timed_out": dynare.get("timed_out", False),
        "dynare_killed_process_group": dynare.get("killed_process_group", False),
        "dynare_stdout_log": dynare.get("stdout_log", ""),
        "dynare_stderr_log": dynare.get("stderr_log", ""),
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


def parse_log_value(log_path: Path, pattern: str) -> float | str:
    if not log_path.exists():
        return "MISSING_LOG"
    text = log_path.read_text(encoding="utf-8", errors="replace")
    match = re.search(pattern, text)
    return float(match.group(1)) if match else "MISSING_VALUE"


def classify_stderr(stderr_log: str) -> str:
    path = ROOT / stderr_log if stderr_log else Path("")
    if not path.exists():
        return "MISSING_STDERR"
    text = path.read_text(encoding="utf-8", errors="replace")
    if "D84_PROCESS_GROUP_TIMEOUT" in text:
        return "process_group_timeout"
    if "Some of the parameters have no value (x_bar)" in text:
        return "x_bar_uninitialized"
    if "fatal: caught signal Terminated" in text:
        return "terminated_signal"
    if "ERROR" in text or "error:" in text:
        return "stderr_error"
    if text.strip():
        return "warnings_only"
    return "empty"


def inspect_results_mat(variant_name: str) -> dict[str, Any]:
    mat_path = LOCAL / variant_name / "Output" / f"{variant_name}_results.mat"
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
        "for nm={'lamb_cbl','NU_CBL','R','RCBL','Y'}; idx=find(strcmp(names,nm{1})); "
        "if ~isempty(idx); printf('PARAM_%s %.17g\\n', nm{1}, M_.params(idx(1))); end; end; "
        "idx1=find(strcmp(names,'lamb_cbl')); idx2=find(strcmp(names,'NU_CBL')); "
        "if ~isempty(idx1) && ~isempty(idx2); printf('PARAM_lamb_plus_NU_CBL %.17g\\n', M_.params(idx1(1))+M_.params(idx2(1))); end; "
        "idxr=find(strcmp(names,'R')); idxrc=find(strcmp(names,'RCBL')); idxy=find(strcmp(names,'Y')); "
        "if ~isempty(idxr) && ~isempty(idxrc) && ~isempty(idxy); printf('PARAM_lagged_cbl_networth_coeff %.17g\\n', (M_.params(idxr(1))-M_.params(idxrc(1)))/M_.params(idxy(1))); end;"
    )
    run = run_logged_process_group(["/usr/bin/octave", "--no-gui", "--quiet", "--eval", code], f"{variant_name}_inspect_results", 120, ROOT)
    stdout_path = ROOT / run["stdout_log"]
    stdout = stdout_path.read_text(encoding="utf-8", errors="replace") if stdout_path.exists() else ""
    out["inspect_returncode"] = run["returncode"]
    out["inspect_seconds"] = run["seconds"]
    for line in stdout.splitlines():
        parts = line.strip().split(maxsplit=1)
        if len(parts) == 2:
            out[parts[0]] = parts[1]
    return out


def chain_file_info(variant_name: str) -> dict[str, Any]:
    path = LOCAL / variant_name / "metropolis" / f"{variant_name}_mh1_blck1.mat"
    row: dict[str, Any] = {"chain_path": rel(path), "exists": path.exists()}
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
    return row


def positive_anchor_coefficients() -> dict[str, Any]:
    row: dict[str, Any] = {
        "source": rel(D76_RESULTS),
        "exists": D76_RESULTS.exists(),
        "interpretation": "D76 positive-anchor coefficient accounting",
    }
    if not D76_RESULTS.exists():
        return row
    code = (
        f"load('{D76_RESULTS}'); "
        "names=cellstr(M_.param_names); "
        "for nm={'lamb_cbl','NU_CBL','R','RCBL','Y'}; idx=find(strcmp(names,nm{1})); "
        "if ~isempty(idx); printf('%s %.17g\\n', nm{1}, M_.params(idx(1))); end; end; "
        "idx1=find(strcmp(names,'lamb_cbl')); idx2=find(strcmp(names,'NU_CBL')); "
        "if ~isempty(idx1) && ~isempty(idx2); printf('lamb_plus_NU_CBL %.17g\\n', M_.params(idx1(1))+M_.params(idx2(1))); end; "
        "idxr=find(strcmp(names,'R')); idxrc=find(strcmp(names,'RCBL')); idxy=find(strcmp(names,'Y')); "
        "if ~isempty(idxr) && ~isempty(idxrc) && ~isempty(idxy); printf('lagged_cbl_networth_coeff %.17g\\n', (M_.params(idxr(1))-M_.params(idxrc(1)))/M_.params(idxy(1))); end;"
    )
    run = run_logged_process_group(["/usr/bin/octave", "--no-gui", "--quiet", "--eval", code], "d84_d76_positive_anchor_coefficients", 120, ROOT)
    stdout_path = ROOT / run["stdout_log"]
    stdout = stdout_path.read_text(encoding="utf-8", errors="replace") if stdout_path.exists() else ""
    row["inspect_returncode"] = run["returncode"]
    row["inspect_seconds"] = run["seconds"]
    for line in stdout.splitlines():
        parts = line.strip().split(maxsplit=1)
        if len(parts) == 2:
            row[parts[0]] = parts[1]
    return row


def write_node_card(variant: Variant, manifest: dict[str, Any]) -> None:
    status = "preflight_pass" if all(stage["preflight_pass"] for stage in manifest["preflight"].values()) else "preflight_blocked"
    text = f"""# D84 Node: {variant.variant_id}

Status: {status}

Interpretation: {variant.interpretation}

Source-backed delta:

- `lamb_cbl = 0`
- `NU_CBL = 0`
- lagged CBL net-worth cashflow removed: `{variant.zero_lagged_networth_cbl}`

Evidence boundary:

- This is package-local code generated from D75-D/D76/D77.
- Source YAML/data/model files are not edited.
- Passing this node can only promote a code/mechanics frontier, not final BGS truth.

Generated artifacts:

- mode `.mod`: `{manifest['mode_mod']}`
- replay `.mod`: `{manifest['replay_mod']}`
- MH `.mod`: `{manifest['mh_mod']}`
"""
    (NODE_CARDS / f"d84_node_{variant.short_name}.md").write_text(text, encoding="utf-8")


def run_variant(variant: Variant) -> dict[str, Any]:
    manifest = build_variant_files(variant)
    write_node_card(variant, manifest)
    preflight_pass = all(stage["preflight_pass"] for stage in manifest["preflight"].values())

    mode_run: dict[str, Any] = {"status": "SKIPPED_PREFLIGHT_FAILED"}
    mode_inspection: dict[str, Any] = {"mode_file_exists": False, "finite_pd_covariance_gate": False}
    replay_run: dict[str, Any] = {"status": "SKIPPED_MODE_GATE_FAILED"}
    replay_results: dict[str, Any] = {"results_mat_exists": False}
    mh_run: dict[str, Any] = {"status": "SKIPPED_REPLAY_GATE_FAILED"}
    mh_chain: dict[str, Any] = {"exists": False}

    if preflight_pass:
        mode_run = run_dynare_mod(variant.mode_variant, 2400)
        mode_path = LOCAL / variant.mode_variant / "Output" / f"{variant.mode_variant}_mode.mat"
        mode_inspection = inspect_mode(mode_path)
        (RUN / f"{variant.short_name}_mode_inspection.json").write_text(
            json.dumps(mode_inspection, indent=2, default=json_default) + "\n",
            encoding="utf-8",
        )

    if mode_inspection.get("finite_pd_covariance_gate"):
        replay_mode = LOCAL / f"{variant.replay_variant}_mode.mat"
        shutil.copy2(LOCAL / variant.mode_variant / "Output" / f"{variant.mode_variant}_mode.mat", replay_mode)
        replay_run = run_dynare_mod(variant.replay_variant, 1200)
        replay_results = inspect_results_mat(variant.replay_variant)

    if replay_results.get("results_mat_exists"):
        mh_mode = LOCAL / f"{variant.mh_variant}_mode.mat"
        shutil.copy2(LOCAL / variant.mode_variant / "Output" / f"{variant.mode_variant}_mode.mat", mh_mode)
        mh_run = run_dynare_mod(variant.mh_variant, 1800)
        mh_chain = chain_file_info(variant.mh_variant)

    log_mode = LOCAL / f"{variant.mode_variant}.log"
    log_replay = LOCAL / f"{variant.replay_variant}.log"
    row = {
        "variant_id": variant.variant_id,
        "interpretation": variant.interpretation,
        "lamb_cbl": variant.lamb_cbl,
        "zero_nu_cbl": variant.zero_nu_cbl,
        "zero_lagged_networth_cbl": variant.zero_lagged_networth_cbl,
        "preflight_pass": preflight_pass,
        "mode_variant": variant.mode_variant,
        "mode_parser_returncode": mode_run.get("parser_returncode"),
        "mode_dynare_returncode": mode_run.get("dynare_returncode"),
        "mode_dynare_timed_out": mode_run.get("dynare_timed_out"),
        "mode_dynare_killed_process_group": mode_run.get("dynare_killed_process_group"),
        "mode_seconds": mode_run.get("dynare_seconds"),
        "mode_stderr_class": classify_stderr(mode_run.get("dynare_stderr_log", "")),
        "mode_file_exists": mode_inspection.get("mode_file_exists"),
        "finite_pd_covariance_gate": mode_inspection.get("finite_pd_covariance_gate"),
        "mode_parameter_count": mode_inspection.get("parameter_count"),
        "mode_fval": mode_inspection.get("fval"),
        "mode_hh_finite": mode_inspection.get("hh_finite"),
        "mode_hh_cholesky": mode_inspection.get("hh_cholesky"),
        "mode_initial_objective_printed": parse_log_value(log_mode, r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)"),
        "mode_final_minus_log_posterior": parse_log_value(log_mode, r"Final value of minus the log posterior \(or likelihood\):\s*([-+0-9.eE]+)"),
        "replay_variant": variant.replay_variant,
        "replay_parser_returncode": replay_run.get("parser_returncode"),
        "replay_dynare_returncode": replay_run.get("dynare_returncode"),
        "replay_dynare_timed_out": replay_run.get("dynare_timed_out"),
        "replay_seconds": replay_run.get("dynare_seconds"),
        "replay_stderr_class": classify_stderr(replay_run.get("dynare_stderr_log", "")),
        "replay_results_mat_exists": replay_results.get("results_mat_exists"),
        "replay_initial_objective_printed": parse_log_value(log_replay, r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)"),
        "replay_laplace_log_data_density": parse_log_value(log_replay, r"Log data density \[Laplace approximation\]\s*=\s*([-+0-9.eE]+)"),
        "replay_H_DIM": replay_results.get("H_DIM"),
        "replay_PARAM_lamb_cbl": replay_results.get("PARAM_lamb_cbl"),
        "replay_PARAM_NU_CBL": replay_results.get("PARAM_NU_CBL"),
        "replay_PARAM_lamb_plus_NU_CBL": replay_results.get("PARAM_lamb_plus_NU_CBL"),
        "replay_PARAM_lagged_cbl_networth_coeff": replay_results.get("PARAM_lagged_cbl_networth_coeff"),
        "mh_variant": variant.mh_variant,
        "mh_parser_returncode": mh_run.get("parser_returncode"),
        "mh_dynare_returncode": mh_run.get("dynare_returncode"),
        "mh_dynare_timed_out": mh_run.get("dynare_timed_out"),
        "mh_seconds": mh_run.get("dynare_seconds"),
        "mh_chain_exists": mh_chain.get("exists"),
        "mh_x2_finite": mh_chain.get("x2_finite"),
        "mh_logpo2_finite": mh_chain.get("logpo2_finite"),
        "mh_logpo2_min": mh_chain.get("logpo2_min"),
        "mh_logpo2_max": mh_chain.get("logpo2_max"),
        "mh_acceptance_proxy_unique_rows": mh_chain.get("acceptance_proxy_unique_rows"),
    }
    detail = {
        "variant": row,
        "manifest": manifest,
        "mode_run": mode_run,
        "mode_inspection": mode_inspection,
        "replay_run": replay_run,
        "replay_results": replay_results,
        "mh_run": mh_run,
        "mh_chain": mh_chain,
    }
    (RUN / f"{variant.short_name}_detail.json").write_text(
        json.dumps(detail, indent=2, default=json_default) + "\n",
        encoding="utf-8",
    )
    return detail


def classify(rows: list[dict[str, Any]]) -> str:
    if any(row.get("replay_results_mat_exists") and row.get("mh_chain_exists") for row in rows):
        return "D84_PAPER_ZERO_CODE_GATE_PASS_POSTERIOR_FRONTIER_READY"
    if any(row.get("finite_pd_covariance_gate") for row in rows):
        return "D84_PAPER_ZERO_MODE_PASS_REPLAY_BLOCKED_EXACT"
    if any(row.get("preflight_pass") for row in rows):
        return "D84_PAPER_ZERO_MODE_OR_COVARIANCE_BLOCKED_EXACT"
    return "D84_PROCESS_CONTROL_REPAIR_ONLY_MODEL_BLOCKER_REMAINS"


def main() -> None:
    started = time.time()
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)

    audit_rows = source_audit_rows()
    write_tsv(SOURCE_AUDIT_TSV, audit_rows, ["role", "path", "exists", "sha256"])

    coeff_row = positive_anchor_coefficients()
    write_tsv(
        COEFFICIENT_TSV,
        [coeff_row],
        [
            "source",
            "exists",
            "interpretation",
            "inspect_returncode",
            "inspect_seconds",
            "lamb_cbl",
            "NU_CBL",
            "lamb_plus_NU_CBL",
            "lagged_cbl_networth_coeff",
        ],
    )

    details = [run_variant(variant) for variant in VARIANTS]
    rows = [detail["variant"] for detail in details]
    write_tsv(SUMMARY_TSV, rows, list(rows[0].keys()))

    result = {
        "phase": "D84",
        "verdict": classify(rows),
        "elapsed_seconds": round(time.time() - started, 3),
        "source_audit": audit_rows,
        "positive_anchor_coefficients": coeff_row,
        "summary_tsv": rel(SUMMARY_TSV),
        "details": details,
        "nonclaims": [
            "no final BGS truth",
            "no posterior convergence",
            "no economic comparison",
            "no shock or counterfactual readiness",
            "no overall project completion",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps({"verdict": result["verdict"], "elapsed_seconds": result["elapsed_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
