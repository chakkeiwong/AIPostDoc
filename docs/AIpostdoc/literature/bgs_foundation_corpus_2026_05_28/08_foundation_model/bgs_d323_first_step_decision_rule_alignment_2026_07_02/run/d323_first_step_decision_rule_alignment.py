#!/usr/bin/env python3
"""D323 first-step decision-rule alignment diagnostic."""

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

PLAN = ROOT / "docs/plans/bgs_d323_first_step_decision_rule_alignment_plan_2026_07_02.md"
D286 = BASE / "bgs_d286_active_lambda_fresh_extraction_obc_gate_2026_07_01"
D286_RUNNER = D286 / "run/d286_active_lambda_fresh_extraction_obc_gate.py"
D286_NPZ = D286 / "run/output/d286_active_lambda_mode_fresh_active_lambda_epsd.npz"
D319 = BASE / "bgs_d319_exactness_bound_nonzero_init_occbin_preflight_2026_07_02"
D319_EXACT_MAT = D319 / "run/generated_mods/d319_nonzero_exact_name/Output/d319_base_zero_init_source_results.mat"
D319_LAG_MAT = D319 / "run/generated_mods/d319_nonzero_lag_aware/Output/d319_base_zero_init_source_results.mat"
D322 = BASE / "bgs_d322_observable_transform_alignment_2026_07_02"
D322_RESULT = D322 / "run/d322_observable_transform_alignment_result.json"

RESULT_JSON = RUN / "d323_first_step_decision_rule_alignment_result.json"
MANIFEST_JSON = RUN / "d323_run_manifest.json"
INTERNAL_TSV = RUN / "d323_dynare_internal_first_step_reconstruction.tsv"
RAW_TSV = RUN / "d323_pydsge_dynare_first_step_raw_comparison.tsv"
OBS_TSV = RUN / "d323_pydsge_dynare_first_step_observable_comparison.tsv"
PHASE_RESULT = PKG / "d323_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d323.md"
NODE_CARD = NODE_DIR / "d323_node_001_first_step_decision_rule_alignment.md"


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
    d286 = load_module(D286_RUNNER, "d323_d286")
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
        "names": mat_names(m.endo_names),
        "exo_names": mat_names(m.exo_names),
        "piecewise": np.asarray(oo.occbin.simul.piecewise, dtype=float),
        "linear": np.asarray(oo.occbin.simul.linear, dtype=float),
        "ghx": np.asarray(oo.dr.ghx, dtype=float),
        "ghu": np.asarray(oo.dr.ghu, dtype=float),
        "ys": np.asarray(oo.dr.ys, dtype=float).reshape(-1),
        "order_var": np.asarray(oo.dr.order_var, dtype=int).reshape(-1) - 1,
        "inv_order_var": np.asarray(oo.dr.inv_order_var, dtype=int).reshape(-1) - 1,
        "state_var": np.asarray(oo.dr.state_var, dtype=int).reshape(-1) - 1,
        "endo_init": np.asarray(opts.occbin.simul.endo_init, dtype=float).reshape(-1),
        "first_shock": np.asarray(opts.occbin.simul.SHOCKS, dtype=float)[0].reshape(-1),
    }


def dynare_reconstruct_first(branch: dict[str, Any]) -> np.ndarray:
    nvars = branch["ghx"].shape[0]
    p = np.zeros((nvars, nvars), dtype=float)
    p[np.ix_(branch["order_var"], branch["state_var"])] = branch["ghx"]
    q = branch["ghu"][branch["inv_order_var"], :]
    return p @ branch["endo_init"] + q @ branch["first_shock"]


def first_step_pydsge(mod: Any, init: np.ndarray, resid: np.ndarray) -> tuple[np.ndarray, np.ndarray, int]:
    state, _lk, flag = mod.t_func(init[0], resid[0, 0], return_k=True, linear=False)
    obs = np.asarray(mod.o_func(np.asarray(state, dtype=float).reshape(1, -1))[0], dtype=float)
    return np.asarray(state, dtype=float), obs, int(flag) if isinstance(flag, (np.integer, int, bool, np.bool_)) else int(bool(flag))


def compare_vectors(label: str, left_names: list[str], left: np.ndarray, right_names: list[str], right: np.ndarray) -> list[dict[str, Any]]:
    rpos = {name: idx for idx, name in enumerate(right_names)}
    rows: list[dict[str, Any]] = []
    for lidx, name in enumerate(left_names):
        if name.endswith("_lag") or name not in rpos:
            continue
        ridx = rpos[name]
        diff = float(left[lidx]) - float(right[ridx])
        rows.append(
            {
                "comparison_label": label,
                "variable": name,
                "pydsge_value": finite_float(left[lidx]),
                "dynare_value": finite_float(right[ridx]),
                "diff": finite_float(diff),
                "abs_diff": finite_float(abs(diff)),
            }
        )
    rows.sort(key=lambda row: float(row["abs_diff"]) if str(row["abs_diff"]) not in {"", "nan", "inf", "-inf"} else -1.0, reverse=True)
    return rows


def write_records(result: dict[str, Any]) -> None:
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    verdict = result.get("verdict", "UNKNOWN")
    if verdict == "D323_FIRST_STEP_CROSS_ENGINE_OBJECT_MISMATCH":
        bottom = (
            "D323 shows Dynare is internally consistent with its first-step decision-rule reconstruction "
            "after adding `oo_.dr.ys`/observable constants, "
            "but pydsge and Dynare disagree materially already at the first step. The remaining comparator "
            "blocker is therefore a same-object/state-shock-unit/timing mismatch, not a long-horizon accumulation artifact."
        )
    else:
        bottom = f"D323 ended with `{verdict}`; see result JSON for the exact blocker."
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D323 Phase Result: First-Step Decision-Rule Alignment",
                "",
                f"Verdict: `{verdict}`",
                "",
                bottom,
                "",
                f"Dynare internal reconstruction: `{rel(INTERNAL_TSV)}`.",
                f"Raw first-step comparison: `{rel(RAW_TSV)}`.",
                f"Observable first-step comparison: `{rel(OBS_TSV)}`.",
                "",
                "Nonclaims: no final BGS replication, no paper-error claim, no structural QE/CBL effect-size validation, and no posterior/convergence claim.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout: D323\n\n" + bottom + "\n", encoding="utf-8")
    NODE_CARD.write_text(
        "# D323 Node 001: First-Step Decision-Rule Alignment\n\n"
        f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in [RUN / "mplconfig", RUN / "numba_cache", NODE_DIR]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D323",
        "objective": "first-step pydsge/Dynare decision-rule alignment",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "platform": platform.platform(),
        "nonclaims": ["no_final_bgs_replication", "no_paper_error_claim", "no_structural_qe_cbl_effect_size_validation", "no_posterior_convergence_claim"],
    }
    try:
        required = [PLAN, D286_RUNNER, D286_NPZ, D319_EXACT_MAT, D319_LAG_MAT, D322_RESULT]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result["verdict"] = "D323_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            return 1
        mod, init, resid, _pars = setup_model()
        pyd_first, pyd_obs_first, pyd_flag = first_step_pydsge(mod, init, resid)
        pyd_names = [str(x) for x in mod.vv]
        obs_names = [str(x) for x in mod.observables]
        internal_rows: list[dict[str, Any]] = []
        raw_rows: list[dict[str, Any]] = []
        obs_rows: list[dict[str, Any]] = []
        meta: dict[str, Any] = {}
        for label, mat_path in {
            "dynare_nonzero_exact_name": D319_EXACT_MAT,
            "dynare_nonzero_lag_aware": D319_LAG_MAT,
        }.items():
            branch = load_branch(mat_path)
            recon = dynare_reconstruct_first(branch)
            recon_level = recon + branch["ys"]
            saved_linear_first = branch["linear"][0]
            saved_piecewise_first = branch["piecewise"][0]
            rec_dev_diff = recon - saved_linear_first
            rec_level_diff = recon_level - saved_linear_first
            lin_piece_diff = saved_linear_first - saved_piecewise_first
            internal_rows.append(
                {
                    "branch": label,
                    "mat": rel(mat_path),
                    "first_shock_norm": finite_float(np.linalg.norm(branch["first_shock"])),
                    "endo_init_norm": finite_float(np.linalg.norm(branch["endo_init"])),
                    "saved_linear_first_norm": finite_float(np.linalg.norm(saved_linear_first)),
                    "reconstructed_first_norm": finite_float(np.linalg.norm(recon)),
                    "reconstructed_plus_ys_first_norm": finite_float(np.linalg.norm(recon_level)),
                    "max_abs_reconstruction_deviation_minus_saved_linear": finite_float(np.nanmax(np.abs(rec_dev_diff))),
                    "rms_reconstruction_deviation_minus_saved_linear": finite_float(np.sqrt(np.nanmean(rec_dev_diff * rec_dev_diff))),
                    "max_abs_reconstruction_plus_ys_minus_saved_linear": finite_float(np.nanmax(np.abs(rec_level_diff))),
                    "rms_reconstruction_plus_ys_minus_saved_linear": finite_float(np.sqrt(np.nanmean(rec_level_diff * rec_level_diff))),
                    "max_abs_saved_linear_minus_piecewise": finite_float(np.nanmax(np.abs(lin_piece_diff))),
                    "rms_saved_linear_minus_piecewise": finite_float(np.sqrt(np.nanmean(lin_piece_diff * lin_piece_diff))),
                }
            )
            rr = compare_vectors(label, pyd_names, pyd_first, branch["names"], saved_piecewise_first)
            oo = compare_vectors(label, obs_names, pyd_obs_first, branch["names"], saved_piecewise_first)
            raw_rows.extend(rr)
            obs_rows.extend(oo)
            meta[label] = {
                "mat": rel(mat_path),
                "mat_sha256": sha256(mat_path),
                "raw_common_count": len(rr),
                "obs_common_count": len(oo),
                "raw_first_max_abs_diff": finite_float(max(float(row["abs_diff"]) for row in rr)) if rr else "",
                "obs_first_max_abs_diff": finite_float(max(float(row["abs_diff"]) for row in oo)) if oo else "",
                "dynare_internal_max_abs_deviation_reconstruction_error": internal_rows[-1]["max_abs_reconstruction_deviation_minus_saved_linear"],
                "dynare_internal_max_abs_level_reconstruction_error": internal_rows[-1]["max_abs_reconstruction_plus_ys_minus_saved_linear"],
                "dynare_linear_piecewise_first_max_abs_diff": internal_rows[-1]["max_abs_saved_linear_minus_piecewise"],
            }
        write_tsv(INTERNAL_TSV, internal_rows, ["branch", "mat", "first_shock_norm", "endo_init_norm", "saved_linear_first_norm", "reconstructed_first_norm", "reconstructed_plus_ys_first_norm", "max_abs_reconstruction_deviation_minus_saved_linear", "rms_reconstruction_deviation_minus_saved_linear", "max_abs_reconstruction_plus_ys_minus_saved_linear", "rms_reconstruction_plus_ys_minus_saved_linear", "max_abs_saved_linear_minus_piecewise", "rms_saved_linear_minus_piecewise"])
        write_tsv(RAW_TSV, raw_rows, ["comparison_label", "variable", "pydsge_value", "dynare_value", "diff", "abs_diff"])
        write_tsv(OBS_TSV, obs_rows, ["comparison_label", "variable", "pydsge_value", "dynare_value", "diff", "abs_diff"])

        dynare_internal_ok = all(float(row["max_abs_reconstruction_plus_ys_minus_saved_linear"]) <= 1e-8 for row in internal_rows)
        cross_engine_first_close = any(str(v["obs_first_max_abs_diff"]) not in {"", "nan", "inf", "-inf"} and float(v["obs_first_max_abs_diff"]) <= 1e-2 for v in meta.values())
        if dynare_internal_ok and not cross_engine_first_close:
            verdict = "D323_FIRST_STEP_CROSS_ENGINE_OBJECT_MISMATCH"
            blocker = "Dynare first step is internally reconstructed, but pydsge-Dynare first-step paths materially differ"
            rc = 0
        elif dynare_internal_ok and cross_engine_first_close:
            verdict = "D323_FIRST_STEP_ALIGNMENT_REOPENED"
            blocker = ""
            rc = 0
        else:
            verdict = "D323_DYNARE_INTERNAL_RECONSTRUCTION_MISMATCH"
            blocker = "Dynare saved first linear row does not match reconstructed decision-rule first row"
            rc = 0
        result.update(
            {
                "verdict": verdict,
                "blocker": blocker,
                "pydsge_first_step_flag": int(pyd_flag),
                "d286_first_shock_norm": finite_float(np.linalg.norm(resid[0, 0])),
                "d286_init_norm": finite_float(np.linalg.norm(init[0])),
                "dynare_internal_reconstruction_ok": bool(dynare_internal_ok),
                "cross_engine_first_step_observable_close_any_branch_1e_2": bool(cross_engine_first_close),
                "branch_meta": meta,
                "internal_tsv": rel(INTERNAL_TSV),
                "raw_tsv": rel(RAW_TSV),
                "obs_tsv": rel(OBS_TSV),
                "run_seconds": round(time.time() - started, 3),
            }
        )
        return rc
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D323_RUNTIME_EXCEPTION"
        result["blocker"] = f"{type(exc).__name__}:{exc}"
        result["run_seconds"] = round(time.time() - started, 3)
        raise
    finally:
        result.setdefault("run_seconds", round(time.time() - started, 3))
        MANIFEST_JSON.write_text(json.dumps({"phase": "D323", "git_commit": result.get("git_commit"), "plan": rel(PLAN), "python_executable": sys.executable, "python_prefix": sys.prefix, "platform": platform.platform()}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_records(result)


if __name__ == "__main__":
    raise SystemExit(main())
