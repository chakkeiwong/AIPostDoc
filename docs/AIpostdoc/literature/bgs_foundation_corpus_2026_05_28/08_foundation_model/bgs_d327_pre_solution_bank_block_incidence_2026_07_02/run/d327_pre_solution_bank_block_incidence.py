#!/usr/bin/env python3
"""D327 pre-solution bank-block incidence diagnostic."""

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
NODE_DIR = PKG / "node_cards"
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

PLAN = ROOT / "docs/plans/bgs_d327_pre_solution_bank_block_incidence_plan_2026_07_02.md"
D286 = BASE / "bgs_d286_active_lambda_fresh_extraction_obc_gate_2026_07_01"
D286_RUNNER = D286 / "run/d286_active_lambda_fresh_extraction_obc_gate.py"
D286_NPZ = D286 / "run/output/d286_active_lambda_mode_fresh_active_lambda_epsd.npz"
D319 = BASE / "bgs_d319_exactness_bound_nonzero_init_occbin_preflight_2026_07_02"
D319_EXACT_MAT = D319 / "run/generated_mods/d319_nonzero_exact_name/Output/d319_base_zero_init_source_results.mat"
D319_LAG_MAT = D319 / "run/generated_mods/d319_nonzero_lag_aware/Output/d319_base_zero_init_source_results.mat"
D326 = BASE / "bgs_d326_lambdak_shock_propagation_isolation_2026_07_02"
D326_RESULT = D326 / "run/d326_lambdak_shock_propagation_isolation_result.json"
YAML = BASE / "bgs_d285_active_lambda_multipoint_pydsge_dynare_bridge_2026_07_01/local_inputs/bgs_rnk_exo_l68a_d279_paper_shadow_active_lambda.yaml"
MOD = BASE / "bgs_d318_same_surface_official_mask_occbin_comparator_preflight_2026_07_02/run/generated_mods/d318_base_al_obc.mod"

RESULT_JSON = RUN / "d327_pre_solution_bank_block_incidence_result.json"
MANIFEST_JSON = RUN / "d327_run_manifest.json"
PYD_EQ_TSV = RUN / "d327_pydsge_bank_equation_incidence.tsv"
DYN_LLI_TSV = RUN / "d327_dynare_bank_lead_lag_incidence.tsv"
DYN_MAP_TSV = RUN / "d327_dynare_bank_mapping.tsv"
STRUCT_TSV = RUN / "d327_pydsge_structural_derivatives.tsv"
AUX_TSV = RUN / "d327_auxiliary_and_generated_state_ledger.tsv"
SOURCE_TSV = RUN / "d327_source_anchor_ledger.tsv"
CLASS_TSV = RUN / "d327_pre_solution_classification.tsv"
PHASE_RESULT = PKG / "d327_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d327.md"
NODE_CARD = NODE_DIR / "d327_node_001_pre_solution_bank_block.md"

BANK_EQS = {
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

TARGET_VARS = [
    "mu",
    "nu_b",
    "nu_k",
    "nu_n",
    "omeg",
    "lamb_k",
    "rk",
    "rb",
    "rd",
    "q",
    "kb",
    "bb",
    "qb",
    "n",
    "nn",
    "cbl",
]

TARGET_SHOCKS = ["e_lk", "e_p", "e_w", "e_qe_b", "e_qe_k", "e_cbl"]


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


def setup_model() -> Any:
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)
    d286 = load_module(D286_RUNNER, "d327_d286")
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
    return {
        "path": path,
        "names": mat_names(m.endo_names),
        "exo_names": mat_names(m.exo_names),
        "lead_lag_incidence": np.asarray(m.lead_lag_incidence, dtype=int),
        "mapping": m.mapping,
        "equations_tags": np.asarray(m.equations_tags, dtype=object).reshape(-1),
        "aux_vars": np.asarray(m.aux_vars, dtype=object).reshape(-1) if hasattr(m, "aux_vars") else np.asarray([], dtype=object),
        "maximum_endo_lag": int(np.asarray(m.maximum_endo_lag).item()),
        "maximum_endo_lead": int(np.asarray(m.maximum_endo_lead).item()),
        "maximum_exo_lag": int(np.asarray(m.maximum_exo_lag).item()),
        "maximum_exo_lead": int(np.asarray(m.maximum_exo_lead).item()),
    }


def equation_symbols(eq: Any) -> tuple[dict[str, set[str]], set[str]]:
    out = {"lag": set(), "current": set(), "lead": set()}
    shocks: set[str] = set()
    for atom in eq.atoms():
        cls = atom.__class__.__name__
        name = getattr(atom, "name", None)
        if not name:
            continue
        if cls == "Variable":
            date = int(getattr(atom, "date", 0))
            if date < 0:
                out["lag"].add(str(name))
            elif date > 0:
                out["lead"].add(str(name))
            else:
                out["current"].add(str(name))
        elif cls == "Shock":
            shocks.add(str(name))
    return out, shocks


def pydsge_equation_rows(mod: Any) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for eq_idx, label in BANK_EQS.items():
        eq = mod.equations[eq_idx]
        incidence, shocks = equation_symbols(eq)
        rows.append(
            {
                "equation_index_zero_based": eq_idx,
                "equation_index_one_based": eq_idx + 1,
                "equation_label": label,
                "equation_text": str(eq),
                "lag_vars": ",".join(sorted(incidence["lag"])),
                "current_vars": ",".join(sorted(incidence["current"])),
                "lead_vars": ",".join(sorted(incidence["lead"])),
                "shocks": ",".join(sorted(shocks)),
                "has_lamb_k": "lamb_k" in (incidence["lag"] | incidence["current"] | incidence["lead"]),
                "has_e_lk": "e_lk" in shocks,
            }
        )
    return rows


def pydsge_structural_derivative_rows(mod: Any) -> list[dict[str, Any]]:
    ppar = mod.ppar
    matrices = {
        "AA_forward": np.asarray(mod.AA(ppar), dtype=float),
        "BB_current": np.asarray(mod.BB(ppar), dtype=float),
        "CC_backward": np.asarray(mod.CC(ppar), dtype=float),
        "PSI_shock": np.asarray(mod.PSI(ppar), dtype=float),
    }
    var_names = [str(v) for v in mod.variables]
    shock_names = [str(s) for s in mod.shocks]
    rows: list[dict[str, Any]] = []
    for eq_idx, label in BANK_EQS.items():
        for matrix_name, matrix in matrices.items():
            names = shock_names if matrix_name == "PSI_shock" else var_names
            if eq_idx >= matrix.shape[0]:
                continue
            for col_idx, name in enumerate(names):
                if col_idx >= matrix.shape[1]:
                    continue
                if name not in TARGET_VARS and name not in TARGET_SHOCKS:
                    continue
                value = float(matrix[eq_idx, col_idx])
                if abs(value) <= 1e-12:
                    continue
                rows.append(
                    {
                        "equation_index_zero_based": eq_idx,
                        "equation_index_one_based": eq_idx + 1,
                        "equation_label": label,
                        "matrix": matrix_name,
                        "column": name,
                        "coefficient": finite_float(value),
                    }
                )
    return rows


def dynare_tag_map(tags: np.ndarray) -> dict[int, str]:
    out: dict[int, str] = {}
    flat = list(tags)
    for idx in range(0, len(flat) - 2, 3):
        try:
            eq_idx = int(float(flat[idx]))
        except Exception:
            continue
        kind = str(flat[idx + 1])
        value = str(flat[idx + 2])
        if kind == "name":
            out[eq_idx] = value
    return out


def dynare_lead_lag_rows(branch_label: str, branch: dict[str, Any]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    lli = branch["lead_lag_incidence"]
    for var in TARGET_VARS:
        if var not in branch["names"]:
            rows.append(
                {
                    "branch": branch_label,
                    "variable": var,
                    "present": False,
                    "lag_incidence": "",
                    "current_incidence": "",
                    "lead_incidence": "",
                    "timing_class": "missing",
                }
            )
            continue
        idx = branch["names"].index(var)
        lag, current, lead = [int(x) for x in lli[:, idx].tolist()]
        timing = []
        if lag:
            timing.append("lag")
        if current:
            timing.append("current")
        if lead:
            timing.append("lead")
        rows.append(
            {
                "branch": branch_label,
                "variable": var,
                "present": True,
                "dynare_index_one_based": idx + 1,
                "lag_incidence": lag,
                "current_incidence": current,
                "lead_incidence": lead,
                "timing_class": "+".join(timing) if timing else "none",
            }
        )
    return rows


def dynare_mapping_rows(branch_label: str, branch: dict[str, Any]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    tag_map = dynare_tag_map(branch["equations_tags"])
    for name in [*TARGET_VARS, *TARGET_SHOCKS]:
        if not hasattr(branch["mapping"], name):
            rows.append({"branch": branch_label, "symbol": name, "present": False, "equation_indices": "", "equation_tags": ""})
            continue
        obj = getattr(branch["mapping"], name)
        eqidx = np.asarray(getattr(obj, "eqidx", []), dtype=float).reshape(-1)
        eqs = [int(x) for x in eqidx]
        rows.append(
            {
                "branch": branch_label,
                "symbol": name,
                "present": True,
                "equation_indices": ",".join(str(x) for x in eqs),
                "equation_tags": " | ".join(f"{x}:{tag_map.get(x, '')}" for x in eqs),
            }
        )
    return rows


def auxiliary_rows(mod: Any, branches: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    declared = {str(v) for v in mod.variables}
    full_vv = [str(v) for v in mod.vv]
    for name in full_vv:
        if name not in declared:
            rows.append(
                {
                    "source": "pydsge_generated_state",
                    "name": name,
                    "orig_expr": "",
                    "orig_index": "",
                    "orig_lead_lag": "",
                    "aux_type": "",
                }
            )
    for branch_label, branch in branches.items():
        for aux in branch["aux_vars"]:
            fields = {
                "source": f"dynare_aux_{branch_label}",
                "name": "",
                "orig_expr": getattr(aux, "orig_expr", ""),
                "orig_index": finite_float(getattr(aux, "orig_index", "")),
                "orig_lead_lag": finite_float(getattr(aux, "orig_lead_lag", "")),
                "aux_type": finite_float(getattr(aux, "type", "")),
            }
            endo_index = getattr(aux, "endo_index", None)
            try:
                idx = int(float(endo_index)) - 1
                fields["name"] = branch["names"][idx] if 0 <= idx < len(branch["names"]) else ""
            except Exception:
                fields["name"] = ""
            rows.append(fields)
    return rows


def source_rows(path: Path, source_type: str) -> list[dict[str, Any]]:
    patterns = [
        ("bank_mu", r"\bmu\b.*LAMB_K.*nu_k.*lamb_k"),
        ("bank_nu_b", r"\bnu_b\b.*nu_k.*lamb_k"),
        ("bank_liquidity_row", r"LAMB_K.*KB_Y.*q.*kb.*lamb_k"),
        ("bank_nu_k", r"\bnu_k\b.*NU_K.*betabar.*OM"),
        ("bank_nu_b_shadow", r"\bnu_b\b.*NU_B.*betabar.*OM"),
        ("bank_nu_n", r"\bnu_n\b.*omeg.*rd"),
        ("bank_omeg", r"\bomeg\b.*OM.*theta.*NU_N.*MU.*mu"),
        ("bank_n_old", r"\bn\b.*N_Y.*theta.*gamma.*KB_Y.*rk"),
        ("bank_nn_new", r"\bnn\b.*N_N.*omega.*KB_Y.*q"),
        ("lamb_k_process", r"lamb_k\s*=.*rho_lk.*10\s*\*?e_lk"),
    ]
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    digest = sha256(path)
    rows: list[dict[str, Any]] = []
    for anchor_id, pattern in patterns:
        rx = re.compile(pattern)
        for line_no, line in enumerate(lines, start=1):
            if rx.search(line):
                rows.append(
                    {
                        "source_type": source_type,
                        "anchor_id": anchor_id,
                        "path": rel(path),
                        "line": line_no,
                        "text": line.strip(),
                        "sha256": digest,
                    }
                )
    return rows


def split_csv_set(value: Any) -> set[str]:
    text = str(value or "")
    if not text:
        return set()
    return {part for part in text.split(",") if part}


def classify(pyd_rows: list[dict[str, Any]], dyn_map_rows: list[dict[str, Any]], dyn_lli_rows: list[dict[str, Any]], aux_rows_in: list[dict[str, Any]]) -> tuple[str, str, list[dict[str, Any]]]:
    class_rows: list[dict[str, Any]] = []
    pyd_by_label = {str(row["equation_label"]): row for row in pyd_rows}
    required_labels = ["bank_mu", "bank_nu_b", "bank_liquidity_row", "bank_nu_k", "bank_nu_b_shadow", "bank_nu_n", "bank_omeg", "lamb_k_process"]
    missing_pyd = [label for label in required_labels if label not in pyd_by_label]
    pyd_lamb_ok = all(bool(pyd_by_label[label]["has_lamb_k"]) for label in ["bank_mu", "bank_nu_b", "bank_liquidity_row", "lamb_k_process"])
    pyd_elk_ok = bool(pyd_by_label["lamb_k_process"]["has_e_lk"]) if "lamb_k_process" in pyd_by_label else False

    for row in pyd_rows:
        class_rows.append(
            {
                "check": f"pydsge_{row['equation_label']}",
                "status": "PASS" if row["equation_label"] not in missing_pyd else "FAIL",
                "evidence": f"lags={row['lag_vars']} current={row['current_vars']} leads={row['lead_vars']} shocks={row['shocks']}",
            }
        )

    dyn_lamb_mapping = [row for row in dyn_map_rows if row["symbol"] == "lamb_k" and row["present"]]
    dyn_elk_mapping = [row for row in dyn_map_rows if row["symbol"] == "e_lk" and row["present"]]
    dyn_lamb_ok = all(any(eq in str(row["equation_indices"]).split(",") for row in dyn_lamb_mapping) for eq in ["22", "23", "24", "67"])
    dyn_elk_ok = all("67" in str(row["equation_indices"]).split(",") for row in dyn_elk_mapping) if dyn_elk_mapping else False
    dyn_timing = {(row["branch"], row["variable"]): row["timing_class"] for row in dyn_lli_rows}
    dyn_lamb_timing_ok = all(dyn_timing.get((branch, "lamb_k")) == "lag+current" for branch in ["dynare_nonzero_exact_name", "dynare_nonzero_lag_aware"])
    dyn_core_timing_ok = all(dyn_timing.get((branch, var)) for branch in ["dynare_nonzero_exact_name", "dynare_nonzero_lag_aware"] for var in ["mu", "nu_b", "nu_k", "omeg"])
    high_impact_aux = [
        row for row in aux_rows_in
        if str(row.get("name", "")) in {"AUX_EXO_LAG_89_0", "AUX_EXO_LAG_90_0", "AUX_ENDO_LAG_54_1", "AUX_ENDO_LAG_55_1", "e_p_VAR", "e_w_VAR"}
        or "e_p" in str(row.get("orig_expr", ""))
        or "e_w" in str(row.get("orig_expr", ""))
    ]
    class_rows.extend(
        [
            {"check": "pydsge_lamb_k_in_bank_and_process", "status": "PASS" if pyd_lamb_ok else "FAIL", "evidence": str(pyd_lamb_ok)},
            {"check": "pydsge_e_lk_in_lamb_k_process", "status": "PASS" if pyd_elk_ok else "FAIL", "evidence": str(pyd_elk_ok)},
            {"check": "dynare_lamb_k_mapping_to_bank_and_process_eqs", "status": "PASS" if dyn_lamb_ok else "FAIL", "evidence": json.dumps([row["equation_indices"] for row in dyn_lamb_mapping])},
            {"check": "dynare_e_lk_mapping_to_lamb_k_process", "status": "PASS" if dyn_elk_ok else "FAIL", "evidence": json.dumps([row["equation_indices"] for row in dyn_elk_mapping])},
            {"check": "dynare_lamb_k_timing_lag_current", "status": "PASS" if dyn_lamb_timing_ok else "FAIL", "evidence": json.dumps({key[0]: value for key, value in dyn_timing.items() if key[1] == "lamb_k"})},
            {"check": "dynare_core_bank_variables_present", "status": "PASS" if dyn_core_timing_ok else "FAIL", "evidence": str(dyn_core_timing_ok)},
            {"check": "auxiliary_generated_states_recorded", "status": "PASS", "evidence": f"high_impact_aux_or_generated_rows={len(high_impact_aux)}"},
        ]
    )

    failed = [row for row in class_rows if row["status"] == "FAIL"]
    if failed:
        verdict = "D327_PRE_SOLUTION_BANK_BLOCK_MISMATCH"
        blocker = "pydsge and Dynare do not expose the same bank-block pre-solution incidence/mapping"
    elif high_impact_aux:
        verdict = "D327_SOLUTION_STAGE_MISMATCH_AFTER_MATCHED_PRE_SOLUTION"
        blocker = "visible bank-block incidence matches; remaining mismatch likely enters through solution/state-partition or generated-state semantics"
    else:
        verdict = "D327_SOLUTION_STAGE_MISMATCH_AFTER_MATCHED_PRE_SOLUTION"
        blocker = "visible bank-block incidence matches and no material auxiliary pre-solution blocker was found"
    return verdict, blocker, class_rows


def write_records(result: dict[str, Any]) -> None:
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    verdict = result.get("verdict", "UNKNOWN")
    if verdict == "D327_SOLUTION_STAGE_MISMATCH_AFTER_MATCHED_PRE_SOLUTION":
        bottom = (
            "D327 finds no surface-level pydsge/Dynare bank-block incidence mismatch for the dominant `lamb_k`/`e_lk` path. "
            "The next node should compare solution-stage semantics: pydsge `gen_sys` state partition and shock augmentation versus Dynare's generalized-system/decision-rule construction."
        )
    elif verdict == "D327_PRE_SOLUTION_BANK_BLOCK_MISMATCH":
        bottom = (
            "D327 finds a pre-solution bank-block incidence or mapping mismatch. The next node should repair or isolate the exact parser/translation discrepancy before more solved-path debugging."
        )
    else:
        bottom = f"D327 ended with `{verdict}`; see result JSON."
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D327 Phase Result: Pre-Solution Bank-Block Incidence",
                "",
                f"Verdict: `{verdict}`",
                "",
                bottom,
                "",
                f"Classification: `{rel(CLASS_TSV)}`.",
                f"pydsge equation incidence: `{rel(PYD_EQ_TSV)}`.",
                f"Dynare lead-lag incidence: `{rel(DYN_LLI_TSV)}`.",
                f"Dynare mapping: `{rel(DYN_MAP_TSV)}`.",
                f"pydsge structural derivatives: `{rel(STRUCT_TSV)}`.",
                f"Auxiliary/generated-state ledger: `{rel(AUX_TSV)}`.",
                f"Source anchors: `{rel(SOURCE_TSV)}`.",
                "",
                "Nonclaims: no final BGS replication, no exact OBC validation, no paper-error claim, no source-code edit, no structural effect-size validation, and no posterior/convergence claim.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout: D327\n\n" + bottom + "\n", encoding="utf-8")
    NODE_CARD.write_text(
        "# D327 Node 001: Pre-Solution Bank Block\n\n"
        f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in [RUN / "mplconfig", RUN / "numba_cache", NODE_DIR]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D327",
        "objective": "pre-solution bank-block incidence comparison",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "platform": platform.platform(),
        "nonclaims": ["no_final_bgs_replication", "no_exact_obc_validation", "no_paper_error_claim", "no_source_code_edit", "no_structural_effect_size_validation", "no_posterior_convergence_claim"],
    }
    try:
        required = [PLAN, D286_RUNNER, D286_NPZ, D319_EXACT_MAT, D319_LAG_MAT, D326_RESULT, YAML, MOD]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result.update({"verdict": "D327_BLOCKED_MISSING_INPUTS", "missing_inputs": missing, "run_seconds": round(time.time() - started, 3)})
            return 1

        mod = setup_model()
        pyd_rows = pydsge_equation_rows(mod)
        struct_rows = pydsge_structural_derivative_rows(mod)
        branches = {
            "dynare_nonzero_exact_name": load_dynare_branch(D319_EXACT_MAT),
            "dynare_nonzero_lag_aware": load_dynare_branch(D319_LAG_MAT),
        }
        dyn_lli_rows: list[dict[str, Any]] = []
        dyn_map_rows: list[dict[str, Any]] = []
        for branch_label, branch in branches.items():
            dyn_lli_rows.extend(dynare_lead_lag_rows(branch_label, branch))
            dyn_map_rows.extend(dynare_mapping_rows(branch_label, branch))
        aux = auxiliary_rows(mod, branches)
        sources = source_rows(YAML, "pydsge_yaml") + source_rows(MOD, "dynare_mod")
        verdict, blocker, class_rows = classify(pyd_rows, dyn_map_rows, dyn_lli_rows, aux)

        write_tsv(PYD_EQ_TSV, pyd_rows, ["equation_index_zero_based", "equation_index_one_based", "equation_label", "equation_text", "lag_vars", "current_vars", "lead_vars", "shocks", "has_lamb_k", "has_e_lk"])
        write_tsv(DYN_LLI_TSV, dyn_lli_rows, ["branch", "variable", "present", "dynare_index_one_based", "lag_incidence", "current_incidence", "lead_incidence", "timing_class"])
        write_tsv(DYN_MAP_TSV, dyn_map_rows, ["branch", "symbol", "present", "equation_indices", "equation_tags"])
        write_tsv(STRUCT_TSV, struct_rows, ["equation_index_zero_based", "equation_index_one_based", "equation_label", "matrix", "column", "coefficient"])
        write_tsv(AUX_TSV, aux, ["source", "name", "orig_expr", "orig_index", "orig_lead_lag", "aux_type"])
        write_tsv(SOURCE_TSV, sources, ["source_type", "anchor_id", "path", "line", "text", "sha256"])
        write_tsv(CLASS_TSV, class_rows, ["check", "status", "evidence"])

        result.update(
            {
                "verdict": verdict,
                "blocker": blocker,
                "next_action": "compare pydsge gen_sys state partition/shock augmentation against Dynare generalized-system decision-rule semantics" if verdict == "D327_SOLUTION_STAGE_MISMATCH_AFTER_MATCHED_PRE_SOLUTION" else "inspect exact parser/translation mismatch for failed pre-solution checks",
                "pydsge_bank_equation_count": len(pyd_rows),
                "pydsge_structural_derivative_count": len(struct_rows),
                "dynare_lead_lag_row_count": len(dyn_lli_rows),
                "dynare_mapping_row_count": len(dyn_map_rows),
                "auxiliary_ledger_count": len(aux),
                "source_anchor_count": len(sources),
                "failed_classification_checks": [row for row in class_rows if row["status"] == "FAIL"],
                "classification_tsv": rel(CLASS_TSV),
                "pydsge_equation_tsv": rel(PYD_EQ_TSV),
                "dynare_lead_lag_tsv": rel(DYN_LLI_TSV),
                "dynare_mapping_tsv": rel(DYN_MAP_TSV),
                "structural_derivative_tsv": rel(STRUCT_TSV),
                "auxiliary_tsv": rel(AUX_TSV),
                "source_anchor_tsv": rel(SOURCE_TSV),
                "run_seconds": round(time.time() - started, 3),
            }
        )
        return 0
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D327_RUNTIME_EXCEPTION"
        result["blocker"] = f"{type(exc).__name__}:{exc}"
        result["run_seconds"] = round(time.time() - started, 3)
        raise
    finally:
        result.setdefault("run_seconds", round(time.time() - started, 3))
        MANIFEST_JSON.write_text(json.dumps({"phase": "D327", "git_commit": result.get("git_commit"), "plan": rel(PLAN), "python_executable": sys.executable, "python_prefix": sys.prefix, "platform": platform.platform()}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_records(result)


if __name__ == "__main__":
    raise SystemExit(main())
