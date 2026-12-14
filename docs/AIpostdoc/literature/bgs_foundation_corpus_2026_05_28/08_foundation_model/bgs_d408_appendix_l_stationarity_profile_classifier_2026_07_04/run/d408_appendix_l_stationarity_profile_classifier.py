#!/usr/bin/env python3
"""D408 stationarity profile classifier for Appendix L."""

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

PLAN = ROOT / "docs/plans/bgs_d408_appendix_l_stationarity_profile_classifier_plan_2026_07_04.md"
D404_SCRIPT = BASE / "bgs_d404_appendix_l_source_preferred_mode_readiness_2026_07_04/run/d404_appendix_l_source_preferred_mode_readiness.py"
D407_RESULT = BASE / "bgs_d407_appendix_l_targeted_stationarity_repair_2026_07_04/run/d407_appendix_l_targeted_stationarity_repair_result.json"
D407_CURVATURE = BASE / "bgs_d407_appendix_l_targeted_stationarity_repair_2026_07_04/run/d407_post_repair_curvature_table.tsv"

RESULT_JSON = RUN / "d408_appendix_l_stationarity_profile_classifier_result.json"
SUMMARY_TSV = RUN / "d408_stationarity_profile_summary.tsv"
TARGET_TSV = RUN / "d408_profile_targets.tsv"
PROFILE_TSV = RUN / "d408_profile_1d_table.tsv"
HALF_PROFILE_TSV = RUN / "d408_profile_half_scale_table.tsv"
PAIR_TSV = RUN / "d408_pair_profile_table.tsv"
ROUTE_TSV = RUN / "d408_route_matrix.tsv"
STOP_AUDIT_TSV = RUN / "d408_stop_audit.tsv"
MANIFEST_TSV = RUN / "d408_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d408_phase_result.md"
READOUT = PKG / "senior_pi_readout_d408.md"
NODE_CARD = NODE_DIR / "d408_node_001_stationarity_profile_classifier.md"

TOP_N = 10
MULTIPLIERS = [-2.0, -1.0, -0.5, 0.0, 0.5, 1.0, 2.0]
PAIR_MULTIPLIERS = [-1.0, 0.0, 1.0]
MAX_EVALS = 260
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


def select_targets(names: list[str]) -> list[dict[str, Any]]:
    rows = read_tsv(D407_CURVATURE)
    bad: list[dict[str, Any]] = []
    for row in rows:
        if row.get("curvature_status") == "negative":
            continue
        name = row["parameter"]
        try:
            curvature = float(row.get("diagonal_curvature") or "nan")
        except ValueError:
            curvature = math.nan
        priority = 0
        if name in APPENDIX_L_PARAMS:
            priority += 1000
        if row.get("curvature_status") == "nonfinite":
            priority += 200
        if math.isfinite(curvature) and curvature > 0:
            priority += curvature / 100.0
        bad.append(
            {
                "parameter": name,
                "parameter_index": names.index(name) if name in names else -1,
                "d407_curvature_status": row.get("curvature_status", ""),
                "d407_diagonal_curvature": row.get("diagonal_curvature", ""),
                "d407_minus_lprob": row.get("minus_lprob", ""),
                "d407_center_lprob": row.get("center_lprob", ""),
                "d407_plus_lprob": row.get("plus_lprob", ""),
                "is_appendix_l_parameter": name in APPENDIX_L_PARAMS,
                "priority": priority,
            }
        )
    bad.sort(key=lambda row: float(row["priority"]), reverse=True)
    return bad[:TOP_N]


def profile_dimension(
    mod: Any,
    vector: np.ndarray,
    names: list[str],
    target: dict[str, Any],
    scale_factor: float,
    eval_counter: dict[str, int],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    idx = int(target["parameter_index"])
    name = names[idx]
    center = evaluate(mod, vector)
    bounds = D404.bounds_for(mod, len(names))
    lower, upper = bounds[idx]
    base_step = D404.local_step(float(vector[idx]), lower, upper) * scale_factor
    rows: list[dict[str, Any]] = []
    best_gain = -math.inf
    best_multiplier = 0.0
    best_direction = "center"
    nonfinite_count = 0
    clipping_count = 0
    for multiplier in MULTIPLIERS:
        if eval_counter["count"] >= MAX_EVALS:
            break
        if multiplier == 0.0:
            comp = {"lprior": math.nan, "llike": math.nan, "lprob": center["lprob"], "all_finite": True, "error": ""}
            trial_value = float(vector[idx])
            move_status = "center"
        else:
            sign = 1 if multiplier > 0 else -1
            trial, trial_value, move_status = D404.clipped_perturb(vector, idx, sign, abs(multiplier) * base_step, lower, upper)
            comp = evaluate(mod, trial)
            eval_counter["count"] += 1
        if not comp["all_finite"]:
            nonfinite_count += 1
        if move_status != "raw" and move_status != "center":
            clipping_count += 1
        gain = float(comp["lprob"] - center["lprob"]) if comp["all_finite"] else -math.inf
        if gain > best_gain:
            best_gain = gain
            best_multiplier = multiplier
            best_direction = "plus" if multiplier > 0 else "minus" if multiplier < 0 else "center"
        rows.append(
            {
                "parameter_index": idx,
                "parameter": name,
                "is_appendix_l_parameter": name in APPENDIX_L_PARAMS,
                "scale_factor": scale_factor,
                "multiplier": multiplier,
                "proposal_scale": base_step,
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
    plus_best = max((float(row["gain_vs_center"]) for row in rows if float(row["multiplier"]) > 0 and row["all_finite"]), default=-math.inf)
    minus_best = max((float(row["gain_vs_center"]) for row in rows if float(row["multiplier"]) < 0 and row["all_finite"]), default=-math.inf)
    if best_gain <= MATERIAL_GAIN:
        shape = "center_peak_or_flat"
    elif abs(best_multiplier) == max(abs(m) for m in MULTIPLIERS):
        shape = "one_dimensional_climb_continues"
    elif plus_best > MATERIAL_GAIN and minus_best > MATERIAL_GAIN:
        shape = "two_sided_profile"
    else:
        shape = "interior_one_sided_improvement"
    summary = {
        "parameter": name,
        "parameter_index": idx,
        "is_appendix_l_parameter": name in APPENDIX_L_PARAMS,
        "scale_factor": scale_factor,
        "best_gain": best_gain,
        "best_multiplier": best_multiplier,
        "best_direction": best_direction,
        "shape_class": shape,
        "nonfinite_count": nonfinite_count,
        "clipping_count": clipping_count,
    }
    return rows, summary


def pair_profiles(mod: Any, vector: np.ndarray, names: list[str], profile_summaries: list[dict[str, Any]], eval_counter: dict[str, int]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    center = evaluate(mod, vector)
    bounds = D404.bounds_for(mod, len(names))
    top = sorted(profile_summaries, key=lambda row: float(row["best_gain"]), reverse=True)[:6]
    pairs: list[tuple[dict[str, Any], dict[str, Any], str]] = []
    for i in range(0, len(top) - 1, 2):
        pairs.append((top[i], top[i + 1], "top_pair"))
    chi = next((row for row in profile_summaries if row["parameter"] == "chi"), None)
    if chi is not None:
        best_non_chi = next((row for row in top if row["parameter"] != "chi"), None)
        if best_non_chi is not None:
            pairs.append((chi, best_non_chi, "chi_plus_top"))
    seen: set[tuple[str, str]] = set()
    for left, right, pair_source in pairs:
        key = tuple(sorted([str(left["parameter"]), str(right["parameter"])]))
        if key in seen:
            continue
        seen.add(key)
        li = names.index(str(left["parameter"]))
        ri = names.index(str(right["parameter"]))
        lstep = D404.local_step(float(vector[li]), *bounds[li])
        rstep = D404.local_step(float(vector[ri]), *bounds[ri])
        best_pair_gain = -math.inf
        best_left = 0.0
        best_right = 0.0
        nonfinite = 0
        for lm in PAIR_MULTIPLIERS:
            for rm in PAIR_MULTIPLIERS:
                if lm == 0.0 and rm == 0.0:
                    continue
                if eval_counter["count"] >= MAX_EVALS:
                    break
                trial = vector.copy()
                move_status = []
                for idx, mult, step in [(li, lm, lstep), (ri, rm, rstep)]:
                    if mult == 0.0:
                        move_status.append("center")
                        continue
                    lower, upper = bounds[idx]
                    tmp, value, status = D404.clipped_perturb(trial, idx, 1 if mult > 0 else -1, abs(mult) * step, lower, upper)
                    trial[idx] = value
                    move_status.append(status)
                comp = evaluate(mod, trial)
                eval_counter["count"] += 1
                if not comp["all_finite"]:
                    nonfinite += 1
                gain = float(comp["lprob"] - center["lprob"]) if comp["all_finite"] else -math.inf
                if gain > best_pair_gain:
                    best_pair_gain = gain
                    best_left = lm
                    best_right = rm
                rows.append(
                    {
                        "left_parameter": left["parameter"],
                        "right_parameter": right["parameter"],
                        "pair_source": pair_source,
                        "left_multiplier": lm,
                        "right_multiplier": rm,
                        "lprob": comp["lprob"],
                        "gain_vs_center": gain,
                        "all_finite": comp["all_finite"],
                        "move_status": ";".join(move_status),
                        "error": comp["error"],
                    }
                )
                if eval_counter["count"] >= MAX_EVALS:
                    break
            if eval_counter["count"] >= MAX_EVALS:
                break
        rows.append(
            {
                "left_parameter": left["parameter"],
                "right_parameter": right["parameter"],
                "pair_source": pair_source,
                "left_multiplier": "BEST",
                "right_multiplier": "BEST",
                "lprob": "",
                "gain_vs_center": best_pair_gain,
                "all_finite": True,
                "move_status": f"best_left={best_left};best_right={best_right};nonfinite={nonfinite}",
                "error": "",
            }
        )
    return rows


def classify(summary_rows: list[dict[str, Any]], half_rows: list[dict[str, Any]], pair_rows: list[dict[str, Any]]) -> tuple[str, str, str]:
    material = [row for row in summary_rows if float(row["best_gain"]) > MATERIAL_GAIN]
    climbs = [row for row in material if row["shape_class"] == "one_dimensional_climb_continues"]
    half_by_param = {row["parameter"]: row for row in half_rows}
    half_persistent = [row for row in climbs if row["parameter"] in half_by_param and float(half_by_param[row["parameter"]]["best_gain"]) > MATERIAL_GAIN and half_by_param[row["parameter"]]["shape_class"] == "one_dimensional_climb_continues"]
    nonfinite_profiles = [row for row in summary_rows if int(row["nonfinite_count"]) > 0]
    clipping_profiles = [row for row in summary_rows if int(row["clipping_count"]) > 0]
    two_sided = [row for row in material if row["shape_class"] == "two_sided_profile"]
    best_pair_gain = max((float(row["gain_vs_center"]) for row in pair_rows if row["left_multiplier"] == "BEST"), default=-math.inf)
    chi_row = next((row for row in summary_rows if row["parameter"] == "chi"), None)
    if climbs and half_persistent:
        classification = "candidate_repair_insufficiency"
        next_action = "D409 bounded larger-scale/source-backed mode construction using persistent profile directions"
    elif nonfinite_profiles and not material:
        classification = "boundary_or_nonfinite_frontier"
        next_action = "D409 source/boundary classification for nonfinite dimensions before proposal work"
    elif material and not half_persistent:
        classification = "scale_artifact"
        next_action = "D409 smaller-scale curvature/proposal preflight with scale-artifact nonclaim"
    elif two_sided or best_pair_gain > MATERIAL_GAIN:
        classification = "ridge_or_profile_geometry"
        next_action = "D409 ridge-aware proposal/mode protocol design, no sampler launch yet"
    elif material:
        classification = "mixed_geometry"
        next_action = "D409 targeted classifier extension before proposal work"
    else:
        classification = "persistent_stationarity_blocker"
        next_action = "D409 write stationarity blocker certificate and integrate nonclaim"
    evidence = (
        f"material_profiles={len(material)} climbs={len(climbs)} half_persistent={len(half_persistent)} "
        f"nonfinite_profiles={len(nonfinite_profiles)} clipping_profiles={len(clipping_profiles)} "
        f"two_sided={len(two_sided)} best_pair_gain={best_pair_gain} "
        f"chi={chi_row['shape_class'] if chi_row else 'missing'}:{chi_row['best_gain'] if chi_row else 'missing'}"
    )
    return classification, evidence, next_action


def run_classifier() -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    summary: dict[str, Any] = {"candidate": "d401_v2_forward_rp_qp", "setup_status": "not_run", "classifier_status": "not_run", "error": "", "traceback_tail": ""}
    try:
        d407 = json.loads(D407_RESULT.read_text(encoding="utf-8"))
        candidate_json = ROOT / d407["summary"]["repaired_candidate_json"]
        names, vector, candidate_summary = load_candidate(candidate_json)
        targets = select_targets(names)
        mod, loaded, _obs_cov = D404.setup_model(D404.SELECTED_YAML, D404.DATA_PATH)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if prior_names != names:
            summary.update({"setup_status": "OK", "classifier_status": "blocked_parameter_name_mismatch"})
            return summary, targets, [], [], [], []
        center = evaluate(mod, vector)
        if not center["all_finite"]:
            summary.update({"setup_status": "OK", "classifier_status": "blocked_nonfinite_center", "center_error": center["error"]})
            return summary, targets, [], [], [], []
        eval_counter = {"count": 1}
        profile_rows: list[dict[str, Any]] = []
        profile_summaries: list[dict[str, Any]] = []
        half_rows: list[dict[str, Any]] = []
        half_summaries: list[dict[str, Any]] = []
        for target in targets:
            rows, prof = profile_dimension(mod, vector, names, target, 1.0, eval_counter)
            profile_rows.extend(rows)
            profile_summaries.append(prof)
            rows_h, prof_h = profile_dimension(mod, vector, names, target, 0.5, eval_counter)
            half_rows.extend(rows_h)
            half_summaries.append(prof_h)
            if eval_counter["count"] >= MAX_EVALS:
                break
        pair_rows = pair_profiles(mod, vector, names, profile_summaries, eval_counter)
        classification, evidence, next_action = classify(profile_summaries, half_summaries, pair_rows)
        max_full_gain = max((float(row["best_gain"]) for row in profile_summaries), default=math.nan)
        max_half_gain = max((float(row["best_gain"]) for row in half_summaries), default=math.nan)
        best_profiles = sorted(profile_summaries, key=lambda row: float(row["best_gain"]), reverse=True)[:10]
        classifier_json = LOCAL / "d408_appendix_l_stationarity_profile_classifier.json"
        payload = {
            "candidate": "d401_v2_forward_rp_qp",
            "classification": classification,
            "evidence": evidence,
            "next_action": next_action,
            "profile_summaries": profile_summaries,
            "half_profile_summaries": half_summaries,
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
                "max_full_profile_gain": max_full_gain,
                "max_half_profile_gain": max_half_gain,
                "top_profiles": ";".join(f"{row['parameter']}:{row['best_direction']}:{float(row['best_gain']):.8g}@{row['best_multiplier']}" for row in best_profiles),
                "classifier_json": rel(classifier_json),
                "classifier_json_sha256": sha256(classifier_json),
            }
        )
        route_rows = [
            {
                "gate": "appendix_l_stationarity_profile_classifier",
                "status": summary["classifier_status"],
                "classification": classification,
                "evidence": evidence,
                "committee_effect": "proposal/posterior remains blocked until the named next frontier is addressed",
                "nonclaim": "profile classifier only; not a certified mode, covariance, sampler, table, figure, exact author code, or final BGS completion",
                "next_action": next_action,
            }
        ]
        return summary, targets, profile_rows, half_rows, pair_rows, route_rows
    except Exception as exc:  # noqa: BLE001
        summary["setup_status"] = "ERROR"
        summary["classifier_status"] = "blocked_exception"
        summary["error"] = f"{type(exc).__name__}: {exc}"
        summary["traceback_tail"] = "\n".join(traceback.format_exc().splitlines()[-80:])
        return summary, [], [], [], [], []


def determine_verdict(summary: dict[str, Any]) -> tuple[str, str]:
    classification = str(summary.get("classification", ""))
    if classification == "candidate_repair_insufficiency":
        return (
            "D408_APPENDIX_L_PROFILE_CLASSIFIER_CANDIDATE_REPAIR_INSUFFICIENCY_D409_NOMINATED",
            "D409 bounded larger-scale/source-backed mode construction using persistent profile directions",
        )
    if classification:
        return (
            "D408_APPENDIX_L_PROFILE_CLASSIFIER_PASS_D409_NOMINATED",
            str(summary.get("next_action")),
        )
    return (
        "D408_APPENDIX_L_PROFILE_CLASSIFIER_BLOCKED",
        "D409 repair D408 classifier blocker before proposal/posterior work",
    )


def build_stop_audit(next_frontier: str, classification: str) -> list[dict[str, Any]]:
    return [
        {"audit_question": "active_goal_final_gates_pass", "answer": "no", "evidence": "D408 is a classifier only; final code/report gates are not passed"},
        {"audit_question": "declared_time_or_budget_frontier_exhausted", "answer": "no", "evidence": "D408 is bounded and does not exhaust the active multi-phase goal"},
        {"audit_question": "every_safe_next_frontier_has_true_blocker_certificate", "answer": "no", "evidence": next_frontier},
        {"audit_question": "senior_pi_decision_or_permission_boundary_crossed", "answer": "no", "evidence": f"classification={classification}; D409 can at least patch/review a bounded next frontier before posterior/MCMC"},
        {"audit_question": "environment_prevents_all_independent_safe_work", "answer": "no", "evidence": "D408 package-local classifier ran or localized a concrete blocker"},
    ]


def write_markdown(result: dict[str, Any], summary: dict[str, Any], next_frontier: str) -> None:
    verdict = str(result["verdict"])
    PHASE_RESULT.write_text(
        f"""# D408 Appendix L Stationarity Profile Classifier Result

Date: 2026-07-04 HKT

Verdict:

```text
{verdict}
```

D408 classified the persistent post-D407 Appendix L stationarity/curvature
warning using bounded one-dimensional full/half-scale profiles and bounded
pair profiles. It does not optimize, run MCMC, estimate covariance, or
replicate Appendix L tables or figures.

Primary classification:

```text
classification = {summary.get("classification")}
evidence = {summary.get("classification_evidence")}
center_lprob = {summary.get("center_lprob")}
target_parameters = {summary.get("target_parameters")}
max_full_profile_gain = {summary.get("max_full_profile_gain")}
max_half_profile_gain = {summary.get("max_half_profile_gain")}
top_profiles = {summary.get("top_profiles")}
eval_count = {summary.get("eval_count")}
hit_eval_cap = {summary.get("hit_eval_cap")}
```

Primary diagnostics:

```text
run/d408_profile_targets.tsv
run/d408_profile_1d_table.tsv
run/d408_profile_half_scale_table.tsv
run/d408_pair_profile_table.tsv
run/d408_route_matrix.tsv
run/d408_stop_audit.tsv
run/d408_appendix_l_stationarity_profile_classifier_result.json
```

Next frontier: {next_frontier}.

Stop audit: D408 is not overall BGS committee-submission completion. The active
goal final gates are not passed, and a safe next frontier is named.

Nonclaims: D408 does not establish posterior convergence, a true posterior
mode, positive-definite covariance, MCMC readiness, Table L.8 replication,
Figure L.16--L.17 replication, exact author code, paper error, or final BGS
committee-submission completion.
""",
        encoding="utf-8",
    )
    READOUT.write_text(
        f"""# Senior-PI Readout: D408 Appendix L

Verdict: `{verdict}`.

D408 classifies the persistent stationarity warning. The important practical
point is whether proposal/posterior work remains blocked by candidate repair
insufficiency or can move to a bounded covariance/proposal plan. This is still
below posterior and replication evidence.

Next scientifically legitimate step: {next_frontier}.

This remains a phase result, not overall BGS goal completion.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D408 Node 001: Appendix L Stationarity Profile Classifier

- Node type: bounded profile/ridge classifier.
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
        "phase": "D408",
        "objective": "Appendix L stationarity profile classifier",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "top_n": TOP_N,
        "max_evals": MAX_EVALS,
        "nonclaims": ["no_posterior_mode", "no_covariance", "no_mcmc", "no_table_l8_or_figure_l16_l17_replication", "no_final_bgs_completion"],
    }
    required = [PLAN, D404_SCRIPT, D407_RESULT, D407_CURVATURE]
    missing = [path for path in required if not path.exists()]
    if missing:
        next_frontier = "D409 missing-input repair before further Appendix L work"
        result.update({"verdict": "D408_APPENDIX_L_PROFILE_CLASSIFIER_BLOCKED_MISSING_INPUTS", "missing": [rel(path) for path in missing], "next_frontier": next_frontier, "wall_time_seconds": round(time.time() - started, 6)})
        write_tsv(STOP_AUDIT_TSV, build_stop_audit(next_frontier, "missing_inputs"), ["audit_question", "answer", "evidence"])
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1

    global D404
    D404 = load_module(D404_SCRIPT, "d408_d404_runner")
    summary, targets, profile_rows, half_rows, pair_rows, route_rows = run_classifier()
    verdict, next_frontier = determine_verdict(summary)
    stop_rows = build_stop_audit(next_frontier, str(summary.get("classification", "")))

    target_fields = ["parameter", "parameter_index", "d407_curvature_status", "d407_diagonal_curvature", "d407_minus_lprob", "d407_center_lprob", "d407_plus_lprob", "is_appendix_l_parameter", "priority"]
    profile_fields = ["parameter_index", "parameter", "is_appendix_l_parameter", "scale_factor", "multiplier", "proposal_scale", "center_value", "trial_value", "lprior", "llike", "lprob", "gain_vs_center", "all_finite", "move_status", "error"]
    pair_fields = ["left_parameter", "right_parameter", "pair_source", "left_multiplier", "right_multiplier", "lprob", "gain_vs_center", "all_finite", "move_status", "error"]
    summary_fields = ["candidate", "setup_status", "classifier_status", "classification", "classification_evidence", "next_action", "candidate_json", "candidate_json_sha256", "center_lprior", "center_llike", "center_lprob", "loaded_rows", "target_count", "target_parameters", "eval_count", "hit_eval_cap", "max_full_profile_gain", "max_half_profile_gain", "top_profiles", "classifier_json", "classifier_json_sha256", "error", "traceback_tail"]
    write_tsv(TARGET_TSV, targets, target_fields)
    write_tsv(PROFILE_TSV, profile_rows, profile_fields)
    write_tsv(HALF_PROFILE_TSV, half_rows, profile_fields)
    write_tsv(PAIR_TSV, pair_rows, pair_fields)
    write_tsv(ROUTE_TSV, route_rows, ["gate", "status", "classification", "evidence", "committee_effect", "nonclaim", "next_action"])
    write_tsv(SUMMARY_TSV, [summary], summary_fields)
    write_tsv(STOP_AUDIT_TSV, stop_rows, ["audit_question", "answer", "evidence"])

    artifacts = [PLAN, D404_SCRIPT, D407_RESULT, D407_CURVATURE, TARGET_TSV, PROFILE_TSV, HALF_PROFILE_TSV, PAIR_TSV, ROUTE_TSV, SUMMARY_TSV, STOP_AUDIT_TSV, RESULT_JSON, PHASE_RESULT, READOUT, NODE_CARD]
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
            "half_profile_table": rel(HALF_PROFILE_TSV),
            "pair_table": rel(PAIR_TSV),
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
