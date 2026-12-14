#!/usr/bin/env python3
"""D319 exactness-bound preflight for nonzero-init Dynare/OccBin runs.

This package-local diagnostic tests the next D318 frontier: whether the D286
pydsge initial state can be mapped into Dynare declaration order and injected
into a direct OccBin run. It is preflight evidence only.
"""

from __future__ import annotations

import csv
import hashlib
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


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
LOGS = RUN / "logs"
GENERATED = RUN / "generated_mods"
NODE_DIR = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

PLAN = ROOT / "docs/plans/bgs_d319_exactness_bound_nonzero_init_occbin_preflight_plan_2026_07_02.md"
D286 = FOUNDATION / "bgs_d286_active_lambda_fresh_extraction_obc_gate_2026_07_01"
D286_NPZ = D286 / "run/output/d286_active_lambda_mode_fresh_active_lambda_epsd.npz"
D286_RUNNER = D286 / "run/d286_active_lambda_fresh_extraction_obc_gate.py"
D318 = FOUNDATION / "bgs_d318_same_surface_official_mask_occbin_comparator_preflight_2026_07_02"
D318_RUNNER = D318 / "run/d318_same_surface_official_mask_occbin_comparator_preflight.py"
D318_BASE_MOD = D318 / "run/generated_mods/d318_base_al_obc.mod"

PYDSGE_PYTHON = Path("/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python")

RESULT_JSON = RUN / "d319_exactness_bound_nonzero_init_occbin_preflight_result.json"
MANIFEST_JSON = RUN / "d319_run_manifest.json"
PYDSGE_STATE_TSV = RUN / "d319_pydsge_state_order.tsv"
DYNARE_ENDO_TSV = RUN / "d319_dynare_endo_order.tsv"
MAPPING_TSV = RUN / "d319_initial_state_mapping.tsv"
RUN_TSV = RUN / "d319_occbin_nonzero_init_run_summary.tsv"
DELTA_TSV = RUN / "d319_zero_vs_nonzero_headline_delta.tsv"
PHASE_RESULT = PKG / "d319_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d319.md"
NODE_CARD = NODE_DIR / "d319_node_001_nonzero_init_occbin_exactness_bound.md"

SHOCKS = ["e_z", "e_u", "e_g", "e_i", "e_r", "e_p", "e_w", "e_lk", "e_qe_b", "e_qe_k", "e_cbl"]
HEADLINES = ["y", "c", "i", "excess_return_b", "Pi", "excessreturnkb", "GDP", "Cons", "Inv", "Infl", "GZSpread", "CBL", "r", "rn"]
SIM_PERIODS = 185
CHECK_AHEAD = 64


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace") if path.exists() else ""


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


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


def command_result(command_id: str, args: list[str], cwd: Path, timeout_seconds: int, env: dict[str, str] | None = None) -> dict[str, Any]:
    LOGS.mkdir(parents=True, exist_ok=True)
    stdout_path = LOGS / f"{command_id}_stdout.log"
    stderr_path = LOGS / f"{command_id}_stderr.log"
    started = time.time()
    try:
        proc = subprocess.run(
            args,
            cwd=str(cwd),
            timeout=timeout_seconds,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
            env=env,
        )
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


def load_inputs() -> dict[str, np.ndarray]:
    z = np.load(D286_NPZ)
    return {key: np.asarray(z[key]) for key in z.files}


def inspect_pydsge_state_order() -> dict[str, Any]:
    code = f"""
from pathlib import Path
import importlib.util, json, os, sys
os.environ.setdefault('MPLCONFIGDIR', r'{RUN / "mplconfig"}')
os.environ.setdefault('NUMBA_CACHE_DIR', r'{RUN / "numba_cache"}')
Path(os.environ['MPLCONFIGDIR']).mkdir(parents=True, exist_ok=True)
Path(os.environ['NUMBA_CACHE_DIR']).mkdir(parents=True, exist_ok=True)
p = Path(r'{D286_RUNNER}')
spec = importlib.util.spec_from_file_location('d319_d286_probe', p)
m = importlib.util.module_from_spec(spec)
sys.modules['d319_d286_probe'] = m
spec.loader.exec_module(m)
mod, loaded, names, raw = m.setup_active_lambda_nonlinear()
payload = {{
    'state_names': [str(x) for x in getattr(mod, 'vv', [])],
    'shock_names': [str(x) for x in getattr(mod, 'shocks', [])],
    'data_len': int(len(getattr(mod, 'data').index)),
    'ndim': int(getattr(mod, 'ndim', -1)),
    'python_executable': sys.executable,
    'python_prefix': sys.prefix,
}}
print(json.dumps(payload, sort_keys=True))
"""
    proc = command_result(
        "d319_pydsge_state_probe",
        [str(PYDSGE_PYTHON), "-c", code],
        ROOT,
        180,
    )
    text = read(ROOT / proc["stdout"])
    payload: dict[str, Any] = {}
    for line in reversed(text.splitlines()):
        line = line.strip()
        if line.startswith("{") and line.endswith("}"):
            payload = json.loads(line)
            break
    payload["probe_command"] = proc
    payload["probe_exit_code"] = proc["exit_code"]
    return payload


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
        if start == end:
            periods.append(str(start + 1))
        else:
            periods.append(f"{start + 1}:{end + 1}")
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


def build_base_mod(resid: np.ndarray) -> Path:
    GENERATED.mkdir(parents=True, exist_ok=True)
    base_text = ""
    if D318_BASE_MOD.exists():
        base_text = read(D318_BASE_MOD)
    else:
        import importlib.util

        spec = importlib.util.spec_from_file_location("d319_d318", D318_RUNNER)
        if spec is None or spec.loader is None:
            raise RuntimeError(f"could not load D318 runner from {D318_RUNNER}")
        module = importlib.util.module_from_spec(spec)
        sys.modules["d319_d318"] = module
        spec.loader.exec_module(module)
        base_text = module.build_adapter_base()
        base_text += f"""

steady;

{shock_block(resid)}

occbin_setup;
occbin_solver(simul_periods={SIM_PERIODS}, simul_check_ahead_periods={CHECK_AHEAD});
"""
    out = GENERATED / "d319_base_zero_init_source.mod"
    write_text(out, base_text)
    return out


def run_dynare_preprocessor(mod_path: Path) -> dict[str, Any]:
    pre = command_result(
        "d319_preprocess_zero_source",
        ["timeout", "120", "dynare-preprocessor", mod_path.name, "notime"],
        mod_path.parent,
        130,
    )
    return pre


def parse_driver_names(driver_path: Path) -> tuple[list[str], list[str]]:
    text = read(driver_path)
    endo_pairs = re.findall(r"M_\.endo_names\((\d+)\) = \{'([^']+)'\};", text)
    exo_pairs = re.findall(r"M_\.exo_names\((\d+)\) = \{'([^']+)'\};", text)
    endo = [name for _idx, name in sorted(((int(idx), name) for idx, name in endo_pairs), key=lambda x: x[0])]
    exo = [name for _idx, name in sorted(((int(idx), name) for idx, name in exo_pairs), key=lambda x: x[0])]
    return endo, exo


def make_mapping(
    pydsge_states: list[str],
    dynare_endo: list[str],
    init: np.ndarray,
    mode: str,
) -> tuple[np.ndarray, list[dict[str, Any]]]:
    pydsge_pos = {name: idx for idx, name in enumerate(pydsge_states)}
    rows: list[dict[str, Any]] = []
    dyn_init = np.zeros(len(dynare_endo), dtype=float)
    init_vec = np.asarray(init[0], dtype=float)
    used_pydsge: set[str] = set()
    for d_idx, name in enumerate(dynare_endo):
        if name in pydsge_pos:
            p_idx = pydsge_pos[name]
            value = float(init_vec[p_idx])
            dyn_init[d_idx] = value
            status = "mapped_exact_name"
            p_name = name
            used_pydsge.add(p_name)
        elif mode == "lag_aware" and f"{name}_lag" in pydsge_pos:
            p_name = f"{name}_lag"
            p_idx = pydsge_pos[p_name]
            value = float(init_vec[p_idx])
            dyn_init[d_idx] = value
            status = "mapped_pydsge_lag_to_dynare_initial_current"
            used_pydsge.add(p_name)
        elif mode == "lag_aware" and name == "AUX_ENDO_LAG_52_1" and "eps_qe_b_GDP_LAG1" in pydsge_pos:
            p_name = "eps_qe_b_GDP_LAG1"
            p_idx = pydsge_pos[p_name]
            value = float(init_vec[p_idx])
            dyn_init[d_idx] = value
            status = "mapped_generated_aux_lag_from_pydsge_lag1"
            used_pydsge.add(p_name)
        elif mode == "lag_aware" and name == "AUX_ENDO_LAG_54_1" and "eps_qe_k_GDP_LAG1" in pydsge_pos:
            p_name = "eps_qe_k_GDP_LAG1"
            p_idx = pydsge_pos[p_name]
            value = float(init_vec[p_idx])
            dyn_init[d_idx] = value
            status = "mapped_generated_aux_lag_from_pydsge_lag1"
            used_pydsge.add(p_name)
        elif mode == "lag_aware" and name == "AUX_EXO_LAG_91_0" and "e_p_VAR" in pydsge_pos:
            p_name = "e_p_VAR"
            p_idx = pydsge_pos[p_name]
            value = float(init_vec[p_idx])
            dyn_init[d_idx] = value
            status = "mapped_generated_aux_exo_lag_from_pydsge_var_state"
            used_pydsge.add(p_name)
        elif mode == "lag_aware" and name == "AUX_EXO_LAG_92_0" and "e_w_VAR" in pydsge_pos:
            p_name = "e_w_VAR"
            p_idx = pydsge_pos[p_name]
            value = float(init_vec[p_idx])
            dyn_init[d_idx] = value
            status = "mapped_generated_aux_exo_lag_from_pydsge_var_state"
            used_pydsge.add(p_name)
        else:
            p_idx = ""
            p_name = ""
            value = 0.0
            status = "dynare_only_zero_filled"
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


def make_standalone_driver(driver_path: Path, label: str, branch_dname: str) -> Path:
    original = read(driver_path)
    init_marker = "global_initialization;"
    if init_marker not in original:
        raise RuntimeError("could not find global_initialization marker in generated driver")
    dname_injection = "\n".join(
        [
            init_marker,
            f"M_.dname = '{branch_dname}';",
            f"fprintf('D319_BRANCH_DNAME=%s\\n', M_.dname);",
        ]
    )
    standalone = original.replace(init_marker, dname_injection, 1)
    standalone_path = driver_path.parent.parent / f"d319_{label}_driver.m"
    write_text(standalone_path, standalone)
    normalize_driver_for_direct_run(standalone_path)
    return standalone_path


def make_patched_driver(driver_path: Path, dyn_init: np.ndarray, label: str, branch_dname: str) -> Path:
    standalone_path = make_standalone_driver(driver_path, label, branch_dname)
    original = read(standalone_path)
    vector_path = standalone_path.parent / f"d319_{label}_init_vector.m"
    write_octave_vector(vector_path, "d319_nonzero_endo_init", dyn_init)
    marker = "oo_ = occbin.solver(M_, oo_, options_);"
    if marker not in original:
        raise RuntimeError("could not find occbin.solver marker in generated driver")
    injection = "\n".join(
        [
            f"run('d319_{label}_init_vector.m');",
            "options_.occbin.simul.endo_init = d319_nonzero_endo_init;",
            "fprintf('D319_ENDO_INIT_NORM=%.17g\\n', norm(options_.occbin.simul.endo_init));",
            "fprintf('D319_ENDO_INIT_MAXABS=%.17g\\n', max(abs(options_.occbin.simul.endo_init)));",
            marker,
        ]
    )
    patched = original.replace(marker, injection, 1)
    write_text(standalone_path, patched)
    normalize_driver_for_direct_run(standalone_path)
    return standalone_path


def normalize_driver_for_direct_run(driver_path: Path) -> None:
    text = read(driver_path)
    mkdir_block = "if ~exist([M_.dname filesep 'Output'],'dir')\n    mkdir(M_.dname,'Output');\nend"
    fixed_mkdir_block = (
        "if ~exist(M_.dname,'dir')\n"
        "    mkdir(M_.dname);\n"
        "end\n"
        "if ~exist([M_.dname filesep 'Output'],'dir')\n"
        "    mkdir([M_.dname filesep 'Output']);\n"
        "end"
    )
    text = text.replace(mkdir_block, fixed_mkdir_block)
    text = re.sub(
        r"save\(\[M_\.dname filesep 'Output' filesep '([^']+)'\], 'oo_', 'M_', 'options_'\);",
        r"save('-mat', [M_.dname filesep 'Output' filesep '\1'], 'oo_', 'M_', 'options_');",
        text,
    )
    text = re.sub(
        r"save\(\[M_\.dname filesep 'Output' filesep '([^']+)'\], '([^']+)', '-append'\);",
        r"save('-mat', [M_.dname filesep 'Output' filesep '\1'], '\2', '-append');",
        text,
    )
    write_text(driver_path, text)


def run_octave_driver(label: str, script_name: str, cwd: Path, timeout_seconds: int = 430) -> dict[str, Any]:
    eval_code = f"addpath('/usr/lib/dynare/matlab'); dynare_config(); addpath(pwd); warning('off', 'Octave:shadowed-function'); run('{script_name}');"
    return command_result(
        f"d319_{label}_octave",
        ["timeout", str(timeout_seconds), "octave", "--no-gui", "--quiet", "--eval", eval_code],
        cwd,
        timeout_seconds + 10,
    )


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
  printf('max_abs_piecewise=%.17g\\n', max(abs(piecewise(:))));
  printf('max_abs_linear=%.17g\\n', max(abs(linear(:))));
  printf('x_bar=%.17g\\n', xbar);
  printf('min_rn_minus_xbar=%.17g\\n', min(rn_path-xbar));
  printf('binding_count=%d\\n', sum(binding));
  printf('max_clamp_error=%.17g\\n', max_clamp_error);
  headline_names = {{'y','c','i','excess_return_b','Pi','excessreturnkb','GDP','Cons','Inv','Infl','GZSpread','CBL','r','rn'}};
  for ii = 1:length(headline_names)
    h = headline_names{{ii}};
    idx = find(strcmp(endo_names,h));
    if ~isempty(idx)
      vals = piecewise(:, idx(1));
      printf('headline:%s:present=1:min=%.17g:max=%.17g:mean=%.17g:last=%.17g\\n', h, min(vals), max(vals), mean(vals), vals(end));
    else
      printf('headline:%s:present=0:min=nan:max=nan:mean=nan:last=nan\\n', h);
    endif
  endfor
catch err
  disp(err.message);
  exit(1);
end_try_catch
"""
    return command_result(
        f"d319_{label}_extract",
        ["timeout", "120", "octave", "--no-gui", "--quiet", "--eval", code],
        cwd,
        130,
    )


def parse_extract(run: dict[str, Any]) -> tuple[dict[str, str], dict[str, dict[str, float | str]]]:
    text = read(ROOT / run["stdout"])
    values: dict[str, str] = {}
    headlines: dict[str, dict[str, float | str]] = {}
    for line in text.splitlines():
        if line.startswith("headline:"):
            parts = line.split(":")
            if len(parts) >= 3:
                name = parts[1]
                hv: dict[str, float | str] = {}
                for token in parts[2:]:
                    if "=" not in token:
                        continue
                    key, value = token.split("=", 1)
                    hv[key] = finite_float(value)
                headlines[name] = hv
        elif "=" in line:
            key, value = line.split("=", 1)
            values[key.strip()] = value.strip()
    return values, headlines


def headline_delta_rows(zero_head: dict[str, dict[str, float | str]], nonzero_head: dict[str, dict[str, float | str]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for name in HEADLINES:
        z = zero_head.get(name, {})
        n = nonzero_head.get(name, {})

        def delta(field: str) -> float | str:
            try:
                return float(n[field]) - float(z[field])
            except Exception:
                return ""

        rows.append(
            {
                "headline": name,
                "zero_present": z.get("present", "0"),
                "nonzero_present": n.get("present", "0"),
                "zero_mean": z.get("mean", ""),
                "nonzero_mean": n.get("mean", ""),
                "delta_mean": delta("mean"),
                "zero_last": z.get("last", ""),
                "nonzero_last": n.get("last", ""),
                "delta_last": delta("last"),
                "zero_min": z.get("min", ""),
                "nonzero_min": n.get("min", ""),
                "delta_min": delta("min"),
                "zero_max": z.get("max", ""),
                "nonzero_max": n.get("max", ""),
                "delta_max": delta("max"),
            }
        )
    return rows


def write_records(result: dict[str, Any]) -> None:
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    verdict = result.get("verdict", "UNKNOWN")
    if verdict == "D319_NONZERO_INIT_OCCBIN_PREFLIGHT_PASS_EXACTNESS_BOUND_REOPENED":
        bottom = (
            "D319 passes the nonzero-init constructibility preflight: the D286 initial state can be "
            "mapped by exact names into the D318 Dynare declaration order and injected into a finite "
            "Dynare/OccBin run. This reopens the next exactness-bound step, but it is not final OBC equivalence."
        )
    else:
        bottom = (
            "D319 does not close the nonzero-init exactness-bound preflight. The remaining blocker is "
            f"`{result.get('blocker', 'see result JSON')}`."
        )
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D319 Phase Result: Nonzero-Init OccBin Exactness-Bound Preflight",
                "",
                f"Verdict: `{verdict}`",
                "",
                bottom,
                "",
                f"State order: `{rel(PYDSGE_STATE_TSV)}`.",
                f"Dynare order: `{rel(DYNARE_ENDO_TSV)}`.",
                f"Initial-state map: `{rel(MAPPING_TSV)}`.",
                f"Run summary: `{rel(RUN_TSV)}`.",
                f"Headline deltas: `{rel(DELTA_TSV)}`.",
                "",
                "Nonclaims: no final BGS truth, no paper-error claim, no structural QE/CBL effect-size validation, no proof of identical pydsge and Dynare OBC algorithms, and no publication-grade posterior claim.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout: D319\n\n" + bottom + "\n", encoding="utf-8")
    NODE_CARD.write_text(
        "# D319 Node 001: Nonzero-Init OccBin Exactness Bound\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in [LOGS, GENERATED, NODE_DIR, RUN / "mplconfig", RUN / "numba_cache"]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D319",
        "objective": "nonzero-init Dynare/OccBin exactness-bound preflight",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "platform": platform.platform(),
        "pydsge_python": str(PYDSGE_PYTHON),
        "nonclaims": [
            "no_final_bgs_truth",
            "no_paper_error_claim",
            "no_structural_qe_cbl_effect_size_validation",
            "no_identical_obc_algorithm_claim",
            "no_publication_grade_posterior",
        ],
    }
    try:
        required = [PLAN, D286_NPZ, D286_RUNNER, D318_RUNNER]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result["verdict"] = "D319_NONZERO_INIT_PREFLIGHT_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            result["blocker"] = "missing required inputs"
            return_code = 1
            return return_code

        inputs = load_inputs()
        init = np.asarray(inputs["init"], dtype=float)
        resid = np.asarray(inputs["resid"], dtype=float)
        pydsge_probe = inspect_pydsge_state_order()
        result["pydsge_probe"] = {k: v for k, v in pydsge_probe.items() if k != "probe_command"}
        result["pydsge_probe_command"] = pydsge_probe.get("probe_command")
        if pydsge_probe.get("probe_exit_code") != 0 or not pydsge_probe.get("state_names"):
            result["verdict"] = "D319_NONZERO_INIT_PREFLIGHT_BLOCKED_PYDSGE_INSPECTION"
            result["blocker"] = "pydsge state order inspection failed"
            return 1
        pydsge_states = [str(x) for x in pydsge_probe["state_names"]]
        pydsge_shocks = [str(x) for x in pydsge_probe.get("shock_names", [])]
        if pydsge_shocks != SHOCKS:
            result["verdict"] = "D319_NONZERO_INIT_PREFLIGHT_BLOCKED_SHOCK_ORDER"
            result["blocker"] = "pydsge shock order does not match Dynare shock order"
            result["pydsge_shocks"] = pydsge_shocks
            result["dynare_shocks"] = SHOCKS
            return 1

        state_rows = [
            {"pydsge_index_0based": idx, "pydsge_state": name, "init_value": float(init[0, idx]), "abs_init_value": abs(float(init[0, idx]))}
            for idx, name in enumerate(pydsge_states)
        ]
        write_tsv(PYDSGE_STATE_TSV, state_rows, ["pydsge_index_0based", "pydsge_state", "init_value", "abs_init_value"])

        base_mod = build_base_mod(np.asarray(resid[0], dtype=float))
        pre = run_dynare_preprocessor(base_mod)
        result["preprocessor_command"] = pre
        if pre["exit_code"] != 0:
            result["verdict"] = "D319_NONZERO_INIT_PREFLIGHT_BLOCKED_PREPROCESSOR"
            result["blocker"] = "Dynare preprocessor failed"
            return 1
        driver_path = base_mod.parent / f"+{base_mod.stem}" / "driver.m"
        if not driver_path.exists():
            result["verdict"] = "D319_NONZERO_INIT_PREFLIGHT_BLOCKED_NO_DRIVER"
            result["blocker"] = "generated Dynare driver not found"
            return 1
        normalize_driver_for_direct_run(driver_path)
        dynare_endo, dynare_exo = parse_driver_names(driver_path)
        if dynare_exo != SHOCKS:
            result["verdict"] = "D319_NONZERO_INIT_PREFLIGHT_BLOCKED_DYNARE_SHOCK_ORDER"
            result["blocker"] = "generated Dynare shock order differs from declared D286 order"
            result["dynare_exo"] = dynare_exo
            return 1
        write_tsv(DYNARE_ENDO_TSV, [{"dynare_index_1based": idx + 1, "dynare_name": name} for idx, name in enumerate(dynare_endo)], ["dynare_index_1based", "dynare_name"])

        mapping_modes = ["exact_name", "lag_aware"]
        mapping_by_mode: dict[str, dict[str, Any]] = {}
        all_mapping_rows: list[dict[str, Any]] = []
        for mapping_mode in mapping_modes:
            dyn_init_m, mapping_rows_m = make_mapping(pydsge_states, dynare_endo, init, mapping_mode)
            all_mapping_rows.extend(mapping_rows_m)
            mapped_m = [row for row in mapping_rows_m if row["mapping_status"] != "pydsge_only_unmapped" and row["pydsge_name"]]
            exact_m = [row for row in mapping_rows_m if row["mapping_status"] == "mapped_exact_name"]
            pydsge_unmapped_m = [row for row in mapping_rows_m if row["mapping_status"] == "pydsge_only_unmapped"]
            dynare_only_m = [row for row in mapping_rows_m if row["mapping_status"] == "dynare_only_zero_filled"]
            mapping_by_mode[mapping_mode] = {
                "dyn_init": dyn_init_m,
                "rows": mapping_rows_m,
                "mapped": mapped_m,
                "exact": exact_m,
                "pydsge_unmapped": pydsge_unmapped_m,
                "dynare_only": dynare_only_m,
            }
        write_tsv(MAPPING_TSV, all_mapping_rows, ["mapping_mode", "dynare_index_1based", "dynare_name", "pydsge_index_0based", "pydsge_name", "init_value", "abs_init_value", "mapping_status"])
        exact_info = mapping_by_mode["exact_name"]
        lag_info = mapping_by_mode["lag_aware"]
        result.update(
            {
                "pydsge_state_count": len(pydsge_states),
                "dynare_endo_count": len(dynare_endo),
                "mapping_summary": {
                    mode: {
                        "mapped_count": len(info["mapped"]),
                        "exact_name_count": len(info["exact"]),
                        "pydsge_unmapped_count": len(info["pydsge_unmapped"]),
                        "dynare_only_zero_filled_count": len(info["dynare_only"]),
                        "mapped_coverage_fraction_of_pydsge": len(info["mapped"]) / len(pydsge_states) if pydsge_states else math.nan,
                        "mapped_init_l2_norm": finite_float(np.linalg.norm(info["dyn_init"])),
                        "mapped_init_max_abs": finite_float(np.max(np.abs(info["dyn_init"]))) if len(info["dyn_init"]) else "",
                    }
                    for mode, info in mapping_by_mode.items()
                },
                "mapped_state_count": len(exact_info["mapped"]),
                "pydsge_unmapped_count": len(exact_info["pydsge_unmapped"]),
                "dynare_only_zero_filled_count": len(exact_info["dynare_only"]),
                "mapped_coverage_fraction_of_pydsge": len(exact_info["mapped"]) / len(pydsge_states) if pydsge_states else math.nan,
                "mapped_init_l2_norm": finite_float(np.linalg.norm(exact_info["dyn_init"])),
                "mapped_init_max_abs": finite_float(np.max(np.abs(exact_info["dyn_init"]))) if len(exact_info["dyn_init"]) else "",
                "pydsge_init_l2_norm": finite_float(np.linalg.norm(init[0])),
                "pydsge_init_max_abs": finite_float(np.max(np.abs(init[0]))),
                "largest_mapped_initial_entries": sorted(
                    [
                        {"dynare_name": row["dynare_name"], "init_value": row["init_value"], "abs_init_value": row["abs_init_value"]}
                        for row in exact_info["mapped"]
                    ],
                    key=lambda row: float(row["abs_init_value"]),
                    reverse=True,
                )[:10],
                "largest_unmapped_pydsge_initial_entries": sorted(
                    [
                        {"pydsge_name": row["pydsge_name"], "init_value": row["init_value"], "abs_init_value": row["abs_init_value"]}
                        for row in exact_info["pydsge_unmapped"]
                    ],
                    key=lambda row: float(row["abs_init_value"]),
                    reverse=True,
                )[:10],
                "largest_lag_aware_unmapped_pydsge_initial_entries": sorted(
                    [
                        {"pydsge_name": row["pydsge_name"], "init_value": row["init_value"], "abs_init_value": row["abs_init_value"]}
                        for row in lag_info["pydsge_unmapped"]
                    ],
                    key=lambda row: float(row["abs_init_value"]),
                    reverse=True,
                )[:10],
            }
        )
        branch_dnames = {
            "zero": "d319_zero_init_source",
            "exact_name": "d319_nonzero_exact_name",
            "lag_aware": "d319_nonzero_lag_aware",
        }
        zero_driver = make_standalone_driver(driver_path, "zero_init_source", branch_dnames["zero"])
        patched_drivers: dict[str, Path] = {}
        injection_verified_by_mode: dict[str, bool] = {}
        for mapping_mode, info in mapping_by_mode.items():
            patched_driver_m = make_patched_driver(driver_path, info["dyn_init"], mapping_mode, branch_dnames[mapping_mode])
            patched_text = read(patched_driver_m)
            injection_verified_by_mode[mapping_mode] = (
                f"M_.dname = '{branch_dnames[mapping_mode]}';" in patched_text
                and
                "options_.occbin.simul.endo_init = d319_nonzero_endo_init;" in patched_text
                and patched_text.find("options_.occbin.simul.endo_init = d319_nonzero_endo_init;") < patched_text.find("oo_ = occbin.solver")
            )
            patched_drivers[mapping_mode] = patched_driver_m
        zero_driver_text = read(zero_driver)
        zero_driver_verified = f"M_.dname = '{branch_dnames['zero']}';" in zero_driver_text and "oo_ = occbin.solver" in zero_driver_text
        result["zero_driver"] = rel(zero_driver)
        result["zero_driver_sha256"] = sha256(zero_driver)
        result["zero_driver_branch_identity_verified"] = bool(zero_driver_verified)
        result["branch_dnames"] = branch_dnames
        result["patched_drivers"] = {mode: rel(path) for mode, path in patched_drivers.items()}
        result["patched_driver_sha256"] = {mode: sha256(path) for mode, path in patched_drivers.items()}
        result["injection_verified_before_solver_by_mode"] = injection_verified_by_mode
        result["injection_verified_before_solver"] = all(injection_verified_by_mode.values())
        if not zero_driver_verified:
            result["verdict"] = "D319_NONZERO_INIT_PREFLIGHT_BLOCKED_ZERO_DRIVER_NOT_VERIFIED"
            result["blocker"] = "zero standalone driver branch identity or solver call was not verified"
            return 1
        if not all(injection_verified_by_mode.values()):
            result["verdict"] = "D319_NONZERO_INIT_PREFLIGHT_BLOCKED_INJECTION_NOT_VERIFIED"
            result["blocker"] = "at least one patched driver did not prove endo_init injection before solver"
            return 1

        zero_run = run_octave_driver("zero_init_source", zero_driver.name, zero_driver.parent)
        zero_results = zero_driver.parent / branch_dnames["zero"] / "Output" / f"{base_mod.stem}_results.mat"
        zero_extract = extract_result("zero_init", str(zero_results.relative_to(zero_driver.parent)), zero_driver.parent) if zero_run["exit_code"] == 0 else {}
        zero_values, zero_head = parse_extract(zero_extract) if zero_extract else ({}, {})

        nonzero_results_by_mode: dict[str, dict[str, Any]] = {}
        nonzero_extract_by_mode: dict[str, dict[str, Any]] = {}
        nonzero_values_by_mode: dict[str, dict[str, str]] = {}
        nonzero_head_by_mode: dict[str, dict[str, dict[str, float | str]]] = {}
        for mapping_mode, patched_driver_m in patched_drivers.items():
            nonzero_run_m = run_octave_driver(f"nonzero_init_{mapping_mode}", patched_driver_m.name, patched_driver_m.parent)
            nonzero_results = patched_driver_m.parent / branch_dnames[mapping_mode] / "Output" / f"{base_mod.stem}_results.mat"
            nonzero_extract_m = extract_result(f"nonzero_init_{mapping_mode}", str(nonzero_results.relative_to(patched_driver_m.parent)), patched_driver_m.parent) if nonzero_run_m["exit_code"] == 0 else {}
            nonzero_values_m, nonzero_head_m = parse_extract(nonzero_extract_m) if nonzero_extract_m else ({}, {})
            nonzero_results_by_mode[mapping_mode] = nonzero_run_m
            nonzero_extract_by_mode[mapping_mode] = nonzero_extract_m
            nonzero_values_by_mode[mapping_mode] = nonzero_values_m
            nonzero_head_by_mode[mapping_mode] = nonzero_head_m
        run_rows = [
            {
                "label": "zero_init_source",
                "mapping_mode": "zero",
                "octave_exit": zero_run["exit_code"],
                "extract_exit": zero_extract.get("exit_code", "") if zero_extract else "",
                "piecewise_rows": zero_values.get("piecewise_rows", ""),
                "piecewise_cols": zero_values.get("piecewise_cols", ""),
                "finite_piecewise": zero_values.get("finite_piecewise", ""),
                "finite_linear": zero_values.get("finite_linear", ""),
                "binding_count": zero_values.get("binding_count", ""),
                "max_clamp_error": zero_values.get("max_clamp_error", ""),
                "stdout": zero_run["stdout"],
                "stderr": zero_run["stderr"],
            },
        ]
        for mapping_mode, nonzero_run_m in nonzero_results_by_mode.items():
            nonzero_extract_m = nonzero_extract_by_mode[mapping_mode]
            nonzero_values_m = nonzero_values_by_mode[mapping_mode]
            run_rows.append(
                {
                    "label": f"nonzero_init_{mapping_mode}",
                    "mapping_mode": mapping_mode,
                    "octave_exit": nonzero_run_m["exit_code"],
                    "extract_exit": nonzero_extract_m.get("exit_code", "") if nonzero_extract_m else "",
                    "piecewise_rows": nonzero_values_m.get("piecewise_rows", ""),
                    "piecewise_cols": nonzero_values_m.get("piecewise_cols", ""),
                    "finite_piecewise": nonzero_values_m.get("finite_piecewise", ""),
                    "finite_linear": nonzero_values_m.get("finite_linear", ""),
                    "binding_count": nonzero_values_m.get("binding_count", ""),
                    "max_clamp_error": nonzero_values_m.get("max_clamp_error", ""),
                    "stdout": nonzero_run_m["stdout"],
                    "stderr": nonzero_run_m["stderr"],
                }
            )
        write_tsv(
            RUN_TSV,
            run_rows,
            ["label", "mapping_mode", "octave_exit", "extract_exit", "piecewise_rows", "piecewise_cols", "finite_piecewise", "finite_linear", "binding_count", "max_clamp_error", "stdout", "stderr"],
        )
        deltas: list[dict[str, Any]] = []
        for mapping_mode, nonzero_head_m in nonzero_head_by_mode.items():
            for row in headline_delta_rows(zero_head, nonzero_head_m):
                row["mapping_mode"] = mapping_mode
                deltas.append(row)
        write_tsv(DELTA_TSV, deltas, ["mapping_mode", "headline", "zero_present", "nonzero_present", "zero_mean", "nonzero_mean", "delta_mean", "zero_last", "nonzero_last", "delta_last", "zero_min", "nonzero_min", "delta_min", "zero_max", "nonzero_max", "delta_max"])

        nonzero_ok_by_mode = {
            mode: (
                run["exit_code"] == 0
                and bool(nonzero_extract_by_mode[mode])
                and nonzero_extract_by_mode[mode].get("exit_code") == 0
                and nonzero_values_by_mode[mode].get("finite_piecewise") == "1"
                and nonzero_values_by_mode[mode].get("finite_linear") == "1"
            )
            for mode, run in nonzero_results_by_mode.items()
        }
        zero_ok = zero_run["exit_code"] == 0 and zero_extract and zero_extract.get("exit_code") == 0
        coverage_ok_by_mode = {mode: len(info["mapped"]) == len(pydsge_states) for mode, info in mapping_by_mode.items()}
        result.update(
            {
                "zero_run_ok": bool(zero_ok),
                "nonzero_run_ok_by_mode": {mode: bool(ok) for mode, ok in nonzero_ok_by_mode.items()},
                "nonzero_run_ok": bool(nonzero_ok_by_mode.get("exact_name")),
                "coverage_ok_all_pydsge_states_mapped_by_mode": {mode: bool(ok) for mode, ok in coverage_ok_by_mode.items()},
                "coverage_ok_all_pydsge_states_mapped": bool(coverage_ok_by_mode.get("exact_name")),
                "zero_values": zero_values,
                "nonzero_values_by_mode": nonzero_values_by_mode,
                "nonzero_values": nonzero_values_by_mode.get("exact_name", {}),
                "zero_run_command": zero_run,
                "nonzero_run_command_by_mode": nonzero_results_by_mode,
                "nonzero_run_command": nonzero_results_by_mode.get("exact_name", {}),
                "zero_extract_command": zero_extract,
                "nonzero_extract_command_by_mode": nonzero_extract_by_mode,
                "nonzero_extract_command": nonzero_extract_by_mode.get("exact_name", {}),
                "run_summary_tsv": rel(RUN_TSV),
                "delta_tsv": rel(DELTA_TSV),
                "mapping_tsv": rel(MAPPING_TSV),
                "run_seconds": round(time.time() - started, 3),
            }
        )
        if nonzero_ok_by_mode.get("lag_aware") and coverage_ok_by_mode.get("lag_aware"):
            result["verdict"] = "D319_LAG_AWARE_NONZERO_INIT_OCCBIN_PREFLIGHT_PASS_EXACTNESS_BOUND_REOPENED"
            result["blocker"] = ""
            rc = 0
        elif nonzero_ok_by_mode.get("exact_name") and coverage_ok_by_mode.get("exact_name"):
            result["verdict"] = "D319_NONZERO_INIT_OCCBIN_PREFLIGHT_PASS_EXACTNESS_BOUND_REOPENED"
            result["blocker"] = ""
            rc = 0
        elif any(nonzero_ok_by_mode.values()):
            result["verdict"] = "D319_NONZERO_INIT_OCCBIN_RUNTIME_PASS_MAPPING_COVERAGE_BLOCKED"
            result["blocker"] = "at least one nonzero-init OccBin run is finite, but accepted mapping coverage remains incomplete"
            rc = 0
        else:
            result["verdict"] = "D319_NONZERO_INIT_OCCBIN_PREFLIGHT_BLOCKED_RUNTIME"
            result["blocker"] = "nonzero-init OccBin run failed or returned nonfinite paths"
            rc = 1
        return rc
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D319_NONZERO_INIT_PREFLIGHT_RUNTIME_EXCEPTION"
        result["blocker"] = f"{type(exc).__name__}:{exc}"
        result["run_seconds"] = round(time.time() - started, 3)
        raise
    finally:
        result.setdefault("run_seconds", round(time.time() - started, 3))
        MANIFEST_JSON.write_text(
            json.dumps(
                {
                    "phase": "D319",
                    "git_commit": result.get("git_commit"),
                    "plan": rel(PLAN),
                    "python_executable": sys.executable,
                    "pydsge_python": str(PYDSGE_PYTHON),
                    "platform": platform.platform(),
                },
                indent=2,
                sort_keys=True,
            )
            + "\n",
            encoding="utf-8",
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_records(result)


if __name__ == "__main__":
    raise SystemExit(main())
