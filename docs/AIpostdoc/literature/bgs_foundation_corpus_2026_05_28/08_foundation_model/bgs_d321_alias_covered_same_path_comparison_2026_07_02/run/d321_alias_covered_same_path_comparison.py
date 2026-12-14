#!/usr/bin/env python3
"""D321 alias-covered pydsge-vs-Dynare path comparison."""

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

PLAN = ROOT / "docs/plans/bgs_d321_alias_covered_same_path_comparison_plan_2026_07_02.md"
D286 = BASE / "bgs_d286_active_lambda_fresh_extraction_obc_gate_2026_07_01"
D286_RUNNER = D286 / "run/d286_active_lambda_fresh_extraction_obc_gate.py"
D286_NPZ = D286 / "run/output/d286_active_lambda_mode_fresh_active_lambda_epsd.npz"
D319 = BASE / "bgs_d319_exactness_bound_nonzero_init_occbin_preflight_2026_07_02"
D319_RESULT = D319 / "run/d319_exactness_bound_nonzero_init_occbin_preflight_result.json"
D319_GENERATED = D319 / "run/generated_mods"
D319_EXACT_MAT = D319_GENERATED / "d319_nonzero_exact_name/Output/d319_base_zero_init_source_results.mat"
D319_LAG_MAT = D319_GENERATED / "d319_nonzero_lag_aware/Output/d319_base_zero_init_source_results.mat"
D319_ZERO_MAT = D319_GENERATED / "d319_zero_init_source/Output/d319_base_zero_init_source_results.mat"
D320 = BASE / "bgs_d320_pydsge_lag_state_timing_semantics_2026_07_02"
D320_STATE = D320 / "run/d320_pydsge_state_semantics.tsv"
D320_RESULT = D320 / "run/d320_pydsge_lag_state_timing_semantics_result.json"

RESULT_JSON = RUN / "d321_alias_covered_same_path_comparison_result.json"
MANIFEST_JSON = RUN / "d321_run_manifest.json"
ALIAS_TSV = RUN / "d321_alias_coverage.tsv"
SIM_TSV = RUN / "d321_pydsge_simulation_summary.tsv"
COMPARE_TSV = RUN / "d321_path_comparison.tsv"
HEADLINE_TSV = RUN / "d321_headline_path_comparison.tsv"
PHASE_RESULT = PKG / "d321_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d321.md"
NODE_CARD = NODE_DIR / "d321_node_001_alias_covered_same_path_comparison.md"

UNRESOLVED_LAGS = ["w_lag", "c_r_lag", "i_lag", "Pi_lag", "i_f_lag", "cf_r_lag"]
HEADLINES = ["y", "c", "i", "Pi", "rn", "r", "GDP", "Cons", "Inv", "Infl", "GZSpread", "CBL"]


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
    d286 = load_module(D286_RUNNER, "d321_d286")
    mod, _loaded, _names, _raw = d286.setup_active_lambda_nonlinear()
    z = np.load(D286_NPZ)
    pars = np.asarray(z["pars"], dtype=float)
    init = np.asarray(z["init"], dtype=float)
    resid = np.asarray(z["resid"], dtype=float)
    mod.set_par(pars[0], l_max=3, k_max=16)
    return mod, init, resid, pars


def bool_value(text: str) -> bool:
    return str(text).strip().lower() in {"true", "1", "yes"}


def alias_rows() -> tuple[list[dict[str, Any]], bool]:
    rows: list[dict[str, Any]] = []
    if not D320_STATE.exists():
        return rows, False
    with D320_STATE.open("r", encoding="utf-8", newline="") as handle:
        state_rows = list(csv.DictReader(handle, delimiter="\t"))
    by_name = {row["pydsge_name"]: row for row in state_rows}
    ok = True
    for lag in UNRESOLVED_LAGS:
        row = by_name.get(lag, {})
        parent = row.get("parent_variable", "")
        try:
            init_delta = float(row.get("init_value", "nan")) - float(row.get("parent_init_value", "nan"))
        except Exception:
            init_delta = math.nan
        alias_ok = (
            bool(row)
            and bool_value(row.get("in_svv", ""))
            and bool_value(row.get("in_transition_input_slice", ""))
            and parent
            and math.isfinite(init_delta)
            and abs(init_delta) <= 1e-8
        )
        ok = ok and alias_ok
        rows.append(
            {
                "lag_state": lag,
                "parent_variable": parent,
                "in_svv": row.get("in_svv", ""),
                "in_transition_input_slice": row.get("in_transition_input_slice", ""),
                "init_value": row.get("init_value", ""),
                "parent_init_value": row.get("parent_init_value", ""),
                "init_minus_parent": finite_float(init_delta),
                "alias_coverage_ok": bool(alias_ok),
                "alias_rule": "pydsge_generated_svv_lag_parent_equal_at_initial_state",
            }
        )
    return rows, ok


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


def mat_struct_array_to_names(value: Any) -> list[str]:
    arr = np.asarray(value)
    if arr.ndim == 0:
        return [str(arr.item())]
    return [str(x.item() if hasattr(x, "item") else x) for x in arr.reshape(-1)]


def load_dynare(path: Path) -> tuple[list[str], np.ndarray, np.ndarray]:
    data = sio.loadmat(path, squeeze_me=True, struct_as_record=False)
    m = data["M_"]
    oo = data["oo_"]
    names = mat_struct_array_to_names(m.endo_names)
    piecewise = np.asarray(oo.occbin.simul.piecewise, dtype=float)
    linear = np.asarray(oo.occbin.simul.linear, dtype=float)
    return names, piecewise, linear


def compare_paths(pyd_names: list[str], pyd_path: np.ndarray, dyn_names: list[str], dyn_path: np.ndarray, label: str) -> tuple[list[dict[str, Any]], dict[str, dict[str, Any]]]:
    dyn_pos = {name: idx for idx, name in enumerate(dyn_names)}
    rows: list[dict[str, Any]] = []
    by_var: dict[str, dict[str, Any]] = {}
    horizon = min(pyd_path.shape[0], dyn_path.shape[0])
    for p_idx, name in enumerate(pyd_names):
        if name.endswith("_lag") or name not in dyn_pos:
            continue
        d_idx = dyn_pos[name]
        diff = np.asarray(pyd_path[:horizon, p_idx], dtype=float) - np.asarray(dyn_path[:horizon, d_idx], dtype=float)
        absdiff = np.abs(diff[np.isfinite(diff)])
        row = {
            "comparison_label": label,
            "variable": name,
            "pydsge_index_0based": p_idx,
            "dynare_index_0based": d_idx,
            "horizon": horizon,
            "max_abs_diff": finite_float(np.max(absdiff)) if absdiff.size else "",
            "rms_diff": finite_float(np.sqrt(np.nanmean(diff * diff))),
            "mean_diff": finite_float(np.nanmean(diff)),
            "last_diff": finite_float(diff[-1]),
            "pydsge_mean": finite_float(np.nanmean(pyd_path[:horizon, p_idx])),
            "dynare_mean": finite_float(np.nanmean(dyn_path[:horizon, d_idx])),
            "strict_match_1e_6": bool(absdiff.size and np.max(absdiff) <= 1e-6),
            "loose_match_1e_2": bool(absdiff.size and np.max(absdiff) <= 1e-2),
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


def write_records(result: dict[str, Any]) -> None:
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    verdict = result.get("verdict", "UNKNOWN")
    if verdict == "D321_ALIAS_COVERED_PATH_COMPARISON_MATERIAL_MISMATCH":
        bottom = (
            "D321 accepts alias coverage for the six pydsge-generated `_lag` states, but the pydsge "
            "and Dynare/OccBin paths still differ materially on common variables. The exact same-object "
            "gate remains blocked, now narrowed away from initial alias coverage and toward timing, "
            "scaling, or algorithm/source-object mismatch."
        )
    elif verdict == "D321_ALIAS_COVERED_PATH_COMPARISON_APPROX_REOPENED":
        bottom = (
            "D321 finds alias coverage and close pydsge-Dynare path agreement under the declared loose "
            "tolerance, reopening an accepted-approximation comparator route but not a final replication claim."
        )
    else:
        bottom = f"D321 ended with `{verdict}`; see result JSON for the exact blocker."
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D321 Phase Result: Alias-Covered Same-Path Comparison",
                "",
                f"Verdict: `{verdict}`",
                "",
                bottom,
                "",
                f"Alias coverage: `{rel(ALIAS_TSV)}`.",
                f"pydsge simulation summary: `{rel(SIM_TSV)}`.",
                f"Path comparison: `{rel(COMPARE_TSV)}`.",
                f"Headline comparison: `{rel(HEADLINE_TSV)}`.",
                "",
                "Nonclaims: no final BGS replication, no paper-error claim, no structural QE/CBL effect-size validation, no proof of general pydsge-Dynare OBC equivalence, and no posterior/convergence claim.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout: D321\n\n" + bottom + "\n", encoding="utf-8")
    NODE_CARD.write_text(
        "# D321 Node 001: Alias-Covered Same-Path Comparison\n\n"
        f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in [RUN / "mplconfig", RUN / "numba_cache", NODE_DIR]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D321",
        "objective": "alias-covered pydsge-vs-Dynare path comparison",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "platform": platform.platform(),
        "nonclaims": [
            "no_final_bgs_replication",
            "no_paper_error_claim",
            "no_structural_qe_cbl_effect_size_validation",
            "no_general_pydsge_dynare_obc_equivalence",
            "no_posterior_convergence_claim",
        ],
    }
    try:
        required = [PLAN, D286_RUNNER, D286_NPZ, D319_RESULT, D319_EXACT_MAT, D319_LAG_MAT, D319_ZERO_MAT, D320_STATE, D320_RESULT]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result["verdict"] = "D321_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            return 1
        aliases, alias_ok = alias_rows()
        write_tsv(ALIAS_TSV, aliases, ["lag_state", "parent_variable", "in_svv", "in_transition_input_slice", "init_value", "parent_init_value", "init_minus_parent", "alias_coverage_ok", "alias_rule"])
        if not alias_ok:
            result["verdict"] = "D321_ALIAS_COVERAGE_BLOCKED"
            result["blocker"] = "at least one unresolved pydsge lag state failed alias coverage"
            return 1

        mod, init, resid, _pars = setup_model()
        pyd_path, flags, lks = simulate_pydsge(mod, init, resid)
        pyd_names = [str(x) for x in mod.vv]
        sim_summary = [
            {
                "label": "d286_pydsge_simulation",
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
            result["verdict"] = "D321_BLOCKED_PYDSGE_NONFINITE"
            result["blocker"] = "pydsge simulation returned nonfinite path"
            return 1

        comparisons: list[dict[str, Any]] = []
        by_label: dict[str, dict[str, dict[str, Any]]] = {}
        branch_paths = {
            "dynare_nonzero_exact_name_piecewise": D319_EXACT_MAT,
            "dynare_nonzero_lag_aware_piecewise": D319_LAG_MAT,
        }
        branch_meta: dict[str, Any] = {}
        for label, mat_path in branch_paths.items():
            dyn_names, piecewise, linear = load_dynare(mat_path)
            rows, by_var = compare_paths(pyd_names, pyd_path, dyn_names, piecewise, label)
            comparisons.extend(rows)
            by_label[label] = by_var
            finite_maxes = [float(row["max_abs_diff"]) for row in rows if str(row["max_abs_diff"]) not in {"", "nan", "inf", "-inf"}]
            branch_meta[label] = {
                "mat": rel(mat_path),
                "mat_sha256": sha256(mat_path),
                "dynare_rows": int(piecewise.shape[0]),
                "dynare_cols": int(piecewise.shape[1]),
                "common_variable_count": len(rows),
                "strict_match_count_1e_6": int(sum(1 for row in rows if row["strict_match_1e_6"])),
                "loose_match_count_1e_2": int(sum(1 for row in rows if row["loose_match_1e_2"])),
                "max_abs_diff_all_common": finite_float(max(finite_maxes)) if finite_maxes else "",
                "median_max_abs_diff_common": finite_float(np.median(finite_maxes)) if finite_maxes else "",
            }
        write_tsv(COMPARE_TSV, comparisons, ["comparison_label", "variable", "pydsge_index_0based", "dynare_index_0based", "horizon", "max_abs_diff", "rms_diff", "mean_diff", "last_diff", "pydsge_mean", "dynare_mean", "strict_match_1e_6", "loose_match_1e_2"])
        headlines = headline_rows(by_label)
        write_tsv(HEADLINE_TSV, headlines, ["comparison_label", "headline", "available", "variable", "pydsge_index_0based", "dynare_index_0based", "horizon", "max_abs_diff", "rms_diff", "mean_diff", "last_diff", "pydsge_mean", "dynare_mean", "strict_match_1e_6", "loose_match_1e_2"])

        common_ok = all(meta["common_variable_count"] >= 70 for meta in branch_meta.values())
        exact_close = any(float(meta["max_abs_diff_all_common"]) <= 1e-6 for meta in branch_meta.values() if str(meta["max_abs_diff_all_common"]) not in {"", "nan", "inf", "-inf"})
        approx_close = any(float(meta["max_abs_diff_all_common"]) <= 1e-2 for meta in branch_meta.values() if str(meta["max_abs_diff_all_common"]) not in {"", "nan", "inf", "-inf"})
        if not common_ok:
            verdict = "D321_BLOCKED_COMMON_VARIABLE_COVERAGE_TOO_THIN"
            blocker = "fewer than 70 common pydsge/Dynare variables in at least one branch"
            rc = 1
        elif exact_close:
            verdict = "D321_ALIAS_COVERED_PATH_COMPARISON_EXACT_REOPENED"
            blocker = ""
            rc = 0
        elif approx_close:
            verdict = "D321_ALIAS_COVERED_PATH_COMPARISON_APPROX_REOPENED"
            blocker = ""
            rc = 0
        else:
            verdict = "D321_ALIAS_COVERED_PATH_COMPARISON_MATERIAL_MISMATCH"
            blocker = "alias coverage passes, but pydsge and Dynare paths materially differ on common variables"
            rc = 0
        result.update(
            {
                "verdict": verdict,
                "blocker": blocker,
                "alias_coverage_ok": bool(alias_ok),
                "pydsge_simulation_summary": sim_summary[0],
                "branch_meta": branch_meta,
                "common_variable_coverage_ok": bool(common_ok),
                "exact_close_any_branch_1e_6": bool(exact_close),
                "approx_close_any_branch_1e_2": bool(approx_close),
                "alias_tsv": rel(ALIAS_TSV),
                "simulation_tsv": rel(SIM_TSV),
                "comparison_tsv": rel(COMPARE_TSV),
                "headline_tsv": rel(HEADLINE_TSV),
                "run_seconds": round(time.time() - started, 3),
            }
        )
        return rc
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D321_RUNTIME_EXCEPTION"
        result["blocker"] = f"{type(exc).__name__}:{exc}"
        result["run_seconds"] = round(time.time() - started, 3)
        raise
    finally:
        result.setdefault("run_seconds", round(time.time() - started, 3))
        MANIFEST_JSON.write_text(
            json.dumps(
                {
                    "phase": "D321",
                    "git_commit": result.get("git_commit"),
                    "plan": rel(PLAN),
                    "python_executable": sys.executable,
                    "python_prefix": sys.prefix,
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
