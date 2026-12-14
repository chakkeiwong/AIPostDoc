#!/usr/bin/env python3
"""D318 same-surface official-mask Dynare/OccBin comparator preflight.

This script mechanically adapts the D285 active-lambda Dynare runtime into
package-local OccBin files, injects D286 residual paths and author-style masks,
and classifies whether a genuine same-surface comparator frontier has been
opened. It is constructibility evidence only unless the explicit promotion
checks pass.
"""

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


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
LOGS = RUN / "logs"
GENERATED = RUN / "generated_mods"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
SRC = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"

PLAN = ROOT / "docs/plans/bgs_d318_same_surface_official_mask_occbin_comparator_preflight_plan_2026_07_02.md"

D285 = FOUNDATION / "bgs_d285_active_lambda_multipoint_pydsge_dynare_bridge_2026_07_01"
D285_MOD = D285 / "local_inputs/d279_paper_shadow_active_lambda_runtime.mod"
D286 = FOUNDATION / "bgs_d286_active_lambda_fresh_extraction_obc_gate_2026_07_01"
D286_NPZ = D286 / "run/output/d286_active_lambda_mode_fresh_active_lambda_epsd.npz"
D286_RESULT = D286 / "run/d286_active_lambda_fresh_extraction_obc_gate_result.json"
D317 = FOUNDATION / "bgs_d317_obc_independent_occbin_comparator_reopening_audit_2026_07_02"
D317_RESULT = D317 / "run/d317_obc_independent_occbin_comparator_reopening_audit_result.json"
AUTHOR_CFS = SRC / "projectlib_counterfactuals_raw.py"

RESULT_JSON = RUN / "d318_same_surface_official_mask_occbin_comparator_preflight_result.json"
MANIFEST_JSON = RUN / "d318_run_manifest.json"
SHOCK_TSV = RUN / "d318_shock_path_inventory.tsv"
MASK_TSV = RUN / "d318_official_mask_inventory.tsv"
RUN_TSV = RUN / "d318_occbin_run_summary.tsv"
HEADLINE_TSV = RUN / "d318_headline_delta_summary.tsv"
ROUTE_TSV = RUN / "d318_route_matrix.tsv"
CERTIFICATE = PKG / "committee_obc_same_surface_occbin_preflight_certificate_d318.md"
PHASE_RESULT = PKG / "d318_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d318.md"
NODE_CARD = PKG / "node_cards/d318_node_001_same_surface_official_mask_occbin.md"

SHOCKS = ["e_z", "e_u", "e_g", "e_i", "e_r", "e_p", "e_w", "e_lk", "e_qe_b", "e_qe_k", "e_cbl"]
MASK_SPECS = [
    ("baseline", []),
    ("official_no_e_r_from_2007q4", [("e_r", "2007Q4")]),
    ("official_no_cbl", [("e_cbl", "start")]),
    ("official_no_cbl_no_qe_b", [("e_cbl", "start"), ("e_qe_b", "start")]),
    ("official_no_cbl_no_qe_b_no_qe_k", [("e_cbl", "start"), ("e_qe_b", "start"), ("e_qe_k", "start")]),
]
MASK_IDS = {
    "baseline": "base",
    "official_no_e_r_from_2007q4": "noer",
    "official_no_cbl": "nocbl",
    "official_no_cbl_no_qe_b": "nocblqeb",
    "official_no_cbl_no_qe_b_no_qe_k": "nocblqebqek",
}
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


def git_commit() -> str:
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    return proc.stdout.strip() or "UNKNOWN"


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


def command_result(command_id: str, args: list[str], cwd: Path, timeout_seconds: int) -> dict[str, Any]:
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


def quarter_index(start: str, target: str) -> int:
    sm = re.fullmatch(r"(\d{4})Q([1-4])", start)
    tm = re.fullmatch(r"(\d{4})Q([1-4])", target)
    if sm is None or tm is None:
        raise ValueError(f"bad quarter start={start} target={target}")
    sy, sq = int(sm.group(1)), int(sm.group(2))
    ty, tq = int(tm.group(1)), int(tm.group(2))
    return (ty - sy) * 4 + (tq - sq)


def load_inputs() -> dict[str, np.ndarray]:
    if not D286_NPZ.exists():
        raise FileNotFoundError(D286_NPZ)
    z = np.load(D286_NPZ)
    return {key: np.asarray(z[key]) for key in z.files}


def shock_inventory(resid: np.ndarray) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    arr = np.asarray(resid[0], dtype=float)
    for idx, shock in enumerate(SHOCKS):
        col = arr[:, idx]
        rows.append(
            {
                "shock": shock,
                "index": idx,
                "periods": len(col),
                "finite": bool(np.isfinite(col).all()),
                "min": finite_float(np.nanmin(col)),
                "max": finite_float(np.nanmax(col)),
                "mean": finite_float(np.nanmean(col)),
                "std": finite_float(np.nanstd(col)),
                "max_abs": finite_float(np.nanmax(np.abs(col))),
                "nonzero_gt_1e12": int(np.sum(np.abs(col) > 1e-12)),
            }
        )
    return rows


def masked_residuals(resid: np.ndarray) -> tuple[dict[str, np.ndarray], list[dict[str, Any]]]:
    out: dict[str, np.ndarray] = {}
    rows: list[dict[str, Any]] = []
    start_2007q4 = quarter_index("1973Q1", "2007Q4")
    for mask_name, changes in MASK_SPECS:
        arr = np.asarray(resid[0], dtype=float).copy()
        changed_cells = 0
        missing: list[str] = []
        for shock, start in changes:
            if shock not in SHOCKS:
                missing.append(shock)
                continue
            shock_idx = SHOCKS.index(shock)
            start_idx = 0 if start == "start" else start_2007q4
            changed_cells += int(arr[start_idx:, shock_idx].size)
            arr[start_idx:, shock_idx] = 0.0
        out[mask_name] = arr
        rows.append(
            {
                "mask": mask_name,
                "changes": ",".join(f"{shock}:{start}" for shock, start in changes) or "none",
                "missing_shocks": ",".join(missing) or "none",
                "start_2007q4_zero_based_index": start_2007q4,
                "periods": arr.shape[0],
                "shock_count": arr.shape[1],
                "changed_cells": changed_cells,
                "finite": bool(np.isfinite(arr).all()),
            }
        )
    return out, rows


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


def shock_block(arr: np.ndarray, include_all: bool = False) -> str:
    lines = ["shocks(surprise);"]
    for idx, shock in enumerate(SHOCKS):
        col = np.asarray(arr[:, idx], dtype=float)
        if not include_all and not np.any(np.abs(col) > 1e-12):
            continue
        periods, values = compact_period_value_pairs(col)
        lines.append(f"  var {shock};")
        lines.append("  periods " + ", ".join(periods) + ";")
        lines.append("  values " + ", ".join(values) + ";")
    lines.append("end;")
    return "\n".join(lines)


def build_adapter_base() -> str:
    text = read(D285_MOD)
    if not text:
        raise FileNotFoundError(D285_MOD)
    if "occbin_constraints" in text:
        raise RuntimeError("D285 mod unexpectedly already contains occbin_constraints")
    pattern = (
        r"\s+\[name='NRP-028 constrained rate placeholder OBC_ZLB_NO_RUN_GUARD YAML-L143-L144'\]\n"
        r"\s+r = rn;\n"
    )
    replacement = """
  [name='NRP-028 constrained rate OBC_ZLB_ADAPTER_D318 YAML-L143-L144 BGS-C80', relax = 'ZLB']
  r = rn;

  [name='NRP-028 constrained rate OBC_ZLB_ADAPTER_D318 YAML-L143-L144 BGS-C80', bind = 'ZLB']
  r = x_bar;
"""
    new_text, count = re.subn(pattern, replacement, text, count=1)
    if count != 1:
        raise RuntimeError("could not locate unique constrained-rate placeholder row in D285 mod")
    marker = "\n\n// D56-DYN_C package-local estimation bridge."
    if marker not in new_text:
        raise RuntimeError("could not locate estimation bridge marker")
    new_text = new_text.split(marker)[0].rstrip()
    new_text += """

occbin_constraints;
  name 'ZLB'; bind rn < x_bar; relax rn >= x_bar;
end;
"""
    return new_text


def write_adapter(mask_name: str, arr: np.ndarray) -> Path:
    GENERATED.mkdir(parents=True, exist_ok=True)
    stem = f"d318_{MASK_IDS.get(mask_name, mask_name[:10])}_al_obc"
    path = GENERATED / f"{stem}.mod"
    body = build_adapter_base()
    body += f"""

// D318 same-surface official-mask OccBin comparator preflight.
// mask = {mask_name}
// Source surface: D285 active-lambda Dynare runtime.
// Shock path: D286 active-lambda residual path; this is a constructibility
// hypothesis, not a proven pydsge-vs-Dynare shock-unit identity.
// Initial state: high-level Dynare OccBin zero-state convention; D286 init is
// recorded separately and not yet mapped into this path.
steady;

{shock_block(arr)}

occbin_setup;
occbin_solver(simul_periods={SIM_PERIODS}, simul_check_ahead_periods={CHECK_AHEAD});
"""
    write_text(path, body)
    return path


def write_syntax_probe(arr: np.ndarray) -> Path:
    GENERATED.mkdir(parents=True, exist_ok=True)
    path = GENERATED / "d318_shock_path_syntax_probe.mod"
    body = """
var y r rn;
varexo e_z e_u e_g e_i e_r e_p e_w e_lk e_qe_b e_qe_k e_cbl;
parameters rho x_bar;
rho = 0.5;
x_bar = -1;
model;
  rn = rho*rn(-1) + e_z + e_u + e_g + e_i + e_r + e_p + e_w + e_lk + e_qe_b + e_qe_k + e_cbl;
  [name='D318 syntax probe rate equation', relax = 'ZLB']
  r = rn;
  [name='D318 syntax probe rate equation', bind = 'ZLB']
  r = x_bar;
  y = r;
end;
occbin_constraints;
  name 'ZLB'; bind rn < x_bar; relax rn >= x_bar;
end;
steady;
""" + shock_block(arr, include_all=True) + """
occbin_setup;
"""
    write_text(path, body)
    return path


def run_adapter(mask_name: str, mod_path: Path) -> dict[str, Any]:
    stem = mod_path.stem
    parser = command_result(
        f"d318_{mask_name}_parser",
        ["timeout", "120", "dynare-preprocessor", mod_path.name, "onlyjson", "json=parse", "notime"],
        mod_path.parent,
        130,
    )
    preprocessor = command_result(
        f"d318_{mask_name}_preprocessor",
        ["timeout", "120", "dynare-preprocessor", mod_path.name, "notime"],
        mod_path.parent,
        130,
    )
    dynare_eval = f"addpath('/usr/lib/dynare/matlab'); dynare {mod_path.name} noclearall nograph nointeractive;"
    dynare = command_result(
        f"d318_{mask_name}_dynare_occbin",
        ["timeout", "420", "octave", "--no-gui", "--quiet", "--eval", dynare_eval],
        mod_path.parent,
        430,
    )
    extract_code = f"""
try
  load('{stem}/Output/{stem}_results.mat');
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
  clamp_ok = true;
  max_clamp_error = 0;
  if any(binding)
    max_clamp_error = max(abs(r_path(binding) - xbar));
    clamp_ok = max_clamp_error < 1e-7;
  endif
  printf('mask={mask_name}\\n');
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
  printf('clamp_ok=%d\\n', clamp_ok);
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
    extract = command_result(
        f"d318_{mask_name}_extract",
        ["timeout", "120", "octave", "--no-gui", "--quiet", "--eval", extract_code],
        mod_path.parent,
        130,
    )
    return {
        "mask": mask_name,
        "mod_path": rel(mod_path),
        "mod_sha256": sha256(mod_path),
        "parser_exit": parser["exit_code"],
        "preprocessor_exit": preprocessor["exit_code"],
        "dynare_exit": dynare["exit_code"],
        "extract_exit": extract["exit_code"],
        "parser_log": parser["stderr"],
        "dynare_stdout": dynare["stdout"],
        "dynare_stderr": dynare["stderr"],
        "extract_stdout": extract["stdout"],
        "extract_stderr": extract["stderr"],
        "commands": [parser, preprocessor, dynare, extract],
    }


def parse_extract(run: dict[str, Any]) -> dict[str, Any]:
    stdout = ROOT / run["extract_stdout"]
    text = read(stdout)
    out: dict[str, Any] = {}
    for line in text.splitlines():
        if "=" in line and not line.startswith("headline:"):
            key, value = line.split("=", 1)
            out[key.strip()] = value.strip()
    return out


def parse_headlines(run: dict[str, Any]) -> dict[str, dict[str, float | str]]:
    stdout = ROOT / run["extract_stdout"]
    text = read(stdout)
    rows: dict[str, dict[str, float | str]] = {}
    for line in text.splitlines():
        if not line.startswith("headline:"):
            continue
        parts = line.split(":")
        if len(parts) < 7:
            continue
        name = parts[1]
        values: dict[str, float | str] = {}
        for token in parts[2:]:
            if "=" not in token:
                continue
            key, value = token.split("=", 1)
            values[key] = finite_float(value)
        rows[name] = values
    return rows


def summarize_runs(runs: list[dict[str, Any]], init: np.ndarray) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    init_norm = float(np.linalg.norm(np.asarray(init[0], dtype=float)))
    init_max_abs = float(np.max(np.abs(np.asarray(init[0], dtype=float))))
    for run in runs:
        parsed = parse_extract(run) if run.get("extract_exit") == 0 else {}
        rows.append(
            {
                "mask": run["mask"],
                "mod_path": run["mod_path"],
                "parser_exit": run["parser_exit"],
                "preprocessor_exit": run["preprocessor_exit"],
                "dynare_exit": run["dynare_exit"],
                "extract_exit": run["extract_exit"],
                "piecewise_rows": parsed.get("piecewise_rows", ""),
                "piecewise_cols": parsed.get("piecewise_cols", ""),
                "finite_piecewise": parsed.get("finite_piecewise", ""),
                "finite_linear": parsed.get("finite_linear", ""),
                "max_abs_piecewise": parsed.get("max_abs_piecewise", ""),
                "x_bar": parsed.get("x_bar", ""),
                "min_rn_minus_xbar": parsed.get("min_rn_minus_xbar", ""),
                "binding_count": parsed.get("binding_count", ""),
                "max_clamp_error": parsed.get("max_clamp_error", ""),
                "clamp_ok": parsed.get("clamp_ok", ""),
                "d286_init_l2_norm": init_norm,
                "d286_init_max_abs": init_max_abs,
                "initial_state_status": "not_mapped_high_level_dynare_zero_state",
            }
        )
    return rows


def headline_delta_rows(runs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    by_mask = {run["mask"]: parse_headlines(run) for run in runs if run.get("extract_exit") == 0}
    baseline = by_mask.get("baseline", {})
    rows: list[dict[str, Any]] = []
    for mask, headlines in by_mask.items():
        for name in HEADLINES:
            h = headlines.get(name, {})
            b = baseline.get(name, {})
            present = h.get("present", "0")
            b_present = b.get("present", "0")
            def delta(field: str) -> float | str:
                try:
                    return float(h[field]) - float(b[field])
                except Exception:
                    return ""
            rows.append(
                {
                    "mask": mask,
                    "headline": name,
                    "present": present,
                    "baseline_present": b_present,
                    "min": h.get("min", ""),
                    "max": h.get("max", ""),
                    "mean": h.get("mean", ""),
                    "last": h.get("last", ""),
                    "delta_min_vs_baseline": delta("min") if mask != "baseline" else 0.0,
                    "delta_max_vs_baseline": delta("max") if mask != "baseline" else 0.0,
                    "delta_mean_vs_baseline": delta("mean") if mask != "baseline" else 0.0,
                    "delta_last_vs_baseline": delta("last") if mask != "baseline" else 0.0,
                }
            )
    return rows


def route_matrix(verdict: str, syntax_exit: int, runs: list[dict[str, Any]], run_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    all_runtime_ok = bool(runs) and all(run.get("dynare_exit") == 0 and run.get("extract_exit") == 0 for run in runs)
    any_binding = any(str(row.get("binding_count", "0")) not in {"", "0"} for row in run_rows)
    clamp_ok = all(str(row.get("clamp_ok", "")) in {"1", "true", "True"} for row in run_rows if str(row.get("binding_count", "0")) not in {"", "0"})
    return [
        {
            "route": "R1 generated 185-period shock-path syntax",
            "status": "pass" if syntax_exit == 0 else "blocked",
            "evidence": f"syntax preprocessor exit {syntax_exit}",
            "gate_effect": "required_precondition_only",
            "next_action": "if blocked, use direct MATLAB options_.occbin.simul.SHOCKS injection route",
        },
        {
            "route": "R2 baseline and official-mask Dynare/OccBin runtime",
            "status": "pass" if all_runtime_ok else "blocked",
            "evidence": "; ".join(f"{run['mask']} dynare/extract {run['dynare_exit']}/{run['extract_exit']}" for run in runs),
            "gate_effect": "constructibility_preflight" if all_runtime_ok else "does_not_reopen",
            "next_action": "if pass, compare headline paths and classify initial-state/shock-unit blockers",
        },
        {
            "route": "R3 lower-bound binding/clamp sanity",
            "status": "pass" if any_binding and clamp_ok else "not_demonstrated",
            "evidence": f"any_binding={any_binding}; clamp_ok={clamp_ok}",
            "gate_effect": "sanity_only",
            "next_action": "binding/clamp sanity is not exact OBC equivalence",
        },
        {
            "route": "R4 headline extraction",
            "status": "pass" if all_runtime_ok else "blocked",
            "evidence": f"headline table {rel(HEADLINE_TSV)}",
            "gate_effect": "nominates_exactness_bound_frontier" if all_runtime_ok else "does_not_reopen",
            "next_action": "requires same-object pydsge comparator path and quantitative error bound",
        },
        {
            "route": "R5 same-object initial-state and shock-unit contract",
            "status": "blocked",
            "evidence": "D286 init is nonzero and high-level Dynare OccBin path uses steady/zero initial state; pydsge residual units are not proven identical to Dynare surprise shocks",
            "gate_effect": "prevents_structural_promotion",
            "next_action": "derive direct OccBin solver call with D286 initial state and audited shock-unit mapping, or compute accepted approximation error bound",
        },
        {
            "route": "R6 D293 exact-OBC/accepted-approximation gate",
            "status": "blocked" if verdict != "D318_SAME_SURFACE_OFFICIAL_MASK_OCCBIN_PREFLIGHT_PASS_NEEDS_EXACTNESS_BOUND" else "opened_next_frontier_not_passed",
            "evidence": verdict,
            "gate_effect": "not_final_gate_pass",
            "next_action": "do not claim structural QE/CBL effect sizes until R5 and exactness/error-bound checks pass",
        },
    ]


def write_markdown(result: dict[str, Any], routes: list[dict[str, Any]], run_rows: list[dict[str, Any]]) -> None:
    route_lines = "\n".join(
        f"| {row['route']} | {row['status']} | {row['gate_effect']} | {row['next_action']} |" for row in routes
    )
    run_lines = "\n".join(
        f"| {row['mask']} | {row['dynare_exit']}/{row['extract_exit']} | {row['finite_piecewise']} | {row['binding_count']} | {row['clamp_ok']} |"
        for row in run_rows
    )
    verdict = result["verdict"]
    certificate = f"""# D318 Same-Surface Official-Mask OccBin Preflight Certificate

Date: 2026-07-02

Verdict:

```text
{verdict}
```

D318 generates a package-local same-surface Dynare/OccBin preflight from the
D285 active-lambda runtime and the D286 active-lambda residual path. This is a
constructibility probe, not a final OBC validation. The key scientific guard is
that the high-level Dynare OccBin route still uses its own zero/steady initial
state convention, while the D286 pydsge extraction has a nonzero initial state.
The pydsge residual units are also not yet proven identical to Dynare surprise
shock units.

## Route Matrix

| route | status | gate effect | next action |
| --- | --- | --- | --- |
{route_lines}

## Runtime Summary

| mask | Dynare/extract exits | finite piecewise | binding count | clamp ok |
| --- | --- | --- | --- | --- |
{run_lines}

## Nonclaims

- no final BGS truth;
- no paper-error claim;
- no publication-grade posterior or MCMC claim;
- no exact pydsge-vs-Dynare OBC equivalence;
- no accepted approximation-error bound;
- no independently validated structural QE/CBL effect sizes.
"""
    write_text(CERTIFICATE, certificate)
    write_text(
        PHASE_RESULT,
        f"""# D318 Phase Result

Verdict: `{verdict}`

D318 was run under the D293 final committee closure goal. It tests whether the
D317 adapter smoke can be advanced into a same-surface official-mask Dynare/
OccBin comparator preflight using the D286 residual path. The result is
recorded in `{rel(RESULT_JSON)}` and `{rel(ROUTE_TSV)}`.

The preflight remains non-promotional unless the initial-state and shock-unit
contracts are solved and a pydsge-vs-Dynare same-object error bound is computed.
""",
    )
    write_text(
        SENIOR_READOUT,
        f"""# Senior-PI Readout: D318

D318 verdict: `{verdict}`.

The run is useful if and only if it has created a concrete next frontier:
direct same-object initial-state/shock-unit alignment and an error-bound
comparison. It does not by itself validate the paper's QE/CBL effect sizes.
""",
    )
    write_text(
        NODE_CARD,
        f"""# D318 Node 001: Same-Surface Official-Mask OccBin Comparator

Hypothesis: the D286 residual path and author masks can be injected into the
D285 selected active-lambda Dynare/OccBin adapter.

Verdict: `{verdict}`.

Evidence: `{rel(RESULT_JSON)}`.

Branch action: continue only with source-backed initial-state/shock-unit
alignment or a quantitative approximation-bound protocol. Do not launch
posterior/MCMC or claim structural QE/CBL validation from this node.
""",
    )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    GENERATED.mkdir(parents=True, exist_ok=True)

    commands: list[dict[str, Any]] = []
    required = [PLAN, D285_MOD, D286_NPZ, D286_RESULT, D317_RESULT, AUTHOR_CFS]
    missing = [rel(path) for path in required if not path.exists()]
    if missing:
        result = {
            "phase": "D318",
            "verdict": "D318_SAME_SURFACE_OFFICIAL_MASK_OCCBIN_PREFLIGHT_BLOCKED_BY_RUNTIME",
            "missing_inputs": missing,
            "all_final_gates_pass": False,
        }
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True))
        return 1

    data = load_inputs()
    resid = np.asarray(data["resid"], dtype=float)
    init = np.asarray(data["init"], dtype=float)
    masked, mask_rows = masked_residuals(resid)
    shock_rows = shock_inventory(resid)
    write_tsv(SHOCK_TSV, shock_rows, ["shock", "index", "periods", "finite", "min", "max", "mean", "std", "max_abs", "nonzero_gt_1e12"])
    write_tsv(MASK_TSV, mask_rows, ["mask", "changes", "missing_shocks", "start_2007q4_zero_based_index", "periods", "shock_count", "changed_cells", "finite"])

    syntax_probe = write_syntax_probe(masked["baseline"])
    syntax_cmd = command_result(
        "d318_shock_path_syntax_probe_preprocessor",
        ["timeout", "120", "dynare-preprocessor", syntax_probe.name, "notime"],
        syntax_probe.parent,
        130,
    )
    commands.append(syntax_cmd)

    runs: list[dict[str, Any]] = []
    if syntax_cmd["exit_code"] == 0:
        for mask_name, arr in masked.items():
            mod_path = write_adapter(mask_name, arr)
            run = run_adapter(mask_name, mod_path)
            runs.append(run)
            commands.extend(run["commands"])

    run_rows = summarize_runs(runs, init)
    write_tsv(
        RUN_TSV,
        run_rows,
        [
            "mask",
            "mod_path",
            "parser_exit",
            "preprocessor_exit",
            "dynare_exit",
            "extract_exit",
            "piecewise_rows",
            "piecewise_cols",
            "finite_piecewise",
            "finite_linear",
            "max_abs_piecewise",
            "x_bar",
            "min_rn_minus_xbar",
            "binding_count",
            "max_clamp_error",
            "clamp_ok",
            "d286_init_l2_norm",
            "d286_init_max_abs",
            "initial_state_status",
        ],
    )
    headline_rows = headline_delta_rows(runs)
    write_tsv(
        HEADLINE_TSV,
        headline_rows,
        [
            "mask",
            "headline",
            "present",
            "baseline_present",
            "min",
            "max",
            "mean",
            "last",
            "delta_min_vs_baseline",
            "delta_max_vs_baseline",
            "delta_mean_vs_baseline",
            "delta_last_vs_baseline",
        ],
    )

    all_runtime_ok = bool(runs) and all(run.get("parser_exit") == 0 and run.get("dynare_exit") == 0 and run.get("extract_exit") == 0 for run in runs)
    any_finite = any(str(row.get("finite_piecewise", "")) == "1" for row in run_rows)
    if syntax_cmd["exit_code"] != 0:
        verdict = "D318_SAME_SURFACE_OFFICIAL_MASK_OCCBIN_PREFLIGHT_BLOCKED_BY_SHOCK_PATH"
    elif not all_runtime_ok:
        verdict = "D318_SAME_SURFACE_OFFICIAL_MASK_OCCBIN_PREFLIGHT_BLOCKED_BY_RUNTIME"
    elif not any_finite:
        verdict = "D318_SAME_SURFACE_OFFICIAL_MASK_OCCBIN_PREFLIGHT_NOT_PROMOTABLE"
    else:
        verdict = "D318_SAME_SURFACE_OFFICIAL_MASK_OCCBIN_PREFLIGHT_PASS_NEEDS_EXACTNESS_BOUND"

    routes = route_matrix(verdict, int(syntax_cmd["exit_code"]), runs, run_rows)
    write_tsv(ROUTE_TSV, routes, ["route", "status", "evidence", "gate_effect", "next_action"])

    manifest = {
        "phase": "D318",
        "git_commit": git_commit(),
        "platform": platform.platform(),
        "python": sys.executable,
        "plan": rel(PLAN),
        "inputs": {
            "d285_mod": rel(D285_MOD),
            "d285_mod_sha256": sha256(D285_MOD),
            "d286_npz": rel(D286_NPZ),
            "d286_npz_sha256": sha256(D286_NPZ),
            "d286_result": rel(D286_RESULT),
            "d317_result": rel(D317_RESULT),
            "author_counterfactual_script": rel(AUTHOR_CFS),
        },
        "commands": commands,
    }
    MANIFEST_JSON.write_text(json.dumps(manifest, indent=2, sort_keys=True, default=json_default), encoding="utf-8")

    result = {
        "phase": "D318",
        "objective": "same-surface official-mask Dynare/OccBin comparator preflight",
        "verdict": verdict,
        "all_final_gates_pass": False,
        "reopens_d293_obc_gate": False,
        "opens_exactness_bound_frontier": verdict == "D318_SAME_SURFACE_OFFICIAL_MASK_OCCBIN_PREFLIGHT_PASS_NEEDS_EXACTNESS_BOUND",
        "syntax_probe_exit": syntax_cmd["exit_code"],
        "mask_count": len(mask_rows),
        "runtime_run_count": len(runs),
        "runtime_all_ok": all_runtime_ok,
        "d286_init_l2_norm": finite_float(np.linalg.norm(init[0])),
        "d286_init_max_abs": finite_float(np.max(np.abs(init[0]))),
        "elapsed_seconds": round(time.time() - started, 3),
        "git_commit": git_commit(),
        "platform": platform.platform(),
        "python_executable": sys.executable,
        "artifacts": {
            "shock_inventory": rel(SHOCK_TSV),
            "mask_inventory": rel(MASK_TSV),
            "run_summary": rel(RUN_TSV),
            "headline_delta_summary": rel(HEADLINE_TSV),
            "route_matrix": rel(ROUTE_TSV),
            "certificate": rel(CERTIFICATE),
            "phase_result": rel(PHASE_RESULT),
            "senior_readout": rel(SENIOR_READOUT),
            "node_card": rel(NODE_CARD),
            "manifest": rel(MANIFEST_JSON),
        },
        "nonclaims": [
            "no_final_bgs_truth",
            "no_paper_error_claim",
            "no_publication_grade_posterior",
            "no_exact_pydsge_dynare_obc_equivalence",
            "no_accepted_approximation_error_bound",
            "no_structural_qe_cbl_effect_size_validation",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default), encoding="utf-8")
    write_markdown(result, routes, run_rows)
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
