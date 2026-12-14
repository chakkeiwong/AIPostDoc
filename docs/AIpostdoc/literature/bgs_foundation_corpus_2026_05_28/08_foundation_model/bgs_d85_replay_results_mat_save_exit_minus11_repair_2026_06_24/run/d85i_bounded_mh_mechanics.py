#!/usr/bin/env python3
"""D85I bounded short-MH mechanics for clean paper-zero CBL candidates."""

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
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
D84_DIR = FOUNDATION / "bgs_d84_process_safe_paper_zero_cbl_repair_2026_06_24"
D85H_H2_MOD = LOCAL / "d85h031024_h2gdp0_db.mod"
D85H_H3_MOD = LOCAL / "d85h031024_h3gdp0_db.mod"

SUMMARY_TSV = RUN / "d85i_bounded_mh_mechanics_summary.tsv"
RESULT_JSON = RUN / "d85i_bounded_mh_mechanics_result.json"


@dataclass(frozen=True)
class Candidate:
    probe_id: str
    candidate_id: str
    template_mod: Path
    source_mode: Path
    source_data: Path


CANDIDATES = [
    Candidate(
        "h2mh40",
        "H2_total_incentive_zero_bounded_mh40_lyapunov_db",
        D85H_H2_MOD,
        D84_DIR / "local_inputs/d84h2zincentm/Output/d84h2zincentm_mode.mat",
        D84_DIR / "local_inputs/BGS_est_data_d84h2zincent.csv",
    ),
    Candidate(
        "h3mh40",
        "H3_full_bank_dynamics_zero_bounded_mh40_lyapunov_db",
        D85H_H3_MOD,
        D84_DIR / "local_inputs/d84h3zfullm/Output/d84h3zfullm_mode.mat",
        D84_DIR / "local_inputs/BGS_est_data_d84h3zfull.csv",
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


def finite_count(array: np.ndarray) -> str:
    return f"{int(np.isfinite(array).sum())}/{int(array.size)}"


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
    stderr_path.write_text((stderr or "") + ("\nD85I_PROCESS_GROUP_TIMEOUT\n" if timed_out else ""), encoding="utf-8")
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


def build_mod(candidate: Candidate, run_tag: str) -> tuple[str, Path]:
    stem = f"d85i{run_tag}_{candidate.probe_id}_db"
    data_name = f"BGS_est_data_{stem}.csv"
    mode_name = f"{stem}_mode"
    shutil.copy2(candidate.source_data, LOCAL / data_name)
    shutil.copy2(candidate.source_mode, LOCAL / f"{mode_name}.mat")
    text = candidate.template_mod.read_text(encoding="utf-8")
    estimation = (
        f"estimation(mode_file='{mode_name}', datafile='{data_name}', first_obs=1, "
        "nobs=187, mode_compute=0, mh_replic=40, mh_nblocks=1, mh_drop=0, "
        "mh_jscale=0.05, cova_compute=1, lik_init=2, prefilter=0, sub_draws=0, "
        "nodisplay, nograph, nodiagnostic) GDP;"
    )
    text, count = re.subn(r"estimation\s*\(.*?\)\s*(?:[A-Za-z_][A-Za-z0-9_ ]*)?;", estimation, text, count=1, flags=re.S)
    if count != 1:
        raise RuntimeError(f"expected one estimation command, found {count}")
    header = (
        "// D85I bounded short-MH mechanics from D85H clean replay template.\n"
        f"// stem = {stem}\n"
        f"// candidate_id = {candidate.candidate_id}\n"
        "// backend = lyapunov_db documented doubling backend.\n"
        "// mechanics_contract = mh_replic=40, mh_nblocks=1, no posterior/convergence claim.\n"
        "// No source YAML/data/model edits. No shocks/counterfactuals/final BGS truth claim.\n"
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
        f"d85i_{stem}_preprocessor",
        120,
        LOCAL,
    )
    driver_path = ""
    run: dict[str, Any] = {"returncode": "SKIPPED_PREPROCESSOR_FAILED", "seconds": "SKIPPED"}
    if preprocessor["returncode"] == 0:
        driver_path = rel(patch_driver(stem))
        code = (
            f"setenv('XDG_RUNTIME_DIR','/tmp/d85i-{stem}-runtime'); "
            "addpath('/usr/lib/dynare/matlab'); "
            "dynare_config(); "
            "save_default_options('-mat'); "
            f"{stem}.driver"
        )
        run = run_logged_process_group(
            ["/usr/bin/octave", "--no-gui", "--quiet", "--eval", code],
            f"d85i_{stem}_direct_driver",
            1800,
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


def read_mat(path: Path) -> dict[str, Any]:
    return {k: v for k, v in sio.loadmat(path).items() if not k.startswith("__")}


def inspect_mechanics(stem: str, run_start: float) -> dict[str, Any]:
    output = LOCAL / stem / "Output"
    metro = LOCAL / stem / "metropolis"
    chain = metro / f"{stem}_mh1_blck1.mat"
    history = metro / f"{stem}_mh_history_0.mat"
    results = output / f"{stem}_results.mat"
    mh_mode = output / f"{stem}_mh_mode.mat"
    mean = output / f"{stem}_mean.mat"
    out: dict[str, Any] = {
        "chain_file": rel(chain),
        "chain_fresh": fresh(chain, run_start),
        "history_file": rel(history),
        "history_fresh": fresh(history, run_start),
        "results_mat": rel(results),
        "results_fresh": fresh(results, run_start),
        "mh_mode_file": rel(mh_mode),
        "mh_mode_fresh": fresh(mh_mode, run_start),
        "mean_file": rel(mean),
        "mean_fresh": fresh(mean, run_start),
        "x2_shape": "",
        "x2_finite": "",
        "logpo2_shape": "",
        "logpo2_finite": "",
        "history_keys": "",
        "acceptance_hint": "",
    }
    if out["chain_fresh"]:
        data = read_mat(chain)
        if "x2" in data:
            x2 = np.asarray(data["x2"], dtype=float)
            out["x2_shape"] = "x".join(str(dim) for dim in x2.shape)
            out["x2_finite"] = finite_count(x2)
        if "logpo2" in data:
            logpo2 = np.asarray(data["logpo2"], dtype=float)
            out["logpo2_shape"] = "x".join(str(dim) for dim in logpo2.shape)
            out["logpo2_finite"] = finite_count(logpo2)
    if out["history_fresh"]:
        hist = read_mat(history)
        out["history_keys"] = ",".join(sorted(hist))
        if "record" in hist:
            text = repr(hist["record"])
            match = re.search(r"array\(\[\[([0-9.]+)\]\]\)", text)
            if match:
                out["acceptance_hint"] = match.group(1)
    return out


def parse_text_value(text: str, pattern: str) -> float | str:
    match = re.search(pattern, text)
    return float(match.group(1)) if match else "MISSING_VALUE"


def file_type(path: Path) -> str:
    if not path.exists():
        return "MISSING"
    run = run_logged_process_group(["file", str(path)], f"d85i_filetype_{path.stem}", 30, ROOT)
    stdout_path = ROOT / run["stdout_log"]
    return stdout_path.read_text(encoding="utf-8", errors="replace").strip() if stdout_path.exists() else ""


def finite_ratio_ok(value: str) -> bool:
    if not value or "/" not in value:
        return False
    left, right = value.split("/", 1)
    return left == right and left != "0"


def gate_pass(row: dict[str, Any]) -> bool:
    return bool(
        row["direct_returncode"] == 0
        and row["results_fresh"]
        and row["mh_mode_fresh"]
        and row["chain_fresh"]
        and row["history_fresh"]
        and finite_ratio_ok(str(row["x2_finite"]))
        and finite_ratio_ok(str(row["logpo2_finite"]))
    )


def run_probe(candidate: Candidate, run_tag: str) -> dict[str, Any]:
    run_start = time.time()
    stem, mod_path = build_mod(candidate, run_tag)
    run = run_direct_driver(stem)
    stdout_path = ROOT / run.get("stdout_log", "")
    stdout = stdout_path.read_text(encoding="utf-8", errors="replace") if stdout_path.exists() else ""
    output_dir = LOCAL / stem / "Output"
    results_path = output_dir / f"{stem}_results.mat"
    mechanics = inspect_mechanics(stem, run_start)
    row = {
        "probe": candidate.probe_id,
        "stem": stem,
        "candidate_id": candidate.candidate_id,
        "backend": "lyapunov_db",
        "mh_replic": 40,
        "mh_nblocks": 1,
        "cova_compute": 1,
        "lik_init": 2,
        "preprocessor_returncode": run["preprocessor_returncode"],
        "direct_returncode": run["direct_returncode"],
        "direct_seconds": run["direct_seconds"],
        "initial_log_posterior": parse_text_value(stdout, r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)"),
        "total_computing_time_seen": "Total computing time" in stdout,
        "results_file_type": file_type(results_path),
        "mod_path": rel(mod_path),
        "driver_path": run.get("driver_path", ""),
        "stdout_log": run.get("stdout_log", ""),
        "stderr_log": run.get("stderr_log", ""),
        **mechanics,
    }
    row["mechanics_gate_pass"] = gate_pass(row)
    detail = {"row": row, "run": run}
    (RUN / f"d85i_{stem}_detail.json").write_text(json.dumps(detail, indent=2, default=json_default) + "\n", encoding="utf-8")
    return detail


def classify(rows: list[dict[str, Any]]) -> str:
    if all(row.get("mechanics_gate_pass") for row in rows):
        return "D85I_BOUNDED_MH40_MECHANICS_GATE_PASS"
    if any(row.get("mechanics_gate_pass") for row in rows):
        return "D85I_PARTIAL_BOUNDED_MH40_MECHANICS_GATE_PASS"
    return "D85I_BOUNDED_MH40_MECHANICS_BLOCKED"


def main() -> None:
    started = time.time()
    run_tag = time.strftime("%H%M%S")
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    details = [run_probe(candidate, run_tag) for candidate in CANDIDATES]
    rows = [detail["row"] for detail in details]
    write_tsv(SUMMARY_TSV, rows, list(rows[0].keys()))
    result = {
        "phase": "D85I",
        "verdict": classify(rows),
        "elapsed_seconds": round(time.time() - started, 3),
        "run_tag": run_tag,
        "summary_tsv": rel(SUMMARY_TSV),
        "details": details,
        "nonclaims": [
            "40-draw short MH is mechanics only",
            "no posterior validity or convergence",
            "no model selection",
            "no economic comparison",
            "no shock extraction or counterfactual readiness",
            "no final BGS truth",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps({"verdict": result["verdict"], "elapsed_seconds": result["elapsed_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
