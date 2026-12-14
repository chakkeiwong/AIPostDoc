#!/usr/bin/env python3
"""D409 larger-scale bounded mode construction for Appendix L."""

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

PLAN = ROOT / "docs/plans/bgs_d409_appendix_l_larger_scale_mode_construction_plan_2026_07_04.md"
D404_SCRIPT = BASE / "bgs_d404_appendix_l_source_preferred_mode_readiness_2026_07_04/run/d404_appendix_l_source_preferred_mode_readiness.py"
D407_RESULT = BASE / "bgs_d407_appendix_l_targeted_stationarity_repair_2026_07_04/run/d407_appendix_l_targeted_stationarity_repair_result.json"
D407_CURVATURE = BASE / "bgs_d407_appendix_l_targeted_stationarity_repair_2026_07_04/run/d407_post_repair_curvature_table.tsv"
D408_RESULT = BASE / "bgs_d408_appendix_l_stationarity_profile_classifier_2026_07_04/run/d408_appendix_l_stationarity_profile_classifier_result.json"
D408_PROFILE = BASE / "bgs_d408_appendix_l_stationarity_profile_classifier_2026_07_04/run/d408_profile_1d_table.tsv"
D408_HALF = BASE / "bgs_d408_appendix_l_stationarity_profile_classifier_2026_07_04/run/d408_profile_half_scale_table.tsv"

RESULT_JSON = RUN / "d409_appendix_l_larger_scale_mode_construction_result.json"
SUMMARY_TSV = RUN / "d409_mode_construction_summary.tsv"
TARGET_TSV = RUN / "d409_direction_targets.tsv"
TRACE_TSV = RUN / "d409_larger_scale_trace.tsv"
CURVATURE_TSV = RUN / "d409_post_construction_curvature_table.tsv"
APPENDIX_L_TSV = RUN / "d409_appendix_l_post_construction_slice.tsv"
STOP_AUDIT_TSV = RUN / "d409_stop_audit.tsv"
MANIFEST_TSV = RUN / "d409_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d409_phase_result.md"
READOUT = PKG / "senior_pi_readout_d409.md"
NODE_CARD = NODE_DIR / "d409_node_001_larger_scale_mode_construction.md"

MULTIPLIERS = [2.0, 4.0, 8.0]
MAX_ROUNDS = 3
MAX_EVALS = 220
IMPROVEMENT_TOL = 1e-6
MATERIAL_GAIN = 1e-4
STEP_SCALE_CURVATURE = 0.25
NEAR_FLAT_ABS_TOL = 1e-6
FINITE_RATE_PASS = 0.95
NEGATIVE_RATE_PASS = 0.80
APPENDIX_L_PARAMS = ["ppremium", "chi"]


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


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    return proc.stdout.strip() or "UNKNOWN"


def evaluate(mod: Any, vector: np.ndarray) -> dict[str, Any]:
    comp = D404.evaluate_components(mod, vector)
    return {
        "lprior": comp["lprior"],
        "llike": comp["llike"],
        "lprob": comp["lprob"],
        "all_finite": comp["all_finite"],
        "error": comp["error"],
    }


def load_candidate(path: Path) -> tuple[list[str], np.ndarray, dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    names = [str(name) for name in payload["parameter_names"]]
    vector = np.asarray(payload["candidate_vector"], dtype=float)
    summary = dict(payload.get("summary", {}))
    return names, vector, summary


def save_candidate(names: list[str], vector: np.ndarray, summary: dict[str, Any]) -> tuple[Path, Path]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    json_path = LOCAL / "d409_appendix_l_larger_scale_candidate.json"
    npz_path = LOCAL / "d409_appendix_l_larger_scale_candidate.npz"
    payload = {
        "candidate": "d401_v2_forward_rp_qp",
        "parameter_names": names,
        "candidate_vector": [float(x) for x in vector],
        "summary": summary,
        "nonclaims": ["not_posterior_mode", "not_hessian_or_covariance", "not_table_l8_or_figure_l16_l17_replication", "not_mcmc"],
    }
    json_path.write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    np.savez(npz_path, parameter_names=np.asarray(names, dtype=object), candidate_vector=np.asarray(vector, dtype=float))
    return json_path, npz_path


def profile_targets(names: list[str]) -> list[dict[str, Any]]:
    profile_rows = read_tsv(D408_PROFILE)
    half_rows = read_tsv(D408_HALF)
    by_param: dict[str, dict[str, Any]] = {}
    for row in profile_rows:
        if row.get("multiplier") == "0.0" or row.get("all_finite") != "True":
            continue
        name = row["parameter"]
        gain = float(row["gain_vs_center"])
        if gain <= MATERIAL_GAIN:
            continue
        current = by_param.get(name)
        if current is None or gain > float(current["best_gain"]):
            by_param[name] = {
                "parameter": name,
                "parameter_index": names.index(name) if name in names else -1,
                "best_gain": gain,
                "best_multiplier": float(row["multiplier"]),
                "best_direction": "plus" if float(row["multiplier"]) > 0 else "minus",
                "profile_scale": float(row["proposal_scale"]),
                "is_appendix_l_parameter": name in APPENDIX_L_PARAMS,
            }
    half_best: dict[str, float] = {}
    for row in half_rows:
        if row.get("all_finite") != "True":
            continue
        name = row["parameter"]
        gain = float(row["gain_vs_center"])
        half_best[name] = max(half_best.get(name, -math.inf), gain)
    targets = []
    for row in by_param.values():
        row["half_best_gain"] = half_best.get(str(row["parameter"]), -math.inf)
        if row["half_best_gain"] > MATERIAL_GAIN or row["is_appendix_l_parameter"]:
            targets.append(row)
    targets.sort(key=lambda row: (1000 if row["is_appendix_l_parameter"] else 0) + float(row["best_gain"]), reverse=True)
    return targets


def construct_candidate(mod: Any, names: list[str], vector: np.ndarray, targets: list[dict[str, Any]]) -> tuple[np.ndarray, dict[str, Any], list[dict[str, Any]]]:
    current = vector.copy()
    current_comp = evaluate(mod, current)
    trace: list[dict[str, Any]] = []
    if not current_comp["all_finite"]:
        return current, current_comp, trace
    bounds = D404.bounds_for(mod, len(names))
    eval_count = 1
    accepted = 0
    nonfinite = 0
    for repair_round in range(1, MAX_ROUNDS + 1):
        accepted_round = 0
        for target in targets:
            idx = int(target["parameter_index"])
            if idx < 0:
                continue
            name = names[idx]
            sign = 1 if target["best_direction"] == "plus" else -1
            lower, upper = bounds[idx]
            base_step = D404.local_step(float(current[idx]), lower, upper)
            best_trial: dict[str, Any] | None = None
            for multiplier in MULTIPLIERS:
                if eval_count >= MAX_EVALS:
                    break
                trial, trial_value, move_status = D404.clipped_perturb(current, idx, sign, multiplier * base_step, lower, upper)
                comp = evaluate(mod, trial)
                eval_count += 1
                if not comp["all_finite"]:
                    nonfinite += 1
                gain = float(comp["lprob"] - current_comp["lprob"]) if comp["all_finite"] else -math.inf
                row = {
                    "construction_round": repair_round,
                    "parameter_index": idx,
                    "parameter": name,
                    "is_appendix_l_parameter": name in APPENDIX_L_PARAMS,
                    "direction": target["best_direction"],
                    "multiplier": multiplier,
                    "base_value": float(current[idx]),
                    "trial_value": trial_value,
                    "lprior": comp["lprior"],
                    "llike": comp["llike"],
                    "lprob": comp["lprob"],
                    "gain_vs_current": gain,
                    "all_finite": comp["all_finite"],
                    "move_status": move_status,
                    "accepted": False,
                    "error": comp["error"],
                }
                trace.append(row)
                if comp["all_finite"] and gain > IMPROVEMENT_TOL:
                    if best_trial is None or comp["lprob"] > best_trial["comp"]["lprob"]:
                        best_trial = {"trial": trial, "comp": comp, "row_index": len(trace) - 1}
            if best_trial is not None:
                current = best_trial["trial"]
                current_comp = best_trial["comp"]
                trace[best_trial["row_index"]]["accepted"] = True
                accepted += 1
                accepted_round += 1
            if eval_count >= MAX_EVALS:
                break
        if accepted_round == 0 or eval_count >= MAX_EVALS:
            break
    current_comp["eval_count"] = eval_count
    current_comp["accepted_step_count"] = accepted
    current_comp["nonfinite_proposal_count"] = nonfinite
    current_comp["hit_eval_cap"] = eval_count >= MAX_EVALS
    return current, current_comp, trace


def classify_curvature(curvature: float, all_finite: bool, move_status: str) -> str:
    if not all_finite:
        return "nonfinite"
    if "no_movement" in move_status:
        return "boundary_no_movement"
    if curvature < -NEAR_FLAT_ABS_TOL:
        return "negative"
    if curvature > NEAR_FLAT_ABS_TOL:
        return "positive"
    return "near_flat"


def curvature_table(mod: Any, names: list[str], vector: np.ndarray) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]:
    rows: list[dict[str, Any]] = []
    base = evaluate(mod, vector)
    if not base["all_finite"]:
        return {"post_all_finite": False, "post_error": base["error"]}, rows, []
    bounds = D404.bounds_for(mod, len(names))
    counts = {"finite": 0, "negative": 0, "positive": 0, "near_flat": 0, "nonfinite": 0, "boundary_no_movement": 0}
    curvature_values: list[float] = []
    worst_positive: list[tuple[str, float]] = []
    most_negative: list[tuple[str, float]] = []
    for idx, name in enumerate(names):
        lower, upper = bounds[idx]
        step = D404.local_step(float(vector[idx]), lower, upper) * STEP_SCALE_CURVATURE
        minus_vec, minus_value, minus_status = D404.clipped_perturb(vector, idx, -1, step, lower, upper)
        plus_vec, plus_value, plus_status = D404.clipped_perturb(vector, idx, 1, step, lower, upper)
        minus = evaluate(mod, minus_vec)
        plus = evaluate(mod, plus_vec)
        finite_pair = bool(minus["all_finite"] and plus["all_finite"])
        actual_minus_step = float(vector[idx] - minus_value)
        actual_plus_step = float(plus_value - vector[idx])
        symmetric_step_ok = bool(actual_minus_step > 0 and actual_plus_step > 0 and abs(actual_minus_step - actual_plus_step) <= max(1e-10, 0.02 * max(actual_minus_step, actual_plus_step)))
        if finite_pair and symmetric_step_ok:
            denom = 0.5 * (actual_minus_step + actual_plus_step)
            curvature = float((plus["lprob"] - 2.0 * base["lprob"] + minus["lprob"]) / (denom * denom))
        else:
            curvature = math.nan
        move_status = f"minus:{minus_status};plus:{plus_status};symmetric:{symmetric_step_ok}"
        status = classify_curvature(curvature, finite_pair and symmetric_step_ok and math.isfinite(curvature), move_status)
        counts[status] = counts.get(status, 0) + 1
        if finite_pair and symmetric_step_ok and math.isfinite(curvature):
            counts["finite"] += 1
            curvature_values.append(curvature)
            if curvature > NEAR_FLAT_ABS_TOL:
                worst_positive.append((name, curvature))
            elif curvature < -NEAR_FLAT_ABS_TOL:
                most_negative.append((name, curvature))
        else:
            if status != "nonfinite":
                counts["nonfinite"] += 1
        rows.append(
            {
                "candidate": "d401_v2_forward_rp_qp",
                "parameter_index": idx,
                "parameter": name,
                "is_appendix_l_parameter": name in APPENDIX_L_PARAMS,
                "center_value": float(vector[idx]),
                "step": step,
                "minus_value": minus_value,
                "plus_value": plus_value,
                "minus_lprob": minus["lprob"],
                "center_lprob": base["lprob"],
                "plus_lprob": plus["lprob"],
                "diagonal_curvature": curvature,
                "curvature_status": status,
                "finite_pair": finite_pair,
                "symmetric_step_ok": symmetric_step_ok,
                "move_status": move_status,
                "minus_error": minus["error"],
                "plus_error": plus["error"],
            }
        )
    ndim = len(names)
    finite_rate = counts["finite"] / ndim if ndim else 0.0
    negative_rate = counts["negative"] / ndim if ndim else 0.0
    worst_positive.sort(key=lambda item: item[1], reverse=True)
    most_negative.sort(key=lambda item: item[1])
    status = "proposal_feasible_candidate" if finite_rate >= FINITE_RATE_PASS and negative_rate >= NEGATIVE_RATE_PASS else "curvature_partial" if finite_rate > 0.0 else "curvature_blocked"
    summary = {
        "post_curvature_status": status,
        "post_lprior": base["lprior"],
        "post_llike": base["llike"],
        "post_lprob": base["lprob"],
        "post_all_finite": base["all_finite"],
        "finite_curvature_count": counts["finite"],
        "dimension_count": ndim,
        "finite_curvature_rate": finite_rate,
        "negative_curvature_count": counts["negative"],
        "negative_curvature_rate": negative_rate,
        "positive_curvature_count": counts["positive"],
        "positive_curvature_rate": counts["positive"] / ndim if ndim else 0.0,
        "near_flat_curvature_count": counts["near_flat"],
        "near_flat_curvature_rate": counts["near_flat"] / ndim if ndim else 0.0,
        "nonfinite_or_nonsymmetric_count": counts["nonfinite"],
        "boundary_no_movement_count": counts["boundary_no_movement"],
        "curvature_min": min(curvature_values) if curvature_values else math.nan,
        "curvature_median": float(np.median(np.asarray(curvature_values))) if curvature_values else math.nan,
        "curvature_max": max(curvature_values) if curvature_values else math.nan,
        "worst_positive_parameters": ";".join(f"{name}:{value:.8g}" for name, value in worst_positive[:15]),
        "most_negative_parameters": ";".join(f"{name}:{value:.8g}" for name, value in most_negative[:15]),
        "appendix_l_curvature": ";".join(
            f"{row['parameter']}:{row['curvature_status']}:{float(row['diagonal_curvature']):.8g}"
            for row in rows
            if row["parameter"] in APPENDIX_L_PARAMS and math.isfinite(float(row["diagonal_curvature"]))
        ),
    }
    return summary, rows, [row for row in rows if row["parameter"] in APPENDIX_L_PARAMS]


def run_construction() -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    summary: dict[str, Any] = {"candidate": "d401_v2_forward_rp_qp", "setup_status": "not_run", "construction_status": "not_run", "error": "", "traceback_tail": ""}
    try:
        d407 = json.loads(D407_RESULT.read_text(encoding="utf-8"))
        candidate_json = ROOT / d407["summary"]["repaired_candidate_json"]
        names, vector, candidate_summary = load_candidate(candidate_json)
        targets = profile_targets(names)
        if not targets:
            summary.update({"setup_status": "blocked", "construction_status": "blocked_no_profile_targets"})
            return summary, [], [], [], []
        mod, loaded, _obs_cov = D404.setup_model(D404.SELECTED_YAML, D404.DATA_PATH)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if prior_names != names:
            summary.update({"setup_status": "OK", "construction_status": "blocked_parameter_name_mismatch"})
            return summary, targets, [], [], []
        base = evaluate(mod, vector)
        if not base["all_finite"]:
            summary.update({"setup_status": "OK", "construction_status": "blocked_nonfinite_base", "base_error": base["error"]})
            return summary, targets, [], [], []
        constructed, comp, trace = construct_candidate(mod, names, vector, targets)
        post_summary, curvature_rows, appendix_l_rows = curvature_table(mod, names, constructed)
        moved = np.abs(constructed - vector)
        moved_idx = np.where(moved > 1e-12)[0]
        top = sorted([(names[i], float(moved[i])) for i in moved_idx], key=lambda item: item[1], reverse=True)[:20]
        lprob_gain = float(comp["lprob"] - base["lprob"]) if comp.get("all_finite") else -math.inf
        d407_summary = d407.get("summary", {})
        d407_negative = int(d407_summary.get("post_negative_curvature_count", d407_summary.get("negative_curvature_count", 0)) or 0)
        d407_nonfinite = int(d407_summary.get("post_nonfinite_or_nonsymmetric_count", d407_summary.get("nonfinite_or_nonsymmetric_count", 0)) or 0)
        post_negative = int(post_summary.get("negative_curvature_count", 0) or 0)
        post_nonfinite = int(post_summary.get("nonfinite_or_nonsymmetric_count", 0) or 0)
        curvature_improved = post_negative > d407_negative or post_nonfinite < d407_nonfinite
        lprob_improved = bool(comp.get("all_finite") and lprob_gain > IMPROVEMENT_TOL)
        status = "proposal_feasible_candidate" if post_summary.get("post_curvature_status") == "proposal_feasible_candidate" else "lprob_and_curvature_improved" if lprob_improved and curvature_improved else "lprob_improved_curvature_not_improved" if lprob_improved else "construction_no_lprob_improvement"
        summary.update(
            {
                "setup_status": "OK",
                "construction_status": status,
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                "target_count": len(targets),
                "target_parameters": ",".join(str(row["parameter"]) for row in targets),
                "d407_candidate_json": rel(candidate_json),
                "d407_candidate_json_sha256": sha256(candidate_json),
                "d407_lprior": base["lprior"],
                "d407_llike": base["llike"],
                "d407_lprob": base["lprob"],
                "constructed_lprior": comp.get("lprior"),
                "constructed_llike": comp.get("llike"),
                "constructed_lprob": comp.get("lprob"),
                "constructed_lprob_gain": lprob_gain,
                "constructed_all_finite": comp.get("all_finite"),
                "eval_count": comp.get("eval_count"),
                "accepted_step_count": comp.get("accepted_step_count"),
                "nonfinite_proposal_count": comp.get("nonfinite_proposal_count"),
                "hit_eval_cap": comp.get("hit_eval_cap"),
                "moved_parameter_count": int(len(moved_idx)),
                "top_moved_parameters": ";".join(f"{name}:{delta:.8g}" for name, delta in top),
                "d407_negative_curvature_count": d407_negative,
                "post_negative_curvature_count": post_negative,
                "d407_nonfinite_or_nonsymmetric_count": d407_nonfinite,
                "post_nonfinite_or_nonsymmetric_count": post_nonfinite,
                "curvature_improved": curvature_improved,
                **post_summary,
            }
        )
        json_path, npz_path = save_candidate(names, constructed, summary)
        summary["constructed_candidate_json"] = rel(json_path)
        summary["constructed_candidate_npz"] = rel(npz_path)
        summary["constructed_candidate_json_sha256"] = sha256(json_path)
        summary["constructed_candidate_npz_sha256"] = sha256(npz_path)
        return summary, targets, trace, curvature_rows, appendix_l_rows
    except Exception as exc:  # noqa: BLE001
        summary["setup_status"] = "ERROR"
        summary["construction_status"] = "blocked_exception"
        summary["error"] = f"{type(exc).__name__}: {exc}"
        summary["traceback_tail"] = "\n".join(traceback.format_exc().splitlines()[-80:])
        return summary, [], [], [], []


def determine_verdict(summary: dict[str, Any]) -> tuple[str, str]:
    status = str(summary.get("construction_status", "unknown"))
    if status == "proposal_feasible_candidate":
        return (
            "D409_APPENDIX_L_LARGER_SCALE_CONSTRUCTION_PROPOSAL_FEASIBLE_D410_NOMINATED",
            "D410 bounded Appendix L proposal/covariance construction from D409 candidate",
        )
    if status == "lprob_and_curvature_improved":
        return (
            "D409_APPENDIX_L_LARGER_SCALE_CONSTRUCTION_IMPROVED_D410_NOMINATED",
            "D410 rerun profile/curvature readiness or continue bounded mode protocol from D409 candidate",
        )
    if status == "lprob_improved_curvature_not_improved":
        return (
            "D409_APPENDIX_L_LPROB_IMPROVED_CURVATURE_NOT_IMPROVED_D410_NOMINATED",
            "D410 write persistent stationarity blocker or design formal bounded mode protocol",
        )
    return (
        "D409_APPENDIX_L_LARGER_SCALE_CONSTRUCTION_BLOCKED",
        "D410 source-backed stationarity blocker certificate for Appendix L",
    )


def build_stop_audit(next_frontier: str) -> list[dict[str, Any]]:
    return [
        {"audit_question": "active_goal_final_gates_pass", "answer": "no", "evidence": "D409 is bounded construction only; final code/report gates are not passed"},
        {"audit_question": "declared_time_or_budget_frontier_exhausted", "answer": "no", "evidence": "D409 is bounded and does not exhaust the active multi-phase goal"},
        {"audit_question": "every_safe_next_frontier_has_true_blocker_certificate", "answer": "no", "evidence": next_frontier},
        {"audit_question": "senior_pi_decision_or_permission_boundary_crossed", "answer": "no", "evidence": "D410 can patch/review the next bounded frontier or write a blocker certificate before posterior/MCMC"},
        {"audit_question": "environment_prevents_all_independent_safe_work", "answer": "no", "evidence": "D409 package-local construction diagnostic ran or localized a concrete blocker"},
    ]


def write_markdown(result: dict[str, Any], summary: dict[str, Any], next_frontier: str) -> None:
    verdict = str(result["verdict"])
    PHASE_RESULT.write_text(
        f"""# D409 Appendix L Larger-Scale Bounded Mode-Construction Result

Date: 2026-07-04 HKT

Verdict:

```text
{verdict}
```

D409 used D408 persistent profile directions for a larger-scale bounded
candidate-construction pass and recomputed full diagonal curvature.

Primary numerical status:

```text
construction_status = {summary.get("construction_status")}
target_parameters = {summary.get("target_parameters")}
d407_lprob = {summary.get("d407_lprob")}
constructed_lprob = {summary.get("constructed_lprob")}
constructed_lprob_gain = {summary.get("constructed_lprob_gain")}
accepted_step_count = {summary.get("accepted_step_count")}
eval_count = {summary.get("eval_count")}
post_curvature_status = {summary.get("post_curvature_status")}
d407_negative_curvature_count = {summary.get("d407_negative_curvature_count")}
post_negative_curvature_count = {summary.get("post_negative_curvature_count")}
d407_nonfinite_or_nonsymmetric_count = {summary.get("d407_nonfinite_or_nonsymmetric_count")}
post_nonfinite_or_nonsymmetric_count = {summary.get("post_nonfinite_or_nonsymmetric_count")}
worst_positive_parameters = {summary.get("worst_positive_parameters") or "none"}
appendix_l_curvature = {summary.get("appendix_l_curvature") or "none"}
```

Primary diagnostics:

```text
run/d409_direction_targets.tsv
run/d409_larger_scale_trace.tsv
run/d409_post_construction_curvature_table.tsv
run/d409_appendix_l_post_construction_slice.tsv
local_outputs/d409_appendix_l_larger_scale_candidate.json
local_outputs/d409_appendix_l_larger_scale_candidate.npz
run/d409_stop_audit.tsv
run/d409_appendix_l_larger_scale_mode_construction_result.json
```

Next frontier: {next_frontier}.

Stop audit: D409 is not overall BGS committee-submission completion. The active
goal final gates are not passed, and a safe next frontier is named.

Nonclaims: D409 does not establish posterior convergence, a true posterior
mode, positive-definite covariance, MCMC readiness, Table L.8 replication,
Figure L.16--L.17 replication, exact author code, paper error, or final BGS
committee-submission completion.
""",
        encoding="utf-8",
    )
    READOUT.write_text(
        f"""# Senior-PI Readout: D409 Appendix L

Verdict: `{verdict}`.

D409 acts on the D408 candidate-repair-insufficiency diagnosis. It may improve
the warm-start candidate, but it remains below posterior, covariance, and
replication evidence.

Next scientifically legitimate step: {next_frontier}.

This remains a phase result, not overall BGS goal completion.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D409 Node 001: Larger-Scale Mode Construction

- Node type: bounded larger-scale candidate construction.
- Verdict: `{verdict}`.
- Nonclaim: no posterior mode, Hessian, covariance, MCMC, Table L.8, Figure
  L.16--L.17, exact author-code, paper-error, or final-BGS claim.
- Next frontier: {next_frontier}.
""",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D409",
        "objective": "Appendix L larger-scale bounded mode construction",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "multipliers": MULTIPLIERS,
        "max_rounds": MAX_ROUNDS,
        "max_evals": MAX_EVALS,
        "nonclaims": ["no_posterior_mode", "no_covariance", "no_mcmc", "no_table_l8_or_figure_l16_l17_replication", "no_final_bgs_completion"],
    }
    required = [PLAN, D404_SCRIPT, D407_RESULT, D407_CURVATURE, D408_RESULT, D408_PROFILE, D408_HALF]
    missing = [path for path in required if not path.exists()]
    if missing:
        next_frontier = "D410 missing-input repair before further Appendix L work"
        result.update({"verdict": "D409_APPENDIX_L_LARGER_SCALE_CONSTRUCTION_BLOCKED_MISSING_INPUTS", "missing": [rel(path) for path in missing], "next_frontier": next_frontier, "wall_time_seconds": round(time.time() - started, 6)})
        write_tsv(STOP_AUDIT_TSV, build_stop_audit(next_frontier), ["audit_question", "answer", "evidence"])
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1

    global D404
    D404 = load_module(D404_SCRIPT, "d409_d404_runner")
    summary, targets, trace, curvature_rows, appendix_l_rows = run_construction()
    verdict, next_frontier = determine_verdict(summary)
    stop_rows = build_stop_audit(next_frontier)

    target_fields = ["parameter", "parameter_index", "best_gain", "best_multiplier", "best_direction", "profile_scale", "is_appendix_l_parameter", "half_best_gain"]
    trace_fields = ["construction_round", "parameter_index", "parameter", "is_appendix_l_parameter", "direction", "multiplier", "base_value", "trial_value", "lprior", "llike", "lprob", "gain_vs_current", "all_finite", "move_status", "accepted", "error"]
    curvature_fields = ["candidate", "parameter_index", "parameter", "is_appendix_l_parameter", "center_value", "step", "minus_value", "plus_value", "minus_lprob", "center_lprob", "plus_lprob", "diagonal_curvature", "curvature_status", "finite_pair", "symmetric_step_ok", "move_status", "minus_error", "plus_error"]
    summary_fields = [
        "candidate",
        "setup_status",
        "construction_status",
        "loaded_rows",
        "target_count",
        "target_parameters",
        "d407_candidate_json",
        "d407_candidate_json_sha256",
        "d407_lprior",
        "d407_llike",
        "d407_lprob",
        "constructed_lprior",
        "constructed_llike",
        "constructed_lprob",
        "constructed_lprob_gain",
        "constructed_all_finite",
        "eval_count",
        "accepted_step_count",
        "nonfinite_proposal_count",
        "hit_eval_cap",
        "moved_parameter_count",
        "top_moved_parameters",
        "post_curvature_status",
        "finite_curvature_count",
        "dimension_count",
        "finite_curvature_rate",
        "negative_curvature_count",
        "negative_curvature_rate",
        "positive_curvature_count",
        "positive_curvature_rate",
        "near_flat_curvature_count",
        "near_flat_curvature_rate",
        "nonfinite_or_nonsymmetric_count",
        "boundary_no_movement_count",
        "d407_negative_curvature_count",
        "post_negative_curvature_count",
        "d407_nonfinite_or_nonsymmetric_count",
        "post_nonfinite_or_nonsymmetric_count",
        "curvature_improved",
        "curvature_min",
        "curvature_median",
        "curvature_max",
        "worst_positive_parameters",
        "most_negative_parameters",
        "appendix_l_curvature",
        "constructed_candidate_json",
        "constructed_candidate_npz",
        "constructed_candidate_json_sha256",
        "constructed_candidate_npz_sha256",
        "error",
        "traceback_tail",
    ]
    write_tsv(TARGET_TSV, targets, target_fields)
    write_tsv(TRACE_TSV, trace, trace_fields)
    write_tsv(CURVATURE_TSV, curvature_rows, curvature_fields)
    write_tsv(APPENDIX_L_TSV, appendix_l_rows, curvature_fields)
    write_tsv(SUMMARY_TSV, [summary], summary_fields)
    write_tsv(STOP_AUDIT_TSV, stop_rows, ["audit_question", "answer", "evidence"])

    artifacts = [PLAN, D404_SCRIPT, D407_RESULT, D407_CURVATURE, D408_RESULT, D408_PROFILE, D408_HALF, TARGET_TSV, TRACE_TSV, CURVATURE_TSV, APPENDIX_L_TSV, SUMMARY_TSV, STOP_AUDIT_TSV, RESULT_JSON, PHASE_RESULT, READOUT, NODE_CARD]
    if summary.get("constructed_candidate_json"):
        artifacts.append(ROOT / str(summary["constructed_candidate_json"]))
    if summary.get("constructed_candidate_npz"):
        artifacts.append(ROOT / str(summary["constructed_candidate_npz"]))
    manifest = [{"artifact": path.name, "path": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else "", "bytes": path.stat().st_size if path.exists() else 0} for path in artifacts]
    write_tsv(MANIFEST_TSV, manifest, ["artifact", "path", "exists", "sha256", "bytes"])

    result.update(
        {
            "verdict": verdict,
            "summary": summary,
            "target_table": rel(TARGET_TSV),
            "trace_table": rel(TRACE_TSV),
            "post_construction_curvature_table": rel(CURVATURE_TSV),
            "appendix_l_table": rel(APPENDIX_L_TSV),
            "summary_table": rel(SUMMARY_TSV),
            "stop_audit": rel(STOP_AUDIT_TSV),
            "artifact_manifest": rel(MANIFEST_TSV),
            "phase_result": rel(PHASE_RESULT),
            "senior_readout": rel(READOUT),
            "next_frontier": next_frontier,
            "wall_time_seconds": round(time.time() - started, 6),
        }
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    write_markdown(result, summary, next_frontier)
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0 if str(summary.get("construction_status", "")).startswith("proposal_feasible") or "improved" in str(summary.get("construction_status", "")) else 2


if __name__ == "__main__":
    raise SystemExit(main())
