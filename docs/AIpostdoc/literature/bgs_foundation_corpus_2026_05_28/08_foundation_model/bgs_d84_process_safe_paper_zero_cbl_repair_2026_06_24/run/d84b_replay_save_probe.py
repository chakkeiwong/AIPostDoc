#!/usr/bin/env python3
"""D84B replay-save probe after finite/PD H2/H3 paper-zero modes."""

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
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"

SUMMARY_TSV = RUN / "d84b_replay_save_probe_summary.tsv"
RESULT_JSON = RUN / "d84b_replay_save_probe_result.json"


@dataclass(frozen=True)
class Probe:
    source_replay: str
    mode_source: Path
    probe_name: str
    manual_state_name: str
    zero_lagged_networth_cbl: bool


PROBES = [
    Probe(
        source_replay="d84h2zincentr",
        mode_source=LOCAL / "d84h2zincentm/Output/d84h2zincentm_mode.mat",
        probe_name="d84bh2save",
        manual_state_name="d84bh2save_manual_state.mat",
        zero_lagged_networth_cbl=False,
    ),
    Probe(
        source_replay="d84h3zfullr",
        mode_source=LOCAL / "d84h3zfullm/Output/d84h3zfullm_mode.mat",
        probe_name="d84bh3save",
        manual_state_name="d84bh3save_manual_state.mat",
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
    if timed_out and (rc is None or rc == 0):
        rc = 124
    stdout_path = LOGS / f"{label}_stdout.log"
    stderr_path = LOGS / f"{label}_stderr.log"
    stdout_path.write_text(stdout or "", encoding="utf-8")
    stderr_path.write_text((stderr or "") + ("\nD84B_PROCESS_GROUP_TIMEOUT\n" if timed_out else ""), encoding="utf-8")
    return {
        "returncode": rc,
        "seconds": round(seconds, 3),
        "timed_out": timed_out,
        "killed_process_group": killed_group,
        "stdout_log": rel(stdout_path),
        "stderr_log": rel(stderr_path),
    }


def parse_log_value(path: Path, pattern: str) -> float | str:
    if not path.exists():
        return "MISSING_LOG"
    text = path.read_text(encoding="utf-8", errors="replace")
    match = re.search(pattern, text)
    return float(match.group(1)) if match else "MISSING_VALUE"


def parse_text_value(text: str, pattern: str) -> float | str:
    match = re.search(pattern, text)
    return float(match.group(1)) if match else "MISSING_VALUE"


def build_probe_mod(probe: Probe) -> tuple[Path, Path]:
    source_mod = LOCAL / f"{probe.source_replay}.mod"
    if not source_mod.exists():
        raise FileNotFoundError(source_mod)
    if not probe.mode_source.exists():
        raise FileNotFoundError(probe.mode_source)
    target_mode = LOCAL / f"{probe.probe_name}_mode.mat"
    shutil.copy2(probe.mode_source, target_mode)
    text = source_mod.read_text(encoding="utf-8")
    text = re.sub(
        r"estimation\s*\(.*?\)\s*;",
        (
            f"estimation(mode_file='{probe.probe_name}_mode', datafile='"
            + ("BGS_est_data_d84h2zincent.csv" if "h2" in probe.probe_name else "BGS_est_data_d84h3zfull.csv")
            + "', first_obs=1, nobs=187, mode_compute=0, mh_replic=0, mh_nblocks=1, "
            "mh_drop=0, mh_jscale=0.05, cova_compute=1, lik_init=1, prefilter=0, "
            "sub_draws=0, nodisplay, nograph, nodiagnostic);"
        ),
        text,
        count=1,
        flags=re.S,
    )
    text += (
        "\n\n// D84B manual replay-save probe. This is an engineering artifact probe, not a scientific claim.\n"
        "disp('D84B_POST_ESTIMATION_MARKER_REACHED');\n"
        f"save('{probe.manual_state_name}', 'M_', 'oo_', 'estim_params_', 'options_');\n"
        "disp('D84B_MANUAL_SAVE_MARKER_REACHED');\n"
    )
    target_mod = LOCAL / f"{probe.probe_name}.mod"
    target_mod.write_text(text, encoding="utf-8")
    return target_mod, target_mode


def inspect_manual_state(path: Path) -> dict[str, Any]:
    out: dict[str, Any] = {"manual_state": rel(path), "manual_state_exists": path.exists()}
    if not path.exists():
        return out
    code = (
        f"load('{path}'); "
        "has_M=exist('M_','var'); has_oo=exist('oo_','var'); has_ep=exist('estim_params_','var'); has_opt=exist('options_','var'); "
        "printf('HAS_M %d\\n', has_M); printf('HAS_OO %d\\n', has_oo); printf('HAS_ESTIM_PARAMS %d\\n', has_ep); printf('HAS_OPTIONS %d\\n', has_opt); "
        "if has_M && isfield(M_, 'H'); printf('H_DIM %dx%d\\n', rows(M_.H), columns(M_.H)); printf('H_FINITE %d/%d\\n', sum(isfinite(M_.H(:))), numel(M_.H)); printf('H_DIAG_SUM %.17g\\n', sum(diag(M_.H))); end; "
        "if has_ep; printf('EST_NVX %d\\n', estim_params_.nvx); printf('EST_NVN %d\\n', estim_params_.nvn); printf('EST_NP %d\\n', estim_params_.np); end; "
        "if has_M; names=cellstr(M_.param_names); "
        "for nm={'lamb_cbl','NU_CBL','R','RCBL','Y'}; idx=find(strcmp(names,nm{1})); if ~isempty(idx); printf('PARAM_%s %.17g\\n', nm{1}, M_.params(idx(1))); end; end; "
        "idx1=find(strcmp(names,'lamb_cbl')); idx2=find(strcmp(names,'NU_CBL')); if ~isempty(idx1) && ~isempty(idx2); printf('PARAM_lamb_plus_NU_CBL %.17g\\n', M_.params(idx1(1))+M_.params(idx2(1))); end; "
        "idxr=find(strcmp(names,'R')); idxrc=find(strcmp(names,'RCBL')); idxy=find(strcmp(names,'Y')); if ~isempty(idxr) && ~isempty(idxrc) && ~isempty(idxy); printf('PARAM_lagged_cbl_networth_coeff %.17g\\n', (M_.params(idxr(1))-M_.params(idxrc(1)))/M_.params(idxy(1))); end; end;"
    )
    run = run_logged_process_group(["/usr/bin/octave", "--no-gui", "--quiet", "--eval", code], f"{path.stem}_inspect", 120, ROOT)
    stdout_path = ROOT / run["stdout_log"]
    stdout = stdout_path.read_text(encoding="utf-8", errors="replace") if stdout_path.exists() else ""
    out["inspect_returncode"] = run["returncode"]
    out["inspect_seconds"] = run["seconds"]
    for line in stdout.splitlines():
        parts = line.strip().split(maxsplit=1)
        if len(parts) == 2:
            out[parts[0]] = parts[1]
    has_core = all(out.get(key) == "1" for key in ["HAS_M", "HAS_OO", "HAS_ESTIM_PARAMS", "HAS_OPTIONS"])
    h_ok = out.get("H_DIM") == "11x11" and out.get("H_FINITE") == "121/121"
    coeff_ok = out.get("PARAM_lamb_cbl") in {"0", "0.0", "0."} and out.get("PARAM_NU_CBL") in {"0", "0.0", "0."}
    out["manual_state_gate"] = "PASS" if has_core and h_ok and coeff_ok else "BLOCK"
    return out


def run_probe(probe: Probe) -> dict[str, Any]:
    target_mod, _ = build_probe_mod(probe)
    parser = run_logged_process_group(
        ["/usr/bin/dynare-preprocessor", target_mod.name, "onlyjson", "json=parse", "notime"],
        f"{probe.probe_name}_parser",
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
                    f"setenv('XDG_RUNTIME_DIR','/tmp/{probe.probe_name}-runtime'); "
                    "addpath('/usr/lib/dynare/matlab'); "
                    f"dynare {target_mod.name} noclearall nograph nointeractive"
                ),
            ],
            f"{probe.probe_name}_dynare",
            900,
            LOCAL,
        )
    stdout_path = ROOT / dynare.get("stdout_log", "")
    stdout = stdout_path.read_text(encoding="utf-8", errors="replace") if stdout_path.exists() else ""
    manual_state = LOCAL / probe.manual_state_name
    standard_results = LOCAL / probe.probe_name / "Output" / f"{probe.probe_name}_results.mat"
    inspect = inspect_manual_state(manual_state)
    row = {
        "probe": probe.probe_name,
        "source_replay": probe.source_replay,
        "parser_returncode": parser["returncode"],
        "dynare_returncode": dynare["returncode"],
        "dynare_seconds": dynare["seconds"],
        "dynare_timed_out": dynare.get("timed_out", False),
        "post_estimation_marker": "D84B_POST_ESTIMATION_MARKER_REACHED" in stdout,
        "manual_save_marker": "D84B_MANUAL_SAVE_MARKER_REACHED" in stdout,
        "initial_log_posterior": parse_text_value(stdout, r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)"),
        "laplace_log_data_density": parse_text_value(stdout, r"Log data density \[Laplace approximation\]\s*(?:is|=)\s*([-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?)"),
        "standard_results_exists": standard_results.exists(),
        "manual_state_exists": inspect.get("manual_state_exists"),
        "manual_state_gate": inspect.get("manual_state_gate"),
        "H_DIM": inspect.get("H_DIM"),
        "H_FINITE": inspect.get("H_FINITE"),
        "EST_NVX": inspect.get("EST_NVX"),
        "EST_NVN": inspect.get("EST_NVN"),
        "EST_NP": inspect.get("EST_NP"),
        "PARAM_lamb_cbl": inspect.get("PARAM_lamb_cbl"),
        "PARAM_NU_CBL": inspect.get("PARAM_NU_CBL"),
        "PARAM_lamb_plus_NU_CBL": inspect.get("PARAM_lamb_plus_NU_CBL"),
        "PARAM_lagged_cbl_networth_coeff": inspect.get("PARAM_lagged_cbl_networth_coeff"),
        "stdout_log": dynare.get("stdout_log", ""),
        "stderr_log": dynare.get("stderr_log", ""),
    }
    return {"row": row, "parser": parser, "dynare": dynare, "inspect": inspect}


def classify(rows: list[dict[str, Any]]) -> str:
    if any(row.get("manual_state_gate") == "PASS" for row in rows):
        return "D84B_REPLAY_MANUAL_STATE_GATE_PASS_RESULTS_MAT_STILL_FRAGILE"
    if any(row.get("post_estimation_marker") for row in rows):
        return "D84B_POST_ESTIMATION_REACHED_MANUAL_SAVE_BLOCKED"
    return "D84B_REPLAY_SAVE_PROBE_BLOCKED"


def main() -> None:
    started = time.time()
    details = [run_probe(probe) for probe in PROBES]
    rows = [detail["row"] for detail in details]
    write_tsv(SUMMARY_TSV, rows, list(rows[0].keys()))
    result = {
        "phase": "D84B",
        "verdict": classify(rows),
        "elapsed_seconds": round(time.time() - started, 3),
        "summary_tsv": rel(SUMMARY_TSV),
        "details": details,
        "nonclaims": [
            "manual replay state is an engineering diagnostic unless separately promoted",
            "no posterior convergence",
            "no economic comparison",
            "no final BGS truth",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps({"verdict": result["verdict"], "elapsed_seconds": result["elapsed_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
