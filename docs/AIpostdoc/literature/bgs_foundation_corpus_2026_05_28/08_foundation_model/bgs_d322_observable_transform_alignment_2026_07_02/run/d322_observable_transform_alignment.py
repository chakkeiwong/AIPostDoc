#!/usr/bin/env python3
"""D322 pydsge observable-transform alignment diagnostic."""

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

PLAN = ROOT / "docs/plans/bgs_d322_observable_transform_alignment_plan_2026_07_02.md"
D286 = BASE / "bgs_d286_active_lambda_fresh_extraction_obc_gate_2026_07_01"
D286_RUNNER = D286 / "run/d286_active_lambda_fresh_extraction_obc_gate.py"
D286_NPZ = D286 / "run/output/d286_active_lambda_mode_fresh_active_lambda_epsd.npz"
D319 = BASE / "bgs_d319_exactness_bound_nonzero_init_occbin_preflight_2026_07_02"
D319_EXACT_MAT = D319 / "run/generated_mods/d319_nonzero_exact_name/Output/d319_base_zero_init_source_results.mat"
D319_LAG_MAT = D319 / "run/generated_mods/d319_nonzero_lag_aware/Output/d319_base_zero_init_source_results.mat"
D321 = BASE / "bgs_d321_alias_covered_same_path_comparison_2026_07_02"
D321_COMPARE = D321 / "run/d321_path_comparison.tsv"
D321_RESULT = D321 / "run/d321_alias_covered_same_path_comparison_result.json"

RESULT_JSON = RUN / "d322_observable_transform_alignment_result.json"
MANIFEST_JSON = RUN / "d322_run_manifest.json"
OBS_TSV = RUN / "d322_observable_path_comparison.tsv"
RAW_OFFSET_TSV = RUN / "d322_raw_variable_offset_diagnostics.tsv"
SIM_TSV = RUN / "d322_simulation_and_observable_summary.tsv"
PHASE_RESULT = PKG / "d322_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d322.md"
NODE_CARD = NODE_DIR / "d322_node_001_observable_transform_alignment.md"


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
    d286 = load_module(D286_RUNNER, "d322_d286")
    mod, _loaded, _names, _raw = d286.setup_active_lambda_nonlinear()
    z = np.load(D286_NPZ)
    pars = np.asarray(z["pars"], dtype=float)
    init = np.asarray(z["init"], dtype=float)
    resid = np.asarray(z["resid"], dtype=float)
    mod.set_par(pars[0], l_max=3, k_max=16)
    return mod, init, resid, pars


def simulate_pydsge(mod: Any, init: np.ndarray, resid: np.ndarray) -> tuple[np.ndarray, list[int]]:
    states = [np.asarray(init[0], dtype=float).copy()]
    flags: list[int] = []
    for eps_t in np.asarray(resid[0], dtype=float):
        state, _lk, flag = mod.t_func(states[-1], eps_t, return_k=True, linear=False)
        state = np.asarray(state, dtype=float)
        flags.append(int(flag) if isinstance(flag, (np.integer, int, bool, np.bool_)) else int(bool(flag)))
        states.append(state)
    return np.asarray(states[1:], dtype=float), flags


def mat_names(value: Any) -> list[str]:
    arr = np.asarray(value)
    if arr.ndim == 0:
        return [str(arr.item())]
    return [str(x.item() if hasattr(x, "item") else x) for x in arr.reshape(-1)]


def load_dynare(path: Path) -> tuple[list[str], np.ndarray]:
    data = sio.loadmat(path, squeeze_me=True, struct_as_record=False)
    names = mat_names(data["M_"].endo_names)
    piecewise = np.asarray(data["oo_"].occbin.simul.piecewise, dtype=float)
    return names, piecewise


def compare_named(label: str, left_names: list[str], left: np.ndarray, right_names: list[str], right: np.ndarray) -> list[dict[str, Any]]:
    right_pos = {name: idx for idx, name in enumerate(right_names)}
    horizon = min(left.shape[0], right.shape[0])
    rows: list[dict[str, Any]] = []
    for l_idx, name in enumerate(left_names):
        if name not in right_pos:
            continue
        r_idx = right_pos[name]
        diff = np.asarray(left[:horizon, l_idx], dtype=float) - np.asarray(right[:horizon, r_idx], dtype=float)
        centered = diff - np.nanmean(diff)
        absdiff = np.abs(diff[np.isfinite(diff)])
        abscentered = np.abs(centered[np.isfinite(centered)])
        rows.append(
            {
                "comparison_label": label,
                "variable": name,
                "horizon": horizon,
                "pydsge_mean": finite_float(np.nanmean(left[:horizon, l_idx])),
                "dynare_mean": finite_float(np.nanmean(right[:horizon, r_idx])),
                "mean_diff": finite_float(np.nanmean(diff)),
                "max_abs_diff": finite_float(np.max(absdiff)) if absdiff.size else "",
                "rms_diff": finite_float(np.sqrt(np.nanmean(diff * diff))),
                "max_abs_centered_diff": finite_float(np.max(abscentered)) if abscentered.size else "",
                "rms_centered_diff": finite_float(np.sqrt(np.nanmean(centered * centered))),
                "strict_match_1e_6": bool(absdiff.size and np.max(absdiff) <= 1e-6),
                "loose_match_1e_2": bool(absdiff.size and np.max(absdiff) <= 1e-2),
                "centered_loose_match_1e_2": bool(abscentered.size and np.max(abscentered) <= 1e-2),
            }
        )
    rows.sort(key=lambda row: float(row["max_abs_diff"]) if str(row["max_abs_diff"]) not in {"", "nan", "inf", "-inf"} else -1.0, reverse=True)
    return rows


def raw_offset_rows() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    if not D321_COMPARE.exists():
        return rows
    with D321_COMPARE.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            try:
                max_abs = float(row["max_abs_diff"])
                mean_diff = float(row["mean_diff"])
            except Exception:
                continue
            # A lower bound proxy: if the path difference were a pure constant,
            # subtracting mean_diff would remove it. D321 did not preserve the
            # full series, so D322 records only branch/variable candidates for a
            # follow-up full centered comparison if needed.
            rows.append(
                {
                    "comparison_label": row["comparison_label"],
                    "variable": row["variable"],
                    "max_abs_diff": max_abs,
                    "mean_diff": mean_diff,
                    "abs_mean_over_max_abs": finite_float(abs(mean_diff) / max_abs) if max_abs else "",
                    "offset_dominant_candidate": bool(max_abs > 0 and abs(mean_diff) / max_abs >= 0.75),
                }
            )
    rows.sort(key=lambda row: float(row["abs_mean_over_max_abs"]) if str(row["abs_mean_over_max_abs"]) not in {"", "nan", "inf", "-inf"} else -1.0, reverse=True)
    return rows


def write_records(result: dict[str, Any]) -> None:
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    verdict = result.get("verdict", "UNKNOWN")
    if verdict == "D322_OBSERVABLE_TRANSFORM_ALIGNMENT_MATERIAL_MISMATCH":
        bottom = (
            "D322 used pydsge's observable transform, but the transformed observable paths still "
            "do not match D319 Dynare/OccBin paths closely enough. The comparator blocker remains, "
            "now focused on source-object, shock-unit, or solver-timing alignment rather than the "
            "raw-state coordinate mistake alone."
        )
    elif verdict == "D322_OBSERVABLE_TRANSFORM_ALIGNMENT_REOPENS_APPROX_COMPARATOR":
        bottom = (
            "D322 finds that pydsge observable-transform paths match Dynare observables under the "
            "declared loose tolerance, reopening an accepted-approximation comparator route."
        )
    else:
        bottom = f"D322 ended with `{verdict}`; see result JSON for the exact blocker."
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D322 Phase Result: Observable Transform Alignment",
                "",
                f"Verdict: `{verdict}`",
                "",
                bottom,
                "",
                f"Observable comparison: `{rel(OBS_TSV)}`.",
                f"Raw offset diagnostics: `{rel(RAW_OFFSET_TSV)}`.",
                f"Simulation summary: `{rel(SIM_TSV)}`.",
                "",
                "Nonclaims: no final BGS replication, no paper-error claim, no structural QE/CBL effect-size validation, no proof of general pydsge-Dynare OBC equivalence, and no posterior/convergence claim.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout: D322\n\n" + bottom + "\n", encoding="utf-8")
    NODE_CARD.write_text(
        "# D322 Node 001: Observable Transform Alignment\n\n"
        f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in [RUN / "mplconfig", RUN / "numba_cache", NODE_DIR]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D322",
        "objective": "pydsge observable-transform alignment against Dynare paths",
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
        required = [PLAN, D286_RUNNER, D286_NPZ, D319_EXACT_MAT, D319_LAG_MAT, D321_RESULT]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result["verdict"] = "D322_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            return 1
        mod, init, resid, _pars = setup_model()
        pyd_path, flags = simulate_pydsge(mod, init, resid)
        obs = np.asarray(mod.o_func(pyd_path), dtype=float)
        obs_names = [str(x) for x in mod.observables]
        sim_rows = [
            {
                "label": "pydsge_state_and_observable_paths",
                "state_rows": pyd_path.shape[0],
                "state_cols": pyd_path.shape[1],
                "obs_rows": obs.shape[0],
                "obs_cols": obs.shape[1],
                "state_finite": bool(np.isfinite(pyd_path).all()),
                "obs_finite": bool(np.isfinite(obs).all()),
                "flag_sum": int(sum(flags)),
                "flag_count": int(sum(1 for value in flags if value)),
                "observables": ",".join(obs_names),
            }
        ]
        write_tsv(SIM_TSV, sim_rows, ["label", "state_rows", "state_cols", "obs_rows", "obs_cols", "state_finite", "obs_finite", "flag_sum", "flag_count", "observables"])
        if not bool(sim_rows[0]["state_finite"]) or not bool(sim_rows[0]["obs_finite"]):
            result["verdict"] = "D322_BLOCKED_NONFINITE_PYDSGE_PATH_OR_OBSERVABLES"
            result["blocker"] = "pydsge state path or observable transform returned nonfinite values"
            return 1

        obs_rows: list[dict[str, Any]] = []
        branch_meta: dict[str, Any] = {}
        for label, mat_path in {
            "dynare_nonzero_exact_name_piecewise": D319_EXACT_MAT,
            "dynare_nonzero_lag_aware_piecewise": D319_LAG_MAT,
        }.items():
            dyn_names, dyn_path = load_dynare(mat_path)
            rows = compare_named(label, obs_names, obs, dyn_names, dyn_path)
            obs_rows.extend(rows)
            finite_maxes = [float(row["max_abs_diff"]) for row in rows if str(row["max_abs_diff"]) not in {"", "nan", "inf", "-inf"}]
            finite_centered = [float(row["max_abs_centered_diff"]) for row in rows if str(row["max_abs_centered_diff"]) not in {"", "nan", "inf", "-inf"}]
            branch_meta[label] = {
                "mat": rel(mat_path),
                "mat_sha256": sha256(mat_path),
                "observable_overlap_count": len(rows),
                "max_abs_diff_all_overlap": finite_float(max(finite_maxes)) if finite_maxes else "",
                "median_max_abs_diff_overlap": finite_float(np.median(finite_maxes)) if finite_maxes else "",
                "max_abs_centered_diff_all_overlap": finite_float(max(finite_centered)) if finite_centered else "",
                "loose_match_count_1e_2": int(sum(1 for row in rows if row["loose_match_1e_2"])),
                "centered_loose_match_count_1e_2": int(sum(1 for row in rows if row["centered_loose_match_1e_2"])),
            }
        write_tsv(OBS_TSV, obs_rows, ["comparison_label", "variable", "horizon", "pydsge_mean", "dynare_mean", "mean_diff", "max_abs_diff", "rms_diff", "max_abs_centered_diff", "rms_centered_diff", "strict_match_1e_6", "loose_match_1e_2", "centered_loose_match_1e_2"])

        offsets = raw_offset_rows()
        write_tsv(RAW_OFFSET_TSV, offsets, ["comparison_label", "variable", "max_abs_diff", "mean_diff", "abs_mean_over_max_abs", "offset_dominant_candidate"])

        overlap_ok = any(meta["observable_overlap_count"] > 0 for meta in branch_meta.values())
        exact_close = any(str(meta["max_abs_diff_all_overlap"]) not in {"", "nan", "inf", "-inf"} and float(meta["max_abs_diff_all_overlap"]) <= 1e-6 for meta in branch_meta.values())
        approx_close = any(str(meta["max_abs_diff_all_overlap"]) not in {"", "nan", "inf", "-inf"} and float(meta["max_abs_diff_all_overlap"]) <= 1e-2 for meta in branch_meta.values())
        centered_close = any(str(meta["max_abs_centered_diff_all_overlap"]) not in {"", "nan", "inf", "-inf"} and float(meta["max_abs_centered_diff_all_overlap"]) <= 1e-2 for meta in branch_meta.values())
        if not overlap_ok:
            verdict = "D322_BLOCKED_NO_OBSERVABLE_OVERLAP"
            blocker = "pydsge observables do not overlap with Dynare endogenous names"
            rc = 1
        elif exact_close:
            verdict = "D322_OBSERVABLE_TRANSFORM_ALIGNMENT_REOPENS_EXACT_COMPARATOR"
            blocker = ""
            rc = 0
        elif approx_close:
            verdict = "D322_OBSERVABLE_TRANSFORM_ALIGNMENT_REOPENS_APPROX_COMPARATOR"
            blocker = ""
            rc = 0
        elif centered_close:
            verdict = "D322_OBSERVABLE_TRANSFORM_ALIGNMENT_LEVEL_OFFSET_BLOCKED"
            blocker = "observable dynamics align after demeaning but level/constant mapping remains blocked"
            rc = 0
        else:
            verdict = "D322_OBSERVABLE_TRANSFORM_ALIGNMENT_MATERIAL_MISMATCH"
            blocker = "observable transform does not remove material pydsge-Dynare path mismatch"
            rc = 0
        result.update(
            {
                "verdict": verdict,
                "blocker": blocker,
                "simulation_summary": sim_rows[0],
                "branch_meta": branch_meta,
                "observable_overlap_ok": bool(overlap_ok),
                "exact_close_any_branch_1e_6": bool(exact_close),
                "approx_close_any_branch_1e_2": bool(approx_close),
                "centered_close_any_branch_1e_2": bool(centered_close),
                "offset_dominant_candidate_count": int(sum(1 for row in offsets if row["offset_dominant_candidate"])),
                "obs_tsv": rel(OBS_TSV),
                "raw_offset_tsv": rel(RAW_OFFSET_TSV),
                "sim_tsv": rel(SIM_TSV),
                "run_seconds": round(time.time() - started, 3),
            }
        )
        return rc
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D322_RUNTIME_EXCEPTION"
        result["blocker"] = f"{type(exc).__name__}:{exc}"
        result["run_seconds"] = round(time.time() - started, 3)
        raise
    finally:
        result.setdefault("run_seconds", round(time.time() - started, 3))
        MANIFEST_JSON.write_text(
            json.dumps(
                {
                    "phase": "D322",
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
