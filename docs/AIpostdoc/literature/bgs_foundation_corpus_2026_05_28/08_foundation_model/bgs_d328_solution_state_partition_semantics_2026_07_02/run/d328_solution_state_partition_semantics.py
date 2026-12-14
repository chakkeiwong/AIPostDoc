#!/usr/bin/env python3
"""D328 solution state-partition semantics diagnostic."""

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
import scipy.linalg as sl
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
NODE_DIR = PKG / "node_cards"
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

PLAN = ROOT / "docs/plans/bgs_d328_solution_state_partition_semantics_plan_2026_07_02.md"
D286 = BASE / "bgs_d286_active_lambda_fresh_extraction_obc_gate_2026_07_01"
D286_RUNNER = D286 / "run/d286_active_lambda_fresh_extraction_obc_gate.py"
D286_NPZ = D286 / "run/output/d286_active_lambda_mode_fresh_active_lambda_epsd.npz"
D319 = BASE / "bgs_d319_exactness_bound_nonzero_init_occbin_preflight_2026_07_02"
D319_EXACT_MAT = D319 / "run/generated_mods/d319_nonzero_exact_name/Output/d319_base_zero_init_source_results.mat"
D319_LAG_MAT = D319 / "run/generated_mods/d319_nonzero_lag_aware/Output/d319_base_zero_init_source_results.mat"
D325 = BASE / "bgs_d325_transition_matrix_row_alignment_2026_07_02"
D325_TOP = D325 / "run/d325_top_coefficient_differences.tsv"
D327 = BASE / "bgs_d327_pre_solution_bank_block_incidence_2026_07_02"
D327_RESULT = D327 / "run/d327_pre_solution_bank_block_incidence_result.json"

RESULT_JSON = RUN / "d328_solution_state_partition_semantics_result.json"
MANIFEST_JSON = RUN / "d328_run_manifest.json"
PARTITION_TSV = RUN / "d328_pydsge_partition_reconstruction.tsv"
DYN_STATE_TSV = RUN / "d328_dynare_state_vector.tsv"
COVERAGE_TSV = RUN / "d328_transition_input_coverage.tsv"
DRIVER_TSV = RUN / "d328_d325_top_driver_state_coverage.tsv"
OBJECT_TSV = RUN / "d328_solution_object_summary.tsv"
CLASS_TSV = RUN / "d328_solution_state_partition_classification.tsv"
PHASE_RESULT = PKG / "d328_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d328.md"
NODE_CARD = NODE_DIR / "d328_node_001_solution_state_partition.md"

FINANCIAL_DRIVER_COLUMNS = {"lamb_k", "e_lk", "eps_p", "e_p_VAR", "eps_qe_k_GDP", "AUX_ENDO_LAG_54_1", "Pi_lag", "e_qe_k", "eps_qe_b_GDP", "AUX_EXO_LAG_91_0"}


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


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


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


def setup_model() -> Any:
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)
    d286 = load_module(D286_RUNNER, "d328_d286")
    mod, _loaded, _names, _raw = d286.setup_active_lambda_nonlinear()
    z = np.load(D286_NPZ)
    pars = np.asarray(z["pars"], dtype=float)
    mod.set_par(pars[0], l_max=3, k_max=16)
    return mod


def mat_names(value: Any) -> list[str]:
    arr = np.asarray(value)
    if arr.ndim == 0:
        return [str(arr.item())]
    return [str(x.item() if hasattr(x, "item") else x) for x in arr.reshape(-1)]


def load_dynare_branch(path: Path) -> dict[str, Any]:
    data = sio.loadmat(path, squeeze_me=True, struct_as_record=False)
    m = data["M_"]
    oo = data["oo_"]
    state_var = np.asarray(oo.dr.state_var, dtype=int).reshape(-1) - 1
    order_var = np.asarray(oo.dr.order_var, dtype=int).reshape(-1) - 1
    names = mat_names(m.endo_names)
    return {
        "path": path,
        "names": names,
        "exo_names": mat_names(m.exo_names),
        "state_var": state_var,
        "state_names": [names[int(idx)] for idx in state_var],
        "order_var": order_var,
        "order_names": [names[int(idx)] for idx in order_var],
        "ghx_shape": np.asarray(oo.dr.ghx).shape,
        "ghu_shape": np.asarray(oo.dr.ghu).shape,
    }


def fast0(arr: np.ndarray, axis: int | None = None) -> np.ndarray:
    a = np.asarray(arr, dtype=float)
    return np.all(np.abs(a) <= 1e-12, axis=axis)


def reconstruct_pydsge_partition(mod: Any) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    ppar = mod.ppar
    vv0 = np.asarray([str(v) for v in mod.variables], dtype=object)
    AA0 = np.asarray(mod.AA(ppar), dtype=float)
    BB0 = np.asarray(mod.BB(ppar), dtype=float)
    CC0 = np.asarray(mod.CC(ppar), dtype=float)
    DD0 = -np.asarray(mod.PSI(ppar), dtype=float)
    fbc = np.asarray(mod.bb(ppar), dtype=float).flatten()
    fd0 = -np.asarray(mod.bb_PSI(ppar), dtype=float).flatten()
    fb0 = -fbc[: len(vv0)]
    fc0 = -fbc[len(vv0) :]
    c_arg = list(vv0).index(str(mod.const_var))
    fc0 = -fc0 / fb0[c_arg]
    fb0 = -fb0 / fb0[c_arg]

    inall = ~fast0(AA0, 0) & ~fast0(CC0, 0)
    generated_lag_names = [f"{name}_lag" for name in vv0[inall]]
    if np.any(inall):
        vv1 = np.hstack((vv0, generated_lag_names))
        AA1 = np.pad(AA0, ((0, int(sum(inall))), (0, int(sum(inall)))))
        BB1 = np.pad(BB0, ((0, int(sum(inall))), (0, int(sum(inall)))))
        CC1 = np.pad(CC0, ((0, int(sum(inall))), (0, int(sum(inall)))))
        DD1 = np.pad(DD0, ((0, int(sum(inall))), (0, 0)))
        fb1 = np.pad(fb0, (0, int(sum(inall))))
        fc1 = np.pad(fc0, (0, int(sum(inall))))
        BB1[-int(sum(inall)) :, -int(sum(inall)) :] = np.eye(int(sum(inall)))
        BB1[-int(sum(inall)) :, : -int(sum(inall))][:, inall] = -np.eye(int(sum(inall)))
        CC1[:, -int(sum(inall)) :] = CC1[:, : -int(sum(inall))][:, inall]
        CC1[:, : -int(sum(inall))][:, inall] = 0
    else:
        vv1, AA1, BB1, CC1, DD1, fb1, fc1 = vv0, AA0, BB0, CC0, DD0, fb0, fc0

    dimeps = len(mod.shocks)
    AA_aug = np.pad(AA1, ((0, dimeps), (0, dimeps)))
    BB_aug = sl.block_diag(BB1, np.eye(dimeps))
    CC_aug = np.block([[CC1, DD1], [np.zeros((dimeps, AA_aug.shape[1]))]])
    fb_aug = np.pad(fb1, (0, dimeps))
    fc_aug = -np.hstack((fc1, fd0))
    names_aug = list(vv1) + [str(s) for s in mod.shocks]
    inq = ~fast0(CC_aug, 0) | ~fast0(fc_aug)
    inp = (~fast0(AA_aug, 0) | ~fast0(BB_aug, 0)) & ~inq

    live_cvv = [str(x) for x in mod.cvv]
    live_svv = [str(x) for x in mod.svv]
    rows: list[dict[str, Any]] = []
    for idx, name in enumerate(names_aug):
        is_shock = idx >= len(vv1)
        reconstructed_class = "shock_augmented" if is_shock else ("svv_state" if bool(inq[idx]) else ("cvv_control" if bool(inp[idx]) else "dropped_or_static"))
        live_class = "shock_augmented" if is_shock else ("svv_state" if name in live_svv else ("cvv_control" if name in live_cvv else "dropped_or_static"))
        rows.append(
            {
                "index_augmented": idx,
                "name": name,
                "is_generated_lag": name in generated_lag_names,
                "is_shock_augmented": is_shock,
                "reconstructed_inq": bool(inq[idx]),
                "reconstructed_inp": bool(inp[idx]),
                "reconstructed_class": reconstructed_class,
                "live_class": live_class,
                "matches_live_partition": reconstructed_class == live_class,
            }
        )
    meta = {
        "generated_lag_names": generated_lag_names,
        "reconstructed_svv": [row["name"] for row in rows if row["reconstructed_class"] == "svv_state"],
        "reconstructed_cvv": [row["name"] for row in rows if row["reconstructed_class"] == "cvv_control"],
        "live_svv": live_svv,
        "live_cvv": live_cvv,
        "mismatch_count": sum(1 for row in rows if not row["matches_live_partition"]),
        "fc_aug_nonzero_count": int(np.sum(~fast0(fc_aug))),
        "fb_aug_nonzero_count": int(np.sum(~fast0(fb_aug))),
    }
    return rows, meta


def dynare_state_rows(branch_label: str, branch: dict[str, Any]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for pos, name in enumerate(branch["state_names"]):
        rows.append(
            {
                "branch": branch_label,
                "state_position_0based": pos,
                "dynare_endo_index_0based": int(branch["state_var"][pos]),
                "name": name,
                "state_class": "dynare_state_var",
            }
        )
    for pos, name in enumerate(branch["exo_names"]):
        rows.append(
            {
                "branch": branch_label,
                "state_position_0based": pos,
                "dynare_endo_index_0based": "",
                "name": name,
                "state_class": "dynare_exogenous_shock",
            }
        )
    return rows


def equivalence_class(name: str) -> str:
    mapping = {
        "w_lag": "w",
        "c_r_lag": "c_r",
        "i_lag": "i",
        "Pi_lag": "Pi",
        "i_f_lag": "i_f",
        "cf_r_lag": "cf_r",
        "eps_qe_b_GDP_LAG1": "AUX_ENDO_LAG_52_1",
        "eps_qe_k_GDP_LAG1": "AUX_ENDO_LAG_54_1",
        "e_p_VAR": "AUX_EXO_LAG_91_0",
        "e_w_VAR": "AUX_EXO_LAG_92_0",
    }
    return mapping.get(name, name)


def coverage_rows(pyd_inputs: list[str], shock_names: list[str], branches: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    pyd_all = list(pyd_inputs) + list(shock_names)
    pyd_eq = {equivalence_class(name) for name in pyd_all}
    rows: list[dict[str, Any]] = []
    for branch_label, branch in branches.items():
        dyn_all = list(branch["state_names"]) + list(branch["exo_names"])
        dyn_eq = {equivalence_class(name) for name in dyn_all}
        for name in sorted(set(pyd_all) | set(dyn_all) | {equivalence_class(x) for x in pyd_all + dyn_all}):
            eq = equivalence_class(name)
            in_pyd_raw = name in pyd_all
            in_dyn_raw = name in dyn_all
            in_pyd_equiv = eq in pyd_eq
            in_dyn_equiv = eq in dyn_eq
            if in_pyd_equiv and in_dyn_equiv:
                cls = "equivalent_or_common"
            elif in_pyd_equiv:
                cls = "pydsge_only"
            else:
                cls = "dynare_only"
            rows.append(
                {
                    "branch": branch_label,
                    "name": name,
                    "equivalence_class": eq,
                    "in_pydsge_raw_input": in_pyd_raw,
                    "in_dynare_raw_input": in_dyn_raw,
                    "in_pydsge_equivalence_class": in_pyd_equiv,
                    "in_dynare_equivalence_class": in_dyn_equiv,
                    "coverage_class": cls,
                }
            )
    return rows


def driver_rows(top_rows: list[dict[str, str]], coverage: list[dict[str, Any]]) -> list[dict[str, Any]]:
    cov_by_branch_name = {(row["branch"], row["name"]): row for row in coverage}
    cov_by_branch_eq = {(row["branch"], row["equivalence_class"]): row for row in coverage}
    rows: list[dict[str, Any]] = []
    for row in top_rows:
        target = row.get("target_row", "")
        column = row.get("column", "")
        if target not in {"mu", "nu_b", "nu_k", "q", "rk"}:
            continue
        if column not in FINANCIAL_DRIVER_COLUMNS and row.get("column_class") == "common":
            continue
        branch = row.get("branch", "")
        cov = cov_by_branch_name.get((branch, column)) or cov_by_branch_eq.get((branch, equivalence_class(column))) or {}
        rows.append(
            {
                "branch": branch,
                "target_row": target,
                "column": column,
                "equivalence_class": equivalence_class(column),
                "pydsge_coeff": row.get("pydsge_coeff", ""),
                "dynare_coeff": row.get("dynare_coeff", ""),
                "diff": row.get("diff", ""),
                "abs_diff": row.get("abs_diff", ""),
                "column_class": row.get("column_class", ""),
                "coverage_class": cov.get("coverage_class", "not_in_coverage"),
                "in_pydsge_equivalence_class": cov.get("in_pydsge_equivalence_class", ""),
                "in_dynare_equivalence_class": cov.get("in_dynare_equivalence_class", ""),
            }
        )
    return rows


def object_rows(mod: Any, branches: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    pmat, qmat, pterm, qterm, bmat, bterm = mod.precalc_mat
    rows = [
        {"object": "pydsge_sys_omg", "shape": str(np.asarray(mod.sys[0]).shape), "detail": ""},
        {"object": "pydsge_sys_lam", "shape": str(np.asarray(mod.sys[1]).shape), "detail": ""},
        {"object": "pydsge_sys_x_bar", "shape": str(np.asarray(mod.sys[2]).shape), "detail": finite_float(mod.sys[2])},
        {"object": "pydsge_hx_zp", "shape": str(np.asarray(mod.hx[0]).shape), "detail": ""},
        {"object": "pydsge_hx_zq", "shape": str(np.asarray(mod.hx[1]).shape), "detail": ""},
        {"object": "pydsge_hx_zc", "shape": str(np.asarray(mod.hx[2]).shape), "detail": ""},
        {"object": "pydsge_precalc_pmat", "shape": str(np.asarray(pmat).shape), "detail": ""},
        {"object": "pydsge_precalc_qmat", "shape": str(np.asarray(qmat).shape), "detail": ""},
        {"object": "pydsge_precalc_pterm", "shape": str(np.asarray(pterm).shape), "detail": ""},
        {"object": "pydsge_precalc_qterm", "shape": str(np.asarray(qterm).shape), "detail": ""},
        {"object": "pydsge_precalc_bmat", "shape": str(np.asarray(bmat).shape), "detail": ""},
        {"object": "pydsge_precalc_bterm", "shape": str(np.asarray(bterm).shape), "detail": ""},
    ]
    for label, branch in branches.items():
        rows.append({"object": f"{label}_ghx", "shape": str(branch["ghx_shape"]), "detail": ""})
        rows.append({"object": f"{label}_ghu", "shape": str(branch["ghu_shape"]), "detail": ""})
        rows.append({"object": f"{label}_state_count", "shape": str((len(branch["state_names"]),)), "detail": ",".join(branch["state_names"])})
    return rows


def classify(partition_meta: dict[str, Any], coverage: list[dict[str, Any]], drivers: list[dict[str, Any]]) -> tuple[str, str, list[dict[str, Any]]]:
    rows: list[dict[str, Any]] = []
    rows.append(
        {
            "check": "pydsge_partition_reconstruction_matches_live",
            "status": "PASS" if int(partition_meta["mismatch_count"]) == 0 else "FAIL",
            "evidence": f"mismatch_count={partition_meta['mismatch_count']}",
        }
    )
    material_driver_mismatches = [
        row for row in drivers
        if row.get("coverage_class") not in {"equivalent_or_common"} and float(row.get("abs_diff") or 0.0) > 1.0
    ]
    rows.append(
        {
            "check": "d325_top_driver_columns_covered_by_equivalence",
            "status": "PASS" if not material_driver_mismatches else "FAIL",
            "evidence": f"material_uncovered_driver_count={len(material_driver_mismatches)}",
        }
    )
    raw_only = [
        row for row in coverage
        if row["coverage_class"] != "equivalent_or_common" and row["name"] in FINANCIAL_DRIVER_COLUMNS
    ]
    rows.append(
        {
            "check": "financial_driver_raw_nonoverlap_recorded",
            "status": "PASS",
            "evidence": f"raw_nonoverlap_rows={len(raw_only)}",
        }
    )
    failed = [row for row in rows if row["status"] == "FAIL"]
    if any(row["check"] == "pydsge_partition_reconstruction_matches_live" for row in failed):
        verdict = "D328_PYDSGE_PARTITION_RECONSTRUCTION_BLOCKER"
        blocker = "reconstructed pydsge gen_sys partition does not match live cvv/svv"
    elif material_driver_mismatches:
        verdict = "D328_SOLUTION_STATE_PARTITION_MATERIAL_BLOCKER"
        blocker = "D325 top driver columns include material state/input non-equivalence between pydsge and Dynare"
    else:
        verdict = "D328_STATE_PARTITION_NOT_SUFFICIENT_NEXT_SOLUTION_MATRIX_COMPARISON"
        blocker = "state/input partitions are equivalent after generated-state mapping; coefficient mismatch must be sought in solution matrices"
    return verdict, blocker, rows


def write_records(result: dict[str, Any]) -> None:
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    verdict = result.get("verdict", "UNKNOWN")
    if verdict == "D328_STATE_PARTITION_NOT_SUFFICIENT_NEXT_SOLUTION_MATRIX_COMPARISON":
        bottom = (
            "D328 finds that pydsge's live state partition is internally reproducible and D325's main driver columns are covered after generated-state equivalence mapping. "
            "The remaining mismatch should be pursued by comparing the actual pydsge `PU/MU/omg/lam/precalc_mat` solution matrices with Dynare `ghx/ghu` construction."
        )
    elif verdict == "D328_SOLUTION_STATE_PARTITION_MATERIAL_BLOCKER":
        bottom = (
            "D328 finds material non-equivalence in solution input columns used by the D325 top coefficient drivers. The next node should repair or explicitly bridge those generated states before further solution-matrix comparison."
        )
    else:
        bottom = f"D328 ended with `{verdict}`; see result JSON."
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D328 Phase Result: Solution State-Partition Semantics",
                "",
                f"Verdict: `{verdict}`",
                "",
                bottom,
                "",
                f"Classification: `{rel(CLASS_TSV)}`.",
                f"pydsge partition reconstruction: `{rel(PARTITION_TSV)}`.",
                f"Dynare state vectors: `{rel(DYN_STATE_TSV)}`.",
                f"Transition-input coverage: `{rel(COVERAGE_TSV)}`.",
                f"D325 top-driver coverage: `{rel(DRIVER_TSV)}`.",
                f"Solution object summary: `{rel(OBJECT_TSV)}`.",
                "",
                "Nonclaims: no final BGS replication, no exact OBC validation, no paper-error claim, no source-code edit, no structural effect-size validation, and no posterior/convergence claim.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout: D328\n\n" + bottom + "\n", encoding="utf-8")
    NODE_CARD.write_text(
        "# D328 Node 001: Solution State Partition\n\n"
        f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in [RUN / "mplconfig", RUN / "numba_cache", NODE_DIR]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D328",
        "objective": "solution state-partition semantics comparison",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "platform": platform.platform(),
        "nonclaims": ["no_final_bgs_replication", "no_exact_obc_validation", "no_paper_error_claim", "no_source_code_edit", "no_structural_effect_size_validation", "no_posterior_convergence_claim"],
    }
    try:
        required = [PLAN, D286_RUNNER, D286_NPZ, D319_EXACT_MAT, D319_LAG_MAT, D325_TOP, D327_RESULT]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result.update({"verdict": "D328_BLOCKED_MISSING_INPUTS", "missing_inputs": missing, "run_seconds": round(time.time() - started, 3)})
            return 1

        mod = setup_model()
        partition, partition_meta = reconstruct_pydsge_partition(mod)
        branches = {
            "dynare_nonzero_exact_name": load_dynare_branch(D319_EXACT_MAT),
            "dynare_nonzero_lag_aware": load_dynare_branch(D319_LAG_MAT),
        }
        dyn_states: list[dict[str, Any]] = []
        for label, branch in branches.items():
            dyn_states.extend(dynare_state_rows(label, branch))
        pyd_inputs = [str(x) for x in mod.svv]
        shocks = [str(x) for x in mod.shocks]
        coverage = coverage_rows(pyd_inputs, shocks, branches)
        top_rows = read_tsv(D325_TOP)
        drivers = driver_rows(top_rows, coverage)
        objects = object_rows(mod, branches)
        verdict, blocker, class_rows = classify(partition_meta, coverage, drivers)

        write_tsv(PARTITION_TSV, partition, ["index_augmented", "name", "is_generated_lag", "is_shock_augmented", "reconstructed_inq", "reconstructed_inp", "reconstructed_class", "live_class", "matches_live_partition"])
        write_tsv(DYN_STATE_TSV, dyn_states, ["branch", "state_position_0based", "dynare_endo_index_0based", "name", "state_class"])
        write_tsv(COVERAGE_TSV, coverage, ["branch", "name", "equivalence_class", "in_pydsge_raw_input", "in_dynare_raw_input", "in_pydsge_equivalence_class", "in_dynare_equivalence_class", "coverage_class"])
        write_tsv(DRIVER_TSV, drivers, ["branch", "target_row", "column", "equivalence_class", "pydsge_coeff", "dynare_coeff", "diff", "abs_diff", "column_class", "coverage_class", "in_pydsge_equivalence_class", "in_dynare_equivalence_class"])
        write_tsv(OBJECT_TSV, objects, ["object", "shape", "detail"])
        write_tsv(CLASS_TSV, class_rows, ["check", "status", "evidence"])

        result.update(
            {
                "verdict": verdict,
                "blocker": blocker,
                "next_action": "compare pydsge solution matrices and decision-rule construction against Dynare ghx/ghu" if verdict == "D328_STATE_PARTITION_NOT_SUFFICIENT_NEXT_SOLUTION_MATRIX_COMPARISON" else "repair or bridge material generated-state/input non-equivalence",
                "partition_mismatch_count": partition_meta["mismatch_count"],
                "generated_lag_names": partition_meta["generated_lag_names"],
                "pydsge_transition_input_count": len(pyd_inputs) + len(shocks),
                "dynare_state_counts": {label: len(branch["state_names"]) + len(branch["exo_names"]) for label, branch in branches.items()},
                "driver_row_count": len(drivers),
                "classification_tsv": rel(CLASS_TSV),
                "partition_tsv": rel(PARTITION_TSV),
                "dynare_state_tsv": rel(DYN_STATE_TSV),
                "coverage_tsv": rel(COVERAGE_TSV),
                "driver_tsv": rel(DRIVER_TSV),
                "object_tsv": rel(OBJECT_TSV),
                "run_seconds": round(time.time() - started, 3),
            }
        )
        return 0
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D328_RUNTIME_EXCEPTION"
        result["blocker"] = f"{type(exc).__name__}:{exc}"
        result["run_seconds"] = round(time.time() - started, 3)
        raise
    finally:
        result.setdefault("run_seconds", round(time.time() - started, 3))
        MANIFEST_JSON.write_text(json.dumps({"phase": "D328", "git_commit": result.get("git_commit"), "plan": rel(PLAN), "python_executable": sys.executable, "python_prefix": sys.prefix, "platform": platform.platform()}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_records(result)


if __name__ == "__main__":
    raise SystemExit(main())
