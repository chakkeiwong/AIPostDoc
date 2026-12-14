#!/usr/bin/env python3
"""D331 same-surface pre-solver and prefix OccBin audit."""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import os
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

PLAN = ROOT / "docs/plans/bgs_d331_same_surface_prefix_and_pre_solver_audit_plan_2026_07_02.md"
D286 = BASE / "bgs_d286_active_lambda_fresh_extraction_obc_gate_2026_07_01"
D286_RUNNER = D286 / "run/d286_active_lambda_fresh_extraction_obc_gate.py"
D286_NPZ = D286 / "run/output/d286_active_lambda_mode_fresh_active_lambda_epsd.npz"
D330 = BASE / "bgs_d330_active_lambda_dynare_same_parameter_replay_2026_07_02"
D330_GENERATED = D330 / "run/generated_mods"
D330_ZERO_DRIVER = D330_GENERATED / "d330_zero_init_same_parameter_driver.m"
D330_LAG_DRIVER = D330_GENERATED / "d330_lag_aware_driver.m"
D330_EXACT_DRIVER = D330_GENERATED / "d330_exact_name_driver.m"
D330_PACKAGE = D330_GENERATED / "+d330_active_lambda_same_parameter"
D330_MOD = D330_GENERATED / "d330_active_lambda_same_parameter.mod"
D330_LAG_VECTOR = D330_GENERATED / "d330_lag_aware_init_vector.m"

RESULT_JSON = RUN / "d331_same_surface_prefix_and_pre_solver_audit_result.json"
MANIFEST_JSON = RUN / "d331_run_manifest.json"
PRIMITIVE_TSV = RUN / "d331_pre_solver_primitive_parameter_comparison.tsv"
DERIVED_TSV = RUN / "d331_pre_solver_derived_bank_constant_comparison.tsv"
DR_TSV = RUN / "d331_pre_solver_dr_availability.tsv"
PREFIX_TSV = RUN / "d331_prefix_ladder_summary.tsv"
BOUNDARY_TSV = RUN / "d331_prefix_boundary_summary.tsv"
CLASS_TSV = RUN / "d331_classification.tsv"
PHASE_RESULT = PKG / "d331_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d331.md"
NODE_CARD = NODE_DIR / "d331_node_001_same_surface_prefix_pre_solver.md"

DERIVED_KEYS = [
    "LAMB_K",
    "NU_K",
    "NU_B",
    "NU_N",
    "OM",
    "omega",
    "MU",
    "lamb_b",
    "KB_Y",
    "BB_Y",
    "QB",
    "N_Y",
    "N_N",
    "gamma",
    "betabar",
    "R",
    "RB",
    "RK",
    "x_bar",
]
PREFIX_HORIZONS = [1, 2, 4, 8, 16, 32, 64, 96, 128, 185]
BRANCH_SOURCES = {
    "zero": D330_ZERO_DRIVER,
    "lag_aware": D330_LAG_DRIVER,
}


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


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def setup_pydsge() -> tuple[Any, dict[str, float], dict[str, float]]:
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)
    d286 = load_module(D286_RUNNER, "d331_d286")
    mod, _loaded, _names, _raw = d286.setup_active_lambda_nonlinear()
    z = np.load(D286_NPZ)
    pars = np.asarray(z["pars"], dtype=float)
    mod.set_par(pars[0], l_max=3, k_max=16)
    primitives = {str(name): float(value) for name, value in zip(mod.par_names, np.asarray(mod.par, dtype=float))}
    derived_names = [str(x) for x in mod.parafunc[0]]
    derived_vals = np.asarray(mod.parafunc[1](mod.par), dtype=float)
    derived = {name: float(value) for name, value in zip(derived_names, derived_vals)}
    return mod, primitives, derived


def mat_names(value: Any) -> list[str]:
    arr = np.asarray(value)
    if arr.ndim == 0:
        return [str(arr.item())]
    return [str(x.item() if hasattr(x, "item") else x) for x in arr.reshape(-1)]


def load_dynare_params(path: Path) -> tuple[dict[str, float], Any, Any]:
    data = sio.loadmat(path, squeeze_me=True, struct_as_record=False)
    m = data["M_"]
    oo = data["oo_"]
    names = mat_names(m.param_names)
    values = np.asarray(m.params, dtype=float).reshape(-1)
    params = {name: float(values[idx]) for idx, name in enumerate(names)}
    return params, m, oo


def compare_parameter_rows(branch: str, kind: str, keys: list[str], pyd: dict[str, float], dyn: dict[str, float]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for key in keys:
        pv = pyd.get(key, math.nan)
        dv = dyn.get(key, math.nan)
        if math.isfinite(pv) and math.isfinite(dv):
            diff = pv - dv
            abs_diff = abs(diff)
            rel_diff = abs_diff / max(1.0, abs(dv))
            status = "MATCH" if abs_diff <= 1e-8 else ("MATERIAL_DIFF" if rel_diff > 1e-4 and abs_diff > 1e-6 else "NUMERIC_DIFF")
        else:
            diff = abs_diff = rel_diff = math.nan
            status = "MISSING"
        rows.append(
            {
                "branch": branch,
                "kind": kind,
                "name": key,
                "pydsge_value": finite_float(pv),
                "dynare_value": finite_float(dv),
                "diff": finite_float(diff),
                "abs_diff": finite_float(abs_diff),
                "rel_diff_max1": finite_float(rel_diff),
                "status": status,
            }
        )
    return rows


def prepare_generated_dir() -> None:
    GENERATED.mkdir(parents=True, exist_ok=True)
    shutil.copytree(D330_PACKAGE, GENERATED / D330_PACKAGE.name, dirs_exist_ok=True)
    shutil.copy2(D330_MOD, GENERATED / D330_MOD.name)
    if D330_LAG_VECTOR.exists():
        shutil.copy2(D330_LAG_VECTOR, GENERATED / "d331_lag_aware_init_vector.m")


def rewrite_common_driver(text: str, dname: str, horizon: int | None = None) -> str:
    text = re.sub(r"M_\.dname = '[^']+';", f"M_.dname = '{dname}';", text, count=1)
    text = text.replace("d330_lag_aware_init_vector.m", "d331_lag_aware_init_vector.m")
    text = text.replace("d330_active_lambda_same_parameter_results.mat", "d331_active_lambda_same_parameter_results.mat")
    if horizon is not None:
        text = re.sub(r"options_\.occbin\.simul\.check_ahead_periods = \d+;", f"options_.occbin.simul.check_ahead_periods = {min(64, horizon)};", text, count=1)
        text = re.sub(r"options_\.occbin\.simul\.periods = \d+;", f"options_.occbin.simul.periods = {horizon};", text, count=1)
    return text


def make_pre_solver_driver(src: Path, branch: str) -> Path:
    dname = f"d331_pre_solver_{branch}"
    text = rewrite_common_driver(read(src), dname)
    marker = "oo_ = occbin.solver(M_, oo_, options_);"
    if marker not in text:
        raise RuntimeError(f"could not find occbin solver marker in {src}")
    save_block = "\n".join(
        [
            "if ~exist(M_.dname,'dir')",
            "    mkdir(M_.dname);",
            "end",
            "if ~exist([M_.dname filesep 'Output'],'dir')",
            "    mkdir([M_.dname filesep 'Output']);",
            "end",
            "save('-mat', [M_.dname filesep 'Output' filesep 'd331_pre_solver_results.mat'], 'oo_', 'M_', 'options_');",
            "fprintf('D331_PRE_SOLVER_SAVED=%s\\n', [M_.dname filesep 'Output' filesep 'd331_pre_solver_results.mat']);",
            "return;",
        ]
    )
    text = text.replace(marker, save_block, 1)
    out = GENERATED / f"d331_pre_solver_{branch}_driver.m"
    write_text(out, text)
    return out


def make_prefix_driver(src: Path, branch: str, horizon: int) -> Path:
    dname = f"d331_{branch}_h{horizon}"
    text = rewrite_common_driver(read(src), dname, horizon=horizon)
    out = GENERATED / f"d331_{branch}_h{horizon}_driver.m"
    write_text(out, text)
    return out


def run_octave_driver(label: str, script: Path, timeout_seconds: int = 180) -> dict[str, Any]:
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
    if run.get("exit_code") == 0:
        return "OK"
    return "OTHER_RUNTIME_FAILURE"


def inspect_dr(oo: Any) -> dict[str, Any]:
    out: dict[str, Any] = {
        "has_dr": hasattr(oo, "dr"),
        "has_ghx": False,
        "has_ghu": False,
        "ghx_shape": "",
        "ghu_shape": "",
        "has_order_var": False,
        "has_state_var": False,
        "usable_for_row_replay": False,
    }
    if not hasattr(oo, "dr"):
        return out
    dr = oo.dr
    for field in ["ghx", "ghu", "order_var", "state_var"]:
        out[f"has_{field}"] = hasattr(dr, field)
    if hasattr(dr, "ghx"):
        ghx = np.asarray(dr.ghx)
        out["ghx_shape"] = "x".join(str(x) for x in ghx.shape)
        out["has_ghx"] = ghx.size > 0
    if hasattr(dr, "ghu"):
        ghu = np.asarray(dr.ghu)
        out["ghu_shape"] = "x".join(str(x) for x in ghu.shape)
        out["has_ghu"] = ghu.size > 0
    out["usable_for_row_replay"] = bool(out["has_ghx"] and out["has_ghu"] and out.get("has_order_var") and out.get("has_state_var"))
    return out


def inspect_prefix_mat(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {"mat_exists": False, "piecewise_rows": "", "piecewise_cols": "", "finite_piecewise": "", "finite_linear": "", "binding_count": "", "max_clamp_error": ""}
    try:
        data = sio.loadmat(path, squeeze_me=True, struct_as_record=False)
        oo = data["oo_"]
        m = data["M_"]
        endo_names = mat_names(m.endo_names)
        param_names = mat_names(m.param_names)
        piecewise = np.asarray(oo.occbin.simul.piecewise, dtype=float)
        linear = np.asarray(oo.occbin.simul.linear, dtype=float)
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
    if verdict == "D331_PREFIX_LOCALIZED_OCCBIN_PATH_BLOCKER":
        bottom = (
            "D331 confirms the D330 same-parameter surface before the solver and localizes the remaining failure to the OccBin prefix/path ladder. "
            "This is now a regime-path convergence blocker, not a stale-parameter-surface blocker."
        )
    elif verdict == "D331_PRE_SOLVER_PARAMETER_MISMATCH":
        bottom = "D331 finds that the generated pre-solver Dynare object still does not match the pydsge active parameter surface."
    elif verdict == "D331_PREFIX_FULL_PATH_REOPENED":
        bottom = "D331 finds that the selected prefix/full ladder can run on a same-surface branch; next action is same-surface path/value replay."
    else:
        bottom = f"D331 ended with `{verdict}`; see result JSON."
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D331 Phase Result: Same-Surface Prefix And Pre-Solver Audit",
                "",
                f"Verdict: `{verdict}`",
                "",
                bottom,
                "",
                f"Primitive comparison: `{rel(PRIMITIVE_TSV)}`.",
                f"Derived comparison: `{rel(DERIVED_TSV)}`.",
                f"Decision-rule availability: `{rel(DR_TSV)}`.",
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
    SENIOR_READOUT.write_text("# Senior-PI Readout: D331\n\n" + bottom + "\n", encoding="utf-8")
    NODE_CARD.write_text("# D331 Node 001: Same-Surface Prefix/Pre-Solver\n\n" f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n", encoding="utf-8")


def main() -> int:
    started = time.time()
    for path in [LOGS, GENERATED, NODE_DIR, RUN / "mplconfig", RUN / "numba_cache"]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D331",
        "objective": "same-surface prefix and pre-solver audit",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "platform": platform.platform(),
        "nonclaims": ["no_final_bgs_replication", "no_exact_obc_validation", "no_paper_error_claim", "no_posterior_convergence_claim", "no_structural_effect_size_validation"],
    }
    try:
        required = [PLAN, D286_RUNNER, D286_NPZ, D330_ZERO_DRIVER, D330_LAG_DRIVER, D330_PACKAGE, D330_MOD]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result.update({"verdict": "D331_BLOCKED_MISSING_INPUTS", "missing_inputs": missing, "blocker": "missing required inputs"})
            return 1

        _mod, pyd_primitive, pyd_derived = setup_pydsge()
        prepare_generated_dir()

        pre_driver = make_pre_solver_driver(D330_ZERO_DRIVER, "zero")
        pre_run = run_octave_driver("d331_pre_solver_zero", pre_driver, timeout_seconds=120)
        pre_mat = GENERATED / "d331_pre_solver_zero" / "Output" / "d331_pre_solver_results.mat"
        result.update({"pre_solver_driver": rel(pre_driver), "pre_solver_run": pre_run, "pre_solver_mat": rel(pre_mat), "pre_solver_mat_exists": pre_mat.exists()})
        if pre_run["exit_code"] != 0 or not pre_mat.exists():
            result.update({"verdict": "D331_BLOCKED_PRE_SOLVER_SAVE", "blocker": "pre-solver Dynare driver did not save a usable object", "error_class": classify_error(pre_run)})
            return 1

        dyn_params, _m, oo = load_dynare_params(pre_mat)
        primitive_rows = compare_parameter_rows("pre_solver_zero", "primitive", list(pyd_primitive.keys()), pyd_primitive, dyn_params)
        derived_rows = compare_parameter_rows("pre_solver_zero", "derived", DERIVED_KEYS, pyd_derived, dyn_params)
        write_tsv(PRIMITIVE_TSV, primitive_rows, ["branch", "kind", "name", "pydsge_value", "dynare_value", "diff", "abs_diff", "rel_diff_max1", "status"])
        write_tsv(DERIVED_TSV, derived_rows, ["branch", "kind", "name", "pydsge_value", "dynare_value", "diff", "abs_diff", "rel_diff_max1", "status"])
        dr_info = inspect_dr(oo)
        write_tsv(DR_TSV, [{"branch": "pre_solver_zero", **dr_info}], ["branch", "has_dr", "has_ghx", "has_ghu", "ghx_shape", "ghu_shape", "has_order_var", "has_state_var", "usable_for_row_replay"])
        primitive_material = [row for row in primitive_rows if row["status"] == "MATERIAL_DIFF"]
        derived_material = [row for row in derived_rows if row["status"] == "MATERIAL_DIFF"]
        result.update(
            {
                "primitive_material_diff_count": len(primitive_material),
                "derived_material_diff_count": len(derived_material),
                "pre_solver_dr_info": dr_info,
                "primitive_tsv": rel(PRIMITIVE_TSV),
                "derived_tsv": rel(DERIVED_TSV),
                "dr_tsv": rel(DR_TSV),
            }
        )
        if primitive_material or derived_material:
            result.update({"verdict": "D331_PRE_SOLVER_PARAMETER_MISMATCH", "blocker": "pre-solver generated Dynare parameters mismatch pydsge active parameters"})
            return 1

        prefix_rows: list[dict[str, Any]] = []
        for branch, src in BRANCH_SOURCES.items():
            for horizon in PREFIX_HORIZONS:
                script = make_prefix_driver(src, branch, horizon)
                run = run_octave_driver(f"d331_{branch}_h{horizon}", script, timeout_seconds=160 if horizon < 128 else 220)
                mat_path = GENERATED / f"d331_{branch}_h{horizon}" / "Output" / "d331_active_lambda_same_parameter_results.mat"
                mat_info = inspect_prefix_mat(mat_path)
                ok = run["exit_code"] == 0 and mat_info.get("mat_exists") and mat_info.get("finite_piecewise") is True and mat_info.get("finite_linear") is True
                prefix_rows.append(
                    {
                        "branch": branch,
                        "horizon": horizon,
                        "status": "PASS" if ok else "FAIL",
                        "error_class": "OK" if ok else classify_error(run),
                        "octave_exit": run["exit_code"],
                        "timed_out": run["timed_out"],
                        "seconds": run["seconds"],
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
        write_tsv(PREFIX_TSV, prefix_rows, ["branch", "horizon", "status", "error_class", "octave_exit", "timed_out", "seconds", "mat_path", "mat_exists", "piecewise_rows", "piecewise_cols", "finite_piecewise", "finite_linear", "binding_count", "max_clamp_error", "mat_inspection_error", "stdout", "stderr"])
        b_rows = boundary_rows(prefix_rows)
        write_tsv(BOUNDARY_TSV, b_rows, ["branch", "last_passing_horizon", "first_failing_horizon", "all_horizons_pass", "failure_classes"])

        all_full_pass = all(row["status"] == "PASS" for row in prefix_rows if int(row["horizon"]) == 185)
        any_pass = any(row["status"] == "PASS" for row in prefix_rows)
        any_fail = any(row["status"] != "PASS" for row in prefix_rows)
        if all_full_pass:
            verdict = "D331_PREFIX_FULL_PATH_REOPENED"
            blocker = ""
            next_action = "rerun same-surface D330 row/path replay using the passing branch outputs"
            rc = 0
        elif any_pass and any_fail:
            verdict = "D331_PREFIX_LOCALIZED_OCCBIN_PATH_BLOCKER"
            blocker = "shorter prefixes can run but longer D286 active-lambda shock paths hit OccBin convergence failure"
            next_action = "localize first failing event/regime around the prefix boundary and compare pydsge/Dynare on last passing prefix"
            rc = 0
        else:
            verdict = "D331_OCCBIN_PATH_BLOCKER_AT_FIRST_PERIOD"
            blocker = "same-parameter OccBin fails even at the first tested prefix"
            next_action = "inspect active-surface ZLB constraint and one-step shock/regime feasibility before path replay"
            rc = 0
        class_rows = [
            {"check": "pre_solver_primitive_parameters", "status": "PASS", "evidence": "material_diff_count=0"},
            {"check": "pre_solver_derived_bank_constants", "status": "PASS", "evidence": "material_diff_count=0"},
            {"check": "pre_solver_decision_rule_available", "status": "PASS" if dr_info.get("usable_for_row_replay") else "FAIL", "evidence": json.dumps(dr_info, default=json_default)},
            {"check": "any_prefix_passed", "status": "PASS" if any_pass else "FAIL", "evidence": f"pass_count={sum(1 for row in prefix_rows if row['status']=='PASS')}"},
            {"check": "full_path_185_passed_all_branches", "status": "PASS" if all_full_pass else "FAIL", "evidence": json.dumps(b_rows, default=json_default)},
        ]
        write_tsv(CLASS_TSV, class_rows, ["check", "status", "evidence"])
        result.update(
            {
                "verdict": verdict,
                "blocker": blocker,
                "next_action": next_action,
                "prefix_tsv": rel(PREFIX_TSV),
                "boundary_tsv": rel(BOUNDARY_TSV),
                "classification_tsv": rel(CLASS_TSV),
                "prefix_boundary": b_rows,
                "prefix_pass_count": sum(1 for row in prefix_rows if row["status"] == "PASS"),
                "prefix_fail_count": sum(1 for row in prefix_rows if row["status"] != "PASS"),
            }
        )
        return rc
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D331_RUNTIME_EXCEPTION"
        result["blocker"] = f"{type(exc).__name__}:{exc}"
        result["run_seconds"] = round(time.time() - started, 3)
        raise
    finally:
        result.setdefault("run_seconds", round(time.time() - started, 3))
        MANIFEST_JSON.write_text(json.dumps({"phase": "D331", "git_commit": result.get("git_commit"), "plan": rel(PLAN), "python_executable": sys.executable, "python_prefix": sys.prefix, "platform": platform.platform()}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_records(result)


if __name__ == "__main__":
    raise SystemExit(main())
