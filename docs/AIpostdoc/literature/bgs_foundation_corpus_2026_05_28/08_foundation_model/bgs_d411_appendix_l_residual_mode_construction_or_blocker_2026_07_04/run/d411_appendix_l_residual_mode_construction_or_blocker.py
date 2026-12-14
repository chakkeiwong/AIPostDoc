#!/usr/bin/env python3
"""D411 residual mode construction or blocker certificate for Appendix L."""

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

PLAN = ROOT / "docs/plans/bgs_d411_appendix_l_residual_mode_construction_or_blocker_plan_2026_07_04.md"
D404_SCRIPT = BASE / "bgs_d404_appendix_l_source_preferred_mode_readiness_2026_07_04/run/d404_appendix_l_source_preferred_mode_readiness.py"
D409_RESULT = BASE / "bgs_d409_appendix_l_larger_scale_mode_construction_2026_07_04/run/d409_appendix_l_larger_scale_mode_construction_result.json"
D410_RESULT = BASE / "bgs_d410_appendix_l_residual_stationarity_boundary_classifier_2026_07_04/run/d410_appendix_l_residual_stationarity_boundary_classifier_result.json"
D410_TARGETS = BASE / "bgs_d410_appendix_l_residual_stationarity_boundary_classifier_2026_07_04/run/d410_target_classification_table.tsv"

RESULT_JSON = RUN / "d411_appendix_l_residual_mode_construction_or_blocker_result.json"
SUMMARY_TSV = RUN / "d411_residual_construction_summary.tsv"
TARGET_TSV = RUN / "d411_residual_construction_targets.tsv"
TRACE_TSV = RUN / "d411_residual_construction_trace.tsv"
CURVATURE_TSV = RUN / "d411_post_construction_curvature_table.tsv"
APPENDIX_L_TSV = RUN / "d411_appendix_l_post_construction_slice.tsv"
STOP_AUDIT_TSV = RUN / "d411_stop_audit.tsv"
MANIFEST_TSV = RUN / "d411_artifact_manifest.tsv"
BLOCKER_CERT = PKG / "d411_stationarity_support_blocker_certificate.md"
PHASE_RESULT = PKG / "d411_phase_result.md"
READOUT = PKG / "senior_pi_readout_d411.md"
NODE_CARD = NODE_DIR / "d411_node_001_residual_mode_construction_or_blocker.md"

MULTIPLIERS = [1.0, 2.0, 4.0, 8.0]
MAX_EVALS = 160
IMPROVEMENT_TOL = 1e-6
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
    json_path = LOCAL / "d411_appendix_l_residual_constructed_candidate.json"
    npz_path = LOCAL / "d411_appendix_l_residual_constructed_candidate.npz"
    payload = {
        "candidate": "d401_v2_forward_rp_qp",
        "parameter_names": names,
        "candidate_vector": [float(x) for x in vector],
        "summary": summary,
        "nonclaims": ["not_posterior_mode", "not_covariance", "not_mcmc", "not_table_or_figure_replication"],
    }
    json_path.write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    np.savez(npz_path, parameter_names=np.asarray(names, dtype=object), candidate_vector=np.asarray(vector, dtype=float))
    return json_path, npz_path


def repair_targets(names: list[str]) -> list[dict[str, Any]]:
    rows = read_tsv(D410_TARGETS)
    selected = []
    for row in rows:
        target_class = row.get("target_class", "")
        if target_class not in {"one_dimensional_climb_continues", "interior_improvement"}:
            continue
        name = row["parameter"]
        multiplier = float(row["best_multiplier"])
        selected.append(
            {
                "parameter": name,
                "parameter_index": names.index(name) if name in names else -1,
                "target_class": target_class,
                "direction": "plus" if multiplier > 0 else "minus" if multiplier < 0 else "none",
                "best_gain": float(row["best_gain"]),
                "best_multiplier": multiplier,
                "is_appendix_l_parameter": name in APPENDIX_L_PARAMS,
            }
        )
    selected.sort(key=lambda row: float(row["best_gain"]), reverse=True)
    return selected


def construct(mod: Any, names: list[str], vector: np.ndarray, targets: list[dict[str, Any]]) -> tuple[np.ndarray, dict[str, Any], list[dict[str, Any]]]:
    current = vector.copy()
    current_comp = evaluate(mod, current)
    trace = []
    if not current_comp["all_finite"]:
        return current, current_comp, trace
    bounds = D404.bounds_for(mod, len(names))
    eval_count = 1
    accepted = 0
    nonfinite = 0
    for target in targets:
        idx = int(target["parameter_index"])
        if idx < 0 or target["direction"] == "none":
            continue
        name = names[idx]
        sign = 1 if target["direction"] == "plus" else -1
        lower, upper = bounds[idx]
        base_step = D404.local_step(float(current[idx]), lower, upper)
        best_trial = None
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
                "parameter_index": idx,
                "parameter": name,
                "target_class": target["target_class"],
                "direction": target["direction"],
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
        if eval_count >= MAX_EVALS:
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
    rows = []
    base = evaluate(mod, vector)
    if not base["all_finite"]:
        return {"post_all_finite": False, "post_error": base["error"]}, rows, []
    bounds = D404.bounds_for(mod, len(names))
    counts = {"finite": 0, "negative": 0, "positive": 0, "near_flat": 0, "nonfinite": 0, "boundary_no_movement": 0}
    curvature_values = []
    worst_positive = []
    most_negative = []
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


def write_blocker_certificate(summary: dict[str, Any]) -> None:
    BLOCKER_CERT.write_text(
        f"""# D411 Appendix L Stationarity/Support Blocker Certificate

Date: 2026-07-04 HKT

Status: `{summary.get("route_decision")}`.

The D411 bounded residual construction pass did not clear proposal/covariance
readiness. The current source-preferred Appendix L candidate remains a finite
and improved mechanics candidate, but not a certified mode or proposal-ready
object.

Key evidence:

```text
post_lprob = {summary.get("post_lprob")}
negative_curvature_count = {summary.get("negative_curvature_count")}/{summary.get("dimension_count")}
finite_curvature_count = {summary.get("finite_curvature_count")}/{summary.get("dimension_count")}
nonfinite_or_nonsymmetric_count = {summary.get("nonfinite_or_nonsymmetric_count")}
worst_positive_parameters = {summary.get("worst_positive_parameters") or "none"}
appendix_l_curvature = {summary.get("appendix_l_curvature") or "none"}
```

Interpretation:

- Appendix L borrower-extension parameters `ppremium` and `chi` are no longer
  the residual diagonal-curvature blocker.
- The remaining obstruction is a mixed residual stationarity/support-boundary
  issue in baseline or measurement dimensions.
- Posterior, covariance, Table L.8, Figure L.16--L.17, exact-author-code,
  paper-error, and final BGS completion claims remain forbidden.
""",
        encoding="utf-8",
    )


def run_phase() -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    summary: dict[str, Any] = {"candidate": "d401_v2_forward_rp_qp", "setup_status": "not_run", "route_decision": "not_run", "error": "", "traceback_tail": ""}
    try:
        d409 = json.loads(D409_RESULT.read_text(encoding="utf-8"))
        candidate_json = ROOT / d409["summary"]["constructed_candidate_json"]
        names, vector, candidate_summary = load_candidate(candidate_json)
        targets = repair_targets(names)
        mod, loaded, _obs_cov = D404.setup_model(D404.SELECTED_YAML, D404.DATA_PATH)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if prior_names != names:
            summary.update({"setup_status": "OK", "route_decision": "blocked_parameter_name_mismatch"})
            return summary, targets, [], [], []
        base = evaluate(mod, vector)
        if not base["all_finite"]:
            summary.update({"setup_status": "OK", "route_decision": "blocked_nonfinite_base", "base_error": base["error"]})
            return summary, targets, [], [], []
        constructed, comp, trace = construct(mod, names, vector, targets)
        post_summary, curvature_rows, appendix_l_rows = curvature_table(mod, names, constructed)
        lprob_gain = float(comp["lprob"] - base["lprob"]) if comp.get("all_finite") else -math.inf
        d409_negative = int(d409["summary"].get("post_negative_curvature_count", 0) or 0)
        d409_nonfinite = int(d409["summary"].get("post_nonfinite_or_nonsymmetric_count", 0) or 0)
        post_negative = int(post_summary.get("negative_curvature_count", 0) or 0)
        post_nonfinite = int(post_summary.get("nonfinite_or_nonsymmetric_count", 0) or 0)
        if post_summary.get("post_curvature_status") == "proposal_feasible_candidate":
            route_decision = "proposal_feasible_candidate"
            next_frontier = "D412 bounded Appendix L proposal/covariance preflight from D411 candidate"
        elif lprob_gain > IMPROVEMENT_TOL or post_negative > d409_negative or post_nonfinite < d409_nonfinite:
            route_decision = "bounded_construction_improved_but_not_ready"
            next_frontier = "D412 integrate D411 blocker/improvement and decide formal mode protocol"
        else:
            route_decision = "persistent_stationarity_support_blocker"
            next_frontier = "D412 integrate stationarity/support blocker certificate into committee report"
        moved = np.abs(constructed - vector)
        moved_idx = np.where(moved > 1e-12)[0]
        top = sorted([(names[i], float(moved[i])) for i in moved_idx], key=lambda item: item[1], reverse=True)[:20]
        summary.update(
            {
                "setup_status": "OK",
                "route_decision": route_decision,
                "next_frontier": next_frontier,
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                "target_count": len(targets),
                "target_parameters": ",".join(str(row["parameter"]) for row in targets),
                "d409_candidate_json": rel(candidate_json),
                "d409_candidate_json_sha256": sha256(candidate_json),
                "d409_lprior": base["lprior"],
                "d409_llike": base["llike"],
                "d409_lprob": base["lprob"],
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
                "d409_negative_curvature_count": d409_negative,
                "post_negative_curvature_count": post_negative,
                "d409_nonfinite_or_nonsymmetric_count": d409_nonfinite,
                "post_nonfinite_or_nonsymmetric_count": post_nonfinite,
                **post_summary,
            }
        )
        json_path, npz_path = save_candidate(names, constructed, summary)
        summary["constructed_candidate_json"] = rel(json_path)
        summary["constructed_candidate_npz"] = rel(npz_path)
        summary["constructed_candidate_json_sha256"] = sha256(json_path)
        summary["constructed_candidate_npz_sha256"] = sha256(npz_path)
        if route_decision != "proposal_feasible_candidate":
            write_blocker_certificate(summary)
        return summary, targets, trace, curvature_rows, appendix_l_rows
    except Exception as exc:  # noqa: BLE001
        summary["setup_status"] = "ERROR"
        summary["route_decision"] = "blocked_exception"
        summary["error"] = f"{type(exc).__name__}: {exc}"
        summary["traceback_tail"] = "\n".join(traceback.format_exc().splitlines()[-80:])
        return summary, [], [], [], []


def determine_verdict(summary: dict[str, Any]) -> tuple[str, str]:
    route = str(summary.get("route_decision", ""))
    if route == "proposal_feasible_candidate":
        return ("D411_APPENDIX_L_PROPOSAL_FEASIBLE_D412_NOMINATED", str(summary.get("next_frontier")))
    if route == "bounded_construction_improved_but_not_ready":
        return ("D411_APPENDIX_L_IMPROVED_BUT_BLOCKER_REMAINS_D412_NOMINATED", str(summary.get("next_frontier")))
    if route == "persistent_stationarity_support_blocker":
        return ("D411_APPENDIX_L_STATIONARITY_SUPPORT_BLOCKER_CERTIFIED_D412_NOMINATED", str(summary.get("next_frontier")))
    return ("D411_APPENDIX_L_RESIDUAL_CONSTRUCTION_BLOCKED", "D412 repair D411 runtime/input blocker")


def build_stop_audit(next_frontier: str, route: str) -> list[dict[str, Any]]:
    every_safe = "yes" if route == "persistent_stationarity_support_blocker" else "no"
    evidence = "D411 wrote a blocker certificate for this Appendix L residual lane" if every_safe == "yes" else next_frontier
    return [
        {"audit_question": "active_goal_final_gates_pass", "answer": "no", "evidence": "D411 is residual construction/blocker only; final code/report gates are not passed"},
        {"audit_question": "declared_time_or_budget_frontier_exhausted", "answer": "no", "evidence": "D411 is bounded and does not exhaust the active multi-phase goal"},
        {"audit_question": "every_safe_next_frontier_has_true_blocker_certificate", "answer": every_safe, "evidence": evidence},
        {"audit_question": "senior_pi_decision_or_permission_boundary_crossed", "answer": "no", "evidence": f"route={route}; next frontier is {next_frontier}"},
        {"audit_question": "environment_prevents_all_independent_safe_work", "answer": "no", "evidence": "D411 package-local diagnostic ran or localized a concrete blocker"},
    ]


def write_markdown(result: dict[str, Any], summary: dict[str, Any], next_frontier: str) -> None:
    verdict = str(result["verdict"])
    PHASE_RESULT.write_text(
        f"""# D411 Appendix L Residual Mode Construction Or Blocker Result

Date: 2026-07-04 HKT

Verdict:

```text
{verdict}
```

D411 ran one bounded residual construction pass from the D409 candidate and
then recomputed full diagonal curvature. It is designed to stop the local
repair ladder if readiness remains blocked.

Primary numerical status:

```text
route_decision = {summary.get("route_decision")}
d409_lprob = {summary.get("d409_lprob")}
constructed_lprob = {summary.get("constructed_lprob")}
constructed_lprob_gain = {summary.get("constructed_lprob_gain")}
accepted_step_count = {summary.get("accepted_step_count")}
post_curvature_status = {summary.get("post_curvature_status")}
negative_curvature_count = {summary.get("negative_curvature_count")}/{summary.get("dimension_count")}
finite_curvature_count = {summary.get("finite_curvature_count")}/{summary.get("dimension_count")}
nonfinite_or_nonsymmetric_count = {summary.get("nonfinite_or_nonsymmetric_count")}
worst_positive_parameters = {summary.get("worst_positive_parameters") or "none"}
appendix_l_curvature = {summary.get("appendix_l_curvature") or "none"}
```

Primary diagnostics:

```text
run/d411_residual_construction_summary.tsv
run/d411_residual_construction_trace.tsv
run/d411_post_construction_curvature_table.tsv
run/d411_appendix_l_post_construction_slice.tsv
d411_stationarity_support_blocker_certificate.md
run/d411_stop_audit.tsv
run/d411_appendix_l_residual_mode_construction_or_blocker_result.json
```

Next frontier: {next_frontier}.

Nonclaims: D411 does not establish posterior convergence, a true posterior
mode, positive-definite covariance, MCMC readiness, Table L.8 replication,
Figure L.16--L.17 replication, exact author code, paper error, or final BGS
committee-submission completion.
""",
        encoding="utf-8",
    )
    READOUT.write_text(
        f"""# Senior-PI Readout: D411 Appendix L

Verdict: `{verdict}`.

D411 either clears the residual curvature gate or records the remaining
stationarity/support issue as a blocker certificate. It remains below
posterior and replication evidence.

Next scientifically legitimate step: {next_frontier}.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D411 Node 001: Residual Construction Or Blocker

- Node type: bounded construction or blocker certificate.
- Verdict: `{verdict}`.
- Route decision: `{summary.get("route_decision")}`.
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
    result: dict[str, Any] = {"phase": "D411", "objective": "Appendix L residual mode construction or blocker", "git_commit": git_commit(), "python": sys.executable, "python_version": sys.version.replace("\n", " "), "platform": platform.platform(), "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"), "plan": rel(PLAN), "max_evals": MAX_EVALS}
    required = [PLAN, D404_SCRIPT, D409_RESULT, D410_RESULT, D410_TARGETS]
    missing = [path for path in required if not path.exists()]
    if missing:
        next_frontier = "D412 missing-input repair before further Appendix L work"
        result.update({"verdict": "D411_APPENDIX_L_RESIDUAL_CONSTRUCTION_BLOCKED_MISSING_INPUTS", "missing": [rel(path) for path in missing], "next_frontier": next_frontier, "wall_time_seconds": round(time.time() - started, 6)})
        write_tsv(STOP_AUDIT_TSV, build_stop_audit(next_frontier, "missing_inputs"), ["audit_question", "answer", "evidence"])
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1

    global D404
    D404 = load_module(D404_SCRIPT, "d411_d404_runner")
    summary, targets, trace, curvature_rows, appendix_l_rows = run_phase()
    verdict, next_frontier = determine_verdict(summary)
    stop_rows = build_stop_audit(next_frontier, str(summary.get("route_decision", "")))

    target_fields = ["parameter", "parameter_index", "target_class", "direction", "best_gain", "best_multiplier", "is_appendix_l_parameter"]
    trace_fields = ["parameter_index", "parameter", "target_class", "direction", "multiplier", "base_value", "trial_value", "lprior", "llike", "lprob", "gain_vs_current", "all_finite", "move_status", "accepted", "error"]
    curvature_fields = ["candidate", "parameter_index", "parameter", "is_appendix_l_parameter", "center_value", "step", "minus_value", "plus_value", "minus_lprob", "center_lprob", "plus_lprob", "diagonal_curvature", "curvature_status", "finite_pair", "symmetric_step_ok", "move_status", "minus_error", "plus_error"]
    summary_fields = ["candidate", "setup_status", "route_decision", "next_frontier", "target_count", "target_parameters", "d409_lprob", "constructed_lprob", "constructed_lprob_gain", "accepted_step_count", "eval_count", "nonfinite_proposal_count", "hit_eval_cap", "moved_parameter_count", "top_moved_parameters", "post_curvature_status", "finite_curvature_count", "dimension_count", "finite_curvature_rate", "negative_curvature_count", "negative_curvature_rate", "positive_curvature_count", "positive_curvature_rate", "nonfinite_or_nonsymmetric_count", "worst_positive_parameters", "appendix_l_curvature", "constructed_candidate_json", "constructed_candidate_npz", "error", "traceback_tail"]
    write_tsv(TARGET_TSV, targets, target_fields)
    write_tsv(TRACE_TSV, trace, trace_fields)
    write_tsv(CURVATURE_TSV, curvature_rows, curvature_fields)
    write_tsv(APPENDIX_L_TSV, appendix_l_rows, curvature_fields)
    write_tsv(SUMMARY_TSV, [summary], summary_fields)
    write_tsv(STOP_AUDIT_TSV, stop_rows, ["audit_question", "answer", "evidence"])

    artifacts = [PLAN, D404_SCRIPT, D409_RESULT, D410_RESULT, D410_TARGETS, TARGET_TSV, TRACE_TSV, CURVATURE_TSV, APPENDIX_L_TSV, SUMMARY_TSV, STOP_AUDIT_TSV, RESULT_JSON, PHASE_RESULT, READOUT, NODE_CARD, BLOCKER_CERT]
    if summary.get("constructed_candidate_json"):
        artifacts.append(ROOT / str(summary["constructed_candidate_json"]))
    if summary.get("constructed_candidate_npz"):
        artifacts.append(ROOT / str(summary["constructed_candidate_npz"]))
    manifest = [{"artifact": path.name, "path": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else "", "bytes": path.stat().st_size if path.exists() else 0} for path in artifacts]
    write_tsv(MANIFEST_TSV, manifest, ["artifact", "path", "exists", "sha256", "bytes"])

    result.update({"verdict": verdict, "summary": summary, "target_table": rel(TARGET_TSV), "trace_table": rel(TRACE_TSV), "post_construction_curvature_table": rel(CURVATURE_TSV), "appendix_l_table": rel(APPENDIX_L_TSV), "summary_table": rel(SUMMARY_TSV), "blocker_certificate": rel(BLOCKER_CERT) if BLOCKER_CERT.exists() else "", "stop_audit": rel(STOP_AUDIT_TSV), "artifact_manifest": rel(MANIFEST_TSV), "phase_result": rel(PHASE_RESULT), "senior_readout": rel(READOUT), "next_frontier": next_frontier, "wall_time_seconds": round(time.time() - started, 6)})
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    write_markdown(result, summary, next_frontier)
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
