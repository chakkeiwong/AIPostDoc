#!/usr/bin/env python3
"""D325 transition-matrix row alignment diagnostic."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import os
import platform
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
NODE_DIR = PKG / "node_cards"
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

PLAN = ROOT / "docs/plans/bgs_d325_transition_matrix_row_alignment_plan_2026_07_02.md"
D286 = BASE / "bgs_d286_active_lambda_fresh_extraction_obc_gate_2026_07_01"
D286_RUNNER = D286 / "run/d286_active_lambda_fresh_extraction_obc_gate.py"
D286_NPZ = D286 / "run/output/d286_active_lambda_mode_fresh_active_lambda_epsd.npz"
D319 = BASE / "bgs_d319_exactness_bound_nonzero_init_occbin_preflight_2026_07_02"
D319_EXACT_MAT = D319 / "run/generated_mods/d319_nonzero_exact_name/Output/d319_base_zero_init_source_results.mat"
D319_LAG_MAT = D319 / "run/generated_mods/d319_nonzero_lag_aware/Output/d319_base_zero_init_source_results.mat"
D324 = BASE / "bgs_d324_first_step_transition_contract_audit_2026_07_02"
D324_RESULT = D324 / "run/d324_first_step_transition_contract_audit_result.json"

RESULT_JSON = RUN / "d325_transition_matrix_row_alignment_result.json"
MANIFEST_JSON = RUN / "d325_run_manifest.json"
ROW_TSV = RUN / "d325_row_coefficient_alignment.tsv"
TOP_COEF_TSV = RUN / "d325_top_coefficient_differences.tsv"
VALUE_TSV = RUN / "d325_first_step_value_decomposition.tsv"
COLUMN_TSV = RUN / "d325_column_coverage.tsv"
PHASE_RESULT = PKG / "d325_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d325.md"
NODE_CARD = NODE_DIR / "d325_node_001_transition_matrix_row_alignment.md"

TARGET_ROWS = [
    "mu",
    "nu_b",
    "nu_k",
    "q",
    "rk",
    "i",
    "di",
    "wh",
    "w",
    "c",
    "c_r",
    "y",
    "rn",
    "r",
    "Pi",
]
OBS_ROWS = ["GDP", "Cons", "Inv", "Wage", "FFR", "Infl", "GZSpread", "CBL"]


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


def load_module(path: Path, name: str):
    import importlib.util

    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def setup_model() -> tuple[Any, np.ndarray, np.ndarray, np.ndarray]:
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)
    d286 = load_module(D286_RUNNER, "d325_d286")
    mod, _loaded, _names, _raw = d286.setup_active_lambda_nonlinear()
    z = np.load(D286_NPZ)
    pars = np.asarray(z["pars"], dtype=float)
    init = np.asarray(z["init"], dtype=float)
    resid = np.asarray(z["resid"], dtype=float)
    mod.set_par(pars[0], l_max=3, k_max=16)
    return mod, init, resid, pars


def mat_names(value: Any) -> list[str]:
    arr = np.asarray(value)
    if arr.ndim == 0:
        return [str(arr.item())]
    return [str(x.item() if hasattr(x, "item") else x) for x in arr.reshape(-1)]


def load_branch(path: Path) -> dict[str, Any]:
    data = sio.loadmat(path, squeeze_me=True, struct_as_record=False)
    m = data["M_"]
    oo = data["oo_"]
    opts = data["options_"]
    return {
        "path": path,
        "names": mat_names(m.endo_names),
        "exo_names": mat_names(m.exo_names),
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
    # pydsge t_func passes qmat without shock-memory output rows.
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
    diffs = []
    pyd_norm_terms = []
    dyn_norm_terms = []
    for col in all_cols:
        p = float(pyd_coeffs.get(col, 0.0))
        d = float(dyn_coeffs.get(col, 0.0))
        diff = p - d
        diffs.append(diff)
        pyd_norm_terms.append(p)
        dyn_norm_terms.append(d)
        rows.append(
            {
                "branch": branch,
                "target_row": target,
                "column": col,
                "pydsge_coeff": finite_float(p),
                "dynare_coeff": finite_float(d),
                "diff": finite_float(diff),
                "abs_diff": finite_float(abs(diff)),
                "column_class": "common" if col in common_cols else ("pydsge_only" if col in pyd_coeffs else "dynare_only"),
            }
        )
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
        "pydsge_row_l2": finite_float(np.linalg.norm(np.asarray(pyd_norm_terms, dtype=float))) if pyd_norm_terms else "",
        "dynare_row_l2": finite_float(np.linalg.norm(np.asarray(dyn_norm_terms, dtype=float))) if dyn_norm_terms else "",
        "top_diff_column": rows[0]["column"] if rows else "",
        "top_diff_abs": rows[0]["abs_diff"] if rows else "",
        "top_diff_class": rows[0]["column_class"] if rows else "",
    }
    return summary, rows


def column_coverage(branch: str, pyd_cols: list[str], dyn_state_cols: list[str], dyn_shock_cols: list[str]) -> list[dict[str, Any]]:
    dyn_cols = dyn_state_cols + dyn_shock_cols
    rows = []
    for col in sorted(set(pyd_cols) | set(dyn_cols)):
        rows.append(
            {
                "branch": branch,
                "column": col,
                "in_pydsge_input": col in pyd_cols,
                "in_dynare_state": col in dyn_state_cols,
                "in_dynare_shock": col in dyn_shock_cols,
                "coverage_class": "common" if col in pyd_cols and col in dyn_cols else ("pydsge_only" if col in pyd_cols else "dynare_only"),
            }
        )
    return rows


def write_records(result: dict[str, Any]) -> None:
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    verdict = result.get("verdict", "UNKNOWN")
    if verdict == "D325_TRANSITION_ROWS_MATERIAL_EQUATION_DIFFERENCE":
        bottom = (
            "D325 finds material row-level coefficient differences between pydsge and Dynare for the first-step "
            "transition rows. The D324 blocker is therefore not a simple state/shock scaling issue; the next node "
            "must inspect the generated equations or linearization rows for the dominant variables."
        )
    else:
        bottom = f"D325 ended with `{verdict}`; see result JSON for exact classification."
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D325 Phase Result: Transition-Matrix Row Alignment",
                "",
                f"Verdict: `{verdict}`",
                "",
                bottom,
                "",
                f"Row alignment: `{rel(ROW_TSV)}`.",
                f"Top coefficient differences: `{rel(TOP_COEF_TSV)}`.",
                f"Value decomposition: `{rel(VALUE_TSV)}`.",
                f"Column coverage: `{rel(COLUMN_TSV)}`.",
                "",
                "Nonclaims: no final BGS replication, no exact OBC validation, no paper-error claim, no posterior/convergence claim, and no structural effect-size validation.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout: D325\n\n" + bottom + "\n", encoding="utf-8")
    NODE_CARD.write_text(
        "# D325 Node 001: Transition-Matrix Row Alignment\n\n"
        f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in [RUN / "mplconfig", RUN / "numba_cache", NODE_DIR]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D325",
        "objective": "transition-matrix row alignment",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "platform": platform.platform(),
        "nonclaims": ["no_final_bgs_replication", "no_exact_obc_validation", "no_paper_error_claim", "no_posterior_convergence_claim", "no_structural_effect_size_validation"],
    }
    try:
        required = [PLAN, D286_RUNNER, D286_NPZ, D319_EXACT_MAT, D319_LAG_MAT, D324_RESULT]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result["verdict"] = "D325_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            return 1

        mod, init, resid, _pars = setup_model()
        init0 = np.asarray(init[0], dtype=float)
        shock0 = np.asarray(resid[0, 0], dtype=float)
        pyd_maps, pyd_row_names, pyd_col_names = pydsge_coefficient_maps(mod)
        pyd_values = pydsge_value_maps(mod, init0, shock0)

        row_rows: list[dict[str, Any]] = []
        top_rows: list[dict[str, Any]] = []
        value_rows: list[dict[str, Any]] = []
        col_rows: list[dict[str, Any]] = []
        branches = {
            "dynare_nonzero_exact_name": load_branch(D319_EXACT_MAT),
            "dynare_nonzero_lag_aware": load_branch(D319_LAG_MAT),
        }
        for branch_label, branch in branches.items():
            dyn_maps = dynare_coefficient_maps(branch)
            dyn_values = dynare_value_map(branch)
            dyn_state_names = [branch["names"][idx] for idx in branch["state_var"]]
            col_rows.extend(column_coverage(branch_label, pyd_col_names, dyn_state_names, branch["exo_names"]))
            targets = [target for target in [*TARGET_ROWS, *OBS_ROWS] if target in pyd_maps or target in dyn_maps]
            for target in targets:
                summary, rows = compare_coeffs(branch_label, target, pyd_maps.get(target, {}), dyn_maps.get(target, {}))
                row_rows.append(summary)
                for row in rows[:15]:
                    top_rows.append(row)
                pv = pyd_values.get(target, {}).get("value", math.nan)
                dv = dyn_values.get(target, {}).get("level", math.nan)
                dd = dyn_values.get(target, {}).get("deviation", math.nan)
                value_rows.append(
                    {
                        "branch": branch_label,
                        "target_row": target,
                        "pydsge_first_step_value": finite_float(pv),
                        "dynare_first_step_level_value": finite_float(dv),
                        "dynare_first_step_deviation_value": finite_float(dd),
                        "pydsge_minus_dynare_level": finite_float(pv - dv) if math.isfinite(pv) and math.isfinite(dv) else "",
                        "pydsge_minus_dynare_deviation": finite_float(pv - dd) if math.isfinite(pv) and math.isfinite(dd) else "",
                    }
                )

        write_tsv(
            ROW_TSV,
            row_rows,
            [
                "branch",
                "target_row",
                "pydsge_row_present",
                "dynare_row_present",
                "common_column_count",
                "union_column_count",
                "pydsge_only_nonzero_count",
                "dynare_only_nonzero_count",
                "max_abs_coeff_diff_union",
                "rms_coeff_diff_union",
                "max_abs_coeff_diff_common",
                "rms_coeff_diff_common",
                "pydsge_row_l2",
                "dynare_row_l2",
                "top_diff_column",
                "top_diff_abs",
                "top_diff_class",
            ],
        )
        write_tsv(TOP_COEF_TSV, top_rows, ["branch", "target_row", "column", "pydsge_coeff", "dynare_coeff", "diff", "abs_diff", "column_class"])
        write_tsv(VALUE_TSV, value_rows, ["branch", "target_row", "pydsge_first_step_value", "dynare_first_step_level_value", "dynare_first_step_deviation_value", "pydsge_minus_dynare_level", "pydsge_minus_dynare_deviation"])
        write_tsv(COLUMN_TSV, col_rows, ["branch", "column", "in_pydsge_input", "in_dynare_state", "in_dynare_shock", "coverage_class"])

        material_rows = [
            row
            for row in row_rows
            if numeric(row["max_abs_coeff_diff_common"], 0.0) > 1e-2 or numeric(row["max_abs_coeff_diff_union"], 0.0) > 1e-2
        ]
        missing_column_rows = [
            row
            for row in row_rows
            if int(row["pydsge_only_nonzero_count"]) > 0 or int(row["dynare_only_nonzero_count"]) > 0
        ]
        top_material = sorted(row_rows, key=lambda row: numeric(row["max_abs_coeff_diff_union"], -1.0), reverse=True)[:10]

        if material_rows:
            verdict = "D325_TRANSITION_ROWS_MATERIAL_EQUATION_DIFFERENCE"
            blocker = "pydsge and Dynare first-step decision-rule coefficient rows differ materially on common named rows/columns"
            next_action = "inspect source/generated equations for the dominant row/column differences, starting with nu_k, nu_b, mu and the rho/root/lambda financial block"
        elif missing_column_rows:
            verdict = "D325_TRANSITION_ROWS_COLUMN_MAPPING_BLOCKED"
            blocker = "row coefficients match on common columns but nonzero missing columns prevent identity claim"
            next_action = "repair state-tail/generated-lag column mapping and rerun D325"
        else:
            verdict = "D325_TRANSITION_ROWS_COEFFICIENT_ALIGNMENT_REOPENED"
            blocker = ""
            next_action = "return to D324/D323 value-level reconstruction with coefficient rows accepted"
        result.update(
            {
                "verdict": verdict,
                "blocker": blocker,
                "next_action": next_action,
                "material_row_count": len(material_rows),
                "missing_column_row_count": len(missing_column_rows),
                "top_material_rows": top_material,
                "pydsge_row_count": len(pyd_row_names),
                "pydsge_column_count": len(pyd_col_names),
                "row_tsv": rel(ROW_TSV),
                "top_coef_tsv": rel(TOP_COEF_TSV),
                "value_tsv": rel(VALUE_TSV),
                "column_tsv": rel(COLUMN_TSV),
                "run_seconds": round(time.time() - started, 3),
            }
        )
        return 0
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D325_RUNTIME_EXCEPTION"
        result["blocker"] = f"{type(exc).__name__}:{exc}"
        result["run_seconds"] = round(time.time() - started, 3)
        raise
    finally:
        result.setdefault("run_seconds", round(time.time() - started, 3))
        MANIFEST_JSON.write_text(json.dumps({"phase": "D325", "git_commit": result.get("git_commit"), "plan": rel(PLAN), "python_executable": sys.executable, "python_prefix": sys.prefix, "platform": platform.platform()}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_records(result)


if __name__ == "__main__":
    raise SystemExit(main())

