#!/usr/bin/env python3
"""D334 same-surface pydsge-vs-Dynare prefix path consistency."""

from __future__ import annotations

import csv
import hashlib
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

PLAN = ROOT / "docs/plans/bgs_d334_same_surface_prefix_path_consistency_plan_2026_07_02.md"
D286 = BASE / "bgs_d286_active_lambda_fresh_extraction_obc_gate_2026_07_01"
D286_RUNNER = D286 / "run/d286_active_lambda_fresh_extraction_obc_gate.py"
D286_NPZ = D286 / "run/output/d286_active_lambda_mode_fresh_active_lambda_epsd.npz"
D333 = BASE / "bgs_d333_true_prefix_boundary_regime_diagnostic_2026_07_02"
D333_RESULT = D333 / "run/d333_true_prefix_boundary_regime_diagnostic_result.json"
D333_LAG_H101 = D333 / "run/generated_mods/d333_lag_aware_base_h101/Output/d333_active_lambda_same_parameter_results.mat"
D333_ZERO_H103 = D333 / "run/generated_mods/d333_zero_base_h103/Output/d333_active_lambda_same_parameter_results.mat"
D333_LAG_PERIODIC_H185 = D333 / "run/generated_mods/d333_lag_aware_periodic_true_h185/Output/d333_active_lambda_same_parameter_results.mat"
D333_ZERO_PERIODIC_H185 = D333 / "run/generated_mods/d333_zero_periodic_true_h185/Output/d333_active_lambda_same_parameter_results.mat"

RESULT_JSON = RUN / "d334_same_surface_prefix_path_consistency_result.json"
MANIFEST_JSON = RUN / "d334_run_manifest.json"
SIM_TSV = RUN / "d334_pydsge_simulation_summary.tsv"
COMPARE_TSV = RUN / "d334_path_comparison.tsv"
HEADLINE_TSV = RUN / "d334_headline_path_comparison.tsv"
BRANCH_TSV = RUN / "d334_branch_summary.tsv"
INITIAL_TSV = RUN / "d334_initial_condition_contrast.tsv"
CLASS_TSV = RUN / "d334_classification.tsv"
PHASE_RESULT = PKG / "d334_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d334.md"
NODE_CARD = NODE_DIR / "d334_node_001_same_surface_prefix_path_consistency.md"

HEADLINES = ["y", "c", "i", "Pi", "rn", "r", "GDP", "Cons", "Inv", "Infl", "GZSpread", "CBL", "w", "c_r", "i_f", "cf_r"]
STRICT_TOL = 1e-6
LOOSE_TOL = 1e-2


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


def setup_model() -> tuple[Any, np.ndarray, np.ndarray, np.ndarray]:
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)
    d286 = load_module(D286_RUNNER, "d334_d286")
    mod, _loaded, _names, _raw = d286.setup_active_lambda_nonlinear()
    z = np.load(D286_NPZ)
    pars = np.asarray(z["pars"], dtype=float)
    init = np.asarray(z["init"], dtype=float)
    resid = np.asarray(z["resid"], dtype=float)
    mod.set_par(pars[0], l_max=3, k_max=16)
    return mod, init, resid, pars


def simulate_pydsge(mod: Any, init: np.ndarray, resid: np.ndarray) -> tuple[np.ndarray, list[int], list[tuple[int, int]]]:
    states = [np.asarray(init[0], dtype=float).copy()]
    flags: list[int] = []
    lks: list[tuple[int, int]] = []
    for eps_t in np.asarray(resid[0], dtype=float):
        state, (l_val, k_val), flag = mod.t_func(states[-1], eps_t, return_k=True, linear=False)
        state = np.asarray(state, dtype=float)
        flags.append(int(flag) if isinstance(flag, (np.integer, int, bool, np.bool_)) else int(bool(flag)))
        lks.append((int(l_val), int(k_val)))
        states.append(state)
    return np.asarray(states[1:], dtype=float), flags, lks


def mat_names(value: Any) -> list[str]:
    arr = np.asarray(value)
    if arr.ndim == 0:
        return [str(arr.item())]
    return [str(x.item() if hasattr(x, "item") else x) for x in arr.reshape(-1)]


def normalize_path_array(value: Any, n_endo: int) -> np.ndarray:
    arr = np.asarray(value, dtype=float)
    if arr.ndim == 1:
        if arr.size == n_endo:
            return arr.reshape(1, n_endo)
        if n_endo and arr.size % n_endo == 0:
            return arr.reshape(-1, n_endo)
        return np.atleast_2d(arr)
    return arr


def load_dynare(path: Path) -> tuple[list[str], np.ndarray, np.ndarray, dict[str, Any]]:
    data = sio.loadmat(path, squeeze_me=True, struct_as_record=False)
    m = data["M_"]
    oo = data["oo_"]
    names = mat_names(m.endo_names)
    piecewise = normalize_path_array(oo.occbin.simul.piecewise, len(names))
    linear = normalize_path_array(oo.occbin.simul.linear, len(names))
    meta = {
        "mat_path": rel(path),
        "mat_sha256": sha256(path),
        "rows": int(piecewise.shape[0]),
        "cols": int(piecewise.shape[1]),
        "finite_piecewise": bool(np.isfinite(piecewise).all()),
        "finite_linear": bool(np.isfinite(linear).all()),
    }
    return names, piecewise, linear, meta


def compare_paths(pyd_names: list[str], pyd_path: np.ndarray, dyn_names: list[str], dyn_path: np.ndarray, label: str, branch_role: str) -> tuple[list[dict[str, Any]], dict[str, dict[str, Any]]]:
    dyn_pos = {name: idx for idx, name in enumerate(dyn_names)}
    rows: list[dict[str, Any]] = []
    by_var: dict[str, dict[str, Any]] = {}
    horizon = min(pyd_path.shape[0], dyn_path.shape[0])
    for p_idx, name in enumerate(pyd_names):
        if name.endswith("_lag") or name not in dyn_pos:
            continue
        d_idx = dyn_pos[name]
        p = np.asarray(pyd_path[:horizon, p_idx], dtype=float)
        d = np.asarray(dyn_path[:horizon, d_idx], dtype=float)
        diff = p - d
        absdiff = np.abs(diff[np.isfinite(diff)])
        max_abs = float(np.max(absdiff)) if absdiff.size else math.nan
        row = {
            "comparison_label": label,
            "branch_role": branch_role,
            "variable": name,
            "pydsge_index_0based": p_idx,
            "dynare_index_0based": d_idx,
            "horizon": horizon,
            "max_abs_diff": finite_float(max_abs),
            "rms_diff": finite_float(np.sqrt(np.nanmean(diff * diff))),
            "mean_diff": finite_float(np.nanmean(diff)),
            "last_diff": finite_float(diff[-1]),
            "first_diff": finite_float(diff[0]),
            "pydsge_first": finite_float(p[0]),
            "dynare_first": finite_float(d[0]),
            "pydsge_mean": finite_float(np.nanmean(p)),
            "dynare_mean": finite_float(np.nanmean(d)),
            "strict_match_1e_6": bool(math.isfinite(max_abs) and max_abs <= STRICT_TOL),
            "loose_match_1e_2": bool(math.isfinite(max_abs) and max_abs <= LOOSE_TOL),
        }
        rows.append(row)
        by_var[name] = row
    rows.sort(key=lambda row: float(row["max_abs_diff"]) if str(row["max_abs_diff"]) not in {"", "nan", "inf", "-inf"} else -1.0, reverse=True)
    return rows, by_var


def headline_rows(by_label: dict[str, dict[str, dict[str, Any]]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for label, by_var in by_label.items():
        for name in HEADLINES:
            row = by_var.get(name)
            if row is None:
                rows.append({"comparison_label": label, "headline": name, "available": False})
            else:
                out = dict(row)
                out["headline"] = name
                out["available"] = True
                rows.append(out)
    return rows


def branch_summary(label: str, branch_role: str, meta: dict[str, Any], rows: list[dict[str, Any]]) -> dict[str, Any]:
    finite_maxes = [float(row["max_abs_diff"]) for row in rows if str(row["max_abs_diff"]) not in {"", "nan", "inf", "-inf"}]
    return {
        "comparison_label": label,
        "branch_role": branch_role,
        **meta,
        "common_variable_count": len(rows),
        "strict_match_count_1e_6": int(sum(1 for row in rows if row["strict_match_1e_6"])),
        "loose_match_count_1e_2": int(sum(1 for row in rows if row["loose_match_1e_2"])),
        "max_abs_diff_all_common": finite_float(max(finite_maxes)) if finite_maxes else "",
        "median_max_abs_diff_common": finite_float(np.median(finite_maxes)) if finite_maxes else "",
        "primary_gate_candidate": branch_role == "primary_last_passing_prefix",
        "prefix_consistency_gate_pass": bool(branch_role == "primary_last_passing_prefix" and finite_maxes and max(finite_maxes) <= STRICT_TOL),
    }


def write_records(result: dict[str, Any]) -> None:
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    verdict = result.get("verdict", "UNKNOWN")
    if verdict == "D334_PREFIX_CODE_CONSISTENCY_CONFIRMED_FULL_PATH_PERIODIC_BLOCKED":
        bottom = (
            "D334 confirms same-surface pydsge and lag-aware Dynare/OccBin agree on the last "
            "standard non-periodic prefix. The remaining full-path issue is therefore narrowed "
            "to Dynare's periodic-regime boundary / accepted OBC treatment, not primitive "
            "parameter or shock scaling."
        )
    elif verdict == "D334_PREFIX_APPROX_CONSISTENCY_STRICT_EXACTNESS_OPEN":
        bottom = (
            "D334 finds that same-surface pydsge and lag-aware Dynare/OccBin agree "
            "closely on the last standard non-periodic prefix: all common variables "
            "pass the loose 1e-2 gate, but the strict 1e-6 exactness gate remains "
            "open. The remaining prefix issue is a small strict residual, not a "
            "large code mismatch."
        )
    elif verdict == "D334_PREFIX_CODE_CONSISTENCY_MISMATCH":
        bottom = (
            "D334 finds a material pydsge-vs-Dynare mismatch even on the last passing lag-aware "
            "same-surface prefix, so code consistency remains blocked before the full OBC boundary."
        )
    else:
        bottom = f"D334 ended with `{verdict}`; see result JSON for exact evidence."
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D334 Phase Result: Same-Surface Prefix Path Consistency",
                "",
                f"Verdict: `{verdict}`",
                "",
                bottom,
                "",
                f"pydsge simulation: `{rel(SIM_TSV)}`.",
                f"Branch summary: `{rel(BRANCH_TSV)}`.",
                f"Path comparison: `{rel(COMPARE_TSV)}`.",
                f"Headline comparison: `{rel(HEADLINE_TSV)}`.",
                f"Initial-condition contrast: `{rel(INITIAL_TSV)}`.",
                f"Classification: `{rel(CLASS_TSV)}`.",
                "",
                "Nonclaims: no final BGS replication, no exact full-path OBC validation, no paper-error claim, no posterior/convergence claim, no structural QE/CBL effect-size validation, and no promotion of `periodic_solution=true` as the final implementation.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout: D334\n\n" + bottom + "\n", encoding="utf-8")
    NODE_CARD.write_text("# D334 Node 001: Same-Surface Prefix Path Consistency\n\n" f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n", encoding="utf-8")


def main() -> int:
    started = time.time()
    for path in [RUN / "mplconfig", RUN / "numba_cache", NODE_DIR]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D334",
        "objective": "same-surface prefix path consistency",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "platform": platform.platform(),
        "strict_tol": STRICT_TOL,
        "loose_tol": LOOSE_TOL,
        "nonclaims": [
            "no_final_bgs_replication",
            "no_exact_full_path_obc_validation",
            "no_paper_error_claim",
            "no_posterior_convergence_claim",
            "no_structural_effect_size_validation",
            "no_periodic_solution_promotion",
        ],
    }
    try:
        required = [PLAN, D286_RUNNER, D286_NPZ, D333_RESULT, D333_LAG_H101, D333_ZERO_H103, D333_LAG_PERIODIC_H185, D333_ZERO_PERIODIC_H185]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result.update({"verdict": "D334_BLOCKED_MISSING_INPUTS", "missing_inputs": missing, "blocker": "missing required inputs"})
            return 1

        mod, init, resid, _pars = setup_model()
        pyd_path, flags, lks = simulate_pydsge(mod, init, resid)
        pyd_names = [str(x) for x in mod.vv]
        sim_summary = [
            {
                "label": "d286_pydsge_active_lambda_simulation",
                "rows": pyd_path.shape[0],
                "cols": pyd_path.shape[1],
                "finite": bool(np.isfinite(pyd_path).all()),
                "flag_sum": int(sum(flags)),
                "flag_count": int(sum(1 for value in flags if value)),
                "unique_lk_count": len(set(lks)),
                "max_abs_path": finite_float(np.nanmax(np.abs(pyd_path))),
            }
        ]
        write_tsv(SIM_TSV, sim_summary, ["label", "rows", "cols", "finite", "flag_sum", "flag_count", "unique_lk_count", "max_abs_path"])
        if not bool(sim_summary[0]["finite"]):
            result.update({"verdict": "D334_BLOCKED_PYDSGE_NONFINITE", "blocker": "pydsge simulation returned nonfinite path"})
            return 1

        branch_specs = {
            "lag_aware_h101_base": ("primary_last_passing_prefix", D333_LAG_H101),
            "zero_h103_base": ("initial_condition_contrast", D333_ZERO_H103),
            "lag_aware_h185_periodic_true": ("diagnostic_periodic_true_full_path", D333_LAG_PERIODIC_H185),
            "zero_h185_periodic_true": ("diagnostic_periodic_true_full_path", D333_ZERO_PERIODIC_H185),
        }
        comparisons: list[dict[str, Any]] = []
        summaries: list[dict[str, Any]] = []
        by_label: dict[str, dict[str, dict[str, Any]]] = {}
        initial_rows: list[dict[str, Any]] = []
        for label, (role, mat_path) in branch_specs.items():
            dyn_names, piecewise, _linear, meta = load_dynare(mat_path)
            if not bool(meta["finite_piecewise"]):
                result.update({"verdict": "D334_BLOCKED_DYNARE_NONFINITE", "blocker": f"Dynare branch {label} returned nonfinite path", "branch": label})
                return 1
            rows, by_var = compare_paths(pyd_names, pyd_path, dyn_names, piecewise, label, role)
            comparisons.extend(rows)
            by_label[label] = by_var
            summaries.append(branch_summary(label, role, meta, rows))
            for name in HEADLINES:
                if name in by_var and role in {"primary_last_passing_prefix", "initial_condition_contrast"}:
                    initial_rows.append(
                        {
                            "comparison_label": label,
                            "branch_role": role,
                            "variable": name,
                            "first_diff": by_var[name]["first_diff"],
                            "pydsge_first": by_var[name]["pydsge_first"],
                            "dynare_first": by_var[name]["dynare_first"],
                            "interpretation": "same_initial_condition_expected" if role == "primary_last_passing_prefix" else "different_initial_condition_expected",
                        }
                    )
        write_tsv(COMPARE_TSV, comparisons, ["comparison_label", "branch_role", "variable", "pydsge_index_0based", "dynare_index_0based", "horizon", "max_abs_diff", "rms_diff", "mean_diff", "last_diff", "first_diff", "pydsge_first", "dynare_first", "pydsge_mean", "dynare_mean", "strict_match_1e_6", "loose_match_1e_2"])
        write_tsv(HEADLINE_TSV, headline_rows(by_label), ["comparison_label", "headline", "available", "branch_role", "variable", "pydsge_index_0based", "dynare_index_0based", "horizon", "max_abs_diff", "rms_diff", "mean_diff", "last_diff", "first_diff", "pydsge_first", "dynare_first", "pydsge_mean", "dynare_mean", "strict_match_1e_6", "loose_match_1e_2"])
        write_tsv(BRANCH_TSV, summaries, ["comparison_label", "branch_role", "mat_path", "mat_sha256", "rows", "cols", "finite_piecewise", "finite_linear", "common_variable_count", "strict_match_count_1e_6", "loose_match_count_1e_2", "max_abs_diff_all_common", "median_max_abs_diff_common", "primary_gate_candidate", "prefix_consistency_gate_pass"])
        write_tsv(INITIAL_TSV, initial_rows, ["comparison_label", "branch_role", "variable", "first_diff", "pydsge_first", "dynare_first", "interpretation"])

        primary = next(row for row in summaries if row["comparison_label"] == "lag_aware_h101_base")
        common_ok = int(primary["common_variable_count"]) >= 70
        prefix_pass = bool(primary["prefix_consistency_gate_pass"])
        periodic_rows = [row for row in summaries if row["branch_role"] == "diagnostic_periodic_true_full_path"]
        periodic_all_strict = all(str(row["max_abs_diff_all_common"]) not in {"", "nan", "inf", "-inf"} and float(row["max_abs_diff_all_common"]) <= STRICT_TOL for row in periodic_rows)
        primary_loose = str(primary["max_abs_diff_all_common"]) not in {"", "nan", "inf", "-inf"} and float(primary["max_abs_diff_all_common"]) <= LOOSE_TOL
        if not common_ok:
            verdict = "D334_BLOCKED_COMMON_VARIABLE_COVERAGE_TOO_THIN"
            blocker = "fewer than 70 common pydsge/Dynare variables in the primary branch"
            rc = 1
        elif prefix_pass:
            verdict = "D334_PREFIX_CODE_CONSISTENCY_CONFIRMED_FULL_PATH_PERIODIC_BLOCKED"
            blocker = "full standard Dynare path remains blocked by periodic-regime convergence, but last passing same-surface prefix matches pydsge"
            rc = 0
        elif primary_loose:
            verdict = "D334_PREFIX_APPROX_CONSISTENCY_STRICT_EXACTNESS_OPEN"
            blocker = "primary lag-aware h101 prefix passes loose 1e-2 consistency but fails strict 1e-6 exactness"
            rc = 0
        else:
            verdict = "D334_PREFIX_CODE_CONSISTENCY_MISMATCH"
            blocker = "same-surface lag-aware h101 prefix differs materially between pydsge and Dynare"
            rc = 0
        class_rows = [
            {"check": "primary_common_variable_coverage", "status": "PASS" if common_ok else "FAIL", "evidence": f"count={primary['common_variable_count']}"},
            {"check": "primary_lag_aware_h101_strict_match", "status": "PASS" if prefix_pass else "FAIL", "evidence": f"max_abs={primary['max_abs_diff_all_common']}"},
            {"check": "primary_lag_aware_h101_loose_match", "status": "PASS" if primary_loose else "FAIL", "evidence": f"max_abs={primary['max_abs_diff_all_common']}"},
            {"check": "zero_init_is_contrast_only", "status": "PASS", "evidence": "zero branch is not the same-initial-condition comparator"},
            {"check": "periodic_true_full_path_recorded", "status": "PASS" if periodic_rows else "FAIL", "evidence": json.dumps(periodic_rows, default=json_default)},
            {"check": "periodic_true_not_promoted", "status": "PASS", "evidence": "periodic_solution=true is diagnostic only"},
        ]
        write_tsv(CLASS_TSV, class_rows, ["check", "status", "evidence"])
        result.update(
            {
                "verdict": verdict,
                "blocker": blocker,
                "pydsge_simulation_summary": sim_summary[0],
                "primary_branch_summary": primary,
                "periodic_true_all_strict_match": bool(periodic_all_strict),
                "branch_summaries": summaries,
                "simulation_tsv": rel(SIM_TSV),
                "branch_tsv": rel(BRANCH_TSV),
                "comparison_tsv": rel(COMPARE_TSV),
                "headline_tsv": rel(HEADLINE_TSV),
                "initial_tsv": rel(INITIAL_TSV),
                "classification_tsv": rel(CLASS_TSV),
                "run_seconds": round(time.time() - started, 3),
            }
        )
        return rc
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D334_RUNTIME_EXCEPTION"
        result["blocker"] = f"{type(exc).__name__}:{exc}"
        result["run_seconds"] = round(time.time() - started, 3)
        raise
    finally:
        result.setdefault("run_seconds", round(time.time() - started, 3))
        MANIFEST_JSON.write_text(json.dumps({"phase": "D334", "git_commit": result.get("git_commit"), "plan": rel(PLAN), "python_executable": sys.executable, "python_prefix": sys.prefix, "platform": platform.platform()}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_records(result)


if __name__ == "__main__":
    raise SystemExit(main())
