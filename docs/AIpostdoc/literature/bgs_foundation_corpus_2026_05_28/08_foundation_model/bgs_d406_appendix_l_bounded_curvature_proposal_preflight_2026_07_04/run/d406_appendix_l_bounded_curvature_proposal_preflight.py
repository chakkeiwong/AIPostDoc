#!/usr/bin/env python3
"""D406 bounded curvature/proposal preflight for the Appendix L candidate."""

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

PLAN = ROOT / "docs/plans/bgs_d406_appendix_l_bounded_curvature_proposal_preflight_plan_2026_07_04.md"
D404_SCRIPT = BASE / "bgs_d404_appendix_l_source_preferred_mode_readiness_2026_07_04/run/d404_appendix_l_source_preferred_mode_readiness.py"
D405_RESULT = BASE / "bgs_d405_appendix_l_bounded_mode_candidate_2026_07_04/run/d405_appendix_l_bounded_mode_candidate_result.json"

RESULT_JSON = RUN / "d406_appendix_l_bounded_curvature_proposal_preflight_result.json"
SUMMARY_TSV = RUN / "d406_curvature_summary.tsv"
CURVATURE_TSV = RUN / "d406_diagonal_curvature_table.tsv"
APPENDIX_L_TSV = RUN / "d406_appendix_l_curvature_slice.tsv"
STOP_AUDIT_TSV = RUN / "d406_stop_audit.tsv"
MANIFEST_TSV = RUN / "d406_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d406_phase_result.md"
READOUT = PKG / "senior_pi_readout_d406.md"
NODE_CARD = NODE_DIR / "d406_node_001_curvature_proposal_preflight.md"

STEP_SCALE = 0.25
NEAR_FLAT_ABS_TOL = 1e-6
FINITE_RATE_PASS = 0.95
NEGATIVE_RATE_PASS = 0.80
LPROB_RESIDUAL_TOL = 1e-5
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


def curvature_for_candidate() -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]:
    rows: list[dict[str, Any]] = []
    summary: dict[str, Any] = {
        "candidate": "d401_v2_forward_rp_qp",
        "setup_status": "not_run",
        "curvature_status": "not_run",
        "error": "",
        "traceback_tail": "",
    }
    try:
        d405_result = json.loads(D405_RESULT.read_text(encoding="utf-8"))
        if d405_result.get("verdict") != "D405_APPENDIX_L_BOUNDED_MODE_CANDIDATE_PASS_D406_NOMINATED":
            summary.update(
                {
                    "setup_status": "blocked",
                    "curvature_status": "blocked_d405_not_pass",
                    "error": f"D405 verdict was {d405_result.get('verdict')}",
                }
            )
            return summary, rows, []
        candidate_json = ROOT / d405_result["summary"]["candidate_json"]
        names, vector, candidate_summary = load_candidate(candidate_json)
        if not np.isfinite(vector).all():
            summary.update({"setup_status": "blocked", "curvature_status": "blocked_nonfinite_candidate_vector", "candidate_json": rel(candidate_json)})
            return summary, rows, []

        mod, loaded, _obs_cov = D404.setup_model(D404.SELECTED_YAML, D404.DATA_PATH)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if prior_names != names:
            summary.update(
                {
                    "setup_status": "OK",
                    "curvature_status": "blocked_parameter_name_mismatch",
                    "candidate_json": rel(candidate_json),
                    "expected_name_count": len(prior_names),
                    "candidate_name_count": len(names),
                    "error": "D405 candidate parameter names do not match D404 model prior_names",
                }
            )
            return summary, rows, []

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
                "recorded_d405_lprob": recorded,
                "candidate_lprob_residual": residual,
                "candidate_lprob_residual_abs": abs(residual) if math.isfinite(residual) else math.nan,
                "base_all_finite": base["all_finite"],
                "base_error": base["error"],
            }
        )
        if not base["all_finite"]:
            summary["curvature_status"] = "blocked_nonfinite_candidate_base"
            return summary, rows, []

        bounds = D404.bounds_for(mod, len(prior_names))
        counts = {"finite": 0, "negative": 0, "positive": 0, "near_flat": 0, "nonfinite": 0, "boundary_no_movement": 0}
        curvature_values: list[float] = []
        worst_positive: list[tuple[str, float]] = []
        most_negative: list[tuple[str, float]] = []
        small_abs: list[tuple[str, float]] = []
        for idx, name in enumerate(prior_names):
            lower, upper = bounds[idx]
            step = D404.local_step(float(vector[idx]), lower, upper) * STEP_SCALE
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
                    small_abs.append((name, curvature))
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
                "worst_positive_parameters": ";".join(f"{name}:{value:.8g}" for name, value in worst_positive[:15]),
                "most_negative_parameters": ";".join(f"{name}:{value:.8g}" for name, value in most_negative[:15]),
                "flattest_parameters": ";".join(f"{name}:{value:.8g}" for name, value in small_abs[:15]),
                "appendix_l_curvature": ";".join(
                    f"{row['parameter']}:{row['curvature_status']}:{float(row['diagonal_curvature']):.8g}"
                    for row in rows
                    if row["parameter"] in APPENDIX_L_PARAMS and math.isfinite(float(row["diagonal_curvature"]))
                ),
                "residual_gate_pass": residual_ok,
            }
        )
        return summary, rows, [row for row in rows if row["parameter"] in APPENDIX_L_PARAMS]
    except Exception as exc:  # noqa: BLE001
        summary["setup_status"] = "ERROR"
        summary["curvature_status"] = "blocked_exception"
        summary["error"] = f"{type(exc).__name__}: {exc}"
        summary["traceback_tail"] = "\n".join(traceback.format_exc().splitlines()[-80:])
        return summary, rows, []


def determine_verdict(summary: dict[str, Any]) -> tuple[str, str]:
    status = str(summary.get("curvature_status", "unknown"))
    if status == "curvature_feasible_candidate":
        return (
            "D406_APPENDIX_L_CURVATURE_PROPOSAL_PREFLIGHT_PASS_D407_NOMINATED",
            "D407 bounded Appendix L proposal/covariance construction plan from D405 candidate",
        )
    if status == "finite_but_not_mode_like":
        return (
            "D406_APPENDIX_L_FINITE_BUT_NOT_MODE_LIKE_D407_NOMINATED",
            "D407 Appendix L stationarity/candidate-improvement diagnostic before covariance",
        )
    if status == "curvature_partial":
        return (
            "D406_APPENDIX_L_CURVATURE_PARTIAL_D407_REPAIR_NOMINATED",
            "D407 repair nonfinite or nonsymmetric curvature dimensions before proposal work",
        )
    return (
        "D406_APPENDIX_L_CURVATURE_PREFLIGHT_BLOCKED",
        "D407 repair D406 setup/base curvature blocker before proposal work",
    )


def build_stop_audit(next_frontier: str) -> list[dict[str, Any]]:
    return [
        {
            "audit_question": "active_goal_final_gates_pass",
            "answer": "no",
            "evidence": "D406 is a curvature/proposal preflight only; final code/report gates are not passed",
        },
        {
            "audit_question": "declared_time_or_budget_frontier_exhausted",
            "answer": "no",
            "evidence": "D406 is bounded and does not exhaust the active multi-phase goal",
        },
        {
            "audit_question": "every_safe_next_frontier_has_true_blocker_certificate",
            "answer": "no",
            "evidence": next_frontier,
        },
        {
            "audit_question": "senior_pi_decision_or_permission_boundary_crossed",
            "answer": "no",
            "evidence": "D407 can at least patch/review the next bounded frontier without posterior/MCMC claims",
        },
        {
            "audit_question": "environment_prevents_all_independent_safe_work",
            "answer": "no",
            "evidence": "D406 package-local curvature diagnostic ran or localized a concrete blocker",
        },
    ]


def write_markdown(result: dict[str, Any], summary: dict[str, Any], next_frontier: str) -> None:
    verdict = str(result["verdict"])
    PHASE_RESULT.write_text(
        f"""# D406 Appendix L Bounded Curvature/Proposal Preflight Result

Date: 2026-07-04 HKT

Verdict:

```text
{verdict}
```

D406 reloaded the D405 Appendix L bounded candidate and ran symmetric
one-dimensional finite-difference curvature checks. This is a proposal
feasibility screen, not a Hessian or covariance certificate.

Primary numerical status:

```text
curvature_status = {summary.get("curvature_status")}
base_lprob = {summary.get("base_lprob")}
recorded_d405_lprob = {summary.get("recorded_d405_lprob")}
candidate_lprob_residual_abs = {summary.get("candidate_lprob_residual_abs")}
finite_curvature_count = {summary.get("finite_curvature_count")}/{summary.get("dimension_count")}
negative_curvature_count = {summary.get("negative_curvature_count")}
positive_curvature_count = {summary.get("positive_curvature_count")}
near_flat_curvature_count = {summary.get("near_flat_curvature_count")}
worst_positive_parameters = {summary.get("worst_positive_parameters") or "none"}
most_negative_parameters = {summary.get("most_negative_parameters") or "none"}
flattest_parameters = {summary.get("flattest_parameters") or "none"}
appendix_l_curvature = {summary.get("appendix_l_curvature") or "none"}
```

Primary diagnostics:

```text
run/d406_curvature_summary.tsv
run/d406_diagonal_curvature_table.tsv
run/d406_appendix_l_curvature_slice.tsv
run/d406_stop_audit.tsv
run/d406_appendix_l_bounded_curvature_proposal_preflight_result.json
```

Next frontier: {next_frontier}.

Stop audit: D406 is not overall BGS committee-submission completion. The active
goal final gates are not passed, and a safe next frontier is named.

Nonclaims: D406 does not establish a true posterior mode, Hessian matrix,
positive-definite covariance, MCMC readiness, posterior convergence, Table L.8
replication, Figure L.16--L.17 replication, exact author code, paper error, or
final BGS committee-submission completion.
""",
        encoding="utf-8",
    )
    READOUT.write_text(
        f"""# Senior-PI Readout: D406 Appendix L

Verdict: `{verdict}`.

D406 tests whether the D405 Appendix L candidate is locally mode-like enough to
justify a later proposal/covariance plan. It is useful readiness evidence or a
precise blocker, not posterior evidence.

Next scientifically legitimate step: {next_frontier}.

This remains a phase result, not overall BGS goal completion.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D406 Node 001: Curvature/Proposal Preflight

- Node type: bounded diagonal curvature diagnostic.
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
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D406",
        "objective": "Appendix L bounded curvature/proposal preflight",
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
            "no_table_l8_or_figure_l16_l17_replication",
            "no_exact_author_code_claim",
            "no_paper_error_claim",
            "no_final_bgs_committee_submission_completion",
        ],
    }
    required = [PLAN, D404_SCRIPT, D405_RESULT]
    missing = [path for path in required if not path.exists()]
    if missing:
        next_frontier = "D407 missing-input repair before proposal work"
        result.update(
            {
                "verdict": "D406_APPENDIX_L_CURVATURE_PREFLIGHT_BLOCKED_MISSING_INPUTS",
                "missing": [rel(path) for path in missing],
                "next_frontier": next_frontier,
                "wall_time_seconds": round(time.time() - started, 6),
            }
        )
        write_tsv(STOP_AUDIT_TSV, build_stop_audit(next_frontier), ["audit_question", "answer", "evidence"])
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1

    global D404
    D404 = load_module(D404_SCRIPT, "d406_d404_runner")

    summary, rows, appendix_l_rows = curvature_for_candidate()
    verdict, next_frontier = determine_verdict(summary)
    stop_rows = build_stop_audit(next_frontier)

    summary_fields = [
        "candidate",
        "setup_status",
        "curvature_status",
        "ndim",
        "loaded_rows",
        "candidate_json",
        "candidate_json_sha256",
        "base_lprior",
        "base_llike",
        "base_lprob",
        "recorded_d405_lprob",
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
        "appendix_l_curvature",
        "error",
        "base_error",
        "traceback_tail",
    ]
    curvature_fields = [
        "candidate",
        "parameter_index",
        "parameter",
        "is_appendix_l_parameter",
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
    ]
    write_tsv(SUMMARY_TSV, [summary], summary_fields)
    write_tsv(CURVATURE_TSV, rows, curvature_fields)
    write_tsv(APPENDIX_L_TSV, appendix_l_rows, curvature_fields)
    write_tsv(STOP_AUDIT_TSV, stop_rows, ["audit_question", "answer", "evidence"])

    artifacts = [PLAN, D404_SCRIPT, D405_RESULT, SUMMARY_TSV, CURVATURE_TSV, APPENDIX_L_TSV, STOP_AUDIT_TSV, RESULT_JSON, PHASE_RESULT, READOUT, NODE_CARD]
    if summary.get("candidate_json"):
        artifacts.append(ROOT / str(summary["candidate_json"]))
    manifest = [
        {"artifact": path.name, "path": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else "", "bytes": path.stat().st_size if path.exists() else 0}
        for path in artifacts
    ]
    write_tsv(MANIFEST_TSV, manifest, ["artifact", "path", "exists", "sha256", "bytes"])

    result.update(
        {
            "verdict": verdict,
            "summary": summary,
            "summary_table": rel(SUMMARY_TSV),
            "curvature_table": rel(CURVATURE_TSV),
            "appendix_l_table": rel(APPENDIX_L_TSV),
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
    return 0 if summary.get("curvature_status") in {"curvature_feasible_candidate", "finite_but_not_mode_like", "curvature_partial"} else 2


if __name__ == "__main__":
    raise SystemExit(main())
