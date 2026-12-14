#!/usr/bin/env python3
"""D349 constrained Appendix I/J/K continuation.

This is a bounded pre-sampler diagnostic. It repairs only package-local
candidate vectors, never source YAML/data/model files.
"""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
import sys
import time
import traceback
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_outputs"
NODE_DIR = PKG / "node_cards"

os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))

PLAN = ROOT / "docs/plans/bgs_d349_appendix_ijk_constrained_source_continuation_plan_2026_07_02.md"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D341_SCRIPT = BASE / "bgs_d341_appendix_i_j_k_honest_budget_mode_continuation_2026_07_02/run/d341_appendix_i_j_k_honest_budget_mode_continuation.py"
D347_SUMMARY = BASE / "bgs_d347_appendix_ijk_family_directed_continuation_2026_07_02/run/d347_family_directed_continuation_summary.tsv"
D347_CLOUD = BASE / "bgs_d347_appendix_ijk_family_directed_continuation_2026_07_02/run/d347_family_directed_final_cloud.tsv"
D348_ROUTES = BASE / "bgs_d348_appendix_ijk_prior_boundary_source_audit_2026_07_02/run/d348_seed_route_decisions.tsv"

RESULT_JSON = RUN / "d349_constrained_source_continuation_result.json"
WARM_TSV = RUN / "d349_warm_start_screen.tsv"
SUMMARY_TSV = RUN / "d349_constrained_continuation_summary.tsv"
TRACE_TSV = RUN / "d349_constrained_continuation_trace.tsv"
ROUND_TSV = RUN / "d349_constrained_round_summary.tsv"
FINAL_CLOUD_TSV = RUN / "d349_constrained_final_cloud.tsv"
ROUTE_TSV = RUN / "d349_route_matrix.tsv"
MANIFEST_TSV = RUN / "d349_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d349_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d349.md"

MAX_ROUNDS = 24
TOP_DIRECTIONS_PER_ROUND = 24
MAX_TOTAL_EVALS_PER_SEED = 5200
STEP_MULTIPLIERS = [1.0, 0.5, 0.25, 0.125, 0.0625]
IMPROVEMENT_TOL = 1e-6
CLOUD_IMPROVEMENT_TOL = 1e-4
FINITE_RATE_PASS = 0.95
IMPROVEMENT_RATE_PASS = 0.20
BEST_GAIN_PASS = 1.0

MIN_SIG_L = 0.05
MIN_POSITIVE_SCALE = 1e-8
ROOT_LOWER = 1e-6
ROOT_UPPER = 0.995
MIN_ROOT_GAP = 0.002
ROOT_NAMES = ["rootb1", "rootb2", "rootk1", "rootk2"]
SIG_L_REPAIR_GRID = [0.05, 0.075, 0.1, 0.15, 0.25, 0.5, 1.0, 1.5, 2.0]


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


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def safe_float(value: Any) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return math.nan


def candidate_paths_from_summary() -> dict[str, Path]:
    out = {}
    for row in read_tsv(D347_SUMMARY):
        out[row["seed"]] = ROOT / row["candidate_json"]
    return out


def d347_base_lprob() -> dict[str, float]:
    return {row["seed"]: safe_float(row.get("final_lprob")) for row in read_tsv(D347_SUMMARY)}


def d348_routes() -> dict[str, str]:
    return {row["seed"]: row.get("seed_route", "") for row in read_tsv(D348_ROUTES)}


def load_candidate(path: Path) -> tuple[list[str], np.ndarray, dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    return [str(x) for x in payload["parameter_names"]], np.asarray(payload["candidate_vector"], dtype=float), dict(payload.get("summary", {}))


def candidate_lookup(names: list[str], vector: np.ndarray) -> dict[str, float]:
    return {name: float(vector[i]) for i, name in enumerate(names)}


def set_value(names: list[str], vector: np.ndarray, name: str, value: float) -> np.ndarray:
    out = vector.copy()
    out[names.index(name)] = value
    return out


def new_counter() -> dict[str, int]:
    return {"base": 0, "warm": 0, "cloud": 0, "trial": 0, "total": 0, "rejected": 0}


def counted_evaluate(mod: Any, vector: np.ndarray, category: str, counter: dict[str, int]) -> dict[str, Any]:
    counter[category] += 1
    counter["total"] += 1
    return D309.evaluate_components(mod, vector)


def constraint_status(names: list[str], vector: np.ndarray) -> tuple[bool, str]:
    values = candidate_lookup(names, vector)
    issues: list[str] = []
    for name, value in values.items():
        if name == "sig_l" and value < MIN_SIG_L:
            issues.append(f"sig_l_below_{MIN_SIG_L:g}")
        elif name.startswith("sig_") and value <= MIN_POSITIVE_SCALE:
            issues.append(f"{name}_nonpositive")
    for name in ROOT_NAMES:
        if name in values and not (ROOT_LOWER < values[name] < ROOT_UPPER):
            issues.append(f"{name}_outside_stationary_guard")
    for a, b in [("rootb1", "rootb2"), ("rootk1", "rootk2")]:
        if a in values and b in values and abs(values[a] - values[b]) < MIN_ROOT_GAP - 1e-12:
            issues.append(f"{a}_{b}_gap_below_{MIN_ROOT_GAP:g}")
    return not issues, ";".join(issues) if issues else "ok"


def roots(names: list[str], vector: np.ndarray) -> dict[str, float]:
    values = candidate_lookup(names, vector)
    return {name: values.get(name, math.nan) for name in ROOT_NAMES}


def root_gap(values: dict[str, float]) -> float:
    gaps = []
    if math.isfinite(values.get("rootb1", math.nan)) and math.isfinite(values.get("rootb2", math.nan)):
        gaps.append(abs(values["rootb1"] - values["rootb2"]))
    if math.isfinite(values.get("rootk1", math.nan)) and math.isfinite(values.get("rootk2", math.nan)):
        gaps.append(abs(values["rootk1"] - values["rootk2"]))
    return min(gaps) if gaps else math.nan


def classify_parameter(name: str) -> str:
    if name in ROOT_NAMES:
        return "duplicated_qe_ar_roots"
    if name in {"sig_qe_b", "sig_qe_k", "phi_qeb", "phi_qek"}:
        return "qe_policy_or_shock_scale"
    if name.startswith("rho_") or name in {"rho", "zeta_w", "zeta_p", "mu_w", "mu_p", "i_w", "i_p"}:
        return "persistence_or_nominal_shape"
    if name == "sig_l":
        return "labor_supply_curvature"
    if name.startswith("sig_"):
        return "shock_or_preference_scale"
    if name in {"LEV", "theta", "lamb_cbl", "mean_spread", "mean_term_spread", "mean_l"}:
        return "financial_or_measurement_level"
    return "other_structural"


def top_family_string(top: str) -> str:
    out = []
    for item in [x for x in str(top).split(";") if x]:
        parts = item.split(":")
        if len(parts) >= 2:
            out.append(f"{parts[1]}={classify_parameter(parts[1])}")
    return ";".join(out[:12])


def scale_lookup(seed: str, restart: str) -> dict[tuple[int, str], dict[str, str]]:
    rows = [row for row in read_tsv(D347_CLOUD) if row.get("seed") == seed]
    out = {}
    for row in rows:
        try:
            idx = int(row.get("parameter_index", "-1"))
        except ValueError:
            continue
        direction = row.get("direction", "")
        if idx >= 0 and direction in {"minus", "plus"}:
            out[(idx, direction)] = row
    return out


def cloud_size(names: list[str]) -> int:
    return 2 * len(names)


def enough_for_full_cloud(counter: dict[str, int], names: list[str]) -> bool:
    return counter["total"] + cloud_size(names) <= MAX_TOTAL_EVALS_PER_SEED


def constrained_perturb(
    names: list[str],
    base: np.ndarray,
    idx: int,
    sign: int,
    step: float,
    lower: float,
    upper: float,
) -> tuple[np.ndarray, float, str]:
    trial, value, move_status = D309.clipped_perturb(base, idx, sign, step, lower, upper)
    ok, issues = constraint_status(names, trial)
    if not ok:
        return trial, value, f"constraint_rejected:{issues}"
    return trial, value, move_status


def cloud_pass(summary: dict[str, Any]) -> bool:
    return bool(
        summary.get("cloud_complete", False)
        and summary.get("finite_cloud_rate", 0.0) >= FINITE_RATE_PASS
        and summary.get("improving_cloud_rate", 1.0) < IMPROVEMENT_RATE_PASS
        and summary.get("best_cloud_gain", math.inf) < BEST_GAIN_PASS
    )


def deterministic_cloud(
    mod: Any,
    center: np.ndarray,
    names: list[str],
    lookup: dict[tuple[int, str], dict[str, str]],
    base_lprob: float,
    counter: dict[str, int],
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    bounds = D309.bounds_for(mod, len(names))
    rows: list[dict[str, Any]] = []
    finite_count = 0
    evaluated_count = 0
    improve_count = 0
    best_gain = -math.inf
    worst_gain = math.inf
    improvers: list[tuple[str, float]] = []
    complete = True
    for idx, name in enumerate(names):
        lower, upper = bounds[idx]
        for direction, sign in [("minus", -1), ("plus", 1)]:
            if counter["total"] >= MAX_TOTAL_EVALS_PER_SEED:
                complete = False
                break
            source = lookup.get((idx, direction))
            scale = safe_float(source.get("proposal_scale")) if source else math.nan
            scale_source = source.get("scale_source", "") if source else "fallback_missing_d347_row"
            if not math.isfinite(scale) or scale <= 0:
                scale = max(1e-5, 0.0025 * max(abs(float(center[idx])), 1.0))
                scale_source = "fallback_bad_d347_scale"
            trial, trial_value, move_status = constrained_perturb(names, center, idx, sign, scale, lower, upper)
            if move_status.startswith("constraint_rejected"):
                counter["rejected"] += 1
                comp = {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": move_status}
                gain = math.nan
            else:
                comp = counted_evaluate(mod, trial, "cloud", counter)
                evaluated_count += 1
                gain = float(comp["lprob"] - base_lprob) if comp["all_finite"] else math.nan
                if comp["all_finite"]:
                    finite_count += 1
                    best_gain = max(best_gain, gain)
                    worst_gain = min(worst_gain, gain)
                    if gain > CLOUD_IMPROVEMENT_TOL:
                        improve_count += 1
                        improvers.append((f"{idx}:{name}:{direction}", gain))
            rows.append(
                {
                    "parameter_index": idx,
                    "parameter": name,
                    "direction": direction,
                    "sign": sign,
                    "center_value": float(center[idx]),
                    "proposal_scale": scale,
                    "scale_source": scale_source,
                    "trial_value": trial_value,
                    "lprior": comp["lprior"],
                    "llike": comp["llike"],
                    "lprob": comp["lprob"],
                    "gain_vs_center": gain,
                    "all_finite": comp["all_finite"],
                    "move_status": move_status,
                    "error": comp["error"],
                }
            )
        if not complete:
            break
    improvers.sort(key=lambda item: item[1], reverse=True)
    return (
        {
            "cloud_complete": complete and len(rows) == cloud_size(names),
            "cloud_point_count": len(rows),
            "evaluated_cloud_count": evaluated_count,
            "rejected_cloud_count": len(rows) - evaluated_count,
            "finite_cloud_count": finite_count,
            "finite_cloud_rate": finite_count / evaluated_count if evaluated_count else 0.0,
            "improving_cloud_count": improve_count,
            "improving_cloud_rate": improve_count / finite_count if finite_count else 1.0,
            "best_cloud_gain": best_gain if math.isfinite(best_gain) else math.nan,
            "worst_cloud_gain": worst_gain if math.isfinite(worst_gain) else math.nan,
            "top_improving_cloud_parameters": ";".join(f"{name}:{gain:.8g}" for name, gain in improvers[:12]),
        },
        rows,
    )


def screen_warm_start(
    seed: str,
    mod: Any,
    names: list[str],
    vector: np.ndarray,
    counter: dict[str, int],
) -> tuple[np.ndarray | None, dict[str, Any], list[dict[str, Any]]]:
    rows: list[dict[str, Any]] = []
    variants: list[tuple[str, np.ndarray]] = [("d347_candidate", vector)]
    if "sig_l" in names and vector[names.index("sig_l")] < MIN_SIG_L:
        variants = [(f"sig_l_{value:g}", set_value(names, vector, "sig_l", value)) for value in SIG_L_REPAIR_GRID]
    best_vector = None
    best_row: dict[str, Any] = {}
    best_lprob = -math.inf
    for label, trial in variants:
        ok, issues = constraint_status(names, trial)
        if ok:
            comp = counted_evaluate(mod, trial, "warm", counter)
        else:
            counter["rejected"] += 1
            comp = {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": f"constraint_rejected:{issues}"}
        lookup = candidate_lookup(names, trial)
        row = {
            "seed": seed,
            "variant": label,
            "constraint_ok": ok,
            "constraint_issues": issues,
            "lprior": comp["lprior"],
            "llike": comp["llike"],
            "lprob": comp["lprob"],
            "all_finite": comp["all_finite"],
            "sig_l": lookup.get("sig_l", math.nan),
            "rootb1": lookup.get("rootb1", math.nan),
            "rootb2": lookup.get("rootb2", math.nan),
            "rootk1": lookup.get("rootk1", math.nan),
            "rootk2": lookup.get("rootk2", math.nan),
            "root_gap_min": root_gap(roots(names, trial)),
            "error": comp["error"],
        }
        rows.append(row)
        if comp["all_finite"] and float(comp["lprob"]) > best_lprob:
            best_lprob = float(comp["lprob"])
            best_vector = trial.copy()
            best_row = row
    return best_vector, best_row, rows


def save_candidate(seed: str, restart: str, names: list[str], vector: np.ndarray, summary: dict[str, Any]) -> tuple[Path, Path]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    stem = f"{seed}_{restart}_d349_constrained_source_candidate"
    json_path = LOCAL / f"{stem}.json"
    npz_path = LOCAL / f"{stem}.npz"
    payload = {
        "seed": seed,
        "restart": restart,
        "parameter_names": names,
        "candidate_vector": [float(x) for x in vector],
        "summary": summary,
        "constraints": {
            "min_sig_l": MIN_SIG_L,
            "min_positive_scale": MIN_POSITIVE_SCALE,
            "root_lower": ROOT_LOWER,
            "root_upper": ROOT_UPPER,
            "min_root_gap": MIN_ROOT_GAP,
        },
        "nonclaims": [
            "not_certified_posterior_mode",
            "not_covariance_matrix",
            "not_mcmc",
            "not_appendix_i_j_k_replication",
        ],
    }
    json_path.write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    np.savez(npz_path, parameter_names=np.asarray(names, dtype=object), candidate_vector=vector)
    return json_path, npz_path


def run_seed(seed_name: str, candidate_path: Path, d347_lprob: float, d348_route: str) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    counter = new_counter()
    warm_rows: list[dict[str, Any]] = []
    trace_rows: list[dict[str, Any]] = []
    round_rows: list[dict[str, Any]] = []
    final_cloud_rows: list[dict[str, Any]] = []
    restart = "d347_constrained"
    summary: dict[str, Any] = {
        "seed": seed_name,
        "restart": restart,
        "d348_route": d348_route,
        "setup_status": "not_run",
        "continuation_status": "not_run",
        "error": "",
    }
    try:
        names, d347_vector, _candidate_summary = load_candidate(candidate_path)
        seed = next(item for item in D309.SEEDS if item["seed"] == seed_name)
        mod, loaded = D309.setup_model(seed)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if prior_names != names:
            raise RuntimeError("parameter names mismatch")
        current, best_warm, warm_rows = screen_warm_start(seed_name, mod, names, d347_vector, counter)
        summary.update(
            {
                "setup_status": "OK",
                "appendix": seed.get("appendix", ""),
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                "d347_lprob": d347_lprob,
                "warm_start_variant": best_warm.get("variant", "none"),
                "warm_start_lprob": best_warm.get("lprob", math.nan),
                "warm_start_gain_vs_d347": float(best_warm.get("lprob", math.nan) - d347_lprob) if math.isfinite(d347_lprob) and best_warm else math.nan,
            }
        )
        if current is None:
            summary["continuation_status"] = "blocked_no_valid_finite_warm_start"
            summary["stop_reason"] = "no_valid_finite_warm_start"
            return summary, warm_rows, trace_rows, round_rows, final_cloud_rows
        current_comp = {
            "lprior": best_warm["lprior"],
            "llike": best_warm["llike"],
            "lprob": best_warm["lprob"],
            "all_finite": best_warm["all_finite"],
            "error": best_warm["error"],
        }
        lookup = scale_lookup(seed_name, restart)
        bounds = D309.bounds_for(mod, len(names))
        accepted = 0
        stop_reason = "max_rounds_exhausted"
        for round_no in range(1, MAX_ROUNDS + 1):
            if counter["total"] + 2 * cloud_size(names) > MAX_TOTAL_EVALS_PER_SEED:
                stop_reason = "reserved_final_cloud_margin_before_round"
                break
            cloud_summary, cloud_rows = deterministic_cloud(mod, current, names, lookup, float(current_comp["lprob"]), counter)
            round_rows.append(
                {
                    "seed": seed_name,
                    "restart": restart,
                    "round": round_no,
                    "pre_round_lprob": current_comp["lprob"],
                    "pre_improving_cloud_rate": cloud_summary["improving_cloud_rate"],
                    "pre_best_cloud_gain": cloud_summary["best_cloud_gain"],
                    "pre_rejected_cloud_count": cloud_summary["rejected_cloud_count"],
                    "pre_top_improving_cloud_parameters": cloud_summary["top_improving_cloud_parameters"],
                    "pre_top_families": top_family_string(cloud_summary["top_improving_cloud_parameters"]),
                    "accepted_this_round": 0,
                    "round_lprob_gain": 0.0,
                    "round_stop_reason": "",
                }
            )
            if not cloud_summary["cloud_complete"]:
                stop_reason = "cloud_incomplete"
                round_rows[-1]["round_stop_reason"] = stop_reason
                break
            if cloud_pass(cloud_summary):
                stop_reason = "cloud_pass_before_round_moves"
                round_rows[-1]["round_stop_reason"] = stop_reason
                break
            improving = [row for row in cloud_rows if row["all_finite"] and row["gain_vs_center"] > CLOUD_IMPROVEMENT_TOL]
            improving.sort(key=lambda row: row["gain_vs_center"], reverse=True)
            if not improving:
                stop_reason = "no_finite_improving_cloud_directions"
                round_rows[-1]["round_stop_reason"] = stop_reason
                break
            accepted_this_round = 0
            round_gain = 0.0
            for cloud_row in improving[:TOP_DIRECTIONS_PER_ROUND]:
                if counter["total"] + cloud_size(names) > MAX_TOTAL_EVALS_PER_SEED:
                    stop_reason = "reserved_final_cloud_margin_during_moves"
                    break
                idx = int(cloud_row["parameter_index"])
                direction = str(cloud_row["direction"])
                sign = -1 if direction == "minus" else 1
                step = safe_float(cloud_row["proposal_scale"])
                if not math.isfinite(step) or step <= 0:
                    continue
                lower, upper = bounds[idx]
                for multiplier in STEP_MULTIPLIERS:
                    trial, trial_value, move_status = constrained_perturb(names, current, idx, sign, multiplier * step, lower, upper)
                    if move_status.startswith("constraint_rejected"):
                        counter["rejected"] += 1
                        comp_trial = {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": move_status}
                        gain = math.nan
                        take = False
                    else:
                        comp_trial = counted_evaluate(mod, trial, "trial", counter)
                        gain = float(comp_trial["lprob"] - current_comp["lprob"]) if comp_trial["all_finite"] else math.nan
                        take = bool(comp_trial["all_finite"] and gain > IMPROVEMENT_TOL)
                    trace_rows.append(
                        {
                            "seed": seed_name,
                            "restart": restart,
                            "round": round_no,
                            "parameter_index": idx,
                            "parameter": names[idx],
                            "family": classify_parameter(names[idx]),
                            "direction": direction,
                            "multiplier": multiplier,
                            "step": step,
                            "trial_value": trial_value,
                            "previous_lprob": current_comp["lprob"],
                            "trial_lprob": comp_trial["lprob"],
                            "gain_vs_previous": gain,
                            "accepted": take,
                            "move_status": move_status,
                            "error": comp_trial["error"],
                        }
                    )
                    if take:
                        current = trial
                        current_comp = comp_trial
                        accepted += 1
                        accepted_this_round += 1
                        round_gain += gain
                        break
            round_rows[-1]["accepted_this_round"] = accepted_this_round
            round_rows[-1]["round_lprob_gain"] = round_gain
            if stop_reason == "reserved_final_cloud_margin_during_moves":
                round_rows[-1]["round_stop_reason"] = stop_reason
                break
            if accepted_this_round == 0:
                stop_reason = "round_no_accepted_moves"
                round_rows[-1]["round_stop_reason"] = stop_reason
                break
            round_rows[-1]["round_stop_reason"] = "round_completed"

        if enough_for_full_cloud(counter, names):
            final_summary, final_cloud = deterministic_cloud(mod, current, names, lookup, float(current_comp["lprob"]), counter)
        else:
            final_summary, final_cloud = (
                {
                    "cloud_complete": False,
                    "cloud_point_count": 0,
                    "evaluated_cloud_count": 0,
                    "rejected_cloud_count": 0,
                    "finite_cloud_count": 0,
                    "finite_cloud_rate": 0.0,
                    "improving_cloud_count": 0,
                    "improving_cloud_rate": 1.0,
                    "best_cloud_gain": math.nan,
                    "worst_cloud_gain": math.nan,
                    "top_improving_cloud_parameters": "",
                },
                [],
            )
            stop_reason = "no_capacity_for_final_cloud"
        for row in final_cloud:
            row["seed"] = seed_name
            row["restart"] = restart
            row["family"] = classify_parameter(str(row.get("parameter", "")))
        final_cloud_rows.extend(final_cloud)
        root_values = roots(names, current)
        ok_final, final_issues = constraint_status(names, current)
        status = "constrained_continuation_pass" if cloud_pass(final_summary) and ok_final else "constrained_continuation_partial_warning"
        if not final_summary.get("cloud_complete", False):
            status = "constrained_continuation_blocked"
        summary.update(
            {
                "continuation_status": status,
                "final_constraint_ok": ok_final,
                "final_constraint_issues": final_issues,
                "final_lprior": current_comp["lprior"],
                "final_llike": current_comp["llike"],
                "final_lprob": current_comp["lprob"],
                "final_lprob_gain_vs_warm": float(current_comp["lprob"] - best_warm["lprob"]),
                "final_lprob_gain_vs_d347": float(current_comp["lprob"] - d347_lprob) if math.isfinite(d347_lprob) else math.nan,
                "accepted_move_count": accepted,
                "round_count": len(round_rows),
                "stop_reason": stop_reason,
                "eval_total": counter["total"],
                "eval_warm": counter["warm"],
                "eval_cloud": counter["cloud"],
                "eval_trial": counter["trial"],
                "constraint_rejected_count": counter["rejected"],
                "final_cloud_complete": final_summary["cloud_complete"],
                "final_cloud_point_count": final_summary["cloud_point_count"],
                "final_evaluated_cloud_count": final_summary["evaluated_cloud_count"],
                "final_rejected_cloud_count": final_summary["rejected_cloud_count"],
                "final_finite_cloud_count": final_summary["finite_cloud_count"],
                "final_finite_cloud_rate": final_summary["finite_cloud_rate"],
                "final_improving_cloud_count": final_summary["improving_cloud_count"],
                "final_improving_cloud_rate": final_summary["improving_cloud_rate"],
                "final_best_cloud_gain": final_summary["best_cloud_gain"],
                "final_worst_cloud_gain": final_summary["worst_cloud_gain"],
                "final_top_improving_cloud_parameters": final_summary["top_improving_cloud_parameters"],
                "final_top_families": top_family_string(final_summary["top_improving_cloud_parameters"]),
                "sig_l": candidate_lookup(names, current).get("sig_l", math.nan),
                "rootb1": root_values["rootb1"],
                "rootb2": root_values["rootb2"],
                "rootk1": root_values["rootk1"],
                "rootk2": root_values["rootk2"],
                "root_gap_min": root_gap(root_values),
            }
        )
        json_path, npz_path = save_candidate(seed_name, restart, names, current, summary)
        summary["candidate_json"] = rel(json_path)
        summary["candidate_npz"] = rel(npz_path)
        summary["candidate_json_sha256"] = sha256(json_path)
        summary["candidate_npz_sha256"] = sha256(npz_path)
    except Exception as exc:  # noqa: BLE001
        summary["setup_status"] = "ERROR"
        summary["continuation_status"] = "blocked_exception"
        summary["error"] = f"{type(exc).__name__}: {exc}"
        summary["traceback_tail"] = "\n".join(traceback.format_exc().splitlines()[-80:])
    return summary, warm_rows, trace_rows, round_rows, final_cloud_rows


def build_routes(summaries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows = []
    for s in summaries:
        status = s.get("continuation_status", "unknown")
        if status == "constrained_continuation_pass":
            effect = "constrained cloud screen cleared; separate covariance/mode-certificate preflight is justified"
            next_action = "patch bounded covariance/mode-certificate preflight"
        elif status == "constrained_continuation_partial_warning":
            effect = "source-consistent candidate improved or remained finite but still pre-sampler"
            next_action = "classify remaining constrained directions; continue or preserve Appendix blocker"
        else:
            effect = "constrained continuation blocked"
            next_action = "inspect warm-start/constraint/final-cloud blocker"
        rows.append(
            {
                "seed": s.get("seed"),
                "status": status,
                "evidence": (
                    f"warm={s.get('warm_start_variant')} warm_gain_vs_d347={s.get('warm_start_gain_vs_d347')} "
                    f"final_gain_vs_d347={s.get('final_lprob_gain_vs_d347')} accepted={s.get('accepted_move_count')} "
                    f"constraint_ok={s.get('final_constraint_ok')} sig_l={s.get('sig_l')} root_gap={s.get('root_gap_min')} "
                    f"finite={s.get('final_finite_cloud_count')}/{s.get('final_evaluated_cloud_count')} "
                    f"improve_rate={s.get('final_improving_cloud_rate')} best_gain={s.get('final_best_cloud_gain')} "
                    f"top={s.get('final_top_improving_cloud_parameters')}"
                ),
                "committee_effect": effect,
                "nonclaim": "bounded constrained local continuation only; not posterior/covariance/MCMC/Appendix replication",
                "next_action": next_action,
            }
        )
    return rows


def main() -> int:
    started = time.time()
    for path in [RUN, LOCAL, NODE_DIR, Path(os.environ["MPLCONFIGDIR"]), Path(os.environ["NUMBA_CACHE_DIR"])]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D349",
        "objective": "Appendix I/J/K constrained source-consistent continuation",
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "max_rounds": MAX_ROUNDS,
        "max_total_evals_per_seed": MAX_TOTAL_EVALS_PER_SEED,
        "nonclaims": ["no_posterior_mode", "no_covariance", "no_mcmc", "no_appendix_replication", "no_paper_error"],
    }
    required = [PLAN, D309_SCRIPT, D341_SCRIPT, D347_SUMMARY, D347_CLOUD, D348_ROUTES]
    missing = [p for p in required if not p.exists()]
    if missing:
        result.update({"verdict": "D349_CONSTRAINED_CONTINUATION_BLOCKED", "missing": [rel(p) for p in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2

    global D309, D341
    D309 = load_module(D309_SCRIPT, "d349_d309")
    D341 = load_module(D341_SCRIPT, "d349_d341")
    D341.D309 = D309

    candidates = candidate_paths_from_summary()
    lprob_by_seed = d347_base_lprob()
    route_by_seed = d348_routes()
    summaries: list[dict[str, Any]] = []
    warm_rows: list[dict[str, Any]] = []
    traces: list[dict[str, Any]] = []
    rounds: list[dict[str, Any]] = []
    clouds: list[dict[str, Any]] = []
    for seed in sorted(candidates):
        summary, warm, trace, round_rows, cloud_rows = run_seed(seed, candidates[seed], lprob_by_seed.get(seed, math.nan), route_by_seed.get(seed, "unknown"))
        summaries.append(summary)
        warm_rows.extend(warm)
        traces.extend(trace)
        rounds.extend(round_rows)
        clouds.extend(cloud_rows)
    routes = build_routes(summaries)
    if summaries and all(s.get("continuation_status") == "constrained_continuation_pass" for s in summaries):
        verdict = "D349_CONSTRAINED_CONTINUATION_PASS"
    elif any(s.get("continuation_status") in {"constrained_continuation_pass", "constrained_continuation_partial_warning"} for s in summaries):
        verdict = "D349_CONSTRAINED_CONTINUATION_PARTIAL"
    else:
        verdict = "D349_CONSTRAINED_CONTINUATION_BLOCKED"

    write_tsv(
        WARM_TSV,
        warm_rows,
        ["seed", "variant", "constraint_ok", "constraint_issues", "lprior", "llike", "lprob", "all_finite", "sig_l", "rootb1", "rootb2", "rootk1", "rootk2", "root_gap_min", "error"],
    )
    write_tsv(
        SUMMARY_TSV,
        summaries,
        [
            "seed",
            "restart",
            "d348_route",
            "appendix",
            "setup_status",
            "continuation_status",
            "loaded_rows",
            "d347_lprob",
            "warm_start_variant",
            "warm_start_lprob",
            "warm_start_gain_vs_d347",
            "final_constraint_ok",
            "final_constraint_issues",
            "final_lprob",
            "final_lprob_gain_vs_warm",
            "final_lprob_gain_vs_d347",
            "accepted_move_count",
            "round_count",
            "stop_reason",
            "eval_total",
            "eval_warm",
            "eval_cloud",
            "eval_trial",
            "constraint_rejected_count",
            "final_cloud_complete",
            "final_cloud_point_count",
            "final_evaluated_cloud_count",
            "final_rejected_cloud_count",
            "final_finite_cloud_count",
            "final_finite_cloud_rate",
            "final_improving_cloud_count",
            "final_improving_cloud_rate",
            "final_best_cloud_gain",
            "final_worst_cloud_gain",
            "final_top_improving_cloud_parameters",
            "final_top_families",
            "sig_l",
            "rootb1",
            "rootb2",
            "rootk1",
            "rootk2",
            "root_gap_min",
            "candidate_json",
            "candidate_npz",
            "candidate_json_sha256",
            "candidate_npz_sha256",
            "error",
            "traceback_tail",
        ],
    )
    write_tsv(
        TRACE_TSV,
        traces,
        ["seed", "restart", "round", "parameter_index", "parameter", "family", "direction", "multiplier", "step", "trial_value", "previous_lprob", "trial_lprob", "gain_vs_previous", "accepted", "move_status", "error"],
    )
    write_tsv(
        ROUND_TSV,
        rounds,
        ["seed", "restart", "round", "pre_round_lprob", "pre_improving_cloud_rate", "pre_best_cloud_gain", "pre_rejected_cloud_count", "pre_top_improving_cloud_parameters", "pre_top_families", "accepted_this_round", "round_lprob_gain", "round_stop_reason"],
    )
    write_tsv(
        FINAL_CLOUD_TSV,
        clouds,
        ["seed", "restart", "family", "parameter_index", "parameter", "direction", "sign", "center_value", "proposal_scale", "scale_source", "trial_value", "lprior", "llike", "lprob", "gain_vs_center", "all_finite", "move_status", "error"],
    )
    write_tsv(ROUTE_TSV, routes, ["seed", "status", "evidence", "committee_effect", "nonclaim", "next_action"])
    result.update(
        {
            "verdict": verdict,
            "elapsed_seconds": time.time() - started,
            "summaries": summaries,
            "artifacts": {
                "warm_start_screen": rel(WARM_TSV),
                "summary": rel(SUMMARY_TSV),
                "trace": rel(TRACE_TSV),
                "rounds": rel(ROUND_TSV),
                "final_cloud": rel(FINAL_CLOUD_TSV),
                "route": rel(ROUTE_TSV),
                "phase_result": rel(PHASE_RESULT),
            },
        }
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    MANIFEST_TSV.write_text(
        "artifact\tpath\tsha256\n"
        + "\n".join(
            f"{name}\t{rel(path)}\t{sha256(path) if path.exists() else ''}"
            for name, path in [
                ("plan", PLAN),
                ("script", Path(__file__).resolve()),
                ("result_json", RESULT_JSON),
                ("warm_start_screen", WARM_TSV),
                ("summary", SUMMARY_TSV),
                ("trace", TRACE_TSV),
                ("rounds", ROUND_TSV),
                ("cloud", FINAL_CLOUD_TSV),
                ("route", ROUTE_TSV),
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    route_lines = "\n".join(
        f"| {r['seed']} | {r['status']} | {r['evidence']} | {r['committee_effect']} | {r['next_action']} |"
        for r in routes
    )
    PHASE_RESULT.write_text(
        f"""# D349 Phase Result: Appendix I/J/K Constrained Source-Consistent Continuation

Date: 2026-07-02

Verdict: `{verdict}`

D349 ran bounded pre-sampler continuation from D347 candidates while enforcing
source-consistency guards from D348. It did not edit source YAML/data/model files
and did not run covariance construction, MCMC, posterior sampling,
counterfactuals, or Appendix output replication.

## Route Matrix

| seed | status | evidence | committee effect | next action |
| --- | --- | --- | --- | --- |
{route_lines}

## Key Boundary

Any D349 candidate is a constrained diagnostic candidate only. It cannot be
used as posterior, covariance, sampler, Appendix table/figure replication, or
final BGS evidence until a later gate passes.

## Artifacts

- Warm-start screen: `run/d349_warm_start_screen.tsv`
- Summary: `run/d349_constrained_continuation_summary.tsv`
- Trace: `run/d349_constrained_continuation_trace.tsv`
- Round summary: `run/d349_constrained_round_summary.tsv`
- Final cloud: `run/d349_constrained_final_cloud.tsv`
- Route matrix: `run/d349_route_matrix.tsv`

## Nonclaims

- No Appendix I/J/K posterior mode, covariance, sampler readiness, table/figure
  replication, final BGS replication, or paper-error claim is certified.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D349 Constrained Source-Consistent Continuation

D349 verdict: `{verdict}`.

This phase tests the closest defensible delta after D348: keep labor curvature
positive, keep scale parameters positive, keep QE roots stationary and
nondegenerate, and continue only bounded local-search moves. The result remains
pre-sampler.
""",
        encoding="utf-8",
    )
    for s in summaries:
        (NODE_DIR / f"d349_node_{s.get('seed')}.md").write_text(
            f"""# D349 Node: {s.get('seed')}

- Status: `{s.get('continuation_status')}`.
- Warm start: `{s.get('warm_start_variant')}` with gain vs D347 `{s.get('warm_start_gain_vs_d347')}`.
- Final gain vs D347: `{s.get('final_lprob_gain_vs_d347')}`.
- Final constraints: `{s.get('final_constraint_ok')}` / `{s.get('final_constraint_issues')}`.
- Final cloud: finite `{s.get('final_finite_cloud_count')}/{s.get('final_evaluated_cloud_count')}`, improve rate `{s.get('final_improving_cloud_rate')}`, best gain `{s.get('final_best_cloud_gain')}`.
- Nonclaim: no posterior/covariance/sampler/Appendix replication/final BGS claim.
""",
            encoding="utf-8",
        )
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0 if verdict != "D349_CONSTRAINED_CONTINUATION_BLOCKED" else 2


if __name__ == "__main__":
    raise SystemExit(main())
