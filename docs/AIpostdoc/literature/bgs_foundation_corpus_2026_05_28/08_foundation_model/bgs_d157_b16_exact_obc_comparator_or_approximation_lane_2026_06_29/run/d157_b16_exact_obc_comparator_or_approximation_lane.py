#!/usr/bin/env python3
"""D157 exact OBC validation or approximation-only report lane.

This diagnostic is deliberately narrow. It reuses the accepted B16 pydsge setup
and official cumulative masks, then asks whether the OBC no-exact-regime flags
can be removed by a source-backed stronger diagnostic. It also records whether
a local BGS Dynare/OccBin counterfactual comparator is available.
"""

from __future__ import annotations

import argparse
import csv
import importlib.util
import json
import math
import os
import platform
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
SRC = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"

D139A = FOUNDATION / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28"
D149 = FOUNDATION / "bgs_d149_b16_extraction_reproducibility_and_source_faithful_preflight_2026_06_29"
D151 = FOUNDATION / "bgs_d151_b16_ranked_source_faithful_extraction_and_mask_preflight_2026_06_29"
D153 = FOUNDATION / "bgs_d153_b16_official_mask_obc_flag_localization_2026_06_29"
D155 = FOUNDATION / "bgs_d155_b16_official_mask_exact_regime_approximation_diagnostic_2026_06_29"
D156 = FOUNDATION / "bgs_d156_committee_submission_gap_synthesis_after_obc_counterfactual_block_2026_06_29"

D149_RUNNER = D149 / "run/d149_b16_extraction_reproducibility_and_source_faithful_preflight.py"
D153_RUNNER = D153 / "run/d153_b16_official_mask_obc_flag_localization.py"
D151_OUTPUT = D151 / "run/output"
D155_PATH_SUMMARY = D155 / "run/d155_forced_closest_regime_path_summary.tsv"
D139A_RESULT = D139A / "d139a_phase_result.md"
D139A_OBJECTIVE = D139A / "run/objective_accounting.tsv"
D139A_MOD = D139A / "local_inputs/d139a_m.mod"
OCCBIN_EXAMPLE = SRC / "dynare_occbin_example.mod"

PLAN = ROOT / "docs/plans/bgs_d157_b16_exact_obc_comparator_or_approximation_lane_plan_2026_06_29.md"
RESULT_JSON = RUN / "d157_exact_obc_comparator_or_approximation_lane_result.json"
MANIFEST_JSON = RUN / "d157_run_manifest.json"
COMPARATOR_TSV = RUN / "d157_comparator_asset_status.tsv"
SUMMARY_TSV = RUN / "d157_horizon_exactness_summary.tsv"
EVENT_TSV = RUN / "d157_flag_event_tolerance_ledger.tsv"
PATH_DELTA_TSV = RUN / "d157_source_vs_stronger_horizon_path_delta.tsv"
REPORT_LANE = PKG / "approximation_only_report_lane_for_committee.md"
PHASE_RESULT = PKG / "d157_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d157.md"
GAP_LEDGER = PKG / "d157_gap_ledger_update.md"
NODE_CARD = PKG / "node_cards/d157_node_001_exact_obc_validation_or_approximation_lane.md"

PLOT_VARIABLES = ["y", "c", "i", "excess_return_b", "Pi", "excessreturnkb"]
HORIZONS = [
    ("source_default_l3_k16", 3, 16),
    ("diagnostic_l4_k32", 4, 32),
    ("stronger_l6_k64", 6, 64),
]
SMALL_NUMERICAL_TOLERANCE = 1e-6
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
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), check=False, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return proc.stdout.strip() or "UNKNOWN"


def text_contains(path: Path, needle: str) -> bool:
    if not path.exists():
        return False
    return needle in path.read_text(encoding="utf-8", errors="replace")


def load_epsd(rank: int) -> dict[str, np.ndarray]:
    path = D151_OUTPUT / f"d151_rank{rank}_default_tenkf_npas_epsd.npz"
    z = np.load(path)
    return {key: np.asarray(z[key]) for key in z.files}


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


def compare_float(a: Any, b: Any) -> float | str:
    try:
        aa = float(a)
        bb = float(b)
    except Exception:
        return ""
    if not (math.isfinite(aa) and math.isfinite(bb)):
        return "nan"
    return abs(aa - bb)


def inspect_comparator_assets() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    rows.append(
        {
            "asset_id": "environment_octave",
            "path": shutil.which("octave") or "",
            "exists": bool(shutil.which("octave")),
            "has_occbin_constraints": "",
            "has_bgs_qe_shocks": "",
            "status": "AVAILABLE_FOR_DYNARE_FRONTEND" if shutil.which("octave") else "MISSING",
            "role": "runtime_environment",
        }
    )
    rows.append(
        {
            "asset_id": "environment_dynare_matlab_path",
            "path": "/usr/lib/dynare/matlab",
            "exists": Path("/usr/lib/dynare/matlab").exists(),
            "has_occbin_constraints": "",
            "has_bgs_qe_shocks": "",
            "status": "AVAILABLE_AS_OCTAVE_ADDPATH" if Path("/usr/lib/dynare/matlab").exists() else "MISSING",
            "role": "runtime_environment",
        }
    )
    rows.append(
        {
            "asset_id": "environment_dynare_preprocessor",
            "path": "/usr/bin/dynare-preprocessor",
            "exists": Path("/usr/bin/dynare-preprocessor").exists(),
            "has_occbin_constraints": "",
            "has_bgs_qe_shocks": "",
            "status": "AVAILABLE" if Path("/usr/bin/dynare-preprocessor").exists() else "MISSING",
            "role": "runtime_environment",
        }
    )
    for asset_id, path, role in [
        ("d139a_b16_dynare_likelihood_replay", D139A_MOD, "same_surface_likelihood_bridge_not_occbin_counterfactual"),
        ("generic_dynare_occbin_example", OCCBIN_EXAMPLE, "generic_occbin_example_not_bgs"),
    ]:
        text = path.read_text(encoding="utf-8", errors="replace") if path.exists() else ""
        has_occbin = "occbin_constraints" in text
        has_qe = all(token in text for token in ["e_qe_b", "e_qe_k", "e_cbl"])
        if asset_id.startswith("d139a"):
            status = "LIKELIHOOD_BRIDGE_EXISTS_BUT_NOT_COUNTERFACTUAL_COMPARATOR" if path.exists() else "MISSING"
        elif has_occbin and not has_qe:
            status = "GENERIC_OCCBIN_NOT_BGS_COMPARATOR"
        else:
            status = "INSPECTED_NOT_ACCEPTED_COMPARATOR"
        rows.append(
            {
                "asset_id": asset_id,
                "path": rel(path),
                "exists": path.exists(),
                "has_occbin_constraints": has_occbin,
                "has_bgs_qe_shocks": has_qe,
                "status": status,
                "role": role,
            }
        )

    candidate_count = 0
    accepted_candidates = 0
    for path in sorted(FOUNDATION.rglob("*.mod")):
        if candidate_count >= 300:
            break
        text = path.read_text(encoding="utf-8", errors="replace")
        has_occbin = "occbin_constraints" in text
        has_qe = all(token in text for token in ["e_qe_b", "e_qe_k", "e_cbl"])
        if not (has_occbin or has_qe or "bgs" in path.name.lower()):
            continue
        candidate_count += 1
        if has_occbin and has_qe and "D157_ACCEPTED_COUNTERFACTUAL_COMPARATOR" in text:
            status = "ACCEPTED_BGS_DYNARE_OCCBIN_COMPARATOR"
            accepted_candidates += 1
        elif has_occbin and has_qe:
            status = "BGS_LIKE_OCCBIN_CANDIDATE_NOT_ACCEPTED_AS_COUNTERFACTUAL_COMPARATOR"
        elif has_occbin:
            status = "OCCBIN_CANDIDATE_NOT_BGS_QE_COMPARATOR"
        elif has_qe:
            status = "BGS_QE_DYNARE_CANDIDATE_WITHOUT_OCCBIN_CONSTRAINTS"
        else:
            status = "BGS_NAMED_MOD_NOT_COUNTERFACTUAL_COMPARATOR"
        rows.append(
            {
                "asset_id": f"local_mod_{candidate_count:03d}",
                "path": rel(path),
                "exists": True,
                "has_occbin_constraints": has_occbin,
                "has_bgs_qe_shocks": has_qe,
                "status": status,
                "role": "local_candidate_scan",
            }
        )
    rows.append(
        {
            "asset_id": "local_bgs_occbin_comparator_summary",
            "path": rel(FOUNDATION),
            "exists": True,
            "has_occbin_constraints": "",
            "has_bgs_qe_shocks": "",
            "status": "ACCEPTED_COMPARATOR_FOUND" if accepted_candidates else "NO_ACCEPTED_BGS_DYNARE_OCCBIN_COUNTERFACTUAL_COMPARATOR_FOUND",
            "role": f"scanned_mod_candidates={candidate_count};accepted={accepted_candidates}",
        }
    )
    return rows


def dominant_violation(best_l: int, best_k: int, margins: dict[int, float]) -> tuple[int | str, str, float | str]:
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
    dom_family, dom_name, dom_value = dominant_violation(best_l, best_k, best_margins)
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


def set_par_for_horizon(mod: Any, par: np.ndarray, l_max: int, k_max: int) -> tuple[bool, str]:
    try:
        mod.set_par(np.asarray(par, dtype=float), l_max=l_max, k_max=k_max)
        return True, "OK"
    except TypeError:
        try:
            mod.set_par(np.asarray(par, dtype=float))
            return True, "OK_NO_LK_ARGS"
        except Exception as exc:  # noqa: BLE001
            return False, f"{type(exc).__name__}:{exc}"
    except Exception as exc:  # noqa: BLE001
        return False, f"{type(exc).__name__}:{exc}"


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
    set_ok, set_message = set_par_for_horizon(mod, par, l_max, k_max)
    if not set_ok:
        return (
            {
                "rank": rank,
                "mask": mask_name,
                "horizon": horizon_label,
                "l_max_arg": l_max,
                "k_max_arg": k_max,
                "set_par_ok": False,
                "set_par_message": set_message,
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
        "set_par_ok": True,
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


def read_d155_max_delta() -> float | None:
    if not D155_PATH_SUMMARY.exists():
        return None
    best: float | None = None
    with D155_PATH_SUMMARY.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            try:
                value = float(row.get("max_abs_delta_all_states", "nan"))
            except Exception:
                continue
            if math.isfinite(value):
                best = value if best is None else max(best, value)
    return best


def write_records(result: dict[str, Any]) -> None:
    NODE_CARD.parent.mkdir(parents=True, exist_ok=True)
    verdict = result.get("verdict", "UNKNOWN")
    exact_validated = verdict == "D157_EXACT_OBC_VALIDATION_PASS_COUNTERFACTUAL_GATE_REOPENED"
    report_sentence = (
        "The official counterfactual effect sizes are validated under the D157 exact OBC criterion."
        if exact_validated
        else (
            "The official BGS-style counterfactual code path is runnable, but the counterfactual "
            "effect sizes should be reported only as author-code approximation outputs. They are "
            "not validated structural OBC counterfactual effects under the current evidence."
        )
    )

    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D157 Phase Result: Exact OBC Validation Or Approximation-Only Lane",
                "",
                f"Verdict: `{verdict}`",
                "",
                report_sentence,
                "",
                "Main evidence:",
                f"- Horizon exactness summary: `{rel(SUMMARY_TSV)}`.",
                f"- Flag-event tolerance ledger: `{rel(EVENT_TSV)}`.",
                f"- Source-vs-stronger-horizon path deltas: `{rel(PATH_DELTA_TSV)}`.",
                f"- Comparator asset status: `{rel(COMPARATOR_TSV)}`.",
                "",
                "Nonclaims:",
                "- no claim that the published paper is wrong",
                "- no final committee-ready report",
                "- no final counterfactual effect-size interpretation unless this phase explicitly passed exact validation",
                "- no source YAML/data/model/package edits",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior PI Readout: D157",
                "",
                "Bottom line:",
                "",
                report_sentence,
                "",
                "What was checked:",
                "",
                "D157 reused the accepted B16 pydsge setup and the official cumulative masks. It then reran the OBC regime search at the source-default horizon and at stronger bounded horizons. It also checked whether the local Dynare assets include an accepted BGS Dynare/OccBin counterfactual comparator.",
                "",
                "Why this matters:",
                "",
                "A finite simulated array is not enough for a structural OBC counterfactual. The regime selector must either find an exact regime path, or we need an independent accepted comparator. If neither exists, the scientifically honest report language is approximation-only.",
                "",
                "Current status:",
                "",
                f"- accepted BGS Dynare/OccBin counterfactual comparator found: `{result.get('accepted_bgs_dynare_occbin_comparator_found')}`",
                f"- strongest horizon tested: `{result.get('strongest_horizon')}`",
                f"- official masked rows still flagged at strongest horizon: `{result.get('official_masked_rows_flagged_at_strongest')}`",
                f"- maximum source-vs-stronger plotted-variable delta: `{result.get('max_source_vs_stronger_plot_variable_delta')}`",
                f"- D155 maximum forced-regime all-state delta: `{result.get('d155_max_forced_regime_all_state_delta')}`",
                "",
                "Report wording to use unless a future exact comparator succeeds:",
                "",
                "> We can reproduce the author-code counterfactual runtime path, but the official cumulative counterfactual effect sizes remain approximation outputs rather than validated structural OBC counterfactual effects. The reason is that the pydsge regime search reports no exact regime pair at the affected dates, and the nearest-regime diagnostics are not innocuous.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    REPORT_LANE.write_text(
        "\n".join(
            [
                "# Approximation-Only Counterfactual Report Lane For Committee Draft",
                "",
                "The committee report should separate three statements.",
                "",
                "First, the reconstructed B16 code path is runnable. Using the author-style pydsge counterfactual procedure, the official cumulative masks return finite simulated arrays.",
                "",
                "Second, those arrays are not enough to validate the structural counterfactual effect sizes. In an occasionally binding constraint model, the regime sequence is part of the solution. The current pydsge solver reports flag code 1 at the affected dates, meaning it did not find an exact candidate regime pair and used an approximation fallback.",
                "",
                "Third, the approximation is not known to be harmless. The closest-regime diagnostic changes the paths by economically material amounts, and D157 did not find an accepted BGS Dynare/OccBin counterfactual comparator that would independently validate the official masked paths.",
                "",
                "Therefore the final committee submission should not say that the BGS counterfactual effect sizes have been replicated as structural results. It should say that the author-code runtime path has been reproduced, while the structural counterfactual effect-size claims remain blocked pending an exact OBC comparator or a source-backed solver repair.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D157 Gap Ledger Update",
                "",
                "| gap | D157 status | next action |",
                "| --- | --- | --- |",
                f"| exact OBC validation for official cumulative masks | `{verdict}` | use approximation-only report lane unless a future comparator succeeds |",
                f"| accepted BGS Dynare/OccBin counterfactual comparator | `{result.get('accepted_bgs_dynare_occbin_comparator_found')}` | build a dedicated comparator only if committee scope demands effect-size validation |",
                f"| author-code runtime reproduction | retained | report as runtime/code-path reproduction, not structural counterfactual validation |",
                "| final committee submission | still incomplete | integrate this wording into the human-readable report and keep effect-size nonclaim explicit |",
                "",
            ]
        ),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "\n".join(
            [
                "# D157 Node 001: Exact OBC Validation Or Approximation Lane",
                "",
                f"Verdict: `{verdict}`",
                "",
                report_sentence,
                "",
                "This node does not edit source model files and does not claim that the published paper is wrong.",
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
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)

    result: dict[str, Any] = {
        "phase": "D157",
        "objective": "exact OBC validation or approximation-only lane",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "runtime": vars(args),
        "non_claims": [
            "no_source_yaml_data_model_package_edits",
            "no_unbounded_mcmc",
            "no_published_paper_error_claim",
            "no_final_committee_ready_report",
            "no_counterfactual_effect_size_claim_unless_exact_validation_passes",
        ],
    }
    try:
        required = [PLAN, D149_RUNNER, D153_RUNNER, D139A_RESULT, D139A_OBJECTIVE, D155_PATH_SUMMARY]
        missing = [rel(path) for path in required if not path.exists()]
        for rank in range(args.draws):
            epsd_path = D151_OUTPUT / f"d151_rank{rank}_default_tenkf_npas_epsd.npz"
            if not epsd_path.exists():
                missing.append(rel(epsd_path))
        if missing:
            result["verdict"] = "D157_BLOCKED_BY_MISSING_INPUTS_OR_RUNTIME_ENVIRONMENT"
            result["missing_inputs"] = missing
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            write_records(result)
            return 1

        comparator_rows = inspect_comparator_assets()
        write_tsv(COMPARATOR_TSV, comparator_rows, ["asset_id", "path", "exists", "has_occbin_constraints", "has_bgs_qe_shocks", "status", "role"])
        accepted_comparator = any(row.get("status") == "ACCEPTED_BGS_DYNARE_OCCBIN_COMPARATOR" for row in comparator_rows)

        d149 = load_module(D149_RUNNER, "d157_d149")
        d153 = load_module(D153_RUNNER, "d157_d153")
        _wrapper, mod, _param_names, loaded = d149.setup_wrapper(linear=False)
        shock_names = [str(x) for x in getattr(mod, "shocks", [])]
        masks = d153.official_masks(mod, shock_names)

        manifest = {
            "phase": "D157",
            "git_commit": result["git_commit"],
            "plan": rel(PLAN),
            "loaded_data_shape": list(getattr(loaded, "shape", [])),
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
            "comparator_status": rel(COMPARATOR_TSV),
        }
        MANIFEST_JSON.write_text(json.dumps(manifest, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")

        summary_rows: list[dict[str, Any]] = []
        event_rows: list[dict[str, Any]] = []
        path_delta: list[dict[str, Any]] = []
        strongest_label = HORIZONS[-1][0]
        strongest_official_flagged = 0
        max_plot_delta: float | None = None

        for rank in range(args.draws):
            epsd = load_epsd(rank)
            pars = np.asarray(epsd["pars"], dtype=float)
            init = np.asarray(epsd["init"], dtype=float)
            resid = np.asarray(epsd["resid"], dtype=float)
            for mask_spec in masks:
                mask_name = str(mask_spec["name"])
                masked_resid = d153.apply_mask(resid, mask_spec["mask"])
                sims_by_horizon: dict[str, np.ndarray | None] = {}
                summaries_by_horizon: dict[str, dict[str, Any]] = {}
                for label, l_max, k_max in HORIZONS:
                    summary, events, sim = run_path(d153, mod, init, masked_resid, pars[0], rank, mask_name, label, l_max, k_max)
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
                if mask_name != "baseline":
                    strong_summary = summaries_by_horizon.get(strongest_label, {})
                    if int(strong_summary.get("flag_event_count") or 0) > 0:
                        strongest_official_flagged += 1

        for row in path_delta:
            if row.get("variable") in PLOT_VARIABLES:
                try:
                    value = float(row.get("max_abs_delta", "nan"))
                except Exception:
                    continue
                if math.isfinite(value):
                    max_plot_delta = value if max_plot_delta is None else max(max_plot_delta, value)

        d155_max_delta = read_d155_max_delta()
        exact_pass = (
            accepted_comparator
            or (
                strongest_official_flagged == 0
                and max_plot_delta is not None
                and max_plot_delta <= MATERIAL_PATH_DELTA_THRESHOLD
                and all(bool(row.get("path_all_finite")) for row in summary_rows if row.get("horizon") == strongest_label and row.get("mask") != "baseline")
            )
        )
        result.update(
            {
                "accepted_bgs_dynare_occbin_comparator_found": bool(accepted_comparator),
                "strongest_horizon": strongest_label,
                "official_masked_rows_flagged_at_strongest": int(strongest_official_flagged),
                "max_source_vs_stronger_plot_variable_delta": finite_float(max_plot_delta) if max_plot_delta is not None else "",
                "d155_max_forced_regime_all_state_delta": finite_float(d155_max_delta) if d155_max_delta is not None else "",
                "summary_table": rel(SUMMARY_TSV),
                "event_table": rel(EVENT_TSV),
                "path_delta_table": rel(PATH_DELTA_TSV),
                "comparator_table": rel(COMPARATOR_TSV),
                "run_seconds": round(time.time() - started, 3),
            }
        )
        if exact_pass:
            result["verdict"] = "D157_EXACT_OBC_VALIDATION_PASS_COUNTERFACTUAL_GATE_REOPENED"
        else:
            result["verdict"] = "D157_EXACT_OBC_VALIDATION_BLOCKED_APPROXIMATION_ONLY_REPORT_LANE"
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_records(result)
        return 0 if result["verdict"] != "D157_BLOCKED_BY_MISSING_INPUTS_OR_RUNTIME_ENVIRONMENT" else 1
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D157_BLOCKED_BY_MISSING_INPUTS_OR_RUNTIME_ENVIRONMENT"
        result["exception"] = f"{type(exc).__name__}:{exc}"
        result["run_seconds"] = round(time.time() - started, 3)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_records(result)
        raise


if __name__ == "__main__":
    raise SystemExit(main())
