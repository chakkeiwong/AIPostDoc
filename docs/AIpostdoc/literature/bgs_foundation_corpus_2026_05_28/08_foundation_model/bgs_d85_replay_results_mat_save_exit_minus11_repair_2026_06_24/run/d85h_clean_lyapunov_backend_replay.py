#!/usr/bin/env python3
"""D85H clean package-local Lyapunov-backend replay artifacts."""

from __future__ import annotations

import csv
import json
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


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D76_DIR = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23"
D84_DIR = FOUNDATION / "bgs_d84_process_safe_paper_zero_cbl_repair_2026_06_24"

D76_REPLAY_MOD = D76_DIR / "local_inputs/d76_d75d_matchedH_replay.mod"
D76_MODE = D76_DIR / "local_inputs/d76_d75d_mode.mat"
D76_DATA = D76_DIR / "local_inputs/BGS_est_data_d76_copy.csv"

SUMMARY_TSV = RUN / "d85h_clean_lyapunov_backend_replay_summary.tsv"
RESULT_JSON = RUN / "d85h_clean_lyapunov_backend_replay_result.json"


@dataclass(frozen=True)
class Candidate:
    probe_id: str
    candidate_id: str
    source_mode: Path
    source_data: Path
    lamb_cbl: float
    zero_nu_cbl: bool
    zero_lagged_cbl: bool
    cova_compute: int
    varlist: str
    positive_control: bool


CANDIDATES = [
    Candidate(
        "d76pos",
        "D76_positive_anchor_clean_lyapunov_db",
        D76_MODE,
        D76_DATA,
        0.149,
        False,
        False,
        1,
        "",
        True,
    ),
    Candidate(
        "h2gdp0",
        "H2_total_incentive_zero_clean_lyapunov_db",
        D84_DIR / "local_inputs/d84h2zincentm/Output/d84h2zincentm_mode.mat",
        D84_DIR / "local_inputs/BGS_est_data_d84h2zincent.csv",
        0.0,
        True,
        False,
        0,
        "GDP",
        False,
    ),
    Candidate(
        "h3gdp0",
        "H3_full_bank_dynamics_zero_clean_lyapunov_db",
        D84_DIR / "local_inputs/d84h3zfullm/Output/d84h3zfullm_mode.mat",
        D84_DIR / "local_inputs/BGS_est_data_d84h3zfull.csv",
        0.0,
        True,
        True,
        0,
        "GDP",
        False,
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
    stderr_path.write_text((stderr or "") + ("\nD85H_PROCESS_GROUP_TIMEOUT\n" if timed_out else ""), encoding="utf-8")
    return {
        "returncode": rc,
        "seconds": round(time.time() - start, 3),
        "timed_out": timed_out,
        "killed_process_group": killed_group,
        "stdout_log": rel(stdout_path),
        "stderr_log": rel(stderr_path),
    }


def patch_lamb_cbl(text: str, candidate: Candidate) -> str:
    if candidate.positive_control:
        return text
    patched, count = re.subn(
        r"^lamb_cbl\s*=\s*[-+0-9.eE]+;[^\S\n]*(?://[^\n]*)?$",
        f"lamb_cbl = {candidate.lamb_cbl:.16g}; // D85H {candidate.candidate_id}",
        text,
        count=1,
        flags=re.M,
    )
    if count != 1:
        raise RuntimeError(f"expected one lamb_cbl assignment, found {count}")
    return patched


def patch_nu_cbl(text: str, candidate: Candidate) -> str:
    if not candidate.zero_nu_cbl:
        return text
    text, count1 = re.subn(
        r"^NU_CBL\s*=\s*betabar\*theta\*rho_cbl\*\(MU\*lamb_cbl\+OM\*R\)/\(1-betabar\*theta\*rho_cbl\*\(1\+MU\)\);[^\S\n]*(?://[^\n]*)?$",
        "NU_CBL = 0; // D85H paper-zero-effect hypothesis",
        text,
        count=1,
        flags=re.M,
    )
    text, count2 = re.subn(
        r"^([^\S\n]*)#DYN_NU_CBL\s*=\s*DYN_betabar\*theta\*rho_cbl\*\(DYN_MU\*lamb_cbl\+DYN_OM\*DYN_R\)/\(1-DYN_betabar\*theta\*rho_cbl\*\(1\+DYN_MU\)\);[^\S\n]*(?://[^\n]*)?$",
        r"\1#DYN_NU_CBL = 0; // D85H paper-zero-effect hypothesis",
        text,
        count=1,
        flags=re.M,
    )
    if count1 != 1 or count2 != 1:
        raise RuntimeError(f"expected NU_CBL patches, found {count1} and {count2}")
    return text


def patch_lagged_cbl(text: str, candidate: Candidate) -> str:
    if not candidate.zero_lagged_cbl:
        return text
    patched, count = re.subn(r"\+ \(DYN_R-DYN_RCBL\)/DYN_Y\*cbl\(-1\)", "+ 0*cbl(-1)", text, count=1)
    if count != 1:
        raise RuntimeError(f"expected one lagged CBL term, found {count}")
    return patched


def build_mod(candidate: Candidate, run_tag: str) -> tuple[str, Path]:
    stem = f"d85h{run_tag}_{candidate.probe_id}_db"
    data_name = f"BGS_est_data_{stem}.csv"
    mode_name = f"{stem}_mode"
    shutil.copy2(candidate.source_data, LOCAL / data_name)
    shutil.copy2(candidate.source_mode, LOCAL / f"{mode_name}.mat")
    text = D76_REPLAY_MOD.read_text(encoding="utf-8")
    text = patch_lamb_cbl(text, candidate)
    text = patch_nu_cbl(text, candidate)
    text = patch_lagged_cbl(text, candidate)
    suffix = f" {candidate.varlist}" if candidate.varlist else ""
    estimation = (
        f"estimation(mode_file='{mode_name}', datafile='{data_name}', first_obs=1, "
        f"nobs=187, mode_compute=0, mh_replic=0, mh_nblocks=1, mh_drop=0, "
        f"mh_jscale=0.05, cova_compute={candidate.cova_compute}, lik_init=1, "
        f"prefilter=0, sub_draws=0, nodisplay, nograph, nodiagnostic){suffix};"
    )
    text, count = re.subn(r"estimation\s*\(.*?\)\s*;", estimation, text, count=1, flags=re.S)
    if count != 1:
        raise RuntimeError(f"expected one estimation command, found {count}")
    header = (
        "// D85H clean documented Lyapunov-backend replay.\n"
        f"// stem = {stem}\n"
        f"// candidate_id = {candidate.candidate_id}\n"
        "// backend = lyapunov_db documented doubling backend.\n"
        "// Generated driver sets options_.lyapunov_db before estimation.\n"
        "// Fresh package-local artifacts only. No source YAML/data/model edits.\n"
        "// No posterior convergence, economic, shock, counterfactual, or final-truth claim.\n"
    )
    mod_path = LOCAL / f"{stem}.mod"
    mod_path.write_text(header + text, encoding="utf-8")
    return stem, mod_path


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
        raise RuntimeError("driver patch marker not found")
    text = text.replace(marker, patch, 1)
    driver_path.write_text(text, encoding="utf-8")
    return driver_path


def run_direct_driver(stem: str) -> dict[str, Any]:
    preprocessor = run_logged_process_group(
        ["/usr/bin/dynare-preprocessor", f"{stem}.mod", "notime"],
        f"d85h_{stem}_preprocessor",
        120,
        LOCAL,
    )
    driver_path = ""
    run: dict[str, Any] = {"returncode": "SKIPPED_PREPROCESSOR_FAILED", "seconds": "SKIPPED"}
    if preprocessor["returncode"] == 0:
        driver_path = rel(patch_driver(stem))
        code = (
            f"setenv('XDG_RUNTIME_DIR','/tmp/d85h-{stem}-runtime'); "
            "addpath('/usr/lib/dynare/matlab'); "
            "dynare_config(); "
            "save_default_options('-mat'); "
            f"{stem}.driver"
        )
        run = run_logged_process_group(
            ["/usr/bin/octave", "--no-gui", "--quiet", "--eval", code],
            f"d85h_{stem}_direct_driver",
            900,
            LOCAL,
        )
    return {
        "preprocessor_returncode": preprocessor["returncode"],
        "preprocessor_seconds": preprocessor["seconds"],
        "direct_returncode": run["returncode"],
        "direct_seconds": run["seconds"],
        "direct_timed_out": run.get("timed_out", False),
        "driver_path": driver_path,
        "stdout_log": run.get("stdout_log", ""),
        "stderr_log": run.get("stderr_log", ""),
    }


def fresh(path: Path, run_start: float) -> bool:
    return path.exists() and path.stat().st_mtime >= run_start - 1.0


def parse_text_value(text: str, pattern: str) -> float | str:
    match = re.search(pattern, text)
    return float(match.group(1)) if match else "MISSING_VALUE"


def inspect_results(path: Path, label: str, run_start: float) -> dict[str, Any]:
    out: dict[str, Any] = {
        "results_exists": path.exists(),
        "results_fresh": fresh(path, run_start),
        "results_mat": rel(path),
    }
    if not out["results_fresh"]:
        return out
    code = (
        f"load('{path}'); "
        "printf('H_DIM %dx%d\\n', rows(M_.H), columns(M_.H)); "
        "printf('H_FINITE %d/%d\\n', sum(isfinite(M_.H(:))), numel(M_.H)); "
        "printf('EST_NVX %d\\n', estim_params_.nvx); "
        "printf('EST_NVN %d\\n', estim_params_.nvn); "
        "printf('EST_NP %d\\n', estim_params_.np); "
        "names=cellstr(M_.param_names); "
        "for nm={'lamb_cbl','NU_CBL'}; "
        "idx=find(strcmp(names,nm{1})); "
        "if ~isempty(idx); printf('PARAM_%s %.17g\\n', nm{1}, M_.params(idx(1))); end; "
        "end;"
    )
    run = run_logged_process_group(["/usr/bin/octave", "--no-gui", "--quiet", "--eval", code], f"d85h_{label}_inspect_results", 120, ROOT)
    stdout_path = ROOT / run["stdout_log"]
    stdout = stdout_path.read_text(encoding="utf-8", errors="replace") if stdout_path.exists() else ""
    for line in stdout.splitlines():
        parts = line.strip().split(maxsplit=1)
        if len(parts) == 2:
            out[parts[0]] = parts[1]
    return out


def file_type(path: Path) -> str:
    if not path.exists():
        return "MISSING"
    run = run_logged_process_group(["file", str(path)], f"d85h_filetype_{path.stem}", 30, ROOT)
    stdout_path = ROOT / run["stdout_log"]
    return stdout_path.read_text(encoding="utf-8", errors="replace").strip() if stdout_path.exists() else ""


def run_probe(candidate: Candidate, run_tag: str) -> dict[str, Any]:
    run_start = time.time()
    stem, mod_path = build_mod(candidate, run_tag)
    run = run_direct_driver(stem)
    stdout_path = ROOT / run.get("stdout_log", "")
    stdout = stdout_path.read_text(encoding="utf-8", errors="replace") if stdout_path.exists() else ""
    output_dir = LOCAL / stem / "Output"
    params_path = output_dir / f"{stem}_params.mat"
    pindx_path = output_dir / f"{stem}_pindx.mat"
    results_path = output_dir / f"{stem}_results.mat"
    results = inspect_results(results_path, stem, run_start)
    output_files = sorted(path.name for path in output_dir.glob("*")) if output_dir.exists() else []
    row = {
        "probe": candidate.probe_id,
        "stem": stem,
        "candidate_id": candidate.candidate_id,
        "positive_control": candidate.positive_control,
        "backend": "lyapunov_db",
        "cova_compute": candidate.cova_compute,
        "varlist": candidate.varlist,
        "preprocessor_returncode": run["preprocessor_returncode"],
        "direct_returncode": run["direct_returncode"],
        "direct_seconds": run["direct_seconds"],
        "initial_log_posterior": parse_text_value(stdout, r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)"),
        "laplace_log_data_density": parse_text_value(stdout, r"Log data density \[Laplace approximation\]\s*(?:is|=)\s*([-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?)"),
        "total_computing_time_seen": "Total computing time" in stdout,
        "params_fresh": fresh(params_path, run_start),
        "pindx_fresh": fresh(pindx_path, run_start),
        "results_fresh": results["results_fresh"],
        "results_file_type": file_type(results_path),
        "H_DIM": results.get("H_DIM"),
        "H_FINITE": results.get("H_FINITE"),
        "EST_NVX": results.get("EST_NVX"),
        "EST_NVN": results.get("EST_NVN"),
        "EST_NP": results.get("EST_NP"),
        "PARAM_lamb_cbl": results.get("PARAM_lamb_cbl"),
        "PARAM_NU_CBL": results.get("PARAM_NU_CBL"),
        "output_files": ",".join(output_files),
        "mod_path": rel(mod_path),
        "driver_path": run.get("driver_path", ""),
        "results_mat": rel(results_path),
        "stdout_log": run.get("stdout_log", ""),
        "stderr_log": run.get("stderr_log", ""),
    }
    detail = {"row": row, "run": run, "results": results}
    (RUN / f"d85h_{stem}_detail.json").write_text(json.dumps(detail, indent=2, default=json_default) + "\n", encoding="utf-8")
    return detail


def gate_pass(row: dict[str, Any]) -> bool:
    return bool(
        row["direct_returncode"] == 0
        and row["results_fresh"]
        and "Matlab v5 mat-file" in str(row["results_file_type"])
        and row.get("EST_NVX") == "11"
        and row.get("EST_NVN") == "0"
        and row.get("EST_NP") == "34"
    )


def classify(rows: list[dict[str, Any]]) -> str:
    if all(gate_pass(row) for row in rows):
        return "D85H_CLEAN_LYAPUNOV_DB_REPLAY_RESULTS_GATE_PASS"
    return "D85H_CLEAN_LYAPUNOV_DB_REPLAY_BLOCKED"


def main() -> None:
    started = time.time()
    run_tag = time.strftime("%H%M%S")
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    details = [run_probe(candidate, run_tag) for candidate in CANDIDATES]
    rows = [detail["row"] for detail in details]
    write_tsv(SUMMARY_TSV, rows, list(rows[0].keys()))
    result = {
        "phase": "D85H",
        "verdict": classify(rows),
        "elapsed_seconds": round(time.time() - started, 3),
        "run_tag": run_tag,
        "summary_tsv": rel(SUMMARY_TSV),
        "details": details,
        "nonclaims": [
            "clean Lyapunov backend replay is an engineering artifact",
            "no posterior convergence",
            "no economic comparison",
            "no final BGS truth",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps({"verdict": result["verdict"], "elapsed_seconds": result["elapsed_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
