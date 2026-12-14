#!/usr/bin/env python3
"""D338 same-object OBC initial-state and shock-unit audit."""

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


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
NODE_DIR = PKG / "node_cards"
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

PLAN = ROOT / "docs/plans/bgs_d338_same_object_obc_initial_state_and_shock_unit_audit_plan_2026_07_02.md"
D286 = BASE / "bgs_d286_active_lambda_fresh_extraction_obc_gate_2026_07_01"
D286_RUNNER = D286 / "run/d286_active_lambda_fresh_extraction_obc_gate.py"
D286_NPZ = D286 / "run/output/d286_active_lambda_mode_fresh_active_lambda_epsd.npz"
D330 = BASE / "bgs_d330_active_lambda_dynare_same_parameter_replay_2026_07_02"
D330_MAPPING = D330 / "run/d330_initial_state_mapping.tsv"
D330_PYDSGE_STATES = D330 / "run/d330_pydsge_state_order.tsv"
D330_DYNARE_ENDO = D330 / "run/d330_dynare_endo_order.tsv"
D330_LAG_DRIVER = D330 / "run/generated_mods/d330_lag_aware_driver.m"
D330_LAG_VECTOR = D330 / "run/generated_mods/d330_lag_aware_init_vector.m"
D330_MOD = D330 / "run/generated_mods/d330_active_lambda_same_parameter.mod"
D333 = BASE / "bgs_d333_true_prefix_boundary_regime_diagnostic_2026_07_02"
D333_LAG_DRIVER = D333 / "run/generated_mods/d333_lag_aware_base_h101_driver.m"
D336 = BASE / "bgs_d336_full_path_obc_semantic_boundary_audit_2026_07_02"
D336_GATE = D336 / "run/d336_gate_classification.tsv"

PYDSGE_ENGINE = Path("/home/chakwong/miniconda3/envs/bgs-pydsge-py38/lib/python3.8/site-packages/pydsge/engine.py")
PYDSGE_TOOLS = Path("/home/chakwong/miniconda3/envs/bgs-pydsge-py38/lib/python3.8/site-packages/pydsge/tools.py")
DYNARE_SOLVER = Path("/usr/lib/dynare/matlab/+occbin/solve_one_constraint.m")

RESULT_JSON = RUN / "d338_same_object_obc_initial_state_and_shock_unit_audit_result.json"
MANIFEST_JSON = RUN / "d338_run_manifest.json"
STATE_CLASS_TSV = RUN / "d338_initial_state_mapping_classification.tsv"
STATE_SUMMARY_TSV = RUN / "d338_initial_state_mapping_summary.tsv"
SHOCK_TSV = RUN / "d338_shock_unit_audit.tsv"
SHOCK_MOMENT_TSV = RUN / "d338_shock_moment_comparison.tsv"
SOURCE_TSV = RUN / "d338_source_semantics.tsv"
GATE_TSV = RUN / "d338_gate_classification.tsv"
PHASE_RESULT = PKG / "d338_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d338.md"
NODE_CARD = NODE_DIR / "d338_node_001_same_object_mapping_unit_contract.md"

SHOCKS = ["e_z", "e_u", "e_g", "e_i", "e_r", "e_p", "e_w", "e_lk", "e_qe_b", "e_qe_k", "e_cbl"]
SPECIAL_BOOKKEEPING_LAGS = {"w_lag", "c_r_lag", "i_lag", "Pi_lag", "i_f_lag", "cf_r_lag"}
SPECIAL_AUX_MAP = {
    "AUX_ENDO_LAG_52_1": "eps_qe_b_GDP_LAG1",
    "AUX_ENDO_LAG_54_1": "eps_qe_k_GDP_LAG1",
    "AUX_EXO_LAG_91_0": "e_p_VAR",
    "AUX_EXO_LAG_92_0": "e_w_VAR",
}
L2_COVERAGE_THRESHOLD = 0.999
ABS_TOL = 1e-12


def strip_suffix(value: str, suffix: str) -> str:
    if value.endswith(suffix):
        return value[: -len(suffix)]
    return value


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


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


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


def as_float(value: Any, default: float = 0.0) -> float:
    try:
        v = float(value)
    except Exception:
        return default
    return v if math.isfinite(v) else default


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    return proc.stdout.strip() or "UNKNOWN"


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def setup_pydsge() -> tuple[Any, np.ndarray, np.ndarray]:
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)
    d286 = load_module(D286_RUNNER, "d338_d286")
    mod, _loaded, _names, _raw = d286.setup_active_lambda_nonlinear()
    z = np.load(D286_NPZ)
    pars = np.asarray(z["pars"], dtype=float)
    init = np.asarray(z["init"], dtype=float)
    resid = np.asarray(z["resid"], dtype=float)
    mod.set_par(pars[0], l_max=3, k_max=16)
    return mod, init, resid


def parse_dynare_names_from_driver(driver: Path) -> tuple[list[str], list[str]]:
    text = read(driver)
    endo_pairs = re.findall(r"M_\.endo_names\((\d+)\) = \{'([^']+)'\};", text)
    exo_pairs = re.findall(r"M_\.exo_names\((\d+)\) = \{'([^']+)'\};", text)
    endo = [name for _idx, name in sorted(((int(idx), name) for idx, name in endo_pairs), key=lambda x: x[0])]
    exo = [name for _idx, name in sorted(((int(idx), name) for idx, name in exo_pairs), key=lambda x: x[0])]
    return endo, exo


def parse_init_vector(vector_path: Path) -> np.ndarray:
    text = read(vector_path)
    match = re.search(r"d330_nonzero_endo_init\s*=\s*\[(.*?)\]';", text, flags=re.S)
    if not match:
        return np.asarray([], dtype=float)
    values = [float(x) for x in match.group(1).split()]
    return np.asarray(values, dtype=float)


def extract_injection_order(driver_path: Path) -> dict[str, Any]:
    lines = read(driver_path).splitlines()
    init_lines = [idx + 1 for idx, line in enumerate(lines) if "options_.occbin.simul.endo_init" in line]
    solver_lines = [idx + 1 for idx, line in enumerate(lines) if "oo_ = occbin.solver" in line]
    return {
        "driver": rel(driver_path),
        "exists": driver_path.exists(),
        "sha256": sha256(driver_path) if driver_path.exists() else "",
        "endo_init_lines": ",".join(str(x) for x in init_lines),
        "solver_lines": ",".join(str(x) for x in solver_lines),
        "injection_before_solver": bool(init_lines and solver_lines and min(init_lines) < min(solver_lines)),
    }


def classify_mapping(rows: list[dict[str, str]], pyd_state_values: dict[str, float]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    lag_rows = [row for row in rows if row.get("mapping_mode") == "lag_aware"]
    class_rows: list[dict[str, Any]] = []
    mapped_pyd: set[str] = set()
    for row in lag_rows:
        p_name = row.get("pydsge_name", "")
        d_name = row.get("dynare_name", "")
        status = row.get("mapping_status", "")
        value = as_float(row.get("init_value", "0"))
        if p_name:
            mapped_pyd.add(p_name)
        if status == "mapped_exact_name":
            class_name = "exact_name_mapped"
            reason = "pydsge state name equals Dynare endogenous name"
            gate = "PASS"
        elif status == "mapped_pydsge_lag_to_dynare_initial_current":
            parent = strip_suffix(p_name, "_lag")
            current_value = pyd_state_values.get(parent, math.nan)
            same_as_parent = math.isfinite(current_value) and abs(current_value - value) <= 1e-8
            class_name = "lag_state_mapped_to_parent_current"
            reason = f"pydsge explicit lag `{p_name}` maps to Dynare initial value for `{d_name}`; current parent diff={finite_float(value - current_value) if math.isfinite(current_value) else 'missing_parent'}"
            gate = "PASS" if same_as_parent or p_name in SPECIAL_BOOKKEEPING_LAGS else "REVIEW"
        elif status == "mapped_generated_aux_from_pydsge_state":
            expected = SPECIAL_AUX_MAP.get(d_name)
            class_name = "generated_auxiliary_lag_mapped"
            reason = f"Dynare generated auxiliary `{d_name}` mapped from pydsge state `{p_name}`; expected source `{expected}`"
            gate = "PASS" if expected == p_name else "FAIL"
        elif status == "dynare_only_zero_filled":
            class_name = "dynare_only_zero_filled"
            reason = "Dynare declaration has no pydsge state; usually observable/static reporting variable or generated output slot"
            gate = "EXPLANATORY"
        elif status == "pydsge_only_unmapped" and p_name in SPECIAL_BOOKKEEPING_LAGS:
            parent = strip_suffix(p_name, "_lag")
            current_value = pyd_state_values.get(parent, math.nan)
            same_as_parent = math.isfinite(current_value) and abs(current_value - value) <= 1e-8
            class_name = "pydsge_only_bookkeeping_lag"
            reason = f"explicit pydsge lag state; Dynare uses parent variable history; parent `{parent}` mapped exact-name; lag-parent diff={finite_float(value - current_value) if math.isfinite(current_value) else 'missing_parent'}"
            gate = "PASS" if same_as_parent and parent in mapped_pyd else "REVIEW"
        elif status == "pydsge_only_unmapped":
            class_name = "pydsge_only_unexplained"
            reason = "pydsge state has no Dynare declaration/order mapping under D330 lag-aware contract"
            gate = "FAIL" if abs(value) > ABS_TOL else "EXPLANATORY"
        else:
            class_name = "unknown_status"
            reason = f"unrecognized D330 status `{status}`"
            gate = "FAIL"
        class_rows.append(
            {
                "mapping_mode": "lag_aware",
                "dynare_index_1based": row.get("dynare_index_1based", ""),
                "dynare_name": d_name,
                "pydsge_index_0based": row.get("pydsge_index_0based", ""),
                "pydsge_name": p_name,
                "init_value": finite_float(value),
                "abs_init_value": finite_float(abs(value)),
                "d330_mapping_status": status,
                "d338_class": class_name,
                "d338_gate": gate,
                "reason": reason,
            }
        )
    summary_rows: list[dict[str, Any]] = []
    for class_name in sorted({row["d338_class"] for row in class_rows}):
        members = [row for row in class_rows if row["d338_class"] == class_name]
        vals = np.asarray([as_float(row["init_value"]) for row in members if row["pydsge_name"]], dtype=float)
        summary_rows.append(
            {
                "class": class_name,
                "row_count": len(members),
                "pydsge_state_count": sum(1 for row in members if row["pydsge_name"]),
                "l2_norm": finite_float(np.linalg.norm(vals)) if vals.size else 0.0,
                "max_abs": finite_float(np.max(np.abs(vals))) if vals.size else 0.0,
                "gate_counts": ",".join(f"{gate}:{sum(1 for row in members if row['d338_gate'] == gate)}" for gate in sorted({row["d338_gate"] for row in members})),
            }
        )
    return class_rows, summary_rows


def parse_shock_block_from_mod(mod_path: Path) -> list[dict[str, Any]]:
    text = read(mod_path)
    rows: list[dict[str, Any]] = []
    blocks = re.findall(r"var\s+([^;]+);\s*periods\s+([^;]+);\s*values\s+([^;]+);", text, flags=re.S)
    for shock, periods_s, values_s in blocks:
        periods: list[int] = []
        for part in periods_s.replace("\n", " ").split(","):
            part = part.strip()
            if not part:
                continue
            if ":" in part:
                a, b = [int(x) for x in part.split(":", 1)]
                periods.extend(range(a, b + 1))
            else:
                periods.append(int(part))
        values: list[float] = []
        for part in values_s.replace("\n", " ").split(","):
            part = part.strip()
            if part:
                values.append(float(part))
        if len(values) == 1 and len(periods) > 1:
            values = values * len(periods)
        for period, value in zip(periods, values):
            rows.append({"shock": shock.strip(), "period_1based": period, "value": value})
    return rows


def shock_moments(shock_names: list[str], resid: np.ndarray, mod_rows: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    first_path = np.asarray(resid[0], dtype=float)
    mod_by_key = {(row["shock"], int(row["period_1based"])): float(row["value"]) for row in mod_rows}
    moment_rows: list[dict[str, Any]] = []
    mismatch_rows: list[dict[str, Any]] = []
    for col, shock in enumerate(shock_names):
        series = first_path[:, col]
        mod_series = np.asarray([mod_by_key.get((shock, t + 1), 0.0) for t in range(first_path.shape[0])], dtype=float)
        diff = series - mod_series
        absdiff = np.abs(diff)
        max_idx = int(np.argmax(absdiff)) if absdiff.size else -1
        moment_rows.append(
            {
                "shock": shock,
                "resid_min": finite_float(np.min(series)),
                "resid_max": finite_float(np.max(series)),
                "resid_mean": finite_float(np.mean(series)),
                "resid_std": finite_float(np.std(series)),
                "mod_min": finite_float(np.min(mod_series)),
                "mod_max": finite_float(np.max(mod_series)),
                "mod_mean": finite_float(np.mean(mod_series)),
                "mod_std": finite_float(np.std(mod_series)),
                "max_abs_resid_minus_mod": finite_float(np.max(absdiff)),
                "max_abs_diff_period": max_idx + 1 if max_idx >= 0 else "",
                "nonzero_resid_count": int(np.sum(np.abs(series) > ABS_TOL)),
                "nonzero_mod_count": int(np.sum(np.abs(mod_series) > ABS_TOL)),
            }
        )
        for idx, val in enumerate(absdiff):
            if val > 1e-10:
                mismatch_rows.append({"shock": shock, "period_1based": idx + 1, "resid_value": series[idx], "mod_value": mod_series[idx], "diff": diff[idx], "abs_diff": val})
                if len(mismatch_rows) > 200:
                    break
    return moment_rows, mismatch_rows


def line_with(path: Path, needles: list[str]) -> list[dict[str, Any]]:
    lines = read(path).splitlines()
    rows: list[dict[str, Any]] = []
    for needle in needles:
        for idx, line in enumerate(lines, start=1):
            if needle in line:
                rows.append({"source_file": rel(path), "line": idx, "needle": needle, "text": line.strip()})
    return rows


def source_rows() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    rows.extend(line_with(D286_RUNNER, ["resid", "active_lambda_mode_fresh_active_lambda_epsd.npz", "np.savez"]))
    rows.extend(line_with(D330_MOD, ["shocks(surprise)", "var e_", "values"]))
    rows.extend(line_with(D330_LAG_DRIVER, ["options_.occbin.simul.endo_init", "M_.surprise_shocks", "struct('exo_id'"]))
    rows.extend(line_with(PYDSGE_ENGINE, ["def find_lk", "t_func", "state, (l, k)"]))
    rows.extend(line_with(PYDSGE_TOOLS, ["resid", "simulate", "state, (l, k), flag"]))
    rows.extend(line_with(DYNARE_SOLVER, ["options_.occbin.simul.endo_init", "options_.occbin.simul.SHOCKS", "periodic_solution"]))
    for row in rows:
        if row["source_file"].endswith("d286_active_lambda_fresh_extraction_obc_gate.py"):
            row["semantics"] = "D286 stores pydsge initial state and residual array used for replay"
        elif row["source_file"].endswith(".mod"):
            row["semantics"] = "D330 writes residual values directly into Dynare surprise-shock block"
        elif row["source_file"].endswith("d330_lag_aware_driver.m"):
            row["semantics"] = "generated Dynare driver materializes endo_init and surprise shocks before solver"
        elif "pydsge" in row["source_file"]:
            row["semantics"] = "pydsge transition consumes state and eps_t directly"
        else:
            row["semantics"] = "Dynare OccBin solver consumes declared endo_init and SHOCKS matrix"
    return rows


def write_records(result: dict[str, Any]) -> None:
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    verdict = result.get("verdict", "UNKNOWN")
    if verdict == "D338_SAME_OBJECT_MAPPING_UNIT_CONTRACT_ACCEPTED_NEXT_ERROR_BOUND_AUTHORIZED":
        bottom = (
            "D338 accepts the object contract for the next diagnostic: the D286 "
            "initial state is mapped into Dynare declaration order with only "
            "bookkeeping lag states left outside the vector, and the residual "
            "columns match the generated Dynare surprise-shock block without "
            "extra scaling. This authorizes a same-object approximation-error "
            "bound run; it does not close the OBC gate."
        )
    elif verdict == "D338_SAME_OBJECT_MAPPING_UNIT_CONTRACT_BLOCKED":
        bottom = (
            "D338 blocks the same-object error-bound run because the current "
            "mapping/unit contract still has material unresolved entries or "
            "shock-unit ambiguity."
        )
    else:
        bottom = f"D338 ended with `{verdict}`; see result JSON."
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D338 Phase Result: Same-Object Initial-State And Shock-Unit Audit",
                "",
                f"Verdict: `{verdict}`",
                "",
                bottom,
                "",
                f"Initial-state classification: `{rel(STATE_CLASS_TSV)}`.",
                f"Initial-state summary: `{rel(STATE_SUMMARY_TSV)}`.",
                f"Shock-unit audit: `{rel(SHOCK_TSV)}`.",
                f"Shock moment comparison: `{rel(SHOCK_MOMENT_TSV)}`.",
                f"Source semantics: `{rel(SOURCE_TSV)}`.",
                f"Gate classification: `{rel(GATE_TSV)}`.",
                "",
                "Nonclaims: no final BGS replication, no exact full-path OBC validation, no promotion of periodic-solution paths, no structural QE/CBL effect-size validation, no posterior/convergence claim, and no published-paper error accusation.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout: D338\n\n" + bottom + "\n", encoding="utf-8")
    NODE_CARD.write_text("# D338 Node 001: Same-Object Mapping And Shock Units\n\n" f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n", encoding="utf-8")


def main() -> int:
    started = time.time()
    for path in [RUN / "mplconfig", RUN / "numba_cache", NODE_DIR]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D338",
        "objective": "same-object OBC initial-state and shock-unit audit",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "platform": platform.platform(),
        "nonclaims": [
            "no_final_bgs_replication",
            "no_exact_full_path_obc_validation",
            "no_periodic_solution_promotion",
            "no_structural_effect_size_validation",
            "no_posterior_convergence_claim",
            "no_paper_error_accusation",
        ],
    }
    try:
        required = [
            PLAN,
            D286_RUNNER,
            D286_NPZ,
            D330_MAPPING,
            D330_PYDSGE_STATES,
            D330_DYNARE_ENDO,
            D330_LAG_DRIVER,
            D330_LAG_VECTOR,
            D330_MOD,
            D333_LAG_DRIVER,
            D336_GATE,
            PYDSGE_ENGINE,
            PYDSGE_TOOLS,
            DYNARE_SOLVER,
        ]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result.update({"verdict": "D338_BLOCKED_MISSING_INPUTS", "missing_inputs": missing, "blocker": "missing required inputs"})
            return 1

        mod, init, resid = setup_pydsge()
        pyd_shocks = [str(x) for x in getattr(mod, "shocks", [])]
        dyn_endo, dyn_exo = parse_dynare_names_from_driver(D330_LAG_DRIVER)
        pyd_state_values = {str(name): float(init[0, idx]) for idx, name in enumerate(getattr(mod, "vv", []))}
        mapping_rows = read_tsv(D330_MAPPING)
        class_rows, summary_rows = classify_mapping(mapping_rows, pyd_state_values)

        pyd_values = np.asarray(list(pyd_state_values.values()), dtype=float)
        total_l2 = float(np.linalg.norm(pyd_values))
        fail_rows = [row for row in class_rows if row["d338_gate"] == "FAIL"]
        review_rows = [row for row in class_rows if row["d338_gate"] == "REVIEW"]
        unaccepted_rows = [row for row in class_rows if row["pydsge_name"] and row["d338_gate"] in {"FAIL", "REVIEW"}]
        unaccepted_values = np.asarray([as_float(row["init_value"]) for row in unaccepted_rows], dtype=float)
        unaccepted_l2 = float(np.linalg.norm(unaccepted_values)) if unaccepted_values.size else 0.0
        accepted_pyd_names = {row["pydsge_name"] for row in class_rows if row["pydsge_name"] and row["d338_gate"] in {"PASS"}}
        accepted_values = np.asarray([pyd_state_values[name] for name in accepted_pyd_names if name in pyd_state_values], dtype=float)
        accepted_l2 = float(np.linalg.norm(accepted_values)) if accepted_values.size else 0.0
        l2_coverage = accepted_l2 / total_l2 if total_l2 > 0 else 1.0
        max_unaccepted = float(np.max(np.abs(unaccepted_values))) if unaccepted_values.size else 0.0

        lag_vector = parse_init_vector(D330_LAG_VECTOR)
        injection = extract_injection_order(D330_LAG_DRIVER)
        vector_length_ok = len(lag_vector) == len(dyn_endo)
        mapped_vector_nonzero_count = int(np.sum(np.abs(lag_vector) > ABS_TOL))

        write_tsv(STATE_CLASS_TSV, class_rows, ["mapping_mode", "dynare_index_1based", "dynare_name", "pydsge_index_0based", "pydsge_name", "init_value", "abs_init_value", "d330_mapping_status", "d338_class", "d338_gate", "reason"])
        summary_rows.extend(
            [
                {"class": "TOTAL_PYDSGE_INITIAL_VECTOR", "row_count": len(pyd_state_values), "pydsge_state_count": len(pyd_state_values), "l2_norm": finite_float(total_l2), "max_abs": finite_float(np.max(np.abs(pyd_values))), "gate_counts": "baseline"},
                {"class": "ACCEPTED_MAPPED_INITIAL_VECTOR", "row_count": len(accepted_pyd_names), "pydsge_state_count": len(accepted_pyd_names), "l2_norm": finite_float(accepted_l2), "max_abs": finite_float(np.max(np.abs(accepted_values))) if accepted_values.size else 0.0, "gate_counts": f"coverage={l2_coverage:.12g}"},
                {"class": "UNACCEPTED_INITIAL_VECTOR", "row_count": len(unaccepted_rows), "pydsge_state_count": len(unaccepted_rows), "l2_norm": finite_float(unaccepted_l2), "max_abs": finite_float(max_unaccepted), "gate_counts": f"FAIL:{len(fail_rows)},REVIEW:{len(review_rows)}"},
            ]
        )
        write_tsv(STATE_SUMMARY_TSV, summary_rows, ["class", "row_count", "pydsge_state_count", "l2_norm", "max_abs", "gate_counts"])

        mod_shock_rows = parse_shock_block_from_mod(D330_MOD)
        moment_rows, mismatch_rows = shock_moments(pyd_shocks, resid, mod_shock_rows)
        write_tsv(SHOCK_MOMENT_TSV, moment_rows, ["shock", "resid_min", "resid_max", "resid_mean", "resid_std", "mod_min", "mod_max", "mod_mean", "mod_std", "max_abs_resid_minus_mod", "max_abs_diff_period", "nonzero_resid_count", "nonzero_mod_count"])
        shock_order_ok = pyd_shocks == dyn_exo == SHOCKS
        shock_values_ok = not mismatch_rows and all(as_float(row["max_abs_resid_minus_mod"]) <= 1e-10 for row in moment_rows)
        shock_rows = [
            {"check": "pydsge_shock_order", "status": "PASS" if pyd_shocks == SHOCKS else "FAIL", "evidence": ",".join(pyd_shocks)},
            {"check": "dynare_exo_order", "status": "PASS" if dyn_exo == SHOCKS else "FAIL", "evidence": ",".join(dyn_exo)},
            {"check": "shock_order_identity", "status": "PASS" if shock_order_ok else "FAIL", "evidence": f"pydsge={pyd_shocks}; dynare={dyn_exo}"},
            {"check": "shock_value_identity_in_generated_mod", "status": "PASS" if shock_values_ok else "FAIL", "evidence": f"mismatch_count={len(mismatch_rows)}; max_abs={max([as_float(row['max_abs_resid_minus_mod']) for row in moment_rows] or [0.0])}"},
            {"check": "shock_unit_scaling_boundary", "status": "PASS" if shock_values_ok else "FAIL", "evidence": "D330 generated mod copies pydsge residual numeric values directly into Dynare surprise shocks; no extra scaling detected in generated mod"},
        ]
        write_tsv(SHOCK_TSV, shock_rows, ["check", "status", "evidence"])

        source_semantics = source_rows()
        write_tsv(SOURCE_TSV, source_semantics, ["source_file", "line", "needle", "text", "semantics"])

        d336_gate = read_tsv(D336_GATE)
        d336_verdict_ok = any(row.get("check") == "h185_periodic_true_matches_pydsge_loose" and row.get("status") == "FAIL" for row in d336_gate)
        mapping_pass = not fail_rows and not review_rows and l2_coverage >= L2_COVERAGE_THRESHOLD
        injection_pass = bool(injection["injection_before_solver"]) and vector_length_ok
        shock_pass = shock_order_ok and shock_values_ok
        gate_rows = [
            {"check": "d336_full_path_still_blocked_entry_condition", "status": "PASS" if d336_verdict_ok else "FAIL", "evidence": rel(D336_GATE)},
            {"check": "lag_aware_mapping_no_fail_or_review_rows", "status": "PASS" if not fail_rows and not review_rows else "FAIL", "evidence": f"fail_rows={len(fail_rows)}; review_rows={len(review_rows)}"},
            {"check": "lag_aware_mapping_l2_coverage", "status": "PASS" if l2_coverage >= L2_COVERAGE_THRESHOLD else "FAIL", "evidence": f"coverage={l2_coverage:.12g}; threshold={L2_COVERAGE_THRESHOLD}; unaccepted_l2={unaccepted_l2}; max_unaccepted={max_unaccepted}"},
            {"check": "dynare_init_vector_length", "status": "PASS" if vector_length_ok else "FAIL", "evidence": f"vector_len={len(lag_vector)}; dynare_endo_count={len(dyn_endo)}; nonzero_count={mapped_vector_nonzero_count}"},
            {"check": "endo_init_injected_before_solver", "status": "PASS" if injection["injection_before_solver"] else "FAIL", "evidence": json.dumps(injection, sort_keys=True)},
            {"check": "shock_order_identity", "status": "PASS" if shock_order_ok else "FAIL", "evidence": f"pydsge={pyd_shocks}; dynare={dyn_exo}"},
            {"check": "shock_value_unit_identity", "status": "PASS" if shock_values_ok else "FAIL", "evidence": f"mismatch_count={len(mismatch_rows)}"},
            {"check": "same_object_error_bound_next_run_authorized", "status": "PASS" if mapping_pass and injection_pass and shock_pass else "FAIL", "evidence": "requires mapping, injection, and shock-unit gates to pass"},
        ]
        write_tsv(GATE_TSV, gate_rows, ["check", "status", "evidence"])

        if mapping_pass and injection_pass and shock_pass:
            verdict = "D338_SAME_OBJECT_MAPPING_UNIT_CONTRACT_ACCEPTED_NEXT_ERROR_BOUND_AUTHORIZED"
            blocker = ""
            next_action = "D339 same-object pydsge-Dynare approximation-error-bound run on h101/h102/full-path boundary, retaining D336 nonclaims"
        else:
            verdict = "D338_SAME_OBJECT_MAPPING_UNIT_CONTRACT_BLOCKED"
            blockers = []
            if not mapping_pass:
                blockers.append("initial-state mapping has unresolved fail/review rows or insufficient L2 coverage")
            if not injection_pass:
                blockers.append("Dynare endo_init vector injection is absent, late, or length-mismatched")
            if not shock_pass:
                blockers.append("shock order/value/unit identity is not established")
            blocker = "; ".join(blockers)
            next_action = "repair exact blocker rows before any same-object approximation-error run"

        result.update(
            {
                "verdict": verdict,
                "blocker": blocker,
                "next_action": next_action,
                "d336_gate_entry": rel(D336_GATE),
                "pydsge_state_count": len(pyd_state_values),
                "dynare_endo_count": len(dyn_endo),
                "total_init_l2": finite_float(total_l2),
                "accepted_init_l2": finite_float(accepted_l2),
                "unaccepted_init_l2": finite_float(unaccepted_l2),
                "l2_coverage": finite_float(l2_coverage),
                "fail_row_count": len(fail_rows),
                "review_row_count": len(review_rows),
                "max_unaccepted_abs_init": finite_float(max_unaccepted),
                "lag_vector_length": len(lag_vector),
                "dynare_endo_count_for_vector": len(dyn_endo),
                "mapped_vector_nonzero_count": mapped_vector_nonzero_count,
                "driver_injection": injection,
                "shock_order_ok": shock_order_ok,
                "shock_values_ok": shock_values_ok,
                "shock_mismatch_count": len(mismatch_rows),
                "state_class_tsv": rel(STATE_CLASS_TSV),
                "state_summary_tsv": rel(STATE_SUMMARY_TSV),
                "shock_tsv": rel(SHOCK_TSV),
                "shock_moment_tsv": rel(SHOCK_MOMENT_TSV),
                "source_tsv": rel(SOURCE_TSV),
                "gate_tsv": rel(GATE_TSV),
                "run_seconds": round(time.time() - started, 3),
            }
        )
        return 0
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D338_RUNTIME_EXCEPTION"
        result["blocker"] = f"{type(exc).__name__}:{exc}"
        result["run_seconds"] = round(time.time() - started, 3)
        raise
    finally:
        result.setdefault("run_seconds", round(time.time() - started, 3))
        MANIFEST_JSON.write_text(json.dumps({"phase": "D338", "git_commit": result.get("git_commit"), "plan": rel(PLAN), "python_executable": sys.executable, "python_prefix": sys.prefix, "platform": platform.platform()}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_records(result)


if __name__ == "__main__":
    raise SystemExit(main())
