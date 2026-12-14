#!/usr/bin/env python3
"""D85D reproduce the D76 positive replay before interpreting H2/H3 failures."""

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


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D75_DIR = FOUNDATION / "bgs_d75_remaining_blocker_resolution_2026_06_23"
D76_DIR = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23"

D75_MOD = D75_DIR / "local_inputs/d75d_joint.mod"
D75_MODE = D75_DIR / "local_inputs/d75d_joint/Output/d75d_joint_mode.mat"
D75_DATA = D75_DIR / "local_inputs/BGS_est_data_d75d_joint.csv"
D76_ORIGINAL_LOCAL = D76_DIR / "local_inputs"
D76_REPLAY_MOD = D76_ORIGINAL_LOCAL / "d76_d75d_matchedH_replay.mod"
D76_MODE = D76_ORIGINAL_LOCAL / "d76_d75d_mode.mat"
D76_DATA = D76_ORIGINAL_LOCAL / "BGS_est_data_d76_copy.csv"

SUMMARY_TSV = RUN / "d85d_d76_positive_control_summary.tsv"
RESULT_JSON = RUN / "d85d_d76_positive_control_result.json"


@dataclass(frozen=True)
class Probe:
    probe_id: str
    style: str
    workdir: Path
    mod_name: str
    mode_name: str
    data_name: str
    source_mode: Path
    source_data: Path
    source_mod: Path
    run_timeout: int


PROBES = [
    Probe(
        "orig_rerun",
        "original_d76_mod_original_dir",
        D76_ORIGINAL_LOCAL,
        "d76_d75d_matchedH_replay",
        "d76_d75d_mode",
        "BGS_est_data_d76_copy.csv",
        D76_MODE,
        D76_DATA,
        D76_REPLAY_MOD,
        420,
    ),
    Probe(
        "d85_rebuild_same_stem",
        "rebuild_from_d75_mod_same_d76_stem_in_d85",
        LOCAL,
        "d76_d75d_matchedH_replay",
        "d76_d75d_mode",
        "BGS_est_data_d76_copy.csv",
        D75_MODE,
        D75_DATA,
        D75_MOD,
        420,
    ),
    Probe(
        "d85_rebuild_new_stem",
        "rebuild_from_d75_mod_new_stem_in_d85",
        LOCAL,
        "d85dposnew",
        "d85dposnew_mode",
        "BGS_est_data_d85dposnew.csv",
        D75_MODE,
        D75_DATA,
        D75_MOD,
        420,
    ),
    Probe(
        "d85_copy_generated_same_stem",
        "copy_generated_d76_mod_same_stem_in_d85",
        LOCAL,
        "d76copygen",
        "d76_d75d_mode",
        "BGS_est_data_d76_copy.csv",
        D76_MODE,
        D76_DATA,
        D76_REPLAY_MOD,
        420,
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
    stderr_path.write_text((stderr or "") + ("\nD85D_PROCESS_GROUP_TIMEOUT\n" if timed_out else ""), encoding="utf-8")
    return {
        "returncode": rc,
        "seconds": round(time.time() - start, 3),
        "timed_out": timed_out,
        "killed_process_group": killed_group,
        "stdout_log": rel(stdout_path),
        "stderr_log": rel(stderr_path),
    }


def patch_estimation(source: str, *, mode_file: str, datafile: str) -> str:
    match = re.search(r"estimation\s*\((.*?)\)\s*;", source, flags=re.S)
    if not match:
        raise RuntimeError("estimation command not found")
    body = match.group(1)
    replacements = {
        "mode_file": f"'{mode_file}'",
        "datafile": f"'{datafile}'",
        "mode_compute": "0",
        "mh_replic": "0",
        "mh_nblocks": "1",
        "mh_drop": "0",
        "cova_compute": "1",
        "lik_init": "1",
        "prefilter": "0",
    }
    for key, value in replacements.items():
        if re.search(rf"{key}\s*=", body):
            body = re.sub(rf"{key}\s*=\s*[^,\)]+", f"{key}={value}", body)
        else:
            body = body.rstrip() + f", {key}={value}"
    return source[: match.start()] + f"estimation({body});" + source[match.end() :]


def build_probe(probe: Probe) -> Path:
    if probe.workdir == D76_ORIGINAL_LOCAL:
        return probe.source_mod
    probe.workdir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(probe.source_mode, probe.workdir / f"{probe.mode_name}.mat")
    shutil.copy2(probe.source_data, probe.workdir / probe.data_name)
    if probe.style == "copy_generated_d76_mod_same_stem_in_d85":
        text = probe.source_mod.read_text(encoding="utf-8")
        text = patch_estimation(text, mode_file=probe.mode_name, datafile=probe.data_name)
    else:
        text = probe.source_mod.read_text(encoding="utf-8")
        text = patch_estimation(text, mode_file=probe.mode_name, datafile=probe.data_name)
        text = (
            "// D85D rebuilt D76 positive-control replay.\n"
            "// Rebuilt from D75 mode mod using the D76 patch-estimation contract.\n"
            "// No source YAML/data/model edit. No posterior/economic claim.\n"
            + text
        )
    mod_path = probe.workdir / f"{probe.mod_name}.mod"
    mod_path.write_text(text, encoding="utf-8")
    return mod_path


def parse_text_value(text: str, pattern: str) -> float | str:
    match = re.search(pattern, text)
    return float(match.group(1)) if match else "MISSING_VALUE"


def inspect_results(path: Path, label: str) -> dict[str, Any]:
    out: dict[str, Any] = {"results_mat": rel(path), "results_exists": path.exists()}
    if not path.exists():
        return out
    code = (
        f"load('{path}'); "
        "printf('H_DIM %dx%d\\n', rows(M_.H), columns(M_.H)); "
        "printf('H_FINITE %d/%d\\n', sum(isfinite(M_.H(:))), numel(M_.H)); "
        "printf('H_DIAG_SUM %.17g\\n', sum(diag(M_.H))); "
        "printf('EST_NVX %d\\n', estim_params_.nvx); "
        "printf('EST_NVN %d\\n', estim_params_.nvn); "
        "printf('EST_NP %d\\n', estim_params_.np); "
        "names=cellstr(M_.param_names); for nm={'lamb_cbl','NU_CBL'}; idx=find(strcmp(names,nm{1})); if ~isempty(idx); printf('PARAM_%s %.17g\\n', nm{1}, M_.params(idx(1))); end; end;"
    )
    run = run_logged_process_group(["/usr/bin/octave", "--no-gui", "--quiet", "--eval", code], f"{label}_inspect_results", 120, ROOT)
    stdout_path = ROOT / run["stdout_log"]
    stdout = stdout_path.read_text(encoding="utf-8", errors="replace") if stdout_path.exists() else ""
    out["inspect_returncode"] = run["returncode"]
    for line in stdout.splitlines():
        parts = line.strip().split(maxsplit=1)
        if len(parts) == 2:
            out[parts[0]] = parts[1]
    dim_ok = out.get("EST_NVX") == "11" and out.get("EST_NVN") == "0" and out.get("EST_NP") == "34"
    h_ok = out.get("H_DIM") == "11x11" and out.get("H_FINITE") == "121/121"
    out["gate"] = "PASS" if dim_ok and h_ok else "BLOCK"
    return out


def run_probe(probe: Probe) -> dict[str, Any]:
    mod_path = build_probe(probe)
    parser = run_logged_process_group(
        ["/usr/bin/dynare-preprocessor", mod_path.name, "onlyjson", "json=parse", "notime"],
        f"d85d_{probe.probe_id}_parser",
        90,
        probe.workdir,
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
                    f"setenv('XDG_RUNTIME_DIR','/tmp/d85d-{probe.probe_id}-runtime'); "
                    "addpath('/usr/lib/dynare/matlab'); "
                    f"dynare {mod_path.name} noclearall nograph nointeractive"
                ),
            ],
            f"d85d_{probe.probe_id}_dynare",
            probe.run_timeout,
            probe.workdir,
        )
    stdout_path = ROOT / dynare.get("stdout_log", "")
    stdout = stdout_path.read_text(encoding="utf-8", errors="replace") if stdout_path.exists() else ""
    results_path = probe.workdir / probe.mod_name / "Output" / f"{probe.mod_name}_results.mat"
    pindx_path = probe.workdir / probe.mod_name / "Output" / f"{probe.mod_name}_pindx.mat"
    params_path = probe.workdir / probe.mod_name / "Output" / f"{probe.mod_name}_params.mat"
    results = inspect_results(results_path, f"d85d_{probe.probe_id}")
    output_dir = probe.workdir / probe.mod_name / "Output"
    output_files = sorted(path.name for path in output_dir.glob("*")) if output_dir.exists() else []
    row = {
        "probe": probe.probe_id,
        "style": probe.style,
        "workdir": rel(probe.workdir),
        "mod_name": probe.mod_name,
        "parser_returncode": parser["returncode"],
        "dynare_returncode": dynare["returncode"],
        "dynare_seconds": dynare["seconds"],
        "initial_log_posterior": parse_text_value(stdout, r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)"),
        "laplace_log_data_density": parse_text_value(stdout, r"Log data density \[Laplace approximation\]\s*(?:is|=)\s*([-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?)"),
        "total_computing_time_seen": "Total computing time" in stdout,
        "params_exists": params_path.exists(),
        "pindx_exists": pindx_path.exists(),
        "results_exists": results.get("results_exists"),
        "gate": results.get("gate", "NO_RESULTS"),
        "H_DIM": results.get("H_DIM"),
        "H_FINITE": results.get("H_FINITE"),
        "EST_NVX": results.get("EST_NVX"),
        "EST_NVN": results.get("EST_NVN"),
        "EST_NP": results.get("EST_NP"),
        "PARAM_lamb_cbl": results.get("PARAM_lamb_cbl"),
        "PARAM_NU_CBL": results.get("PARAM_NU_CBL"),
        "output_files": ",".join(output_files),
        "mod_path": rel(mod_path),
        "stdout_log": dynare.get("stdout_log", ""),
        "stderr_log": dynare.get("stderr_log", ""),
    }
    detail = {"row": row, "parser": parser, "dynare": dynare, "results": results}
    (RUN / f"d85d_{probe.probe_id}_detail.json").write_text(json.dumps(detail, indent=2, default=json_default) + "\n", encoding="utf-8")
    return detail


def classify(rows: list[dict[str, Any]]) -> str:
    original_ok = any(row["probe"] == "orig_rerun" and row.get("gate") == "PASS" and row.get("dynare_returncode") == 0 for row in rows)
    local_ok = any(row["probe"] != "orig_rerun" and row.get("gate") == "PASS" and row.get("dynare_returncode") == 0 for row in rows)
    if original_ok and local_ok:
        return "D85D_D76_POSITIVE_CONTROL_REPRODUCED_PACKAGE_LOCAL"
    if original_ok:
        return "D85D_ORIGINAL_D76_REPRODUCED_PACKAGE_LOCAL_BLOCKED"
    return "D85D_ORIGINAL_D76_REPRODUCTION_BLOCKED"


def main() -> None:
    started = time.time()
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    details = [run_probe(probe) for probe in PROBES]
    rows = [detail["row"] for detail in details]
    write_tsv(SUMMARY_TSV, rows, list(rows[0].keys()))
    result = {
        "phase": "D85D",
        "verdict": classify(rows),
        "elapsed_seconds": round(time.time() - started, 3),
        "summary_tsv": rel(SUMMARY_TSV),
        "details": details,
        "nonclaims": [
            "positive-control reproduction is engineering evidence only",
            "no posterior convergence",
            "no economic comparison",
            "no final BGS truth",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps({"verdict": result["verdict"], "elapsed_seconds": result["elapsed_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
