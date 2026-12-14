#!/usr/bin/env python3
"""D86 H2/H3 posterior-protocol preflight with D85 Lyapunov repair."""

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
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
D84_DIR = FOUNDATION / "bgs_d84_process_safe_paper_zero_cbl_repair_2026_06_24"
D85_DIR = FOUNDATION / "bgs_d85_replay_results_mat_save_exit_minus11_repair_2026_06_24"

SUMMARY_TSV = RUN / "d86_h2_h3_posterior_preflight_summary.tsv"
RESULT_JSON = RUN / "d86_h2_h3_posterior_preflight_result.json"
AUDIT_TSV = RUN / "d86_source_artifact_audit.tsv"


@dataclass(frozen=True)
class Candidate:
    probe_id: str
    candidate_id: str
    interpretation: str
    template_mod: Path
    source_mode: Path
    source_data: Path


CANDIDATES = [
    Candidate(
        "h2",
        "H2_total_incentive_zero",
        "lamb_cbl=0 and NU_CBL=0; lagged CBL cashflow retained",
        D85_DIR / "local_inputs/d85h031024_h2gdp0_db.mod",
        D84_DIR / "local_inputs/d84h2zincentm/Output/d84h2zincentm_mode.mat",
        D84_DIR / "local_inputs/BGS_est_data_d84h2zincent.csv",
    ),
    Candidate(
        "h3",
        "H3_full_bank_dynamics_zero",
        "lamb_cbl=0 and NU_CBL=0; lagged CBL cashflow removed",
        D85_DIR / "local_inputs/d85h031024_h3gdp0_db.mod",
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


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def finite_count(array: np.ndarray) -> str:
    return f"{int(np.isfinite(array).sum())}/{int(array.size)}"


def finite_ratio_ok(value: str) -> bool:
    if not value or "/" not in value:
        return False
    left, right = value.split("/", 1)
    return left == right and left != "0"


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
    stderr_path.write_text((stderr or "") + ("\nD86_PROCESS_GROUP_TIMEOUT\n" if timed_out else ""), encoding="utf-8")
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


def read_mat(path: Path) -> dict[str, Any]:
    return {k: v for k, v in sio.loadmat(path).items() if not k.startswith("__")}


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


def file_type(path: Path) -> str:
    if not path.exists():
        return "MISSING"
    run = run_logged_process_group(["file", str(path)], f"d86_filetype_{path.stem}", 30, ROOT)
    stdout_path = ROOT / run["stdout_log"]
    return stdout_path.read_text(encoding="utf-8", errors="replace").strip() if stdout_path.exists() else ""


def octave_version() -> str:
    run = run_logged_process_group(["/usr/bin/octave", "--no-gui", "--quiet", "--eval", "disp(version)"], "d86_octave_version", 60, ROOT)
    stdout_path = ROOT / run["stdout_log"]
    return stdout_path.read_text(encoding="utf-8", errors="replace").strip() if stdout_path.exists() else "UNKNOWN"


def dynare_version() -> str:
    code = "addpath('/usr/lib/dynare/matlab'); dynare_config(); disp(dynare_version());"
    run = run_logged_process_group(["/usr/bin/octave", "--no-gui", "--quiet", "--eval", code], "d86_dynare_version", 60, ROOT)
    stdout_path = ROOT / run["stdout_log"]
    return stdout_path.read_text(encoding="utf-8", errors="replace").strip() if stdout_path.exists() else "UNKNOWN"


def source_audit() -> None:
    rows: list[dict[str, Any]] = []
    for candidate in CANDIDATES:
        for role, path in (
            ("template_mod", candidate.template_mod),
            ("source_mode", candidate.source_mode),
            ("source_data", candidate.source_data),
        ):
            rows.append({
                "candidate": candidate.candidate_id,
                "role": role,
                "path": rel(path),
                "exists": path.exists(),
                "size": path.stat().st_size if path.exists() else "MISSING",
            })
    write_tsv(AUDIT_TSV, rows, ["candidate", "role", "path", "exists", "size"])


def build_mod(
    candidate: Candidate,
    stem: str,
    mode: str,
    mh_replic: int,
    mh_nblocks: int,
    lik_init: int,
    mh_jscale: float = 0.05,
) -> Path:
    data_name = f"BGS_est_data_{stem}.csv"
    mode_name = f"{stem}_mode"
    shutil.copy2(candidate.source_data, LOCAL / data_name)
    shutil.copy2(candidate.source_mode, LOCAL / f"{mode_name}.mat")
    text = candidate.template_mod.read_text(encoding="utf-8")
    estimation = (
        f"estimation(mode_file='{mode_name}', datafile='{data_name}', first_obs=1, "
        f"nobs=187, mode_compute=0, mh_replic={mh_replic}, mh_nblocks={mh_nblocks}, "
        f"mh_drop=0, mh_jscale={mh_jscale:.16g}, cova_compute=1, lik_init={lik_init}, "
        "prefilter=0, sub_draws=0, nodisplay, nograph, nodiagnostic) GDP;"
    )
    text, count = re.subn(r"estimation\s*\(.*?\)\s*(?:[A-Za-z_][A-Za-z0-9_ ]*)?;", estimation, text, count=1, flags=re.S)
    if count != 1:
        raise RuntimeError(f"expected one estimation command, found {count}")
    header = (
        "// D86 H2/H3 posterior-protocol preflight.\n"
        f"// stem = {stem}\n"
        f"// candidate_id = {candidate.candidate_id}\n"
        f"// interpretation = {candidate.interpretation}\n"
        "// backend = lyapunov_db documented doubling backend from D85.\n"
        f"// mode = {mode}; mh_replic = {mh_replic}; mh_nblocks = {mh_nblocks}; mh_jscale = {mh_jscale:.16g}; lik_init = {lik_init}.\n"
        "// No source YAML/data/model edits. No shocks/counterfactuals/final BGS truth claim.\n"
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
        raise RuntimeError("driver patch marker not found")
    text = text.replace(marker, patch, 1)
    driver_path.write_text(text, encoding="utf-8")
    return driver_path


def run_direct_driver(stem: str, timeout_seconds: int) -> dict[str, Any]:
    preprocessor = run_logged_process_group(
        ["/usr/bin/dynare-preprocessor", f"{stem}.mod", "notime"],
        f"d86_{stem}_preprocessor",
        120,
        LOCAL,
    )
    driver_path = ""
    run: dict[str, Any] = {"returncode": "SKIPPED_PREPROCESSOR_FAILED", "seconds": "SKIPPED"}
    if preprocessor["returncode"] == 0:
        driver_path = rel(patch_driver(stem))
        code = (
            f"setenv('XDG_RUNTIME_DIR','/tmp/d86-{stem}-runtime'); "
            "addpath('/usr/lib/dynare/matlab'); "
            "dynare_config(); "
            "save_default_options('-mat'); "
            f"{stem}.driver"
        )
        run = run_logged_process_group(
            ["/usr/bin/octave", "--no-gui", "--quiet", "--eval", code],
            f"d86_{stem}_direct_driver",
            timeout_seconds,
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


def inspect_results(path: Path, label: str, run_start: float) -> dict[str, Any]:
    out: dict[str, Any] = {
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
    run = run_logged_process_group(["/usr/bin/octave", "--no-gui", "--quiet", "--eval", code], f"d86_{label}_inspect_results", 120, ROOT)
    stdout_path = ROOT / run["stdout_log"]
    stdout = stdout_path.read_text(encoding="utf-8", errors="replace") if stdout_path.exists() else ""
    for line in stdout.splitlines():
        parts = line.strip().split(maxsplit=1)
        if len(parts) == 2:
            out[parts[0]] = parts[1]
    return out


def inspect_mechanics(stem: str, run_start: float) -> dict[str, Any]:
    output = LOCAL / stem / "Output"
    metro = LOCAL / stem / "metropolis"
    chain_paths = sorted(metro.glob(f"{stem}_mh*_blck*.mat")) if metro.exists() else []
    history = metro / f"{stem}_mh_history_0.mat"
    results = output / f"{stem}_results.mat"
    mh_mode = output / f"{stem}_mh_mode.mat"
    out: dict[str, Any] = {
        "chain_file_count": len(chain_paths),
        "chain_files": ",".join(rel(path) for path in chain_paths),
        "chain_all_fresh": bool(chain_paths) and all(fresh(path, run_start) for path in chain_paths),
        "history_file": rel(history),
        "history_fresh": fresh(history, run_start),
        "results_mat": rel(results),
        "results_fresh": fresh(results, run_start),
        "mh_mode_file": rel(mh_mode),
        "mh_mode_fresh": fresh(mh_mode, run_start),
        "x2_finite_all": "",
        "logpo2_finite_all": "",
    }
    x_finite: list[str] = []
    l_finite: list[str] = []
    for path in chain_paths:
        if not fresh(path, run_start):
            continue
        data = read_mat(path)
        if "x2" in data:
            x_finite.append(f"{path.name}:{finite_count(np.asarray(data['x2'], dtype=float))}:{'x'.join(str(d) for d in np.asarray(data['x2']).shape)}")
        if "logpo2" in data:
            l_finite.append(f"{path.name}:{finite_count(np.asarray(data['logpo2'], dtype=float))}:{'x'.join(str(d) for d in np.asarray(data['logpo2']).shape)}")
    out["x2_finite_all"] = ";".join(x_finite)
    out["logpo2_finite_all"] = ";".join(l_finite)
    return out


def split_rhat(chain_paths: list[Path], run_start: float) -> dict[str, Any]:
    chains: list[np.ndarray] = []
    for path in chain_paths:
        if not fresh(path, run_start):
            continue
        data = read_mat(path)
        if "x2" in data:
            arr = np.asarray(data["x2"], dtype=float)
            if arr.ndim == 2 and arr.shape[0] >= 4:
                chains.append(arr)
    if len(chains) < 2:
        return {"rhat_status": "insufficient_chains", "chain_count": len(chains)}
    splits: list[np.ndarray] = []
    for chain in chains:
        half = chain.shape[0] // 2
        splits.append(chain[:half])
        splits.append(chain[-half:])
    n = min(split.shape[0] for split in splits)
    splits = [split[:n] for split in splits]
    data = np.stack(splits, axis=0)
    m, n, d = data.shape
    chain_means = data.mean(axis=1)
    within_vars = data.var(axis=1, ddof=1)
    within = within_vars.mean(axis=0)
    between = n * chain_means.var(axis=0, ddof=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        var_hat = ((n - 1) / n) * within + between / n
        rhat = np.sqrt(var_hat / within)
    finite = np.isfinite(rhat)
    if not np.all(finite):
        return {
            "rhat_status": "nonfinite",
            "split_chain_count": m,
            "draws_per_split": n,
            "parameter_count": d,
            "rhat_finite": f"{int(finite.sum())}/{int(rhat.size)}",
        }
    return {
        "rhat_status": "computed",
        "split_chain_count": m,
        "draws_per_split": n,
        "parameter_count": d,
        "rhat_finite": f"{int(finite.sum())}/{int(rhat.size)}",
        "rhat_max": float(np.nanmax(rhat)),
        "rhat_gt_1_1_count": int(np.sum(rhat > 1.1)),
        "rhat_gt_1_2_count": int(np.sum(rhat > 1.2)),
    }


def replay_gate_pass(row: dict[str, Any]) -> bool:
    return bool(
        row.get("direct_returncode") == 0
        and row.get("results_fresh")
        and row.get("EST_NVX") == "11"
        and row.get("EST_NVN") == "0"
        and row.get("EST_NP") == "34"
        and row.get("PARAM_lamb_cbl") == "0"
        and row.get("PARAM_NU_CBL") == "0"
    )


def mh_finite_gate_pass(row: dict[str, Any]) -> bool:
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
        row.get("direct_returncode") == 0
        and row.get("results_fresh")
        and row.get("mh_mode_fresh")
        and row.get("chain_file_count") == 2
        and row.get("chain_all_fresh")
        and x_ok
        and l_ok
    )


def readiness_pass(row: dict[str, Any]) -> bool:
    return bool(
        mh_finite_gate_pass(row)
        and row.get("rhat_status") == "computed"
        and float(row.get("rhat_max") or math.inf) <= 1.1
        and int(row.get("rhat_gt_1_1_count") or 999) == 0
    )


def run_variant(
    candidate: Candidate,
    run_tag: str,
    mode: str,
    mh_replic: int,
    mh_nblocks: int,
    lik_init: int,
    timeout: int,
    mh_jscale: float = 0.05,
) -> dict[str, Any]:
    run_start = time.time()
    stem = f"d86{run_tag}_{candidate.probe_id}_{mode}"
    mod_path = build_mod(candidate, stem, mode, mh_replic, mh_nblocks, lik_init, mh_jscale)
    run = run_direct_driver(stem, timeout)
    stdout_path = ROOT / run.get("stdout_log", "")
    stdout = stdout_path.read_text(encoding="utf-8", errors="replace") if stdout_path.exists() else ""
    output_dir = LOCAL / stem / "Output"
    results_path = output_dir / f"{stem}_results.mat"
    row: dict[str, Any] = {
        "candidate_id": candidate.candidate_id,
        "interpretation": candidate.interpretation,
        "stage": mode,
        "stem": stem,
        "backend": "lyapunov_db",
        "mh_replic": mh_replic,
        "mh_nblocks": mh_nblocks,
        "mh_jscale": mh_jscale,
        "lik_init": lik_init,
        "preprocessor_returncode": run["preprocessor_returncode"],
        "direct_returncode": run["direct_returncode"],
        "direct_seconds": run["direct_seconds"],
        "initial_log_posterior": parse_text_value(stdout, r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)"),
        "log_data_density": parse_text_value(stdout, r"Log data density (?:is|=)\s*([-+0-9.eEInf]+)"),
        "total_computing_time_seen": "Total computing time" in stdout,
        "results_file_type": file_type(results_path),
        "mod_path": rel(mod_path),
        "driver_path": run.get("driver_path", ""),
        "stdout_log": run.get("stdout_log", ""),
        "stderr_log": run.get("stderr_log", ""),
    }
    if mh_replic == 0:
        row.update(inspect_results(results_path, stem, run_start))
        row["gate_pass"] = replay_gate_pass(row)
    else:
        row.update(inspect_mechanics(stem, run_start))
        chain_paths = sorted((LOCAL / stem / "metropolis").glob(f"{stem}_mh*_blck*.mat"))
        row.update(split_rhat(chain_paths, run_start))
        row["finite_mh_gate_pass"] = mh_finite_gate_pass(row)
        row["readiness_gate_pass"] = readiness_pass(row)
    detail = {"row": row, "run": run}
    (RUN / f"d86_{stem}_detail.json").write_text(json.dumps(detail, indent=2, default=json_default) + "\n", encoding="utf-8")
    return detail


def classify(replay_rows: list[dict[str, Any]], mh_rows: list[dict[str, Any]]) -> str:
    if not all(row.get("gate_pass") for row in replay_rows):
        return "D86_H2_H3_POSTERIOR_PREFLIGHT_RUNTIME_BLOCKED"
    if not all(row.get("finite_mh_gate_pass") for row in mh_rows):
        return "D86_H2_H3_POSTERIOR_PREFLIGHT_RUNTIME_BLOCKED"
    if all(row.get("readiness_gate_pass") for row in mh_rows):
        return "D86_H2_H3_POSTERIOR_MODEL_CHOICE_READINESS_PASS"
    return "D86_H2_H3_POSTERIOR_PREFLIGHT_FINITE_BUT_CONVERGENCE_BLOCKED"


def main() -> None:
    started = time.time()
    run_tag = time.strftime("%H%M%S")
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    source_audit()
    environment = {
        "octave_version": octave_version(),
        "dynare_version": dynare_version(),
        "backend_flags": "lyapunov_fp=false; lyapunov_db=true; lyapunov_srs=false",
    }
    replay_details = [
        run_variant(candidate, run_tag, "replay", mh_replic=0, mh_nblocks=1, lik_init=1, timeout=900)
        for candidate in CANDIDATES
    ]
    replay_rows = [detail["row"] for detail in replay_details]
    mh_details: list[dict[str, Any]] = []
    if all(row.get("gate_pass") for row in replay_rows):
        mh_details = [
            run_variant(candidate, run_tag, "mh400", mh_replic=400, mh_nblocks=2, lik_init=2, timeout=2400)
            for candidate in CANDIDATES
        ]
    mh_rows = [detail["row"] for detail in mh_details]
    rows = replay_rows + mh_rows
    write_tsv(SUMMARY_TSV, rows, list(rows[0].keys()))
    result = {
        "phase": "D86",
        "verdict": classify(replay_rows, mh_rows),
        "elapsed_seconds": round(time.time() - started, 3),
        "run_tag": run_tag,
        "environment": environment,
        "source_audit": rel(AUDIT_TSV),
        "summary_tsv": rel(SUMMARY_TSV),
        "replay_details": replay_details,
        "mh_details": mh_details,
        "nonclaims": [
            "bounded posterior preflight only",
            "no posterior validity if convergence vetoes fail",
            "no final H2/H3 model choice unless readiness gates pass",
            "no economic comparison",
            "no shock extraction or counterfactual readiness",
            "no final BGS truth",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps({"verdict": result["verdict"], "elapsed_seconds": result["elapsed_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
