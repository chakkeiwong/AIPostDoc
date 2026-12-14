#!/usr/bin/env python3
"""D149 B16 extraction reproducibility and source-faithful preflight."""

from __future__ import annotations

import argparse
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


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
OUTPUT = RUN / "output"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
SRC = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"

D91 = FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26"
D132 = FOUNDATION / "bgs_d132_b16_full_shock_long_replicate_protocol_2026_06_27"
D144 = FOUNDATION / "bgs_d144_b16_extracted_simulation_stability_gate_2026_06_29"
D148 = FOUNDATION / "bgs_d148_b16_kalman_extracted_shock_domain_admissibility_audit_2026_06_29"

D91_RUNNER = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D132_RUNNER = D132 / "run/d132_b16_thread_limited_long_replicate.py"
D144_RUNNER = D144 / "run/d144_b16_extracted_simulation_localizer.py"
D144_NPZ = D144 / "run/output/d144_b16_one_draw_extract_simulate_arrays.npz"
D148_RESULT = D148 / "run/d148_b16_kalman_shock_domain_audit_result.json"

PLAN = ROOT / "docs/plans/bgs_d149_b16_extraction_reproducibility_and_source_faithful_preflight_plan_2026_06_29.md"
RESULT_JSON = RUN / "d149_b16_extraction_reproducibility_and_source_faithful_preflight_result.json"
PARAM_STATE_TSV = RUN / "d149_parameter_state_simulation_audit.tsv"
REPRO_TSV = RUN / "d149_kalman_reproducibility_audit.tsv"
SOURCE_TENKF_TSV = RUN / "d149_source_faithful_tenkf_preflight.tsv"
EXCEEDANCE_TSV = RUN / "d149_source_faithful_shock_domain_exceedances.tsv"
PHASE_RESULT = PKG / "d149_phase_result.md"
GAP_LEDGER = PKG / "d149_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d149.md"
NODE_CARD = PKG / "node_cards/d149_node_001_extraction_contract_and_parameter_state.md"

BOUND_SIGMA = 6.0


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def json_default(obj: Any) -> Any:
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.bool_):
        return bool(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    return str(obj)


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def git_commit() -> str:
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return proc.stdout.strip() or "UNKNOWN"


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


def setup_wrapper(*, linear: bool = True) -> tuple[Any, Any, list[str], Any]:
    d132 = load_module(D132_RUNNER, f"d149_d132_{'lin' if linear else 'tenkf'}")
    d91 = d132.load_module(d132.D91_RUNNER, f"d149_d91_{'lin' if linear else 'tenkf'}")
    d110 = d132.load_module(d132.D110_RUNNER, f"d149_d110_{'lin' if linear else 'tenkf'}")
    if linear:
        wrapper, param_names, loaded, raw_mode = d132.setup_wrapper(d91, d110)
    else:
        d91.LOCAL_YAML = d132.B5_YAML
        d91.LOCAL_DATA = d132.B5_DATA
        d91.LOCAL_MODE = d132.B5_MODE
        d91.COMPAT_PATH = RUN / "d149_tenkf_compatibility.tsv"
        d91.COMPAT_ROWS = []
        d91.install_numba_cache_shim()
        d91.install_compat_shims()
        d91.install_pydsge_symbol_shim()
        from emcwrap.tools import get_prior as get_emc_prior
        from pydsge import DSGE

        mod, loaded = d91.setup_model(DSGE)
        # d91.setup_model is the parity/Kalman setup. Recreate filter in the
        # author-default nonlinear branch after data and prior setup are done.
        obs_cov = mod.filter.R.copy()
        mod.prep_estim(N=120, seed=0, verbose=False, linear=False)
        mod.filter.R = obs_cov
        param_names = d91.prior_names(mod)
        raw_mode, _rows, complete, missing = d91.mode_projection(mod, param_names)
        if not complete:
            raise RuntimeError(f"mode projection missing: {missing}")
        _frozen, _log_prior, bptrans, _initv, _bounds = get_emc_prior(mod.prior, verbose=False)
        wrapper = d110.DualSortedRootWrapper(mod=mod, bptrans=bptrans, prior_names=param_names, prior_specs=mod.prior)
    mod = wrapper.mod
    mod.name = "d149_b16_extraction_contract"
    mod.path = str(OUTPUT)
    mod.debug = True
    if hasattr(mod, "pool") and mod.pool is not None:
        try:
            mod.pool.close()
        except Exception:
            pass
    if hasattr(mod, "pool"):
        delattr(mod, "pool")
    return wrapper, mod, list(param_names), loaded


def load_d144_arrays() -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    z = np.load(D144_NPZ)
    return (
        np.asarray(z["raw"], dtype=float),
        np.asarray(z["pars"], dtype=float),
        np.asarray(z["init"], dtype=float),
        np.asarray(z["resid"], dtype=float),
        np.asarray(z["sim"], dtype=float),
        np.asarray(z["sim_flags"]),
    )


def set_par_for_transition(mod: Any, par: np.ndarray | None) -> tuple[bool, str]:
    if par is None:
        return False, "not_requested"
    try:
        mod.set_par(np.asarray(par, dtype=float), l_max=3, k_max=16)
        return True, "OK"
    except TypeError:
        try:
            mod.set_par(np.asarray(par, dtype=float))
            return True, "OK_NO_LK_ARGS"
        except Exception as exc:  # noqa: BLE001
            return False, f"{type(exc).__name__}:{exc}"
    except Exception as exc:  # noqa: BLE001
        return False, f"{type(exc).__name__}:{exc}"


def simulate_manual(
    mod: Any,
    init: np.ndarray,
    resid: np.ndarray,
    state_names: list[str],
    label: str,
    *,
    par: np.ndarray | None = None,
) -> dict[str, Any]:
    set_status, set_message = set_par_for_transition(mod, par)
    started = time.perf_counter()
    states = [np.asarray(init[0], dtype=float).copy()]
    flag_sum = 0
    first_flag_time = -1
    stopped_reason = "completed"
    with np.errstate(all="ignore"):
        for time_idx, eps_t in enumerate(np.asarray(resid[0], dtype=float)):
            state, _lk, flag = mod.t_func(states[-1], eps_t, return_k=True, linear=False)
            state = np.asarray(state, dtype=float)
            flag_int = int(flag) if isinstance(flag, (np.integer, int, bool, np.bool_)) else int(bool(flag))
            flag_sum += flag_int
            if flag_int and first_flag_time < 0:
                first_flag_time = int(time_idx + 1)
            states.append(state)
            if not np.isfinite(state).all():
                stopped_reason = "first_nonfinite"
                break
            if flag_int:
                stopped_reason = "first_flag"
                break
    elapsed = time.perf_counter() - started
    sim = np.asarray(states, dtype=float).reshape(1, len(states), -1)
    finite_vals = sim[np.isfinite(sim)]
    bad = np.argwhere(~np.isfinite(sim))
    if bad.size:
        sample, t, idx = [int(x) for x in bad[0]]
        first_state = state_names[idx] if idx < len(state_names) else f"state_{idx}"
        first_value = sim[sample, t, idx]
    else:
        t, idx, first_state, first_value = -1, -1, "", ""
    return {
        "variant": label,
        "explicit_set_par": bool(par is not None),
        "set_par_ok": bool(set_status),
        "set_par_message": set_message,
        "all_finite": bool(np.isfinite(sim).all()),
        "simulate_flag_sum": int(flag_sum),
        "first_flag_time": first_flag_time,
        "stopped_reason": stopped_reason,
        "simulated_time_points": int(sim.shape[1]),
        "first_nonfinite_time": int(t),
        "first_nonfinite_state_index": int(idx),
        "first_nonfinite_state": first_state,
        "first_nonfinite_value": finite_float(first_value),
        "max_abs_finite": finite_float(np.max(np.abs(finite_vals))) if finite_vals.size else "",
        "n_nonfinite": int((~np.isfinite(sim)).sum()),
        "wall_seconds": round(elapsed, 6),
    }


def clip_by_sigma(resid: np.ndarray, shock_names: list[str], sigma_map: dict[str, float], multiplier: float, shocks_to_clip: set[str] | None = None) -> np.ndarray:
    cand = np.asarray(resid, dtype=float).copy()
    for idx, shock in enumerate(shock_names):
        if shocks_to_clip is not None and shock not in shocks_to_clip:
            continue
        sigma = sigma_map.get(shock, math.nan)
        if math.isfinite(sigma) and sigma > 0:
            bound = multiplier * sigma
            cand[:, :, idx] = np.clip(cand[:, :, idx], -bound, bound)
    return cand


def used_sigma_map(mod: Any, raw: np.ndarray, param_names: list[str], shock_names: list[str]) -> dict[str, float]:
    param_map = {name: float(raw[idx]) for idx, name in enumerate(param_names)}
    q_std = np.sqrt(np.diag(np.asarray(mod.filter.Q, dtype=float)))
    out: dict[str, float] = {}
    for idx, shock in enumerate(shock_names):
        param_name = f"sig_{shock[2:]}" if shock.startswith("e_") else ""
        p_sigma = param_map.get(param_name, math.nan)
        q_sigma = float(q_std[idx]) if idx < len(q_std) else math.nan
        out[shock] = q_sigma if math.isfinite(q_sigma) and q_sigma > 0 else p_sigma
    return out


def exceedance_rows(resid: np.ndarray, shock_names: list[str], sigma_map: dict[str, float], threshold: float = BOUND_SIGMA) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    arr = np.asarray(resid, dtype=float)
    for sample in range(arr.shape[0]):
        for time_idx in range(arr.shape[1]):
            for shock_idx, shock in enumerate(shock_names):
                value = float(arr[sample, time_idx, shock_idx])
                sigma = sigma_map.get(shock, math.nan)
                units = value / sigma if math.isfinite(sigma) and sigma > 0 else math.nan
                if math.isfinite(units) and abs(units) > threshold:
                    rows.append(
                        {
                            "sample": sample,
                            "time_index": time_idx,
                            "shock_index": shock_idx,
                            "shock": shock,
                            "value": value,
                            "used_sigma": finite_float(sigma),
                            "filter_sigma_units": finite_float(units),
                        }
                    )
    return sorted(rows, key=lambda row: abs(float(row["filter_sigma_units"])), reverse=True)


def kalman_repro_rows(wrapper: Any, mod: Any, raw: np.ndarray, saved_pars: np.ndarray, saved_init: np.ndarray, saved_resid: np.ndarray, state_names: list[str], seeds: list[int]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for seed in seeds:
        try:
            np.random.seed(seed)
            started = time.perf_counter()
            epsd = mod.extract(raw.reshape(1, -1), nsamples=1, bound_sigma=BOUND_SIGMA, seed=seed, verbose=False, debug=True)
            elapsed = time.perf_counter() - started
            pars = np.asarray(epsd["pars"], dtype=float)
            init = np.asarray(epsd["init"], dtype=float)
            resid = np.asarray(epsd["resid"], dtype=float)
            sim_row = simulate_manual(mod, init, resid, state_names, f"fresh_kalman_seed_{seed}_explicit_set_par", par=pars[0])
            rows.append(
                {
                    "seed": seed,
                    "extract_status": "OK",
                    "extract_seconds": round(elapsed, 6),
                    "filter_name": getattr(getattr(mod, "filter", None), "name", ""),
                    "extract_flag_sum": int(np.asarray(epsd.get("flags", [])).sum()),
                    "max_abs_pars_diff_vs_saved": finite_float(np.max(np.abs(pars - saved_pars))),
                    "max_abs_init_diff_vs_saved": finite_float(np.max(np.abs(init - saved_init))),
                    "max_abs_resid_diff_vs_saved": finite_float(np.max(np.abs(resid - saved_resid))),
                    "manual_all_finite_explicit_set_par": sim_row["all_finite"],
                    "manual_flag_sum_explicit_set_par": sim_row["simulate_flag_sum"],
                    "manual_stopped_reason": sim_row["stopped_reason"],
                    "manual_first_nonfinite_time": sim_row["first_nonfinite_time"],
                    "manual_first_nonfinite_state": sim_row["first_nonfinite_state"],
                }
            )
        except Exception as exc:  # noqa: BLE001
            rows.append(
                {
                    "seed": seed,
                    "extract_status": f"ERROR:{type(exc).__name__}:{exc}",
                    "extract_seconds": "",
                    "filter_name": getattr(getattr(mod, "filter", None), "name", ""),
                    "extract_flag_sum": "",
                    "max_abs_pars_diff_vs_saved": "",
                    "max_abs_init_diff_vs_saved": "",
                    "max_abs_resid_diff_vs_saved": "",
                    "manual_all_finite_explicit_set_par": "",
                    "manual_flag_sum_explicit_set_par": "",
                    "manual_stopped_reason": "",
                    "manual_first_nonfinite_time": "",
                    "manual_first_nonfinite_state": "",
                }
            )
    return rows


def source_faithful_tenkf_preflight(raw: np.ndarray, max_seconds: int) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    rows: list[dict[str, Any]] = []
    exc_rows: list[dict[str, Any]] = []
    started = time.perf_counter()
    try:
        _wrapper, mod, param_names, loaded = setup_wrapper(linear=False)
        state_names = [str(x) for x in getattr(mod, "vv", [])]
        shock_names = [str(x) for x in getattr(mod, "shocks", [])]
        setup_seconds = time.perf_counter() - started
        if setup_seconds > max_seconds:
            rows.append({"lane": "tenkf_default", "status": "SKIPPED_SETUP_TIME_BUDGET", "setup_seconds": round(setup_seconds, 6)})
            return rows, exc_rows
        extract_started = time.perf_counter()
        epsd = mod.extract(raw.reshape(1, -1), nsamples=1, bound_sigma=BOUND_SIGMA, seed=149, nattemps=1, accept_failure=False, verbose=False, debug=True, maxfev=120, maxiter=120)
        extract_seconds = time.perf_counter() - extract_started
        resid = np.asarray(epsd["resid"], dtype=float)
        init = np.asarray(epsd["init"], dtype=float)
        pars = np.asarray(epsd["pars"], dtype=float)
        sim_row = simulate_manual(mod, init, resid, state_names, "tenkf_default_explicit_set_par", par=pars[0])
        sigma = used_sigma_map(mod, raw, param_names, shock_names)
        exc_rows = exceedance_rows(resid, shock_names, sigma)
        rows.append(
            {
                "lane": "tenkf_default",
                "status": "OK",
                "setup_seconds": round(setup_seconds, 6),
                "extract_seconds": round(extract_seconds, 6),
                "filter_name": getattr(getattr(mod, "filter", None), "name", ""),
                "filter_reduced_form": getattr(getattr(mod, "filter", None), "reduced_form", ""),
                "loaded_shape": json.dumps(list(getattr(loaded, "shape", []))),
                "extract_flag_sum": int(np.asarray(epsd.get("flags", [])).sum()),
                "resid_all_finite": bool(np.isfinite(resid).all()),
                "exceedance_count_gt6": len(exc_rows),
                "top_exceedance_shock": exc_rows[0]["shock"] if exc_rows else "",
                "top_exceedance_units": exc_rows[0]["filter_sigma_units"] if exc_rows else "",
                "manual_all_finite_explicit_set_par": sim_row["all_finite"],
                "manual_flag_sum_explicit_set_par": sim_row["simulate_flag_sum"],
                "manual_stopped_reason": sim_row["stopped_reason"],
                "manual_first_nonfinite_time": sim_row["first_nonfinite_time"],
                "manual_first_nonfinite_state": sim_row["first_nonfinite_state"],
            }
        )
    except Exception as exc:  # noqa: BLE001
        rows.append(
            {
                "lane": "tenkf_default",
                "status": f"ERROR:{type(exc).__name__}:{exc}",
                "setup_seconds": finite_float(time.perf_counter() - started),
                "extract_seconds": "",
                "filter_name": "",
                "filter_reduced_form": "",
                "loaded_shape": "",
                "extract_flag_sum": "",
                "resid_all_finite": "",
                "exceedance_count_gt6": "",
                "top_exceedance_shock": "",
                "top_exceedance_units": "",
                "manual_all_finite_explicit_set_par": "",
                "manual_flag_sum_explicit_set_par": "",
                "manual_stopped_reason": "",
                "manual_first_nonfinite_time": "",
                "manual_first_nonfinite_state": "",
            }
        )
    return rows, exc_rows


def write_records(result: dict[str, Any]) -> None:
    NODE_CARD.parent.mkdir(parents=True, exist_ok=True)
    phase_lines = [
        "# D149 Phase Result: Extraction Reproducibility And Parameter-State Audit",
        "",
        f"Verdict: `{result.get('verdict')}`",
        "",
        result.get("interpretation", ""),
        "",
        "Evidence:",
        f"- Parameter-state simulation audit: `{rel(PARAM_STATE_TSV)}`.",
        f"- Kalman reproducibility audit: `{rel(REPRO_TSV)}`.",
        f"- Source-faithful TEnKF preflight: `{rel(SOURCE_TENKF_TSV)}`.",
        "",
        "Nonclaims:",
        "- no final shock-extraction policy",
        "- no independent counterfactual replication",
        "- no posterior validity claim",
        "- no committee readiness",
        "- no paper-error claim",
        "",
        "Next nodes:",
        *(f"- {item}" for item in result.get("next_nodes", [])),
        "",
    ]
    PHASE_RESULT.write_text("\n".join(phase_lines), encoding="utf-8")
    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D149 Gap Ledger Update",
                "",
                "| gap | D149 status | next action |",
                "| --- | --- | --- |",
                "| parameter-state correctness | audited; legacy no-set-par paths demoted if they diverge from explicit-set-par paths | rerun any retained finite candidate under explicit parameter state |",
                "| extraction reproducibility | see D149 Kalman reproducibility table | exact blocker or reproducible branch determines next extraction policy |",
                "| source-faithful extraction | TEnKF/default preflight attempted | if blocked, localize TEnKF/NPAS error; if finite, expand ranked-draw sample |",
                "| counterfactual replication | still blocked unless source-faithful extraction plus corrected simulation pass | no final mask results yet |",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior PI Readout: D149",
                "",
                result.get("interpretation", ""),
                "",
                "The main purpose of this step is quality control. A finite clipped path is not evidence unless the same parameter vector used for extraction is installed before the nonlinear transition loop. D149 records which earlier diagnostics survive that stricter contract.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "\n".join(
            [
                "# D149 Node 001: Extraction Contract And Parameter State",
                "",
                f"Verdict: `{result.get('verdict')}`",
                "",
                result.get("interpretation", ""),
                "",
                "Next nodes:",
                *(f"- {item}" for item in result.get("next_nodes", [])),
                "",
            ]
        ),
        encoding="utf-8",
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--tenkf-time-budget", type=int, default=420)
    args = parser.parse_args()

    started = time.time()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D149",
        "objective": "B16 extraction reproducibility, parameter-state correctness, and source-faithful extraction preflight",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "runtime": vars(args),
        "non_claims": [
            "no_final_shock_extraction_policy",
            "no_independent_counterfactual_replication",
            "no_posterior_validity_claim",
            "no_committee_readiness",
            "no_paper_error_claim",
        ],
    }
    try:
        required = [PLAN, D91_RUNNER, D132_RUNNER, D144_RUNNER, D144_NPZ, D148_RESULT]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result["verdict"] = "D149_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            return 1

        wrapper, mod, param_names, loaded = setup_wrapper(linear=True)
        state_names = [str(x) for x in getattr(mod, "vv", [])]
        shock_names = [str(x) for x in getattr(mod, "shocks", [])]
        raw, pars, init, resid, saved_sim, sim_flags = load_d144_arrays()
        sigma = used_sigma_map(mod, raw, param_names, shock_names)

        candidate_resids = {
            "original": resid.copy(),
            "strict_clip_e_u_to_6_filter_sigma": clip_by_sigma(resid, shock_names, sigma, BOUND_SIGMA, {"e_u"}),
            "strict_clip_all_to_6_filter_sigma": clip_by_sigma(resid, shock_names, sigma, BOUND_SIGMA),
        }
        param_rows: list[dict[str, Any]] = []
        for label, cand in candidate_resids.items():
            legacy_mod = mod
            legacy_row = simulate_manual(legacy_mod, init, cand, state_names, f"{label}_legacy_no_explicit_set_par", par=None)
            corrected_row = simulate_manual(mod, init, cand, state_names, f"{label}_corrected_explicit_set_par", par=pars[0])
            highlevel_match = ""
            if label == "original":
                highlevel_match = str(bool((not np.isfinite(saved_sim).all()) and corrected_row["all_finite"] is False))
            for row in (legacy_row, corrected_row):
                row["candidate"] = label
                row["matches_d144_highlevel_nonfinite_status_for_original"] = highlevel_match
                param_rows.append(row)

        write_tsv(
            PARAM_STATE_TSV,
            param_rows,
            [
                "candidate",
                "variant",
                "explicit_set_par",
                "set_par_ok",
                "set_par_message",
                "all_finite",
                "simulate_flag_sum",
                "first_flag_time",
                "stopped_reason",
                "simulated_time_points",
                "first_nonfinite_time",
                "first_nonfinite_state_index",
                "first_nonfinite_state",
                "first_nonfinite_value",
                "max_abs_finite",
                "n_nonfinite",
                "matches_d144_highlevel_nonfinite_status_for_original",
                "wall_seconds",
            ],
        )

        repro_rows = kalman_repro_rows(wrapper, mod, raw, pars, init, resid, state_names, [144, 148, 149, 0])
        write_tsv(
            REPRO_TSV,
            repro_rows,
            [
                "seed",
                "extract_status",
                "extract_seconds",
                "filter_name",
                "extract_flag_sum",
                "max_abs_pars_diff_vs_saved",
                "max_abs_init_diff_vs_saved",
                "max_abs_resid_diff_vs_saved",
                "manual_all_finite_explicit_set_par",
                "manual_flag_sum_explicit_set_par",
                "manual_stopped_reason",
                "manual_first_nonfinite_time",
                "manual_first_nonfinite_state",
            ],
        )

        tenkf_rows, tenkf_exc = source_faithful_tenkf_preflight(raw, args.tenkf_time_budget)
        write_tsv(
            SOURCE_TENKF_TSV,
            tenkf_rows,
            [
                "lane",
                "status",
                "setup_seconds",
                "extract_seconds",
                "filter_name",
                "filter_reduced_form",
                "loaded_shape",
                "extract_flag_sum",
                "resid_all_finite",
                "exceedance_count_gt6",
                "top_exceedance_shock",
                "top_exceedance_units",
                "manual_all_finite_explicit_set_par",
                "manual_flag_sum_explicit_set_par",
                "manual_stopped_reason",
                "manual_first_nonfinite_time",
                "manual_first_nonfinite_state",
            ],
        )
        if tenkf_exc:
            write_tsv(EXCEEDANCE_TSV, tenkf_exc, ["sample", "time_index", "shock_index", "shock", "value", "used_sigma", "filter_sigma_units"])

        original_corrected = next(row for row in param_rows if row["candidate"] == "original" and row["explicit_set_par"])
        finite_corrected_candidates = [
            row["candidate"]
            for row in param_rows
            if row["explicit_set_par"] and row["candidate"] != "original" and row["all_finite"] and int(row["simulate_flag_sum"]) == 0
        ]
        exact_repro = [
            row
            for row in repro_rows
            if row["extract_status"] == "OK"
            and float(row["max_abs_init_diff_vs_saved"]) == 0.0
            and float(row["max_abs_resid_diff_vs_saved"]) == 0.0
        ]
        tenkf_ok = [
            row
            for row in tenkf_rows
            if row.get("status") == "OK"
            and row.get("manual_all_finite_explicit_set_par") is True
            and int(row.get("manual_flag_sum_explicit_set_par", 9999)) == 0
        ]

        if tenkf_ok:
            verdict = "D149_SOURCE_FAITHFUL_EXTRACTION_PREFLIGHT_NOMINATED_WITH_NONCLAIMS"
            interpretation = (
                "D149 found a source-faithful nonlinear/TEnKF extraction preflight that completes and survives corrected explicit-parameter manual simulation. "
                "This nominates, but does not finalize, the next counterfactual extraction lane."
            )
            next_nodes = [
                "expand the TEnKF/source-faithful extraction audit to a bounded ranked-draw sample",
                "compare TEnKF residual domains against Kalman residual domains",
                "only then run source-style mask counterfactual preflights",
            ]
        else:
            verdict = "D149_EXTRACTION_REPRODUCIBILITY_OR_SOURCE_FAITHFUL_PREFLIGHT_BLOCKED_WITH_EXACT_NEXT_NODES"
            interpretation = (
                "D149 did not establish a publication-grade source-faithful extraction lane. "
                "The corrected parameter-state audit and TEnKF preflight must govern the next debugging step; legacy finite clipped paths remain diagnostic only."
            )
            next_nodes = [
                "localize the TEnKF/NPAS source-faithful extraction failure or nonfinite simulation",
                "rerun any retained Kalman clipped candidate under explicit set_par before reporting it",
                "do not proceed to final counterfactual claims until extraction branch and parameter-state gates pass",
            ]

        result.update(
            {
                "verdict": verdict,
                "interpretation": interpretation,
                "loaded_shape": list(getattr(loaded, "shape", [])),
                "filter_name": getattr(getattr(mod, "filter", None), "name", ""),
                "parameter_state_tsv": rel(PARAM_STATE_TSV),
                "kalman_reproducibility_tsv": rel(REPRO_TSV),
                "source_faithful_tenkf_tsv": rel(SOURCE_TENKF_TSV),
                "source_faithful_exceedance_tsv": rel(EXCEEDANCE_TSV) if tenkf_exc else "not_written",
                "original_corrected_summary": original_corrected,
                "finite_corrected_diagnostic_candidates": sorted(set(finite_corrected_candidates)),
                "kalman_exact_repro_seed_count": len(exact_repro),
                "tenkf_ok_count": len(tenkf_ok),
                "phase_result": rel(PHASE_RESULT),
                "gap_ledger_update": rel(GAP_LEDGER),
                "senior_pi_readout": rel(SENIOR_READOUT),
                "node_card": rel(NODE_CARD),
                "next_nodes": next_nodes,
            }
        )
        write_records(result)
        return 0 if tenkf_ok else 2
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D149_BLOCKED_BY_SCRIPT_ERROR"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        result["next_nodes"] = ["repair D149 script before interpreting extraction-contract evidence"]
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
