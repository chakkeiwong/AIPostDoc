#!/usr/bin/env python3
"""D437 Appendix J official-anchor covariance/proposal preflight.

This bounded diagnostic starts from the D435 official Table J.5 rho_g anchor
for both strict Appendix J endpoints. It tests diagonal curvature and a
deterministic proposal cloud. It is not MCMC, not a full Hessian, and not
Appendix J table/figure replication.
"""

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

PLAN = ROOT / "docs/plans/bgs_d437_appendix_j_official_anchor_covariance_preflight_plan_2026_07_05.md"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D435_ROUTE = BASE / "bgs_d435_appendix_i_l_supervised_same_object_reconstruction_2026_07_05/run/d435_appendix_j_route_matrix.tsv"

J_CANDIDATES = {
    "appendix_j_strict_1983q1_2008q2": BASE
    / "bgs_d351_appendix_j_late_stage_cloud_closure_2026_07_02/local_outputs/appendix_j_strict_1983q1_2008q2_d347_constrained_d349_constrained_source_candidate.json",
    "appendix_j_strict_1983q1_2008q3": BASE
    / "bgs_d351_appendix_j_late_stage_cloud_closure_2026_07_02/local_outputs/appendix_j_strict_1983q1_2008q3_d347_constrained_d349_constrained_source_candidate.json",
}

RESULT_JSON = RUN / "d437_appendix_j_official_anchor_covariance_preflight_result.json"
SUMMARY_TSV = RUN / "d437_appendix_j_endpoint_summary.tsv"
CURVATURE_TSV = RUN / "d437_appendix_j_diagonal_curvature.tsv"
PROPOSAL_TSV = RUN / "d437_appendix_j_proposal_cloud.tsv"
ROUTE_TSV = RUN / "d437_appendix_j_route_matrix.tsv"
MANIFEST_TSV = RUN / "d437_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d437_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d437.md"
NODE_CARD = NODE_DIR / "d437_node_appendix_j_official_anchor_covariance_preflight.md"

RHOG_OFFICIAL_MODE = 0.976
DIAG_STEP_SCALE = 0.25
PROPOSAL_SCALE = 0.35
CURVATURE_TOL = 1e-8
FINITE_RATE_PASS = 0.95
NEGATIVE_RATE_PASS = 0.95
PROPOSAL_FINITE_RATE_PASS = 0.95
PROPOSAL_IMPROVE_RATE_MAX = 0.25
PROPOSAL_BEST_GAIN_MAX = 0.5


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
    if not path.exists():
        return []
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
    comp = d309.evaluate_components(mod, vector)
    return {
        "lprior": comp["lprior"],
        "llike": comp["llike"],
        "lprob": comp["lprob"],
        "all_finite": comp["all_finite"],
        "error": comp["error"],
    }


def effective_bounds(name: str, lower: float, upper: float) -> tuple[float, float]:
    if name.startswith("rho_") or name in {"h", "i_p", "i_w", "alpha", "zeta_p", "zeta_w", "theta"}:
        if not math.isfinite(lower):
            lower = 1e-9
        if not math.isfinite(upper):
            upper = 1.0 - 1e-9
    return lower, upper


def local_step(d309: Any, value: float, lower: float, upper: float) -> float:
    if math.isfinite(lower) and math.isfinite(upper) and upper > lower:
        return max(1e-5, min(0.005 * (upper - lower), 0.25 * max(abs(value), 1.0)))
    return max(1e-4, 0.0025 * max(abs(value), 1.0))


def clipped_value(value: float, sign: int, step: float, lower: float, upper: float) -> tuple[float, str]:
    proposed = value + sign * step
    status = "raw"
    if math.isfinite(lower) and proposed <= lower:
        proposed = lower + 1e-9
        status = "clipped"
    if math.isfinite(upper) and proposed >= upper:
        proposed = upper - 1e-9
        status = "clipped"
    if proposed == value:
        status = "no_movement_after_clipping"
    return float(proposed), status


def save_candidate(seed_name: str, names: list[str], vector: np.ndarray, summary: dict[str, Any]) -> Path:
    path = OUT / f"{seed_name}_d437_official_rhog_candidate.json"
    payload = {
        "seed": seed_name,
        "parameter_names": names,
        "candidate_vector": vector.tolist(),
        "summary": summary,
        "nonclaims": [
            "not_appendix_j_posterior_mode",
            "not_covariance_for_publication",
            "not_mcmc",
            "not_tables_j4_j5",
            "not_figures_j11_j12",
        ],
    }
    path.write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    return path


def audit_endpoint(d309: Any, seed_name: str, candidate_path: Path, d435_rows: dict[str, dict[str, str]]) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]:
    curvature_rows: list[dict[str, Any]] = []
    proposal_rows: list[dict[str, Any]] = []
    summary: dict[str, Any] = {
        "seed": seed_name,
        "appendix": "J",
        "setup_status": "not_run",
        "classification": "not_run",
        "source_candidate": rel(candidate_path),
        "source_candidate_sha256": sha256(candidate_path),
        "error": "",
    }
    try:
        names, vector, source_summary = load_candidate(candidate_path)
        seed = seed_for(d309, seed_name)
        mod, loaded = d309.setup_model(seed)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if prior_names != names:
            summary.update({"setup_status": "OK", "classification": "runtime_blocked_parameter_mismatch", "error": "candidate names differ from pydsge prior names"})
            return summary, curvature_rows, proposal_rows

        rhog_idx = names.index("rho_g")
        d431_vector = vector.copy()
        vector = vector.copy()
        vector[rhog_idx] = RHOG_OFFICIAL_MODE
        base = evaluate(d309, mod, vector)
        d431_base = evaluate(d309, mod, d431_vector)
        summary.update(
            {
                "setup_status": "OK",
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                "ndim": len(names),
                "rho_g": float(vector[rhog_idx]),
                "d431_rho_g": float(d431_vector[rhog_idx]),
                "base_lprior": base["lprior"],
                "base_llike": base["llike"],
                "base_lprob": base["lprob"],
                "base_all_finite": base["all_finite"],
                "gain_vs_d431": float(base["lprob"] - d431_base["lprob"]) if base["all_finite"] and d431_base["all_finite"] else math.nan,
                "d435_classification": d435_rows.get(seed_name, {}).get("classification", ""),
                "d435_best_profile_gain": d435_rows.get(seed_name, {}).get("best_profile_gain", ""),
                "d435_cloud_best_gain": d435_rows.get(seed_name, {}).get("cloud_best_gain", ""),
            }
        )
        if not base["all_finite"]:
            summary["classification"] = "runtime_blocked_nonfinite_official_anchor"
            summary["error"] = base["error"]
            return summary, curvature_rows, proposal_rows

        bounds = d309.bounds_for(mod, len(names))
        finite = negative = positive = near_flat = nonfinite = 0
        top_positive: list[tuple[str, float]] = []
        proposal_steps: dict[str, float] = {}
        candidate_path_out = save_candidate(
            seed_name,
            names,
            vector,
            {
                "source": "D437 official rho_g anchor",
                "base_lprob": base["lprob"],
                "gain_vs_d431": summary["gain_vs_d431"],
                "d435_route": d435_rows.get(seed_name, {}),
                "source_summary": source_summary,
            },
        )
        summary["candidate_json"] = rel(candidate_path_out)
        summary["candidate_json_sha256"] = sha256(candidate_path_out)

        for idx, name in enumerate(names):
            lower, upper = effective_bounds(name, *bounds[idx])
            step = local_step(d309, float(vector[idx]), lower, upper) * DIAG_STEP_SCALE
            minus_value, minus_status = clipped_value(float(vector[idx]), -1, step, lower, upper)
            plus_value, plus_status = clipped_value(float(vector[idx]), 1, step, lower, upper)
            minus_vec = vector.copy()
            plus_vec = vector.copy()
            minus_vec[idx] = minus_value
            plus_vec[idx] = plus_value
            minus = evaluate(d309, mod, minus_vec)
            plus = evaluate(d309, mod, plus_vec)
            minus_step = float(vector[idx] - minus_value)
            plus_step = float(plus_value - vector[idx])
            symmetric = bool(minus_step > 0 and plus_step > 0 and abs(minus_step - plus_step) <= max(1e-10, 0.05 * max(minus_step, plus_step)))
            pair_finite = bool(minus["all_finite"] and plus["all_finite"] and symmetric)
            if pair_finite:
                denom = 0.5 * (minus_step + plus_step)
                curvature = float((plus["lprob"] - 2.0 * base["lprob"] + minus["lprob"]) / (denom * denom))
            else:
                curvature = math.nan
            if pair_finite and math.isfinite(curvature):
                finite += 1
                if curvature < -CURVATURE_TOL:
                    status = "negative"
                    negative += 1
                    proposal_steps[name] = PROPOSAL_SCALE / math.sqrt(max(-curvature, 1e-8))
                elif curvature > CURVATURE_TOL:
                    status = "positive"
                    positive += 1
                    top_positive.append((name, curvature))
                    proposal_steps[name] = step
                else:
                    status = "near_flat"
                    near_flat += 1
                    proposal_steps[name] = step
            else:
                status = "nonfinite"
                nonfinite += 1
                proposal_steps[name] = step
            curvature_rows.append(
                {
                    "seed": seed_name,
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
                    "curvature_status": status,
                    "pair_finite": pair_finite,
                    "symmetric": symmetric,
                    "minus_status": minus_status,
                    "plus_status": plus_status,
                    "minus_error": minus["error"],
                    "plus_error": plus["error"],
                }
            )

        p_finite = p_improve = 0
        p_best = -math.inf
        p_worst = math.inf
        p_top: list[tuple[str, str, float]] = []
        for idx, name in enumerate(names):
            lower, upper = effective_bounds(name, *bounds[idx])
            step = min(proposal_steps.get(name, 1e-3), local_step(d309, float(vector[idx]), lower, upper) * 0.5)
            for direction, sign in [("minus", -1), ("plus", 1)]:
                trial_value, move_status = clipped_value(float(vector[idx]), sign, step, lower, upper)
                trial = vector.copy()
                trial[idx] = trial_value
                comp = evaluate(d309, mod, trial)
                gain = float(comp["lprob"] - base["lprob"]) if comp["all_finite"] else math.nan
                if comp["all_finite"]:
                    p_finite += 1
                    p_best = max(p_best, gain)
                    p_worst = min(p_worst, gain)
                    if gain > 1e-4:
                        p_improve += 1
                        p_top.append((name, direction, gain))
                proposal_rows.append(
                    {
                        "seed": seed_name,
                        "parameter_index": idx,
                        "parameter": name,
                        "direction": direction,
                        "center_value": float(vector[idx]),
                        "proposal_step": step,
                        "trial_value": trial_value,
                        "move_status": move_status,
                        "lprior": comp["lprior"],
                        "llike": comp["llike"],
                        "lprob": comp["lprob"],
                        "gain_vs_center": gain,
                        "all_finite": comp["all_finite"],
                        "error": comp["error"],
                    }
                )

        total = 2 * len(names)
        finite_rate = finite / len(names) if names else 0.0
        negative_rate = negative / finite if finite else 0.0
        proposal_finite_rate = p_finite / total if total else 0.0
        proposal_improve_rate = p_improve / p_finite if p_finite else 1.0
        top_positive.sort(key=lambda x: x[1], reverse=True)
        p_top.sort(key=lambda x: x[2], reverse=True)
        summary.update(
            {
                "finite_curvature_count": finite,
                "negative_curvature_count": negative,
                "positive_curvature_count": positive,
                "near_flat_curvature_count": near_flat,
                "nonfinite_curvature_count": nonfinite,
                "finite_curvature_rate": finite_rate,
                "negative_curvature_rate": negative_rate,
                "top_positive_curvatures": ";".join(f"{name}:{val:.8g}" for name, val in top_positive[:10]),
                "proposal_total": total,
                "proposal_finite_count": p_finite,
                "proposal_finite_rate": proposal_finite_rate,
                "proposal_improve_count": p_improve,
                "proposal_improve_rate": proposal_improve_rate,
                "proposal_best_gain": p_best if math.isfinite(p_best) else math.nan,
                "proposal_worst_gain": p_worst if math.isfinite(p_worst) else math.nan,
                "proposal_top_improvers": ";".join(f"{name}:{direction}:{gain:.8g}" for name, direction, gain in p_top[:12]),
            }
        )
        if finite_rate >= FINITE_RATE_PASS and negative_rate >= NEGATIVE_RATE_PASS and proposal_finite_rate >= PROPOSAL_FINITE_RATE_PASS and proposal_improve_rate <= PROPOSAL_IMPROVE_RATE_MAX and p_best <= PROPOSAL_BEST_GAIN_MAX:
            summary["classification"] = "appendix_j_official_anchor_covariance_frontier_nominated"
        elif proposal_finite_rate >= PROPOSAL_FINITE_RATE_PASS and p_best <= PROPOSAL_BEST_GAIN_MAX:
            summary["classification"] = "appendix_j_official_anchor_regularized_diagnostic_only"
        else:
            summary["classification"] = "appendix_j_official_anchor_pre_sampler_blocked"
    except Exception as exc:  # noqa: BLE001
        summary["setup_status"] = "ERROR"
        summary["classification"] = "appendix_j_official_anchor_runtime_blocked"
        summary["error"] = f"{type(exc).__name__}: {exc}"
        summary["traceback_tail"] = traceback.format_exc().splitlines()[-80:]
    return summary, curvature_rows, proposal_rows


def route_rows(summaries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for row in summaries:
        classification = row.get("classification", "unknown")
        if classification == "appendix_j_official_anchor_covariance_frontier_nominated":
            effect = "bounded covariance/proposal mechanics pass; future sampler/output work may be planned but same-object objects remain missing"
        elif classification == "appendix_j_official_anchor_regularized_diagnostic_only":
            effect = "official anchor is useful but covariance-frontier claim remains too weak; report as diagnostic-only"
        else:
            effect = "Appendix J remains pre-sampler blocked"
        rows.append(
            {
                "seed": row.get("seed"),
                "classification": classification,
                "evidence": (
                    f"lprob={row.get('base_lprob')} gain_vs_d431={row.get('gain_vs_d431')} "
                    f"curv={row.get('negative_curvature_count')}/{row.get('finite_curvature_count')} negative "
                    f"positive={row.get('positive_curvature_count')} top_positive={row.get('top_positive_curvatures', '')} "
                    f"proposal_finite={row.get('proposal_finite_rate')} proposal_improve={row.get('proposal_improve_rate')} "
                    f"proposal_best={row.get('proposal_best_gain')} top={row.get('proposal_top_improvers', '')} "
                    f"error={row.get('error', '')}"
                ),
                "committee_effect": effect,
                "nonclaim": "not posterior mode, not publication covariance, not MCMC, not Tables J.4-J.5, not Figures J.11-J.12",
            }
        )
    return rows


def write_markdown(verdict: str, summaries: list[dict[str, Any]], routes: list[dict[str, Any]]) -> None:
    summary_lines = "\n".join(
        f"- `{row['seed']}`: `{row.get('classification')}`, lprob `{row.get('base_lprob')}`, "
        f"gain versus D431 `{row.get('gain_vs_d431')}`, negative curvature "
        f"`{row.get('negative_curvature_count')}/{row.get('finite_curvature_count')}`, "
        f"proposal best gain `{row.get('proposal_best_gain')}`."
        for row in summaries
    )
    route_lines = "\n".join(
        f"| {row['seed']} | {row['classification']} | {row['evidence']} | {row['committee_effect']} | {row['nonclaim']} |"
        for row in routes
    )
    PHASE_RESULT.write_text(
        f"""# D437 Phase Result: Appendix J Official-Anchor Covariance Preflight

Date: 2026-07-05 HKT

Verdict: `{verdict}`

D437 starts from the official Appendix J Table J.5 \\(\\rho_g=0.976\\) anchor
found in D435 and runs bounded diagonal-curvature and deterministic
proposal-cloud diagnostics for both strict pre-crisis endpoint hypotheses.
It does not compute a full Hessian, does not run MCMC, and does not reproduce
Tables J.4--J.5 or Figures J.11--J.12.

## Endpoint Results

{summary_lines}

## Route Matrix

| seed | classification | evidence | committee effect | nonclaim |
| --- | --- | --- | --- | --- |
{route_lines}

## Interpretation

The official high-\\(\\rho_g\\) region is a legitimate Appendix J source anchor,
but covariance/proposal mechanics still cannot be read as published Appendix J
replication. Same-object replication would still require the same endpoint,
posterior/draw object, and table/figure extraction route.

## Nonclaims

No Appendix J posterior mode, publication covariance, MCMC convergence,
Tables J.4--J.5 replication, Figures J.11--J.12 replication, paper-error
claim, final BGS truth claim, or overall committee-submission completion is
certified.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D437 Appendix J Official-Anchor Covariance Preflight

D437 verdict: `{verdict}`.

{summary_lines}

The report should use this only as bounded mechanics evidence. It may narrow
the Appendix J blocker, but it cannot create the missing posterior/output
route.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D437 Node: Appendix J Official-Anchor Covariance Preflight

- Node type: bounded covariance/proposal preflight.
- Verdict: `{verdict}`.
- Center: official Appendix J Table J.5 `rho_g=0.976`.
- Nonclaim: no posterior, covariance-for-publication, MCMC, table, or figure
  replication.
""",
        encoding="utf-8",
    )


def write_manifest(start_time: float, paths: list[Path]) -> None:
    rows = []
    for path in paths:
        rows.append(
            {
                "path": rel(path),
                "exists": path.exists(),
                "sha256": sha256(path) if path.exists() and path.is_file() else "",
                "size_bytes": path.stat().st_size if path.exists() else "",
            }
        )
    rows.extend(
        [
            {"path": "git_commit", "exists": "N/A", "sha256": git_commit(), "size_bytes": ""},
            {"path": "python", "exists": "N/A", "sha256": sys.executable, "size_bytes": ""},
            {"path": "platform", "exists": "N/A", "sha256": platform.platform(), "size_bytes": ""},
            {"path": "wall_time_seconds", "exists": "N/A", "sha256": f"{time.time() - start_time:.3f}", "size_bytes": ""},
        ]
    )
    write_tsv(MANIFEST_TSV, rows, ["path", "exists", "sha256", "size_bytes"])


def main() -> int:
    start = time.time()
    for path in [RUN, NODE_DIR, OUT, RUN / "mplconfig"]:
        path.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))

    d309 = load_module(D309_SCRIPT, "d437_d309")
    d435_rows = {row["endpoint"]: row for row in read_tsv(D435_ROUTE)}
    summaries: list[dict[str, Any]] = []
    curvature_rows: list[dict[str, Any]] = []
    proposal_rows: list[dict[str, Any]] = []
    for seed_name, candidate_path in J_CANDIDATES.items():
        summary, curv, proposal = audit_endpoint(d309, seed_name, candidate_path, d435_rows)
        summaries.append(summary)
        curvature_rows.extend(curv)
        proposal_rows.extend(proposal)
    routes = route_rows(summaries)
    classes = {row.get("classification") for row in summaries}
    if classes == {"appendix_j_official_anchor_covariance_frontier_nominated"}:
        verdict = "D437_APPENDIX_J_OFFICIAL_ANCHOR_COVARIANCE_FRONTIER_NOMINATED"
    elif any(cls == "appendix_j_official_anchor_runtime_blocked" for cls in classes):
        verdict = "D437_APPENDIX_J_OFFICIAL_ANCHOR_RUNTIME_BLOCKED"
    elif any(cls == "appendix_j_official_anchor_pre_sampler_blocked" for cls in classes):
        verdict = "D437_APPENDIX_J_OFFICIAL_ANCHOR_PRE_SAMPLER_BLOCKED"
    else:
        verdict = "D437_APPENDIX_J_OFFICIAL_ANCHOR_DIAGNOSTIC_ONLY"

    write_tsv(
        SUMMARY_TSV,
        summaries,
        [
            "seed",
            "appendix",
            "setup_status",
            "classification",
            "loaded_rows",
            "ndim",
            "rho_g",
            "d431_rho_g",
            "base_lprior",
            "base_llike",
            "base_lprob",
            "base_all_finite",
            "gain_vs_d431",
            "finite_curvature_count",
            "negative_curvature_count",
            "positive_curvature_count",
            "near_flat_curvature_count",
            "nonfinite_curvature_count",
            "finite_curvature_rate",
            "negative_curvature_rate",
            "top_positive_curvatures",
            "proposal_total",
            "proposal_finite_count",
            "proposal_finite_rate",
            "proposal_improve_count",
            "proposal_improve_rate",
            "proposal_best_gain",
            "proposal_worst_gain",
            "proposal_top_improvers",
            "candidate_json",
            "candidate_json_sha256",
            "source_candidate",
            "source_candidate_sha256",
            "d435_classification",
            "d435_best_profile_gain",
            "d435_cloud_best_gain",
            "error",
        ],
    )
    write_tsv(
        CURVATURE_TSV,
        curvature_rows,
        [
            "seed",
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
            "curvature_status",
            "pair_finite",
            "symmetric",
            "minus_status",
            "plus_status",
            "minus_error",
            "plus_error",
        ],
    )
    write_tsv(
        PROPOSAL_TSV,
        proposal_rows,
        [
            "seed",
            "parameter_index",
            "parameter",
            "direction",
            "center_value",
            "proposal_step",
            "trial_value",
            "move_status",
            "lprior",
            "llike",
            "lprob",
            "gain_vs_center",
            "all_finite",
            "error",
        ],
    )
    write_tsv(ROUTE_TSV, routes, ["seed", "classification", "evidence", "committee_effect", "nonclaim"])
    RESULT_JSON.write_text(
        json.dumps(
            {
                "verdict": verdict,
                "summaries": summaries,
                "routes": routes,
                "curvature_tsv": rel(CURVATURE_TSV),
                "proposal_tsv": rel(PROPOSAL_TSV),
                "nonclaims": [
                    "not_appendix_j_posterior_mode",
                    "not_publication_covariance",
                    "not_mcmc",
                    "not_tables_j4_j5",
                    "not_figures_j11_j12",
                ],
            },
            indent=2,
            sort_keys=True,
            default=json_default,
        ),
        encoding="utf-8",
    )
    write_markdown(verdict, summaries, routes)
    write_manifest(
        start,
        [
            PLAN,
            Path(__file__),
            RESULT_JSON,
            SUMMARY_TSV,
            CURVATURE_TSV,
            PROPOSAL_TSV,
            ROUTE_TSV,
            PHASE_RESULT,
            SENIOR_READOUT,
            NODE_CARD,
            D435_ROUTE,
            *J_CANDIDATES.values(),
        ],
    )
    print(verdict)
    for row in summaries:
        print(row.get("seed"), row.get("classification"), row.get("base_lprob"), row.get("proposal_best_gain"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
