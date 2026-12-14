#!/usr/bin/env python3
"""D69 pydsge-Dynare log-kernel decomposition for D63/D64."""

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
import traceback
from pathlib import Path
from typing import Any

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PKG_DIR = Path(__file__).resolve().parents[1]
RUN_DIR = Path(__file__).resolve().parent
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
D68_DIR = FOUNDATION / "bgs_d68_pydsge_setup_loglike_parity_preflight_2026_06_22"
D68_RUNNER = D68_DIR / "run/d68_pydsge_setup_loglike_preflight.py"

RESULT_PATH = RUN_DIR / "d69_log_kernel_decomposition_result.json"
COMPONENT_TABLE_PATH = RUN_DIR / "d69_component_comparison.tsv"
PRIOR_TABLE_PATH = RUN_DIR / "d69_prior_component_by_parameter.tsv"
DYNA_WITNESS_TABLE_PATH = RUN_DIR / "d69_dynare_objective_witnesses.tsv"
PROJECTION_TABLE_PATH = RUN_DIR / "d69_parameter_projection.tsv"
SOURCE_AUDIT_PATH = PKG_DIR / "d69_source_artifact_audit.tsv"

CANDIDATES = {
    "D63": {
        "pydsge_yaml": D68_DIR / "local_inputs/bgs_rnk_exo_l68a_d63_restricted.yaml",
        "pydsge_data": D68_DIR / "local_inputs/BGS_est_data_d68_copy.csv",
        "dynare_data": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/BGS_est_data_d63.csv",
        "dynare_mode": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mode.mat",
        "dynare_mh_mode": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40/Output/d63_candidate_mh40_mh_mode.mat",
        "dynare_chain": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40/metropolis/d63_candidate_mh40_mh1_blck1.mat",
        "dynare_mod": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40.mod",
    },
    "D64": {
        "pydsge_yaml": D68_DIR / "local_inputs/bgs_rnk_exo_l68a_d64_restricted.yaml",
        "pydsge_data": D68_DIR / "local_inputs/BGS_est_data_d68_copy.csv",
        "dynare_data": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/BGS_est_data_d64.csv",
        "dynare_mode": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64h_pac_theta_phiy_levfix/Output/d64h_pac_theta_phiy_levfix_mode.mat",
        "dynare_mh_mode": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40/Output/d64i_integrated_candidate_mh40_mh_mode.mat",
        "dynare_chain": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40/metropolis/d64i_integrated_candidate_mh40_mh1_blck1.mat",
        "dynare_mod": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40.mod",
    },
}


def load_d68():
    spec = importlib.util.spec_from_file_location("d68_runner", D68_RUNNER)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load D68 runner from {D68_RUNNER}")
    module = importlib.util.module_from_spec(spec)
    sys.modules["d68_runner"] = module
    spec.loader.exec_module(module)
    return module


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def git_commit(root: Path) -> str:
    try:
        proc = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=str(root),
            check=True,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        return proc.stdout.strip()
    except Exception as exc:  # noqa: BLE001
        return f"UNKNOWN:{type(exc).__name__}:{exc}"


def write_tsv(path: Path, rows: list[dict[str, Any]], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def csv_row_count(path: Path) -> int:
    first = path.read_text(encoding="utf-8").splitlines()[0]
    delimiter = ";" if first.count(";") > first.count(",") else ","
    with path.open(newline="", encoding="utf-8") as handle:
        return sum(1 for _ in csv.reader(handle, delimiter=delimiter)) - 1


def parse_dynare_estimation_options(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    match = re.search(r"estimation\s*\((.*?)\)\s*;", text, re.S)
    if not match:
        return {"estimation_command_found": False}
    body = match.group(1)
    options: dict[str, Any] = {"estimation_command_found": True}
    for raw in re.split(r",", body):
        part = raw.strip()
        if not part:
            continue
        if "=" in part:
            key, value = part.split("=", 1)
            key = key.strip()
            value = value.strip().strip("'\"")
            if re.fullmatch(r"-?\d+", value):
                options[key] = int(value)
            elif re.fullmatch(r"-?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?", value):
                options[key] = float(value)
            else:
                options[key] = value
        else:
            options[part] = True
    return options


def fail_result(result: dict[str, Any], step: str, exc: BaseException) -> None:
    result[f"{step}_status"] = "ERROR"
    result[f"{step}_error_type"] = type(exc).__name__
    result[f"{step}_error"] = str(exc)
    result[f"{step}_traceback_tail"] = traceback.format_exc().splitlines()[-40:]


def mat_names(values: np.ndarray) -> list[str]:
    names: list[str] = []
    for item in values[:, 0]:
        if isinstance(item, np.ndarray):
            names.append(str(item[0]))
        else:
            names.append(str(item))
    return names


def read_mode_vector(path: Path, d68, candidate: str, prior_names: list[str]) -> tuple[np.ndarray, list[dict[str, Any]], bool]:
    data = sio.loadmat(path)
    dynare_names = mat_names(data["parameter_names"])
    values = data["xparam1"].reshape(-1)
    mapped = {
        d68.SHOCK_NAME_MAP.get(name, name): float(value)
        for name, value in zip(dynare_names, values)
    }
    rows: list[dict[str, Any]] = []
    vector: list[float] = []
    complete = True
    for idx, name in enumerate(prior_names):
        if name in mapped:
            value: Any = mapped[name]
            vector.append(float(value))
            status = "mapped"
        else:
            value = "MISSING"
            status = "missing"
            complete = False
        rows.append({
            "candidate": candidate,
            "prior_index": idx,
            "pydsge_prior_name": name,
            "projected_value": value,
            "projection_status": status,
        })
    return np.asarray(vector, dtype=float), rows, complete


def dynare_witnesses(candidate: str, paths: dict[str, Path]) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    mode = sio.loadmat(paths["dynare_mode"])
    mh_mode = sio.loadmat(paths["dynare_mh_mode"])
    chain = sio.loadmat(paths["dynare_chain"])
    mode_fval = float(mode["fval"].reshape(-1)[0])
    mh_mode_fval = float(mh_mode["fval"].reshape(-1)[0])
    logpo2 = chain["logpo2"].reshape(-1)
    rows = [
        {"candidate": candidate, "witness": "dynare_mode_fval", "value": mode_fval, "interpretation": "mode file fval; sign/component convention not assumed"},
        {"candidate": candidate, "witness": "dynare_mode_negative_fval", "value": -mode_fval, "interpretation": "negative of mode file fval"},
        {"candidate": candidate, "witness": "dynare_mh_mode_fval", "value": mh_mode_fval, "interpretation": "MH output mode fval; matches chain logpo2 sign scale"},
        {"candidate": candidate, "witness": "dynare_mh_mode_negative_fval", "value": -mh_mode_fval, "interpretation": "negative of MH output mode fval"},
        {"candidate": candidate, "witness": "dynare_chain_logpo2_min", "value": float(np.min(logpo2)), "interpretation": "bounded 40-draw MH mechanics only"},
        {"candidate": candidate, "witness": "dynare_chain_logpo2_median", "value": float(np.median(logpo2)), "interpretation": "bounded 40-draw MH mechanics only"},
        {"candidate": candidate, "witness": "dynare_chain_logpo2_max", "value": float(np.max(logpo2)), "interpretation": "bounded 40-draw MH mechanics only"},
        {"candidate": candidate, "witness": "dynare_chain_logpo2_first", "value": float(logpo2[0]), "interpretation": "bounded 40-draw MH mechanics only"},
        {"candidate": candidate, "witness": "dynare_chain_logpo2_last", "value": float(logpo2[-1]), "interpretation": "bounded 40-draw MH mechanics only"},
    ]
    summary = {
        "dynare_mode_fval": mode_fval,
        "dynare_mh_mode_fval": mh_mode_fval,
        "dynare_chain_logpo2_min": float(np.min(logpo2)),
        "dynare_chain_logpo2_median": float(np.median(logpo2)),
        "dynare_chain_logpo2_max": float(np.max(logpo2)),
        "dynare_chain_logpo2_first": float(logpo2[0]),
        "dynare_chain_logpo2_last": float(logpo2[-1]),
        "dynare_chain_logpo2_finite": f"{int(np.isfinite(logpo2).sum())}/{int(logpo2.size)}",
    }
    return summary, rows


def classify_gap(row: dict[str, Any]) -> str:
    if not row["projection_complete"]:
        return "PARAMETER_PROJECTION_BLOCKED"
    if not row["pydsge_components_all_finite"]:
        return "PYDSGE_COMPONENT_NONFINITE_BLOCKED"
    if row.get("pydsge_loaded_data_rows") != row.get("dynare_estimation_nobs"):
        return "DATA_WINDOW_OR_FILTER_SAMPLE_MISMATCH_LIKELY_PRIMARY_BLOCKER"
    component_gap = abs(row["pydsge_lprob"] - row["dynare_chain_logpo2_max"])
    ll_gap = abs(row["pydsge_llike"] - row["dynare_chain_logpo2_max"])
    prior_gap = abs(row["pydsge_lprior"])
    if component_gap < 1e-6:
        return "APPARENT_LOGPROB_MATCH_NEEDS_INDEPENDENT_REVIEW"
    if ll_gap < 1e-6:
        return "LIKELIHOOD_COMPONENT_MATCH_PRIOR_ACCOUNTING_GAP"
    if prior_gap > 100 and abs(component_gap - prior_gap) < 10:
        return "PRIOR_DENSITY_TRANSLATION_LIKELY_MAJOR_DRIVER"
    return "OBJECTIVE_COMPONENT_MISMATCH_REQUIRES_D69_NEXT_DECOMPOSITION_REVIEW"


def main() -> None:
    started = time.time()
    result: dict[str, Any] = {
        "phase": "D69",
        "role": "bounded_no_mcmc_log_kernel_decomposition",
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "git_commit": git_commit(ROOT),
        "command": "timeout 1800 conda run -n bgs-pydsge-py38 python " + str(Path(__file__)),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "non_claims": [
            "no_source_edit",
            "no_mcmc",
            "no_posterior_validity",
            "no_convergence",
            "no_pydsge_dynare_equivalence",
            "no_final_bgs_truth",
            "no_shock_extraction",
            "no_counterfactual",
        ],
    }

    try:
        d68 = load_d68()
        d68.LOCAL_DATA_PATH = D68_DIR / "local_inputs/BGS_est_data_d68_copy.csv"
        d68.COMPAT_PATH = RUN_DIR / "d69_compatibility_shim_report.tsv"
        d68.COMPAT_ROWS = []
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "load_d68_runner", exc)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    source_rows: list[dict[str, Any]] = []
    for candidate, paths in CANDIDATES.items():
        for role, path in paths.items():
            source_rows.append({
                "candidate": candidate,
                "role": role,
                "path": str(path),
                "exists": path.exists(),
                "sha256": sha256(path) if path.exists() and path.is_file() else "NA",
            })
    write_tsv(SOURCE_AUDIT_PATH, source_rows, ["candidate", "role", "path", "exists", "sha256"])
    missing = [row for row in source_rows if not row["exists"]]
    if missing:
        result["source_artifact_status"] = "MISSING"
        result["missing_artifacts"] = missing
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return
    result["source_artifact_status"] = "OK"

    d68.install_numba_cache_shim()
    d68.install_compat_shims()
    d68.install_pydsge_symbol_shim()
    d68.write_compat_report()

    try:
        from pydsge import DSGE
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "pydsge_import", exc)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return
    result["pydsge_import_status"] = "OK"

    component_rows: list[dict[str, Any]] = []
    prior_rows: list[dict[str, Any]] = []
    witness_rows: list[dict[str, Any]] = []
    projection_rows: list[dict[str, Any]] = []
    candidate_results: dict[str, Any] = {}

    for candidate, paths in CANDIDATES.items():
        try:
            mod, loaded, zlb = d68.setup_model(DSGE, paths["pydsge_yaml"])
            prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
            vector, rows, complete = read_mode_vector(paths["dynare_mode"], d68, candidate, prior_names)
            projection_rows.extend(rows)

            lprior = float(mod.lprior(vector)) if complete else math.nan
            llike = float(mod.llike(vector, mod.par_fix.copy(), None, False, mod.fdict["seed"])) if complete else math.nan
            lprob = float(mod.lprob(vector, linear=None, verbose=False, lprob_seed="set")) if complete else math.nan
            dynare_summary, dyn_rows = dynare_witnesses(candidate, paths)
            witness_rows.extend(dyn_rows)
            dynare_options = parse_dynare_estimation_options(paths["dynare_mod"])
            pydsge_data_rows = csv_row_count(paths["pydsge_data"])
            dynare_data_rows = csv_row_count(paths["dynare_data"])

            frozen = mod.fdict["frozen_prior"]
            bounds = mod.fdict.get("prior_bounds", ([], []))
            lb, ub = bounds
            prior_sum_check = 0.0
            for idx, name in enumerate(prior_names):
                value = float(vector[idx])
                lp = float(frozen[idx].logpdf(value))
                prior_sum_check += lp
                prior_spec = mod.prior[name]
                prior_rows.append({
                    "candidate": candidate,
                    "prior_index": idx,
                    "parameter": name,
                    "value": value,
                    "pydsge_prior_spec": prior_spec,
                    "pydsge_prior_logpdf": lp,
                    "pydsge_lower_bound": lb[idx] if idx < len(lb) else "NA",
                    "pydsge_upper_bound": ub[idx] if idx < len(ub) else "NA",
                    "finite": bool(math.isfinite(lp)),
                })

            row: dict[str, Any] = {
                "candidate": candidate,
                "pydsge_ndim": int(getattr(mod, "ndim", -1)),
                "pydsge_npriors": len(mod.prior),
                "pydsge_loaded_data_shape": list(loaded.shape),
                "pydsge_loaded_data_rows": int(loaded.shape[0]),
                "pydsge_source_data_rows": pydsge_data_rows,
                "dynare_data_rows": dynare_data_rows,
                "dynare_estimation_first_obs": dynare_options.get("first_obs", "NA"),
                "dynare_estimation_nobs": dynare_options.get("nobs", "NA"),
                "dynare_estimation_lik_init": dynare_options.get("lik_init", "NA"),
                "dynare_estimation_prefilter": dynare_options.get("prefilter", "NA"),
                "pydsge_elb_level": zlb,
                "projection_complete": complete,
                "pydsge_lprior": lprior,
                "pydsge_lprior_sum_check": prior_sum_check,
                "pydsge_llike": llike,
                "pydsge_lprob": lprob,
                "pydsge_components_all_finite": bool(np.isfinite([lprior, llike, lprob]).all()),
                "dynare_mode_fval": dynare_summary["dynare_mode_fval"],
                "dynare_negative_mode_fval": -dynare_summary["dynare_mode_fval"],
                "dynare_mh_mode_fval": dynare_summary["dynare_mh_mode_fval"],
                "dynare_chain_logpo2_max": dynare_summary["dynare_chain_logpo2_max"],
                "dynare_chain_logpo2_median": dynare_summary["dynare_chain_logpo2_median"],
                "pydsge_lprob_minus_dynare_logpo2_max": lprob - dynare_summary["dynare_chain_logpo2_max"],
                "pydsge_llike_minus_dynare_logpo2_max": llike - dynare_summary["dynare_chain_logpo2_max"],
                "abs_lprob_gap_to_dynare_logpo2_max": abs(lprob - dynare_summary["dynare_chain_logpo2_max"]),
                "abs_llike_gap_to_dynare_logpo2_max": abs(llike - dynare_summary["dynare_chain_logpo2_max"]),
            }
            row["gap_classification"] = classify_gap(row)
            component_rows.append(row)
            candidate_results[candidate] = {
                **row,
                "dynare_witness_summary": dynare_summary,
                "projection_missing_count": sum(1 for r in rows if r["projection_status"] != "mapped"),
                "dynare_estimation_options": dynare_options,
            }
        except Exception as exc:  # noqa: BLE001
            candidate_results[candidate] = {"status": "ERROR"}
            fail_result(candidate_results[candidate], "candidate_decomposition", exc)

    write_tsv(
        COMPONENT_TABLE_PATH,
        component_rows,
        [
            "candidate",
            "pydsge_ndim",
            "pydsge_npriors",
            "pydsge_loaded_data_shape",
            "pydsge_loaded_data_rows",
            "pydsge_source_data_rows",
            "dynare_data_rows",
            "dynare_estimation_first_obs",
            "dynare_estimation_nobs",
            "dynare_estimation_lik_init",
            "dynare_estimation_prefilter",
            "projection_complete",
            "pydsge_lprior",
            "pydsge_lprior_sum_check",
            "pydsge_llike",
            "pydsge_lprob",
            "pydsge_components_all_finite",
            "dynare_mode_fval",
            "dynare_negative_mode_fval",
            "dynare_mh_mode_fval",
            "dynare_chain_logpo2_max",
            "dynare_chain_logpo2_median",
            "pydsge_lprob_minus_dynare_logpo2_max",
            "pydsge_llike_minus_dynare_logpo2_max",
            "abs_lprob_gap_to_dynare_logpo2_max",
            "abs_llike_gap_to_dynare_logpo2_max",
            "gap_classification",
        ],
    )
    write_tsv(PRIOR_TABLE_PATH, prior_rows, ["candidate", "prior_index", "parameter", "value", "pydsge_prior_spec", "pydsge_prior_logpdf", "pydsge_lower_bound", "pydsge_upper_bound", "finite"])
    write_tsv(DYNA_WITNESS_TABLE_PATH, witness_rows, ["candidate", "witness", "value", "interpretation"])
    write_tsv(PROJECTION_TABLE_PATH, projection_rows, ["candidate", "prior_index", "pydsge_prior_name", "projected_value", "projection_status"])

    result["candidate_results"] = candidate_results
    result["component_table_path"] = str(COMPONENT_TABLE_PATH)
    result["prior_table_path"] = str(PRIOR_TABLE_PATH)
    result["dynare_witness_table_path"] = str(DYNA_WITNESS_TABLE_PATH)
    result["projection_table_path"] = str(PROJECTION_TABLE_PATH)
    result["all_candidates_decomposed"] = all(
        candidate in candidate_results and candidate_results[candidate].get("projection_complete") is True
        and candidate_results[candidate].get("pydsge_components_all_finite") is True
        for candidate in CANDIDATES
    )
    result["verdict"] = (
        "D69_LOG_KERNEL_DECOMPOSITION_COMPLETE_GAP_CLASSIFIED_NOT_EQUIVALENCE"
        if result["all_candidates_decomposed"]
        else "D69_LOG_KERNEL_DECOMPOSITION_BLOCKED"
    )
    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
