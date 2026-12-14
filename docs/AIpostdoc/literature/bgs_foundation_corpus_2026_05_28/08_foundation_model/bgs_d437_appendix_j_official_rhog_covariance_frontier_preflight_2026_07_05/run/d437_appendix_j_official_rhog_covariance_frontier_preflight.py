#!/usr/bin/env python3
"""D437 Appendix J official-rho_g covariance-frontier preflight."""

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
OUT = PKG / "local_outputs"
NODE_DIR = PKG / "node_cards"

PLAN = ROOT / "docs/plans/bgs_d437_appendix_j_official_rhog_covariance_frontier_preflight_plan_2026_07_05.md"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"

J_CANDIDATES = {
    "appendix_j_strict_1983q1_2008q2": BASE
    / "bgs_d351_appendix_j_late_stage_cloud_closure_2026_07_02/local_outputs/appendix_j_strict_1983q1_2008q2_d347_constrained_d349_constrained_source_candidate.json",
    "appendix_j_strict_1983q1_2008q3": BASE
    / "bgs_d351_appendix_j_late_stage_cloud_closure_2026_07_02/local_outputs/appendix_j_strict_1983q1_2008q3_d347_constrained_d349_constrained_source_candidate.json",
}

RESULT_JSON = RUN / "d437_appendix_j_covariance_frontier_result.json"
SUMMARY_TSV = RUN / "d437_appendix_j_endpoint_summary.tsv"
DIAG_TSV = RUN / "d437_appendix_j_diagonal_curvature.tsv"
HESS_TSV = RUN / "d437_appendix_j_selected_hessian.tsv"
PROPOSAL_TSV = RUN / "d437_appendix_j_svd_proposal_cloud.tsv"
ROUTE_TSV = RUN / "d437_appendix_j_route_matrix.tsv"
MANIFEST_TSV = RUN / "d437_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d437_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d437.md"
NODE_CARD = NODE_DIR / "d437_node_appendix_j_covariance_frontier.md"

OFFICIAL_RHOG_MODE = 0.976
STEP_SCALE = 0.25
HESSIAN_STEP_SCALE = 0.10
PROPOSAL_SCALE = 0.35
POS_TOL = 1e-6
CLOUD_GAIN_FRONTIER = 0.5
SELECTED_NAMES = [
    "rho_g",
    "rho_z",
    "theta",
    "phi_pi",
    "h",
    "sig_w",
    "sig_i",
    "alpha",
    "rho_u",
    "trend",
    "rho_gz",
    "mean_term_spread",
    "rho",
    "phi_y",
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
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    return proc.stdout.strip() or "UNKNOWN"


def seed_for(d309: Any, seed_name: str) -> dict[str, Any]:
    for seed in d309.SEEDS:
        if seed["seed"] == seed_name:
            return seed
    raise KeyError(seed_name)


def load_candidate(path: Path) -> tuple[list[str], np.ndarray, dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    return (
        [str(name) for name in payload["parameter_names"]],
        np.asarray(payload["candidate_vector"], dtype=float),
        dict(payload.get("summary", {})),
    )


def evaluate(d309: Any, mod: Any, vector: np.ndarray) -> dict[str, Any]:
    return d309.evaluate_components(mod, vector)


def official_rhog_vector(names: list[str], vector: np.ndarray) -> np.ndarray:
    out = vector.copy()
    out[names.index("rho_g")] = OFFICIAL_RHOG_MODE
    return out


def perturb(d309: Any, vector: np.ndarray, idx: int, sign: int, step: float, bounds: list[tuple[float, float]]) -> tuple[np.ndarray, float, str]:
    lower, upper = bounds[idx]
    return d309.clipped_perturb(vector, idx, sign, step, lower, upper)


def diagonal_curvature(d309: Any, mod: Any, endpoint: str, names: list[str], vector: np.ndarray, base: dict[str, Any], bounds: list[tuple[float, float]]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    curvatures: list[float] = []
    positive: list[tuple[str, float]] = []
    negative: list[tuple[str, float]] = []
    nonfinite = 0
    for idx, name in enumerate(names):
        step = d309.local_step(float(vector[idx]), *bounds[idx]) * STEP_SCALE
        minus_vec, minus_value, minus_status = perturb(d309, vector, idx, -1, step, bounds)
        plus_vec, plus_value, plus_status = perturb(d309, vector, idx, 1, step, bounds)
        minus = evaluate(d309, mod, minus_vec)
        plus = evaluate(d309, mod, plus_vec)
        minus_step = float(vector[idx] - minus_value)
        plus_step = float(plus_value - vector[idx])
        symmetric = minus_step > 0 and plus_step > 0 and abs(minus_step - plus_step) <= max(1e-10, 0.02 * max(minus_step, plus_step))
        finite_pair = bool(minus["all_finite"] and plus["all_finite"] and symmetric)
        if finite_pair:
            denom = 0.5 * (minus_step + plus_step)
            curvature = float((plus["lprob"] - 2.0 * base["lprob"] + minus["lprob"]) / (denom * denom))
            curvatures.append(curvature)
            if curvature > POS_TOL:
                positive.append((name, curvature))
                status = "positive"
            elif curvature < -POS_TOL:
                negative.append((name, curvature))
                status = "negative"
            else:
                status = "near_flat"
        else:
            curvature = math.nan
            status = "nonfinite_or_asymmetric"
            nonfinite += 1
        rows.append(
            {
                "endpoint": endpoint,
                "parameter_index": idx,
                "parameter": name,
                "center_value": float(vector[idx]),
                "step": step,
                "minus_value": minus_value,
                "plus_value": plus_value,
                "minus_lprob": minus["lprob"],
                "center_lprob": base["lprob"],
                "plus_lprob": plus["lprob"],
                "diagonal_curvature": curvature,
                "status": status,
                "finite_pair": finite_pair,
                "minus_status": minus_status,
                "plus_status": plus_status,
                "minus_error": minus["error"],
                "plus_error": plus["error"],
            }
        )
    finite_count = len(curvatures)
    positive.sort(key=lambda item: item[1], reverse=True)
    negative.sort(key=lambda item: item[1])
    summary = {
        "diag_finite_count": finite_count,
        "diag_positive_count": len(positive),
        "diag_negative_count": len(negative),
        "diag_nonfinite_count": nonfinite,
        "diag_positive_parameters": ";".join(f"{name}:{val:.8g}" for name, val in positive[:12]),
        "diag_most_negative": ";".join(f"{name}:{val:.8g}" for name, val in negative[:12]),
        "diag_max": max(curvatures) if curvatures else math.nan,
        "diag_min": min(curvatures) if curvatures else math.nan,
    }
    return rows, summary


def selected_hessian(d309: Any, mod: Any, endpoint: str, names: list[str], vector: np.ndarray, base: dict[str, Any], bounds: list[tuple[float, float]]) -> tuple[list[dict[str, Any]], dict[str, Any], np.ndarray | None, list[int]]:
    selected = [name for name in SELECTED_NAMES if name in names]
    indices = [names.index(name) for name in selected]
    n = len(indices)
    H = np.full((n, n), np.nan)
    rows: list[dict[str, Any]] = []
    steps = [d309.local_step(float(vector[idx]), *bounds[idx]) * HESSIAN_STEP_SCALE for idx in indices]
    eval_cache: dict[tuple[int, ...], dict[str, Any]] = {}

    def eval_offset(offset: tuple[int, ...]) -> dict[str, Any]:
        if offset in eval_cache:
            return eval_cache[offset]
        trial = vector.copy()
        status_bits = []
        for local_i, sign in enumerate(offset):
            if sign == 0:
                continue
            idx = indices[local_i]
            moved, value, status = perturb(d309, trial, idx, sign, steps[local_i], bounds)
            trial = moved
            status_bits.append(f"{names[idx]}:{sign}:{status}:{value}")
        comp = evaluate(d309, mod, trial)
        comp = dict(comp)
        comp["move_status"] = ";".join(status_bits)
        eval_cache[offset] = comp
        return comp

    zero = tuple(0 for _ in indices)
    eval_cache[zero] = base
    for a in range(n):
        ep = [0] * n
        em = [0] * n
        ep[a] = 1
        em[a] = -1
        fp = eval_offset(tuple(ep))
        fm = eval_offset(tuple(em))
        if fp["all_finite"] and fm["all_finite"]:
            H[a, a] = (fp["lprob"] - 2.0 * base["lprob"] + fm["lprob"]) / (steps[a] * steps[a])
        rows.append(
            {
                "endpoint": endpoint,
                "row_parameter": selected[a],
                "col_parameter": selected[a],
                "hessian_value": H[a, a],
                "status": "finite" if math.isfinite(H[a, a]) else "nonfinite",
                "step_row": steps[a],
                "step_col": steps[a],
            }
        )
        for b in range(a + 1, n):
            epp = [0] * n
            epm = [0] * n
            emp = [0] * n
            emm = [0] * n
            epp[a] = epp[b] = 1
            epm[a] = 1
            epm[b] = -1
            emp[a] = -1
            emp[b] = 1
            emm[a] = emm[b] = -1
            fpp = eval_offset(tuple(epp))
            fpm = eval_offset(tuple(epm))
            fmp = eval_offset(tuple(emp))
            fmm = eval_offset(tuple(emm))
            if all(item["all_finite"] for item in [fpp, fpm, fmp, fmm]):
                val = (fpp["lprob"] - fpm["lprob"] - fmp["lprob"] + fmm["lprob"]) / (4.0 * steps[a] * steps[b])
                H[a, b] = H[b, a] = val
                status = "finite"
            else:
                val = math.nan
                status = "nonfinite"
            rows.append(
                {
                    "endpoint": endpoint,
                    "row_parameter": selected[a],
                    "col_parameter": selected[b],
                    "hessian_value": val,
                    "status": status,
                    "step_row": steps[a],
                    "step_col": steps[b],
                }
            )
            rows.append(
                {
                    "endpoint": endpoint,
                    "row_parameter": selected[b],
                    "col_parameter": selected[a],
                    "hessian_value": val,
                    "status": status,
                    "step_row": steps[b],
                    "step_col": steps[a],
                }
            )
    if np.isfinite(H).all():
        precision = -0.5 * (H + H.T)
        eig = np.linalg.eigvalsh(precision)
        summary = {
            "selected_parameters": ";".join(selected),
            "selected_hessian_status": "finite",
            "precision_min_eigenvalue": float(np.min(eig)),
            "precision_max_eigenvalue": float(np.max(eig)),
            "precision_condition_abs": float(abs(np.max(eig)) / max(abs(np.min(eig)), 1e-12)),
            "precision_pd": bool(np.min(eig) > 1e-10),
        }
        return rows, summary, precision, indices
    summary = {
        "selected_parameters": ";".join(selected),
        "selected_hessian_status": "nonfinite",
        "precision_min_eigenvalue": math.nan,
        "precision_max_eigenvalue": math.nan,
        "precision_condition_abs": math.nan,
        "precision_pd": False,
    }
    return rows, summary, None, indices


def proposal_cloud(d309: Any, mod: Any, endpoint: str, names: list[str], vector: np.ndarray, base: dict[str, Any], precision: np.ndarray | None, selected_indices: list[int], bounds: list[tuple[float, float]]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    if precision is None or not np.isfinite(precision).all():
        return [], {"proposal_status": "skipped_no_finite_precision"}
    ridge = 1e-8
    cov = np.linalg.pinv(precision + ridge * np.eye(precision.shape[0]))
    vals, vecs = np.linalg.eigh(cov)
    vals = np.maximum(vals, 0.0)
    rows: list[dict[str, Any]] = []
    finite = 0
    improve = 0
    best = -math.inf
    worst = math.inf
    top: list[tuple[str, str, float]] = []
    for local_i, idx in enumerate(selected_indices):
        scale = PROPOSAL_SCALE * math.sqrt(float(vals[local_i])) if local_i < len(vals) else 0.0
        if not math.isfinite(scale) or scale <= 0:
            scale = d309.local_step(float(vector[idx]), *bounds[idx]) * HESSIAN_STEP_SCALE
        direction_vec = vecs[:, local_i] * scale if local_i < vecs.shape[1] else np.zeros(len(selected_indices))
        for side, sign in [("minus", -1), ("plus", 1)]:
            trial = vector.copy()
            move_status = []
            for j, sidx in enumerate(selected_indices):
                proposed = float(trial[sidx] + sign * direction_vec[j])
                lower, upper = bounds[sidx]
                if math.isfinite(lower):
                    proposed = max(proposed, lower + 1e-9)
                if math.isfinite(upper):
                    proposed = min(proposed, upper - 1e-9)
                trial[sidx] = proposed
                move_status.append(f"{names[sidx]}={proposed:.8g}")
            comp = evaluate(d309, mod, trial)
            gain = float(comp["lprob"] - base["lprob"]) if comp["all_finite"] else math.nan
            if comp["all_finite"]:
                finite += 1
                best = max(best, gain)
                worst = min(worst, gain)
                if gain > 0:
                    improve += 1
                    top.append((names[idx], side, gain))
            rows.append(
                {
                    "endpoint": endpoint,
                    "basis_parameter": names[idx],
                    "side": side,
                    "scale": scale,
                    "lprior": comp["lprior"],
                    "llike": comp["llike"],
                    "lprob": comp["lprob"],
                    "gain_vs_base": gain,
                    "all_finite": comp["all_finite"],
                    "move_status": ";".join(move_status),
                    "error": comp["error"],
                }
            )
    total = len(rows)
    top.sort(key=lambda item: item[2], reverse=True)
    return rows, {
        "proposal_status": "ran",
        "proposal_total": total,
        "proposal_finite": finite,
        "proposal_finite_rate": finite / total if total else 0.0,
        "proposal_improve_count": improve,
        "proposal_improve_rate": improve / total if total else 0.0,
        "proposal_best_gain": best if math.isfinite(best) else math.nan,
        "proposal_worst_gain": worst if math.isfinite(worst) else math.nan,
        "proposal_top_improving": ";".join(f"{name}:{side}:{gain:.8g}" for name, side, gain in top[:12]),
    }


def classify(summary: dict[str, Any]) -> tuple[str, str]:
    if not summary.get("base_all_finite"):
        return "appendix_j_official_rhog_runtime_blocked", "base replay nonfinite"
    if summary.get("diag_nonfinite_count", 0) > 0 or summary.get("diag_positive_count", 0) > 0:
        return "appendix_j_official_rhog_diagonal_geometry_blocked", "diagonal curvature has nonfinite or positive directions"
    if not summary.get("precision_pd"):
        return "appendix_j_official_rhog_precision_blocked", "selected precision matrix is not positive definite"
    if summary.get("proposal_status") == "ran" and summary.get("proposal_best_gain", math.inf) <= CLOUD_GAIN_FRONTIER:
        return "appendix_j_official_rhog_covariance_frontier_nominated", "diagonal, selected precision, and bounded proposal checks pass as preflight"
    return "appendix_j_official_rhog_proposal_frontier_partial", "proposal cloud remains locally improvable"


def write_markdown(result: dict[str, Any]) -> None:
    endpoint_lines = []
    for row in result["endpoint_results"]:
        endpoint_lines.append(
            f"- `{row['endpoint']}`: `{row['classification']}`. {row['classification_reason']} "
            f"lprob `{row.get('base_lprob')}`, diag positives `{row.get('diag_positive_count')}`, "
            f"precision min eigenvalue `{row.get('precision_min_eigenvalue')}`, "
            f"proposal best gain `{row.get('proposal_best_gain')}`."
        )
    PHASE_RESULT.write_text(
        f"""# D437 Appendix J Official-rho_g Covariance-Frontier Preflight Result

Date: 2026-07-05 HKT

Verdict: `{result['overall_verdict']}`

D437 tests the Appendix J centers nominated by D435: both strict pre-crisis
endpoint candidates with `rho_g` set to the official Table J.5 posterior mode
`0.976`. It does not run MCMC, does not claim posterior convergence, and does
not reproduce Tables J.4--J.5 or Figures J.11--J.12.

## Endpoint Results

{chr(10).join(endpoint_lines)}

## Nonclaims

No Appendix J posterior mode, covariance matrix for the full estimated
surface, MCMC convergence, Tables J.4--J.5 replication, Figures J.11--J.12
replication, paper-error claim, final BGS truth claim, or overall
committee-submission completion is certified.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D437 Appendix J Official-rho_g Preflight

Overall verdict: `{result['overall_verdict']}`.

The run asks whether D435's official-`rho_g` Appendix J centers can become a
covariance-frontier target. It is a bounded geometry preflight only.

Next action is report integration if the Appendix J status changed, then
continue the Appendix I--L campaign.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D437 Node: Appendix J Official-rho_g Covariance Frontier

Node type: `bounded_covariance_frontier_preflight`

Verdict: `{result['overall_verdict']}`

Evidence:

- endpoint summary: `{rel(SUMMARY_TSV)}`
- diagonal curvature: `{rel(DIAG_TSV)}`
- selected Hessian: `{rel(HESS_TSV)}`
- proposal cloud: `{rel(PROPOSAL_TSV)}`
- route matrix: `{rel(ROUTE_TSV)}`
- result JSON: `{rel(RESULT_JSON)}`

Boundary: no posterior/MCMC/table/figure replication claim.
""",
        encoding="utf-8",
    )


def write_manifest() -> None:
    paths = [
        PLAN,
        Path(__file__),
        D309_SCRIPT,
        *J_CANDIDATES.values(),
        RESULT_JSON,
        SUMMARY_TSV,
        DIAG_TSV,
        HESS_TSV,
        PROPOSAL_TSV,
        ROUTE_TSV,
        PHASE_RESULT,
        SENIOR_READOUT,
        NODE_CARD,
    ]
    rows = []
    for path in paths:
        rows.append(
            {
                "path": rel(path),
                "exists": path.exists(),
                "sha256": sha256(path) if path.exists() and path.is_file() else "",
                "size": path.stat().st_size if path.exists() and path.is_file() else "",
            }
        )
    write_tsv(MANIFEST_TSV, rows, ["path", "exists", "sha256", "size"])


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    (RUN / "mplconfig").mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python": sys.executable,
        "platform": platform.platform(),
        "official_rho_g_mode": OFFICIAL_RHOG_MODE,
        "endpoint_results": [],
        "errors": [],
    }
    summary_rows: list[dict[str, Any]] = []
    diag_rows: list[dict[str, Any]] = []
    hess_rows: list[dict[str, Any]] = []
    proposal_rows: list[dict[str, Any]] = []
    route_rows: list[dict[str, Any]] = []
    try:
        d309 = load_module(D309_SCRIPT, "d437_d309")
        for endpoint, candidate_path in J_CANDIDATES.items():
            names, raw_vector, candidate_summary = load_candidate(candidate_path)
            vector = official_rhog_vector(names, raw_vector)
            seed = seed_for(d309, endpoint)
            mod, loaded = d309.setup_model(seed)
            prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
            if prior_names != names:
                raise RuntimeError(f"{endpoint}: candidate parameter names do not match model prior names")
            base = evaluate(d309, mod, vector)
            bounds = d309.bounds_for(mod, len(names))
            summary: dict[str, Any] = {
                "endpoint": endpoint,
                "appendix": "J",
                "candidate_json": rel(candidate_path),
                "candidate_sha256": sha256(candidate_path),
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                "ndim": len(names),
                "rho_g": float(vector[names.index("rho_g")]),
                "base_lprior": base["lprior"],
                "base_llike": base["llike"],
                "base_lprob": base["lprob"],
                "base_all_finite": base["all_finite"],
                "base_error": base["error"],
                "candidate_summary": candidate_summary,
            }
            if not base["all_finite"]:
                classification, reason = classify(summary)
                summary.update({"classification": classification, "classification_reason": reason})
            else:
                drows, dsummary = diagonal_curvature(d309, mod, endpoint, names, vector, base, bounds)
                diag_rows.extend(drows)
                summary.update(dsummary)
                if summary["diag_positive_count"] == 0 and summary["diag_nonfinite_count"] == 0:
                    hrows, hsummary, precision, selected_indices = selected_hessian(d309, mod, endpoint, names, vector, base, bounds)
                    hess_rows.extend(hrows)
                    summary.update(hsummary)
                    prows, psummary = proposal_cloud(d309, mod, endpoint, names, vector, base, precision, selected_indices, bounds)
                    proposal_rows.extend(prows)
                    summary.update(psummary)
                else:
                    summary.update(
                        {
                            "selected_hessian_status": "skipped_diagonal_blocked",
                            "precision_pd": False,
                            "proposal_status": "skipped_diagonal_blocked",
                        }
                    )
                classification, reason = classify(summary)
                summary.update({"classification": classification, "classification_reason": reason})
            summary_rows.append(summary)
            route_rows.append(
                {
                    "endpoint": endpoint,
                    "classification": summary["classification"],
                    "reason": summary["classification_reason"],
                    "base_lprob": summary.get("base_lprob"),
                    "diag_positive_count": summary.get("diag_positive_count"),
                    "diag_positive_parameters": summary.get("diag_positive_parameters"),
                    "precision_min_eigenvalue": summary.get("precision_min_eigenvalue"),
                    "proposal_best_gain": summary.get("proposal_best_gain"),
                    "committee_effect": "Appendix J covariance-frontier nominated only if all preflight gates pass; same-object output route remains absent.",
                }
            )
            result["endpoint_results"].append(summary)
        classes = {row["classification"] for row in result["endpoint_results"]}
        if classes == {"appendix_j_official_rhog_covariance_frontier_nominated"}:
            result["overall_verdict"] = "appendix_j_official_rhog_covariance_frontier_nominated"
        elif any("blocked" in cls for cls in classes):
            result["overall_verdict"] = "appendix_j_official_rhog_covariance_frontier_blocked"
        else:
            result["overall_verdict"] = "appendix_j_official_rhog_covariance_frontier_partial"
    except Exception as exc:  # noqa: BLE001
        result["overall_verdict"] = "appendix_j_official_rhog_runtime_blocked"
        result["errors"].append({"type": type(exc).__name__, "message": str(exc), "traceback_tail": traceback.format_exc().splitlines()[-20:]})
    finally:
        result["elapsed_seconds"] = time.time() - started
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_tsv(
            SUMMARY_TSV,
            summary_rows,
            [
                "endpoint",
                "appendix",
                "loaded_rows",
                "ndim",
                "rho_g",
                "base_lprior",
                "base_llike",
                "base_lprob",
                "base_all_finite",
                "diag_finite_count",
                "diag_positive_count",
                "diag_negative_count",
                "diag_nonfinite_count",
                "diag_positive_parameters",
                "diag_most_negative",
                "selected_parameters",
                "selected_hessian_status",
                "precision_min_eigenvalue",
                "precision_max_eigenvalue",
                "precision_condition_abs",
                "precision_pd",
                "proposal_status",
                "proposal_total",
                "proposal_finite",
                "proposal_finite_rate",
                "proposal_improve_count",
                "proposal_improve_rate",
                "proposal_best_gain",
                "proposal_top_improving",
                "classification",
                "classification_reason",
            ],
        )
        write_tsv(
            DIAG_TSV,
            diag_rows,
            [
                "endpoint",
                "parameter_index",
                "parameter",
                "center_value",
                "step",
                "minus_value",
                "plus_value",
                "minus_lprob",
                "center_lprob",
                "plus_lprob",
                "diagonal_curvature",
                "status",
                "finite_pair",
                "minus_status",
                "plus_status",
                "minus_error",
                "plus_error",
            ],
        )
        write_tsv(HESS_TSV, hess_rows, ["endpoint", "row_parameter", "col_parameter", "hessian_value", "status", "step_row", "step_col"])
        write_tsv(
            PROPOSAL_TSV,
            proposal_rows,
            [
                "endpoint",
                "basis_parameter",
                "side",
                "scale",
                "lprior",
                "llike",
                "lprob",
                "gain_vs_base",
                "all_finite",
                "move_status",
                "error",
            ],
        )
        write_tsv(
            ROUTE_TSV,
            route_rows,
            [
                "endpoint",
                "classification",
                "reason",
                "base_lprob",
                "diag_positive_count",
                "diag_positive_parameters",
                "precision_min_eigenvalue",
                "proposal_best_gain",
                "committee_effect",
            ],
        )
        write_markdown(result)
        write_manifest()
    return 0 if not result["errors"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

