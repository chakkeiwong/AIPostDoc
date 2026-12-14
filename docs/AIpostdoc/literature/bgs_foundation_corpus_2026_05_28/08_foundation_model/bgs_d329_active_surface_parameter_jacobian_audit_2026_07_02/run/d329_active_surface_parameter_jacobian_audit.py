#!/usr/bin/env python3
"""D329 active-surface parameter and bank-Jacobian audit."""

from __future__ import annotations

import csv
import importlib.util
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

PLAN = ROOT / "docs/plans/bgs_d329_active_surface_parameter_jacobian_audit_plan_2026_07_02.md"
D286 = BASE / "bgs_d286_active_lambda_fresh_extraction_obc_gate_2026_07_01"
D286_RUNNER = D286 / "run/d286_active_lambda_fresh_extraction_obc_gate.py"
D286_NPZ = D286 / "run/output/d286_active_lambda_mode_fresh_active_lambda_epsd.npz"
D319 = BASE / "bgs_d319_exactness_bound_nonzero_init_occbin_preflight_2026_07_02"
D319_EXACT_MAT = D319 / "run/generated_mods/d319_nonzero_exact_name/Output/d319_base_zero_init_source_results.mat"
D319_LAG_MAT = D319 / "run/generated_mods/d319_nonzero_lag_aware/Output/d319_base_zero_init_source_results.mat"
D327 = BASE / "bgs_d327_pre_solution_bank_block_incidence_2026_07_02"
D327_RESULT = D327 / "run/d327_pre_solution_bank_block_incidence_result.json"
D328 = BASE / "bgs_d328_solution_state_partition_semantics_2026_07_02"
D328_RESULT = D328 / "run/d328_solution_state_partition_semantics_result.json"

RESULT_JSON = RUN / "d329_active_surface_parameter_jacobian_audit_result.json"
MANIFEST_JSON = RUN / "d329_run_manifest.json"
PRIMITIVE_TSV = RUN / "d329_primitive_parameter_comparison.tsv"
DERIVED_TSV = RUN / "d329_derived_bank_constant_comparison.tsv"
JACOBIAN_TSV = RUN / "d329_bank_structural_coefficient_comparison.tsv"
CLASS_TSV = RUN / "d329_parameter_surface_classification.tsv"
PHASE_RESULT = PKG / "d329_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d329.md"
NODE_CARD = NODE_DIR / "d329_node_001_active_surface_parameter_jacobian.md"

PRIMITIVE_KEYS = [
    "theta",
    "lamb_cbl",
    "rho_lk",
    "LEV",
    "pac",
    "rho_g",
    "phi_y",
    "phi_pi",
    "phi_dy",
    "phi_sprd",
    "rho",
    "rho_p",
    "rho_w",
    "rootb1",
    "rootb2",
    "rootk1",
    "rootk2",
    "mean_spread",
    "mean_term_spread",
    "trend",
    "mean_Pi",
    "tpr_beta",
    "sig_lk",
]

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


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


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


def setup_pydsge() -> tuple[Any, dict[str, float], dict[str, float]]:
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)
    d286 = load_module(D286_RUNNER, "d329_d286")
    mod, _loaded, _names, _raw = d286.setup_active_lambda_nonlinear()
    z = np.load(D286_NPZ)
    pars = np.asarray(z["pars"], dtype=float)
    mod.set_par(pars[0], l_max=3, k_max=16)
    primitives = {str(name): float(value) for name, value in zip(mod.par_names, np.asarray(mod.par, dtype=float))}
    derived_names = [str(x) for x in mod.parafunc[0]]
    derived_vals = np.asarray(mod.parafunc[1](mod.par), dtype=float)
    derived = {name: float(value) for name, value in zip(derived_names, derived_vals)}
    return mod, primitives, derived


def load_dynare_params(path: Path) -> tuple[dict[str, float], dict[str, float]]:
    data = sio.loadmat(path, squeeze_me=True, struct_as_record=False)
    m = data["M_"]
    names = [str(x.item() if hasattr(x, "item") else x) for x in np.asarray(m.param_names).reshape(-1)]
    values = np.asarray(m.params, dtype=float).reshape(-1)
    both = {name: float(values[idx]) for idx, name in enumerate(names)}
    primitives = {key: both[key] for key in PRIMITIVE_KEYS if key in both}
    derived = {key: both[key] for key in DERIVED_KEYS if key in both}
    return primitives, derived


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
            diff = math.nan
            abs_diff = math.nan
            rel_diff = math.nan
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


def implied_bank_coeffs(params: dict[str, float], derived: dict[str, float]) -> dict[tuple[str, str, str], float]:
    d = {**params, **derived}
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
            diff = math.nan
            abs_diff = math.nan
            rel_diff = math.nan
            status = "MISSING"
        rows.append(
            {
                "branch": branch,
                "equation_label": key[0],
                "matrix": key[1],
                "column": key[2],
                "pydsge_coeff": finite_float(pv),
                "dynare_implied_coeff": finite_float(dv),
                "diff": finite_float(diff),
                "abs_diff": finite_float(abs_diff),
                "rel_diff_max1": finite_float(rel_diff),
                "status": status,
            }
        )
    return rows


def classify(primitive_rows: list[dict[str, Any]], derived_rows: list[dict[str, Any]], jacobian_rows: list[dict[str, Any]]) -> tuple[str, str, list[dict[str, Any]]]:
    primitive_material = [row for row in primitive_rows if row["status"] == "MATERIAL_DIFF"]
    derived_material = [row for row in derived_rows if row["status"] == "MATERIAL_DIFF"]
    jacobian_material = [row for row in jacobian_rows if row["status"] == "MATERIAL_DIFF"]
    rho_mismatches = [row for row in primitive_material if row["name"] == "rho_lk"]
    class_rows = [
        {"check": "primitive_parameters_same_surface", "status": "PASS" if not primitive_material else "FAIL", "evidence": f"material_diff_count={len(primitive_material)}"},
        {"check": "derived_bank_constants_same_surface", "status": "PASS" if not derived_material else "FAIL", "evidence": f"material_diff_count={len(derived_material)}"},
        {"check": "bank_structural_coefficients_same_surface", "status": "PASS" if not jacobian_material else "FAIL", "evidence": f"material_diff_count={len(jacobian_material)}"},
        {"check": "rho_lk_surface_agreement", "status": "PASS" if not rho_mismatches else "FAIL", "evidence": json.dumps(rho_mismatches[:2], default=json_default)},
    ]
    if primitive_material or derived_material or jacobian_material:
        verdict = "D329_CROSS_SURFACE_PARAMETER_JACOBIAN_BLOCKER"
        blocker = "pydsge active-lambda surface and D319 Dynare artifacts do not share the same primitive/derived bank parameter surface"
    else:
        verdict = "D329_PARAMETER_SURFACE_MATCHED_NEXT_SOLUTION_MATRIX"
        blocker = "primitive and derived bank parameters match; remaining mismatch belongs to solution-matrix construction"
    return verdict, blocker, class_rows


def write_records(result: dict[str, Any]) -> None:
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    verdict = result.get("verdict", "UNKNOWN")
    if verdict == "D329_CROSS_SURFACE_PARAMETER_JACOBIAN_BLOCKER":
        bottom = (
            "D329 finds that the pydsge active-lambda surface and the D319 Dynare artifacts are not on the same numerical parameter surface. "
            "The pydsge-Dynare coefficient mismatch cannot be interpreted as a solver disagreement until Dynare is regenerated on the same parameter vector."
        )
    elif verdict == "D329_PARAMETER_SURFACE_MATCHED_NEXT_SOLUTION_MATRIX":
        bottom = "D329 clears the parameter-surface hypothesis; the next node should compare solution matrices directly."
    else:
        bottom = f"D329 ended with `{verdict}`; see result JSON."
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D329 Phase Result: Active-Surface Parameter/Jacobian Audit",
                "",
                f"Verdict: `{verdict}`",
                "",
                bottom,
                "",
                f"Primitive parameters: `{rel(PRIMITIVE_TSV)}`.",
                f"Derived bank constants: `{rel(DERIVED_TSV)}`.",
                f"Bank structural coefficients: `{rel(JACOBIAN_TSV)}`.",
                f"Classification: `{rel(CLASS_TSV)}`.",
                "",
                "Nonclaims: no final BGS replication, no exact OBC validation, no paper-error claim, no source-code edit, no structural effect-size validation, and no posterior/convergence claim.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout: D329\n\n" + bottom + "\n", encoding="utf-8")
    NODE_CARD.write_text(
        "# D329 Node 001: Active Surface Parameter/Jacobian\n\n"
        f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in [RUN / "mplconfig", RUN / "numba_cache", NODE_DIR]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D329",
        "objective": "active-surface parameter and bank-Jacobian audit",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "platform": platform.platform(),
        "nonclaims": ["no_final_bgs_replication", "no_exact_obc_validation", "no_paper_error_claim", "no_source_code_edit", "no_structural_effect_size_validation", "no_posterior_convergence_claim"],
    }
    try:
        required = [PLAN, D286_RUNNER, D286_NPZ, D319_EXACT_MAT, D319_LAG_MAT, D327_RESULT, D328_RESULT]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result.update({"verdict": "D329_BLOCKED_MISSING_INPUTS", "missing_inputs": missing, "run_seconds": round(time.time() - started, 3)})
            return 1

        mod, pyd_primitive, pyd_derived = setup_pydsge()
        pyd_coeff = pydsge_bank_coeffs(mod)
        primitive_rows: list[dict[str, Any]] = []
        derived_rows: list[dict[str, Any]] = []
        jacobian_rows: list[dict[str, Any]] = []
        branches = {
            "dynare_nonzero_exact_name": D319_EXACT_MAT,
            "dynare_nonzero_lag_aware": D319_LAG_MAT,
        }
        for branch_label, path in branches.items():
            dyn_primitive, dyn_derived = load_dynare_params(path)
            primitive_rows.extend(compare_rows(branch_label, "primitive", PRIMITIVE_KEYS, pyd_primitive, dyn_primitive))
            derived_rows.extend(compare_rows(branch_label, "derived", DERIVED_KEYS, pyd_derived, dyn_derived))
            dyn_coeff = implied_bank_coeffs(dyn_primitive, dyn_derived)
            jacobian_rows.extend(coeff_rows(pyd_coeff, dyn_coeff, branch_label))
        verdict, blocker, class_rows = classify(primitive_rows, derived_rows, jacobian_rows)
        write_tsv(PRIMITIVE_TSV, primitive_rows, ["branch", "kind", "name", "pydsge_value", "dynare_value", "diff", "abs_diff", "rel_diff_max1", "status"])
        write_tsv(DERIVED_TSV, derived_rows, ["branch", "kind", "name", "pydsge_value", "dynare_value", "diff", "abs_diff", "rel_diff_max1", "status"])
        write_tsv(JACOBIAN_TSV, jacobian_rows, ["branch", "equation_label", "matrix", "column", "pydsge_coeff", "dynare_implied_coeff", "diff", "abs_diff", "rel_diff_max1", "status"])
        write_tsv(CLASS_TSV, class_rows, ["check", "status", "evidence"])
        result.update(
            {
                "verdict": verdict,
                "blocker": blocker,
                "next_action": "regenerate Dynare artifacts from the D286 active-lambda parameter vector before further pydsge-Dynare coefficient comparisons" if verdict == "D329_CROSS_SURFACE_PARAMETER_JACOBIAN_BLOCKER" else "compare pydsge and Dynare solution matrices directly",
                "primitive_material_diff_count": sum(1 for row in primitive_rows if row["status"] == "MATERIAL_DIFF"),
                "derived_material_diff_count": sum(1 for row in derived_rows if row["status"] == "MATERIAL_DIFF"),
                "jacobian_material_diff_count": sum(1 for row in jacobian_rows if row["status"] == "MATERIAL_DIFF"),
                "primitive_tsv": rel(PRIMITIVE_TSV),
                "derived_tsv": rel(DERIVED_TSV),
                "jacobian_tsv": rel(JACOBIAN_TSV),
                "classification_tsv": rel(CLASS_TSV),
                "run_seconds": round(time.time() - started, 3),
            }
        )
        return 0
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D329_RUNTIME_EXCEPTION"
        result["blocker"] = f"{type(exc).__name__}:{exc}"
        result["run_seconds"] = round(time.time() - started, 3)
        raise
    finally:
        result.setdefault("run_seconds", round(time.time() - started, 3))
        MANIFEST_JSON.write_text(json.dumps({"phase": "D329", "git_commit": result.get("git_commit"), "plan": rel(PLAN), "python_executable": sys.executable, "python_prefix": sys.prefix, "platform": platform.platform()}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_records(result)


if __name__ == "__main__":
    raise SystemExit(main())
