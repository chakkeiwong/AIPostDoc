#!/usr/bin/env python3
"""D85B smoother-localization probes for D85 replay exit -11."""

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

SUMMARY_TSV = RUN / "d85b_smoother_localization_summary.tsv"
RESULT_JSON = RUN / "d85b_smoother_localization_result.json"

OBSERVED_VARLIST = "GDP Cons Inv Lab Infl Wage FFR CB_Bonds_10Y CBL CB_Loans GZSpread"


@dataclass(frozen=True)
class Candidate:
    candidate_id: str
    short: str
    source_mode: Path
    source_data: Path
    zero_lagged_networth_cbl: bool
    interpretation: str


@dataclass(frozen=True)
class Probe:
    probe_id: str
    candidate: Candidate
    cova_compute: int
    varlist: str
    purpose: str

    @property
    def name(self) -> str:
        return f"d85b{self.candidate.short}{self.probe_id}"


CANDIDATES = [
    Candidate(
        "H2_total_incentive_zero",
        "h2",
        D84_DIR / "local_inputs/d84h2zincentm/Output/d84h2zincentm_mode.mat",
        D84_DIR / "local_inputs/BGS_est_data_d84h2zincent.csv",
        False,
        "lamb_cbl=0 and NU_CBL=0, retaining lagged CBL bank net-worth cashflow",
    ),
    Candidate(
        "H3_full_bank_dynamics_zero",
        "h3",
        D84_DIR / "local_inputs/d84h3zfullm/Output/d84h3zfullm_mode.mat",
        D84_DIR / "local_inputs/BGS_est_data_d84h3zfull.csv",
        True,
        "lamb_cbl=0 and NU_CBL=0, removing lagged CBL bank net-worth cashflow",
    ),
]

PROBES = [
    Probe("obs", CANDIDATES[0], 1, OBSERVED_VARLIST, "explicit observed-variable smoother list with covariance"),
    Probe("obs", CANDIDATES[1], 1, OBSERVED_VARLIST, "explicit observed-variable smoother list with covariance"),
    Probe("obs0", CANDIDATES[0], 0, OBSERVED_VARLIST, "explicit observed-variable smoother list without covariance"),
    Probe("obs0", CANDIDATES[1], 0, OBSERVED_VARLIST, "explicit observed-variable smoother list without covariance"),
    Probe("gdp0", CANDIDATES[0], 0, "GDP", "minimal single observed variable smoother list without covariance"),
    Probe("gdp0", CANDIDATES[1], 0, "GDP", "minimal single observed variable smoother list without covariance"),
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
    stderr_path.write_text((stderr or "") + ("\nD85B_PROCESS_GROUP_TIMEOUT\n" if timed_out else ""), encoding="utf-8")
    return {
        "returncode": rc,
        "seconds": round(time.time() - start, 3),
        "timed_out": timed_out,
        "killed_process_group": killed_group,
        "stdout_log": rel(stdout_path),
        "stderr_log": rel(stderr_path),
    }


def patch_lamb_cbl_assignment(text: str, probe: Probe) -> str:
    replacement = f"lamb_cbl = 0; // D85B {probe.purpose}: {probe.candidate.candidate_id}"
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


def patch_nu_cbl(text: str) -> str:
    text, count1 = re.subn(
        r"^NU_CBL\s*=\s*betabar\*theta\*rho_cbl\*\(MU\*lamb_cbl\+OM\*R\)/\(1-betabar\*theta\*rho_cbl\*\(1\+MU\)\);[^\S\n]*(?://[^\n]*)?$",
        "NU_CBL = 0; // D85B paper-zero-effect hypothesis",
        text,
        count=1,
        flags=re.M,
    )
    text, count2 = re.subn(
        r"^([^\S\n]*)#DYN_NU_CBL\s*=\s*DYN_betabar\*theta\*rho_cbl\*\(DYN_MU\*lamb_cbl\+DYN_OM\*DYN_R\)/\(1-DYN_betabar\*theta\*rho_cbl\*\(1\+DYN_MU\)\);[^\S\n]*(?://[^\n]*)?$",
        r"\1#DYN_NU_CBL = 0; // D85B paper-zero-effect hypothesis",
        text,
        count=1,
        flags=re.M,
    )
    if count1 != 1 or count2 != 1:
        raise RuntimeError(f"expected one NU_CBL assignment and one macro, found {count1} and {count2}")
    return text


def patch_lagged_networth_cbl(text: str, probe: Probe) -> str:
    if not probe.candidate.zero_lagged_networth_cbl:
        return text
    text, count = re.subn(r"\+ \(DYN_R-DYN_RCBL\)/DYN_Y\*cbl\(-1\)", "+ 0*cbl(-1)", text, count=1)
    if count != 1:
        raise RuntimeError(f"expected one lagged CBL net-worth term, found {count}")
    return text


def build_mod(probe: Probe) -> Path:
    data_path = LOCAL / f"BGS_est_data_{probe.name}.csv"
    mode_path = LOCAL / f"{probe.name}_mode.mat"
    shutil.copy2(probe.candidate.source_data, data_path)
    shutil.copy2(probe.candidate.source_mode, mode_path)
    text = D76_REPLAY_MOD.read_text(encoding="utf-8")
    text = patch_lamb_cbl_assignment(text, probe)
    text = patch_nu_cbl(text)
    text = patch_lagged_networth_cbl(text, probe)
    command = (
        f"disp('D85B_PRE_ESTIMATION_MARKER_REACHED {probe.name}');\n"
        f"estimation(mode_file='{probe.name}_mode', datafile='{data_path.name}', "
        f"first_obs=1, nobs=187, mode_compute=0, mh_replic=0, mh_nblocks=1, "
        f"mh_drop=0, mh_jscale=0.05, cova_compute={probe.cova_compute}, lik_init=1, "
        f"prefilter=0, sub_draws=0, nodisplay, nograph, nodiagnostic) {probe.varlist};\n"
        f"disp('D85B_POST_ESTIMATION_MARKER_REACHED {probe.name}');\n"
        f"save('{probe.name}_post_state.mat', 'M_', 'oo_', 'estim_params_', 'options_');\n"
        f"disp('D85B_POST_SAVE_MARKER_REACHED {probe.name}');"
    )
    text, count = re.subn(r"estimation\s*\(.*?\)\s*;", command, text, count=1, flags=re.S)
    if count != 1:
        raise RuntimeError(f"expected one estimation command, found {count}")
    header = (
        "// D85B smoother-localization probe.\n"
        f"// probe = {probe.name}\n"
        f"// candidate_id = {probe.candidate.candidate_id}\n"
        f"// purpose = {probe.purpose}\n"
        f"// varlist = {probe.varlist}\n"
        "// Source YAML/data/model files are not edited. No posterior/economic claim.\n"
    )
    path = LOCAL / f"{probe.name}.mod"
    path.write_text(header + text, encoding="utf-8")
    return path


def run_dynare_mod(name: str) -> dict[str, Any]:
    parser = run_logged_process_group(
        ["/usr/bin/dynare-preprocessor", f"{name}.mod", "onlyjson", "json=parse", "notime"],
        f"{name}_parser",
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
                    f"setenv('XDG_RUNTIME_DIR','/tmp/{name}-runtime'); "
                    "addpath('/usr/lib/dynare/matlab'); "
                    f"dynare {name}.mod noclearall nograph nointeractive"
                ),
            ],
            f"{name}_dynare",
            900,
            LOCAL,
        )
    return {
        "parser_returncode": parser["returncode"],
        "parser_seconds": parser["seconds"],
        "dynare_returncode": dynare["returncode"],
        "dynare_seconds": dynare["seconds"],
        "dynare_timed_out": dynare.get("timed_out", False),
        "stdout_log": dynare.get("stdout_log", ""),
        "stderr_log": dynare.get("stderr_log", ""),
    }


def inspect_results_mat(path: Path, label: str) -> dict[str, Any]:
    out: dict[str, Any] = {"results_mat": rel(path), "results_mat_exists": path.exists()}
    if not path.exists():
        return out
    code = (
        f"load('{path}'); "
        "printf('HAS_M %d\\n', exist('M_','var')); printf('HAS_OO %d\\n', exist('oo_','var')); "
        "printf('HAS_ESTIM_PARAMS %d\\n', exist('estim_params_','var')); "
        "if exist('M_','var') && isfield(M_, 'H'); printf('H_DIM %dx%d\\n', rows(M_.H), columns(M_.H)); printf('H_FINITE %d/%d\\n', sum(isfinite(M_.H(:))), numel(M_.H)); end; "
        "if exist('estim_params_','var'); printf('EST_NVX %d\\n', estim_params_.nvx); printf('EST_NVN %d\\n', estim_params_.nvn); printf('EST_NP %d\\n', estim_params_.np); end; "
        "if exist('M_','var'); names=cellstr(M_.param_names); for nm={'lamb_cbl','NU_CBL'}; idx=find(strcmp(names,nm{1})); if ~isempty(idx); printf('PARAM_%s %.17g\\n', nm{1}, M_.params(idx(1))); end; end; end;"
    )
    run = run_logged_process_group(["/usr/bin/octave", "--no-gui", "--quiet", "--eval", code], f"{label}_inspect_results", 120, ROOT)
    stdout_path = ROOT / run["stdout_log"]
    stdout = stdout_path.read_text(encoding="utf-8", errors="replace") if stdout_path.exists() else ""
    out["inspect_returncode"] = run["returncode"]
    for line in stdout.splitlines():
        parts = line.strip().split(maxsplit=1)
        if len(parts) == 2:
            out[parts[0]] = parts[1]
    h_ok = out.get("H_DIM") == "11x11" and out.get("H_FINITE") == "121/121"
    dim_ok = out.get("EST_NVX") == "11" and out.get("EST_NVN") == "0" and out.get("EST_NP") == "34"
    cbl_ok = out.get("PARAM_lamb_cbl") in {"0", "0.0", "0."} and out.get("PARAM_NU_CBL") in {"0", "0.0", "0."}
    out["standard_results_gate"] = "PASS" if h_ok and dim_ok and cbl_ok else "BLOCK"
    return out


def parse_text_value(text: str, pattern: str) -> float | str:
    match = re.search(pattern, text)
    return float(match.group(1)) if match else "MISSING_VALUE"


def run_probe(probe: Probe) -> dict[str, Any]:
    mod_path = build_mod(probe)
    run = run_dynare_mod(probe.name)
    stdout_path = ROOT / run.get("stdout_log", "")
    stdout = stdout_path.read_text(encoding="utf-8", errors="replace") if stdout_path.exists() else ""
    results_path = LOCAL / probe.name / "Output" / f"{probe.name}_results.mat"
    results = inspect_results_mat(results_path, probe.name)
    output_dir = LOCAL / probe.name / "Output"
    output_files = sorted(path.name for path in output_dir.glob("*")) if output_dir.exists() else []
    row = {
        "probe": probe.name,
        "candidate_id": probe.candidate.candidate_id,
        "cova_compute": probe.cova_compute,
        "varlist": probe.varlist,
        "parser_returncode": run["parser_returncode"],
        "dynare_returncode": run["dynare_returncode"],
        "dynare_seconds": run["dynare_seconds"],
        "initial_log_posterior": parse_text_value(stdout, r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)"),
        "laplace_log_data_density": parse_text_value(stdout, r"Log data density \[Laplace approximation\]\s*(?:is|=)\s*([-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?)"),
        "no_varlist_warning_seen": "You did not declare endogenous variables" in stdout,
        "pre_estimation_marker": "D85B_PRE_ESTIMATION_MARKER_REACHED" in stdout,
        "post_estimation_marker": "D85B_POST_ESTIMATION_MARKER_REACHED" in stdout,
        "post_save_marker": "D85B_POST_SAVE_MARKER_REACHED" in stdout,
        "total_computing_time_seen": "Total computing time" in stdout,
        "standard_results_exists": results.get("results_mat_exists"),
        "standard_results_gate": results.get("standard_results_gate", "NO_RESULTS"),
        "pindx_exists": (LOCAL / probe.name / "Output" / f"{probe.name}_pindx.mat").exists(),
        "post_state_exists": (LOCAL / f"{probe.name}_post_state.mat").exists(),
        "H_DIM": results.get("H_DIM"),
        "H_FINITE": results.get("H_FINITE"),
        "EST_NVX": results.get("EST_NVX"),
        "EST_NVN": results.get("EST_NVN"),
        "EST_NP": results.get("EST_NP"),
        "PARAM_lamb_cbl": results.get("PARAM_lamb_cbl"),
        "PARAM_NU_CBL": results.get("PARAM_NU_CBL"),
        "output_files": ",".join(output_files),
        "mod_path": rel(mod_path),
        "stdout_log": run.get("stdout_log", ""),
        "stderr_log": run.get("stderr_log", ""),
    }
    detail = {"row": row, "run": run, "results": results}
    (RUN / f"{probe.name}_detail.json").write_text(json.dumps(detail, indent=2, default=json_default) + "\n", encoding="utf-8")
    return detail


def classify(rows: list[dict[str, Any]]) -> str:
    if any(row.get("standard_results_gate") == "PASS" for row in rows):
        return "D85B_EXPLICIT_VARLIST_REPLAY_RESULTS_GATE_PASS"
    if any(row.get("post_estimation_marker") for row in rows):
        return "D85B_POST_ESTIMATION_REACHED_RESULTS_SAVE_BLOCKED"
    return "D85B_SMOOTHER_LOCALIZATION_STILL_EXIT_MINUS_11"


def main() -> None:
    started = time.time()
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    details = [run_probe(probe) for probe in PROBES]
    rows = [detail["row"] for detail in details]
    write_tsv(SUMMARY_TSV, rows, list(rows[0].keys()))
    result = {
        "phase": "D85B",
        "verdict": classify(rows),
        "elapsed_seconds": round(time.time() - started, 3),
        "summary_tsv": rel(SUMMARY_TSV),
        "details": details,
        "nonclaims": [
            "explicit varlist replay is a mechanics/artifact gate only",
            "no posterior convergence",
            "no economic comparison",
            "no final BGS truth",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps({"verdict": result["verdict"], "elapsed_seconds": result["elapsed_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
