#!/usr/bin/env python3
"""D413 localize and repair D412 Appendix L proposal-cloud failures."""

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

os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))

PLAN = ROOT / "docs/plans/bgs_d413_appendix_l_proposal_failure_localization_and_repair_plan_2026_07_04.md"
D404_SCRIPT = BASE / "bgs_d404_appendix_l_source_preferred_mode_readiness_2026_07_04/run/d404_appendix_l_source_preferred_mode_readiness.py"
D411_CANDIDATE = BASE / "bgs_d411_appendix_l_residual_mode_construction_or_blocker_2026_07_04/local_outputs/d411_appendix_l_residual_constructed_candidate.json"
D412_RESULT = BASE / "bgs_d412_appendix_l_proposal_covariance_preflight_2026_07_04/run/d412_appendix_l_proposal_covariance_preflight_result.json"
D412_CLOUD = BASE / "bgs_d412_appendix_l_proposal_covariance_preflight_2026_07_04/run/d412_proposal_cloud.tsv"
D412_PROPOSAL = BASE / "bgs_d412_appendix_l_proposal_covariance_preflight_2026_07_04/local_outputs/appendix_l_d411_d412_proposal_covariance_preflight.json"
D412_EIGEN = BASE / "bgs_d412_appendix_l_proposal_covariance_preflight_2026_07_04/run/d412_selected_precision_eigen.tsv"

RESULT_JSON = RUN / "d413_appendix_l_proposal_failure_localization_and_repair_result.json"
FAILURE_TSV = RUN / "d413_d412_failure_table.tsv"
TRACE_TSV = RUN / "d413_coordinate_repair_trace.tsv"
DIAG_TSV = RUN / "d413_post_repair_diagonal_curvature.tsv"
CLOUD_TSV = RUN / "d413_scaled_proposal_cloud.tsv"
SUMMARY_TSV = RUN / "d413_summary.tsv"
ROUTE_TSV = RUN / "d413_route_matrix.tsv"
STOP_AUDIT_TSV = RUN / "d413_stop_audit.tsv"
MANIFEST_TSV = RUN / "d413_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d413_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d413.md"
NODE_CARD = NODE_DIR / "d413_node_appendix_l_proposal_failure_localization_and_repair.md"

APPENDIX_L_PARAMS = ["ppremium", "chi"]
REPAIR_MULTIPLIERS = [1.0, 0.5, 0.25, 0.125]
MAX_REPAIR_ACCEPTS = 12
IMPROVEMENT_TOL = 1e-4
CURVATURE_STEP_SCALE = 0.25
NEAR_FLAT_ABS_TOL = 1e-6
FINITE_RATE_PASS = 0.95
IMPROVEMENT_RATE_MAX = 0.25
BEST_GAIN_PASS = 1.0
SCALES_TO_TEST = [1.0, 0.5, 0.25, 0.1]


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


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, check=False, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return proc.stdout.strip() or "UNKNOWN"


def load_module(path: Path, name: str) -> Any:
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def safe_float(value: Any) -> float:
    try:
        if value is None or value == "":
            return math.nan
        return float(value)
    except (TypeError, ValueError):
        return math.nan


def load_candidate(path: Path) -> tuple[list[str], np.ndarray, dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    return [str(x) for x in payload["parameter_names"]], np.asarray(payload["candidate_vector"], dtype=float), dict(payload.get("summary", {}))


def evaluate(mod: Any, vector: np.ndarray) -> dict[str, Any]:
    comp = D404.evaluate_components(mod, vector)
    return {
        "lprior": comp["lprior"],
        "llike": comp["llike"],
        "lprob": comp["lprob"],
        "all_finite": comp["all_finite"],
        "error": comp["error"],
    }


def perturb(vector: np.ndarray, idx: int, amount: float) -> np.ndarray:
    out = vector.copy()
    out[idx] = float(out[idx] + amount)
    return out


def classify_d412_failures() -> list[dict[str, Any]]:
    rows = []
    for row in read_tsv(D412_CLOUD):
        finite = str(row.get("all_finite", "")).strip().lower() == "true"
        gain = safe_float(row.get("gain_vs_center"))
        nonfinite = not finite
        uphill = bool(finite and math.isfinite(gain) and gain > IMPROVEMENT_TOL)
        if not nonfinite and not uphill:
            continue
        parameter = str(row["parameter"])
        direction = str(row["direction"])
        source_step = safe_float(row.get("proposal_step"))
        sign = -1 if direction == "minus" else 1
        rows.append(
            {
                "parameter": parameter,
                "direction": direction,
                "sign": sign,
                "source_step": source_step,
                "center_value": safe_float(row.get("center_value")),
                "trial_value": safe_float(row.get("trial_value")),
                "gain_vs_center": gain,
                "all_finite": finite,
                "failure_type": "nonfinite" if nonfinite else "uphill",
                "repair_allowed": bool(uphill),
                "boundary_note": "nonfinite rows localize support/boundary issue; not used as repair direction" if nonfinite else "finite uphill direction eligible for bounded deterministic repair",
                "error": row.get("error", ""),
            }
        )
    rows.sort(key=lambda item: (item["failure_type"] != "uphill", -safe_float(item["gain_vs_center"])))
    return rows


def coordinate_repair(mod: Any, names: list[str], vector: np.ndarray, failures: list[dict[str, Any]]) -> tuple[np.ndarray, dict[str, Any], list[dict[str, Any]]]:
    current = vector.copy()
    current_comp = evaluate(mod, current)
    trace: list[dict[str, Any]] = []
    accepts = 0
    if not current_comp["all_finite"]:
        return current, current_comp, trace
    for failure in failures:
        if accepts >= MAX_REPAIR_ACCEPTS:
            break
        if not failure["repair_allowed"] or failure["parameter"] not in names:
            continue
        idx = names.index(str(failure["parameter"]))
        sign = int(failure["sign"])
        source_step = safe_float(failure["source_step"])
        if not math.isfinite(source_step) or source_step <= 0:
            continue
        best: dict[str, Any] | None = None
        for multiplier in REPAIR_MULTIPLIERS:
            step = sign * source_step * multiplier
            trial = perturb(current, idx, step)
            comp = evaluate(mod, trial)
            gain = float(comp["lprob"] - current_comp["lprob"]) if comp["all_finite"] else -math.inf
            row = {
                "parameter": failure["parameter"],
                "direction": failure["direction"],
                "failure_type": failure["failure_type"],
                "source_gain_vs_d412_center": failure["gain_vs_center"],
                "multiplier": multiplier,
                "step": step,
                "base_value": float(current[idx]),
                "trial_value": float(trial[idx]),
                "lprior": comp["lprior"],
                "llike": comp["llike"],
                "lprob": comp["lprob"],
                "gain_vs_current": gain,
                "all_finite": comp["all_finite"],
                "accepted": False,
                "error": comp["error"],
            }
            trace.append(row)
            if comp["all_finite"] and gain > IMPROVEMENT_TOL:
                if best is None or comp["lprob"] > best["comp"]["lprob"]:
                    best = {"trial": trial, "comp": comp, "row_index": len(trace) - 1}
        if best is not None:
            current = best["trial"]
            current_comp = best["comp"]
            trace[best["row_index"]]["accepted"] = True
            accepts += 1
    current_comp["accepted_step_count"] = accepts
    return current, current_comp, trace


def curvature_table(mod: Any, names: list[str], vector: np.ndarray, base: dict[str, Any]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    bounds = D404.bounds_for(mod, len(names))
    counts = {"finite": 0, "negative": 0, "positive": 0, "near_flat": 0, "nonfinite": 0, "boundary_no_movement": 0}
    curvatures: list[float] = []
    worst_positive: list[tuple[str, float]] = []
    for idx, name in enumerate(names):
        lower, upper = bounds[idx]
        step = D404.local_step(float(vector[idx]), lower, upper) * CURVATURE_STEP_SCALE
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
        if not finite_pair or not symmetric_step_ok or not math.isfinite(curvature):
            status = "nonfinite"
        elif "no_movement" in move_status:
            status = "boundary_no_movement"
        elif curvature < -NEAR_FLAT_ABS_TOL:
            status = "negative"
        elif curvature > NEAR_FLAT_ABS_TOL:
            status = "positive"
        else:
            status = "near_flat"
        counts[status] = counts.get(status, 0) + 1
        if finite_pair and symmetric_step_ok and math.isfinite(curvature):
            counts["finite"] += 1
            curvatures.append(curvature)
            if curvature > NEAR_FLAT_ABS_TOL:
                worst_positive.append((name, curvature))
        elif status != "nonfinite":
            counts["nonfinite"] += 1
        rows.append(
            {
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
    worst_positive.sort(key=lambda item: item[1], reverse=True)
    return rows, {
        "diag_dimension": ndim,
        "diag_finite_count": counts["finite"],
        "diag_finite_rate": counts["finite"] / ndim if ndim else 0.0,
        "diag_negative_count": counts["negative"],
        "diag_negative_rate": counts["negative"] / ndim if ndim else 0.0,
        "diag_positive_count": counts["positive"],
        "diag_near_flat_count": counts["near_flat"],
        "diag_nonfinite_count": counts["nonfinite"],
        "diag_curvature_min": min(curvatures) if curvatures else math.nan,
        "diag_curvature_median": float(np.median(np.asarray(curvatures))) if curvatures else math.nan,
        "diag_curvature_max": max(curvatures) if curvatures else math.nan,
        "diag_worst_positive": ";".join(f"{n}:{v:.8g}" for n, v in worst_positive[:12]),
        "appendix_l_curvature": ";".join(
            f"{row['parameter']}:{row['curvature_status']}:{float(row['diagonal_curvature']):.8g}"
            for row in rows
            if row["parameter"] in APPENDIX_L_PARAMS and math.isfinite(float(row["diagonal_curvature"]))
        ),
    }


def scaled_clouds(mod: Any, names: list[str], vector: np.ndarray, base: dict[str, Any], proposal_steps: dict[str, float]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    rows: list[dict[str, Any]] = []
    summaries: list[dict[str, Any]] = []
    for scale in SCALES_TO_TEST:
        finite = 0
        improving = 0
        best = -math.inf
        worst = math.inf
        nonfinite_rows: list[str] = []
        top: list[tuple[str, float]] = []
        for name, raw_step in proposal_steps.items():
            if name not in names:
                continue
            idx = names.index(name)
            step = float(raw_step) * scale
            for direction, sign in [("minus", -1), ("plus", 1)]:
                trial = perturb(vector, idx, sign * step)
                comp = evaluate(mod, trial)
                gain = float(comp["lprob"] - base["lprob"]) if comp["all_finite"] else math.nan
                if comp["all_finite"]:
                    finite += 1
                    best = max(best, gain)
                    worst = min(worst, gain)
                    if gain > IMPROVEMENT_TOL:
                        improving += 1
                        top.append((f"{name}:{direction}", gain))
                else:
                    nonfinite_rows.append(f"{name}:{direction}")
                rows.append(
                    {
                        "scale": scale,
                        "parameter": name,
                        "direction": direction,
                        "center_value": float(vector[idx]),
                        "proposal_step": step,
                        "trial_value": float(trial[idx]),
                        "lprior": comp["lprior"],
                        "llike": comp["llike"],
                        "lprob": comp["lprob"],
                        "gain_vs_center": gain,
                        "all_finite": comp["all_finite"],
                        "error": comp["error"],
                    }
                )
        total = 2 * len(proposal_steps)
        top.sort(key=lambda item: item[1], reverse=True)
        summaries.append(
            {
                "scale": scale,
                "cloud_points": total,
                "finite_count": finite,
                "finite_rate": finite / total if total else 0.0,
                "improving_count": improving,
                "improving_rate": improving / finite if finite else 1.0,
                "best_gain": best if math.isfinite(best) else math.nan,
                "worst_gain": worst if math.isfinite(worst) else math.nan,
                "top_improvers": ";".join(f"{n}:{v:.8g}" for n, v in top[:10]),
                "nonfinite_rows": ";".join(nonfinite_rows[:20]),
                "pass_gate": bool((finite / total if total else 0.0) >= FINITE_RATE_PASS and (improving / finite if finite else 1.0) < IMPROVEMENT_RATE_MAX and (best if math.isfinite(best) else math.inf) < BEST_GAIN_PASS),
            }
        )
    return rows, summaries


def save_candidate(names: list[str], vector: np.ndarray, summary: dict[str, Any]) -> tuple[Path, Path]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    json_path = LOCAL / "d413_appendix_l_repaired_candidate.json"
    npz_path = LOCAL / "d413_appendix_l_repaired_candidate.npz"
    payload = {
        "source_candidate": rel(D411_CANDIDATE),
        "parameter_names": names,
        "candidate_vector": [float(x) for x in vector],
        "summary": summary,
        "nonclaims": ["not_posterior_mode", "not_covariance", "not_mcmc", "not_appendix_l_replication"],
    }
    json_path.write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    np.savez(npz_path, parameter_names=np.asarray(names, dtype=object), candidate_vector=vector)
    return json_path, npz_path


def determine_route(summary: dict[str, Any], best_cloud: dict[str, Any]) -> dict[str, Any]:
    if best_cloud.get("pass_gate"):
        route_name = "scaled_proposal_repair_pass"
        status = "weak_pass"
        next_action = "patch D414 bounded Appendix L sampler-smoke plan using D413 repaired candidate and scaled proposal"
    elif safe_float(summary.get("post_lprob_gain_vs_d411")) > IMPROVEMENT_TOL:
        route_name = "candidate_improved_but_proposal_still_blocked"
        status = "blocked_with_progress"
        next_action = "patch D414 narrower mode/proposal repair around remaining D413 cloud offenders before sampler work"
    else:
        route_name = "proposal_failure_persistent_blocker"
        status = "blocked"
        next_action = "write blocker certificate and inspect source/boundary support for theta, chi, and uphill financial-state directions"
    evidence = (
        f"d411_lprob={summary.get('d411_lprob')} post_lprob={summary.get('post_lprob')} "
        f"accepted={summary.get('accepted_step_count')} diag_finite={summary.get('diag_finite_count')}/{summary.get('diag_dimension')} "
        f"best_scale={best_cloud.get('scale')} finite={best_cloud.get('finite_rate')} improve={best_cloud.get('improving_rate')} "
        f"best_gain={best_cloud.get('best_gain')} nonfinite={best_cloud.get('nonfinite_rows')}"
    )
    return {
        "route": route_name,
        "status": status,
        "evidence": evidence,
        "next_action": next_action,
        "nonclaim": "deterministic repair/proposal preflight only; not posterior mode, covariance, MCMC, Appendix L replication, paper-error proof, or final BGS completion",
    }


def stop_audit(route_row: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        {"audit_question": "active_goal_final_gates_pass", "answer": "no", "evidence": "D413 is proposal-failure repair only; final code/report gates are not passed"},
        {"audit_question": "declared_time_or_budget_frontier_exhausted", "answer": "no", "evidence": "D413 is bounded and does not exhaust the active multi-phase goal"},
        {"audit_question": "every_safe_next_frontier_has_true_blocker_certificate", "answer": "no", "evidence": route_row["next_action"]},
        {"audit_question": "senior_pi_decision_or_permission_boundary_crossed", "answer": "no", "evidence": f"route={route_row['route']}; next action={route_row['next_action']}"},
        {"audit_question": "environment_prevents_all_independent_safe_work", "answer": "no", "evidence": "D413 package-local diagnostic ran or localized a concrete next frontier"},
    ]


def write_markdown(verdict: str, summary: dict[str, Any], best_cloud: dict[str, Any], route_row: dict[str, Any]) -> None:
    PHASE_RESULT.write_text(
        f"""# D413 Appendix L Proposal-Failure Localization And Repair Result

Date: 2026-07-04 HKT

Verdict:

```text
{verdict}
```

D413 inspected the D412 proposal-cloud failures and ran a bounded deterministic
coordinate-repair pass only along D412-observed finite uphill directions. It did
not run an optimizer, MCMC, counterfactuals, shock extraction, or Appendix L
replication.

Primary numerical status:

```text
d411_lprob = {summary.get("d411_lprob")}
post_lprob = {summary.get("post_lprob")}
post_lprob_gain_vs_d411 = {summary.get("post_lprob_gain_vs_d411")}
accepted_step_count = {summary.get("accepted_step_count")}
failure_count = {summary.get("failure_count")}
nonfinite_failure_rows = {summary.get("nonfinite_failure_rows") or "none"}
diag_finite_count = {summary.get("diag_finite_count")}/{summary.get("diag_dimension")}
diag_negative_count = {summary.get("diag_negative_count")}
diag_worst_positive = {summary.get("diag_worst_positive") or "none"}
appendix_l_curvature = {summary.get("appendix_l_curvature") or "none"}
best_scale = {best_cloud.get("scale")}
best_scale_finite_rate = {best_cloud.get("finite_rate")}
best_scale_improving_rate = {best_cloud.get("improving_rate")}
best_scale_best_gain = {best_cloud.get("best_gain")}
best_scale_nonfinite_rows = {best_cloud.get("nonfinite_rows") or "none"}
```

Route decision:

```text
route = {route_row["route"]}
status = {route_row["status"]}
next_action = {route_row["next_action"]}
```

Primary artifacts:

```text
run/d413_d412_failure_table.tsv
run/d413_coordinate_repair_trace.tsv
run/d413_post_repair_diagonal_curvature.tsv
run/d413_scaled_proposal_cloud.tsv
run/d413_summary.tsv
run/d413_route_matrix.tsv
local_outputs/d413_appendix_l_repaired_candidate.json
```

Nonclaims: D413 is not posterior convergence, a certified mode, a posterior
covariance, Table L.8 replication, Figure L.16--L.17 replication, exact author
code, paper-error proof, or final BGS committee-submission completion.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D413 Appendix L

Verdict: `{verdict}`.

Route: `{route_row['route']}`.

Evidence: {route_row['evidence']}

The useful scientific point is whether D412 failed because the proposal was too
large/ill-conditioned or because the D411 candidate was still not locally
mode-like. D413 remains a deterministic preflight only.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D413 Node: Appendix L Proposal Failure Localization

- Route: `{route_row['route']}`
- Status: `{route_row['status']}`
- Evidence: {route_row['evidence']}
- Next action: {route_row['next_action']}
- Nonclaim: {route_row['nonclaim']}
""",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in [RUN, LOCAL, NODE_DIR, Path(os.environ["MPLCONFIGDIR"]), Path(os.environ["NUMBA_CACHE_DIR"])]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D413",
        "objective": "Appendix L proposal failure localization and repair",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "nonclaims": ["no_posterior_mode", "no_covariance", "no_mcmc", "no_appendix_l_replication", "no_final_bgs_truth"],
    }
    required = [PLAN, D404_SCRIPT, D411_CANDIDATE, D412_RESULT, D412_CLOUD, D412_PROPOSAL, D412_EIGEN]
    missing = [path for path in required if not path.exists()]
    if missing:
        result.update({"verdict": "D413_APPENDIX_L_PROPOSAL_REPAIR_BLOCKED_MISSING_INPUTS", "missing": [rel(path) for path in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2
    try:
        global D404
        D404 = load_module(D404_SCRIPT, "d413_d404_runner")
        names, vector, _candidate_summary = load_candidate(D411_CANDIDATE)
        proposal_payload = json.loads(D412_PROPOSAL.read_text(encoding="utf-8"))
        proposal_steps = {str(k): float(v) for k, v in proposal_payload["proposal_steps"].items()}
        mod, loaded, _obs_cov = D404.setup_model(D404.SELECTED_YAML, D404.DATA_PATH)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if prior_names != names:
            raise RuntimeError("D411 candidate parameter names do not match D404 model prior_names")
        failures = classify_d412_failures()
        base = evaluate(mod, vector)
        if not base["all_finite"]:
            raise RuntimeError(f"D411 candidate no longer finite: {base['error']}")
        repaired, post, trace = coordinate_repair(mod, names, vector, failures)
        diag_rows, diag_summary = curvature_table(mod, names, repaired, post)
        cloud_rows, cloud_summaries = scaled_clouds(mod, names, repaired, post, proposal_steps)
        best_cloud = sorted(cloud_summaries, key=lambda row: (not row["pass_gate"], -row["finite_rate"], row["improving_rate"], row["best_gain"]))[0] if cloud_summaries else {}
        nonfinite_failures = [f"{row['parameter']}:{row['direction']}" for row in failures if row["failure_type"] == "nonfinite"]
        accepted_rows = [row for row in trace if row.get("accepted")]
        summary = {
            "candidate": "d401_v2_forward_rp_qp",
            "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
            "d411_candidate_json": rel(D411_CANDIDATE),
            "d411_candidate_json_sha256": sha256(D411_CANDIDATE),
            "d411_lprior": base["lprior"],
            "d411_llike": base["llike"],
            "d411_lprob": base["lprob"],
            "post_lprior": post["lprior"],
            "post_llike": post["llike"],
            "post_lprob": post["lprob"],
            "post_lprob_gain_vs_d411": float(post["lprob"] - base["lprob"]) if post["all_finite"] else math.nan,
            "post_all_finite": post["all_finite"],
            "accepted_step_count": post.get("accepted_step_count", 0),
            "accepted_steps": ";".join(f"{row['parameter']}:{row['direction']}:{safe_float(row['gain_vs_current']):.8g}" for row in accepted_rows),
            "failure_count": len(failures),
            "uphill_failure_count": sum(1 for row in failures if row["failure_type"] == "uphill"),
            "nonfinite_failure_count": sum(1 for row in failures if row["failure_type"] == "nonfinite"),
            "nonfinite_failure_rows": ";".join(nonfinite_failures),
            "best_scale": best_cloud.get("scale"),
            "best_scale_finite_rate": best_cloud.get("finite_rate"),
            "best_scale_improving_rate": best_cloud.get("improving_rate"),
            "best_scale_best_gain": best_cloud.get("best_gain"),
            "best_scale_nonfinite_rows": best_cloud.get("nonfinite_rows"),
            **diag_summary,
        }
        candidate_json, candidate_npz = save_candidate(names, repaired, summary)
        summary["candidate_json"] = rel(candidate_json)
        summary["candidate_npz"] = rel(candidate_npz)
        summary["candidate_json_sha256"] = sha256(candidate_json)
        summary["candidate_npz_sha256"] = sha256(candidate_npz)
        route_row = determine_route(summary, best_cloud)
        verdict = {
            "scaled_proposal_repair_pass": "D413_APPENDIX_L_SCALED_PROPOSAL_REPAIR_PASS_D414_NOMINATED",
            "candidate_improved_but_proposal_still_blocked": "D413_APPENDIX_L_CANDIDATE_IMPROVED_PROPOSAL_STILL_BLOCKED_D414_NOMINATED",
            "proposal_failure_persistent_blocker": "D413_APPENDIX_L_PROPOSAL_FAILURE_PERSISTENT_BLOCKER_D414_NOMINATED",
        }.get(route_row["route"], "D413_APPENDIX_L_PROPOSAL_REPAIR_BLOCKED")

        write_tsv(FAILURE_TSV, failures, ["parameter", "direction", "sign", "source_step", "center_value", "trial_value", "gain_vs_center", "all_finite", "failure_type", "repair_allowed", "boundary_note", "error"])
        write_tsv(TRACE_TSV, trace, ["parameter", "direction", "failure_type", "source_gain_vs_d412_center", "multiplier", "step", "base_value", "trial_value", "lprior", "llike", "lprob", "gain_vs_current", "all_finite", "accepted", "error"])
        write_tsv(DIAG_TSV, diag_rows, ["parameter_index", "parameter", "is_appendix_l_parameter", "center_value", "step", "minus_value", "plus_value", "minus_lprob", "center_lprob", "plus_lprob", "diagonal_curvature", "curvature_status", "finite_pair", "symmetric_step_ok", "move_status", "minus_error", "plus_error"])
        write_tsv(CLOUD_TSV, cloud_rows, ["scale", "parameter", "direction", "center_value", "proposal_step", "trial_value", "lprior", "llike", "lprob", "gain_vs_center", "all_finite", "error"])
        write_tsv(SUMMARY_TSV, [summary], list(summary.keys()))
        write_tsv(ROUTE_TSV, [{**route_row, "phase": "D413"}], ["phase", "route", "status", "evidence", "next_action", "nonclaim"])
        write_tsv(STOP_AUDIT_TSV, stop_audit(route_row), ["audit_question", "answer", "evidence"])
        write_markdown(verdict, summary, best_cloud, route_row)
        result.update(
            {
                "verdict": verdict,
                "elapsed_seconds": time.time() - started,
                "summary": rel(SUMMARY_TSV),
                "route_matrix": rel(ROUTE_TSV),
                "phase_result": rel(PHASE_RESULT),
                "senior_readout": rel(SENIOR_READOUT),
                "route": route_row,
                "summary_row": summary,
                "best_cloud": best_cloud,
            }
        )
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D413_APPENDIX_L_PROPOSAL_REPAIR_BLOCKED",
                "elapsed_seconds": time.time() - started,
                "error": f"{type(exc).__name__}: {exc}",
                "traceback_tail": traceback.format_exc().splitlines()[-24:],
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2

    manifest = []
    for kind, path in [
        ("plan", PLAN),
        ("script", Path(__file__).resolve()),
        ("d411_candidate", D411_CANDIDATE),
        ("d412_result", D412_RESULT),
        ("d412_cloud", D412_CLOUD),
        ("d412_proposal", D412_PROPOSAL),
        ("failure_table", FAILURE_TSV),
        ("trace", TRACE_TSV),
        ("diagonal_curvature", DIAG_TSV),
        ("scaled_cloud", CLOUD_TSV),
        ("summary", SUMMARY_TSV),
        ("route", ROUTE_TSV),
        ("stop_audit", STOP_AUDIT_TSV),
        ("phase_result", PHASE_RESULT),
        ("senior_readout", SENIOR_READOUT),
        ("node_card", NODE_CARD),
        ("result_json", RESULT_JSON),
    ]:
        if path.exists():
            manifest.append({"artifact": kind, "path": rel(path), "sha256": sha256(path)})
    write_tsv(MANIFEST_TSV, manifest, ["artifact", "path", "sha256"])
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
