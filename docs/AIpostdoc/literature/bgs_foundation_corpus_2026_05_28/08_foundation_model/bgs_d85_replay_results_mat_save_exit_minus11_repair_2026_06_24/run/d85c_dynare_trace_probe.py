#!/usr/bin/env python3
"""D85C package-local Dynare trace probe for replay exit -11."""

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
TRACE_DIR = PKG / "trace_overrides"
LOGS = RUN / "logs"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D76_DIR = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23"
D84_DIR = FOUNDATION / "bgs_d84_process_safe_paper_zero_cbl_repair_2026_06_24"

D76_REPLAY_MOD = D76_DIR / "local_inputs/d76_d75d_matchedH_replay.mod"
D76_MODE = D76_DIR / "local_inputs/d76_d75d_mode.mat"
D76_DATA = D76_DIR / "local_inputs/BGS_est_data_d76_copy.csv"

SUMMARY_TSV = RUN / "d85c_dynare_trace_summary.tsv"
RESULT_JSON = RUN / "d85c_dynare_trace_result.json"


@dataclass(frozen=True)
class Probe:
    probe_id: str
    candidate_id: str
    mode: Path
    data: Path
    lamb_cbl: float
    zero_nu_cbl: bool
    zero_lagged_cbl: bool
    cova_compute: int
    varlist: str
    positive_control: bool

    @property
    def name(self) -> str:
        return f"d85c{self.probe_id}"


PROBES = [
    Probe(
        "d76pos",
        "D76_positive_anchor_trace_control",
        D76_MODE,
        D76_DATA,
        0.149,
        False,
        False,
        1,
        "",
        True,
    ),
    Probe(
        "h2gdp0",
        "H2_total_incentive_zero",
        D84_DIR / "local_inputs/d84h2zincentm/Output/d84h2zincentm_mode.mat",
        D84_DIR / "local_inputs/BGS_est_data_d84h2zincent.csv",
        0.0,
        True,
        False,
        0,
        "GDP",
        False,
    ),
    Probe(
        "h3gdp0",
        "H3_full_bank_dynamics_zero",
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
    stderr_path.write_text((stderr or "") + ("\nD85C_PROCESS_GROUP_TIMEOUT\n" if timed_out else ""), encoding="utf-8")
    return {
        "returncode": rc,
        "seconds": round(time.time() - start, 3),
        "timed_out": timed_out,
        "killed_process_group": killed_group,
        "stdout_log": rel(stdout_path),
        "stderr_log": rel(stderr_path),
    }


def prepare_trace_override() -> Path:
    TRACE_DIR.mkdir(parents=True, exist_ok=True)
    source = Path("/usr/lib/dynare/matlab/dynare_estimation_1.m")
    text = source.read_text(encoding="utf-8")
    text = text.replace(
        "global M_ options_ oo_ estim_params_ bayestopt_ dataset_ dataset_info\n",
        (
            "global M_ options_ oo_ estim_params_ bayestopt_ dataset_ dataset_info\n"
            "D85C_trace('ENTER dynare_estimation_1');\n"
        ),
        1,
    )
    replacements = [
        (
            "oo_ = display_estimation_results_table(xparam1, stdh, M_, options_, estim_params_, bayestopt_, oo_, prior_dist_names, 'Posterior', 'posterior');",
            (
                "D85C_trace('BEFORE display_estimation_results_table');\n"
                "    oo_ = display_estimation_results_table(xparam1, stdh, M_, options_, estim_params_, bayestopt_, oo_, prior_dist_names, 'Posterior', 'posterior');\n"
                "    D85C_trace('AFTER display_estimation_results_table');"
            ),
        ),
        (
            "save([M_.dname filesep 'Output' filesep M_.fname '_params.mat'],'pindx');",
            (
                "D85C_trace('BEFORE save_params_mat');\n"
                "    save([M_.dname filesep 'Output' filesep M_.fname '_params.mat'],'pindx');\n"
                "    D85C_trace('AFTER save_params_mat');"
            ),
        ),
        (
            "switch options_.MCMC_jumping_covariance",
            "D85C_trace('BEFORE MCMC_jumping_covariance_switch');\nswitch options_.MCMC_jumping_covariance",
        ),
        (
            "if (any(bayestopt_.pshape  >0 ) && options_.mh_replic) || ...\n        (any(bayestopt_.pshape >0 ) && options_.load_mh_file)  %% not ML estimation",
            (
                "D85C_trace('BEFORE mh_or_load_mh_condition');\n"
                "if (any(bayestopt_.pshape  >0 ) && options_.mh_replic) || ...\n"
                "        (any(bayestopt_.pshape >0 ) && options_.load_mh_file)  %% not ML estimation"
            ),
        ),
        (
            "if (~((any(bayestopt_.pshape > 0) && options_.mh_replic) || (any(bayestopt_.pshape> 0) && options_.load_mh_file)) ...\n    || ~options_.smoother ) && ~options_.partial_information  % to be fixed",
            (
                "D85C_trace('BEFORE no_mh_smoother_block');\n"
                "if (~((any(bayestopt_.pshape > 0) && options_.mh_replic) || (any(bayestopt_.pshape> 0) && options_.load_mh_file)) ...\n"
                "    || ~options_.smoother ) && ~options_.partial_information  % to be fixed"
            ),
        ),
        (
            "[atT,innov,measurement_error,updated_variables,ys,trend_coeff,aK,T,R,P,PK,decomp,Trend,state_uncertainty,M_,oo_,bayestopt_] = DsgeSmoother(xparam1,dataset_.nobs,transpose(dataset_.data),dataset_info.missing.aindex,dataset_info.missing.state,M_,oo_,options_,bayestopt_,estim_params_);",
            (
                "D85C_trace('BEFORE DsgeSmoother');\n"
                "            [atT,innov,measurement_error,updated_variables,ys,trend_coeff,aK,T,R,P,PK,decomp,Trend,state_uncertainty,M_,oo_,bayestopt_] = DsgeSmoother(xparam1,dataset_.nobs,transpose(dataset_.data),dataset_info.missing.aindex,dataset_info.missing.state,M_,oo_,options_,bayestopt_,estim_params_);\n"
                "            D85C_trace('AFTER DsgeSmoother');"
            ),
        ),
        (
            "[oo_,yf]=store_smoother_results(M_,oo_,options_,bayestopt_,dataset_,dataset_info,atT,innov,measurement_error,updated_variables,ys,trend_coeff,aK,P,PK,decomp,Trend,state_uncertainty);",
            (
                "D85C_trace('BEFORE store_smoother_results');\n"
                "        [oo_,yf]=store_smoother_results(M_,oo_,options_,bayestopt_,dataset_,dataset_info,atT,innov,measurement_error,updated_variables,ys,trend_coeff,aK,P,PK,decomp,Trend,state_uncertainty);\n"
                "        D85C_trace('AFTER store_smoother_results');"
            ),
        ),
        (
            "save([M_.dname filesep 'Output' filesep M_.fname '_pindx.mat'] ,'pindx');",
            (
                "D85C_trace('BEFORE save_pindx_mat');\n"
                "    save([M_.dname filesep 'Output' filesep M_.fname '_pindx.mat'] ,'pindx');\n"
                "    D85C_trace('AFTER save_pindx_mat');"
            ),
        ),
        (
            "if first_obs_nan_indicator\n    options_.first_obs=NaN;\nend",
            (
                "if first_obs_nan_indicator\n"
                "    options_.first_obs=NaN;\n"
                "end\n"
                "D85C_trace('EXIT dynare_estimation_1');"
            ),
        ),
    ]
    for old, new in replacements:
        if old not in text:
            raise RuntimeError(f"instrumentation pattern not found: {old[:80]}")
        text = text.replace(old, new, 1)
    target = TRACE_DIR / "dynare_estimation_1.m"
    target.write_text(text, encoding="utf-8")
    trace_func = TRACE_DIR / "D85C_trace.m"
    trace_func.write_text(
        """function D85C_trace(msg)
global M_
try
    if exist('M_', 'var') && isstruct(M_) && isfield(M_, 'dname') && ~isempty(M_.dname)
        path = [M_.dname filesep 'Output' filesep M_.fname '_d85c_trace.log'];
    else
        path = 'd85c_trace_global.log';
    end
    fid = fopen(path, 'a');
    if fid >= 0
        fprintf(fid, '%s\\n', msg);
        fclose(fid);
    end
    fprintf('D85C_TRACE %s\\n', msg);
catch
    fprintf('D85C_TRACE_ERROR %s\\n', msg);
end
end
""",
        encoding="utf-8",
    )
    return target


def patch_lamb_cbl(text: str, probe: Probe) -> str:
    if probe.positive_control:
        return text
    text, count = re.subn(
        r"^lamb_cbl\s*=\s*[-+0-9.eE]+;[^\S\n]*(?://[^\n]*)?$",
        f"lamb_cbl = {probe.lamb_cbl:.16g}; // D85C trace probe {probe.candidate_id}",
        text,
        count=1,
        flags=re.M,
    )
    if count != 1:
        raise RuntimeError(f"expected one lamb_cbl assignment, found {count}")
    return text


def patch_nu_cbl(text: str, probe: Probe) -> str:
    if not probe.zero_nu_cbl:
        return text
    text, count1 = re.subn(
        r"^NU_CBL\s*=\s*betabar\*theta\*rho_cbl\*\(MU\*lamb_cbl\+OM\*R\)/\(1-betabar\*theta\*rho_cbl\*\(1\+MU\)\);[^\S\n]*(?://[^\n]*)?$",
        "NU_CBL = 0; // D85C paper-zero-effect hypothesis",
        text,
        count=1,
        flags=re.M,
    )
    text, count2 = re.subn(
        r"^([^\S\n]*)#DYN_NU_CBL\s*=\s*DYN_betabar\*theta\*rho_cbl\*\(DYN_MU\*lamb_cbl\+DYN_OM\*DYN_R\)/\(1-DYN_betabar\*theta\*rho_cbl\*\(1\+DYN_MU\)\);[^\S\n]*(?://[^\n]*)?$",
        r"\1#DYN_NU_CBL = 0; // D85C paper-zero-effect hypothesis",
        text,
        count=1,
        flags=re.M,
    )
    if count1 != 1 or count2 != 1:
        raise RuntimeError(f"expected NU_CBL patches, found {count1} and {count2}")
    return text


def patch_lagged_cbl(text: str, probe: Probe) -> str:
    if not probe.zero_lagged_cbl:
        return text
    text, count = re.subn(r"\+ \(DYN_R-DYN_RCBL\)/DYN_Y\*cbl\(-1\)", "+ 0*cbl(-1)", text, count=1)
    if count != 1:
        raise RuntimeError(f"expected one lagged CBL term, found {count}")
    return text


def build_mod(probe: Probe) -> Path:
    data_path = LOCAL / f"BGS_est_data_{probe.name}.csv"
    mode_path = LOCAL / f"{probe.name}_mode.mat"
    shutil.copy2(probe.data, data_path)
    shutil.copy2(probe.mode, mode_path)
    text = D76_REPLAY_MOD.read_text(encoding="utf-8")
    text = patch_lamb_cbl(text, probe)
    text = patch_nu_cbl(text, probe)
    text = patch_lagged_cbl(text, probe)
    suffix = f" {probe.varlist}" if probe.varlist else ""
    command = (
        f"estimation(mode_file='{probe.name}_mode', datafile='{data_path.name}', "
        f"first_obs=1, nobs=187, mode_compute=0, mh_replic=0, mh_nblocks=1, "
        f"mh_drop=0, mh_jscale=0.05, cova_compute={probe.cova_compute}, lik_init=1, "
        f"prefilter=0, sub_draws=0, nodisplay, nograph, nodiagnostic){suffix};"
    )
    text, count = re.subn(r"estimation\s*\(.*?\)\s*;", command, text, count=1, flags=re.S)
    if count != 1:
        raise RuntimeError(f"expected one estimation command, found {count}")
    header = (
        "// D85C trace probe. Package-local Dynare trace overrides only.\n"
        f"// probe = {probe.name}\n"
        f"// candidate_id = {probe.candidate_id}\n"
        "// No source YAML/data/model edits. No posterior/economic claim.\n"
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
                    f"addpath('{TRACE_DIR}'); addpath('/usr/lib/dynare/matlab'); "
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
    out: dict[str, Any] = {"results_mat_exists": path.exists(), "results_mat": rel(path)}
    if not path.exists():
        return out
    code = (
        f"load('{path}'); "
        "printf('HAS_M %d\\n', exist('M_','var')); "
        "if exist('M_','var') && isfield(M_, 'H'); printf('H_DIM %dx%d\\n', rows(M_.H), columns(M_.H)); printf('H_FINITE %d/%d\\n', sum(isfinite(M_.H(:))), numel(M_.H)); end; "
        "if exist('estim_params_','var'); printf('EST_NVX %d\\n', estim_params_.nvx); printf('EST_NVN %d\\n', estim_params_.nvn); printf('EST_NP %d\\n', estim_params_.np); end; "
        "if exist('M_','var'); names=cellstr(M_.param_names); for nm={'lamb_cbl','NU_CBL'}; idx=find(strcmp(names,nm{1})); if ~isempty(idx); printf('PARAM_%s %.17g\\n', nm{1}, M_.params(idx(1))); end; end; end;"
    )
    run = run_logged_process_group(["/usr/bin/octave", "--no-gui", "--quiet", "--eval", code], f"{label}_inspect_results", 120, ROOT)
    stdout_path = ROOT / run["stdout_log"]
    stdout = stdout_path.read_text(encoding="utf-8", errors="replace") if stdout_path.exists() else ""
    for line in stdout.splitlines():
        parts = line.strip().split(maxsplit=1)
        if len(parts) == 2:
            out[parts[0]] = parts[1]
    return out


def parse_trace(trace_path: Path) -> list[str]:
    if not trace_path.exists():
        return []
    return [line.strip() for line in trace_path.read_text(encoding="utf-8", errors="replace").splitlines() if line.strip()]


def parse_text_value(text: str, pattern: str) -> float | str:
    match = re.search(pattern, text)
    return float(match.group(1)) if match else "MISSING_VALUE"


def run_probe(probe: Probe) -> dict[str, Any]:
    mod_path = build_mod(probe)
    run = run_dynare_mod(probe.name)
    stdout_path = ROOT / run.get("stdout_log", "")
    stdout = stdout_path.read_text(encoding="utf-8", errors="replace") if stdout_path.exists() else ""
    trace_path = LOCAL / probe.name / "Output" / f"{probe.name}_d85c_trace.log"
    trace = parse_trace(trace_path)
    results_path = LOCAL / probe.name / "Output" / f"{probe.name}_results.mat"
    results = inspect_results_mat(results_path, probe.name)
    output_dir = LOCAL / probe.name / "Output"
    output_files = sorted(path.name for path in output_dir.glob("*")) if output_dir.exists() else []
    row = {
        "probe": probe.name,
        "candidate_id": probe.candidate_id,
        "positive_control": probe.positive_control,
        "cova_compute": probe.cova_compute,
        "varlist": probe.varlist,
        "parser_returncode": run["parser_returncode"],
        "dynare_returncode": run["dynare_returncode"],
        "dynare_seconds": run["dynare_seconds"],
        "initial_log_posterior": parse_text_value(stdout, r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)"),
        "laplace_log_data_density": parse_text_value(stdout, r"Log data density \[Laplace approximation\]\s*(?:is|=)\s*([-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?)"),
        "trace_count": len(trace),
        "trace_last": trace[-1] if trace else "",
        "trace": " | ".join(trace),
        "params_exists": (LOCAL / probe.name / "Output" / f"{probe.name}_params.mat").exists(),
        "pindx_exists": (LOCAL / probe.name / "Output" / f"{probe.name}_pindx.mat").exists(),
        "results_exists": results.get("results_mat_exists"),
        "H_DIM": results.get("H_DIM"),
        "H_FINITE": results.get("H_FINITE"),
        "EST_NVX": results.get("EST_NVX"),
        "EST_NVN": results.get("EST_NVN"),
        "EST_NP": results.get("EST_NP"),
        "PARAM_lamb_cbl": results.get("PARAM_lamb_cbl"),
        "PARAM_NU_CBL": results.get("PARAM_NU_CBL"),
        "total_computing_time_seen": "Total computing time" in stdout,
        "output_files": ",".join(output_files),
        "mod_path": rel(mod_path),
        "trace_path": rel(trace_path),
        "stdout_log": run.get("stdout_log", ""),
        "stderr_log": run.get("stderr_log", ""),
    }
    detail = {"row": row, "run": run, "results": results}
    (RUN / f"{probe.name}_detail.json").write_text(json.dumps(detail, indent=2, default=json_default) + "\n", encoding="utf-8")
    return detail


def classify(rows: list[dict[str, Any]]) -> str:
    d76_ok = any(row["positive_control"] and row.get("results_exists") for row in rows)
    if not d76_ok:
        return "D85C_TRACE_POSITIVE_CONTROL_FAILED"
    if any((not row["positive_control"]) and row.get("results_exists") for row in rows):
        return "D85C_TRACE_REPLAY_RESULTS_GATE_PASS"
    return "D85C_TRACE_LOCALIZED_EXIT_MINUS_11"


def main() -> None:
    started = time.time()
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    trace_file = prepare_trace_override()
    details = [run_probe(probe) for probe in PROBES]
    rows = [detail["row"] for detail in details]
    write_tsv(SUMMARY_TSV, rows, list(rows[0].keys()))
    result = {
        "phase": "D85C",
        "verdict": classify(rows),
        "elapsed_seconds": round(time.time() - started, 3),
        "trace_override": rel(trace_file),
        "summary_tsv": rel(SUMMARY_TSV),
        "details": details,
        "nonclaims": [
            "trace overrides are diagnostics only",
            "no posterior convergence",
            "no economic comparison",
            "no final BGS truth",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps({"verdict": result["verdict"], "elapsed_seconds": result["elapsed_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
