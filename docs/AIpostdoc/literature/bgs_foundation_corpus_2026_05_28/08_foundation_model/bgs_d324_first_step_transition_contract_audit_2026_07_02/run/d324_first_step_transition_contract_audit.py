#!/usr/bin/env python3
"""D324 first-step pydsge/Dynare transition-contract audit.

This script is read-only with respect to source model/data/YAML files. It reads
D286, D319, and D323 artifacts and writes a package-local diagnostic matrix.
"""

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

PLAN = ROOT / "docs/plans/bgs_d324_first_step_transition_contract_audit_plan_2026_07_02.md"
D286 = BASE / "bgs_d286_active_lambda_fresh_extraction_obc_gate_2026_07_01"
D286_RUNNER = D286 / "run/d286_active_lambda_fresh_extraction_obc_gate.py"
D286_NPZ = D286 / "run/output/d286_active_lambda_mode_fresh_active_lambda_epsd.npz"
D319 = BASE / "bgs_d319_exactness_bound_nonzero_init_occbin_preflight_2026_07_02"
D319_EXACT_MAT = D319 / "run/generated_mods/d319_nonzero_exact_name/Output/d319_base_zero_init_source_results.mat"
D319_LAG_MAT = D319 / "run/generated_mods/d319_nonzero_lag_aware/Output/d319_base_zero_init_source_results.mat"
D323 = BASE / "bgs_d323_first_step_decision_rule_alignment_2026_07_02"
D323_RESULT = D323 / "run/d323_first_step_decision_rule_alignment_result.json"

RESULT_JSON = RUN / "d324_first_step_transition_contract_audit_result.json"
MANIFEST_JSON = RUN / "d324_run_manifest.json"
TRANSFORM_TSV = RUN / "d324_first_step_transform_residual_matrix.tsv"
HYPOTHESIS_TSV = RUN / "d324_hypothesis_status.tsv"
TOP_RAW_TSV = RUN / "d324_top_raw_first_step_residuals.tsv"
TOP_OBS_TSV = RUN / "d324_top_observable_first_step_residuals.tsv"
STATE_CONTRACT_TSV = RUN / "d324_state_contract.tsv"
SHOCK_CONTRACT_TSV = RUN / "d324_shock_contract.tsv"
PHASE_RESULT = PKG / "d324_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d324.md"
NODE_CARD = NODE_DIR / "d324_node_001_first_step_transition_contract.md"

OBS_TOL = 1e-2
RAW_REOPEN_MAX = 1.0
RAW_REDUCTION_MIN = 0.95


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
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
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


def setup_model() -> tuple[Any, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)
    d286 = load_module(D286_RUNNER, "d324_d286")
    mod, _loaded, _names, raw = d286.setup_active_lambda_nonlinear()
    z = np.load(D286_NPZ)
    pars = np.asarray(z["pars"], dtype=float)
    init = np.asarray(z["init"], dtype=float)
    resid = np.asarray(z["resid"], dtype=float)
    mod.set_par(pars[0], l_max=3, k_max=16)
    return mod, init, resid, pars, np.asarray(raw, dtype=float)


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


def dynare_first(branch: dict[str, Any], endo_init: np.ndarray, shock: np.ndarray, output_form: str) -> np.ndarray:
    nvars = branch["ghx"].shape[0]
    p = np.zeros((nvars, nvars), dtype=float)
    p[np.ix_(branch["order_var"], branch["state_var"])] = branch["ghx"]
    q = branch["ghu"][branch["inv_order_var"], :]
    deviation = p @ np.asarray(endo_init, dtype=float).reshape(-1) + q @ np.asarray(shock, dtype=float).reshape(-1)
    if output_form == "deviation":
        return deviation
    if output_form == "level":
        return deviation + branch["ys"]
    raise ValueError(f"unknown Dynare output form {output_form}")


def call_t_func(mod: Any, state: np.ndarray, shock: np.ndarray, linear: bool) -> tuple[np.ndarray, str, int]:
    out = mod.t_func(np.asarray(state, dtype=float), np.asarray(shock, dtype=float), return_k=True, linear=linear)
    next_state = np.asarray(out[0], dtype=float)
    lk = out[1]
    flag = out[2]
    if isinstance(lk, tuple):
        lk_text = ",".join(str(int(x)) for x in lk)
    else:
        lk_text = str(lk)
    flag_int = int(flag) if isinstance(flag, (np.integer, int, bool, np.bool_)) else int(bool(flag))
    return next_state, lk_text, flag_int


def add_dynare_ys_to_pyd(
    pyd_names: list[str],
    pyd_values: np.ndarray,
    branch_names: list[str],
    ys: np.ndarray,
    sign: float,
) -> np.ndarray:
    out = np.asarray(pyd_values, dtype=float).copy()
    dyn_pos = {name: idx for idx, name in enumerate(branch_names)}
    for idx, name in enumerate(pyd_names):
        if name in dyn_pos:
            out[idx] = out[idx] + sign * float(ys[dyn_pos[name]])
    return out


def compare_named(
    label: str,
    left_names: list[str],
    left: np.ndarray,
    right_names: list[str],
    right: np.ndarray,
    skip_lags: bool = True,
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    right_pos = {name: idx for idx, name in enumerate(right_names)}
    rows: list[dict[str, Any]] = []
    diffs: list[float] = []
    for lidx, name in enumerate(left_names):
        if skip_lags and name.endswith("_lag"):
            continue
        if name not in right_pos:
            continue
        ridx = right_pos[name]
        diff = float(left[lidx]) - float(right[ridx])
        diffs.append(diff)
        rows.append(
            {
                "candidate_label": label,
                "variable": name,
                "left_value": finite_float(left[lidx]),
                "right_value": finite_float(right[ridx]),
                "diff": finite_float(diff),
                "abs_diff": finite_float(abs(diff)),
            }
        )
    rows.sort(key=lambda row: numeric(row["abs_diff"], -1.0), reverse=True)
    arr = np.asarray(diffs, dtype=float)
    abs_arr = np.abs(arr[np.isfinite(arr)])
    top = rows[0] if rows else {}
    summary = {
        "count": int(len(rows)),
        "max_abs": finite_float(np.max(abs_arr)) if abs_arr.size else "",
        "rms": finite_float(np.sqrt(np.nanmean(arr * arr))) if arr.size else "",
        "mean_abs": finite_float(np.nanmean(abs_arr)) if abs_arr.size else "",
        "top_variable": top.get("variable", ""),
        "top_left_value": top.get("left_value", ""),
        "top_right_value": top.get("right_value", ""),
        "top_diff": top.get("diff", ""),
    }
    return summary, rows


def shock_variants(raw_shock: np.ndarray, sigmas: np.ndarray) -> dict[str, np.ndarray]:
    safe_sigma = np.where(np.abs(sigmas) > 1e-12, sigmas, 1.0)
    return {
        "raw": np.asarray(raw_shock, dtype=float),
        "zero": np.zeros_like(raw_shock, dtype=float),
        "times_filter_sigma": np.asarray(raw_shock, dtype=float) * safe_sigma,
        "divide_filter_sigma": np.asarray(raw_shock, dtype=float) / safe_sigma,
    }


def init_variants(branch: dict[str, Any]) -> dict[str, np.ndarray]:
    raw = np.asarray(branch["endo_init"], dtype=float)
    return {
        "raw": raw,
        "raw_minus_dynare_ys": raw - branch["ys"],
        "raw_plus_dynare_ys": raw + branch["ys"],
        "zero": np.zeros_like(raw),
    }


def pyd_vectors(
    mod: Any,
    init0: np.ndarray,
    shock_values: dict[str, np.ndarray],
) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {
        "t0_raw": {
            "state": np.asarray(init0, dtype=float),
            "obs": np.asarray(mod.o_func(np.asarray(init0, dtype=float).reshape(1, -1))[0], dtype=float),
            "shock_label": "none",
            "linear": "none",
            "lk": "",
            "flag": "",
        }
    }
    for shock_label, shock in shock_values.items():
        for linear in [False, True]:
            label = f"t1_{'linear' if linear else 'nonlinear'}_{shock_label}_shock"
            state, lk, flag = call_t_func(mod, init0, shock, linear=linear)
            out[label] = {
                "state": state,
                "obs": np.asarray(mod.o_func(state.reshape(1, -1))[0], dtype=float),
                "shock_label": shock_label,
                "linear": bool(linear),
                "lk": lk,
                "flag": flag,
            }
    return out


def candidate_specs() -> list[dict[str, str]]:
    return [
        {
            "candidate": "current_contract",
            "hypothesis": "baseline",
            "pyd_vector": "t1_nonlinear_raw_shock",
            "pyd_state_variant": "raw",
            "pyd_obs_variant": "raw",
            "dyn_init": "raw",
            "dyn_shock": "raw",
            "dyn_form": "level",
        },
        {
            "candidate": "pyd_linear_current",
            "hypothesis": "pydsge_linear_vs_nonlinear",
            "pyd_vector": "t1_linear_raw_shock",
            "pyd_state_variant": "raw",
            "pyd_obs_variant": "raw",
            "dyn_init": "raw",
            "dyn_shock": "raw",
            "dyn_form": "level",
        },
        {
            "candidate": "pyd_t0_timing",
            "hypothesis": "timing_shift",
            "pyd_vector": "t0_raw",
            "pyd_state_variant": "raw",
            "pyd_obs_variant": "raw",
            "dyn_init": "raw",
            "dyn_shock": "raw",
            "dyn_form": "level",
        },
        {
            "candidate": "dynare_deviation_output",
            "hypothesis": "level_vs_deviation_output",
            "pyd_vector": "t1_nonlinear_raw_shock",
            "pyd_state_variant": "raw",
            "pyd_obs_variant": "raw",
            "dyn_init": "raw",
            "dyn_shock": "raw",
            "dyn_form": "deviation",
        },
        {
            "candidate": "pyd_state_plus_dynare_ys",
            "hypothesis": "pydsge_state_level_convention",
            "pyd_vector": "t1_nonlinear_raw_shock",
            "pyd_state_variant": "plus_ys",
            "pyd_obs_variant": "plus_ys",
            "dyn_init": "raw",
            "dyn_shock": "raw",
            "dyn_form": "level",
        },
        {
            "candidate": "pyd_state_minus_dynare_ys",
            "hypothesis": "pydsge_state_deviation_convention",
            "pyd_vector": "t1_nonlinear_raw_shock",
            "pyd_state_variant": "minus_ys",
            "pyd_obs_variant": "minus_ys",
            "dyn_init": "raw",
            "dyn_shock": "raw",
            "dyn_form": "level",
        },
        {
            "candidate": "dynare_init_minus_ys",
            "hypothesis": "dynare_initial_state_deviation_convention",
            "pyd_vector": "t1_nonlinear_raw_shock",
            "pyd_state_variant": "raw",
            "pyd_obs_variant": "raw",
            "dyn_init": "raw_minus_dynare_ys",
            "dyn_shock": "raw",
            "dyn_form": "level",
        },
        {
            "candidate": "dynare_init_plus_ys",
            "hypothesis": "dynare_initial_state_level_convention",
            "pyd_vector": "t1_nonlinear_raw_shock",
            "pyd_state_variant": "raw",
            "pyd_obs_variant": "raw",
            "dyn_init": "raw_plus_dynare_ys",
            "dyn_shock": "raw",
            "dyn_form": "level",
        },
        {
            "candidate": "zero_shock_both",
            "hypothesis": "shock_contribution",
            "pyd_vector": "t1_nonlinear_zero_shock",
            "pyd_state_variant": "raw",
            "pyd_obs_variant": "raw",
            "dyn_init": "raw",
            "dyn_shock": "zero",
            "dyn_form": "level",
        },
        {
            "candidate": "dynare_shock_times_filter_sigma",
            "hypothesis": "shock_unit_dynare_requires_sigma_scaling",
            "pyd_vector": "t1_nonlinear_raw_shock",
            "pyd_state_variant": "raw",
            "pyd_obs_variant": "raw",
            "dyn_init": "raw",
            "dyn_shock": "times_filter_sigma",
            "dyn_form": "level",
        },
        {
            "candidate": "dynare_shock_divide_filter_sigma",
            "hypothesis": "shock_unit_dynare_requires_standardized_scaling",
            "pyd_vector": "t1_nonlinear_raw_shock",
            "pyd_state_variant": "raw",
            "pyd_obs_variant": "raw",
            "dyn_init": "raw",
            "dyn_shock": "divide_filter_sigma",
            "dyn_form": "level",
        },
        {
            "candidate": "pyd_shock_times_filter_sigma",
            "hypothesis": "shock_unit_pydsge_requires_sigma_scaling",
            "pyd_vector": "t1_nonlinear_times_filter_sigma_shock",
            "pyd_state_variant": "raw",
            "pyd_obs_variant": "raw",
            "dyn_init": "raw",
            "dyn_shock": "raw",
            "dyn_form": "level",
        },
        {
            "candidate": "pyd_shock_divide_filter_sigma",
            "hypothesis": "shock_unit_pydsge_requires_standardized_scaling",
            "pyd_vector": "t1_nonlinear_divide_filter_sigma_shock",
            "pyd_state_variant": "raw",
            "pyd_obs_variant": "raw",
            "dyn_init": "raw",
            "dyn_shock": "raw",
            "dyn_form": "level",
        },
        {
            "candidate": "both_shock_times_filter_sigma",
            "hypothesis": "shock_unit_both_physical_sigma_scaling",
            "pyd_vector": "t1_nonlinear_times_filter_sigma_shock",
            "pyd_state_variant": "raw",
            "pyd_obs_variant": "raw",
            "dyn_init": "raw",
            "dyn_shock": "times_filter_sigma",
            "dyn_form": "level",
        },
        {
            "candidate": "both_shock_divide_filter_sigma",
            "hypothesis": "shock_unit_both_standardized_scaling",
            "pyd_vector": "t1_nonlinear_divide_filter_sigma_shock",
            "pyd_state_variant": "raw",
            "pyd_obs_variant": "raw",
            "dyn_init": "raw",
            "dyn_shock": "divide_filter_sigma",
            "dyn_form": "level",
        },
    ]


def variant_values(
    pyd_names: list[str],
    obs_names: list[str],
    vector: dict[str, Any],
    branch: dict[str, Any],
    state_variant: str,
    obs_variant: str,
) -> tuple[np.ndarray, np.ndarray]:
    state = np.asarray(vector["state"], dtype=float)
    obs = np.asarray(vector["obs"], dtype=float)
    if state_variant == "plus_ys":
        state = add_dynare_ys_to_pyd(pyd_names, state, branch["names"], branch["ys"], 1.0)
    elif state_variant == "minus_ys":
        state = add_dynare_ys_to_pyd(pyd_names, state, branch["names"], branch["ys"], -1.0)
    elif state_variant != "raw":
        raise ValueError(f"unknown pyd state variant {state_variant}")

    if obs_variant == "plus_ys":
        obs = add_dynare_ys_to_pyd(obs_names, obs, branch["names"], branch["ys"], 1.0)
    elif obs_variant == "minus_ys":
        obs = add_dynare_ys_to_pyd(obs_names, obs, branch["names"], branch["ys"], -1.0)
    elif obs_variant != "raw":
        raise ValueError(f"unknown pyd obs variant {obs_variant}")
    return state, obs


def build_state_contract(branch_label: str, branch: dict[str, Any], pyd_names: list[str], init0: np.ndarray) -> list[dict[str, Any]]:
    pyd_pos = {name: idx for idx, name in enumerate(pyd_names)}
    state_set = set(int(idx) for idx in np.asarray(branch["state_var"], dtype=int).reshape(-1))
    rows: list[dict[str, Any]] = []
    for idx, name in enumerate(branch["names"]):
        pidx = pyd_pos.get(name, "")
        pval = float(init0[pidx]) if pidx != "" else math.nan
        rows.append(
            {
                "branch": branch_label,
                "dynare_index_0based": idx,
                "dynare_name": name,
                "is_dynare_state_var": bool(idx in state_set),
                "dynare_endo_init": finite_float(branch["endo_init"][idx]),
                "dynare_ys": finite_float(branch["ys"][idx]),
                "pydsge_index_0based": pidx,
                "pydsge_name": name if pidx != "" else "",
                "pydsge_init": finite_float(pval),
                "endo_init_minus_pydsge_init": finite_float(float(branch["endo_init"][idx]) - pval) if pidx != "" else "",
                "endo_init_minus_ys": finite_float(float(branch["endo_init"][idx]) - float(branch["ys"][idx])),
            }
        )
    return rows


def build_shock_contract(
    branch_label: str,
    branch: dict[str, Any],
    pyd_shocks: list[str],
    raw_shock: np.ndarray,
    sigmas: np.ndarray,
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    dyn_pos = {name: idx for idx, name in enumerate(branch["exo_names"])}
    for idx, shock in enumerate(pyd_shocks):
        didx = dyn_pos.get(shock, "")
        dyn_value = float(branch["first_shock"][didx]) if didx != "" else math.nan
        sigma = float(sigmas[idx]) if idx < len(sigmas) else math.nan
        raw = float(raw_shock[idx])
        rows.append(
            {
                "branch": branch_label,
                "shock": shock,
                "pydsge_index_0based": idx,
                "dynare_index_0based": didx,
                "pydsge_raw_first_shock": finite_float(raw),
                "dynare_first_shock": finite_float(dyn_value),
                "filter_sigma": finite_float(sigma),
                "pyd_minus_dynare_raw": finite_float(raw - dyn_value) if didx != "" else "",
                "pyd_times_sigma": finite_float(raw * sigma) if math.isfinite(sigma) else "",
                "pyd_divide_sigma": finite_float(raw / sigma) if math.isfinite(sigma) and abs(sigma) > 1e-12 else "",
            }
        )
    return rows


def sigmas_for_names(names: list[str], pyd_shocks: list[str], pyd_sigmas: np.ndarray) -> np.ndarray:
    by_name = {name: float(pyd_sigmas[idx]) for idx, name in enumerate(pyd_shocks)}
    return np.asarray([by_name.get(name, 1.0) for name in names], dtype=float)


def write_records(result: dict[str, Any]) -> None:
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    verdict = result.get("verdict", "UNKNOWN")
    best = result.get("best_candidate", {})
    if verdict == "D324_FIRST_STEP_ALIGNMENT_REOPENED":
        bottom = (
            "D324 found a bounded first-step transform that satisfies the declared observable tolerance "
            "and materially reduces raw common-state mismatch. This reopens a follow-up full-path exactness-bound audit; "
            "it does not certify exact OBC or structural QE/CBL effects."
        )
    else:
        bottom = (
            "D324 did not find any tested level/deviation, timing, linear/nonlinear, or filter-sigma shock-unit transform "
            "that aligns the pydsge and Dynare first step. The exact-OBC frontier remains blocked at the first-step "
            "transition-contract layer."
        )
    details = (
        f"Best candidate: `{best.get('candidate_label', '')}` on branch `{best.get('branch', '')}`; "
        f"observable max abs residual `{best.get('obs_max_abs', '')}`; "
        f"raw max abs residual `{best.get('raw_max_abs', '')}`."
    )
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D324 Phase Result: First-Step Transition Contract Audit",
                "",
                f"Verdict: `{verdict}`",
                "",
                bottom,
                "",
                details,
                "",
                f"Transform residual matrix: `{rel(TRANSFORM_TSV)}`.",
                f"Hypothesis status: `{rel(HYPOTHESIS_TSV)}`.",
                f"State contract: `{rel(STATE_CONTRACT_TSV)}`.",
                f"Shock contract: `{rel(SHOCK_CONTRACT_TSV)}`.",
                "",
                "Nonclaims: no final BGS replication, no paper-error claim, no exact OBC validation, no structural QE/CBL effect-size validation, and no posterior/convergence claim.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior-PI Readout: D324",
                "",
                bottom,
                "",
                details,
                "",
                "Interpretation: D324 is a first-step debugging node only. A pass would only reopen the full-path comparator; a block means the next node must inspect the generated state-transition matrices/functions rather than keep trying broad OccBin routes.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "\n".join(
            [
                "# D324 Node 001: First-Step Transition Contract",
                "",
                f"Verdict: `{verdict}`.",
                "",
                f"Evidence: `{rel(RESULT_JSON)}`.",
                "",
            ]
        ),
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in [RUN / "mplconfig", RUN / "numba_cache", NODE_DIR]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D324",
        "objective": "first-step pydsge/Dynare transition-contract audit",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "platform": platform.platform(),
        "thresholds": {
            "obs_tol": OBS_TOL,
            "raw_reopen_max": RAW_REOPEN_MAX,
            "raw_reduction_min": RAW_REDUCTION_MIN,
        },
        "nonclaims": [
            "no_final_bgs_replication",
            "no_paper_error_claim",
            "no_exact_obc_validation",
            "no_structural_qe_cbl_effect_size_validation",
            "no_posterior_convergence_claim",
        ],
    }
    try:
        required = [PLAN, D286_RUNNER, D286_NPZ, D319_EXACT_MAT, D319_LAG_MAT, D323_RESULT]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result["verdict"] = "D324_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            return 1

        mod, init, resid, _pars, _raw = setup_model()
        init0 = np.asarray(init[0], dtype=float)
        raw_shock = np.asarray(resid[0, 0], dtype=float)
        pyd_names = [str(x) for x in mod.vv]
        obs_names = [str(x) for x in mod.observables]
        pyd_shocks = [str(x) for x in mod.shocks]
        sigmas = np.sqrt(np.diag(np.asarray(mod.filter.Q, dtype=float)))
        shock_values = shock_variants(raw_shock, sigmas)
        pyd = pyd_vectors(mod, init0, shock_values)

        all_transform_rows: list[dict[str, Any]] = []
        all_top_raw: list[dict[str, Any]] = []
        all_top_obs: list[dict[str, Any]] = []
        all_state_rows: list[dict[str, Any]] = []
        all_shock_rows: list[dict[str, Any]] = []
        branches = {
            "dynare_nonzero_exact_name": load_branch(D319_EXACT_MAT),
            "dynare_nonzero_lag_aware": load_branch(D319_LAG_MAT),
        }
        for branch_label, branch in branches.items():
            all_state_rows.extend(build_state_contract(branch_label, branch, pyd_names, init0))
            all_shock_rows.extend(build_shock_contract(branch_label, branch, pyd_shocks, raw_shock, sigmas))
            init_values = init_variants(branch)
            branch_sigmas = sigmas_for_names(branch["exo_names"], pyd_shocks, sigmas)
            branch_shocks = shock_variants(branch["first_shock"], branch_sigmas)
            current_raw_max = math.nan
            current_obs_max = math.nan
            branch_rows: list[dict[str, Any]] = []
            for spec in candidate_specs():
                dyn_vec = dynare_first(
                    branch,
                    init_values[spec["dyn_init"]],
                    branch_shocks[spec["dyn_shock"]],
                    spec["dyn_form"],
                )
                pyd_state, pyd_obs = variant_values(
                    pyd_names,
                    obs_names,
                    pyd[spec["pyd_vector"]],
                    branch,
                    spec["pyd_state_variant"],
                    spec["pyd_obs_variant"],
                )
                candidate_label = f"{branch_label}:{spec['candidate']}"
                raw_summary, raw_rows = compare_named(candidate_label, pyd_names, pyd_state, branch["names"], dyn_vec)
                obs_summary, obs_rows = compare_named(candidate_label, obs_names, pyd_obs, branch["names"], dyn_vec, skip_lags=False)
                if spec["candidate"] == "current_contract":
                    current_raw_max = numeric(raw_summary["max_abs"], math.nan)
                    current_obs_max = numeric(obs_summary["max_abs"], math.nan)
                row = {
                    "branch": branch_label,
                    "candidate": spec["candidate"],
                    "hypothesis": spec["hypothesis"],
                    "pyd_vector": spec["pyd_vector"],
                    "pyd_transition_linear": pyd[spec["pyd_vector"]].get("linear", ""),
                    "pyd_transition_lk": pyd[spec["pyd_vector"]].get("lk", ""),
                    "pyd_transition_flag": pyd[spec["pyd_vector"]].get("flag", ""),
                    "pyd_state_variant": spec["pyd_state_variant"],
                    "pyd_obs_variant": spec["pyd_obs_variant"],
                    "dynare_init_variant": spec["dyn_init"],
                    "dynare_shock_variant": spec["dyn_shock"],
                    "dynare_output_form": spec["dyn_form"],
                    "raw_common_count": raw_summary["count"],
                    "raw_max_abs": raw_summary["max_abs"],
                    "raw_rms": raw_summary["rms"],
                    "raw_top_variable": raw_summary["top_variable"],
                    "raw_top_diff": raw_summary["top_diff"],
                    "obs_common_count": obs_summary["count"],
                    "obs_max_abs": obs_summary["max_abs"],
                    "obs_rms": obs_summary["rms"],
                    "obs_top_variable": obs_summary["top_variable"],
                    "obs_top_diff": obs_summary["top_diff"],
                    "obs_pass_1e_2": bool(numeric(obs_summary["max_abs"]) <= OBS_TOL),
                }
                branch_rows.append(row)
                for top_row in raw_rows[:20]:
                    all_top_raw.append(
                        {
                            "branch": branch_label,
                            "candidate": spec["candidate"],
                            **top_row,
                        }
                    )
                for top_row in obs_rows[:11]:
                    all_top_obs.append(
                        {
                            "branch": branch_label,
                            "candidate": spec["candidate"],
                            **top_row,
                        }
                    )
            for row in branch_rows:
                raw_max = numeric(row["raw_max_abs"], math.nan)
                obs_max = numeric(row["obs_max_abs"], math.nan)
                raw_reduction = (current_raw_max - raw_max) / current_raw_max if math.isfinite(current_raw_max) and current_raw_max > 0 and math.isfinite(raw_max) else math.nan
                obs_reduction = (current_obs_max - obs_max) / current_obs_max if math.isfinite(current_obs_max) and current_obs_max > 0 and math.isfinite(obs_max) else math.nan
                row["raw_reduction_vs_current_fraction"] = finite_float(raw_reduction)
                row["obs_reduction_vs_current_fraction"] = finite_float(obs_reduction)
                row["alignment_reopen_candidate"] = bool(
                    math.isfinite(obs_max)
                    and math.isfinite(raw_max)
                    and math.isfinite(raw_reduction)
                    and obs_max <= OBS_TOL
                    and raw_max <= RAW_REOPEN_MAX
                    and raw_reduction >= RAW_REDUCTION_MIN
                )
                all_transform_rows.append(row)

        fields = [
            "branch",
            "candidate",
            "hypothesis",
            "pyd_vector",
            "pyd_transition_linear",
            "pyd_transition_lk",
            "pyd_transition_flag",
            "pyd_state_variant",
            "pyd_obs_variant",
            "dynare_init_variant",
            "dynare_shock_variant",
            "dynare_output_form",
            "raw_common_count",
            "raw_max_abs",
            "raw_rms",
            "raw_top_variable",
            "raw_top_diff",
            "obs_common_count",
            "obs_max_abs",
            "obs_rms",
            "obs_top_variable",
            "obs_top_diff",
            "obs_pass_1e_2",
            "raw_reduction_vs_current_fraction",
            "obs_reduction_vs_current_fraction",
            "alignment_reopen_candidate",
        ]
        write_tsv(TRANSFORM_TSV, all_transform_rows, fields)
        write_tsv(
            TOP_RAW_TSV,
            all_top_raw,
            ["branch", "candidate", "candidate_label", "variable", "left_value", "right_value", "diff", "abs_diff"],
        )
        write_tsv(
            TOP_OBS_TSV,
            all_top_obs,
            ["branch", "candidate", "candidate_label", "variable", "left_value", "right_value", "diff", "abs_diff"],
        )
        write_tsv(
            STATE_CONTRACT_TSV,
            all_state_rows,
            [
                "branch",
                "dynare_index_0based",
                "dynare_name",
                "is_dynare_state_var",
                "dynare_endo_init",
                "dynare_ys",
                "pydsge_index_0based",
                "pydsge_name",
                "pydsge_init",
                "endo_init_minus_pydsge_init",
                "endo_init_minus_ys",
            ],
        )
        write_tsv(
            SHOCK_CONTRACT_TSV,
            [
                row
                for row in all_shock_rows
            ],
            [
                "branch",
                "shock",
                "pydsge_index_0based",
                "dynare_index_0based",
                "pydsge_raw_first_shock",
                "dynare_first_shock",
                "filter_sigma",
                "pyd_minus_dynare_raw",
                "pyd_times_sigma",
                "pyd_divide_sigma",
            ],
        )

        hypothesis_rows: list[dict[str, Any]] = []
        for hypothesis in sorted({row["hypothesis"] for row in all_transform_rows}):
            subset = [row for row in all_transform_rows if row["hypothesis"] == hypothesis]
            best = min(subset, key=lambda row: (numeric(row["obs_max_abs"]), numeric(row["raw_max_abs"])))
            status = "reopens_alignment" if best["alignment_reopen_candidate"] else "tested_no_alignment"
            if hypothesis == "baseline":
                status = "baseline_mismatch_confirmed"
            hypothesis_rows.append(
                {
                    "hypothesis": hypothesis,
                    "best_branch": best["branch"],
                    "best_candidate": best["candidate"],
                    "status": status,
                    "best_obs_max_abs": best["obs_max_abs"],
                    "best_raw_max_abs": best["raw_max_abs"],
                    "best_obs_reduction_vs_current_fraction": best["obs_reduction_vs_current_fraction"],
                    "best_raw_reduction_vs_current_fraction": best["raw_reduction_vs_current_fraction"],
                    "interpretation": hypothesis_interpretation(hypothesis, status, best),
                }
            )
        write_tsv(
            HYPOTHESIS_TSV,
            hypothesis_rows,
            [
                "hypothesis",
                "best_branch",
                "best_candidate",
                "status",
                "best_obs_max_abs",
                "best_raw_max_abs",
                "best_obs_reduction_vs_current_fraction",
                "best_raw_reduction_vs_current_fraction",
                "interpretation",
            ],
        )

        best_overall = min(all_transform_rows, key=lambda row: (numeric(row["obs_max_abs"]), numeric(row["raw_max_abs"])))
        reopened = any(bool(row["alignment_reopen_candidate"]) for row in all_transform_rows)
        if reopened:
            verdict = "D324_FIRST_STEP_ALIGNMENT_REOPENED"
            blocker = ""
            next_action = "run a bounded full-path exactness-bound audit using the accepted first-step transform"
        else:
            verdict = "D324_FIRST_STEP_TRANSITION_CONTRACT_BLOCKED"
            blocker = (
                "No tested state-level/deviation, timing, linear/nonlinear, or filter-sigma shock-unit transform "
                "aligns pydsge and Dynare at the first step under the declared tolerance"
            )
            next_action = (
                "inspect generated pydsge transition matrices/functions against Dynare ghx/ghu rows for the top "
                "mismatching variables, especially mu, nu_b, nu_k, q, rk, investment, wage, and consumption observables"
            )
        result.update(
            {
                "verdict": verdict,
                "blocker": blocker,
                "next_action": next_action,
                "best_candidate": {
                    "branch": best_overall["branch"],
                    "candidate_label": best_overall["candidate"],
                    "hypothesis": best_overall["hypothesis"],
                    "obs_max_abs": best_overall["obs_max_abs"],
                    "obs_top_variable": best_overall["obs_top_variable"],
                    "raw_max_abs": best_overall["raw_max_abs"],
                    "raw_top_variable": best_overall["raw_top_variable"],
                    "alignment_reopen_candidate": best_overall["alignment_reopen_candidate"],
                },
                "reopen_candidate_count": int(sum(1 for row in all_transform_rows if row["alignment_reopen_candidate"])),
                "transform_tsv": rel(TRANSFORM_TSV),
                "hypothesis_tsv": rel(HYPOTHESIS_TSV),
                "top_raw_tsv": rel(TOP_RAW_TSV),
                "top_obs_tsv": rel(TOP_OBS_TSV),
                "state_contract_tsv": rel(STATE_CONTRACT_TSV),
                "shock_contract_tsv": rel(SHOCK_CONTRACT_TSV),
                "branch_count": len(branches),
                "candidate_count": len(all_transform_rows),
                "run_seconds": round(time.time() - started, 3),
            }
        )
        return 0
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D324_RUNTIME_EXCEPTION"
        result["blocker"] = f"{type(exc).__name__}:{exc}"
        result["run_seconds"] = round(time.time() - started, 3)
        raise
    finally:
        result.setdefault("run_seconds", round(time.time() - started, 3))
        MANIFEST_JSON.write_text(
            json.dumps(
                {
                    "phase": "D324",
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


def hypothesis_interpretation(hypothesis: str, status: str, best: dict[str, Any]) -> str:
    if status == "reopens_alignment":
        return "This hypothesis produced a first-step alignment candidate under the declared D324 threshold."
    if hypothesis == "baseline":
        return "The D323 baseline first-step mismatch is reproduced."
    if hypothesis == "timing_shift":
        return "Comparing Dynare first row with pydsge pre-transition state does not explain the mismatch."
    if hypothesis == "pydsge_linear_vs_nonlinear":
        return "The pydsge linear/nonlinear flag is not the missing first-step contract by itself."
    if "shock_unit" in hypothesis:
        return "Filter-sigma shock rescaling does not align the first step; any shock-unit repair must inspect generated transition coefficients directly."
    if "level" in hypothesis or "deviation" in hypothesis:
        return "Simple steady-state level/deviation transforms do not align the first step."
    if hypothesis == "shock_contribution":
        return "Zeroing both first shocks does not make the engines agree, so the blocker is not only the first shock vector."
    return f"Best candidate {best.get('candidate')} remains outside the declared alignment threshold."


if __name__ == "__main__":
    raise SystemExit(main())
