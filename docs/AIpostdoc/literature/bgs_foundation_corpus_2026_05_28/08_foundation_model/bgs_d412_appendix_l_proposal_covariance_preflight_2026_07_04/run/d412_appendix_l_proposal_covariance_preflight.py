#!/usr/bin/env python3
"""D412 Appendix L proposal/covariance preflight from the D411 candidate."""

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

PLAN = ROOT / "docs/plans/bgs_d412_appendix_l_proposal_covariance_preflight_plan_2026_07_04.md"
D404_SCRIPT = BASE / "bgs_d404_appendix_l_source_preferred_mode_readiness_2026_07_04/run/d404_appendix_l_source_preferred_mode_readiness.py"
D411_RESULT = BASE / "bgs_d411_appendix_l_residual_mode_construction_or_blocker_2026_07_04/run/d411_appendix_l_residual_mode_construction_or_blocker_result.json"
D411_CANDIDATE = BASE / "bgs_d411_appendix_l_residual_mode_construction_or_blocker_2026_07_04/local_outputs/d411_appendix_l_residual_constructed_candidate.json"
D411_CURVATURE = BASE / "bgs_d411_appendix_l_residual_mode_construction_or_blocker_2026_07_04/run/d411_post_construction_curvature_table.tsv"

RESULT_JSON = RUN / "d412_appendix_l_proposal_covariance_preflight_result.json"
BASELINE_TSV = RUN / "d412_baseline_screen.tsv"
DIAG_TSV = RUN / "d412_diagonal_curvature.tsv"
HESSIAN_TSV = RUN / "d412_selected_hessian_matrix.tsv"
EIGEN_TSV = RUN / "d412_selected_precision_eigen.tsv"
PROPOSAL_CLOUD_TSV = RUN / "d412_proposal_cloud.tsv"
SUMMARY_TSV = RUN / "d412_summary.tsv"
ROUTE_TSV = RUN / "d412_route_matrix.tsv"
STOP_AUDIT_TSV = RUN / "d412_stop_audit.tsv"
MANIFEST_TSV = RUN / "d412_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d412_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d412.md"
NODE_CARD = NODE_DIR / "d412_node_appendix_l_proposal_covariance_preflight.md"

APPENDIX_L_PARAMS = ["ppremium", "chi"]
CURVATURE_STEP_SCALE = 0.25
HESSIAN_STEP_SCALE = 0.20
NEAR_FLAT_ABS_TOL = 1e-6
CURVATURE_EIG_TOL = 1e-7
MIN_STEP = 1e-6
MAX_PROPOSAL_SCALE_FRACTION = 0.02
FINITE_RATE_PASS = 0.95
IMPROVEMENT_RATE_MAX = 0.25
BEST_GAIN_PASS = 1.0
IMPROVEMENT_TOL = 1e-4

SELECTED_PARAMS = [
    "sig_l",
    "rho_w",
    "rho_z",
    "rho_u",
    "sig_i",
    "rho",
    "sig_w",
    "phi_dy",
    "h",
    "sig_u",
    "sig_lk",
    "LEV",
    "pac",
    "theta",
    "lamb_cbl",
    "sig_cbl",
    "rho_lk",
    "rho_g",
    "mean_term_spread",
    "ppremium",
    "chi",
]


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
    names = [str(name) for name in payload["parameter_names"]]
    vector = np.asarray(payload["candidate_vector"], dtype=float)
    return names, vector, dict(payload.get("summary", {}))


def evaluate(mod: Any, vector: np.ndarray) -> dict[str, Any]:
    comp = D404.evaluate_components(mod, vector)
    return {
        "lprior": comp["lprior"],
        "llike": comp["llike"],
        "lprob": comp["lprob"],
        "all_finite": comp["all_finite"],
        "error": comp["error"],
    }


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


def step_for(mod: Any, vector: np.ndarray, idx: int, scale: float) -> tuple[float, float, float]:
    bounds = D404.bounds_for(mod, len(vector))
    lower, upper = bounds[idx]
    raw = D404.local_step(float(vector[idx]), lower, upper) * scale
    if math.isfinite(lower):
        raw = min(raw, 0.45 * max(float(vector[idx]) - lower - 1e-9, 0.0))
    if math.isfinite(upper):
        raw = min(raw, 0.45 * max(upper - float(vector[idx]) - 1e-9, 0.0))
    return max(raw, MIN_STEP), lower, upper


def perturb(vector: np.ndarray, idx: int, amount: float) -> tuple[np.ndarray, float, str]:
    out = vector.copy()
    out[idx] = float(out[idx] + amount)
    return out, float(out[idx]), "raw" if amount != 0 else "no_movement"


def diagonal_curvature(mod: Any, names: list[str], vector: np.ndarray, base: dict[str, Any]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    counts = {"finite": 0, "negative": 0, "positive": 0, "near_flat": 0, "nonfinite": 0, "boundary_no_movement": 0}
    curvatures: list[float] = []
    worst_positive: list[tuple[str, float]] = []
    most_negative: list[tuple[str, float]] = []
    for idx, name in enumerate(names):
        step, _lower, _upper = step_for(mod, vector, idx, CURVATURE_STEP_SCALE)
        minus_vec, minus_value, minus_status = perturb(vector, idx, -step)
        plus_vec, plus_value, plus_status = perturb(vector, idx, step)
        minus = evaluate(mod, minus_vec)
        plus = evaluate(mod, plus_vec)
        finite_pair = bool(minus["all_finite"] and plus["all_finite"])
        curvature = float((plus["lprob"] - 2.0 * base["lprob"] + minus["lprob"]) / (step * step)) if finite_pair else math.nan
        move_status = f"minus:{minus_status};plus:{plus_status};symmetric:True"
        status = classify_curvature(curvature, finite_pair and math.isfinite(curvature), move_status)
        counts[status] = counts.get(status, 0) + 1
        if finite_pair and math.isfinite(curvature):
            counts["finite"] += 1
            curvatures.append(curvature)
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
                "minus_lprior": minus["lprior"],
                "minus_llike": minus["llike"],
                "minus_lprob": minus["lprob"],
                "center_lprob": base["lprob"],
                "plus_lprior": plus["lprior"],
                "plus_llike": plus["llike"],
                "plus_lprob": plus["lprob"],
                "diagonal_curvature": curvature,
                "curvature_status": status,
                "finite_pair": finite_pair,
                "symmetric_step_ok": True,
                "move_status": move_status,
                "minus_error": minus["error"],
                "plus_error": plus["error"],
            }
        )
    worst_positive.sort(key=lambda item: item[1], reverse=True)
    most_negative.sort(key=lambda item: item[1])
    ndim = len(names)
    summary = {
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
        "diag_most_negative": ";".join(f"{n}:{v:.8g}" for n, v in most_negative[:12]),
        "appendix_l_curvature": ";".join(
            f"{row['parameter']}:{row['curvature_status']}:{float(row['diagonal_curvature']):.8g}"
            for row in rows
            if row["parameter"] in APPENDIX_L_PARAMS and math.isfinite(float(row["diagonal_curvature"]))
        ),
    }
    return rows, summary


def selected_hessian(mod: Any, names: list[str], vector: np.ndarray, base: dict[str, Any]) -> tuple[list[str], np.ndarray, np.ndarray, list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    selected = [name for name in SELECTED_PARAMS if name in names]
    idxs = [names.index(name) for name in selected]
    steps = np.asarray([step_for(mod, vector, idx, HESSIAN_STEP_SCALE)[0] for idx in idxs], dtype=float)
    m = len(selected)
    hess = np.full((m, m), np.nan)
    rows: list[dict[str, Any]] = []
    eval_cache: dict[tuple[tuple[int, float], ...], dict[str, Any]] = {}

    def eval_shift(shifts: list[tuple[int, float]]) -> dict[str, Any]:
        key = tuple(sorted(shifts))
        if key in eval_cache:
            return eval_cache[key]
        trial = vector.copy()
        for idx, amount in shifts:
            trial[idx] = float(trial[idx] + amount)
        comp = evaluate(mod, trial)
        eval_cache[key] = comp
        return comp

    for a, idx_a in enumerate(idxs):
        hp = float(steps[a])
        plus = eval_shift([(idx_a, hp)])
        minus = eval_shift([(idx_a, -hp)])
        if plus["all_finite"] and minus["all_finite"]:
            hess[a, a] = float((plus["lprob"] - 2.0 * base["lprob"] + minus["lprob"]) / (hp * hp))
        rows.append({"row_parameter": selected[a], "col_parameter": selected[a], "hessian_value": hess[a, a], "status": "finite" if math.isfinite(hess[a, a]) else "nonfinite"})
        for b in range(a + 1, m):
            idx_b = idxs[b]
            hq = float(steps[b])
            pp = eval_shift([(idx_a, hp), (idx_b, hq)])
            pm = eval_shift([(idx_a, hp), (idx_b, -hq)])
            mp = eval_shift([(idx_a, -hp), (idx_b, hq)])
            mm = eval_shift([(idx_a, -hp), (idx_b, -hq)])
            if pp["all_finite"] and pm["all_finite"] and mp["all_finite"] and mm["all_finite"]:
                val = float((pp["lprob"] - pm["lprob"] - mp["lprob"] + mm["lprob"]) / (4.0 * hp * hq))
                status = "finite"
            else:
                val = math.nan
                status = "nonfinite"
            hess[a, b] = hess[b, a] = val
            rows.append({"row_parameter": selected[a], "col_parameter": selected[b], "hessian_value": val, "status": status})
            rows.append({"row_parameter": selected[b], "col_parameter": selected[a], "hessian_value": val, "status": status})

    finite_entries = int(np.isfinite(hess).sum())
    total_entries = int(hess.size)
    finite_rate = finite_entries / total_entries if total_entries else 0.0
    finite_h = np.where(np.isfinite(hess), hess, 0.0)
    sym_h = 0.5 * (finite_h + finite_h.T)
    precision = -sym_h
    eigvals, eigvecs = np.linalg.eigh(0.5 * (precision + precision.T))
    order = np.argsort(eigvals)
    eigvals = eigvals[order]
    eigvecs = eigvecs[:, order]
    eig_rows = []
    for k, eig in enumerate(eigvals):
        loadings = sorted([(selected[i], float(eigvecs[i, k])) for i in range(m)], key=lambda item: abs(item[1]), reverse=True)
        eig_rows.append(
            {
                "eigen_index": k,
                "precision_eigenvalue": float(eig),
                "top_loadings": ";".join(f"{n}:{v:.4g}" for n, v in loadings[:6]),
            }
        )
    info = {
        "selected_dimension": m,
        "selected_hessian_finite_entries": finite_entries,
        "selected_hessian_total_entries": total_entries,
        "selected_hessian_finite_rate": finite_rate,
        "selected_hessian_nonfinite_entries": total_entries - finite_entries,
    }
    return selected, steps, precision, rows, eig_rows, info


def covariance_from_precision(precision: np.ndarray) -> tuple[str, np.ndarray, dict[str, Any]]:
    sym_precision = 0.5 * (precision + precision.T)
    eigvals, eigvecs = np.linalg.eigh(sym_precision)
    min_eig = float(np.min(eigvals))
    max_eig = float(np.max(eigvals))
    if min_eig > CURVATURE_EIG_TOL:
        cov = np.linalg.inv(sym_precision)
        status = "raw_pd_covariance"
        floor = math.nan
        clipped_count = 0
    else:
        floor = max(CURVATURE_EIG_TOL, 1e-4 * max(abs(max_eig), 1.0))
        reg_vals = np.maximum(eigvals, floor)
        clipped_count = int(np.sum(eigvals < floor))
        cov = (eigvecs * (1.0 / reg_vals)) @ eigvecs.T
        status = "regularized_svd_proposal"
    info = {
        "precision_min_eigenvalue": min_eig,
        "precision_max_eigenvalue": max_eig,
        "precision_negative_or_floor_clipped_count": clipped_count,
        "regularization_floor": floor,
        "precision_condition_abs": abs(max_eig) / max(abs(min_eig), CURVATURE_EIG_TOL),
        "selected_covariance_status": status,
    }
    return status, 0.5 * (cov + cov.T), info


def proposal_cloud(mod: Any, names: list[str], vector: np.ndarray, base: dict[str, Any], selected: list[str], proposal_steps: dict[str, float], label: str) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    finite = 0
    improving = 0
    best = -math.inf
    worst = math.inf
    top: list[tuple[str, float]] = []
    for name in selected:
        idx = names.index(name)
        step = float(proposal_steps[name])
        for direction, sign in [("minus", -1), ("plus", 1)]:
            trial, trial_value, _status = perturb(vector, idx, sign * step)
            comp = evaluate(mod, trial)
            gain = float(comp["lprob"] - base["lprob"]) if comp["all_finite"] else math.nan
            if comp["all_finite"]:
                finite += 1
                best = max(best, gain)
                worst = min(worst, gain)
                if gain > IMPROVEMENT_TOL:
                    improving += 1
                    top.append((f"{name}:{direction}", gain))
            rows.append(
                {
                    "proposal_label": label,
                    "parameter": name,
                    "direction": direction,
                    "center_value": float(vector[idx]),
                    "proposal_step": step,
                    "trial_value": trial_value,
                    "lprior": comp["lprior"],
                    "llike": comp["llike"],
                    "lprob": comp["lprob"],
                    "gain_vs_center": gain,
                    "all_finite": comp["all_finite"],
                    "error": comp["error"],
                }
            )
    total = len(rows)
    top.sort(key=lambda item: item[1], reverse=True)
    return rows, {
        f"{label}_cloud_points": total,
        f"{label}_finite_count": finite,
        f"{label}_finite_rate": finite / total if total else 0.0,
        f"{label}_improving_count": improving,
        f"{label}_improving_rate": improving / finite if finite else 1.0,
        f"{label}_best_gain": best if math.isfinite(best) else math.nan,
        f"{label}_worst_gain": worst if math.isfinite(worst) else math.nan,
        f"{label}_top_improvers": ";".join(f"{n}:{v:.8g}" for n, v in top[:10]),
    }


def save_proposal(names: list[str], vector: np.ndarray, selected: list[str], covariance: np.ndarray, proposal_steps: dict[str, float], summary: dict[str, Any]) -> tuple[Path, Path]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    json_path = LOCAL / "appendix_l_d411_d412_proposal_covariance_preflight.json"
    npz_path = LOCAL / "appendix_l_d411_d412_proposal_covariance_preflight.npz"
    payload = {
        "source_candidate": rel(D411_CANDIDATE),
        "parameter_names": names,
        "center_vector": [float(x) for x in vector],
        "selected_parameters": selected,
        "selected_covariance": covariance.tolist(),
        "proposal_steps": proposal_steps,
        "summary": summary,
        "nonclaims": [
            "not_posterior_mode",
            "not_posterior_covariance",
            "not_mcmc",
            "not_appendix_l_replication",
            "not_final_bgs_truth",
        ],
    }
    json_path.write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    np.savez(
        npz_path,
        parameter_names=np.asarray(names, dtype=object),
        center_vector=vector,
        selected_parameters=np.asarray(selected, dtype=object),
        selected_covariance=covariance,
        proposal_step_names=np.asarray(list(proposal_steps.keys()), dtype=object),
        proposal_steps=np.asarray(list(proposal_steps.values()), dtype=float),
    )
    return json_path, npz_path


def route(summary: dict[str, Any]) -> dict[str, Any]:
    label = str(summary["selected_covariance_status"])
    finite_rate = safe_float(summary.get(f"{label}_finite_rate"))
    improving_rate = safe_float(summary.get(f"{label}_improving_rate"))
    best_gain = safe_float(summary.get(f"{label}_best_gain"))
    diag_pass = safe_float(summary.get("diag_finite_rate")) >= FINITE_RATE_PASS
    hess_pass = safe_float(summary.get("selected_hessian_finite_rate")) >= FINITE_RATE_PASS
    cloud_pass = finite_rate >= FINITE_RATE_PASS and improving_rate < IMPROVEMENT_RATE_MAX and best_gain < BEST_GAIN_PASS
    if label == "raw_pd_covariance" and diag_pass and hess_pass and cloud_pass:
        route_name = "raw_pd_covariance_preflight_pass"
        status = "pass"
        next_action = "patch D413 bounded Appendix L sampler-smoke plan using raw-PD D412 covariance"
    elif label == "regularized_svd_proposal" and diag_pass and hess_pass and cloud_pass:
        route_name = "regularized_svd_proposal_preflight_pass"
        status = "weak_pass"
        next_action = "patch D413 bounded Appendix L sampler-smoke plan using labeled regularized SVD proposal"
    else:
        route_name = "curvature_or_proposal_blocker"
        status = "blocked"
        next_action = "write exact D412 proposal blocker and inspect curvature/proposal failures before sampler work"
    evidence = (
        f"candidate_lprob={summary.get('baseline_lprob')} diag_finite={summary.get('diag_finite_count')}/{summary.get('diag_dimension')} "
        f"diag_negative={summary.get('diag_negative_count')} selected_hessian_finite_rate={summary.get('selected_hessian_finite_rate')} "
        f"precision_min={summary.get('precision_min_eigenvalue')} cov_status={label} proposal_finite={finite_rate} "
        f"proposal_improve={improving_rate} proposal_best={best_gain} appendix_l={summary.get('appendix_l_curvature')}"
    )
    return {
        "route": route_name,
        "status": status,
        "evidence": evidence,
        "next_action": next_action,
        "nonclaim": "proposal preflight only; not posterior mode, exact covariance, MCMC convergence, Appendix L replication, final BGS truth, or paper-error proof",
    }


def stop_audit(route_row: dict[str, Any]) -> list[dict[str, Any]]:
    safe_next = "no"
    evidence = route_row["next_action"]
    return [
        {"audit_question": "active_goal_final_gates_pass", "answer": "no", "evidence": "D412 is proposal/covariance preflight only; final code/report gates are not passed"},
        {"audit_question": "declared_time_or_budget_frontier_exhausted", "answer": "no", "evidence": "D412 is bounded and does not exhaust the active multi-phase goal"},
        {"audit_question": "every_safe_next_frontier_has_true_blocker_certificate", "answer": safe_next, "evidence": evidence},
        {"audit_question": "senior_pi_decision_or_permission_boundary_crossed", "answer": "no", "evidence": f"route={route_row['route']}; next action={route_row['next_action']}"},
        {"audit_question": "environment_prevents_all_independent_safe_work", "answer": "no", "evidence": "D412 package-local diagnostic ran or localized a concrete blocker"},
        {"audit_question": "false_blocked_goal_recovery_applied", "answer": "yes", "evidence": "controller goal status had been marked blocked despite D411 naming D412 as a safe next frontier; D412 executed under the master-program recovery rule"},
    ]


def write_markdown(verdict: str, summary: dict[str, Any], route_row: dict[str, Any]) -> None:
    PHASE_RESULT.write_text(
        f"""# D412 Appendix L Proposal/Covariance Preflight Result

Date: 2026-07-04 HKT

Verdict:

```text
{verdict}
```

D412 continued after the false phase-final stop. The controller goal status had
been marked blocked, but D411 explicitly named this D412 proposal/covariance
preflight as a safe next frontier. Under the master-program recovery rule, that
status was treated as a controller-state error rather than a project blocker.

D412 loaded the D411 Appendix L source-preferred candidate, recomputed full
diagonal curvature, constructed a selected finite-difference Hessian/precision
matrix, and attempted either a raw positive-definite covariance or a weaker
labeled regularized SVD proposal. It did not run MCMC, optimization,
counterfactuals, shock extraction, or paper-result replication.

Primary numerical status:

```text
baseline_lprob = {summary.get("baseline_lprob")}
diag_finite_count = {summary.get("diag_finite_count")}/{summary.get("diag_dimension")}
diag_negative_count = {summary.get("diag_negative_count")}
diag_positive_count = {summary.get("diag_positive_count")}
selected_hessian_finite_rate = {summary.get("selected_hessian_finite_rate")}
selected_covariance_status = {summary.get("selected_covariance_status")}
precision_min_eigenvalue = {summary.get("precision_min_eigenvalue")}
precision_max_eigenvalue = {summary.get("precision_max_eigenvalue")}
regularization_floor = {summary.get("regularization_floor")}
proposal_finite_rate = {summary.get(str(summary.get("selected_covariance_status")) + "_finite_rate")}
proposal_improving_rate = {summary.get(str(summary.get("selected_covariance_status")) + "_improving_rate")}
proposal_best_gain = {summary.get(str(summary.get("selected_covariance_status")) + "_best_gain")}
appendix_l_curvature = {summary.get("appendix_l_curvature") or "none"}
diag_worst_positive = {summary.get("diag_worst_positive") or "none"}
```

Route decision:

```text
route = {route_row["route"]}
status = {route_row["status"]}
next_action = {route_row["next_action"]}
```

Primary artifacts:

```text
run/d412_baseline_screen.tsv
run/d412_diagonal_curvature.tsv
run/d412_selected_hessian_matrix.tsv
run/d412_selected_precision_eigen.tsv
run/d412_proposal_cloud.tsv
run/d412_summary.tsv
run/d412_route_matrix.tsv
run/d412_stop_audit.tsv
local_outputs/appendix_l_d411_d412_proposal_covariance_preflight.json
```

Stop audit: D412 is not overall BGS committee-submission completion. If the
route passed or weak-passed, the next safe frontier is D413 bounded sampler
smoke with the proposal caveat preserved.

Nonclaims: D412 does not establish posterior convergence, a true posterior
mode, an exact posterior covariance, Table L.8 replication, Figure L.16--L.17
replication, exact author code, paper error, or final BGS committee-submission
completion.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D412 Appendix L Proposal/Covariance Preflight

Verdict: `{verdict}`.

Route: `{route_row['route']}`.

Evidence: {route_row['evidence']}

Interpretation: use D412 only as a proposal-preflight gate for the next bounded
sampler smoke. A regularized SVD route is explicitly weaker than a raw Hessian
covariance and is not a posterior-covariance claim.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D412 Node: Appendix L Proposal/Covariance Preflight

- Route: `{route_row['route']}`
- Status: `{route_row['status']}`
- Evidence: {route_row['evidence']}
- Next action: {route_row['next_action']}
- False-block recovery: applied after D411 named D412 as a safe next frontier.
- Nonclaim: {route_row['nonclaim']}
""",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in [RUN, LOCAL, NODE_DIR, Path(os.environ["MPLCONFIGDIR"]), Path(os.environ["NUMBA_CACHE_DIR"])]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D412",
        "objective": "Appendix L proposal/covariance preflight from D411 candidate",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "false_blocked_goal_recovery": True,
        "nonclaims": ["no_posterior_mode", "no_exact_covariance", "no_mcmc", "no_appendix_l_replication", "no_final_bgs_truth"],
    }
    required = [PLAN, D404_SCRIPT, D411_RESULT, D411_CANDIDATE, D411_CURVATURE]
    missing = [path for path in required if not path.exists()]
    if missing:
        result.update({"verdict": "D412_APPENDIX_L_PROPOSAL_COVARIANCE_PREFLIGHT_BLOCKED_MISSING_INPUTS", "missing": [rel(path) for path in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2
    try:
        global D404
        D404 = load_module(D404_SCRIPT, "d412_d404_runner")
        d411_result = json.loads(D411_RESULT.read_text(encoding="utf-8"))
        names, vector, candidate_summary = load_candidate(D411_CANDIDATE)
        mod, loaded, _obs_cov = D404.setup_model(D404.SELECTED_YAML, D404.DATA_PATH)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if prior_names != names:
            raise RuntimeError("D411 candidate parameter names do not match D404 model prior_names")
        base = evaluate(mod, vector)
        if not base["all_finite"]:
            raise RuntimeError(f"D411 candidate is not finite: {base['error']}")
        baseline = {
            "candidate": "d401_v2_forward_rp_qp",
            "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
            "lprior": base["lprior"],
            "llike": base["llike"],
            "lprob": base["lprob"],
            "all_finite": base["all_finite"],
            "recorded_d411_lprob": candidate_summary.get("constructed_lprob"),
            "lprob_residual_vs_d411": float(base["lprob"] - float(candidate_summary.get("constructed_lprob", math.nan))),
            "source_candidate": rel(D411_CANDIDATE),
            "source_candidate_sha256": sha256(D411_CANDIDATE),
            "d411_verdict": d411_result.get("verdict"),
            "error": base["error"],
        }
        write_tsv(BASELINE_TSV, [baseline], list(baseline.keys()))
        diag_rows, diag_summary = diagonal_curvature(mod, names, vector, base)
        selected, steps, precision, hessian_rows, eigen_rows, hessian_info = selected_hessian(mod, names, vector, base)
        cov_status, cov, cov_info = covariance_from_precision(precision)
        cov_diag = np.sqrt(np.maximum(np.diag(cov), MIN_STEP * MIN_STEP))
        proposal_steps = {
            name: float(min(max(cov_diag[i] * 0.25, MIN_STEP), MAX_PROPOSAL_SCALE_FRACTION * max(abs(float(vector[names.index(name)])), 1.0)))
            for i, name in enumerate(selected)
        }
        cloud_rows, cloud_summary = proposal_cloud(mod, names, vector, base, selected, proposal_steps, cov_status)
        summary = {
            "candidate": "d401_v2_forward_rp_qp",
            "baseline_lprior": base["lprior"],
            "baseline_llike": base["llike"],
            "baseline_lprob": base["lprob"],
            "recorded_d411_lprob": candidate_summary.get("constructed_lprob"),
            "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
            "d411_candidate_json": rel(D411_CANDIDATE),
            "d411_candidate_json_sha256": sha256(D411_CANDIDATE),
            "selected_parameters": ";".join(selected),
            "selected_steps": ";".join(f"{name}:{steps[i]:.8g}" for i, name in enumerate(selected)),
            **diag_summary,
            **hessian_info,
            **cov_info,
            **cloud_summary,
        }
        proposal_json, proposal_npz = save_proposal(names, vector, selected, cov, proposal_steps, summary)
        summary["proposal_json"] = rel(proposal_json)
        summary["proposal_npz"] = rel(proposal_npz)
        summary["proposal_json_sha256"] = sha256(proposal_json)
        summary["proposal_npz_sha256"] = sha256(proposal_npz)
        route_row = route(summary)
        verdict = {
            ("pass", "raw_pd_covariance_preflight_pass"): "D412_APPENDIX_L_RAW_PD_COVARIANCE_PREFLIGHT_PASS_D413_NOMINATED",
            ("weak_pass", "regularized_svd_proposal_preflight_pass"): "D412_APPENDIX_L_REGULARIZED_SVD_PROPOSAL_PREFLIGHT_PASS_D413_NOMINATED",
        }.get((route_row["status"], route_row["route"]), "D412_APPENDIX_L_PROPOSAL_COVARIANCE_PREFLIGHT_BLOCKED")

        write_tsv(DIAG_TSV, diag_rows, ["candidate", "parameter_index", "parameter", "is_appendix_l_parameter", "center_value", "step", "minus_value", "plus_value", "minus_lprior", "minus_llike", "minus_lprob", "center_lprob", "plus_lprior", "plus_llike", "plus_lprob", "diagonal_curvature", "curvature_status", "finite_pair", "symmetric_step_ok", "move_status", "minus_error", "plus_error"])
        write_tsv(HESSIAN_TSV, hessian_rows, ["row_parameter", "col_parameter", "hessian_value", "status"])
        write_tsv(EIGEN_TSV, eigen_rows, ["eigen_index", "precision_eigenvalue", "top_loadings"])
        write_tsv(PROPOSAL_CLOUD_TSV, cloud_rows, ["proposal_label", "parameter", "direction", "center_value", "proposal_step", "trial_value", "lprior", "llike", "lprob", "gain_vs_center", "all_finite", "error"])
        write_tsv(SUMMARY_TSV, [summary], list(summary.keys()))
        write_tsv(ROUTE_TSV, [{**route_row, "phase": "D412"}], ["phase", "route", "status", "evidence", "next_action", "nonclaim"])
        write_tsv(STOP_AUDIT_TSV, stop_audit(route_row), ["audit_question", "answer", "evidence"])
        write_markdown(verdict, summary, route_row)
        result.update({
            "verdict": verdict,
            "elapsed_seconds": time.time() - started,
            "summary": rel(SUMMARY_TSV),
            "route_matrix": rel(ROUTE_TSV),
            "stop_audit": rel(STOP_AUDIT_TSV),
            "phase_result": rel(PHASE_RESULT),
            "senior_readout": rel(SENIOR_READOUT),
            "route": route_row,
            "summary_row": summary,
        })
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D412_APPENDIX_L_PROPOSAL_COVARIANCE_PREFLIGHT_BLOCKED",
                "elapsed_seconds": time.time() - started,
                "error": f"{type(exc).__name__}: {exc}",
                "traceback_tail": traceback.format_exc().splitlines()[-24:],
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2

    manifest_rows = []
    for kind, path in [
        ("plan", PLAN),
        ("script", Path(__file__).resolve()),
        ("d411_result", D411_RESULT),
        ("d411_candidate", D411_CANDIDATE),
        ("d411_curvature", D411_CURVATURE),
        ("baseline", BASELINE_TSV),
        ("diagonal_curvature", DIAG_TSV),
        ("selected_hessian", HESSIAN_TSV),
        ("eigen", EIGEN_TSV),
        ("proposal_cloud", PROPOSAL_CLOUD_TSV),
        ("summary", SUMMARY_TSV),
        ("route", ROUTE_TSV),
        ("stop_audit", STOP_AUDIT_TSV),
        ("phase_result", PHASE_RESULT),
        ("senior_readout", SENIOR_READOUT),
        ("node_card", NODE_CARD),
        ("result_json", RESULT_JSON),
    ]:
        if path.exists():
            manifest_rows.append({"artifact": kind, "path": rel(path), "sha256": sha256(path)})
    write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "path", "sha256"])
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0 if result["verdict"] != "D412_APPENDIX_L_PROPOSAL_COVARIANCE_PREFLIGHT_BLOCKED" else 2


if __name__ == "__main__":
    raise SystemExit(main())
