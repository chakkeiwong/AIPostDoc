#!/usr/bin/env python3
"""D311 bounded curvature feasibility for Appendix I/J/K candidates.

This diagnostic starts from the D310 bounded candidate vectors and checks
one-dimensional finite-difference curvature. It does not certify a posterior
mode, Hessian, covariance, sampler, table, or figure replication.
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

PLAN = ROOT / "docs/plans/bgs_d311_appendix_i_j_k_bounded_curvature_feasibility_plan_2026_07_02.md"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D310_RESULT = BASE / "bgs_d310_appendix_i_j_k_bounded_mode_candidate_artifacts_2026_07_02/run/d310_appendix_i_j_k_bounded_mode_candidates_result.json"

RESULT_JSON = RUN / "d311_appendix_i_j_k_bounded_curvature_feasibility_result.json"
SUMMARY_TSV = RUN / "d311_curvature_seed_summary.tsv"
CURVATURE_TSV = RUN / "d311_diagonal_curvature_table.tsv"
ROUTE_TSV = RUN / "d311_appendix_i_j_k_curvature_route_matrix.tsv"
MANIFEST_TSV = RUN / "d311_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d311_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d311.md"
NODE_CARD = NODE_DIR / "d311_node_001_curvature_feasibility.md"

STEP_SCALE = 0.25
NEAR_FLAT_ABS_TOL = 1e-6
FINITE_RATE_PASS = 0.95
NEGATIVE_RATE_PASS = 0.80
LPROB_RESIDUAL_TOL = 1e-5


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


def evaluate(mod: Any, vector: np.ndarray) -> dict[str, Any]:
    comp = D309.evaluate_components(mod, vector)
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


def find_seed(seed_name: str) -> dict[str, Any]:
    for seed in D309.SEEDS:
        if seed["seed"] == seed_name:
            return seed
    raise KeyError(f"seed not found in D309.SEEDS: {seed_name}")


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


def curvature_for_candidate(d310_row: dict[str, Any]) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    seed_name = d310_row["seed"]
    rows: list[dict[str, Any]] = []
    summary: dict[str, Any] = {
        "seed": seed_name,
        "appendix": d310_row.get("appendix", ""),
        "setup_status": "not_run",
        "curvature_status": "not_run",
        "error": "",
        "traceback_tail": [],
    }
    try:
        candidate_json = ROOT / d310_row["candidate_json"]
        names, vector, candidate_summary = load_candidate(candidate_json)
        seed = find_seed(seed_name)
        mod, loaded = D309.setup_model(seed)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if prior_names != names:
            summary.update(
                {
                    "setup_status": "OK",
                    "curvature_status": "blocked_parameter_name_mismatch",
                    "candidate_json": rel(candidate_json),
                    "expected_name_count": len(prior_names),
                    "candidate_name_count": len(names),
                    "error": "D310 candidate parameter names do not match D309 model prior_names",
                }
            )
            return summary, rows
        if not np.isfinite(vector).all():
            summary.update({"setup_status": "OK", "curvature_status": "blocked_nonfinite_candidate_vector", "candidate_json": rel(candidate_json)})
            return summary, rows

        base = evaluate(mod, vector)
        recorded = float(candidate_summary.get("candidate_lprob", math.nan))
        residual = float(base["lprob"] - recorded) if base["all_finite"] and math.isfinite(recorded) else math.nan
        summary.update(
            {
                "setup_status": "OK",
                "candidate_json": rel(candidate_json),
                "candidate_json_sha256": sha256(candidate_json),
                "ndim": len(prior_names),
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                "base_lprior": base["lprior"],
                "base_llike": base["llike"],
                "base_lprob": base["lprob"],
                "recorded_d310_lprob": recorded,
                "candidate_lprob_residual": residual,
                "candidate_lprob_residual_abs": abs(residual) if math.isfinite(residual) else math.nan,
                "base_all_finite": base["all_finite"],
                "base_error": base["error"],
            }
        )
        if not base["all_finite"]:
            summary["curvature_status"] = "blocked_nonfinite_candidate_base"
            return summary, rows

        bounds = D309.bounds_for(mod, len(prior_names))
        counts = {"finite": 0, "negative": 0, "positive": 0, "near_flat": 0, "nonfinite": 0, "boundary_no_movement": 0}
        curvature_values: list[float] = []
        worst_positive: list[tuple[str, float]] = []
        most_negative: list[tuple[str, float]] = []
        small_abs: list[tuple[str, float]] = []
        for idx, name in enumerate(prior_names):
            lower, upper = bounds[idx]
            step = D309.local_step(float(vector[idx]), lower, upper) * STEP_SCALE
            minus_vec, minus_value, minus_status = D309.clipped_perturb(vector, idx, -1, step, lower, upper)
            plus_vec, plus_value, plus_status = D309.clipped_perturb(vector, idx, 1, step, lower, upper)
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
                    small_abs.append((name, curvature))
            else:
                counts["nonfinite"] += 1 if status != "nonfinite" else 0
            rows.append(
                {
                    "seed": seed_name,
                    "appendix": d310_row.get("appendix", ""),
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
                    "symmetric_step_ok": symmetric_step_ok,
                    "move_status": move_status,
                    "minus_error": minus["error"],
                    "plus_error": plus["error"],
                }
            )

        ndim = len(prior_names)
        finite_rate = counts["finite"] / ndim if ndim else 0.0
        negative_rate = counts["negative"] / ndim if ndim else 0.0
        positive_rate = counts["positive"] / ndim if ndim else 0.0
        near_flat_rate = counts["near_flat"] / ndim if ndim else 0.0
        residual_ok = bool(math.isfinite(summary["candidate_lprob_residual_abs"]) and summary["candidate_lprob_residual_abs"] <= LPROB_RESIDUAL_TOL)
        if finite_rate >= FINITE_RATE_PASS and negative_rate >= NEGATIVE_RATE_PASS and residual_ok:
            status = "curvature_feasible_candidate"
        elif finite_rate >= FINITE_RATE_PASS and residual_ok:
            status = "finite_but_not_mode_like"
        elif finite_rate > 0.0:
            status = "curvature_partial"
        else:
            status = "curvature_blocked"

        worst_positive.sort(key=lambda item: item[1], reverse=True)
        most_negative.sort(key=lambda item: item[1])
        small_abs.sort(key=lambda item: abs(item[1]))
        summary.update(
            {
                "curvature_status": status,
                "finite_curvature_count": counts["finite"],
                "dimension_count": ndim,
                "finite_curvature_rate": finite_rate,
                "negative_curvature_count": counts["negative"],
                "negative_curvature_rate": negative_rate,
                "positive_curvature_count": counts["positive"],
                "positive_curvature_rate": positive_rate,
                "near_flat_curvature_count": counts["near_flat"],
                "near_flat_curvature_rate": near_flat_rate,
                "nonfinite_or_nonsymmetric_count": counts["nonfinite"],
                "boundary_no_movement_count": counts["boundary_no_movement"],
                "curvature_min": min(curvature_values) if curvature_values else math.nan,
                "curvature_max": max(curvature_values) if curvature_values else math.nan,
                "curvature_median": float(np.median(np.asarray(curvature_values))) if curvature_values else math.nan,
                "worst_positive_parameters": ";".join(f"{name}:{value:.8g}" for name, value in worst_positive[:10]),
                "most_negative_parameters": ";".join(f"{name}:{value:.8g}" for name, value in most_negative[:10]),
                "flattest_parameters": ";".join(f"{name}:{value:.8g}" for name, value in small_abs[:10]),
                "residual_gate_pass": residual_ok,
            }
        )
    except Exception as exc:  # noqa: BLE001
        summary["setup_status"] = "ERROR"
        summary["curvature_status"] = "blocked_exception"
        summary["error"] = f"{type(exc).__name__}: {exc}"
        summary["traceback_tail"] = traceback.format_exc().splitlines()[-80:]
    return summary, rows


def build_route_rows(summaries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for row in summaries:
        status = row.get("curvature_status", "unknown")
        if status == "curvature_feasible_candidate":
            effect = "can nominate a later explicitly planned covariance/posterior frontier"
        elif status == "finite_but_not_mode_like":
            effect = "candidate is finite but not locally mode-like enough for covariance promotion"
        else:
            effect = "preserve exact curvature blocker before posterior/covariance frontier"
        rows.append(
            {
                "gate": row["seed"],
                "status": status,
                "evidence": (
                    f"base={row.get('base_lprob')} recorded={row.get('recorded_d310_lprob')} "
                    f"residual_abs={row.get('candidate_lprob_residual_abs')} "
                    f"finite={row.get('finite_curvature_count')}/{row.get('dimension_count')} "
                    f"negative={row.get('negative_curvature_count')} "
                    f"positive={row.get('positive_curvature_count')} "
                    f"near_flat={row.get('near_flat_curvature_count')} "
                    f"worst_positive={row.get('worst_positive_parameters', '')}"
                ),
                "committee_effect": effect,
                "nonclaim": "diagonal curvature diagnostic only; not certified mode, Hessian, covariance, posterior, table, or figure replication",
                "next_action": "if feasible, write separate bounded covariance/posterior plan; if not, return to bounded source-backed candidate improvement or stationarity diagnostics",
            }
        )
    return rows


def write_markdown(verdict: str, summaries: list[dict[str, Any]], routes: list[dict[str, Any]]) -> None:
    summary_lines = "\n".join(
        f"- `{row['seed']}`: `{row.get('curvature_status')}`, finite curvature `{row.get('finite_curvature_count')}/{row.get('dimension_count')}`, negative `{row.get('negative_curvature_count')}`, positive `{row.get('positive_curvature_count')}`, near-flat `{row.get('near_flat_curvature_count')}`, worst positive `{row.get('worst_positive_parameters', '') or 'none'}`."
        for row in summaries
    )
    route_lines = "\n".join(
        f"| {row['gate']} | {row['status']} | {row['evidence']} | {row['committee_effect']} | {row['nonclaim']} |"
        for row in routes
    )
    PHASE_RESULT.write_text(
        f"""# D311 Phase Result: Appendix I/J/K Bounded Curvature Feasibility

Date: 2026-07-02

Verdict: `{verdict}`

D311 starts from the D310 improved candidate vectors and runs symmetric
one-dimensional finite-difference curvature checks. This is a feasibility
screen for a later covariance or posterior frontier. It is not a posterior mode
or Hessian certificate.

## Seed Results

{summary_lines}

## Route Matrix

| seed | status | evidence | committee effect | nonclaim |
| --- | --- | --- | --- | --- |
{route_lines}

The strongest permissible conclusion is mechanical: some candidates may be
finite and locally mode-like enough to justify a next bounded covariance or
posterior plan, while others must return to candidate-improvement or
stationarity diagnostics. No Appendix I/J/K table, figure, sampler, or
posterior replication is produced here.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D311 Curvature Feasibility

D311 verdict: `{verdict}`.

This rung tests whether the D310 candidates look locally mode-like along
individual parameter directions. Negative diagonal curvature in most
dimensions is useful readiness evidence for a later covariance/posterior run.
Positive or flat curvature means the candidate is still a finite improved
point, not a mode-like object. Either way, D311 is below posterior and table
replication.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D311 Node 001: Curvature Feasibility

- Node type: bounded diagonal finite-difference curvature diagnostic.
- Verdict: `{verdict}`.
- Inputs: D310 bounded improved candidate vectors; D309 setup/evaluation path.
- Nonclaim: no posterior mode, Hessian matrix, covariance matrix, MCMC,
  appendix table, appendix figure, OBC validation, structural effect-size, or
  paper-error claim.
""",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D311",
        "objective": "Appendix I/J/K bounded curvature feasibility around D310 candidates",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "step_scale": STEP_SCALE,
        "near_flat_abs_tol": NEAR_FLAT_ABS_TOL,
        "finite_rate_pass": FINITE_RATE_PASS,
        "negative_rate_pass": NEGATIVE_RATE_PASS,
        "nonclaims": [
            "no_posterior_mode",
            "no_hessian_matrix_certificate",
            "no_covariance_certificate",
            "no_mcmc",
            "no_appendix_table_or_figure_replication",
            "no_obc_validation",
            "no_paper_error_claim",
        ],
    }
    missing = [path for path in [PLAN, D309_SCRIPT, D310_RESULT] if not path.exists()]
    if missing:
        result.update({"verdict": "D311_APPENDIX_I_J_K_CURVATURE_FEASIBILITY_BLOCKED", "missing": [rel(path) for path in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1
    d310_result = json.loads(D310_RESULT.read_text(encoding="utf-8"))
    if d310_result.get("verdict") != "D310_APPENDIX_I_J_K_BOUNDED_MODE_CANDIDATES_PASS":
        result.update({"verdict": "D311_APPENDIX_I_J_K_CURVATURE_FEASIBILITY_BLOCKED", "blocker": "d310_not_pass", "d310_verdict": d310_result.get("verdict")})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1

    candidate_paths = [ROOT / row["candidate_json"] for row in d310_result.get("summaries", []) if row.get("candidate_json")]
    missing_candidates = [path for path in candidate_paths if not path.exists()]
    if missing_candidates or len(candidate_paths) != int(d310_result.get("seed_count", 0)):
        result.update(
            {
                "verdict": "D311_APPENDIX_I_J_K_CURVATURE_FEASIBILITY_BLOCKED",
                "blocker": "missing_candidate_files",
                "missing_candidates": [rel(path) for path in missing_candidates],
                "candidate_path_count": len(candidate_paths),
                "d310_seed_count": d310_result.get("seed_count"),
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1

    global D309
    D309 = load_module(D309_SCRIPT, "d311_d309")

    summaries: list[dict[str, Any]] = []
    curvature_rows: list[dict[str, Any]] = []
    for row in d310_result["summaries"]:
        summary, rows = curvature_for_candidate(row)
        summaries.append(summary)
        curvature_rows.extend(rows)

    routes = build_route_rows(summaries)
    feasible_count = sum(1 for row in summaries if row.get("curvature_status") == "curvature_feasible_candidate")
    finite_but_not_mode_like_count = sum(1 for row in summaries if row.get("curvature_status") == "finite_but_not_mode_like")
    partial_count = sum(1 for row in summaries if row.get("curvature_status") == "curvature_partial")
    if feasible_count == len(summaries):
        verdict = "D311_APPENDIX_I_J_K_CURVATURE_FEASIBILITY_PASS"
    elif feasible_count or finite_but_not_mode_like_count or partial_count:
        verdict = "D311_APPENDIX_I_J_K_CURVATURE_FEASIBILITY_PARTIAL"
    else:
        verdict = "D311_APPENDIX_I_J_K_CURVATURE_FEASIBILITY_BLOCKED"

    write_tsv(
        SUMMARY_TSV,
        summaries,
        [
            "seed",
            "appendix",
            "setup_status",
            "curvature_status",
            "ndim",
            "loaded_rows",
            "candidate_json",
            "candidate_json_sha256",
            "base_lprior",
            "base_llike",
            "base_lprob",
            "recorded_d310_lprob",
            "candidate_lprob_residual",
            "candidate_lprob_residual_abs",
            "residual_gate_pass",
            "base_all_finite",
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
            "curvature_min",
            "curvature_median",
            "curvature_max",
            "worst_positive_parameters",
            "most_negative_parameters",
            "flattest_parameters",
            "error",
            "base_error",
        ],
    )
    write_tsv(
        CURVATURE_TSV,
        curvature_rows,
        [
            "seed",
            "appendix",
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
    write_tsv(ROUTE_TSV, routes, ["gate", "status", "evidence", "committee_effect", "nonclaim", "next_action"])
    write_markdown(verdict, summaries, routes)

    artifacts = [PLAN, D309_SCRIPT, D310_RESULT, SUMMARY_TSV, CURVATURE_TSV, ROUTE_TSV, PHASE_RESULT, SENIOR_READOUT, NODE_CARD]
    manifest = [
        {"artifact": path.name, "path": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else "", "bytes": path.stat().st_size if path.exists() else 0}
        for path in artifacts
    ]
    write_tsv(MANIFEST_TSV, manifest, ["artifact", "path", "exists", "sha256", "bytes"])
    result.update(
        {
            "verdict": verdict,
            "seed_count": len(summaries),
            "curvature_feasible_count": feasible_count,
            "finite_but_not_mode_like_count": finite_but_not_mode_like_count,
            "partial_count": partial_count,
            "summaries": summaries,
            "summary_table": rel(SUMMARY_TSV),
            "curvature_table": rel(CURVATURE_TSV),
            "route_matrix": rel(ROUTE_TSV),
            "artifact_manifest": rel(MANIFEST_TSV),
            "phase_result": rel(PHASE_RESULT),
            "senior_readout": rel(SENIOR_READOUT),
            "wall_time_seconds": round(time.time() - started, 6),
        }
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0 if feasible_count or finite_but_not_mode_like_count or partial_count else 2


if __name__ == "__main__":
    raise SystemExit(main())
