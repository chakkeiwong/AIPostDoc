#!/usr/bin/env python3
"""D332 true shock-prefix OccBin localization."""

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

PLAN = ROOT / "docs/plans/bgs_d332_true_shock_prefix_occbin_localization_plan_2026_07_02.md"
D330 = BASE / "bgs_d330_active_lambda_dynare_same_parameter_replay_2026_07_02"
D330_GENERATED = D330 / "run/generated_mods"
D330_ZERO_DRIVER = D330_GENERATED / "d330_zero_init_same_parameter_driver.m"
D330_LAG_DRIVER = D330_GENERATED / "d330_lag_aware_driver.m"
D330_PACKAGE = D330_GENERATED / "+d330_active_lambda_same_parameter"
D330_MOD = D330_GENERATED / "d330_active_lambda_same_parameter.mod"
D330_LAG_VECTOR = D330_GENERATED / "d330_lag_aware_init_vector.m"
D331_CORRECTION = BASE / "bgs_d331_same_surface_prefix_and_pre_solver_audit_2026_07_02/d331_posthoc_prefix_correction.md"

RESULT_JSON = RUN / "d332_true_shock_prefix_occbin_localization_result.json"
MANIFEST_JSON = RUN / "d332_run_manifest.json"
SHOCK_AUDIT_TSV = RUN / "d332_shock_retention_audit.tsv"
PREFIX_TSV = RUN / "d332_prefix_ladder_summary.tsv"
BOUNDARY_TSV = RUN / "d332_prefix_boundary_summary.tsv"
CLASS_TSV = RUN / "d332_classification.tsv"
PHASE_RESULT = PKG / "d332_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d332.md"
NODE_CARD = NODE_DIR / "d332_node_001_true_shock_prefix_occbin.md"

PREFIX_HORIZONS = [1, 2, 4, 8, 16, 32, 64, 96, 128, 185]
BRANCH_SOURCES = {
    "zero": D330_ZERO_DRIVER,
    "lag_aware": D330_LAG_DRIVER,
}
RESULT_MAT_NAME = "d332_active_lambda_same_parameter_results.mat"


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
        shutil.copy2(D330_LAG_VECTOR, GENERATED / "d332_lag_aware_init_vector.m")


def filter_surprise_shocks(text: str, horizon: int) -> tuple[str, dict[str, Any]]:
    row_re = re.compile(r"^struct\('exo_id',(?P<exo>\d+),'periods',(?P<start>\d+):(?P<end>\d+),'value',(?P<value>.*?)\);\s*$")
    retained_rows = []
    dropped_rows = []
    retained_periods: list[int] = []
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
                if start <= horizon and end <= horizon:
                    retained_rows.append(line)
                    retained_periods.append(start)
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
    return "\n".join(out_lines) + "\n", audit


def make_prefix_driver(src: Path, branch: str, horizon: int) -> tuple[Path, dict[str, Any]]:
    dname = f"d332_{branch}_h{horizon}"
    text = read(src)
    text = re.sub(r"M_\.dname = '[^']+';", f"M_.dname = '{dname}';", text, count=1)
    text = text.replace("d330_lag_aware_init_vector.m", "d332_lag_aware_init_vector.m")
    text = text.replace("d330_active_lambda_same_parameter_results.mat", RESULT_MAT_NAME)
    text = re.sub(r"options_\.occbin\.simul\.check_ahead_periods = \d+;", f"options_.occbin.simul.check_ahead_periods = {max(1, min(64, horizon))};", text, count=1)
    text = re.sub(r"options_\.occbin\.simul\.periods = \d+;", f"options_.occbin.simul.periods = {horizon};", text, count=1)
    text, audit = filter_surprise_shocks(text, horizon)
    marker = "oo_ = occbin.solver(M_, oo_, options_);"
    if marker in text:
        injection = "\n".join(
            [
                "fprintf('D332_SHOCK_MATRIX_ROWS=%d\\n', size(options_.occbin.simul.SHOCKS,1));",
                "fprintf('D332_SHOCK_MATRIX_COLS=%d\\n', size(options_.occbin.simul.SHOCKS,2));",
                marker,
            ]
        )
        text = text.replace(marker, injection, 1)
    out = GENERATED / f"d332_{branch}_h{horizon}_driver.m"
    write_text(out, text)
    audit.update(
        {
            "branch": branch,
            "horizon": horizon,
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
    return out, audit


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
    if "Simulation terminated" in text:
        return "OCCBIN_SIMULATION_TERMINATED"
    if "Blanchard & Kahn conditions" in text:
        return "BK_CONDITION_FAILURE"
    if run.get("exit_code") == 0:
        return "OK"
    return "OTHER_RUNTIME_FAILURE"


def parse_printed_shock_rows(run: dict[str, Any]) -> tuple[int | str, int | str]:
    text = read(ROOT / run["stdout"])
    rows: int | str = ""
    cols: int | str = ""
    for line in text.splitlines():
        if line.startswith("D332_SHOCK_MATRIX_ROWS="):
            try:
                rows = int(line.split("=", 1)[1])
            except ValueError:
                rows = line.split("=", 1)[1]
        if line.startswith("D332_SHOCK_MATRIX_COLS="):
            try:
                cols = int(line.split("=", 1)[1])
            except ValueError:
                cols = line.split("=", 1)[1]
    return rows, cols


def inspect_prefix_mat(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {"mat_exists": False, "piecewise_rows": "", "piecewise_cols": "", "finite_piecewise": "", "finite_linear": "", "binding_count": "", "max_clamp_error": ""}
    try:
        data = sio.loadmat(path, squeeze_me=True, struct_as_record=False)
        oo = data["oo_"]
        m = data["M_"]
        endo_names = mat_names(m.endo_names)
        param_names = mat_names(m.param_names)
        n_endo = len(endo_names)

        def normalize_path_array(value: Any) -> np.ndarray:
            arr = np.asarray(value, dtype=float)
            if arr.ndim == 1:
                if arr.size == n_endo:
                    return arr.reshape(1, n_endo)
                if n_endo and arr.size % n_endo == 0:
                    return arr.reshape(-1, n_endo)
                return np.atleast_2d(arr)
            return arr

        piecewise = normalize_path_array(oo.occbin.simul.piecewise)
        linear = normalize_path_array(oo.occbin.simul.linear)
        r_idx = endo_names.index("r")
        rn_idx = endo_names.index("rn")
        x_idx = param_names.index("x_bar")
        xbar = float(np.asarray(m.params, dtype=float).reshape(-1)[x_idx])
        binding = piecewise[:, rn_idx] < xbar
        max_clamp_error = float(np.max(np.abs(piecewise[binding, r_idx] - xbar))) if np.any(binding) else 0.0
        return {
            "mat_exists": True,
            "piecewise_rows": int(piecewise.shape[0]),
            "piecewise_cols": int(piecewise.shape[1]),
            "finite_piecewise": bool(np.all(np.isfinite(piecewise))),
            "finite_linear": bool(np.all(np.isfinite(linear))),
            "binding_count": int(np.sum(binding)),
            "max_clamp_error": finite_float(max_clamp_error),
        }
    except Exception as exc:  # noqa: BLE001
        return {"mat_exists": True, "piecewise_rows": "", "piecewise_cols": "", "finite_piecewise": "", "finite_linear": "", "binding_count": "", "max_clamp_error": "", "mat_inspection_error": f"{type(exc).__name__}:{exc}"}


def boundary_rows(prefix_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows = []
    for branch in sorted({row["branch"] for row in prefix_rows}):
        b_rows = sorted([row for row in prefix_rows if row["branch"] == branch], key=lambda row: int(row["horizon"]))
        pass_h = [int(row["horizon"]) for row in b_rows if row["status"] == "PASS"]
        fail_h = [int(row["horizon"]) for row in b_rows if row["status"] != "PASS"]
        rows.append(
            {
                "branch": branch,
                "last_passing_horizon": max(pass_h) if pass_h else "",
                "first_failing_horizon": min(fail_h) if fail_h else "",
                "all_horizons_pass": not fail_h,
                "failure_classes": ",".join(sorted({str(row["error_class"]) for row in b_rows if row["status"] != "PASS"})),
            }
        )
    return rows


def write_records(result: dict[str, Any]) -> None:
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    verdict = result.get("verdict", "UNKNOWN")
    if verdict == "D332_TRUE_PREFIX_LOCALIZED_OCCBIN_PATH_BLOCKER":
        bottom = "D332 proves a true shock-prefix boundary: at least one shorter D286 shock prefix runs but longer prefixes fail under same-surface Dynare/OccBin."
    elif verdict == "D332_TRUE_PREFIX_FIRST_SHOCK_BLOCKER":
        bottom = "D332 proves the same-surface OccBin failure already occurs on the true first D286 shock prefix."
    elif verdict == "D332_TRUE_PREFIX_FULL_PATH_REOPENED":
        bottom = "D332 finds the true shock-prefix ladder including the full path can run; same-surface path comparison is reopened."
    elif verdict == "D332_BLOCKED_TRUNCATION_AUDIT":
        bottom = "D332 cannot classify prefix behavior because at least one generated prefix driver failed the shock-retention audit."
    else:
        bottom = f"D332 ended with `{verdict}`; see result JSON."
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D332 Phase Result: True Shock-Prefix OccBin Localization",
                "",
                f"Verdict: `{verdict}`",
                "",
                bottom,
                "",
                f"Shock-retention audit: `{rel(SHOCK_AUDIT_TSV)}`.",
                f"Prefix ladder: `{rel(PREFIX_TSV)}`.",
                f"Prefix boundary: `{rel(BOUNDARY_TSV)}`.",
                f"Classification: `{rel(CLASS_TSV)}`.",
                "",
                "Nonclaims: no final BGS replication, no exact OBC validation, no paper-error claim, no posterior/convergence claim, and no structural QE/CBL effect-size validation.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout: D332\n\n" + bottom + "\n", encoding="utf-8")
    NODE_CARD.write_text("# D332 Node 001: True Shock-Prefix OccBin\n\n" f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n", encoding="utf-8")


def main() -> int:
    started = time.time()
    for path in [LOGS, GENERATED, NODE_DIR]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D332",
        "objective": "true shock-prefix OccBin localization",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "platform": platform.platform(),
        "nonclaims": ["no_final_bgs_replication", "no_exact_obc_validation", "no_paper_error_claim", "no_posterior_convergence_claim", "no_structural_effect_size_validation"],
    }
    try:
        required = [PLAN, D330_ZERO_DRIVER, D330_LAG_DRIVER, D330_PACKAGE, D330_MOD, D331_CORRECTION]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result.update({"verdict": "D332_BLOCKED_MISSING_INPUTS", "missing_inputs": missing, "blocker": "missing required inputs"})
            return 1
        prepare_generated_dir()

        shock_audit_rows: list[dict[str, Any]] = []
        prefix_rows: list[dict[str, Any]] = []
        for branch, src in BRANCH_SOURCES.items():
            for horizon in PREFIX_HORIZONS:
                script, audit = make_prefix_driver(src, branch, horizon)
                shock_audit_rows.append(audit)
                if audit["truncation_status"] != "PASS":
                    continue
                timeout_seconds = 130 if horizon <= 64 else 220
                run = run_octave_driver(f"d332_{branch}_h{horizon}", script, timeout_seconds=timeout_seconds)
                printed_rows, printed_cols = parse_printed_shock_rows(run)
                mat_path = GENERATED / f"d332_{branch}_h{horizon}" / "Output" / RESULT_MAT_NAME
                mat_info = inspect_prefix_mat(mat_path)
                shock_rows_ok = isinstance(printed_rows, int) and printed_rows <= horizon and printed_rows == audit["unique_retained_period_count"]
                ok = (
                    run["exit_code"] == 0
                    and shock_rows_ok
                    and mat_info.get("mat_exists")
                    and mat_info.get("finite_piecewise") is True
                    and mat_info.get("finite_linear") is True
                )
                prefix_rows.append(
                    {
                        "branch": branch,
                        "horizon": horizon,
                        "status": "PASS" if ok else "FAIL",
                        "error_class": "OK" if ok else classify_error(run),
                        "octave_exit": run["exit_code"],
                        "timed_out": run["timed_out"],
                        "seconds": run["seconds"],
                        "printed_shock_matrix_rows": printed_rows,
                        "printed_shock_matrix_cols": printed_cols,
                        "shock_rows_ok": shock_rows_ok,
                        "mat_path": rel(mat_path),
                        "mat_exists": mat_info.get("mat_exists", False),
                        "piecewise_rows": mat_info.get("piecewise_rows", ""),
                        "piecewise_cols": mat_info.get("piecewise_cols", ""),
                        "finite_piecewise": mat_info.get("finite_piecewise", ""),
                        "finite_linear": mat_info.get("finite_linear", ""),
                        "binding_count": mat_info.get("binding_count", ""),
                        "max_clamp_error": mat_info.get("max_clamp_error", ""),
                        "mat_inspection_error": mat_info.get("mat_inspection_error", ""),
                        "stdout": run["stdout"],
                        "stderr": run["stderr"],
                    }
                )
        write_tsv(SHOCK_AUDIT_TSV, shock_audit_rows, ["branch", "horizon", "driver", "driver_sha256", "original_shock_rows", "retained_shock_rows", "dropped_shock_rows", "min_retained_period", "max_retained_period", "unique_retained_period_count", "retained_periods_beyond_horizon", "shock_block_found", "truncation_status"])
        write_tsv(PREFIX_TSV, prefix_rows, ["branch", "horizon", "status", "error_class", "octave_exit", "timed_out", "seconds", "printed_shock_matrix_rows", "printed_shock_matrix_cols", "shock_rows_ok", "mat_path", "mat_exists", "piecewise_rows", "piecewise_cols", "finite_piecewise", "finite_linear", "binding_count", "max_clamp_error", "mat_inspection_error", "stdout", "stderr"])

        truncation_failures = [row for row in shock_audit_rows if row["truncation_status"] != "PASS"]
        if truncation_failures:
            write_tsv(BOUNDARY_TSV, [], ["branch", "last_passing_horizon", "first_failing_horizon", "all_horizons_pass", "failure_classes"])
            write_tsv(CLASS_TSV, [{"check": "shock_truncation_audit", "status": "FAIL", "evidence": f"failure_count={len(truncation_failures)}"}], ["check", "status", "evidence"])
            result.update({"verdict": "D332_BLOCKED_TRUNCATION_AUDIT", "blocker": "at least one generated prefix driver failed shock-retention audit", "shock_audit_tsv": rel(SHOCK_AUDIT_TSV), "truncation_failure_count": len(truncation_failures)})
            return 1

        b_rows = boundary_rows(prefix_rows)
        write_tsv(BOUNDARY_TSV, b_rows, ["branch", "last_passing_horizon", "first_failing_horizon", "all_horizons_pass", "failure_classes"])
        any_pass = any(row["status"] == "PASS" for row in prefix_rows)
        any_fail = any(row["status"] != "PASS" for row in prefix_rows)
        full_pass = any(row["status"] == "PASS" and int(row["horizon"]) == 185 for row in prefix_rows)
        first_shock_fail_all = all(row["status"] != "PASS" for row in prefix_rows if int(row["horizon"]) == 1)
        if full_pass and not any_fail:
            verdict = "D332_TRUE_PREFIX_FULL_PATH_REOPENED"
            blocker = ""
            next_action = "run same-surface path/value replay using passing full-path output"
        elif any_pass and any_fail:
            verdict = "D332_TRUE_PREFIX_LOCALIZED_OCCBIN_PATH_BLOCKER"
            blocker = "shorter true shock prefixes can run but longer prefixes fail under same-surface OccBin"
            next_action = "binary refine around first failing true prefix and inspect ZLB/regime switch conditions"
        elif first_shock_fail_all:
            verdict = "D332_TRUE_PREFIX_FIRST_SHOCK_BLOCKER"
            blocker = "same-surface OccBin periodic failure occurs on the true first D286 shock prefix for tested branches"
            next_action = "inspect one-shock ZLB binding/relax logic, `x_bar`, `rn`, and active-surface shock magnitudes"
        else:
            verdict = "D332_TRUE_PREFIX_ALL_FAILED_NO_FIRST_ONLY_CLASSIFICATION"
            blocker = "all tested prefixes failed, but classification does not reduce to first-shock-only boundary"
            next_action = "inspect per-branch runtime logs and shock audit"
        class_rows = [
            {"check": "shock_truncation_audit", "status": "PASS", "evidence": f"rows={len(shock_audit_rows)}"},
            {"check": "any_true_prefix_passed", "status": "PASS" if any_pass else "FAIL", "evidence": f"pass_count={sum(1 for row in prefix_rows if row['status']=='PASS')}"},
            {"check": "full_path_185_passed_any_branch", "status": "PASS" if full_pass else "FAIL", "evidence": json.dumps([row for row in prefix_rows if int(row['horizon']) == 185], default=json_default)},
            {"check": "first_shock_prefix_failed_all_branches", "status": "PASS" if first_shock_fail_all else "FAIL", "evidence": json.dumps([row for row in prefix_rows if int(row['horizon']) == 1], default=json_default)},
        ]
        write_tsv(CLASS_TSV, class_rows, ["check", "status", "evidence"])
        result.update(
            {
                "verdict": verdict,
                "blocker": blocker,
                "next_action": next_action,
                "shock_audit_tsv": rel(SHOCK_AUDIT_TSV),
                "prefix_tsv": rel(PREFIX_TSV),
                "boundary_tsv": rel(BOUNDARY_TSV),
                "classification_tsv": rel(CLASS_TSV),
                "prefix_boundary": b_rows,
                "prefix_pass_count": sum(1 for row in prefix_rows if row["status"] == "PASS"),
                "prefix_fail_count": sum(1 for row in prefix_rows if row["status"] != "PASS"),
            }
        )
        return 0
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D332_RUNTIME_EXCEPTION"
        result["blocker"] = f"{type(exc).__name__}:{exc}"
        result["run_seconds"] = round(time.time() - started, 3)
        raise
    finally:
        result.setdefault("run_seconds", round(time.time() - started, 3))
        MANIFEST_JSON.write_text(json.dumps({"phase": "D332", "git_commit": result.get("git_commit"), "plan": rel(PLAN), "python_executable": sys.executable, "python_prefix": sys.prefix, "platform": platform.platform()}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_records(result)


if __name__ == "__main__":
    raise SystemExit(main())
