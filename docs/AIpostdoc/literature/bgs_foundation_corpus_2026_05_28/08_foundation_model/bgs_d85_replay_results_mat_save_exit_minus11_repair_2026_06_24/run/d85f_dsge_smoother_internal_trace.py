#!/usr/bin/env python3
"""D85F package-local DsgeSmoother internal localization."""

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
TRACE = PKG / "trace_overrides_d85f"
LOGS = RUN / "logs"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D76_DIR = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23"
D84_DIR = FOUNDATION / "bgs_d84_process_safe_paper_zero_cbl_repair_2026_06_24"

D76_REPLAY_MOD = D76_DIR / "local_inputs/d76_d75d_matchedH_replay.mod"
D76_MODE = D76_DIR / "local_inputs/d76_d75d_mode.mat"
D76_DATA = D76_DIR / "local_inputs/BGS_est_data_d76_copy.csv"

SUMMARY_TSV = RUN / "d85f_dsge_smoother_internal_trace_summary.tsv"
RESULT_JSON = RUN / "d85f_dsge_smoother_internal_trace_result.json"


@dataclass(frozen=True)
class Probe:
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


PROBES = [
    Probe(
        "d76pos",
        "D76_positive_anchor_dsge_smoother_trace",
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
        "H2_total_incentive_zero_dsge_smoother_trace",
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
        "H3_full_bank_dynamics_zero_dsge_smoother_trace",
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
    stderr_path.write_text((stderr or "") + ("\nD85F_PROCESS_GROUP_TIMEOUT\n" if timed_out else ""), encoding="utf-8")
    return {
        "returncode": rc,
        "seconds": round(time.time() - start, 3),
        "timed_out": timed_out,
        "killed_process_group": killed_group,
        "stdout_log": rel(stdout_path),
        "stderr_log": rel(stderr_path),
    }


def prepare_trace_overrides() -> None:
    TRACE.mkdir(parents=True, exist_ok=True)
    (TRACE / "D85F_trace.m").write_text(
        """function D85F_trace(msg)
global M_
try
    if exist('M_', 'var') && isstruct(M_) && isfield(M_, 'dname') && ~isempty(M_.dname)
        path = [M_.dname filesep 'Output' filesep M_.fname '_d85f_trace.log'];
    else
        path = 'd85f_trace_global.log';
    end
    fid = fopen(path, 'a');
    if fid >= 0
        fprintf(fid, '%s\\n', msg);
        fclose(fid);
    end
    fprintf('D85F_TRACE %s\\n', msg);
catch
    fprintf('D85F_TRACE_ERROR %s\\n', msg);
end
end
""",
        encoding="utf-8",
    )
    patch_dynare_estimation_1()
    patch_dsge_smoother()


def patch_dynare_estimation_1() -> None:
    source = Path("/usr/lib/dynare/matlab/dynare_estimation_1.m")
    text = source.read_text(encoding="utf-8")
    replacements = [
        (
            "global M_ options_ oo_ estim_params_ bayestopt_ dataset_ dataset_info\n",
            "global M_ options_ oo_ estim_params_ bayestopt_ dataset_ dataset_info\nD85F_trace('E1 ENTER dynare_estimation_1');\n",
        ),
        (
            "save([M_.dname filesep 'Output' filesep M_.fname '_params.mat'],'pindx');",
            "D85F_trace('E1 BEFORE save_params_mat');\n    save([M_.dname filesep 'Output' filesep M_.fname '_params.mat'],'pindx');\n    D85F_trace('E1 AFTER save_params_mat');",
        ),
        (
            "if (~((any(bayestopt_.pshape > 0) && options_.mh_replic) || (any(bayestopt_.pshape> 0) && options_.load_mh_file)) ...\n    || ~options_.smoother ) && ~options_.partial_information  % to be fixed",
            "D85F_trace('E1 BEFORE no_mh_smoother_block');\nif (~((any(bayestopt_.pshape > 0) && options_.mh_replic) || (any(bayestopt_.pshape> 0) && options_.load_mh_file)) ...\n    || ~options_.smoother ) && ~options_.partial_information  % to be fixed",
        ),
        (
            "[atT,innov,measurement_error,updated_variables,ys,trend_coeff,aK,T,R,P,PK,decomp,Trend,state_uncertainty,M_,oo_,bayestopt_] = DsgeSmoother(xparam1,dataset_.nobs,transpose(dataset_.data),dataset_info.missing.aindex,dataset_info.missing.state,M_,oo_,options_,bayestopt_,estim_params_);",
            "D85F_trace('E1 BEFORE DsgeSmoother');\n            [atT,innov,measurement_error,updated_variables,ys,trend_coeff,aK,T,R,P,PK,decomp,Trend,state_uncertainty,M_,oo_,bayestopt_] = DsgeSmoother(xparam1,dataset_.nobs,transpose(dataset_.data),dataset_info.missing.aindex,dataset_info.missing.state,M_,oo_,options_,bayestopt_,estim_params_);\n            D85F_trace('E1 AFTER DsgeSmoother');",
        ),
        (
            "save([M_.dname filesep 'Output' filesep M_.fname '_pindx.mat'] ,'pindx');",
            "D85F_trace('E1 BEFORE save_pindx_mat');\n    save([M_.dname filesep 'Output' filesep M_.fname '_pindx.mat'] ,'pindx');\n    D85F_trace('E1 AFTER save_pindx_mat');",
        ),
    ]
    for old, new in replacements:
        if old not in text:
            raise RuntimeError(f"missing dynare_estimation_1 pattern: {old[:100]}")
        text = text.replace(old, new, 1)
    (TRACE / "dynare_estimation_1.m").write_text(text, encoding="utf-8")


def patch_dsge_smoother() -> None:
    source = Path("/usr/lib/dynare/matlab/DsgeSmoother.m")
    text = source.read_text(encoding="utf-8")
    replacements = [
        (
            "alphahat        = [];\n",
            "D85F_trace('DS ENTER DsgeSmoother');\nalphahat        = [];\n",
        ),
        (
            "if ~isempty(xparam1) %not calibrated model\n    M_ = set_all_parameters(xparam1,estim_params_,M_);\nend",
            "D85F_trace(sprintf('DS dimensions input gend=%d vobs=%d smpl=%d xparam=%d', gend, length(options_.varobs), size(Y,2), length(xparam1)));\nif ~isempty(xparam1) %not calibrated model\n    D85F_trace('DS BEFORE set_all_parameters');\n    M_ = set_all_parameters(xparam1,estim_params_,M_);\n    D85F_trace('DS AFTER set_all_parameters');\nend",
        ),
        (
            "[T,R,SteadyState,info,M_,oo_] = dynare_resolve(M_,options_,oo_);",
            "D85F_trace('DS BEFORE dynare_resolve full');\n    [T,R,SteadyState,info,M_,oo_] = dynare_resolve(M_,options_,oo_);\n    D85F_trace(sprintf('DS AFTER dynare_resolve full info=%d T=%dx%d R=%dx%d', info, rows(T), columns(T), rows(R), columns(R)));",
        ),
        (
            "Pstar=lyapunov_solver(T,R,Q,options_);",
            "D85F_trace(sprintf('DS BEFORE lyapunov_solver kalman_algo=%d T=%dx%d R=%dx%d Q=%dx%d H=%dx%d', kalman_algo, rows(T), columns(T), rows(R), columns(R), rows(Q), columns(Q), rows(H), columns(H)));\n    Pstar=lyapunov_solver(T,R,Q,options_);\n    D85F_trace(sprintf('DS AFTER lyapunov_solver Pstar=%dx%d', rows(Pstar), columns(Pstar)));",
        ),
        (
            "a_initial=set_Kalman_smoother_starting_values(a_initial,M_,oo_,options_);\n    a_initial=T*a_initial; %set state prediction for first Kalman step;\n    [alphahat,epsilonhat,etahat,ahat,P,aK,PK,decomp,state_uncertainty, aahat, eehat, d] = missing_DiffuseKalmanSmootherH1_Z(a_initial,ST, ...",
            "D85F_trace(sprintf('DS BEFORE H1 smoother np=%d vobs=%d smpl=%d data1=%dx%d kalman_algo=%d', np, vobs, smpl, rows(data1), columns(data1), kalman_algo));\n    a_initial=set_Kalman_smoother_starting_values(a_initial,M_,oo_,options_);\n    a_initial=T*a_initial; %set state prediction for first Kalman step;\n    [alphahat,epsilonhat,etahat,ahat,P,aK,PK,decomp,state_uncertainty, aahat, eehat, d] = missing_DiffuseKalmanSmootherH1_Z(a_initial,ST, ...",
        ),
        (
            "options_.nk,kalman_tol,diffuse_kalman_tol,options_.filter_decomposition,options_.smoothed_state_uncertainty,options_.filter_covariance,options_.smoother_redux);\n    if isinf(alphahat)",
            "options_.nk,kalman_tol,diffuse_kalman_tol,options_.filter_decomposition,options_.smoothed_state_uncertainty,options_.filter_covariance,options_.smoother_redux);\n    D85F_trace(sprintf('DS AFTER H1 smoother alphahat=%dx%d', rows(alphahat), columns(alphahat)));\n    if isinf(alphahat)",
        ),
        (
            "a_initial=set_Kalman_smoother_starting_values(a_initial,M_,oo_,options_);\n    a_initial=ST*a_initial; %set state prediction for first Kalman step;\n    [alphahat,epsilonhat,etahat,ahat,P,aK,PK,decomp,state_uncertainty, aahat, eehat, d, regimes_,TT,RR,CC] = missing_DiffuseKalmanSmootherH3_Z(a_initial,ST, ...",
            "D85F_trace(sprintf('DS BEFORE H3 smoother np=%d vobs=%d smpl=%d data1=%dx%d kalman_algo=%d', np, vobs, smpl, rows(data1), columns(data1), kalman_algo));\n    a_initial=set_Kalman_smoother_starting_values(a_initial,M_,oo_,options_);\n    a_initial=ST*a_initial; %set state prediction for first Kalman step;\n    [alphahat,epsilonhat,etahat,ahat,P,aK,PK,decomp,state_uncertainty, aahat, eehat, d, regimes_,TT,RR,CC] = missing_DiffuseKalmanSmootherH3_Z(a_initial,ST, ...",
        ),
        (
            "options_.filter_decomposition,options_.smoothed_state_uncertainty,options_.filter_covariance,options_.smoother_redux,occbin_info);\n    if options_.occbin.smoother.status",
            "options_.filter_decomposition,options_.smoothed_state_uncertainty,options_.filter_covariance,options_.smoother_redux,occbin_info);\n    D85F_trace(sprintf('DS AFTER H3 smoother alphahat=%dx%d', rows(alphahat), columns(alphahat)));\n    if options_.occbin.smoother.status",
        ),
        (
            "if ~options_.smoother_redux\n    %reset old setting of restricted var_list",
            "D85F_trace('DS BEFORE reconstruction/reset');\nif ~options_.smoother_redux\n    %reset old setting of restricted var_list",
        ),
    ]
    for old, new in replacements:
        if old not in text:
            raise RuntimeError(f"missing DsgeSmoother pattern: {old[:120]}")
        text = text.replace(old, new, 1)
    text = text.rstrip() + "\nD85F_trace('DS EXIT DsgeSmoother');\n"
    (TRACE / "DsgeSmoother.m").write_text(text, encoding="utf-8")


def patch_lamb_cbl(text: str, probe: Probe) -> str:
    if probe.positive_control:
        return text
    patched, count = re.subn(
        r"^lamb_cbl\s*=\s*[-+0-9.eE]+;[^\S\n]*(?://[^\n]*)?$",
        f"lamb_cbl = {probe.lamb_cbl:.16g}; // D85F {probe.candidate_id}",
        text,
        count=1,
        flags=re.M,
    )
    if count != 1:
        raise RuntimeError(f"expected one lamb_cbl assignment, found {count}")
    return patched


def patch_nu_cbl(text: str, probe: Probe) -> str:
    if not probe.zero_nu_cbl:
        return text
    text, count1 = re.subn(
        r"^NU_CBL\s*=\s*betabar\*theta\*rho_cbl\*\(MU\*lamb_cbl\+OM\*R\)/\(1-betabar\*theta\*rho_cbl\*\(1\+MU\)\);[^\S\n]*(?://[^\n]*)?$",
        "NU_CBL = 0; // D85F paper-zero-effect hypothesis",
        text,
        count=1,
        flags=re.M,
    )
    text, count2 = re.subn(
        r"^([^\S\n]*)#DYN_NU_CBL\s*=\s*DYN_betabar\*theta\*rho_cbl\*\(DYN_MU\*lamb_cbl\+DYN_OM\*DYN_R\)/\(1-DYN_betabar\*theta\*rho_cbl\*\(1\+DYN_MU\)\);[^\S\n]*(?://[^\n]*)?$",
        r"\1#DYN_NU_CBL = 0; // D85F paper-zero-effect hypothesis",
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
    patched, count = re.subn(r"\+ \(DYN_R-DYN_RCBL\)/DYN_Y\*cbl\(-1\)", "+ 0*cbl(-1)", text, count=1)
    if count != 1:
        raise RuntimeError(f"expected one lagged CBL term, found {count}")
    return patched


def build_mod(probe: Probe, run_tag: str) -> tuple[str, Path]:
    stem = f"d85f{run_tag}_{probe.probe_id}"
    data_name = f"BGS_est_data_{stem}.csv"
    mode_name = f"{stem}_mode"
    shutil.copy2(probe.source_data, LOCAL / data_name)
    shutil.copy2(probe.source_mode, LOCAL / f"{mode_name}.mat")
    text = D76_REPLAY_MOD.read_text(encoding="utf-8")
    text = patch_lamb_cbl(text, probe)
    text = patch_nu_cbl(text, probe)
    text = patch_lagged_cbl(text, probe)
    suffix = f" {probe.varlist}" if probe.varlist else ""
    estimation = (
        f"estimation(mode_file='{mode_name}', datafile='{data_name}', first_obs=1, "
        f"nobs=187, mode_compute=0, mh_replic=0, mh_nblocks=1, mh_drop=0, "
        f"mh_jscale=0.05, cova_compute={probe.cova_compute}, lik_init=1, "
        f"prefilter=0, sub_draws=0, nodisplay, nograph, nodiagnostic){suffix};"
    )
    text, count = re.subn(r"estimation\s*\(.*?\)\s*;", estimation, text, count=1, flags=re.S)
    if count != 1:
        raise RuntimeError(f"expected one estimation command, found {count}")
    header = (
        "// D85F DsgeSmoother internal trace probe.\n"
        f"// stem = {stem}\n"
        f"// candidate_id = {probe.candidate_id}\n"
        "// Fresh package-local artifacts only. No source YAML/data/model edits.\n"
        "// No posterior convergence, economic, shock, counterfactual, or final-truth claim.\n"
    )
    mod_path = LOCAL / f"{stem}.mod"
    mod_path.write_text(header + text, encoding="utf-8")
    return stem, mod_path


def run_direct_driver(stem: str) -> dict[str, Any]:
    preprocessor = run_logged_process_group(
        ["/usr/bin/dynare-preprocessor", f"{stem}.mod", "notime"],
        f"d85f_{stem}_preprocessor",
        120,
        LOCAL,
    )
    dynare: dict[str, Any] = {"returncode": "SKIPPED_PREPROCESSOR_FAILED", "seconds": "SKIPPED"}
    if preprocessor["returncode"] == 0:
        code = (
            f"setenv('XDG_RUNTIME_DIR','/tmp/d85f-{stem}-runtime'); "
            "addpath('/usr/lib/dynare/matlab'); "
            "dynare_config(); "
            f"addpath('{TRACE}'); "
            "clear dynare_estimation_1 DsgeSmoother; "
            "fprintf('D85F_WHICH_DYNARE_ESTIMATION_1 %s\\n', which('dynare_estimation_1')); "
            "fprintf('D85F_WHICH_DSGE_SMOOTHER %s\\n', which('DsgeSmoother')); "
            f"{stem}.driver"
        )
        dynare = run_logged_process_group(
            ["/usr/bin/octave", "--no-gui", "--quiet", "--eval", code],
            f"d85f_{stem}_direct_driver",
            720,
            LOCAL,
        )
    return {
        "preprocessor_returncode": preprocessor["returncode"],
        "preprocessor_seconds": preprocessor["seconds"],
        "direct_returncode": dynare["returncode"],
        "direct_seconds": dynare["seconds"],
        "direct_timed_out": dynare.get("timed_out", False),
        "stdout_log": dynare.get("stdout_log", ""),
        "stderr_log": dynare.get("stderr_log", ""),
    }


def fresh(path: Path, run_start: float) -> bool:
    return path.exists() and path.stat().st_mtime >= run_start - 1.0


def parse_trace(path: Path) -> list[str]:
    if not path.exists():
        return []
    return [line.strip() for line in path.read_text(encoding="utf-8", errors="replace").splitlines() if line.strip()]


def parse_text_value(text: str, pattern: str) -> float | str:
    match = re.search(pattern, text)
    return float(match.group(1)) if match else "MISSING_VALUE"


def run_probe(probe: Probe, run_tag: str) -> dict[str, Any]:
    run_start = time.time()
    stem, mod_path = build_mod(probe, run_tag)
    run = run_direct_driver(stem)
    stdout_path = ROOT / run.get("stdout_log", "")
    stdout = stdout_path.read_text(encoding="utf-8", errors="replace") if stdout_path.exists() else ""
    output_dir = LOCAL / stem / "Output"
    params_path = output_dir / f"{stem}_params.mat"
    pindx_path = output_dir / f"{stem}_pindx.mat"
    results_path = output_dir / f"{stem}_results.mat"
    trace_path = output_dir / f"{stem}_d85f_trace.log"
    trace = parse_trace(trace_path)
    output_files = sorted(path.name for path in output_dir.glob("*")) if output_dir.exists() else []
    row = {
        "probe": probe.probe_id,
        "stem": stem,
        "candidate_id": probe.candidate_id,
        "positive_control": probe.positive_control,
        "cova_compute": probe.cova_compute,
        "varlist": probe.varlist,
        "preprocessor_returncode": run["preprocessor_returncode"],
        "direct_returncode": run["direct_returncode"],
        "direct_seconds": run["direct_seconds"],
        "estimation_trace_loaded": "trace_overrides_d85f/dynare_estimation_1.m" in stdout,
        "smoother_trace_loaded": "trace_overrides_d85f/DsgeSmoother.m" in stdout,
        "initial_log_posterior": parse_text_value(stdout, r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)"),
        "laplace_log_data_density": parse_text_value(stdout, r"Log data density \[Laplace approximation\]\s*(?:is|=)\s*([-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?)"),
        "total_computing_time_seen": "Total computing time" in stdout,
        "params_fresh": fresh(params_path, run_start),
        "pindx_fresh": fresh(pindx_path, run_start),
        "results_fresh": fresh(results_path, run_start),
        "trace_count": len(trace),
        "trace_last": trace[-1] if trace else "",
        "trace": " | ".join(trace),
        "output_files": ",".join(output_files),
        "mod_path": rel(mod_path),
        "trace_path": rel(trace_path),
        "stdout_log": run.get("stdout_log", ""),
        "stderr_log": run.get("stderr_log", ""),
    }
    detail = {"row": row, "run": run}
    (RUN / f"d85f_{stem}_detail.json").write_text(json.dumps(detail, indent=2, default=json_default) + "\n", encoding="utf-8")
    return detail


def classify(rows: list[dict[str, Any]]) -> str:
    d76_pass = any(row["positive_control"] and row["direct_returncode"] == 0 and row["results_fresh"] for row in rows)
    if any("DS BEFORE H1 smoother" in row["trace_last"] or "DS BEFORE H3 smoother" in row["trace_last"] for row in rows):
        return "D85F_LOCALIZED_NATIVE_EXIT_INSIDE_KALMAN_SMOOTHER"
    if any("DS AFTER lyapunov_solver" in row["trace_last"] for row in rows):
        return "D85F_LOCALIZED_BEFORE_KALMAN_SMOOTHER_CALL"
    if not d76_pass:
        return "D85F_D76_CONTROL_BLOCKED_UNLOCALIZED"
    return "D85F_D76_CONTROL_PASS_H2_H3_STATUS_REQUIRES_REVIEW"


def main() -> None:
    started = time.time()
    run_tag = time.strftime("%H%M%S")
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    prepare_trace_overrides()
    details = [run_probe(probe, run_tag) for probe in PROBES]
    rows = [detail["row"] for detail in details]
    write_tsv(SUMMARY_TSV, rows, list(rows[0].keys()))
    result = {
        "phase": "D85F",
        "verdict": classify(rows),
        "elapsed_seconds": round(time.time() - started, 3),
        "run_tag": run_tag,
        "summary_tsv": rel(SUMMARY_TSV),
        "details": details,
        "nonclaims": [
            "DsgeSmoother tracing is engineering localization only",
            "no posterior convergence",
            "no economic comparison",
            "no final BGS truth",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps({"verdict": result["verdict"], "elapsed_seconds": result["elapsed_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
