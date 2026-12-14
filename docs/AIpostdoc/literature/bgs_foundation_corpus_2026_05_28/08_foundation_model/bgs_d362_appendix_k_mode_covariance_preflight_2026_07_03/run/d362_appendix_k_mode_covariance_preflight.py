#!/usr/bin/env python3
"""D362 Appendix K mode-covariance preflight around the D361 candidate."""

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

PLAN = ROOT / "docs/plans/bgs_d362_appendix_k_mode_covariance_preflight_plan_2026_07_03.md"
D356_SCRIPT = BASE / "bgs_d356_appendix_k_source_guarded_continuation_2026_07_02/run/d356_appendix_k_source_guarded_continuation.py"
D360_SCRIPT = BASE / "bgs_d360_appendix_k_guarded_profile_mode_construction_2026_07_03/run/d360_appendix_k_guarded_profile_mode_construction.py"
D361_CANDIDATE = BASE / "bgs_d361_appendix_k_late_stage_boundary_closure_2026_07_03/local_outputs/appendix_k_extended_1983q1_2019q4_d361_late_stage_boundary_candidate.json"
D361_CLOUD = BASE / "bgs_d361_appendix_k_late_stage_boundary_closure_2026_07_03/run/d361_final_cloud.tsv"
D361_ANCHORS = BASE / "bgs_d361_appendix_k_late_stage_boundary_closure_2026_07_03/run/d361_source_anchor_table.tsv"

RESULT_JSON = RUN / "d362_appendix_k_mode_covariance_preflight_result.json"
BASELINE_TSV = RUN / "d362_baseline_screen.tsv"
DIAG_TSV = RUN / "d362_diagonal_curvature.tsv"
HESSIAN_TSV = RUN / "d362_selected_hessian_matrix.tsv"
EIGEN_TSV = RUN / "d362_selected_hessian_eigen.tsv"
PROPOSAL_CLOUD_TSV = RUN / "d362_proposal_cloud.tsv"
SUMMARY_TSV = RUN / "d362_summary.tsv"
ROUTE_TSV = RUN / "d362_route_matrix.tsv"
MANIFEST_TSV = RUN / "d362_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d362_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d362.md"
NODE_CARD = NODE_DIR / "d362_node_appendix_k_mode_covariance_preflight.md"

SEED = "appendix_k_extended_1983q1_2019q4"
START_VARIANT = "d361_late_stage_boundary_candidate"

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
    "lamb_cbl",
    "sig_cbl",
    "rho_lk",
    "rho_g",
    "mean_term_spread",
]

STEP_SCALE = 0.5
FULL_DIAG_STEP_SCALE = 0.5
MIN_SCALE = 1e-5
MAX_SCALE_FRACTION = 0.02
CURVATURE_EIG_TOL = 1e-7
FINITE_RATE_PASS = 0.95
IMPROVEMENT_RATE_MAX = 0.25
BEST_GAIN_PASS = 1.0
IMPROVEMENT_TOL = 1e-4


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


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, check=False, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return proc.stdout.strip() or "UNKNOWN"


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


def load_module(path: Path, name: str):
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


def load_candidate() -> tuple[list[str], np.ndarray, dict[str, Any]]:
    payload = json.loads(D361_CANDIDATE.read_text(encoding="utf-8"))
    return [str(x) for x in payload["parameter_names"]], np.asarray(payload["candidate_vector"], dtype=float), payload


def values(names: list[str], vector: np.ndarray) -> dict[str, float]:
    return {name: float(vector[idx]) for idx, name in enumerate(names)}


def d361_scale_map() -> dict[tuple[int, str], dict[str, str]]:
    out: dict[tuple[int, str], dict[str, str]] = {}
    for row in read_tsv(D361_CLOUD):
        try:
            idx = int(row.get("parameter_index", "-1"))
        except ValueError:
            continue
        direction = row.get("direction", "")
        if idx >= 0 and direction in {"minus", "plus"}:
            out[(idx, direction)] = row
    return out


def scale_for(scale_map: dict[tuple[int, str], dict[str, str]], idx: int, direction: str, value: float) -> tuple[float, str]:
    row = scale_map.get((idx, direction))
    scale = safe_float(row.get("proposal_scale")) if row else math.nan
    source = "d361_final_cloud" if row else "fallback_missing_d361_row"
    if not math.isfinite(scale) or scale <= 0:
        scale = max(MIN_SCALE, 0.0025 * max(abs(value), 1.0))
        source = "fallback_bad_d361_scale"
    return scale, source


def sym_step(d349: Any, mod: Any, vector: np.ndarray, idx: int, scale_map: dict[tuple[int, str], dict[str, str]], step_scale: float) -> tuple[float, str]:
    bounds = d349.D309.bounds_for(mod, len(vector))
    lower, upper = bounds[idx]
    base = float(vector[idx])
    plus, plus_source = scale_for(scale_map, idx, "plus", base)
    minus, minus_source = scale_for(scale_map, idx, "minus", base)
    raw = step_scale * min(plus, minus)
    if math.isfinite(lower):
        raw = min(raw, 0.45 * max(base - lower - 1e-9, 0.0))
    if math.isfinite(upper):
        raw = min(raw, 0.45 * max(upper - base - 1e-9, 0.0))
    raw = max(raw, MIN_SCALE)
    return raw, f"{plus_source}|{minus_source}"


def evaluate(d309: Any, mod: Any, vector: np.ndarray) -> dict[str, Any]:
    return d309.evaluate_components(mod, vector)


def shifted(vector: np.ndarray, idx: int, amount: float) -> np.ndarray:
    out = vector.copy()
    out[idx] = float(out[idx] + amount)
    return out


def diagonal_curvature(d349: Any, d356: Any, mod: Any, names: list[str], vector: np.ndarray, base: dict[str, Any], scale_map: dict[tuple[int, str], dict[str, str]]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    finite = 0
    negative = 0
    positive = 0
    near_flat = 0
    nonfinite = 0
    worst_positive: list[tuple[str, float]] = []
    most_negative: list[tuple[str, float]] = []
    for idx, name in enumerate(names):
        step, source = sym_step(d349, mod, vector, idx, scale_map, FULL_DIAG_STEP_SCALE)
        minus = shifted(vector, idx, -step)
        plus = shifted(vector, idx, step)
        ok_minus, issues_minus = d356.source_guard(names, minus)
        ok_plus, issues_plus = d356.source_guard(names, plus)
        if not ok_minus or not ok_plus:
            comp_minus = {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": f"source_guard:{issues_minus}"}
            comp_plus = {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": f"source_guard:{issues_plus}"}
        else:
            comp_minus = evaluate(d349.D309, mod, minus)
            comp_plus = evaluate(d349.D309, mod, plus)
        pair_finite = bool(comp_minus["all_finite"] and comp_plus["all_finite"])
        curvature = float((comp_plus["lprob"] - 2.0 * base["lprob"] + comp_minus["lprob"]) / (step * step)) if pair_finite else math.nan
        if pair_finite and math.isfinite(curvature):
            finite += 1
            if curvature < -CURVATURE_EIG_TOL:
                status = "negative"
                negative += 1
                most_negative.append((name, curvature))
            elif curvature > CURVATURE_EIG_TOL:
                status = "positive"
                positive += 1
                worst_positive.append((name, curvature))
            else:
                status = "near_flat"
                near_flat += 1
        else:
            status = "nonfinite"
            nonfinite += 1
        rows.append(
            {
                "parameter_index": idx,
                "parameter": name,
                "center_value": float(vector[idx]),
                "step": step,
                "step_source": source,
                "minus_lprior": comp_minus["lprior"],
                "minus_llike": comp_minus["llike"],
                "minus_lprob": comp_minus["lprob"],
                "center_lprob": base["lprob"],
                "plus_lprior": comp_plus["lprior"],
                "plus_llike": comp_plus["llike"],
                "plus_lprob": comp_plus["lprob"],
                "diagonal_curvature": curvature,
                "curvature_status": status,
                "pair_finite": pair_finite,
                "minus_error": comp_minus["error"],
                "plus_error": comp_plus["error"],
            }
        )
    worst_positive.sort(key=lambda x: x[1], reverse=True)
    most_negative.sort(key=lambda x: x[1])
    summary = {
        "diag_dimension": len(names),
        "diag_finite_count": finite,
        "diag_finite_rate": finite / len(names) if names else 0.0,
        "diag_negative_count": negative,
        "diag_positive_count": positive,
        "diag_near_flat_count": near_flat,
        "diag_nonfinite_count": nonfinite,
        "diag_worst_positive": ";".join(f"{n}:{v:.8g}" for n, v in worst_positive[:10]),
        "diag_most_negative": ";".join(f"{n}:{v:.8g}" for n, v in most_negative[:10]),
    }
    return rows, summary


def selected_hessian(d349: Any, d356: Any, mod: Any, names: list[str], vector: np.ndarray, base: dict[str, Any], scale_map: dict[tuple[int, str], dict[str, str]]) -> tuple[list[str], np.ndarray, np.ndarray, list[dict[str, Any]], list[dict[str, Any]]]:
    selected = [name for name in SELECTED_PARAMS if name in names]
    idxs = [names.index(name) for name in selected]
    steps = np.asarray([sym_step(d349, mod, vector, idx, scale_map, STEP_SCALE)[0] for idx in idxs], dtype=float)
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
            trial[idx] += amount
        ok, issues = d356.source_guard(names, trial)
        if not ok:
            comp = {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": f"source_guard:{issues}"}
        else:
            comp = evaluate(d349.D309, mod, trial)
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
    finite_h = np.where(np.isfinite(hess), hess, 0.0)
    sym_h = 0.5 * (finite_h + finite_h.T)
    precision = -sym_h
    eigvals, eigvecs = np.linalg.eigh(precision)
    order = np.argsort(eigvals)
    eigvals = eigvals[order]
    eigvecs = eigvecs[:, order]
    eig_rows = []
    for k, eig in enumerate(eigvals):
        loadings = sorted([(selected[i], float(eigvecs[i, k])) for i in range(m)], key=lambda x: abs(x[1]), reverse=True)
        eig_rows.append(
            {
                "eigen_index": k,
                "precision_eigenvalue": float(eig),
                "top_loadings": ";".join(f"{n}:{v:.4g}" for n, v in loadings[:6]),
            }
        )
    return selected, steps, precision, rows, eig_rows


def covariance_from_precision(precision: np.ndarray) -> tuple[str, np.ndarray, dict[str, Any]]:
    eigvals, eigvecs = np.linalg.eigh(0.5 * (precision + precision.T))
    min_eig = float(np.min(eigvals))
    max_eig = float(np.max(eigvals))
    if min_eig > CURVATURE_EIG_TOL:
        cov = np.linalg.inv(precision)
        status = "raw_pd_covariance"
    else:
        floor = max(CURVATURE_EIG_TOL, 1e-4 * max(abs(max_eig), 1.0))
        reg_vals = np.maximum(eigvals, floor)
        cov = (eigvecs * (1.0 / reg_vals)) @ eigvecs.T
        status = "regularized_svd_proposal"
    info = {
        "precision_min_eigenvalue": min_eig,
        "precision_max_eigenvalue": max_eig,
        "precision_condition_abs": abs(max_eig) / max(abs(min_eig), CURVATURE_EIG_TOL),
        "covariance_status": status,
    }
    return status, 0.5 * (cov + cov.T), info


def proposal_cloud(d349: Any, d356: Any, mod: Any, names: list[str], vector: np.ndarray, base: dict[str, Any], selected: list[str], proposal_steps: dict[str, float], label: str) -> tuple[list[dict[str, Any]], dict[str, Any]]:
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
            trial = shifted(vector, idx, sign * step)
            ok, issues = d356.source_guard(names, trial)
            if not ok:
                comp = {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": f"source_guard:{issues}"}
            else:
                comp = evaluate(d349.D309, mod, trial)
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
                    "trial_value": float(trial[idx]),
                    "lprior": comp["lprior"],
                    "llike": comp["llike"],
                    "lprob": comp["lprob"],
                    "gain_vs_center": gain,
                    "all_finite": comp["all_finite"],
                    "error": comp["error"],
                }
            )
    total = len(rows)
    top.sort(key=lambda x: x[1], reverse=True)
    summary = {
        f"{label}_cloud_points": total,
        f"{label}_finite_count": finite,
        f"{label}_finite_rate": finite / total if total else 0.0,
        f"{label}_improving_count": improving,
        f"{label}_improving_rate": improving / finite if finite else 1.0,
        f"{label}_best_gain": best if math.isfinite(best) else math.nan,
        f"{label}_worst_gain": worst if math.isfinite(worst) else math.nan,
        f"{label}_top_improvers": ";".join(f"{n}:{v:.8g}" for n, v in top[:10]),
    }
    return rows, summary


def save_proposal(names: list[str], vector: np.ndarray, selected: list[str], covariance: np.ndarray, proposal_steps: dict[str, float], summary: dict[str, Any]) -> tuple[Path, Path]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    json_path = LOCAL / "appendix_k_d361_d362_mode_covariance_preflight.json"
    npz_path = LOCAL / "appendix_k_d361_d362_mode_covariance_preflight.npz"
    payload = {
        "seed": SEED,
        "source_candidate": rel(D361_CANDIDATE),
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
            "not_appendix_replication",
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
    label = summary["selected_covariance_status"]
    finite_rate = safe_float(summary.get(f"{label}_finite_rate"))
    improving_rate = safe_float(summary.get(f"{label}_improving_rate"))
    best_gain = safe_float(summary.get(f"{label}_best_gain"))
    cloud_pass = finite_rate >= FINITE_RATE_PASS and improving_rate < IMPROVEMENT_RATE_MAX and best_gain < BEST_GAIN_PASS
    if label == "raw_pd_covariance" and cloud_pass:
        route_name = "raw_pd_covariance_preflight_pass"
        status = "pass"
        next_action = "plan bounded sampler smoke test from the raw-PD D362 covariance preflight artifact"
    elif label == "regularized_svd_proposal" and cloud_pass:
        route_name = "regularized_svd_proposal_preflight_pass"
        status = "weak_pass"
        next_action = "plan bounded sampler smoke test using regularized proposal, while preserving non-identification/boundary caveat"
    else:
        route_name = "curvature_or_proposal_blocker"
        status = "blocked"
        next_action = "inspect curvature/proposal failures before sampler work"
    evidence = (
        f"baseline_lprob={summary.get('baseline_lprob')} diag_finite={summary.get('diag_finite_count')}/{summary.get('diag_dimension')} "
        f"diag_positive={summary.get('diag_positive_count')} precision_min={summary.get('precision_min_eigenvalue')} "
        f"cov_status={label} proposal_finite={finite_rate} proposal_improve={improving_rate} "
        f"proposal_best={best_gain} pac={summary.get('pac')} lamb_cbl={summary.get('lamb_cbl')}"
    )
    return {
        "route": route_name,
        "status": status,
        "evidence": evidence,
        "next_action": next_action,
        "nonclaim": "mode-covariance preflight only; not posterior mode, posterior covariance, MCMC convergence, Appendix replication, final BGS truth, or paper-error proof",
    }


def write_markdown(verdict: str, summary: dict[str, Any], route_row: dict[str, Any]) -> None:
    PHASE_RESULT.write_text(
        f"""# D362 Phase Result: Appendix K Mode-Covariance Preflight

Date: 2026-07-03 HKT

Verdict: `{verdict}`

D362 tested local curvature and proposal geometry around the D361 Appendix K
candidate. It did not edit source YAML/data/model files and did not run MCMC,
posterior sampling, counterfactuals, or Appendix-output replication.

## Summary

- Baseline lprob: `{summary.get('baseline_lprob')}`
- Baseline guard: `{summary.get('source_guard_ok')}:{summary.get('source_guard_issues')}`
- Diagonal curvature finite rate: `{summary.get('diag_finite_rate')}`
- Diagonal positive-curvature count: `{summary.get('diag_positive_count')}`
- Selected covariance status: `{summary.get('selected_covariance_status')}`
- Precision min eigenvalue: `{summary.get('precision_min_eigenvalue')}`
- Proposal finite rate: `{summary.get(str(summary.get('selected_covariance_status')) + '_finite_rate')}`
- Proposal improving rate: `{summary.get(str(summary.get('selected_covariance_status')) + '_improving_rate')}`
- Proposal best gain: `{summary.get(str(summary.get('selected_covariance_status')) + '_best_gain')}`
- `pac`: `{summary.get('pac')}`
- `lamb_cbl`: `{summary.get('lamb_cbl')}`

## Route Decision

- Route: `{route_row['route']}`
- Status: `{route_row['status']}`
- Evidence: {route_row['evidence']}
- Next action: {route_row['next_action']}

## Artifacts

- Baseline screen: `run/d362_baseline_screen.tsv`
- Diagonal curvature: `run/d362_diagonal_curvature.tsv`
- Selected Hessian matrix: `run/d362_selected_hessian_matrix.tsv`
- Hessian eigen diagnostics: `run/d362_selected_hessian_eigen.tsv`
- Proposal cloud: `run/d362_proposal_cloud.tsv`
- Summary: `run/d362_summary.tsv`
- Route matrix: `run/d362_route_matrix.tsv`
- Proposal artifact: `local_outputs/appendix_k_d361_d362_mode_covariance_preflight.json`

## Nonclaims

D362 is not a posterior mode, posterior covariance, MCMC convergence,
Appendix-output replication, final BGS truth, paper-error proof, or committee
submission completion.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D362 Appendix K Mode-Covariance Preflight

D362 verdict: `{verdict}`.

Route: `{route_row['route']}`. Evidence: {route_row['evidence']}

Use D362 only to decide the next sampler-smoke/debug gate. It does not certify
posterior validity or replication.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D362 Node: Appendix K Mode-Covariance Preflight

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
        "phase": "D362",
        "objective": "Appendix K mode-covariance preflight",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "plan": rel(PLAN),
        "nonclaims": ["no_posterior_mode", "no_posterior_covariance", "no_mcmc", "no_appendix_replication", "no_final_bgs_truth"],
    }
    required = [PLAN, D356_SCRIPT, D360_SCRIPT, D361_CANDIDATE, D361_CLOUD, D361_ANCHORS]
    missing = [path for path in required if not path.exists()]
    if missing:
        result.update({"verdict": "D362_APPENDIX_K_MODE_COVARIANCE_PREFLIGHT_BLOCKED", "missing": [rel(path) for path in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2
    try:
        d356 = load_module(D356_SCRIPT, "d362_d356")
        d360 = load_module(D360_SCRIPT, "d362_d360")
        d349 = d356.load_module(d356.D349_SCRIPT, "d362_d349")
        d349.PKG = PKG
        d349.RUN = RUN
        d349.LOCAL = LOCAL
        d349.NODE_DIR = NODE_DIR
        d349.PLAN = PLAN
        d349.RESULT_JSON = RESULT_JSON
        d349.D309 = d349.load_module(d349.D309_SCRIPT, "d362_d349_d309")
        d349.D341 = d349.load_module(d349.D341_SCRIPT, "d362_d349_d341")
        d349.D341.D309 = d349.D309
        seed_info = next(item for item in d349.D309.SEEDS if item["seed"] == SEED)
        mod, loaded = d349.D309.setup_model(seed_info)
        names, vector, source_payload = load_candidate()
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if names != prior_names:
            raise RuntimeError("parameter names mismatch between D361 candidate and pydsge model")
        guard_ok, guard_issues = d356.source_guard(names, vector)
        base = evaluate(d349.D309, mod, vector) if guard_ok else {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": f"source_guard:{guard_issues}"}
        vals = values(names, vector)
        baseline = {
            "start_variant": START_VARIANT,
            "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
            "source_guard_ok": guard_ok,
            "source_guard_issues": guard_issues,
            "lprior": base["lprior"],
            "llike": base["llike"],
            "lprob": base["lprob"],
            "all_finite": base["all_finite"],
            "pac": vals.get("pac", math.nan),
            "lamb_cbl": vals.get("lamb_cbl", math.nan),
            "sig_cbl": vals.get("sig_cbl", math.nan),
            "rho_z": vals.get("rho_z", math.nan),
            "rho_g": vals.get("rho_g", math.nan),
            "root_gap_min": d356.root_gap(vals),
            "source_candidate": rel(D361_CANDIDATE),
            "error": base["error"],
        }
        write_tsv(BASELINE_TSV, [baseline], ["start_variant", "loaded_rows", "source_guard_ok", "source_guard_issues", "lprior", "llike", "lprob", "all_finite", "pac", "lamb_cbl", "sig_cbl", "rho_z", "rho_g", "root_gap_min", "source_candidate", "error"])
        if not base["all_finite"]:
            raise RuntimeError(f"baseline candidate is not finite: {base['error']}")
        scale_map = d361_scale_map()
        diag_rows, diag_summary = diagonal_curvature(d349, d356, mod, names, vector, base, scale_map)
        selected, steps, precision, hessian_rows, eigen_rows = selected_hessian(d349, d356, mod, names, vector, base, scale_map)
        cov_status, cov, cov_info = covariance_from_precision(precision)
        cov_diag = np.sqrt(np.maximum(np.diag(cov), MIN_SCALE * MIN_SCALE))
        proposal_steps = {name: float(min(max(cov_diag[i] * 0.25, MIN_SCALE), MAX_SCALE_FRACTION * max(abs(vals[name]), 1.0))) for i, name in enumerate(selected)}
        cloud_rows, cloud_summary = proposal_cloud(d349, d356, mod, names, vector, base, selected, proposal_steps, cov_status)
        summary = {
            "seed": SEED,
            "start_variant": START_VARIANT,
            "baseline_lprior": base["lprior"],
            "baseline_llike": base["llike"],
            "baseline_lprob": base["lprob"],
            "source_guard_ok": guard_ok,
            "source_guard_issues": guard_issues,
            "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
            "pac": vals.get("pac", math.nan),
            "lamb_cbl": vals.get("lamb_cbl", math.nan),
            "sig_cbl": vals.get("sig_cbl", math.nan),
            "rho_z": vals.get("rho_z", math.nan),
            "rho_g": vals.get("rho_g", math.nan),
            "selected_parameters": ";".join(selected),
            "selected_covariance_status": cov_status,
            **diag_summary,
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
            ("pass", "raw_pd_covariance_preflight_pass"): "D362_APPENDIX_K_RAW_PD_COVARIANCE_PREFLIGHT_PASS",
            ("weak_pass", "regularized_svd_proposal_preflight_pass"): "D362_APPENDIX_K_REGULARIZED_SVD_PROPOSAL_PREFLIGHT_PASS",
        }.get((route_row["status"], route_row["route"]), "D362_APPENDIX_K_MODE_COVARIANCE_PREFLIGHT_BLOCKED")

        write_tsv(DIAG_TSV, diag_rows, ["parameter_index", "parameter", "center_value", "step", "step_source", "minus_lprior", "minus_llike", "minus_lprob", "center_lprob", "plus_lprior", "plus_llike", "plus_lprob", "diagonal_curvature", "curvature_status", "pair_finite", "minus_error", "plus_error"])
        write_tsv(HESSIAN_TSV, hessian_rows, ["row_parameter", "col_parameter", "hessian_value", "status"])
        write_tsv(EIGEN_TSV, eigen_rows, ["eigen_index", "precision_eigenvalue", "top_loadings"])
        write_tsv(PROPOSAL_CLOUD_TSV, cloud_rows, ["proposal_label", "parameter", "direction", "center_value", "proposal_step", "trial_value", "lprior", "llike", "lprob", "gain_vs_center", "all_finite", "error"])
        write_tsv(SUMMARY_TSV, [summary], list(summary.keys()))
        write_tsv(ROUTE_TSV, [{**route_row, "phase": "D362", "seed": SEED}], ["phase", "seed", "route", "status", "evidence", "next_action", "nonclaim"])
        write_markdown(verdict, summary, route_row)
        result.update({
            "verdict": verdict,
            "elapsed_seconds": time.time() - started,
            "summary": rel(SUMMARY_TSV),
            "route_matrix": rel(ROUTE_TSV),
            "phase_result": rel(PHASE_RESULT),
            "route": route_row,
            "summary_row": summary,
        })
    except Exception as exc:  # noqa: BLE001
        result.update({
            "verdict": "D362_APPENDIX_K_MODE_COVARIANCE_PREFLIGHT_BLOCKED",
            "elapsed_seconds": time.time() - started,
            "error": f"{type(exc).__name__}: {exc}",
            "traceback_tail": traceback.format_exc().splitlines()[-16:],
        })
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2

    manifest_rows = []
    for kind, path in [
        ("plan", PLAN),
        ("script", Path(__file__).resolve()),
        ("baseline", BASELINE_TSV),
        ("diagonal_curvature", DIAG_TSV),
        ("selected_hessian", HESSIAN_TSV),
        ("eigen", EIGEN_TSV),
        ("proposal_cloud", PROPOSAL_CLOUD_TSV),
        ("summary", SUMMARY_TSV),
        ("route", ROUTE_TSV),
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
    return 0 if result["verdict"] != "D362_APPENDIX_K_MODE_COVARIANCE_PREFLIGHT_BLOCKED" else 2


if __name__ == "__main__":
    raise SystemExit(main())
