#!/usr/bin/env python3
"""D333 true-prefix boundary and OccBin regime diagnostic."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import platform
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
LOGS = RUN / "logs"
GENERATED = RUN / "generated_mods"
NODE_DIR = PKG / "node_cards"
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

PLAN = ROOT / "docs/plans/bgs_d333_true_prefix_boundary_regime_diagnostic_plan_2026_07_02.md"
D330 = BASE / "bgs_d330_active_lambda_dynare_same_parameter_replay_2026_07_02"
D330_GENERATED = D330 / "run/generated_mods"
D330_ZERO_DRIVER = D330_GENERATED / "d330_zero_init_same_parameter_driver.m"
D330_LAG_DRIVER = D330_GENERATED / "d330_lag_aware_driver.m"
D330_PACKAGE = D330_GENERATED / "+d330_active_lambda_same_parameter"
D330_MOD = D330_GENERATED / "d330_active_lambda_same_parameter.mod"
D330_LAG_VECTOR = D330_GENERATED / "d330_lag_aware_init_vector.m"
D332_RESULT = BASE / "bgs_d332_true_shock_prefix_occbin_localization_2026_07_02/run/d332_true_shock_prefix_occbin_localization_result.json"
D332_BOUNDARY = BASE / "bgs_d332_true_shock_prefix_occbin_localization_2026_07_02/run/d332_prefix_boundary_summary.tsv"

RESULT_JSON = RUN / "d333_true_prefix_boundary_regime_diagnostic_result.json"
MANIFEST_JSON = RUN / "d333_run_manifest.json"
SHOCK_AUDIT_TSV = RUN / "d333_shock_retention_audit.tsv"
PREFIX_TSV = RUN / "d333_prefix_ladder_summary.tsv"
BOUNDARY_TSV = RUN / "d333_prefix_boundary_summary.tsv"
LAST_PERIOD_TSV = RUN / "d333_last_printed_period_summary.tsv"
EVENT_SHOCK_TSV = RUN / "d333_event_window_shocks.tsv"
PATH_TSV = RUN / "d333_path_summary.tsv"
PERIODIC_TSV = RUN / "d333_periodic_solution_diagnostic.tsv"
CHECKAHEAD_TSV = RUN / "d333_check_ahead_sensitivity.tsv"
CLASS_TSV = RUN / "d333_classification.tsv"
PHASE_RESULT = PKG / "d333_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d333.md"
NODE_CARD = NODE_DIR / "d333_node_001_true_prefix_boundary_regime.md"

BRANCH_SOURCES = {
    "zero": D330_ZERO_DRIVER,
    "lag_aware": D330_LAG_DRIVER,
}
REFINE_HORIZONS = list(range(97, 129))
RESULT_MAT_NAME = "d333_active_lambda_same_parameter_results.mat"
EVENT_HALF_WINDOW = 5


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace") if path.exists() else ""


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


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


def json_default(obj: Any) -> Any:
    if isinstance(obj, Path):
        return rel(obj)
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.bool_):
        return bool(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    return str(obj)


def finite_float(value: Any) -> float | str:
    try:
        v = float(value)
    except Exception:
        return str(value)
    if math.isnan(v):
        return "nan"
    if math.isinf(v):
        return "inf" if v > 0 else "-inf"
    return v


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    return proc.stdout.strip() or "UNKNOWN"


def command_result(command_id: str, args: list[str], cwd: Path, timeout_seconds: int) -> dict[str, Any]:
    LOGS.mkdir(parents=True, exist_ok=True)
    stdout_path = LOGS / f"{command_id}_stdout.log"
    stderr_path = LOGS / f"{command_id}_stderr.log"
    started = time.time()
    try:
        proc = subprocess.run(args, cwd=str(cwd), timeout=timeout_seconds, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
        exit_code = proc.returncode
        stdout = proc.stdout
        stderr = proc.stderr
        timed_out = False
    except subprocess.TimeoutExpired as exc:
        exit_code = 124
        stdout = exc.stdout or ""
        stderr = (exc.stderr or "") + f"\nTIMEOUT after {timeout_seconds} seconds\n"
        timed_out = True
    stdout_path.write_text(stdout, encoding="utf-8", errors="replace")
    stderr_path.write_text(stderr, encoding="utf-8", errors="replace")
    return {
        "command_id": command_id,
        "args": " ".join(args),
        "cwd": rel(cwd),
        "exit_code": exit_code,
        "timed_out": timed_out,
        "seconds": round(time.time() - started, 3),
        "stdout": rel(stdout_path),
        "stderr": rel(stderr_path),
    }


def mat_names(value: Any) -> list[str]:
    arr = np.asarray(value)
    if arr.ndim == 0:
        return [str(arr.item())]
    return [str(x.item() if hasattr(x, "item") else x) for x in arr.reshape(-1)]


def prepare_generated_dir() -> None:
    GENERATED.mkdir(parents=True, exist_ok=True)
    shutil.copytree(D330_PACKAGE, GENERATED / D330_PACKAGE.name, dirs_exist_ok=True)
    shutil.copy2(D330_MOD, GENERATED / D330_MOD.name)
    if D330_LAG_VECTOR.exists():
        shutil.copy2(D330_LAG_VECTOR, GENERATED / "d333_lag_aware_init_vector.m")


def parse_shock_rows(text: str) -> list[dict[str, Any]]:
    row_re = re.compile(r"^struct\('exo_id',(?P<exo>\d+),'periods',(?P<start>\d+):(?P<end>\d+),'value',(?P<value>.*?)\);\s*$")
    rows: list[dict[str, Any]] = []
    in_block = False
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("M_.surprise_shocks = [ M_.surprise_shocks;"):
            in_block = True
            continue
        if in_block and stripped == "];":
            break
        if in_block:
            match = row_re.match(stripped)
            if match:
                rows.append(
                    {
                        "line": line,
                        "exo_id": int(match.group("exo")),
                        "start": int(match.group("start")),
                        "end": int(match.group("end")),
                        "value": float(match.group("value").replace("(", "").replace(")", "")),
                    }
                )
    return rows


def filter_surprise_shocks(text: str, horizon: int) -> tuple[str, dict[str, Any], list[dict[str, Any]]]:
    row_re = re.compile(r"^struct\('exo_id',(?P<exo>\d+),'periods',(?P<start>\d+):(?P<end>\d+),'value',(?P<value>.*?)\);\s*$")
    retained_rows = []
    dropped_rows = []
    retained_periods: list[int] = []
    retained_records: list[dict[str, Any]] = []
    in_block = False
    out_lines: list[str] = []
    original_rows = 0
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("M_.surprise_shocks = [ M_.surprise_shocks;"):
            in_block = True
            out_lines.append(line)
            continue
        if in_block and stripped == "];":
            in_block = False
            out_lines.append(line)
            continue
        if in_block:
            match = row_re.match(stripped)
            if match:
                original_rows += 1
                start = int(match.group("start"))
                end = int(match.group("end"))
                value = float(match.group("value").replace("(", "").replace(")", ""))
                if start <= horizon and end <= horizon:
                    retained_rows.append(line)
                    retained_periods.append(start)
                    retained_records.append({"period": start, "exo_id": int(match.group("exo")), "value": value})
                    out_lines.append(line)
                else:
                    dropped_rows.append(line)
                continue
        out_lines.append(line)
    audit = {
        "original_shock_rows": original_rows,
        "retained_shock_rows": len(retained_rows),
        "dropped_shock_rows": len(dropped_rows),
        "max_retained_period": max(retained_periods) if retained_periods else "",
        "min_retained_period": min(retained_periods) if retained_periods else "",
        "unique_retained_period_count": len(set(retained_periods)),
        "retained_periods_beyond_horizon": sum(1 for period in retained_periods if period > horizon),
        "shock_block_found": original_rows > 0,
    }
    return "\n".join(out_lines) + "\n", audit, retained_records


def make_prefix_driver(src: Path, branch: str, horizon: int, *, periodic_solution: bool = False, check_ahead: int | None = None, tag: str = "base") -> tuple[Path, dict[str, Any], list[dict[str, Any]]]:
    dname = f"d333_{branch}_{tag}_h{horizon}"
    text = read(src)
    text = re.sub(r"M_\.dname = '[^']+';", f"M_.dname = '{dname}';", text, count=1)
    text = text.replace("d330_lag_aware_init_vector.m", "d333_lag_aware_init_vector.m")
    text = text.replace("d330_active_lambda_same_parameter_results.mat", RESULT_MAT_NAME)
    ca = check_ahead if check_ahead is not None else max(1, min(64, horizon))
    text = re.sub(r"options_\.occbin\.simul\.check_ahead_periods = \d+;", f"options_.occbin.simul.check_ahead_periods = {ca};", text, count=1)
    text = re.sub(r"options_\.occbin\.simul\.periods = \d+;", f"options_.occbin.simul.periods = {horizon};", text, count=1)
    text, audit, retained = filter_surprise_shocks(text, horizon)
    marker = "oo_ = occbin.solver(M_, oo_, options_);"
    if marker in text:
        injection_lines = [
            "fprintf('D333_SHOCK_MATRIX_ROWS=%d\\n', size(options_.occbin.simul.SHOCKS,1));",
            "fprintf('D333_SHOCK_MATRIX_COLS=%d\\n', size(options_.occbin.simul.SHOCKS,2));",
            f"options_.occbin.simul.periodic_solution = {str(periodic_solution).lower()};",
            f"fprintf('D333_PERIODIC_SOLUTION=%d\\n', options_.occbin.simul.periodic_solution);",
            "fprintf('D333_CHECK_AHEAD=%d\\n', options_.occbin.simul.check_ahead_periods);",
            marker,
        ]
        text = text.replace(marker, "\n".join(injection_lines), 1)
    out = GENERATED / f"d333_{branch}_{tag}_h{horizon}_driver.m"
    write_text(out, text)
    audit.update(
        {
            "branch": branch,
            "horizon": horizon,
            "tag": tag,
            "periodic_solution": periodic_solution,
            "check_ahead": ca,
            "driver": rel(out),
            "driver_sha256": sha256(out),
            "truncation_status": "PASS"
            if audit["shock_block_found"]
            and audit["retained_shock_rows"] > 0
            and audit["retained_periods_beyond_horizon"] == 0
            and int(audit["max_retained_period"]) <= horizon
            else "FAIL",
        }
    )
    return out, audit, retained


def run_octave_driver(label: str, script: Path, timeout_seconds: int) -> dict[str, Any]:
    eval_code = f"addpath('/usr/lib/dynare/matlab'); dynare_config(); addpath(pwd); warning('off', 'Octave:shadowed-function'); run('{script.name}');"
    return command_result(label, ["timeout", str(timeout_seconds), "octave", "--no-gui", "--quiet", "--eval", eval_code], script.parent, timeout_seconds + 10)


def classify_error(run: dict[str, Any]) -> str:
    stderr = read(ROOT / run["stderr"])
    stdout = read(ROOT / run["stdout"])
    text = stderr + "\n" + stdout
    if run.get("timed_out"):
        return "TIMEOUT"
    if "periodic solution" in text:
        return "PERIODIC_SOLUTION_NO_CONVERGENCE"
    if "Did not converge -- increase maxit" in text:
        return "OCCBIN_MAXIT_NO_CONVERGENCE"
    if "Simulation terminated" in text:
        return "OCCBIN_SIMULATION_TERMINATED"
    if "Blanchard & Kahn conditions" in text:
        return "BK_CONDITION_FAILURE"
    if run.get("exit_code") == 0:
        return "OK"
    return "OTHER_RUNTIME_FAILURE"


def parse_printed_values(run: dict[str, Any], prefix: str = "D333") -> dict[str, Any]:
    text = read(ROOT / run["stdout"])
    out: dict[str, Any] = {
        "printed_shock_matrix_rows": "",
        "printed_shock_matrix_cols": "",
        "printed_periodic_solution": "",
        "printed_check_ahead": "",
        "last_printed_period": "",
    }
    period_re = re.compile(r"Period\s+(\d+)\s+of\s+(\d+)")
    periods = [int(match.group(1)) for match in period_re.finditer(text)]
    if periods:
        out["last_printed_period"] = max(periods)
    for line in text.splitlines():
        if line.startswith(f"{prefix}_SHOCK_MATRIX_ROWS="):
            out["printed_shock_matrix_rows"] = int(line.split("=", 1)[1])
        elif line.startswith(f"{prefix}_SHOCK_MATRIX_COLS="):
            out["printed_shock_matrix_cols"] = int(line.split("=", 1)[1])
        elif line.startswith(f"{prefix}_PERIODIC_SOLUTION="):
            out["printed_periodic_solution"] = int(line.split("=", 1)[1])
        elif line.startswith(f"{prefix}_CHECK_AHEAD="):
            out["printed_check_ahead"] = int(line.split("=", 1)[1])
    return out


def normalize_path_array(value: Any, n_endo: int) -> np.ndarray:
    arr = np.asarray(value, dtype=float)
    if arr.ndim == 1:
        if arr.size == n_endo:
            return arr.reshape(1, n_endo)
        if n_endo and arr.size % n_endo == 0:
            return arr.reshape(-1, n_endo)
        return np.atleast_2d(arr)
    return arr


def summarize_path(path: Path, branch: str, horizon: int, tag: str) -> dict[str, Any]:
    base = {
        "branch": branch,
        "horizon": horizon,
        "tag": tag,
        "mat_path": rel(path),
        "mat_exists": path.exists(),
        "piecewise_rows": "",
        "piecewise_cols": "",
        "finite_piecewise": "",
        "finite_linear": "",
        "binding_count": "",
        "first_binding_period": "",
        "last_binding_period": "",
        "min_rn_minus_xbar": "",
        "min_rn_minus_xbar_period": "",
        "max_abs_r_minus_xbar_when_binding": "",
        "max_abs_piecewise": "",
        "max_abs_linear": "",
        "mat_inspection_error": "",
    }
    if not path.exists():
        return base
    try:
        data = sio.loadmat(path, squeeze_me=True, struct_as_record=False)
        oo = data["oo_"]
        m = data["M_"]
        endo_names = mat_names(m.endo_names)
        param_names = mat_names(m.param_names)
        n_endo = len(endo_names)
        piecewise = normalize_path_array(oo.occbin.simul.piecewise, n_endo)
        linear = normalize_path_array(oo.occbin.simul.linear, n_endo)
        r_idx = endo_names.index("r")
        rn_idx = endo_names.index("rn")
        x_idx = param_names.index("x_bar")
        xbar = float(np.asarray(m.params, dtype=float).reshape(-1)[x_idx])
        rn_gap = piecewise[:, rn_idx] - xbar
        binding = rn_gap < 0
        min_gap_i = int(np.argmin(rn_gap)) if rn_gap.size else -1
        base.update(
            {
                "piecewise_rows": int(piecewise.shape[0]),
                "piecewise_cols": int(piecewise.shape[1]),
                "finite_piecewise": bool(np.all(np.isfinite(piecewise))),
                "finite_linear": bool(np.all(np.isfinite(linear))),
                "binding_count": int(np.sum(binding)),
                "first_binding_period": int(np.where(binding)[0][0] + 1) if np.any(binding) else "",
                "last_binding_period": int(np.where(binding)[0][-1] + 1) if np.any(binding) else "",
                "min_rn_minus_xbar": finite_float(np.min(rn_gap)) if rn_gap.size else "",
                "min_rn_minus_xbar_period": min_gap_i + 1 if min_gap_i >= 0 else "",
                "max_abs_r_minus_xbar_when_binding": finite_float(np.max(np.abs(piecewise[binding, r_idx] - xbar))) if np.any(binding) else 0.0,
                "max_abs_piecewise": finite_float(np.max(np.abs(piecewise))) if piecewise.size else "",
                "max_abs_linear": finite_float(np.max(np.abs(linear))) if linear.size else "",
            }
        )
    except Exception as exc:  # noqa: BLE001
        base["mat_inspection_error"] = f"{type(exc).__name__}:{exc}"
    return base


def run_case(branch: str, src: Path, horizon: int, *, tag: str = "base", periodic_solution: bool = False, check_ahead: int | None = None) -> tuple[dict[str, Any], dict[str, Any], list[dict[str, Any]], dict[str, Any]]:
    script, audit, retained = make_prefix_driver(src, branch, horizon, periodic_solution=periodic_solution, check_ahead=check_ahead, tag=tag)
    if audit["truncation_status"] != "PASS":
        row = {
            "branch": branch,
            "horizon": horizon,
            "tag": tag,
            "periodic_solution": periodic_solution,
            "check_ahead": audit["check_ahead"],
            "status": "FAIL",
            "error_class": "TRUNCATION_AUDIT_FAILED",
            "octave_exit": "",
            "timed_out": "",
            "seconds": "",
            "printed_shock_matrix_rows": "",
            "printed_shock_matrix_cols": "",
            "printed_periodic_solution": "",
            "printed_check_ahead": "",
            "last_printed_period": "",
            "shock_rows_ok": False,
            "stdout": "",
            "stderr": "",
        }
        return row, audit, retained, summarize_path(Path("__missing__"), branch, horizon, tag)
    timeout_seconds = 150 if horizon < 120 else 240
    run = run_octave_driver(f"d333_{branch}_{tag}_h{horizon}", script, timeout_seconds=timeout_seconds)
    printed = parse_printed_values(run)
    shock_rows_ok = (
        isinstance(printed["printed_shock_matrix_rows"], int)
        and printed["printed_shock_matrix_rows"] <= horizon
        and printed["printed_shock_matrix_rows"] == audit["unique_retained_period_count"]
    )
    mat_path = GENERATED / f"d333_{branch}_{tag}_h{horizon}" / "Output" / RESULT_MAT_NAME
    path_summary = summarize_path(mat_path, branch, horizon, tag)
    ok = (
        run["exit_code"] == 0
        and shock_rows_ok
        and path_summary.get("mat_exists") is True
        and path_summary.get("finite_piecewise") is True
        and path_summary.get("finite_linear") is True
    )
    row = {
        "branch": branch,
        "horizon": horizon,
        "tag": tag,
        "periodic_solution": periodic_solution,
        "check_ahead": audit["check_ahead"],
        "status": "PASS" if ok else "FAIL",
        "error_class": "OK" if ok else classify_error(run),
        "octave_exit": run["exit_code"],
        "timed_out": run["timed_out"],
        "seconds": run["seconds"],
        "printed_shock_matrix_rows": printed["printed_shock_matrix_rows"],
        "printed_shock_matrix_cols": printed["printed_shock_matrix_cols"],
        "printed_periodic_solution": printed["printed_periodic_solution"],
        "printed_check_ahead": printed["printed_check_ahead"],
        "last_printed_period": printed["last_printed_period"],
        "shock_rows_ok": shock_rows_ok,
        "stdout": run["stdout"],
        "stderr": run["stderr"],
    }
    return row, audit, retained, path_summary


def boundary_rows(prefix_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows = []
    base_rows = [row for row in prefix_rows if row["tag"] == "base"]
    for branch in sorted({row["branch"] for row in base_rows}):
        b_rows = sorted([row for row in base_rows if row["branch"] == branch], key=lambda row: int(row["horizon"]))
        pass_h = [int(row["horizon"]) for row in b_rows if row["status"] == "PASS"]
        fail_h = [int(row["horizon"]) for row in b_rows if row["status"] != "PASS"]
        rows.append(
            {
                "branch": branch,
                "last_passing_horizon": max(pass_h) if pass_h else "",
                "first_failing_horizon": min(fail_h) if fail_h else "",
                "all_refined_horizons_pass": not fail_h,
                "failure_classes": ",".join(sorted({str(row["error_class"]) for row in b_rows if row["status"] != "PASS"})),
            }
        )
    return rows


def event_rows(retained_by_key: dict[tuple[str, int, str], list[dict[str, Any]]], boundary: list[dict[str, Any]], prefix_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    last_period = {(row["branch"], int(row["horizon"]), row["tag"]): row.get("last_printed_period", "") for row in prefix_rows}
    for b in boundary:
        branch = b["branch"]
        centers = []
        if b["last_passing_horizon"] != "":
            centers.append(("last_passing_horizon", int(b["last_passing_horizon"]), int(b["last_passing_horizon"])))
        if b["first_failing_horizon"] != "":
            fail_h = int(b["first_failing_horizon"])
            lp = last_period.get((branch, fail_h, "base"), "")
            centers.append(("first_failing_last_printed_period", fail_h, int(lp) if lp != "" else fail_h))
            centers.append(("first_failing_horizon", fail_h, fail_h))
        for event, horizon, center in centers:
            shocks = retained_by_key.get((branch, horizon, "base"), [])
            for shock in shocks:
                period = int(shock["period"])
                if center - EVENT_HALF_WINDOW <= period <= center + EVENT_HALF_WINDOW:
                    rows.append(
                        {
                            "branch": branch,
                            "horizon": horizon,
                            "event": event,
                            "center_period": center,
                            "period": period,
                            "exo_id": shock["exo_id"],
                            "value": shock["value"],
                            "abs_value": abs(float(shock["value"])),
                        }
                    )
    return rows


def write_records(result: dict[str, Any]) -> None:
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    verdict = result.get("verdict", "UNKNOWN")
    boundaries = result.get("boundary", [])
    boundary_text = "; ".join(
        f"{row['branch']}: last pass {row['last_passing_horizon']}, first fail {row['first_failing_horizon']}"
        for row in boundaries
    ) or "no boundary rows"
    if verdict == "D333_EXACT_BOUNDARY_LOCALIZED_PERIODIC_DIAGNOSTIC_RECORDED":
        bottom = f"D333 localized the same-surface Dynare/OccBin true-prefix boundary: {boundary_text}. Periodic-solution-tolerant runs are recorded as diagnostic-only witnesses."
    elif verdict == "D333_REFINED_INTERVAL_ALL_PASS":
        bottom = f"D333 found all refined 97-128 prefixes pass; this contradicts the D332 coarse boundary and requires a rerun audit. Boundary rows: {boundary_text}."
    elif verdict == "D333_BLOCKED_TRUNCATION_AUDIT":
        bottom = "D333 cannot classify the boundary because at least one generated driver failed the shock-retention audit."
    else:
        bottom = f"D333 ended with `{verdict}`; see result JSON."
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D333 Phase Result: True Prefix Boundary And Regime Diagnostic",
                "",
                f"Verdict: `{verdict}`",
                "",
                bottom,
                "",
                f"Refined prefix ladder: `{rel(PREFIX_TSV)}`.",
                f"Boundary summary: `{rel(BOUNDARY_TSV)}`.",
                f"Last printed periods: `{rel(LAST_PERIOD_TSV)}`.",
                f"Event-window shocks: `{rel(EVENT_SHOCK_TSV)}`.",
                f"Path summary: `{rel(PATH_TSV)}`.",
                f"Periodic diagnostic: `{rel(PERIODIC_TSV)}`.",
                f"Check-ahead sensitivity: `{rel(CHECKAHEAD_TSV)}`.",
                "",
                "Nonclaims: no final BGS replication, no exact OBC validation, no paper-error claim, no posterior/convergence claim, no structural QE/CBL effect-size validation, and no promotion of periodic-solution-tolerant paths.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout: D333\n\n" + bottom + "\n", encoding="utf-8")
    NODE_CARD.write_text("# D333 Node 001: True Prefix Boundary And Regime\n\n" f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n", encoding="utf-8")


def main() -> int:
    started = time.time()
    for path in [LOGS, GENERATED, NODE_DIR]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D333",
        "objective": "true prefix boundary and OccBin regime diagnostic",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "platform": platform.platform(),
        "nonclaims": [
            "no_final_bgs_replication",
            "no_exact_obc_validation",
            "no_paper_error_claim",
            "no_posterior_convergence_claim",
            "no_structural_effect_size_validation",
            "no_periodic_solution_promotion",
        ],
    }
    try:
        required = [PLAN, D330_ZERO_DRIVER, D330_LAG_DRIVER, D330_PACKAGE, D330_MOD, D332_RESULT, D332_BOUNDARY]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result.update({"verdict": "D333_BLOCKED_MISSING_INPUTS", "missing_inputs": missing, "blocker": "missing required inputs"})
            return 1
        prepare_generated_dir()

        shock_audit_rows: list[dict[str, Any]] = []
        prefix_rows: list[dict[str, Any]] = []
        path_rows: list[dict[str, Any]] = []
        retained_by_key: dict[tuple[str, int, str], list[dict[str, Any]]] = {}

        for branch, src in BRANCH_SOURCES.items():
            for horizon in REFINE_HORIZONS:
                row, audit, retained, path_summary = run_case(branch, src, horizon)
                shock_audit_rows.append(audit)
                prefix_rows.append(row)
                path_rows.append(path_summary)
                retained_by_key[(branch, horizon, "base")] = retained

        truncation_failures = [row for row in shock_audit_rows if row["truncation_status"] != "PASS"]
        if truncation_failures:
            write_tsv(SHOCK_AUDIT_TSV, shock_audit_rows, ["branch", "horizon", "tag", "periodic_solution", "check_ahead", "driver", "driver_sha256", "original_shock_rows", "retained_shock_rows", "dropped_shock_rows", "min_retained_period", "max_retained_period", "unique_retained_period_count", "retained_periods_beyond_horizon", "shock_block_found", "truncation_status"])
            result.update({"verdict": "D333_BLOCKED_TRUNCATION_AUDIT", "blocker": "at least one generated prefix driver failed shock-retention audit", "truncation_failure_count": len(truncation_failures)})
            return 1

        boundary = boundary_rows(prefix_rows)

        periodic_rows: list[dict[str, Any]] = []
        checkahead_rows: list[dict[str, Any]] = []
        for b in boundary:
            branch = b["branch"]
            src = BRANCH_SOURCES[branch]
            diag_horizons = []
            if b["first_failing_horizon"] != "":
                diag_horizons.append(int(b["first_failing_horizon"]))
            diag_horizons.append(185)
            for horizon in sorted(set(diag_horizons)):
                row, audit, retained, path_summary = run_case(branch, src, horizon, tag="periodic_true", periodic_solution=True)
                shock_audit_rows.append(audit)
                prefix_rows.append(row)
                periodic_rows.append(row)
                path_rows.append(path_summary)
                retained_by_key[(branch, horizon, "periodic_true")] = retained
            if b["first_failing_horizon"] != "":
                horizon = int(b["first_failing_horizon"])
                row, audit, retained, path_summary = run_case(branch, src, horizon, tag="full_checkahead", check_ahead=horizon)
                shock_audit_rows.append(audit)
                prefix_rows.append(row)
                checkahead_rows.append(row)
                path_rows.append(path_summary)
                retained_by_key[(branch, horizon, "full_checkahead")] = retained

        event = event_rows(retained_by_key, boundary, prefix_rows)
        last_period_rows = [
            {
                "branch": row["branch"],
                "horizon": row["horizon"],
                "tag": row["tag"],
                "status": row["status"],
                "error_class": row["error_class"],
                "last_printed_period": row["last_printed_period"],
                "stdout": row["stdout"],
                "stderr": row["stderr"],
            }
            for row in prefix_rows
        ]

        write_tsv(SHOCK_AUDIT_TSV, shock_audit_rows, ["branch", "horizon", "tag", "periodic_solution", "check_ahead", "driver", "driver_sha256", "original_shock_rows", "retained_shock_rows", "dropped_shock_rows", "min_retained_period", "max_retained_period", "unique_retained_period_count", "retained_periods_beyond_horizon", "shock_block_found", "truncation_status"])
        write_tsv(PREFIX_TSV, prefix_rows, ["branch", "horizon", "tag", "periodic_solution", "check_ahead", "status", "error_class", "octave_exit", "timed_out", "seconds", "printed_shock_matrix_rows", "printed_shock_matrix_cols", "printed_periodic_solution", "printed_check_ahead", "last_printed_period", "shock_rows_ok", "stdout", "stderr"])
        write_tsv(BOUNDARY_TSV, boundary, ["branch", "last_passing_horizon", "first_failing_horizon", "all_refined_horizons_pass", "failure_classes"])
        write_tsv(LAST_PERIOD_TSV, last_period_rows, ["branch", "horizon", "tag", "status", "error_class", "last_printed_period", "stdout", "stderr"])
        write_tsv(EVENT_SHOCK_TSV, event, ["branch", "horizon", "event", "center_period", "period", "exo_id", "value", "abs_value"])
        write_tsv(PATH_TSV, path_rows, ["branch", "horizon", "tag", "mat_path", "mat_exists", "piecewise_rows", "piecewise_cols", "finite_piecewise", "finite_linear", "binding_count", "first_binding_period", "last_binding_period", "min_rn_minus_xbar", "min_rn_minus_xbar_period", "max_abs_r_minus_xbar_when_binding", "max_abs_piecewise", "max_abs_linear", "mat_inspection_error"])
        write_tsv(PERIODIC_TSV, periodic_rows, ["branch", "horizon", "tag", "periodic_solution", "check_ahead", "status", "error_class", "octave_exit", "timed_out", "seconds", "printed_shock_matrix_rows", "printed_shock_matrix_cols", "printed_periodic_solution", "printed_check_ahead", "last_printed_period", "shock_rows_ok", "stdout", "stderr"])
        write_tsv(CHECKAHEAD_TSV, checkahead_rows, ["branch", "horizon", "tag", "periodic_solution", "check_ahead", "status", "error_class", "octave_exit", "timed_out", "seconds", "printed_shock_matrix_rows", "printed_shock_matrix_cols", "printed_periodic_solution", "printed_check_ahead", "last_printed_period", "shock_rows_ok", "stdout", "stderr"])

        all_base_pass = all(row["status"] == "PASS" for row in prefix_rows if row["tag"] == "base")
        any_boundary = any(row["first_failing_horizon"] != "" for row in boundary)
        if all_base_pass:
            verdict = "D333_REFINED_INTERVAL_ALL_PASS"
            blocker = "D333 97-128 refined interval all passed, conflicting with D332 h128 failure"
            next_action = "rerun D332/D333 with same generated driver diff and check-ahead audit"
        elif any_boundary:
            verdict = "D333_EXACT_BOUNDARY_LOCALIZED_PERIODIC_DIAGNOSTIC_RECORDED"
            blocker = "same-surface Dynare/OccBin has a localized periodic-regime failure on true shock prefix"
            next_action = "compare pydsge and Dynare on last passing same-surface prefix; inspect first-fail event and decide whether this is OBC-algorithm mismatch or model-surface issue"
        else:
            verdict = "D333_BOUNDARY_UNCLASSIFIED"
            blocker = "refined runs failed but boundary rows did not classify first failing horizon"
            next_action = "inspect D333 prefix logs and truncation audit"
        class_rows = [
            {"check": "truncation_audit", "status": "PASS", "evidence": f"rows={len(shock_audit_rows)}"},
            {"check": "exact_boundary_found", "status": "PASS" if any_boundary else "FAIL", "evidence": json.dumps(boundary, default=json_default)},
            {"check": "periodic_solution_diagnostic_recorded", "status": "PASS" if periodic_rows else "FAIL", "evidence": f"rows={len(periodic_rows)}"},
            {"check": "check_ahead_sensitivity_recorded", "status": "PASS" if checkahead_rows else "FAIL", "evidence": f"rows={len(checkahead_rows)}"},
            {"check": "periodic_solution_not_promoted", "status": "PASS", "evidence": "periodic_solution=true rows are explanatory only"},
        ]
        write_tsv(CLASS_TSV, class_rows, ["check", "status", "evidence"])
        result.update(
            {
                "verdict": verdict,
                "blocker": blocker,
                "next_action": next_action,
                "boundary": boundary,
                "shock_audit_tsv": rel(SHOCK_AUDIT_TSV),
                "prefix_tsv": rel(PREFIX_TSV),
                "boundary_tsv": rel(BOUNDARY_TSV),
                "last_period_tsv": rel(LAST_PERIOD_TSV),
                "event_shock_tsv": rel(EVENT_SHOCK_TSV),
                "path_tsv": rel(PATH_TSV),
                "periodic_tsv": rel(PERIODIC_TSV),
                "checkahead_tsv": rel(CHECKAHEAD_TSV),
                "classification_tsv": rel(CLASS_TSV),
                "base_pass_count": sum(1 for row in prefix_rows if row["tag"] == "base" and row["status"] == "PASS"),
                "base_fail_count": sum(1 for row in prefix_rows if row["tag"] == "base" and row["status"] != "PASS"),
                "periodic_pass_count": sum(1 for row in periodic_rows if row["status"] == "PASS"),
                "periodic_fail_count": sum(1 for row in periodic_rows if row["status"] != "PASS"),
            }
        )
        return 0
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D333_RUNTIME_EXCEPTION"
        result["blocker"] = f"{type(exc).__name__}:{exc}"
        result["run_seconds"] = round(time.time() - started, 3)
        raise
    finally:
        result.setdefault("run_seconds", round(time.time() - started, 3))
        MANIFEST_JSON.write_text(json.dumps({"phase": "D333", "git_commit": result.get("git_commit"), "plan": rel(PLAN), "python_executable": sys.executable, "python_prefix": sys.prefix, "platform": platform.platform()}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_records(result)


if __name__ == "__main__":
    raise SystemExit(main())
