#!/usr/bin/env python3
"""D431 Appendix J bounded mode-readiness closure.

This diagnostic evaluates the D351 Appendix J endpoint candidates using the
accepted D309 pydsge setup/evaluation machinery. It is not MCMC, not a full
Hessian, and not Appendix J table/figure replication.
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
NODE_DIR = PKG / "node_cards"

PLAN = ROOT / "docs/plans/bgs_d431_appendix_j_mode_readiness_closure_plan_2026_07_05.md"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D351_SUMMARY = BASE / "bgs_d351_appendix_j_late_stage_cloud_closure_2026_07_02/run/d351_appendix_j_late_stage_summary.tsv"

J_CANDIDATES = {
    "appendix_j_strict_1983q1_2008q2": BASE
    / "bgs_d351_appendix_j_late_stage_cloud_closure_2026_07_02/local_outputs/appendix_j_strict_1983q1_2008q2_d347_constrained_d349_constrained_source_candidate.json",
    "appendix_j_strict_1983q1_2008q3": BASE
    / "bgs_d351_appendix_j_late_stage_cloud_closure_2026_07_02/local_outputs/appendix_j_strict_1983q1_2008q3_d347_constrained_d349_constrained_source_candidate.json",
}

RESULT_JSON = RUN / "d431_appendix_j_mode_readiness_result.json"
SUMMARY_TSV = RUN / "d431_appendix_j_endpoint_summary.tsv"
CURVATURE_TSV = RUN / "d431_appendix_j_diagonal_curvature.tsv"
ROUTE_TSV = RUN / "d431_appendix_j_route_matrix.tsv"
MANIFEST_TSV = RUN / "d431_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d431_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d431.md"
NODE_CARD = NODE_DIR / "d431_node_appendix_j_mode_readiness.md"

STEP_SCALE = 0.25
NEAR_FLAT_ABS_TOL = 1e-6
FINITE_RATE_PASS = 0.95
NEGATIVE_RATE_PASS = 0.80
MAX_POSITIVE_CURVATURE_FOR_FRONTIER = 10.0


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


def load_candidate(path: Path) -> tuple[list[str], np.ndarray, dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    return (
        [str(name) for name in payload["parameter_names"]],
        np.asarray(payload["candidate_vector"], dtype=float),
        dict(payload.get("summary", {})),
    )


def seed_for(d309: Any, seed_name: str) -> dict[str, Any]:
    for seed in d309.SEEDS:
        if seed["seed"] == seed_name:
            return seed
    raise KeyError(seed_name)


def evaluate(d309: Any, mod: Any, vector: np.ndarray) -> dict[str, Any]:
    comp = d309.evaluate_components(mod, vector)
    return {
        "lprior": comp["lprior"],
        "llike": comp["llike"],
        "lprob": comp["lprob"],
        "all_finite": comp["all_finite"],
        "error": comp["error"],
    }


def curvature_status(curvature: float, finite_ok: bool, move_status: str) -> str:
    if "no_movement" in move_status:
        return "boundary_no_movement"
    if not finite_ok or not math.isfinite(curvature):
        return "nonfinite"
    if curvature < -NEAR_FLAT_ABS_TOL:
        return "negative"
    if curvature > NEAR_FLAT_ABS_TOL:
        return "positive"
    return "near_flat"


def endpoint_context() -> dict[str, dict[str, str]]:
    if not D351_SUMMARY.exists():
        return {}
    return {row["seed"]: row for row in read_tsv(D351_SUMMARY)}


def audit_endpoint(d309: Any, seed_name: str, candidate_path: Path, d351_rows: dict[str, dict[str, str]]) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    rows: list[dict[str, Any]] = []
    summary: dict[str, Any] = {
        "seed": seed_name,
        "appendix": "J",
        "candidate_json": rel(candidate_path),
        "setup_status": "not_run",
        "classification": "not_run",
        "error": "",
        "traceback_tail": [],
    }
    try:
        names, vector, candidate_summary = load_candidate(candidate_path)
        seed = seed_for(d309, seed_name)
        mod, loaded = d309.setup_model(seed)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if prior_names != names:
            summary.update(
                {
                    "setup_status": "OK",
                    "classification": "runtime_blocked_parameter_name_mismatch",
                    "expected_name_count": len(prior_names),
                    "candidate_name_count": len(names),
                }
            )
            return summary, rows
        if not np.isfinite(vector).all():
            summary.update({"setup_status": "OK", "classification": "runtime_blocked_nonfinite_candidate"})
            return summary, rows

        base = evaluate(d309, mod, vector)
        d351 = d351_rows.get(seed_name, {})
        recorded = float(candidate_summary.get("final_lprob", candidate_summary.get("candidate_lprob", math.nan)))
        residual = float(base["lprob"] - recorded) if base["all_finite"] and math.isfinite(recorded) else math.nan
        summary.update(
            {
                "setup_status": "OK",
                "candidate_json_sha256": sha256(candidate_path),
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                "ndim": len(prior_names),
                "base_lprior": base["lprior"],
                "base_llike": base["llike"],
                "base_lprob": base["lprob"],
                "base_all_finite": base["all_finite"],
                "base_error": base["error"],
                "recorded_candidate_lprob": recorded,
                "candidate_lprob_residual": residual,
                "candidate_lprob_residual_abs": abs(residual) if math.isfinite(residual) else math.nan,
                "d351_final_best_cloud_gain": d351.get("final_best_cloud_gain", ""),
                "d351_final_improving_cloud_rate": d351.get("final_improving_cloud_rate", ""),
                "d351_top_improving_cloud_parameters": d351.get("final_top_improving_cloud_parameters", ""),
            }
        )
        if not base["all_finite"]:
            summary["classification"] = "runtime_blocked_nonfinite_base"
            return summary, rows

        bounds = d309.bounds_for(mod, len(prior_names))
        counts = {"finite": 0, "negative": 0, "positive": 0, "near_flat": 0, "nonfinite": 0, "boundary_no_movement": 0}
        positive: list[tuple[str, float]] = []
        negative: list[tuple[str, float]] = []
        near_flat: list[tuple[str, float]] = []
        all_curvatures: list[float] = []
        for idx, name in enumerate(prior_names):
            lower, upper = bounds[idx]
            step = d309.local_step(float(vector[idx]), lower, upper) * STEP_SCALE
            minus_vec, minus_value, minus_status = d309.clipped_perturb(vector, idx, -1, step, lower, upper)
            plus_vec, plus_value, plus_status = d309.clipped_perturb(vector, idx, 1, step, lower, upper)
            minus = evaluate(d309, mod, minus_vec)
            plus = evaluate(d309, mod, plus_vec)
            minus_step = float(vector[idx] - minus_value)
            plus_step = float(plus_value - vector[idx])
            symmetric = bool(minus_step > 0 and plus_step > 0 and abs(minus_step - plus_step) <= max(1e-10, 0.02 * max(minus_step, plus_step)))
            finite_pair = bool(minus["all_finite"] and plus["all_finite"])
            if finite_pair and symmetric:
                denom = 0.5 * (minus_step + plus_step)
                curvature = float((plus["lprob"] - 2.0 * base["lprob"] + minus["lprob"]) / (denom * denom))
            else:
                curvature = math.nan
            move_status = f"minus:{minus_status};plus:{plus_status};symmetric:{symmetric}"
            status = curvature_status(curvature, finite_pair and symmetric, move_status)
            counts[status] = counts.get(status, 0) + 1
            if math.isfinite(curvature) and finite_pair and symmetric:
                counts["finite"] += 1
                all_curvatures.append(curvature)
                if status == "positive":
                    positive.append((name, curvature))
                elif status == "negative":
                    negative.append((name, curvature))
                elif status == "near_flat":
                    near_flat.append((name, curvature))
            rows.append(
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
                    "finite_pair": finite_pair,
                    "symmetric_step_ok": symmetric,
                    "move_status": move_status,
                    "minus_error": minus["error"],
                    "plus_error": plus["error"],
                }
            )

        ndim = len(prior_names)
        finite_rate = counts["finite"] / ndim if ndim else 0.0
        negative_rate = counts["negative"] / ndim if ndim else 0.0
        positive.sort(key=lambda item: item[1], reverse=True)
        negative.sort(key=lambda item: item[1])
        near_flat.sort(key=lambda item: abs(item[1]))
        worst_positive = positive[0][1] if positive else 0.0
        if finite_rate >= FINITE_RATE_PASS and negative_rate >= NEGATIVE_RATE_PASS and worst_positive <= MAX_POSITIVE_CURVATURE_FOR_FRONTIER:
            classification = "covariance_frontier_nominated"
        elif finite_rate >= FINITE_RATE_PASS and negative_rate >= NEGATIVE_RATE_PASS:
            classification = "curvature_partial_not_sampler_ready_positive_directions"
        elif finite_rate > 0.0:
            classification = "nonmode_geometry_true_blocker_candidate"
        else:
            classification = "runtime_blocked_no_finite_curvature"
        summary.update(
            {
                "finite_curvature_count": counts["finite"],
                "negative_curvature_count": counts["negative"],
                "positive_curvature_count": counts["positive"],
                "near_flat_curvature_count": counts["near_flat"],
                "nonfinite_count": counts["nonfinite"],
                "boundary_no_movement_count": counts["boundary_no_movement"],
                "finite_curvature_rate": finite_rate,
                "negative_curvature_rate": negative_rate,
                "positive_curvature_rate": counts["positive"] / ndim if ndim else 0.0,
                "curvature_min": min(all_curvatures) if all_curvatures else math.nan,
                "curvature_max": max(all_curvatures) if all_curvatures else math.nan,
                "curvature_median": float(np.median(np.asarray(all_curvatures))) if all_curvatures else math.nan,
                "worst_positive_parameters": ";".join(f"{name}:{value:.8g}" for name, value in positive[:12]),
                "most_negative_parameters": ";".join(f"{name}:{value:.8g}" for name, value in negative[:12]),
                "flattest_parameters": ";".join(f"{name}:{value:.8g}" for name, value in near_flat[:12]),
                "worst_positive_curvature": worst_positive,
                "classification": classification,
            }
        )
    except Exception as exc:  # noqa: BLE001
        summary["setup_status"] = "ERROR"
        summary["classification"] = "runtime_blocked_exception"
        summary["error"] = f"{type(exc).__name__}: {exc}"
        summary["traceback_tail"] = traceback.format_exc().splitlines()[-80:]
    return summary, rows


def route_rows(summaries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows = []
    for row in summaries:
        classification = row.get("classification", "unknown")
        if classification == "covariance_frontier_nominated":
            effect = "may nominate a future bounded covariance/posterior-route plan"
        elif "positive_directions" in classification:
            effect = "finite and mostly mode-like but positive curvature blocks sampler promotion"
        elif "true_blocker" in classification:
            effect = "preserve Appendix J as constructible but not sampler-ready"
        else:
            effect = "runtime/setup blocker must be resolved before Appendix J promotion"
        rows.append(
            {
                "seed": row["seed"],
                "classification": classification,
                "evidence": (
                    f"finite={row.get('finite_curvature_count')}/{row.get('ndim')} "
                    f"negative={row.get('negative_curvature_count')} positive={row.get('positive_curvature_count')} "
                    f"worst_positive={row.get('worst_positive_curvature')} "
                    f"d351_best_gain={row.get('d351_final_best_cloud_gain')} "
                    f"residual={row.get('candidate_lprob_residual_abs')}"
                ),
                "committee_effect": effect,
                "nonclaim": "not posterior mode, covariance, sampler, Table J.4--J.5, or Figures J.11--J.12",
                "next_action": "future bounded covariance plan only if both endpoint and output contract are accepted",
            }
        )
    return rows


def write_markdown(verdict: str, summaries: list[dict[str, Any]], routes: list[dict[str, Any]]) -> None:
    summary_lines = "\n".join(
        f"- `{row['seed']}`: `{row.get('classification')}`, finite curvature `{row.get('finite_curvature_count')}/{row.get('ndim')}`, negative `{row.get('negative_curvature_count')}`, positive `{row.get('positive_curvature_count')}`, worst positive `{row.get('worst_positive_curvature')}`."
        for row in summaries
    )
    route_lines = "\n".join(
        f"| {row['seed']} | {row['classification']} | {row['evidence']} | {row['committee_effect']} |"
        for row in routes
    )
    PHASE_RESULT.write_text(
        f"""# D431 Phase Result: Appendix J Mode-Readiness Closure

Date: 2026-07-05 HKT

Verdict: `{verdict}`

D431 evaluates the two D351 Appendix J endpoints with a bounded diagonal
curvature/mode-readiness diagnostic. It does not run MCMC, does not compute a
full Hessian, and does not reproduce Tables J.4--J.5 or Figures J.11--J.12.

## Endpoint Results

{summary_lines}

## Route Matrix

| seed | classification | evidence | committee effect |
| --- | --- | --- | --- |
{route_lines}

## Interpretation

Appendix J remains a constructible but pre-posterior lane unless a future
bounded covariance/posterior plan is separately justified with a same-endpoint
output contract. A finite diagonal-curvature diagnostic is not same-object
Appendix J replication.

## Nonclaims

No posterior mode, covariance matrix, sampler convergence, Table J.4--J.5,
Figures J.11--J.12, paper-error claim, final BGS truth claim, or overall
committee-submission completion is certified.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D431 Appendix J

Verdict: `{verdict}`.

D431 tested whether the two D351 strict pre-crisis Appendix J endpoints are
locally mode-like enough to justify a future covariance/posterior route. This
is a pre-sampler diagnostic only. The endpoint ambiguity remains explicit.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D431 Node: Appendix J Mode-Readiness

Status: `{verdict}`

Inputs: D351 endpoint candidates for 1983Q1--2008Q2 and 1983Q1--2008Q3.

Boundary: no posterior, no MCMC, no Table J.4--J.5, no Figure J.11--J.12, and
no endpoint collapse.
""",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in [RUN, NODE_DIR, RUN / "mplconfig", RUN / "numba_cache"]:
        path.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    result: dict[str, Any] = {
        "phase": "D431",
        "objective": "Appendix J D351 candidate curvature/mode-readiness closure",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "nonclaims": [
            "no_mcmc",
            "no_full_hessian",
            "no_covariance_matrix",
            "no_posterior_mode",
            "no_appendix_j_table_figure_replication",
            "no_endpoint_collapse",
        ],
    }
    required = [PLAN, D309_SCRIPT, D351_SUMMARY, *J_CANDIDATES.values()]
    missing = [path for path in required if not path.exists()]
    if missing:
        result.update({"verdict": "D431_APPENDIX_J_MODE_READINESS_BLOCKED", "missing": [rel(path) for path in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1

    d309 = load_module(D309_SCRIPT, "d431_d309")
    d351_rows = endpoint_context()
    summaries: list[dict[str, Any]] = []
    curvature_rows: list[dict[str, Any]] = []
    for seed_name, path in J_CANDIDATES.items():
        summary, rows = audit_endpoint(d309, seed_name, path, d351_rows)
        summaries.append(summary)
        curvature_rows.extend(rows)
    routes = route_rows(summaries)
    if all(row.get("classification") == "covariance_frontier_nominated" for row in summaries):
        verdict = "D431_APPENDIX_J_COVARIANCE_FRONTIER_NOMINATED"
    elif any("runtime_blocked" in str(row.get("classification")) for row in summaries):
        verdict = "D431_APPENDIX_J_RUNTIME_BLOCKED_PARTIAL"
    elif all("true_blocker" in str(row.get("classification")) for row in summaries):
        verdict = "D431_APPENDIX_J_NONMODE_GEOMETRY_BLOCKER"
    else:
        verdict = "D431_APPENDIX_J_CURVATURE_PARTIAL_NOT_SAMPLER_READY"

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
            "base_lprior",
            "base_llike",
            "base_lprob",
            "base_all_finite",
            "recorded_candidate_lprob",
            "candidate_lprob_residual_abs",
            "finite_curvature_count",
            "negative_curvature_count",
            "positive_curvature_count",
            "near_flat_curvature_count",
            "nonfinite_count",
            "finite_curvature_rate",
            "negative_curvature_rate",
            "positive_curvature_rate",
            "curvature_min",
            "curvature_max",
            "curvature_median",
            "worst_positive_curvature",
            "worst_positive_parameters",
            "most_negative_parameters",
            "flattest_parameters",
            "d351_final_best_cloud_gain",
            "d351_final_improving_cloud_rate",
            "d351_top_improving_cloud_parameters",
            "candidate_json",
            "candidate_json_sha256",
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
            "finite_pair",
            "symmetric_step_ok",
            "move_status",
            "minus_error",
            "plus_error",
        ],
    )
    write_tsv(ROUTE_TSV, routes, ["seed", "classification", "evidence", "committee_effect", "nonclaim", "next_action"])
    write_markdown(verdict, summaries, routes)
    result.update(
        {
            "verdict": verdict,
            "summaries": summaries,
            "routes": routes,
            "elapsed_seconds": time.time() - started,
            "artifacts": {
                "summary": rel(SUMMARY_TSV),
                "curvature": rel(CURVATURE_TSV),
                "route": rel(ROUTE_TSV),
                "phase_result": rel(PHASE_RESULT),
            },
        }
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    manifest_rows = []
    for path in [RESULT_JSON, SUMMARY_TSV, CURVATURE_TSV, ROUTE_TSV, PHASE_RESULT, SENIOR_READOUT, NODE_CARD]:
        manifest_rows.append({"artifact": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else ""})
    write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "exists", "sha256"])
    print(json.dumps({"verdict": verdict, "summary": rel(SUMMARY_TSV), "route": rel(ROUTE_TSV)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
