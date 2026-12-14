#!/usr/bin/env python3
"""D410 residual stationarity/boundary classifier for Appendix L."""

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

PLAN = ROOT / "docs/plans/bgs_d410_appendix_l_residual_stationarity_boundary_classifier_plan_2026_07_04.md"
D404_SCRIPT = BASE / "bgs_d404_appendix_l_source_preferred_mode_readiness_2026_07_04/run/d404_appendix_l_source_preferred_mode_readiness.py"
D409_RESULT = BASE / "bgs_d409_appendix_l_larger_scale_mode_construction_2026_07_04/run/d409_appendix_l_larger_scale_mode_construction_result.json"
D409_CURVATURE = BASE / "bgs_d409_appendix_l_larger_scale_mode_construction_2026_07_04/run/d409_post_construction_curvature_table.tsv"

RESULT_JSON = RUN / "d410_appendix_l_residual_stationarity_boundary_classifier_result.json"
SUMMARY_TSV = RUN / "d410_residual_classifier_summary.tsv"
TARGET_TSV = RUN / "d410_residual_targets.tsv"
PROFILE_TSV = RUN / "d410_residual_profile_table.tsv"
ROUTE_TSV = RUN / "d410_route_matrix.tsv"
STOP_AUDIT_TSV = RUN / "d410_stop_audit.tsv"
MANIFEST_TSV = RUN / "d410_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d410_phase_result.md"
READOUT = PKG / "senior_pi_readout_d410.md"
NODE_CARD = NODE_DIR / "d410_node_001_residual_stationarity_boundary_classifier.md"

MULTIPLIERS = [-8.0, -4.0, -2.0, -1.0, -0.5, 0.0, 0.5, 1.0, 2.0, 4.0, 8.0]
MAX_EVALS = 220
MATERIAL_GAIN = 1e-4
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


def residual_targets(names: list[str]) -> list[dict[str, Any]]:
    rows = read_tsv(D409_CURVATURE)
    targets = []
    for row in rows:
        if row.get("curvature_status") == "negative":
            continue
        name = row["parameter"]
        targets.append(
            {
                "parameter": name,
                "parameter_index": names.index(name) if name in names else -1,
                "d409_curvature_status": row.get("curvature_status", ""),
                "d409_diagonal_curvature": row.get("diagonal_curvature", ""),
                "d409_minus_lprob": row.get("minus_lprob", ""),
                "d409_center_lprob": row.get("center_lprob", ""),
                "d409_plus_lprob": row.get("plus_lprob", ""),
                "is_appendix_l_parameter": name in APPENDIX_L_PARAMS,
            }
        )
    return targets


def profile_target(mod: Any, vector: np.ndarray, names: list[str], target: dict[str, Any], eval_counter: dict[str, int]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    idx = int(target["parameter_index"])
    name = names[idx]
    center = evaluate(mod, vector)
    bounds = D404.bounds_for(mod, len(names))
    lower, upper = bounds[idx]
    step = D404.local_step(float(vector[idx]), lower, upper)
    rows = []
    best_gain = -math.inf
    best_multiplier = 0.0
    nonfinite_minus = 0
    nonfinite_plus = 0
    finite_minus_best = -math.inf
    finite_plus_best = -math.inf
    for multiplier in MULTIPLIERS:
        if eval_counter["count"] >= MAX_EVALS:
            break
        if multiplier == 0:
            comp = {"lprior": math.nan, "llike": math.nan, "lprob": center["lprob"], "all_finite": True, "error": ""}
            trial_value = float(vector[idx])
            move_status = "center"
        else:
            trial, trial_value, move_status = D404.clipped_perturb(vector, idx, 1 if multiplier > 0 else -1, abs(multiplier) * step, lower, upper)
            comp = evaluate(mod, trial)
            eval_counter["count"] += 1
        if not comp["all_finite"] and multiplier < 0:
            nonfinite_minus += 1
        if not comp["all_finite"] and multiplier > 0:
            nonfinite_plus += 1
        gain = float(comp["lprob"] - center["lprob"]) if comp["all_finite"] else -math.inf
        if multiplier < 0 and comp["all_finite"]:
            finite_minus_best = max(finite_minus_best, gain)
        if multiplier > 0 and comp["all_finite"]:
            finite_plus_best = max(finite_plus_best, gain)
        if gain > best_gain:
            best_gain = gain
            best_multiplier = multiplier
        rows.append(
            {
                "parameter_index": idx,
                "parameter": name,
                "is_appendix_l_parameter": name in APPENDIX_L_PARAMS,
                "d409_curvature_status": target["d409_curvature_status"],
                "multiplier": multiplier,
                "proposal_scale": step,
                "center_value": float(vector[idx]),
                "trial_value": trial_value,
                "lprior": comp["lprior"],
                "llike": comp["llike"],
                "lprob": comp["lprob"],
                "gain_vs_center": gain,
                "all_finite": comp["all_finite"],
                "move_status": move_status,
                "error": comp["error"],
            }
        )
    outer = max(abs(m) for m in MULTIPLIERS)
    if best_gain > MATERIAL_GAIN and abs(best_multiplier) == outer:
        cls = "one_dimensional_climb_continues"
    elif best_gain > MATERIAL_GAIN:
        cls = "interior_improvement"
    elif nonfinite_plus and not nonfinite_minus and finite_plus_best == -math.inf:
        cls = "plus_boundary_or_support_frontier"
    elif nonfinite_minus and not nonfinite_plus and finite_minus_best == -math.inf:
        cls = "minus_boundary_or_support_frontier"
    elif nonfinite_plus or nonfinite_minus:
        cls = "mixed_nonfinite_frontier"
    else:
        cls = "center_peak_or_flat"
    summary = {
        "parameter": name,
        "parameter_index": idx,
        "is_appendix_l_parameter": name in APPENDIX_L_PARAMS,
        "d409_curvature_status": target["d409_curvature_status"],
        "best_gain": best_gain,
        "best_multiplier": best_multiplier,
        "finite_minus_best_gain": finite_minus_best,
        "finite_plus_best_gain": finite_plus_best,
        "nonfinite_minus_count": nonfinite_minus,
        "nonfinite_plus_count": nonfinite_plus,
        "target_class": cls,
    }
    return rows, summary


def classify_overall(target_summaries: list[dict[str, Any]]) -> tuple[str, str, str]:
    climbs = [row for row in target_summaries if row["target_class"] == "one_dimensional_climb_continues"]
    boundary = [row for row in target_summaries if "frontier" in row["target_class"]]
    interior = [row for row in target_summaries if row["target_class"] == "interior_improvement"]
    flat = [row for row in target_summaries if row["target_class"] == "center_peak_or_flat"]
    if climbs:
        classification = "residual_candidate_repair_insufficiency"
        next_action = "D411 continue bounded mode construction on residual climb directions or formal mode protocol"
    elif boundary and not interior:
        classification = "residual_boundary_support_frontier"
        next_action = "D411 write boundary/support blocker certificate and integrate nonclaim"
    elif boundary and interior:
        classification = "mixed_boundary_and_repairable_geometry"
        next_action = "D411 split residual repairable climbs from boundary blocker certificate"
    elif interior:
        classification = "residual_small_repair_available"
        next_action = "D411 bounded small repair on interior residual directions"
    else:
        classification = "residual_center_peak_or_flat"
        next_action = "D411 bounded proposal/covariance preflight with explicit boundary nonclaim"
    evidence = (
        f"climbs={len(climbs)} boundary={len(boundary)} interior={len(interior)} flat={len(flat)} "
        f"targets={';'.join(row['parameter'] + ':' + row['target_class'] for row in target_summaries)}"
    )
    return classification, evidence, next_action


def run_classifier() -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    summary: dict[str, Any] = {"candidate": "d401_v2_forward_rp_qp", "setup_status": "not_run", "classifier_status": "not_run", "error": "", "traceback_tail": ""}
    try:
        d409 = json.loads(D409_RESULT.read_text(encoding="utf-8"))
        candidate_json = ROOT / d409["summary"]["constructed_candidate_json"]
        names, vector, candidate_summary = load_candidate(candidate_json)
        targets = residual_targets(names)
        mod, loaded, _obs_cov = D404.setup_model(D404.SELECTED_YAML, D404.DATA_PATH)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if prior_names != names:
            summary.update({"setup_status": "OK", "classifier_status": "blocked_parameter_name_mismatch"})
            return summary, targets, [], [], []
        center = evaluate(mod, vector)
        if not center["all_finite"]:
            summary.update({"setup_status": "OK", "classifier_status": "blocked_nonfinite_center", "center_error": center["error"]})
            return summary, targets, [], [], []
        eval_counter = {"count": 1}
        profile_rows: list[dict[str, Any]] = []
        target_summaries: list[dict[str, Any]] = []
        for target in targets:
            rows, row_summary = profile_target(mod, vector, names, target, eval_counter)
            profile_rows.extend(rows)
            target_summaries.append(row_summary)
            if eval_counter["count"] >= MAX_EVALS:
                break
        classification, evidence, next_action = classify_overall(target_summaries)
        classifier_json = LOCAL / "d410_appendix_l_residual_stationarity_boundary_classifier.json"
        payload = {
            "candidate": "d401_v2_forward_rp_qp",
            "classification": classification,
            "evidence": evidence,
            "next_action": next_action,
            "target_summaries": target_summaries,
            "nonclaims": ["not_posterior_mode", "not_covariance", "not_mcmc", "not_table_or_figure_replication"],
        }
        classifier_json.write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        summary.update(
            {
                "setup_status": "OK",
                "classifier_status": f"classified_{classification}",
                "classification": classification,
                "classification_evidence": evidence,
                "next_action": next_action,
                "candidate_json": rel(candidate_json),
                "candidate_json_sha256": sha256(candidate_json),
                "center_lprior": center["lprior"],
                "center_llike": center["llike"],
                "center_lprob": center["lprob"],
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                "target_count": len(targets),
                "target_parameters": ",".join(str(row["parameter"]) for row in targets),
                "eval_count": eval_counter["count"],
                "hit_eval_cap": eval_counter["count"] >= MAX_EVALS,
                "classifier_json": rel(classifier_json),
                "classifier_json_sha256": sha256(classifier_json),
            }
        )
        route_rows = [
            {
                "gate": "appendix_l_residual_stationarity_boundary_classifier",
                "status": summary["classifier_status"],
                "classification": classification,
                "evidence": evidence,
                "committee_effect": "posterior/proposal remains blocked or constrained by the named next frontier",
                "nonclaim": "residual classifier only; not certified mode, covariance, sampler, table, figure, exact author code, or final BGS completion",
                "next_action": next_action,
            }
        ]
        return summary, targets, profile_rows, target_summaries, route_rows
    except Exception as exc:  # noqa: BLE001
        summary["setup_status"] = "ERROR"
        summary["classifier_status"] = "blocked_exception"
        summary["error"] = f"{type(exc).__name__}: {exc}"
        summary["traceback_tail"] = "\n".join(traceback.format_exc().splitlines()[-80:])
        return summary, [], [], [], []


def determine_verdict(summary: dict[str, Any]) -> tuple[str, str]:
    classification = str(summary.get("classification", ""))
    if classification == "residual_candidate_repair_insufficiency":
        return (
            "D410_APPENDIX_L_RESIDUAL_REPAIR_INSUFFICIENCY_D411_NOMINATED",
            "D411 continue bounded mode construction on residual climb directions or formal mode protocol",
        )
    if classification:
        return (
            "D410_APPENDIX_L_RESIDUAL_CLASSIFIER_PASS_D411_NOMINATED",
            str(summary.get("next_action")),
        )
    return (
        "D410_APPENDIX_L_RESIDUAL_CLASSIFIER_BLOCKED",
        "D411 repair residual classifier blocker",
    )


def build_stop_audit(next_frontier: str, classification: str) -> list[dict[str, Any]]:
    return [
        {"audit_question": "active_goal_final_gates_pass", "answer": "no", "evidence": "D410 is residual classifier only; final code/report gates are not passed"},
        {"audit_question": "declared_time_or_budget_frontier_exhausted", "answer": "no", "evidence": "D410 is bounded and does not exhaust the active multi-phase goal"},
        {"audit_question": "every_safe_next_frontier_has_true_blocker_certificate", "answer": "no", "evidence": next_frontier},
        {"audit_question": "senior_pi_decision_or_permission_boundary_crossed", "answer": "no", "evidence": f"classification={classification}; D411 can at least patch/review a bounded next frontier"},
        {"audit_question": "environment_prevents_all_independent_safe_work", "answer": "no", "evidence": "D410 package-local classifier ran or localized a concrete blocker"},
    ]


def write_markdown(result: dict[str, Any], summary: dict[str, Any], next_frontier: str) -> None:
    verdict = str(result["verdict"])
    PHASE_RESULT.write_text(
        f"""# D410 Appendix L Residual Stationarity/Boundary Classifier Result

Date: 2026-07-04 HKT

Verdict:

```text
{verdict}
```

D410 classified the residual post-D409 curvature rows using bounded
one-dimensional profiles. It does not optimize, run MCMC, estimate covariance,
or replicate Appendix L tables or figures.

Primary classification:

```text
classification = {summary.get("classification")}
evidence = {summary.get("classification_evidence")}
center_lprob = {summary.get("center_lprob")}
target_parameters = {summary.get("target_parameters")}
eval_count = {summary.get("eval_count")}
hit_eval_cap = {summary.get("hit_eval_cap")}
```

Primary diagnostics:

```text
run/d410_residual_targets.tsv
run/d410_residual_profile_table.tsv
run/d410_route_matrix.tsv
run/d410_stop_audit.tsv
run/d410_appendix_l_residual_stationarity_boundary_classifier_result.json
```

Next frontier: {next_frontier}.

Stop audit: D410 is not overall BGS committee-submission completion. The active
goal final gates are not passed, and a safe next frontier is named.

Nonclaims: D410 does not establish posterior convergence, a true posterior
mode, positive-definite covariance, MCMC readiness, Table L.8 replication,
Figure L.16--L.17 replication, exact author code, paper error, or final BGS
committee-submission completion.
""",
        encoding="utf-8",
    )
    READOUT.write_text(
        f"""# Senior-PI Readout: D410 Appendix L

Verdict: `{verdict}`.

D410 classifies residual post-D409 blockers. It tells us whether the next move
is another bounded construction, a formal mode protocol, or a boundary/support
blocker certificate. It remains below posterior and replication evidence.

Next scientifically legitimate step: {next_frontier}.

This remains a phase result, not overall BGS goal completion.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D410 Node 001: Residual Stationarity/Boundary Classifier

- Node type: bounded residual classifier.
- Verdict: `{verdict}`.
- Classification: `{summary.get("classification")}`.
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
        "phase": "D410",
        "objective": "Appendix L residual stationarity/boundary classifier",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "multipliers": MULTIPLIERS,
        "max_evals": MAX_EVALS,
        "nonclaims": ["no_posterior_mode", "no_covariance", "no_mcmc", "no_table_l8_or_figure_l16_l17_replication", "no_final_bgs_completion"],
    }
    required = [PLAN, D404_SCRIPT, D409_RESULT, D409_CURVATURE]
    missing = [path for path in required if not path.exists()]
    if missing:
        next_frontier = "D411 missing-input repair before further Appendix L work"
        result.update({"verdict": "D410_APPENDIX_L_RESIDUAL_CLASSIFIER_BLOCKED_MISSING_INPUTS", "missing": [rel(path) for path in missing], "next_frontier": next_frontier, "wall_time_seconds": round(time.time() - started, 6)})
        write_tsv(STOP_AUDIT_TSV, build_stop_audit(next_frontier, "missing_inputs"), ["audit_question", "answer", "evidence"])
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1

    global D404
    D404 = load_module(D404_SCRIPT, "d410_d404_runner")
    summary, targets, profile_rows, target_summaries, route_rows = run_classifier()
    verdict, next_frontier = determine_verdict(summary)
    stop_rows = build_stop_audit(next_frontier, str(summary.get("classification", "")))

    target_fields = ["parameter", "parameter_index", "d409_curvature_status", "d409_diagonal_curvature", "d409_minus_lprob", "d409_center_lprob", "d409_plus_lprob", "is_appendix_l_parameter"]
    profile_fields = ["parameter_index", "parameter", "is_appendix_l_parameter", "d409_curvature_status", "multiplier", "proposal_scale", "center_value", "trial_value", "lprior", "llike", "lprob", "gain_vs_center", "all_finite", "move_status", "error"]
    target_summary_fields = ["parameter", "parameter_index", "is_appendix_l_parameter", "d409_curvature_status", "best_gain", "best_multiplier", "finite_minus_best_gain", "finite_plus_best_gain", "nonfinite_minus_count", "nonfinite_plus_count", "target_class"]
    summary_fields = ["candidate", "setup_status", "classifier_status", "classification", "classification_evidence", "next_action", "candidate_json", "candidate_json_sha256", "center_lprior", "center_llike", "center_lprob", "loaded_rows", "target_count", "target_parameters", "eval_count", "hit_eval_cap", "classifier_json", "classifier_json_sha256", "error", "traceback_tail"]
    write_tsv(TARGET_TSV, targets, target_fields)
    write_tsv(PROFILE_TSV, profile_rows, profile_fields)
    target_summary_tsv = RUN / "d410_target_classification_table.tsv"
    write_tsv(target_summary_tsv, target_summaries, target_summary_fields)
    write_tsv(ROUTE_TSV, route_rows, ["gate", "status", "classification", "evidence", "committee_effect", "nonclaim", "next_action"])
    write_tsv(SUMMARY_TSV, [summary], summary_fields)
    write_tsv(STOP_AUDIT_TSV, stop_rows, ["audit_question", "answer", "evidence"])

    artifacts = [PLAN, D404_SCRIPT, D409_RESULT, D409_CURVATURE, TARGET_TSV, PROFILE_TSV, target_summary_tsv, ROUTE_TSV, SUMMARY_TSV, STOP_AUDIT_TSV, RESULT_JSON, PHASE_RESULT, READOUT, NODE_CARD]
    if summary.get("classifier_json"):
        artifacts.append(ROOT / str(summary["classifier_json"]))
    if summary.get("candidate_json"):
        artifacts.append(ROOT / str(summary["candidate_json"]))
    manifest = [{"artifact": path.name, "path": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else "", "bytes": path.stat().st_size if path.exists() else 0} for path in artifacts]
    write_tsv(MANIFEST_TSV, manifest, ["artifact", "path", "exists", "sha256", "bytes"])

    result.update(
        {
            "verdict": verdict,
            "summary": summary,
            "target_table": rel(TARGET_TSV),
            "profile_table": rel(PROFILE_TSV),
            "target_classification_table": rel(target_summary_tsv),
            "route_matrix": rel(ROUTE_TSV),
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
    return 0 if summary.get("classification") else 2


if __name__ == "__main__":
    raise SystemExit(main())
