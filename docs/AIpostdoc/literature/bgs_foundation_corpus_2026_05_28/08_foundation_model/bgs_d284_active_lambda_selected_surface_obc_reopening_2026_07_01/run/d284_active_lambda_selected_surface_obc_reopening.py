#!/usr/bin/env python3
"""D284 active-lambda selected-surface OBC reopening diagnostic."""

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
NODE_DIR = PKG / "node_cards"
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D151 = BASE / "bgs_d151_b16_ranked_source_faithful_extraction_and_mask_preflight_2026_06_29"
D153 = BASE / "bgs_d153_b16_official_mask_obc_flag_localization_2026_06_29"
D157 = BASE / "bgs_d157_b16_exact_obc_comparator_or_approximation_lane_2026_06_29"
D263 = BASE / "bgs_d263_obc_approximation_nonacceptance_certificate_2026_06_30"
D281 = BASE / "bgs_d281_active_lambda_posterior_mechanics_preflight_2026_07_01"
D282 = BASE / "bgs_d282_active_lambda_two_replicate_posterior_diagnostic_2026_07_01"
D283 = BASE / "bgs_d283_active_lambda_surface_of_record_update_2026_07_01"

D151_OUTPUT = D151 / "run/output"
D153_RUNNER = D153 / "run/d153_b16_official_mask_obc_flag_localization.py"
D157_RESULT = D157 / "run/d157_exact_obc_comparator_or_approximation_lane_result.json"
D263_CERT = D263 / "committee_obc_approximation_nonacceptance_certificate.md"
D281_RUNNER = D281 / "run/d281_active_lambda_posterior_mechanics_preflight.py"
D282_RESULT = D282 / "run/d282_active_lambda_two_replicate_posterior_result.json"
D283_RESULT = D283 / "run/d283_active_lambda_surface_of_record_result.json"

PLAN = ROOT / "docs/plans/bgs_d284_active_lambda_selected_surface_obc_reopening_plan_2026_07_01.md"
RESULT_JSON = RUN / "d284_active_lambda_selected_surface_obc_reopening_result.json"
MANIFEST_JSON = RUN / "d284_run_manifest.json"
PARAM_MAP_TSV = RUN / "d284_parameter_mapping.tsv"
SUMMARY_TSV = RUN / "d284_active_lambda_obc_exactness_summary.tsv"
EVENT_TSV = RUN / "d284_active_lambda_obc_event_ledger.tsv"
PATH_DELTA_TSV = RUN / "d284_active_lambda_source_vs_stronger_path_delta.tsv"
PHASE_RESULT = PKG / "d284_phase_result.md"
GAP_LEDGER = PKG / "d284_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d284.md"
NODE_CARD = NODE_DIR / "d284_node_001_active_lambda_selected_surface_obc.md"

HORIZONS = [
    ("source_default_l3_k16", 3, 16),
    ("diagnostic_l4_k32", 4, 32),
    ("stronger_l6_k64", 6, 64),
]
PLOT_VARIABLES = ["y", "c", "i", "excess_return_b", "Pi", "excessreturnkb"]
MATERIAL_PATH_DELTA_THRESHOLD = 0.10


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
    if isinstance(obj, Path):
        return rel(obj)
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


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), check=False, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    return proc.stdout.strip() or "UNKNOWN"


def load_epsd(rank: int) -> dict[str, np.ndarray]:
    path = D151_OUTPUT / f"d151_rank{rank}_default_tenkf_npas_epsd.npz"
    z = np.load(path)
    return {key: np.asarray(z[key]) for key in z.files}


def setup_active_lambda_nonlinear() -> tuple[Any, Any, list[str], np.ndarray]:
    d281 = load_module(D281_RUNNER, "d284_d281")
    d281.prepare_local_inputs()
    mod, loaded, names, raw_mode, _d139a = d281.setup_active_lambda_model()
    obs_cov = mod.filter.R.copy()
    mod.prep_estim(N=120, seed=0, verbose=False, linear=False)
    mod.filter.R = obs_cov
    return mod, loaded, names, np.asarray(raw_mode, dtype=float)


def d151_base_names() -> list[str]:
    return [
        "sig_c",
        "sig_l",
        "tpr_beta",
        "h",
        "phiss",
        "i_p",
        "i_w",
        "alpha",
        "zeta_p",
        "Phi_p",
        "psi",
        "phi_pi",
        "phi_y",
        "phi_dy",
        "phi_sprd",
        "rho",
        "rho_r",
        "rho_p",
        "rho_u",
        "rho_lk",
        "rho_cbl",
        "rootb1",
        "rootb2",
        "rootk1",
        "rootk2",
        "mu_p",
        "mu_w",
        "sig_g",
        "sig_z",
        "sig_r",
        "sig_i",
        "sig_p",
        "sig_w",
        "sig_u",
        "sig_lk",
        "sig_cbl",
        "sig_qe_b",
        "sig_qe_k",
        "kap_tau",
        "pac",
        "LEV",
        "theta",
        "trend",
        "mean_Pi",
        "mean_l",
    ]


def map_45_to_active_46(par45: np.ndarray, active_names: list[str], raw_mode: np.ndarray, rank: int) -> tuple[np.ndarray, list[dict[str, Any]]]:
    base_names = d151_base_names()
    if len(base_names) != len(par45):
        raise RuntimeError(f"expected 45 D151 parameters, got {len(par45)}")
    if active_names.count("lamb_cbl") != 1 or len(active_names) != 46:
        raise RuntimeError(f"unexpected active parameter names: {len(active_names)} names, lamb_cbl count {active_names.count('lamb_cbl')}")
    base_map = {name: float(par45[idx]) for idx, name in enumerate(base_names)}
    active = np.empty(len(active_names), dtype=float)
    rows: list[dict[str, Any]] = []
    for idx, name in enumerate(active_names):
        if name == "lamb_cbl":
            value = float(raw_mode[idx])
            source = "D279_D281_active_lambda_mode_inserted"
            base_index: int | str = ""
        else:
            if name not in base_map:
                raise RuntimeError(f"active parameter {name} cannot be mapped from D151 45-vector")
            value = base_map[name]
            source = "D151_ranked_extracted_parameter"
            base_index = base_names.index(name)
        active[idx] = value
        rows.append(
            {
                "rank": rank,
                "active_index": idx,
                "active_parameter": name,
                "base_index": base_index,
                "mapped_value": value,
                "source": source,
            }
        )
    return active, rows


def tolerance_bucket(score: float | str) -> str:
    try:
        value = float(score)
    except Exception:
        return "not_numeric"
    if not math.isfinite(value):
        return "nonfinite"
    if value == 0:
        return "exact_zero"
    if value <= 1e-10:
        return "tiny_le_1e-10"
    if value <= 1e-8:
        return "tiny_le_1e-8"
    if value <= 1e-6:
        return "numerical_le_1e-6"
    if value <= 1e-4:
        return "small_le_1e-4"
    if value <= 1e-2:
        return "small_le_1e-2"
    if value <= 0.05:
        return "moderate_le_0p05"
    if value <= 0.10:
        return "moderate_le_0p10"
    if value <= 0.25:
        return "large_le_0p25"
    return "material_gt_0p25"


def dominant_violation(d153: Any, best_l: int, best_k: int, margins: dict[int, float]) -> tuple[int | str, str, float | str]:
    checks: list[tuple[int, str, float]] = []
    if best_l:
        checks.append((0, "entry condition for a positive binding spell", max(0.0, -margins[0])))
    if best_l > 1:
        checks.append((1, "continued binding entry condition", max(0.0, -margins[1])))
    checks.append((4, "binding condition at the candidate spell", max(0.0, -margins[4])))
    checks.append((2, "relaxation condition after the binding spell", max(0.0, margins[2])))
    if best_k > 1:
        checks.append((3, "exit condition for a multi-period recovery spell", max(0.0, margins[3])))
    if not checks:
        return "", "", ""
    family, name, violation = max(checks, key=lambda item: item[2])
    return family, name, finite_float(violation)


def best_candidate_details(d153: Any, bmat: np.ndarray, bterm: np.ndarray, x_bar: float, q: np.ndarray) -> dict[str, Any]:
    _families, l_max, k_max = bterm.shape
    exact_count = 0
    best_score = math.inf
    best_l = -1
    best_k = -1
    best_margins: dict[int, float] = {}
    for l_val in range(l_max):
        for k_val in range(1, k_max):
            margins = {family: float(d153.constraint_margin(bmat, bterm, x_bar, family, l_val, k_val, q)) for family in d153.CONSTRAINT_FAMILIES}
            violations = [
                max(0.0, -margins[0]) if l_val else 0.0,
                max(0.0, -margins[1]) if l_val > 1 else 0.0,
                max(0.0, -margins[4]),
                max(0.0, margins[2]),
                max(0.0, margins[3]) if k_val > 1 else 0.0,
            ]
            score = float(max(violations))
            if score < best_score:
                best_score = score
                best_l = int(l_val)
                best_k = int(k_val)
                best_margins = margins
            if d153.candidate_is_exact_solution(bmat, bterm, x_bar, l_val, k_val, q):
                exact_count += 1
    dom_family, dom_name, dom_value = dominant_violation(d153, best_l, best_k, best_margins)
    return {
        "exact_candidate_count": int(exact_count),
        "best_pair": f"{best_l},{best_k}",
        "best_l": best_l,
        "best_k": best_k,
        "best_violation_score": finite_float(best_score),
        "tolerance_bucket": tolerance_bucket(best_score),
        "dominant_violation_family": dom_family,
        "dominant_violation_name": dom_name,
        "dominant_violation_value": dom_value,
        **{f"best_margin_f{family}_{name}": finite_float(best_margins.get(family, math.nan)) for family, name in d153.CONSTRAINT_FAMILIES.items()},
    }


def run_path(
    d153: Any,
    mod: Any,
    init: np.ndarray,
    resid: np.ndarray,
    par: np.ndarray,
    rank: int,
    mask_name: str,
    horizon_label: str,
    l_max: int,
    k_max: int,
) -> tuple[dict[str, Any], list[dict[str, Any]], np.ndarray | None]:
    started = time.perf_counter()
    try:
        mod.set_par(np.asarray(par, dtype=float), l_max=l_max, k_max=k_max)
        set_ok = True
        set_message = "OK"
    except Exception as exc:  # noqa: BLE001
        return (
            {
                "rank": rank,
                "mask": mask_name,
                "horizon": horizon_label,
                "l_max_arg": l_max,
                "k_max_arg": k_max,
                "set_par_ok": False,
                "set_par_message": f"{type(exc).__name__}:{exc}",
                "path_all_finite": "",
                "flag_event_count": "",
                "flag1_count": "",
                "flag2_count": "",
                "zero_exact_candidate_flag_count": "",
                "min_best_violation_score": "",
                "max_best_violation_score": "",
                "smallest_tolerance_bucket": "",
                "runtime_seconds": round(time.perf_counter() - started, 6),
            },
            [],
            None,
        )

    _omg, _lam, x_bar = mod.sys
    _pmat, _qmat, _pterm, _qterm, bmat, bterm = mod.precalc_mat
    data_index = getattr(mod, "data").index
    states = [np.asarray(init[0], dtype=float).copy()]
    events: list[dict[str, Any]] = []
    flag_values: list[int] = []
    all_finite = True
    with np.errstate(all="ignore"):
        for time_idx, eps_t in enumerate(np.asarray(resid[0], dtype=float)):
            pre_state = states[-1]
            next_state, (l_val, k_val), flag = mod.t_func(pre_state, eps_t, return_k=True, linear=False)
            next_state = np.asarray(next_state, dtype=float)
            flag_int = int(flag) if isinstance(flag, (np.integer, int, bool, np.bool_)) else int(bool(flag))
            flag_values.append(flag_int)
            if not np.isfinite(next_state).all():
                all_finite = False
            if flag_int:
                q = np.hstack((pre_state[-(mod.dimq - mod.dimeps) :], eps_t))
                details = best_candidate_details(d153, bmat, bterm, float(x_bar), q)
                date = str(data_index[time_idx + 1]) if time_idx + 1 < len(data_index) else f"t+{time_idx + 1}"
                events.append(
                    {
                        "rank": rank,
                        "mask": mask_name,
                        "horizon": horizon_label,
                        "l_max_arg": l_max,
                        "k_max_arg": k_max,
                        "time_index": int(time_idx + 1),
                        "date": date,
                        "flag_code": flag_int,
                        "returned_l": int(l_val),
                        "returned_k": int(k_val),
                        "x_bar": finite_float(x_bar),
                        "path_finite_after_step": bool(np.isfinite(next_state).all()),
                        **details,
                    }
                )
            states.append(next_state)
    sim = np.asarray(states, dtype=float).reshape(1, len(states), -1)
    finite_vals = sim[np.isfinite(sim)]
    scores = [float(event["best_violation_score"]) for event in events if str(event.get("best_violation_score", "")) not in {"", "nan", "inf", "-inf"}]
    summary = {
        "rank": rank,
        "mask": mask_name,
        "horizon": horizon_label,
        "l_max_arg": l_max,
        "k_max_arg": k_max,
        "effective_lks": json.dumps([int(x) for x in np.asarray(getattr(mod, "lks", [])).tolist()]),
        "set_par_ok": set_ok,
        "set_par_message": set_message,
        "path_all_finite": bool(all_finite and np.isfinite(sim).all()),
        "flag_event_count": int(sum(1 for value in flag_values if value)),
        "flag1_count": int(sum(1 for value in flag_values if value == 1)),
        "flag2_count": int(sum(1 for value in flag_values if value == 2)),
        "zero_exact_candidate_flag_count": int(sum(1 for event in events if int(event.get("exact_candidate_count", 0)) == 0)),
        "min_best_violation_score": finite_float(min(scores)) if scores else "",
        "max_best_violation_score": finite_float(max(scores)) if scores else "",
        "smallest_tolerance_bucket": tolerance_bucket(min(scores)) if scores else "",
        "max_abs_finite": finite_float(np.max(np.abs(finite_vals))) if finite_vals.size else "",
        "runtime_seconds": round(time.perf_counter() - started, 6),
    }
    return summary, events, sim


def path_delta_rows(mod: Any, rank: int, mask_name: str, source_sim: np.ndarray | None, strong_sim: np.ndarray | None) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    if source_sim is None or strong_sim is None:
        return [{"rank": rank, "mask": mask_name, "variable": "ALL", "available": False, "finite_delta": False, "max_abs_delta": "", "rms_delta": "", "mean_abs_delta": "", "reason": "missing_sim"}]
    if source_sim.shape != strong_sim.shape:
        return [{"rank": rank, "mask": mask_name, "variable": "ALL", "available": False, "finite_delta": False, "max_abs_delta": "", "rms_delta": "", "mean_abs_delta": "", "reason": f"shape_mismatch:{source_sim.shape}!={strong_sim.shape}"}]
    all_delta = np.asarray(strong_sim) - np.asarray(source_sim)
    finite = bool(np.isfinite(all_delta).all())
    abs_delta = np.abs(all_delta[np.isfinite(all_delta)])
    rows.append(
        {
            "rank": rank,
            "mask": mask_name,
            "variable": "ALL_STATES",
            "available": True,
            "finite_delta": finite,
            "max_abs_delta": finite_float(np.max(abs_delta)) if abs_delta.size else "",
            "rms_delta": finite_float(math.sqrt(float(np.mean(abs_delta**2)))) if abs_delta.size else "",
            "mean_abs_delta": finite_float(np.mean(abs_delta)) if abs_delta.size else "",
            "reason": "",
        }
    )
    for variable in PLOT_VARIABLES:
        try:
            idx = mod.vix(variable)
            delta = all_delta[..., idx]
            finite = bool(np.isfinite(delta).all())
            abs_delta = np.abs(delta[np.isfinite(delta)])
            rows.append(
                {
                    "rank": rank,
                    "mask": mask_name,
                    "variable": variable,
                    "available": True,
                    "finite_delta": finite,
                    "max_abs_delta": finite_float(np.max(abs_delta)) if abs_delta.size else "",
                    "rms_delta": finite_float(math.sqrt(float(np.mean(abs_delta**2)))) if abs_delta.size else "",
                    "mean_abs_delta": finite_float(np.mean(abs_delta)) if abs_delta.size else "",
                    "reason": "",
                }
            )
        except Exception as exc:  # noqa: BLE001
            rows.append(
                {
                    "rank": rank,
                    "mask": mask_name,
                    "variable": variable,
                    "available": False,
                    "finite_delta": False,
                    "max_abs_delta": "",
                    "rms_delta": "",
                    "mean_abs_delta": "",
                    "reason": f"{type(exc).__name__}:{exc}",
                }
            )
    return rows


def write_records(result: dict[str, Any]) -> None:
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    verdict = result.get("verdict", "UNKNOWN")
    reopened = verdict == "D284_ACTIVE_LAMBDA_SELECTED_SURFACE_EXACT_OBC_REOPENED"
    bottom = (
        "The active-lambda selected-surface replay clears the bounded exact-OBC diagnostic and nominates the next larger effect-size validation gate."
        if reopened
        else "The active-lambda selected-surface replay does not clear exact OBC. Structural QE/CBL effect-size validation remains blocked."
    )
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D284 Phase Result: Active-Lambda Selected-Surface OBC Reopening",
                "",
                f"Verdict: `{verdict}`",
                "",
                bottom,
                "",
                "Main evidence:",
                f"- Parameter mapping: `{rel(PARAM_MAP_TSV)}`.",
                f"- Exactness summary: `{rel(SUMMARY_TSV)}`.",
                f"- Event ledger: `{rel(EVENT_TSV)}`.",
                f"- Source-vs-stronger path deltas: `{rel(PATH_DELTA_TSV)}`.",
                f"- Run manifest: `{rel(MANIFEST_JSON)}`.",
                "",
                "Nonclaims:",
                "- no publication-grade convergence",
                "- no final BGS truth",
                "- no Appendix I--L same-object robustness replication",
                "- no paper-error claim",
                "- transferred D151 paths are not fresh active-lambda posterior extraction",
                "",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D284 Gap Ledger Update",
                "",
                "| gap | D284 status | next action |",
                "| --- | --- | --- |",
                f"| selected-surface exact OBC | `{verdict}` | {'larger active-lambda effect-size validation gate' if reopened else 'keep D263/D174 boundary; pursue independent final-scientific lanes or build exact comparator/approximation bound'} |",
                f"| strongest official-mask rows flagged | `{result.get('official_masked_rows_flagged_at_strongest')}` | see exactness summary |",
                f"| zero-exact official-mask events at strongest horizon | `{result.get('official_zero_exact_events_at_strongest')}` | see event ledger |",
                f"| selected-surface parameter transfer | `completed_with_lambda_insert` | fresh selected-surface extraction remains separate future evidence |",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior-PI Readout: D284",
                "",
                bottom,
                "",
                "What changed relative to the old OBC blocker:",
                "",
                "D284 replayed the accepted D151 official-mask shock paths on the D279--D282 active-lambda nonlinear transition surface. The old 45-parameter vectors were mapped into the active 46-parameter vector by inserting the selected active `lambda_CBL=0.149` value at the verified active-lambda slot.",
                "",
                "Current status:",
                "",
                f"- official masked rows still flagged at strongest horizon: `{result.get('official_masked_rows_flagged_at_strongest')}`",
                f"- official zero-exact-candidate events at strongest horizon: `{result.get('official_zero_exact_events_at_strongest')}`",
                f"- maximum source-vs-stronger plotted-variable delta: `{result.get('max_source_vs_stronger_plot_variable_delta')}`",
                "",
                "This is a selected-surface transfer diagnostic. It does not replace a fresh active-lambda posterior shock extraction or an independent Dynare/OccBin comparator.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "\n".join(
            [
                "# D284 Node 001: Active-Lambda Selected-Surface OBC",
                "",
                "Hypothesis: selecting the D279--D282 active-lambda surface may remove the official-mask no-exact-candidate OBC blocker.",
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
    parser = argparse.ArgumentParser()
    parser.add_argument("--draws", type=int, default=4)
    args = parser.parse_args()
    started = time.time()
    for path in [OUTPUT, NODE_DIR]:
        path.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    os.environ.setdefault("XDG_CACHE_HOME", str(RUN / "xdg_cache"))
    for key in ["MPLCONFIGDIR", "NUMBA_CACHE_DIR", "XDG_CACHE_HOME"]:
        Path(os.environ[key]).mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D284",
        "objective": "active-lambda selected-surface exact-OBC reopening diagnostic",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "runtime": vars(args),
        "non_claims": [
            "no_publication_grade_convergence",
            "no_final_bgs_truth",
            "no_appendix_i_l_same_object_replication",
            "no_structural_effect_size_validation_if_flags_remain",
            "no_paper_error_claim",
            "transferred_d151_paths_not_fresh_active_lambda_posterior_extraction",
        ],
    }
    try:
        required = [PLAN, D153_RUNNER, D281_RUNNER, D282_RESULT, D283_RESULT, D157_RESULT, D263_CERT]
        missing = [rel(path) for path in required if not path.exists()]
        for rank in range(args.draws):
            epsd_path = D151_OUTPUT / f"d151_rank{rank}_default_tenkf_npas_epsd.npz"
            if not epsd_path.exists():
                missing.append(rel(epsd_path))
        if missing:
            result["verdict"] = "D284_ACTIVE_LAMBDA_SELECTED_SURFACE_OBC_RUNTIME_BLOCKED"
            result["missing_inputs"] = missing
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            write_records(result)
            return 1

        d153 = load_module(D153_RUNNER, "d284_d153")
        mod, loaded, active_names, raw_mode = setup_active_lambda_nonlinear()
        shock_names = [str(x) for x in getattr(mod, "shocks", [])]
        masks = d153.official_masks(mod, shock_names)
        strongest_label = HORIZONS[-1][0]

        manifest = {
            "phase": "D284",
            "git_commit": result["git_commit"],
            "plan": rel(PLAN),
            "active_surface": "D279-D282 active-lambda paper-shadow surface",
            "active_parameter_count": len(active_names),
            "active_lamb_cbl_index": active_names.index("lamb_cbl") if "lamb_cbl" in active_names else "missing",
            "active_lamb_cbl_inserted_value": float(raw_mode[active_names.index("lamb_cbl")]) if "lamb_cbl" in active_names else "missing",
            "loaded_data_shape": list(getattr(loaded, "shape", [])),
            "nonlinear_lks_after_setup": [int(x) for x in np.asarray(getattr(mod, "lks", [])).tolist()],
            "precalc_shapes": [list(np.asarray(x).shape) for x in getattr(mod, "precalc_mat", [])],
            "horizons": [{"label": label, "l_max": l_max, "k_max": k_max} for label, l_max, k_max in HORIZONS],
            "masks": [
                {
                    "name": mask["name"],
                    "start": mask["start"],
                    "masked_shocks": mask["masked_shocks"],
                    "missing": mask["missing"],
                }
                for mask in masks
            ],
            "source_evidence": {
                "d157_result": rel(D157_RESULT),
                "d263_certificate": rel(D263_CERT),
                "d282_result": rel(D282_RESULT),
                "d283_result": rel(D283_RESULT),
            },
        }
        MANIFEST_JSON.write_text(json.dumps(manifest, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")

        summary_rows: list[dict[str, Any]] = []
        event_rows: list[dict[str, Any]] = []
        path_delta: list[dict[str, Any]] = []
        param_rows: list[dict[str, Any]] = []
        official_flagged_at_strongest = 0
        official_zero_exact_at_strongest = 0
        official_nonfinite_at_strongest = 0
        max_plot_delta: float | None = None

        for rank in range(args.draws):
            epsd = load_epsd(rank)
            pars45 = np.asarray(epsd["pars"], dtype=float)[0]
            init = np.asarray(epsd["init"], dtype=float)
            resid = np.asarray(epsd["resid"], dtype=float)
            par46, rows = map_45_to_active_46(pars45, active_names, raw_mode, rank)
            param_rows.extend(rows)
            write_tsv(PARAM_MAP_TSV, param_rows, ["rank", "active_index", "active_parameter", "base_index", "mapped_value", "source"])

            for mask_spec in masks:
                mask_name = str(mask_spec["name"])
                masked_resid = d153.apply_mask(resid, mask_spec["mask"])
                sims_by_horizon: dict[str, np.ndarray | None] = {}
                summaries_by_horizon: dict[str, dict[str, Any]] = {}
                for label, l_max, k_max in HORIZONS:
                    summary, events, sim = run_path(d153, mod, init, masked_resid, par46, rank, mask_name, label, l_max, k_max)
                    summary["mask_start"] = mask_spec["start"]
                    summary["masked_shocks"] = mask_spec["masked_shocks"]
                    summary_rows.append(summary)
                    event_rows.extend(events)
                    sims_by_horizon[label] = sim
                    summaries_by_horizon[label] = summary
                    write_tsv(
                        SUMMARY_TSV,
                        summary_rows,
                        [
                            "rank",
                            "mask",
                            "mask_start",
                            "masked_shocks",
                            "horizon",
                            "l_max_arg",
                            "k_max_arg",
                            "effective_lks",
                            "set_par_ok",
                            "set_par_message",
                            "path_all_finite",
                            "flag_event_count",
                            "flag1_count",
                            "flag2_count",
                            "zero_exact_candidate_flag_count",
                            "min_best_violation_score",
                            "max_best_violation_score",
                            "smallest_tolerance_bucket",
                            "max_abs_finite",
                            "runtime_seconds",
                        ],
                    )
                    write_tsv(
                        EVENT_TSV,
                        event_rows,
                        [
                            "rank",
                            "mask",
                            "horizon",
                            "l_max_arg",
                            "k_max_arg",
                            "time_index",
                            "date",
                            "flag_code",
                            "returned_l",
                            "returned_k",
                            "x_bar",
                            "path_finite_after_step",
                            "exact_candidate_count",
                            "best_pair",
                            "best_l",
                            "best_k",
                            "best_violation_score",
                            "tolerance_bucket",
                            "dominant_violation_family",
                            "dominant_violation_name",
                            "dominant_violation_value",
                            "best_margin_f0_l_positive_entry_condition",
                            "best_margin_f1_l_gt_one_entry_condition",
                            "best_margin_f2_notional_rate_above_bound_or_relax_condition",
                            "best_margin_f3_k_gt_one_exit_condition",
                            "best_margin_f4_binding_condition",
                        ],
                    )

                path_delta.extend(path_delta_rows(mod, rank, mask_name, sims_by_horizon.get(HORIZONS[0][0]), sims_by_horizon.get(strongest_label)))
                write_tsv(PATH_DELTA_TSV, path_delta, ["rank", "mask", "variable", "available", "finite_delta", "max_abs_delta", "rms_delta", "mean_abs_delta", "reason"])
                strong = summaries_by_horizon.get(strongest_label, {})
                if mask_name != "baseline":
                    if int(strong.get("flag_event_count") or 0) > 0:
                        official_flagged_at_strongest += 1
                    if int(strong.get("zero_exact_candidate_flag_count") or 0) > 0:
                        official_zero_exact_at_strongest += int(strong.get("zero_exact_candidate_flag_count") or 0)
                    if strong.get("path_all_finite") is not True:
                        official_nonfinite_at_strongest += 1

        for row in path_delta:
            if row.get("variable") in PLOT_VARIABLES:
                try:
                    value = float(row.get("max_abs_delta", "nan"))
                except Exception:
                    continue
                if math.isfinite(value):
                    max_plot_delta = value if max_plot_delta is None else max(max_plot_delta, value)

        exact_reopened = (
            official_flagged_at_strongest == 0
            and official_zero_exact_at_strongest == 0
            and official_nonfinite_at_strongest == 0
            and max_plot_delta is not None
            and max_plot_delta <= MATERIAL_PATH_DELTA_THRESHOLD
        )
        result.update(
            {
                "active_parameter_count": len(active_names),
                "active_lamb_cbl_index": active_names.index("lamb_cbl") if "lamb_cbl" in active_names else "missing",
                "active_lamb_cbl_inserted_value": float(raw_mode[active_names.index("lamb_cbl")]) if "lamb_cbl" in active_names else "missing",
                "summary_rows": len(summary_rows),
                "event_rows": len(event_rows),
                "official_masked_rows_flagged_at_strongest": int(official_flagged_at_strongest),
                "official_zero_exact_events_at_strongest": int(official_zero_exact_at_strongest),
                "official_nonfinite_rows_at_strongest": int(official_nonfinite_at_strongest),
                "max_source_vs_stronger_plot_variable_delta": finite_float(max_plot_delta) if max_plot_delta is not None else "",
                "summary_table": rel(SUMMARY_TSV),
                "event_table": rel(EVENT_TSV),
                "path_delta_table": rel(PATH_DELTA_TSV),
                "parameter_mapping": rel(PARAM_MAP_TSV),
                "manifest": rel(MANIFEST_JSON),
                "run_seconds": round(time.time() - started, 3),
            }
        )
        if exact_reopened:
            result["verdict"] = "D284_ACTIVE_LAMBDA_SELECTED_SURFACE_EXACT_OBC_REOPENED"
            result["next_frontier"] = "larger selected-surface effect-size validation with fresh active-lambda extraction and counterfactual summaries"
        else:
            result["verdict"] = "D284_ACTIVE_LAMBDA_SELECTED_SURFACE_OBC_STILL_BLOCKED"
            result["next_frontier"] = "keep D263 OBC nonacceptance boundary; pursue independent final-scientific lanes or build an exact comparator/approximation-error bound"
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_records(result)
        return 0
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D284_ACTIVE_LAMBDA_SELECTED_SURFACE_OBC_RUNTIME_BLOCKED"
        result["exception"] = f"{type(exc).__name__}:{exc}"
        result["run_seconds"] = round(time.time() - started, 3)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_records(result)
        raise


if __name__ == "__main__":
    raise SystemExit(main())
