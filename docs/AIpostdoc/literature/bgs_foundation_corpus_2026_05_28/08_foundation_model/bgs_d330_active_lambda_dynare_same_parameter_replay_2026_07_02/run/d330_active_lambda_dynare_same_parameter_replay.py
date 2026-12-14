#!/usr/bin/env python3
"""D330 active-lambda Dynare same-parameter replay.

Regenerate a package-local Dynare/OccBin comparator from the D318 template, but
overwrite all D286 pydsge active-lambda primitive parameters before Dynare's
derived-parameter formulas. Then audit the generated surface and, only if it
matches, replay the D325-style transition-row comparison.
"""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
import re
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

PLAN = ROOT / "docs/plans/bgs_d330_active_lambda_dynare_same_parameter_replay_plan_2026_07_02.md"
D286 = BASE / "bgs_d286_active_lambda_fresh_extraction_obc_gate_2026_07_01"
D286_RUNNER = D286 / "run/d286_active_lambda_fresh_extraction_obc_gate.py"
D286_NPZ = D286 / "run/output/d286_active_lambda_mode_fresh_active_lambda_epsd.npz"
D318 = BASE / "bgs_d318_same_surface_official_mask_occbin_comparator_preflight_2026_07_02"
D318_BASE_MOD = D318 / "run/generated_mods/d318_base_al_obc.mod"

PYDSGE_PYTHON = Path("/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python")

RESULT_JSON = RUN / "d330_active_lambda_dynare_same_parameter_replay_result.json"
MANIFEST_JSON = RUN / "d330_run_manifest.json"
PATCH_TSV = RUN / "d330_primitive_assignment_patch.tsv"
PYDSGE_STATE_TSV = RUN / "d330_pydsge_state_order.tsv"
DYNARE_ENDO_TSV = RUN / "d330_dynare_endo_order.tsv"
MAPPING_TSV = RUN / "d330_initial_state_mapping.tsv"
RUN_TSV = RUN / "d330_occbin_run_summary.tsv"
PRIMITIVE_TSV = RUN / "d330_primitive_parameter_comparison.tsv"
DERIVED_TSV = RUN / "d330_derived_bank_constant_comparison.tsv"
BANK_COEFF_TSV = RUN / "d330_bank_structural_coefficient_comparison.tsv"
ROW_TSV = RUN / "d330_row_coefficient_alignment.tsv"
TOP_COEF_TSV = RUN / "d330_top_coefficient_differences.tsv"
VALUE_TSV = RUN / "d330_first_step_value_decomposition.tsv"
COLUMN_TSV = RUN / "d330_column_coverage.tsv"
CLASS_TSV = RUN / "d330_classification.tsv"
PHASE_RESULT = PKG / "d330_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d330.md"
NODE_CARD = NODE_DIR / "d330_node_001_active_lambda_same_parameter_replay.md"

SHOCKS = ["e_z", "e_u", "e_g", "e_i", "e_r", "e_p", "e_w", "e_lk", "e_qe_b", "e_qe_k", "e_cbl"]
SIM_PERIODS = 185
CHECK_AHEAD = 64
TARGET_ROWS = ["mu", "nu_b", "nu_k", "q", "rk", "i", "di", "wh", "w", "c", "c_r", "y", "rn", "r", "Pi"]
OBS_ROWS = ["GDP", "Cons", "Inv", "Wage", "FFR", "Infl", "GZSpread", "CBL"]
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


def numeric(value: Any, default: float = math.inf) -> float:
    try:
        out = float(value)
    except Exception:
        return default
    return out if math.isfinite(out) else default


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    return proc.stdout.strip() or "UNKNOWN"


def command_result(command_id: str, args: list[str], cwd: Path, timeout_seconds: int, env: dict[str, str] | None = None) -> dict[str, Any]:
    LOGS.mkdir(parents=True, exist_ok=True)
    stdout_path = LOGS / f"{command_id}_stdout.log"
    stderr_path = LOGS / f"{command_id}_stderr.log"
    started = time.time()
    try:
        proc = subprocess.run(args, cwd=str(cwd), timeout=timeout_seconds, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False, env=env)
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


def setup_pydsge() -> tuple[Any, dict[str, float], dict[str, float], np.ndarray, np.ndarray]:
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)
    d286 = load_module(D286_RUNNER, "d330_d286")
    mod, _loaded, _names, _raw = d286.setup_active_lambda_nonlinear()
    z = np.load(D286_NPZ)
    pars = np.asarray(z["pars"], dtype=float)
    init = np.asarray(z["init"], dtype=float)
    resid = np.asarray(z["resid"], dtype=float)
    mod.set_par(pars[0], l_max=3, k_max=16)
    primitives = {str(name): float(value) for name, value in zip(mod.par_names, np.asarray(mod.par, dtype=float))}
    derived_names = [str(x) for x in mod.parafunc[0]]
    derived_vals = np.asarray(mod.parafunc[1](mod.par), dtype=float)
    derived = {name: float(value) for name, value in zip(derived_names, derived_vals)}
    return mod, primitives, derived, init, resid


def compact_period_value_pairs(values: np.ndarray) -> tuple[list[str], list[str]]:
    periods: list[str] = []
    vals: list[str] = []
    arr = np.asarray(values, dtype=float)
    start = 0
    while start < len(arr):
        value = arr[start]
        end = start
        while end + 1 < len(arr) and arr[end + 1] == value:
            end += 1
        periods.append(str(start + 1) if start == end else f"{start + 1}:{end + 1}")
        vals.append(f"{value:.17g}")
        start = end + 1
    return periods, vals


def shock_block(arr: np.ndarray) -> str:
    lines = ["shocks(surprise);"]
    for idx, shock in enumerate(SHOCKS):
        col = np.asarray(arr[:, idx], dtype=float)
        if not np.any(np.abs(col) > 1e-12):
            continue
        periods, values = compact_period_value_pairs(col)
        lines.append(f"  var {shock};")
        lines.append("  periods " + ", ".join(periods) + ";")
        lines.append("  values " + ", ".join(values) + ";")
    lines.append("end;")
    return "\n".join(lines)


def patch_mod_with_primitives(base_text: str, primitives: dict[str, float], resid: np.ndarray) -> tuple[str, list[dict[str, Any]]]:
    text = re.sub(r"\nsteady;\n\nshocks\(surprise\);.*?\nend;\n\noccbin_setup;\noccbin_solver\(simul_periods=185, simul_check_ahead_periods=64\);\n?\s*$", "", base_text, flags=re.S)
    rows: list[dict[str, Any]] = []
    for name, value in primitives.items():
        pattern = re.compile(rf"(?m)^(?P<prefix>{re.escape(name)}\s*=\s*)(?P<old>[^;\n]+)(?P<suffix>;[^\n]*)?$")
        match = pattern.search(text)
        if not match:
            rows.append({"parameter": name, "pydsge_value": value, "old_assignment": "", "new_assignment": "", "status": "MISSING_ASSIGNMENT"})
            continue
        old_assignment = match.group(0)
        suffix = match.group("suffix") or ";"
        comment = ""
        if "//" in suffix:
            comment = " //" + suffix.split("//", 1)[1]
        new_assignment = f"{name} = {value:.17g}; // D330 active-lambda pydsge primitive overwrite{comment}"
        text = text[: match.start()] + new_assignment + text[match.end() :]
        rows.append({"parameter": name, "pydsge_value": value, "old_assignment": old_assignment, "new_assignment": new_assignment, "status": "PATCHED"})
    text = text.replace("D318 same-surface official-mask OccBin comparator preflight", "D330 active-lambda same-parameter OccBin replay")
    text += f"""

// D330 active-lambda same-parameter replay.
// Primitive calibration assignments above are overwritten from D286 pydsge
// active-lambda parameters before derived calibration formulas.
steady;

{shock_block(np.asarray(resid[0], dtype=float))}

occbin_setup;
occbin_solver(simul_periods={SIM_PERIODS}, simul_check_ahead_periods={CHECK_AHEAD});
"""
    return text, rows


def build_base_mod(primitives: dict[str, float], resid: np.ndarray) -> tuple[Path, list[dict[str, Any]]]:
    if not D318_BASE_MOD.exists():
        raise FileNotFoundError(D318_BASE_MOD)
    GENERATED.mkdir(parents=True, exist_ok=True)
    text, rows = patch_mod_with_primitives(read(D318_BASE_MOD), primitives, resid)
    out = GENERATED / "d330_active_lambda_same_parameter.mod"
    write_text(out, text)
    return out, rows


def parse_driver_names(driver_path: Path) -> tuple[list[str], list[str]]:
    text = read(driver_path)
    endo_pairs = re.findall(r"M_\.endo_names\((\d+)\) = \{'([^']+)'\};", text)
    exo_pairs = re.findall(r"M_\.exo_names\((\d+)\) = \{'([^']+)'\};", text)
    endo = [name for _idx, name in sorted(((int(idx), name) for idx, name in endo_pairs), key=lambda x: x[0])]
    exo = [name for _idx, name in sorted(((int(idx), name) for idx, name in exo_pairs), key=lambda x: x[0])]
    return endo, exo


def make_mapping(pydsge_states: list[str], dynare_endo: list[str], init: np.ndarray, mode: str) -> tuple[np.ndarray, list[dict[str, Any]]]:
    pydsge_pos = {name: idx for idx, name in enumerate(pydsge_states)}
    rows: list[dict[str, Any]] = []
    dyn_init = np.zeros(len(dynare_endo), dtype=float)
    init_vec = np.asarray(init[0], dtype=float)
    used_pydsge: set[str] = set()
    aux_map = {
        "AUX_ENDO_LAG_52_1": "eps_qe_b_GDP_LAG1",
        "AUX_ENDO_LAG_54_1": "eps_qe_k_GDP_LAG1",
        "AUX_EXO_LAG_91_0": "e_p_VAR",
        "AUX_EXO_LAG_92_0": "e_w_VAR",
    }
    for d_idx, name in enumerate(dynare_endo):
        status = "dynare_only_zero_filled"
        p_idx: int | str = ""
        p_name = ""
        value = 0.0
        if name in pydsge_pos:
            p_name = name
            p_idx = pydsge_pos[name]
            value = float(init_vec[p_idx])
            status = "mapped_exact_name"
        elif mode == "lag_aware" and f"{name}_lag" in pydsge_pos:
            p_name = f"{name}_lag"
            p_idx = pydsge_pos[p_name]
            value = float(init_vec[p_idx])
            status = "mapped_pydsge_lag_to_dynare_initial_current"
        elif mode == "lag_aware" and name in aux_map and aux_map[name] in pydsge_pos:
            p_name = aux_map[name]
            p_idx = pydsge_pos[p_name]
            value = float(init_vec[p_idx])
            status = "mapped_generated_aux_from_pydsge_state"
        if p_name:
            used_pydsge.add(p_name)
            dyn_init[d_idx] = value
        rows.append(
            {
                "mapping_mode": mode,
                "dynare_index_1based": d_idx + 1,
                "dynare_name": name,
                "pydsge_index_0based": p_idx,
                "pydsge_name": p_name,
                "init_value": value,
                "abs_init_value": abs(value),
                "mapping_status": status,
            }
        )
    dynare_set = set(dynare_endo)
    for p_idx, name in enumerate(pydsge_states):
        if name not in dynare_set and name not in used_pydsge:
            value = float(init_vec[p_idx])
            rows.append(
                {
                    "mapping_mode": mode,
                    "dynare_index_1based": "",
                    "dynare_name": "",
                    "pydsge_index_0based": p_idx,
                    "pydsge_name": name,
                    "init_value": value,
                    "abs_init_value": abs(value),
                    "mapping_status": "pydsge_only_unmapped",
                }
            )
    return dyn_init, rows


def write_octave_vector(path: Path, var_name: str, vec: np.ndarray) -> None:
    values = " ".join(f"{float(x):.17g}" for x in np.asarray(vec, dtype=float).reshape(-1))
    write_text(path, f"{var_name} = [{values}]';\n")


def normalize_driver_for_direct_run(driver_path: Path) -> None:
    text = read(driver_path)
    mkdir_block = "if ~exist([M_.dname filesep 'Output'],'dir')\n    mkdir(M_.dname,'Output');\nend"
    fixed = (
        "if ~exist(M_.dname,'dir')\n"
        "    mkdir(M_.dname);\n"
        "end\n"
        "if ~exist([M_.dname filesep 'Output'],'dir')\n"
        "    mkdir([M_.dname filesep 'Output']);\n"
        "end"
    )
    text = text.replace(mkdir_block, fixed)
    text = re.sub(r"save\(\[M_\.dname filesep 'Output' filesep '([^']+)'\], 'oo_', 'M_', 'options_'\);", r"save('-mat', [M_.dname filesep 'Output' filesep '\1'], 'oo_', 'M_', 'options_');", text)
    text = re.sub(r"save\(\[M_\.dname filesep 'Output' filesep '([^']+)'\], '([^']+)', '-append'\);", r"save('-mat', [M_.dname filesep 'Output' filesep '\1'], '\2', '-append');", text)
    write_text(driver_path, text)


def make_standalone_driver(driver_path: Path, label: str, branch_dname: str) -> Path:
    original = read(driver_path)
    marker = "global_initialization;"
    if marker not in original:
        raise RuntimeError("could not find global_initialization marker")
    injected = "\n".join([marker, f"M_.dname = '{branch_dname}';", f"fprintf('D330_BRANCH_DNAME=%s\\n', M_.dname);"])
    standalone = original.replace(marker, injected, 1)
    out = driver_path.parent.parent / f"d330_{label}_driver.m"
    write_text(out, standalone)
    normalize_driver_for_direct_run(out)
    return out


def make_patched_driver(driver_path: Path, dyn_init: np.ndarray, label: str, branch_dname: str) -> Path:
    out = make_standalone_driver(driver_path, label, branch_dname)
    original = read(out)
    vector_path = out.parent / f"d330_{label}_init_vector.m"
    write_octave_vector(vector_path, "d330_nonzero_endo_init", dyn_init)
    marker = "oo_ = occbin.solver(M_, oo_, options_);"
    if marker not in original:
        raise RuntimeError("could not find occbin.solver marker")
    injection = "\n".join(
        [
            f"run('d330_{label}_init_vector.m');",
            "options_.occbin.simul.endo_init = d330_nonzero_endo_init;",
            "fprintf('D330_ENDO_INIT_NORM=%.17g\\n', norm(options_.occbin.simul.endo_init));",
            "fprintf('D330_ENDO_INIT_MAXABS=%.17g\\n', max(abs(options_.occbin.simul.endo_init)));",
            marker,
        ]
    )
    write_text(out, original.replace(marker, injection, 1))
    normalize_driver_for_direct_run(out)
    return out


def run_octave_driver(label: str, script_name: str, cwd: Path, timeout_seconds: int = 500) -> dict[str, Any]:
    eval_code = f"addpath('/usr/lib/dynare/matlab'); dynare_config(); addpath(pwd); warning('off', 'Octave:shadowed-function'); run('{script_name}');"
    return command_result(f"d330_{label}_octave", ["timeout", str(timeout_seconds), "octave", "--no-gui", "--quiet", "--eval", eval_code], cwd, timeout_seconds + 20)


def extract_result(label: str, results_mat: Path, cwd: Path) -> dict[str, Any]:
    code = f"""
try
  load('{results_mat}');
  endo_names = cellstr(M_.endo_names);
  param_names = cellstr(M_.param_names);
  piecewise = oo_.occbin.simul.piecewise;
  linear = oo_.occbin.simul.linear;
  x_idx = find(strcmp(param_names,'x_bar'));
  r_idx = find(strcmp(endo_names,'r'));
  rn_idx = find(strcmp(endo_names,'rn'));
  xbar = M_.params(x_idx);
  r_path = piecewise(:, r_idx);
  rn_path = piecewise(:, rn_idx);
  binding = (rn_path < xbar);
  max_clamp_error = 0;
  if any(binding)
    max_clamp_error = max(abs(r_path(binding) - xbar));
  endif
  printf('label={label}\\n');
  printf('piecewise_rows=%d\\n', rows(piecewise));
  printf('piecewise_cols=%d\\n', columns(piecewise));
  printf('finite_piecewise=%d\\n', all(isfinite(piecewise(:))));
  printf('finite_linear=%d\\n', all(isfinite(linear(:))));
  printf('x_bar=%.17g\\n', xbar);
  printf('binding_count=%d\\n', sum(binding));
  printf('max_clamp_error=%.17g\\n', max_clamp_error);
catch err
  disp(err.message);
  exit(1);
end_try_catch
"""
    return command_result(f"d330_{label}_extract", ["timeout", "120", "octave", "--no-gui", "--quiet", "--eval", code], cwd, 130)


def parse_extract(run: dict[str, Any]) -> dict[str, str]:
    text = read(ROOT / run["stdout"])
    values: dict[str, str] = {}
    for line in text.splitlines():
        if "=" in line:
            key, value = line.split("=", 1)
            values[key.strip()] = value.strip()
    return values


def mat_names(value: Any) -> list[str]:
    arr = np.asarray(value)
    if arr.ndim == 0:
        return [str(arr.item())]
    return [str(x.item() if hasattr(x, "item") else x) for x in arr.reshape(-1)]


def load_dynare_branch(path: Path) -> dict[str, Any]:
    data = sio.loadmat(path, squeeze_me=True, struct_as_record=False)
    m = data["M_"]
    oo = data["oo_"]
    opts = data["options_"]
    names = mat_names(m.endo_names)
    exo_names = mat_names(m.exo_names)
    param_names = mat_names(m.param_names)
    params = np.asarray(m.params, dtype=float).reshape(-1)
    return {
        "path": path,
        "names": names,
        "exo_names": exo_names,
        "param_names": param_names,
        "params": {name: float(params[idx]) for idx, name in enumerate(param_names)},
        "piecewise": np.asarray(oo.occbin.simul.piecewise, dtype=float),
        "ghx": np.asarray(oo.dr.ghx, dtype=float),
        "ghu": np.asarray(oo.dr.ghu, dtype=float),
        "ys": np.asarray(oo.dr.ys, dtype=float).reshape(-1),
        "order_var": np.asarray(oo.dr.order_var, dtype=int).reshape(-1) - 1,
        "inv_order_var": np.asarray(oo.dr.inv_order_var, dtype=int).reshape(-1) - 1,
        "state_var": np.asarray(oo.dr.state_var, dtype=int).reshape(-1) - 1,
        "endo_init": np.asarray(opts.occbin.simul.endo_init, dtype=float).reshape(-1),
        "first_shock": np.asarray(opts.occbin.simul.SHOCKS, dtype=float)[0].reshape(-1),
    }


def compare_rows(branch: str, kind: str, keys: list[str], pyd: dict[str, float], dyn: dict[str, float]) -> list[dict[str, Any]]:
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
        rows.append({"branch": branch, "kind": kind, "name": key, "pydsge_value": finite_float(pv), "dynare_value": finite_float(dv), "diff": finite_float(diff), "abs_diff": finite_float(abs_diff), "rel_diff_max1": finite_float(rel_diff), "status": status})
    return rows


def pydsge_bank_coeffs(mod: Any) -> dict[tuple[str, str, str], float]:
    ppar = mod.ppar
    matrices = {
        "AA_forward": np.asarray(mod.AA(ppar), dtype=float),
        "BB_current": np.asarray(mod.BB(ppar), dtype=float),
        "CC_backward": np.asarray(mod.CC(ppar), dtype=float),
        "PSI_shock": np.asarray(mod.PSI(ppar), dtype=float),
    }
    var_names = [str(v) for v in mod.variables]
    shock_names = [str(s) for s in mod.shocks]
    eq_labels = {
        21: "bank_mu",
        22: "bank_nu_b",
        23: "bank_liquidity_row",
        24: "bank_nu_k",
        25: "bank_nu_b_shadow",
        26: "bank_nu_n",
        27: "bank_omeg",
        28: "bank_n_old",
        29: "bank_nn_new",
        66: "lamb_k_process",
    }
    out: dict[tuple[str, str, str], float] = {}
    for eq_idx, label in eq_labels.items():
        for matrix_name, matrix in matrices.items():
            names = shock_names if matrix_name == "PSI_shock" else var_names
            for col_idx, name in enumerate(names):
                if col_idx >= matrix.shape[1]:
                    continue
                value = float(matrix[eq_idx, col_idx])
                if abs(value) > 1e-12:
                    out[(label, matrix_name, name)] = value
    return out


def implied_bank_coeffs(params: dict[str, float]) -> dict[tuple[str, str, str], float]:
    d = params
    out: dict[tuple[str, str, str], float] = {}
    out[("bank_mu", "BB_current", "mu")] = 1.0
    out[("bank_mu", "BB_current", "nu_k")] = -d["LAMB_K"] / (d["LAMB_K"] - d["NU_K"])
    out[("bank_mu", "BB_current", "lamb_k")] = d["LAMB_K"] / (d["LAMB_K"] - d["NU_K"])
    out[("bank_nu_b", "BB_current", "nu_k")] = -1.0
    out[("bank_nu_b", "BB_current", "nu_b")] = 1.0
    out[("bank_nu_b", "BB_current", "lamb_k")] = 1.0
    out[("bank_liquidity_row", "BB_current", "kb")] = d["KB_Y"] * (d["LAMB_K"] - d["NU_K"])
    out[("bank_liquidity_row", "BB_current", "q")] = d["KB_Y"] * (d["LAMB_K"] - d["NU_K"])
    out[("bank_liquidity_row", "BB_current", "lamb_k")] = d["KB_Y"] * d["LAMB_K"]
    out[("bank_liquidity_row", "BB_current", "nu_k")] = -d["KB_Y"] * d["NU_K"]
    out[("bank_liquidity_row", "BB_current", "bb")] = -d["QB"] * d["BB_Y"] * (d["NU_B"] - d["lamb_b"])
    out[("bank_liquidity_row", "BB_current", "qb")] = -d["QB"] * d["BB_Y"] * (d["NU_B"] - d["lamb_b"])
    out[("bank_liquidity_row", "BB_current", "nu_b")] = -d["QB"] * d["BB_Y"] * d["NU_B"]
    out[("bank_liquidity_row", "BB_current", "nu_n")] = -d["NU_N"] * d["N_Y"]
    out[("bank_liquidity_row", "BB_current", "n")] = -d["NU_N"] * d["N_Y"]
    out[("bank_liquidity_row", "BB_current", "cbl")] = -d["lamb_cbl"]
    out[("bank_nu_k", "AA_forward", "rk")] = -d["betabar"] * d["OM"] * d["RK"]
    out[("bank_nu_k", "AA_forward", "omeg")] = -d["betabar"] * d["OM"] * (d["RK"] - d["R"])
    out[("bank_nu_k", "BB_current", "rd")] = d["betabar"] * d["OM"] * d["R"]
    out[("bank_nu_k", "BB_current", "nu_k")] = d["NU_K"]
    out[("bank_nu_b_shadow", "AA_forward", "rb")] = -d["betabar"] * d["OM"] * d["RB"]
    out[("bank_nu_b_shadow", "AA_forward", "omeg")] = -d["betabar"] * d["OM"] * (d["RB"] - d["R"])
    out[("bank_nu_b_shadow", "BB_current", "rd")] = d["betabar"] * d["OM"] * d["R"]
    out[("bank_nu_b_shadow", "BB_current", "nu_b")] = d["NU_B"]
    out[("bank_nu_n", "AA_forward", "omeg")] = -1.0
    out[("bank_nu_n", "BB_current", "rd")] = -1.0
    out[("bank_nu_n", "BB_current", "nu_n")] = 1.0
    out[("bank_omeg", "BB_current", "mu")] = -d["theta"] * d["NU_N"] * d["MU"]
    out[("bank_omeg", "BB_current", "nu_n")] = -d["theta"] * d["NU_N"] * (1.0 + d["MU"])
    out[("bank_omeg", "BB_current", "omeg")] = d["OM"]
    out[("bank_omeg", "CC_backward", "rd")] = d["OM"]
    out[("bank_nn_new", "BB_current", "nn")] = d["N_N"]
    out[("bank_nn_new", "CC_backward", "kb")] = -d["omega"] * d["KB_Y"] / d["gamma"]
    out[("bank_nn_new", "CC_backward", "q")] = -d["omega"] * d["KB_Y"] / d["gamma"]
    out[("bank_nn_new", "CC_backward", "bb")] = -d["omega"] * d["QB"] * d["BB_Y"] / d["gamma"]
    out[("bank_nn_new", "CC_backward", "qb")] = -d["omega"] * d["QB"] * d["BB_Y"] / d["gamma"]
    out[("lamb_k_process", "BB_current", "lamb_k")] = 1.0
    out[("lamb_k_process", "CC_backward", "lamb_k")] = -d["rho_lk"]
    out[("lamb_k_process", "PSI_shock", "e_lk")] = 10.0
    return out


def coeff_rows(pyd_coeff: dict[tuple[str, str, str], float], dyn_coeff: dict[tuple[str, str, str], float], branch: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for key in sorted(set(pyd_coeff) | set(dyn_coeff)):
        pv = pyd_coeff.get(key, math.nan)
        dv = dyn_coeff.get(key, math.nan)
        if math.isfinite(pv) and math.isfinite(dv):
            diff = pv - dv
            abs_diff = abs(diff)
            rel_diff = abs_diff / max(1.0, abs(dv))
            status = "MATCH" if abs_diff <= 1e-8 else ("MATERIAL_DIFF" if rel_diff > 1e-4 and abs_diff > 1e-6 else "NUMERIC_DIFF")
        else:
            diff = abs_diff = rel_diff = math.nan
            status = "MISSING"
        rows.append({"branch": branch, "equation_label": key[0], "matrix": key[1], "column": key[2], "pydsge_coeff": finite_float(pv), "dynare_implied_coeff": finite_float(dv), "diff": finite_float(diff), "abs_diff": finite_float(abs_diff), "rel_diff_max1": finite_float(rel_diff), "status": status})
    return rows


def dynare_coefficient_maps(branch: dict[str, Any]) -> dict[str, dict[str, float]]:
    row_names_dr_order = [branch["names"][idx] for idx in branch["order_var"]]
    state_names = [branch["names"][idx] for idx in branch["state_var"]]
    maps: dict[str, dict[str, float]] = {}
    for row_idx, row_name in enumerate(row_names_dr_order):
        coeffs: dict[str, float] = {}
        for col_idx, col_name in enumerate(state_names):
            value = float(branch["ghx"][row_idx, col_idx])
            if abs(value) > 0:
                coeffs[col_name] = coeffs.get(col_name, 0.0) + value
        for col_idx, col_name in enumerate(branch["exo_names"]):
            value = float(branch["ghu"][row_idx, col_idx])
            if abs(value) > 0:
                coeffs[col_name] = coeffs.get(col_name, 0.0) + value
        maps[row_name] = coeffs
    return maps


def pydsge_coefficient_maps(mod: Any) -> tuple[dict[str, dict[str, float]], list[str], list[str]]:
    pmat, qmat, _pterm, _qterm, _bmat, _bterm = mod.precalc_mat
    pmat00 = np.asarray(pmat[0, 0], dtype=float)
    qmat00 = np.asarray(qmat[0, 0, : -mod.dimeps, :], dtype=float)
    row_names = [str(x) for x in mod.cvv] + [str(x) for x in mod.svv]
    col_names = [str(x) for x in mod.svv] + [str(x) for x in mod.shocks]
    full = np.vstack([pmat00, qmat00])
    maps: dict[str, dict[str, float]] = {}
    for row_idx, row_name in enumerate(row_names):
        coeffs: dict[str, float] = {}
        for col_idx, col_name in enumerate(col_names):
            value = float(full[row_idx, col_idx])
            if abs(value) > 0:
                coeffs[col_name] = coeffs.get(col_name, 0.0) + value
        maps[row_name] = coeffs
    return maps, row_names, col_names


def pydsge_value_maps(mod: Any, init0: np.ndarray, shock0: np.ndarray) -> dict[str, dict[str, float]]:
    pmat, qmat, pterm, qterm, _bmat, _bterm = mod.precalc_mat
    s = np.hstack((init0[-mod.dimq + mod.dimeps :], shock0))
    p = np.asarray(pmat[0, 0], dtype=float) @ s + np.asarray(pterm[0, 0], dtype=float)
    q = np.asarray(qmat[0, 0, : -mod.dimeps, :], dtype=float) @ s + np.asarray(qterm[0, 0, : -mod.dimeps], dtype=float)
    values = np.hstack((p, q))
    return {name: {"value": float(values[idx])} for idx, name in enumerate([str(x) for x in mod.cvv] + [str(x) for x in mod.svv])}


def dynare_value_map(branch: dict[str, Any]) -> dict[str, dict[str, float]]:
    row_names_dr_order = [branch["names"][idx] for idx in branch["order_var"]]
    values_dr = np.asarray(branch["ghx"], dtype=float) @ branch["endo_init"][branch["state_var"]] + np.asarray(branch["ghu"], dtype=float) @ branch["first_shock"]
    values_level = values_dr + branch["ys"][branch["order_var"]]
    return {name: {"deviation": float(values_dr[idx]), "level": float(values_level[idx])} for idx, name in enumerate(row_names_dr_order)}


def compare_coeffs(branch: str, target: str, pyd_coeffs: dict[str, float], dyn_coeffs: dict[str, float]) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    all_cols = sorted(set(pyd_coeffs) | set(dyn_coeffs))
    common_cols = sorted(set(pyd_coeffs) & set(dyn_coeffs))
    rows: list[dict[str, Any]] = []
    diffs: list[float] = []
    pyd_norm: list[float] = []
    dyn_norm: list[float] = []
    for col in all_cols:
        p = float(pyd_coeffs.get(col, 0.0))
        d = float(dyn_coeffs.get(col, 0.0))
        diff = p - d
        diffs.append(diff)
        pyd_norm.append(p)
        dyn_norm.append(d)
        rows.append({"branch": branch, "target_row": target, "column": col, "pydsge_coeff": finite_float(p), "dynare_coeff": finite_float(d), "diff": finite_float(diff), "abs_diff": finite_float(abs(diff)), "column_class": "common" if col in common_cols else ("pydsge_only" if col in pyd_coeffs else "dynare_only")})
    rows.sort(key=lambda row: numeric(row["abs_diff"], -1.0), reverse=True)
    arr = np.asarray(diffs, dtype=float)
    common_arr = np.asarray([pyd_coeffs[col] - dyn_coeffs[col] for col in common_cols], dtype=float)
    summary = {
        "branch": branch,
        "target_row": target,
        "pydsge_row_present": bool(pyd_coeffs),
        "dynare_row_present": bool(dyn_coeffs),
        "common_column_count": len(common_cols),
        "union_column_count": len(all_cols),
        "pydsge_only_nonzero_count": sum(1 for col in all_cols if col in pyd_coeffs and col not in dyn_coeffs and abs(pyd_coeffs[col]) > 1e-12),
        "dynare_only_nonzero_count": sum(1 for col in all_cols if col in dyn_coeffs and col not in pyd_coeffs and abs(dyn_coeffs[col]) > 1e-12),
        "max_abs_coeff_diff_union": finite_float(np.max(np.abs(arr))) if arr.size else "",
        "rms_coeff_diff_union": finite_float(np.sqrt(np.mean(arr * arr))) if arr.size else "",
        "max_abs_coeff_diff_common": finite_float(np.max(np.abs(common_arr))) if common_arr.size else "",
        "rms_coeff_diff_common": finite_float(np.sqrt(np.mean(common_arr * common_arr))) if common_arr.size else "",
        "pydsge_row_l2": finite_float(np.linalg.norm(np.asarray(pyd_norm, dtype=float))) if pyd_norm else "",
        "dynare_row_l2": finite_float(np.linalg.norm(np.asarray(dyn_norm, dtype=float))) if dyn_norm else "",
        "top_diff_column": rows[0]["column"] if rows else "",
        "top_diff_abs": rows[0]["abs_diff"] if rows else "",
        "top_diff_class": rows[0]["column_class"] if rows else "",
    }
    return summary, rows


def column_coverage(branch: str, pyd_cols: list[str], dyn_state_cols: list[str], dyn_shock_cols: list[str]) -> list[dict[str, Any]]:
    dyn_cols = dyn_state_cols + dyn_shock_cols
    rows = []
    for col in sorted(set(pyd_cols) | set(dyn_cols)):
        rows.append({"branch": branch, "column": col, "in_pydsge_input": col in pyd_cols, "in_dynare_state": col in dyn_state_cols, "in_dynare_shock": col in dyn_shock_cols, "coverage_class": "common" if col in pyd_cols and col in dyn_cols else ("pydsge_only" if col in pyd_cols else "dynare_only")})
    return rows


def write_records(result: dict[str, Any]) -> None:
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    verdict = result.get("verdict", "UNKNOWN")
    if verdict == "D330_SAME_SURFACE_REPLAY_SOLVER_ROW_MISMATCH":
        bottom = (
            "D330 repairs the D329 cross-surface blocker: Dynare now matches the D286 pydsge active-lambda primitive/derived surface. "
            "The remaining mismatch is therefore downstream in same-surface solution/linearization rows, not stale calibration."
        )
    elif verdict == "D330_SAME_SURFACE_REPLAY_PARAMETER_MISMATCH":
        bottom = "D330 did not repair the parameter surface; generated Dynare parameters still differ from pydsge."
    elif verdict == "D330_SAME_SURFACE_REPLAY_RUNTIME_BLOCKED":
        bottom = "D330 patched the Dynare parameter surface but bounded Dynare/OccBin runtime did not produce finite usable branches."
    elif verdict == "D330_SAME_SURFACE_REPLAY_COEFFICIENT_ALIGNMENT_REOPENED":
        bottom = "D330 repairs the surface and row coefficients are materially aligned; next step is value/path exactness."
    else:
        bottom = f"D330 ended with `{verdict}`; see result JSON."
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D330 Phase Result: Active-Lambda Dynare Same-Parameter Replay",
                "",
                f"Verdict: `{verdict}`",
                "",
                bottom,
                "",
                f"Primitive patch: `{rel(PATCH_TSV)}`.",
                f"Run summary: `{rel(RUN_TSV)}`.",
                f"Primitive comparison: `{rel(PRIMITIVE_TSV)}`.",
                f"Derived comparison: `{rel(DERIVED_TSV)}`.",
                f"Bank coefficients: `{rel(BANK_COEFF_TSV)}`.",
                f"Row replay: `{rel(ROW_TSV)}`.",
                f"Top row differences: `{rel(TOP_COEF_TSV)}`.",
                f"Classification: `{rel(CLASS_TSV)}`.",
                "",
                "Nonclaims: no final BGS replication, no exact OBC validation, no paper-error claim, no posterior/convergence claim, and no structural QE/CBL effect-size validation.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout: D330\n\n" + bottom + "\n", encoding="utf-8")
    NODE_CARD.write_text("# D330 Node 001: Active-Lambda Same-Parameter Replay\n\n" f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n", encoding="utf-8")


def main() -> int:
    started = time.time()
    for path in [LOGS, GENERATED, NODE_DIR, RUN / "mplconfig", RUN / "numba_cache"]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D330",
        "objective": "active-lambda Dynare same-parameter replay",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "platform": platform.platform(),
        "nonclaims": ["no_final_bgs_replication", "no_exact_obc_validation", "no_paper_error_claim", "no_posterior_convergence_claim", "no_structural_effect_size_validation"],
    }
    rc = 1
    try:
        required = [PLAN, D286_RUNNER, D286_NPZ, D318_BASE_MOD]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result.update({"verdict": "D330_BLOCKED_MISSING_INPUTS", "missing_inputs": missing, "blocker": "missing required inputs"})
            return 1

        mod, pyd_primitive, pyd_derived, init, resid = setup_pydsge()
        pyd_states = [str(x) for x in getattr(mod, "vv", [])]
        pyd_shocks = [str(x) for x in getattr(mod, "shocks", [])]
        write_tsv(PYDSGE_STATE_TSV, [{"pydsge_index_0based": idx, "pydsge_state": name, "init_value": float(init[0, idx]), "abs_init_value": abs(float(init[0, idx]))} for idx, name in enumerate(pyd_states)], ["pydsge_index_0based", "pydsge_state", "init_value", "abs_init_value"])
        if pyd_shocks != SHOCKS:
            result.update({"verdict": "D330_BLOCKED_SHOCK_ORDER", "blocker": "pydsge shock order does not match Dynare shock order", "pydsge_shocks": pyd_shocks, "dynare_shocks": SHOCKS})
            return 1

        base_mod, patch_rows = build_base_mod(pyd_primitive, resid)
        write_tsv(PATCH_TSV, patch_rows, ["parameter", "pydsge_value", "old_assignment", "new_assignment", "status"])
        missing_patch = [row for row in patch_rows if row["status"] != "PATCHED"]
        result.update({"base_mod": rel(base_mod), "base_mod_sha256": sha256(base_mod), "primitive_patch_count": len(patch_rows), "primitive_patch_missing_count": len(missing_patch), "primitive_patch_tsv": rel(PATCH_TSV)})
        if missing_patch:
            result.update({"verdict": "D330_BLOCKED_PRIMITIVE_PATCH_INCOMPLETE", "blocker": "not all pydsge primitives were found in the Dynare template", "missing_patch_parameters": [row["parameter"] for row in missing_patch]})
            return 1

        pre = command_result("d330_preprocess_same_parameter", ["timeout", "120", "dynare-preprocessor", base_mod.name, "notime"], base_mod.parent, 130)
        result["preprocessor_command"] = pre
        if pre["exit_code"] != 0:
            result.update({"verdict": "D330_BLOCKED_PREPROCESSOR", "blocker": "Dynare preprocessor failed"})
            return 1
        driver_path = base_mod.parent / f"+{base_mod.stem}" / "driver.m"
        if not driver_path.exists():
            result.update({"verdict": "D330_BLOCKED_NO_DRIVER", "blocker": "generated Dynare driver not found"})
            return 1
        normalize_driver_for_direct_run(driver_path)
        dynare_endo, dynare_exo = parse_driver_names(driver_path)
        write_tsv(DYNARE_ENDO_TSV, [{"dynare_index_1based": idx + 1, "dynare_name": name} for idx, name in enumerate(dynare_endo)], ["dynare_index_1based", "dynare_name"])
        if dynare_exo != SHOCKS:
            result.update({"verdict": "D330_BLOCKED_DYNARE_SHOCK_ORDER", "blocker": "generated Dynare shock order differs", "dynare_exo": dynare_exo})
            return 1

        mapping_by_mode: dict[str, dict[str, Any]] = {}
        all_mapping_rows: list[dict[str, Any]] = []
        for mode in ["exact_name", "lag_aware"]:
            dyn_init, mapping_rows = make_mapping(pyd_states, dynare_endo, init, mode)
            all_mapping_rows.extend(mapping_rows)
            mapping_by_mode[mode] = {"dyn_init": dyn_init, "rows": mapping_rows, "mapped": [row for row in mapping_rows if row["mapping_status"] != "pydsge_only_unmapped" and row["pydsge_name"]], "pydsge_unmapped": [row for row in mapping_rows if row["mapping_status"] == "pydsge_only_unmapped"], "dynare_only": [row for row in mapping_rows if row["mapping_status"] == "dynare_only_zero_filled"]}
        write_tsv(MAPPING_TSV, all_mapping_rows, ["mapping_mode", "dynare_index_1based", "dynare_name", "pydsge_index_0based", "pydsge_name", "init_value", "abs_init_value", "mapping_status"])

        branch_dnames = {"zero": "d330_zero_init_same_parameter", "exact_name": "d330_nonzero_exact_name_same_parameter", "lag_aware": "d330_nonzero_lag_aware_same_parameter"}
        zero_driver = make_standalone_driver(driver_path, "zero_init_same_parameter", branch_dnames["zero"])
        patched_drivers = {mode: make_patched_driver(driver_path, info["dyn_init"], mode, branch_dnames[mode]) for mode, info in mapping_by_mode.items()}
        result.update({"zero_driver": rel(zero_driver), "patched_drivers": {mode: rel(path) for mode, path in patched_drivers.items()}, "branch_dnames": branch_dnames, "mapping_tsv": rel(MAPPING_TSV)})

        run_rows: list[dict[str, Any]] = []
        mat_paths: dict[str, Path] = {}
        branch_ok: dict[str, bool] = {}
        for label, script, dname in [("zero", zero_driver, branch_dnames["zero"]), *[(mode, path, branch_dnames[mode]) for mode, path in patched_drivers.items()]]:
            run = run_octave_driver(label, script.name, script.parent)
            mat_path = script.parent / dname / "Output" / f"{base_mod.stem}_results.mat"
            extract = extract_result(label, str(mat_path.relative_to(script.parent)), script.parent) if run["exit_code"] == 0 and mat_path.exists() else {}
            values = parse_extract(extract) if extract else {}
            ok = run["exit_code"] == 0 and bool(extract) and extract.get("exit_code") == 0 and values.get("finite_piecewise") == "1" and values.get("finite_linear") == "1"
            branch_ok[label] = bool(ok)
            if ok:
                mat_paths[label] = mat_path
            run_rows.append({"label": label, "octave_exit": run["exit_code"], "extract_exit": extract.get("exit_code", "") if extract else "", "mat_path": rel(mat_path), "mat_exists": mat_path.exists(), "piecewise_rows": values.get("piecewise_rows", ""), "piecewise_cols": values.get("piecewise_cols", ""), "finite_piecewise": values.get("finite_piecewise", ""), "finite_linear": values.get("finite_linear", ""), "binding_count": values.get("binding_count", ""), "max_clamp_error": values.get("max_clamp_error", ""), "stdout": run["stdout"], "stderr": run["stderr"]})
        write_tsv(RUN_TSV, run_rows, ["label", "octave_exit", "extract_exit", "mat_path", "mat_exists", "piecewise_rows", "piecewise_cols", "finite_piecewise", "finite_linear", "binding_count", "max_clamp_error", "stdout", "stderr"])
        result.update({"branch_ok": branch_ok, "run_summary_tsv": rel(RUN_TSV), "mat_paths": {key: rel(path) for key, path in mat_paths.items()}})
        usable_modes = [mode for mode in ["exact_name", "lag_aware"] if branch_ok.get(mode)]
        if not usable_modes:
            result.update({"verdict": "D330_SAME_SURFACE_REPLAY_RUNTIME_BLOCKED", "blocker": "no nonzero-init same-parameter Dynare/OccBin branch produced finite extractable output"})
            return 1

        pyd_coeff = pydsge_bank_coeffs(mod)
        primitive_rows: list[dict[str, Any]] = []
        derived_rows: list[dict[str, Any]] = []
        bank_rows: list[dict[str, Any]] = []
        dyn_branches = {mode: load_dynare_branch(mat_paths[mode]) for mode in usable_modes}
        for mode, branch in dyn_branches.items():
            primitive_rows.extend(compare_rows(mode, "primitive", list(pyd_primitive.keys()), pyd_primitive, branch["params"]))
            derived_rows.extend(compare_rows(mode, "derived", DERIVED_KEYS, pyd_derived, branch["params"]))
            bank_rows.extend(coeff_rows(pyd_coeff, implied_bank_coeffs(branch["params"]), mode))
        write_tsv(PRIMITIVE_TSV, primitive_rows, ["branch", "kind", "name", "pydsge_value", "dynare_value", "diff", "abs_diff", "rel_diff_max1", "status"])
        write_tsv(DERIVED_TSV, derived_rows, ["branch", "kind", "name", "pydsge_value", "dynare_value", "diff", "abs_diff", "rel_diff_max1", "status"])
        write_tsv(BANK_COEFF_TSV, bank_rows, ["branch", "equation_label", "matrix", "column", "pydsge_coeff", "dynare_implied_coeff", "diff", "abs_diff", "rel_diff_max1", "status"])
        primitive_material = [row for row in primitive_rows if row["status"] == "MATERIAL_DIFF"]
        derived_material = [row for row in derived_rows if row["status"] == "MATERIAL_DIFF"]
        bank_material = [row for row in bank_rows if row["status"] == "MATERIAL_DIFF"]
        result.update({"primitive_material_diff_count": len(primitive_material), "derived_material_diff_count": len(derived_material), "bank_structural_material_diff_count": len(bank_material), "primitive_tsv": rel(PRIMITIVE_TSV), "derived_tsv": rel(DERIVED_TSV), "bank_coeff_tsv": rel(BANK_COEFF_TSV)})
        if primitive_material or derived_material or bank_material:
            result.update({"verdict": "D330_SAME_SURFACE_REPLAY_PARAMETER_MISMATCH", "blocker": "generated Dynare same-parameter artifacts still mismatch pydsge primitives/derived bank constants"})
            return 1

        pyd_maps, _pyd_row_names, pyd_col_names = pydsge_coefficient_maps(mod)
        pyd_values = pydsge_value_maps(mod, np.asarray(init[0], dtype=float), np.asarray(resid[0, 0], dtype=float))
        row_rows: list[dict[str, Any]] = []
        top_rows: list[dict[str, Any]] = []
        value_rows: list[dict[str, Any]] = []
        col_rows: list[dict[str, Any]] = []
        for mode, branch in dyn_branches.items():
            dyn_maps = dynare_coefficient_maps(branch)
            dyn_values = dynare_value_map(branch)
            dyn_state_names = [branch["names"][idx] for idx in branch["state_var"]]
            col_rows.extend(column_coverage(mode, pyd_col_names, dyn_state_names, branch["exo_names"]))
            targets = [target for target in [*TARGET_ROWS, *OBS_ROWS] if target in pyd_maps or target in dyn_maps]
            for target in targets:
                summary, rows = compare_coeffs(mode, target, pyd_maps.get(target, {}), dyn_maps.get(target, {}))
                row_rows.append(summary)
                top_rows.extend(rows[:15])
                pv = pyd_values.get(target, {}).get("value", math.nan)
                dv = dyn_values.get(target, {}).get("level", math.nan)
                dd = dyn_values.get(target, {}).get("deviation", math.nan)
                value_rows.append({"branch": mode, "target_row": target, "pydsge_first_step_value": finite_float(pv), "dynare_first_step_level_value": finite_float(dv), "dynare_first_step_deviation_value": finite_float(dd), "pydsge_minus_dynare_level": finite_float(pv - dv) if math.isfinite(pv) and math.isfinite(dv) else "", "pydsge_minus_dynare_deviation": finite_float(pv - dd) if math.isfinite(pv) and math.isfinite(dd) else ""})
        write_tsv(ROW_TSV, row_rows, ["branch", "target_row", "pydsge_row_present", "dynare_row_present", "common_column_count", "union_column_count", "pydsge_only_nonzero_count", "dynare_only_nonzero_count", "max_abs_coeff_diff_union", "rms_coeff_diff_union", "max_abs_coeff_diff_common", "rms_coeff_diff_common", "pydsge_row_l2", "dynare_row_l2", "top_diff_column", "top_diff_abs", "top_diff_class"])
        write_tsv(TOP_COEF_TSV, top_rows, ["branch", "target_row", "column", "pydsge_coeff", "dynare_coeff", "diff", "abs_diff", "column_class"])
        write_tsv(VALUE_TSV, value_rows, ["branch", "target_row", "pydsge_first_step_value", "dynare_first_step_level_value", "dynare_first_step_deviation_value", "pydsge_minus_dynare_level", "pydsge_minus_dynare_deviation"])
        write_tsv(COLUMN_TSV, col_rows, ["branch", "column", "in_pydsge_input", "in_dynare_state", "in_dynare_shock", "coverage_class"])

        material_rows = [row for row in row_rows if numeric(row["max_abs_coeff_diff_common"], 0.0) > 1e-2 or numeric(row["max_abs_coeff_diff_union"], 0.0) > 1e-2]
        missing_column_rows = [row for row in row_rows if int(row["pydsge_only_nonzero_count"]) > 0 or int(row["dynare_only_nonzero_count"]) > 0]
        top_material = sorted(row_rows, key=lambda row: numeric(row["max_abs_coeff_diff_union"], -1.0), reverse=True)[:12]
        class_rows = [
            {"check": "primitive_parameters_same_surface", "status": "PASS", "evidence": "material_diff_count=0"},
            {"check": "derived_bank_constants_same_surface", "status": "PASS", "evidence": "material_diff_count=0"},
            {"check": "bank_structural_coefficients_same_surface", "status": "PASS", "evidence": "material_diff_count=0"},
            {"check": "transition_row_coefficients", "status": "PASS" if not material_rows else "FAIL", "evidence": f"material_row_count={len(material_rows)}"},
            {"check": "transition_column_coverage", "status": "PASS" if not missing_column_rows else "FAIL", "evidence": f"missing_column_row_count={len(missing_column_rows)}"},
        ]
        write_tsv(CLASS_TSV, class_rows, ["check", "status", "evidence"])

        if material_rows:
            verdict = "D330_SAME_SURFACE_REPLAY_SOLVER_ROW_MISMATCH"
            blocker = "after same-parameter repair, pydsge and Dynare decision-rule rows still differ materially"
            next_action = "inspect same-surface solution matrices and generated equation rows for dominant row/column differences"
            rc = 0
        elif missing_column_rows:
            verdict = "D330_SAME_SURFACE_REPLAY_COLUMN_MAPPING_BLOCKED"
            blocker = "same-surface common-row coefficients align, but nonzero missing columns prevent identity claim"
            next_action = "repair state-tail/generated-lag column mapping"
            rc = 0
        else:
            verdict = "D330_SAME_SURFACE_REPLAY_COEFFICIENT_ALIGNMENT_REOPENED"
            blocker = ""
            next_action = "run full-path observable/value exactness check on same-surface Dynare artifacts"
            rc = 0
        result.update(
            {
                "verdict": verdict,
                "blocker": blocker,
                "next_action": next_action,
                "material_row_count": len(material_rows),
                "missing_column_row_count": len(missing_column_rows),
                "top_material_rows": top_material,
                "row_tsv": rel(ROW_TSV),
                "top_coef_tsv": rel(TOP_COEF_TSV),
                "value_tsv": rel(VALUE_TSV),
                "column_tsv": rel(COLUMN_TSV),
                "classification_tsv": rel(CLASS_TSV),
            }
        )
        return rc
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D330_RUNTIME_EXCEPTION"
        result["blocker"] = f"{type(exc).__name__}:{exc}"
        result["run_seconds"] = round(time.time() - started, 3)
        raise
    finally:
        result.setdefault("run_seconds", round(time.time() - started, 3))
        MANIFEST_JSON.write_text(json.dumps({"phase": "D330", "git_commit": result.get("git_commit"), "plan": rel(PLAN), "python_executable": sys.executable, "python_prefix": sys.prefix, "platform": platform.platform()}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_records(result)


if __name__ == "__main__":
    raise SystemExit(main())
