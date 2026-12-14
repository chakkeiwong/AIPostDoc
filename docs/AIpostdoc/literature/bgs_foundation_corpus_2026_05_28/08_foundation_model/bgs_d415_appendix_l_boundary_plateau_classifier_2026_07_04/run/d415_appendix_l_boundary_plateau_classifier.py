#!/usr/bin/env python3
"""D415 classify Appendix L remaining proposal failures as plateau or boundary."""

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

PLAN = ROOT / "docs/plans/bgs_d415_appendix_l_boundary_plateau_classifier_plan_2026_07_04.md"
D404_SCRIPT = BASE / "bgs_d404_appendix_l_source_preferred_mode_readiness_2026_07_04/run/d404_appendix_l_source_preferred_mode_readiness.py"
D414_CANDIDATE = BASE / "bgs_d414_appendix_l_remaining_mode_proposal_repair_2026_07_04/local_outputs/d414_appendix_l_repaired_candidate.json"
D414_CLOUD = BASE / "bgs_d414_appendix_l_remaining_mode_proposal_repair_2026_07_04/run/d414_scaled_proposal_cloud.tsv"
D414_RESULT = BASE / "bgs_d414_appendix_l_remaining_mode_proposal_repair_2026_07_04/run/d414_appendix_l_remaining_mode_proposal_repair_result.json"
D412_PROPOSAL = BASE / "bgs_d412_appendix_l_proposal_covariance_preflight_2026_07_04/local_outputs/appendix_l_d411_d412_proposal_covariance_preflight.json"
D413_SCRIPT = BASE / "bgs_d413_appendix_l_proposal_failure_localization_and_repair_2026_07_04/run/d413_appendix_l_proposal_failure_localization_and_repair.py"

RESULT_JSON = RUN / "d415_appendix_l_boundary_plateau_classifier_result.json"
OFFENDER_TSV = RUN / "d415_d414_offender_table.tsv"
PROFILE_TSV = RUN / "d415_profile_ladder.tsv"
TRACE_TSV = RUN / "d415_continuation_trace.tsv"
CLOUD_TSV = RUN / "d415_scaled_proposal_cloud.tsv"
SUMMARY_TSV = RUN / "d415_summary.tsv"
ROUTE_TSV = RUN / "d415_route_matrix.tsv"
STOP_AUDIT_TSV = RUN / "d415_stop_audit.tsv"
MANIFEST_TSV = RUN / "d415_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d415_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d415.md"
NODE_CARD = NODE_DIR / "d415_node_appendix_l_boundary_plateau_classifier.md"

IMPROVEMENT_TOL = 1e-4
TOP_PROFILE_COUNT = 10
MAX_ACCEPTS = 10
PROFILE_MULTIPLIERS = [1, 2, 4, 8]
REPAIR_MULTIPLIERS = [1.0, 0.5, 0.25]
SCALES_TO_TEST = [0.025, 0.0125, 0.00625]
FINITE_RATE_PASS = 0.95
IMPROVEMENT_RATE_MAX = 0.25
BEST_GAIN_PASS = 1.0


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
    return {"lprior": comp["lprior"], "llike": comp["llike"], "lprob": comp["lprob"], "all_finite": comp["all_finite"], "error": comp["error"]}


def perturb(vector: np.ndarray, idx: int, amount: float) -> np.ndarray:
    out = vector.copy()
    out[idx] = float(out[idx] + amount)
    return out


def d414_offenders() -> list[dict[str, Any]]:
    rows = read_tsv(D414_CLOUD)
    finite_scales = sorted({safe_float(row.get("scale")) for row in rows if math.isfinite(safe_float(row.get("scale")))})
    scale = min(finite_scales) if finite_scales else 0.025
    offenders: list[dict[str, Any]] = []
    for row in rows:
        if abs(safe_float(row.get("scale")) - scale) > 1e-12:
            continue
        finite = str(row.get("all_finite", "")).strip().lower() == "true"
        gain = safe_float(row.get("gain_vs_center"))
        if not finite or not math.isfinite(gain) or gain <= IMPROVEMENT_TOL:
            continue
        direction = str(row["direction"])
        offenders.append(
            {
                "scale": scale,
                "parameter": str(row["parameter"]),
                "direction": direction,
                "sign": -1 if direction == "minus" else 1,
                "source_step": safe_float(row.get("proposal_step")),
                "gain_vs_center": gain,
                "trial_value": safe_float(row.get("trial_value")),
                "center_value": safe_float(row.get("center_value")),
            }
        )
    offenders.sort(key=lambda item: safe_float(item["gain_vs_center"]), reverse=True)
    return offenders


def profile_ladder(mod: Any, names: list[str], vector: np.ndarray, base: dict[str, Any], offenders: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    monotone_count = 0
    finite_profile_count = 0
    best_gain = -math.inf
    best_label = ""
    for offender in offenders[:TOP_PROFILE_COUNT]:
        if offender["parameter"] not in names:
            continue
        idx = names.index(offender["parameter"])
        step = safe_float(offender["source_step"])
        sign = int(offender["sign"])
        gains: list[float] = []
        all_finite = True
        for mult in PROFILE_MULTIPLIERS:
            trial = perturb(vector, idx, sign * step * mult)
            comp = evaluate(mod, trial)
            gain = float(comp["lprob"] - base["lprob"]) if comp["all_finite"] else math.nan
            if not comp["all_finite"]:
                all_finite = False
            if math.isfinite(gain):
                gains.append(gain)
                if gain > best_gain:
                    best_gain = gain
                    best_label = f"{offender['parameter']}:{offender['direction']}:{mult}"
            rows.append(
                {
                    "parameter": offender["parameter"],
                    "direction": offender["direction"],
                    "base_step": step,
                    "multiplier": mult,
                    "trial_value": float(trial[idx]),
                    "lprior": comp["lprior"],
                    "llike": comp["llike"],
                    "lprob": comp["lprob"],
                    "gain_vs_center": gain,
                    "all_finite": comp["all_finite"],
                    "error": comp["error"],
                }
            )
        if all_finite and gains:
            finite_profile_count += 1
            if all(gains[i + 1] > gains[i] + IMPROVEMENT_TOL for i in range(len(gains) - 1)):
                monotone_count += 1
    return rows, {
        "profiled_offender_count": min(len(offenders), TOP_PROFILE_COUNT),
        "finite_profile_count": finite_profile_count,
        "monotone_profile_count": monotone_count,
        "profile_best_gain": best_gain if math.isfinite(best_gain) else math.nan,
        "profile_best_label": best_label,
    }


def continuation(mod: Any, names: list[str], vector: np.ndarray, offenders: list[dict[str, Any]]) -> tuple[np.ndarray, dict[str, Any], list[dict[str, Any]]]:
    current = vector.copy()
    current_comp = evaluate(mod, current)
    trace: list[dict[str, Any]] = []
    accepts = 0
    for offender in offenders:
        if accepts >= MAX_ACCEPTS:
            break
        if offender["parameter"] not in names:
            continue
        idx = names.index(offender["parameter"])
        step0 = safe_float(offender["source_step"])
        sign = int(offender["sign"])
        best = None
        for mult in REPAIR_MULTIPLIERS:
            step = sign * step0 * mult
            trial = perturb(current, idx, step)
            comp = evaluate(mod, trial)
            gain = float(comp["lprob"] - current_comp["lprob"]) if comp["all_finite"] else -math.inf
            row = {
                "parameter": offender["parameter"],
                "direction": offender["direction"],
                "source_gain_vs_center": offender["gain_vs_center"],
                "multiplier": mult,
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


def scaled_clouds(mod: Any, names: list[str], vector: np.ndarray, base: dict[str, Any], proposal_steps: dict[str, float]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    rows: list[dict[str, Any]] = []
    summaries: list[dict[str, Any]] = []
    for scale in SCALES_TO_TEST:
        finite = 0
        improving = 0
        best = -math.inf
        worst = math.inf
        top: list[tuple[str, float]] = []
        nonfinite_rows: list[str] = []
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
        finite_rate = finite / total if total else 0.0
        improving_rate = improving / finite if finite else 1.0
        top.sort(key=lambda item: item[1], reverse=True)
        summaries.append(
            {
                "scale": scale,
                "finite_count": finite,
                "finite_rate": finite_rate,
                "improving_count": improving,
                "improving_rate": improving_rate,
                "best_gain": best if math.isfinite(best) else math.nan,
                "worst_gain": worst if math.isfinite(worst) else math.nan,
                "top_improvers": ";".join(f"{n}:{v:.8g}" for n, v in top[:10]),
                "nonfinite_rows": ";".join(nonfinite_rows[:20]),
                "pass_gate": bool(finite_rate >= FINITE_RATE_PASS and improving_rate < IMPROVEMENT_RATE_MAX and (best if math.isfinite(best) else math.inf) < BEST_GAIN_PASS),
            }
        )
    return rows, summaries


def save_candidate(names: list[str], vector: np.ndarray, summary: dict[str, Any]) -> tuple[Path, Path]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    json_path = LOCAL / "d415_appendix_l_candidate.json"
    npz_path = LOCAL / "d415_appendix_l_candidate.npz"
    payload = {
        "source_candidate": rel(D414_CANDIDATE),
        "parameter_names": names,
        "candidate_vector": [float(x) for x in vector],
        "summary": summary,
        "nonclaims": ["not_posterior_mode", "not_covariance", "not_mcmc", "not_appendix_l_replication"],
    }
    json_path.write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    np.savez(npz_path, parameter_names=np.asarray(names, dtype=object), candidate_vector=vector)
    return json_path, npz_path


def classify_route(summary: dict[str, Any], best_cloud: dict[str, Any]) -> dict[str, Any]:
    if best_cloud.get("pass_gate"):
        route_name = "nearby_plateau_proposal_pass"
        status = "weak_pass"
        next_action = "patch D416 bounded Appendix L sampler-smoke plan"
    elif int(summary.get("monotone_profile_count", 0) or 0) >= max(2, int(summary.get("profiled_offender_count", 0) or 0) // 2):
        route_name = "boundary_monotone_geometry_blocker"
        status = "blocked"
        next_action = "patch D416 source/boundary blocker integration for Appendix L instead of sampler work"
    elif safe_float(summary.get("post_lprob_gain_vs_d414")) > IMPROVEMENT_TOL:
        route_name = "interior_continuation_still_progressing"
        status = "blocked_with_progress"
        next_action = "patch D416 bounded continuation with explicit plateau/boundary caveat"
    else:
        route_name = "boundary_monotone_geometry_blocker"
        status = "blocked"
        next_action = "patch D416 source/boundary blocker integration for Appendix L"
    evidence = (
        f"d414_lprob={summary.get('d414_lprob')} post_lprob={summary.get('post_lprob')} accepted={summary.get('accepted_step_count')} "
        f"monotone={summary.get('monotone_profile_count')}/{summary.get('profiled_offender_count')} best_scale={best_cloud.get('scale')} "
        f"finite={best_cloud.get('finite_rate')} improve={best_cloud.get('improving_rate')} best_gain={best_cloud.get('best_gain')} top={best_cloud.get('top_improvers')}"
    )
    return {"route": route_name, "status": status, "evidence": evidence, "next_action": next_action, "nonclaim": "boundary/plateau preflight only; not posterior mode, covariance, MCMC, Appendix L replication, paper-error proof, or final BGS completion"}


def stop_audit(route_row: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        {"audit_question": "active_goal_final_gates_pass", "answer": "no", "evidence": "D415 is boundary/plateau classification only; final code/report gates are not passed"},
        {"audit_question": "declared_time_or_budget_frontier_exhausted", "answer": "no", "evidence": "D415 is bounded and does not exhaust the active multi-phase goal"},
        {"audit_question": "every_safe_next_frontier_has_true_blocker_certificate", "answer": "no", "evidence": route_row["next_action"]},
        {"audit_question": "senior_pi_decision_or_permission_boundary_crossed", "answer": "no", "evidence": f"route={route_row['route']}; next action={route_row['next_action']}"},
        {"audit_question": "environment_prevents_all_independent_safe_work", "answer": "no", "evidence": "D415 package-local diagnostic ran and names a next frontier"},
    ]


def write_markdown(verdict: str, summary: dict[str, Any], best_cloud: dict[str, Any], route_row: dict[str, Any]) -> None:
    PHASE_RESULT.write_text(
        f"""# D415 Appendix L Boundary/Plateau Classifier Result

Date: 2026-07-04 HKT

Verdict:

```text
{verdict}
```

D415 profiled the remaining D414 small-cloud uphill directions before allowing
one bounded continuation pass. This was designed to distinguish a nearby
proposal-ready plateau from monotone or boundary-like geometry. It did not run
an optimizer, MCMC, counterfactuals, shock extraction, or Appendix L
replication.

Primary numerical status:

```text
d414_lprob = {summary.get("d414_lprob")}
post_lprob = {summary.get("post_lprob")}
post_lprob_gain_vs_d414 = {summary.get("post_lprob_gain_vs_d414")}
accepted_step_count = {summary.get("accepted_step_count")}
profiled_offender_count = {summary.get("profiled_offender_count")}
monotone_profile_count = {summary.get("monotone_profile_count")}
profile_best_gain = {summary.get("profile_best_gain")}
profile_best_label = {summary.get("profile_best_label")}
best_scale = {best_cloud.get("scale")}
best_scale_finite_rate = {best_cloud.get("finite_rate")}
best_scale_improving_rate = {best_cloud.get("improving_rate")}
best_scale_best_gain = {best_cloud.get("best_gain")}
best_scale_top_improvers = {best_cloud.get("top_improvers") or "none"}
```

Route decision:

```text
route = {route_row["route"]}
status = {route_row["status"]}
next_action = {route_row["next_action"]}
```

Nonclaims: D415 is not posterior convergence, a certified mode, a posterior
covariance, Table L.8 replication, Figure L.16--L.17 replication, exact author
code, paper-error proof, or final BGS committee-submission completion.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D415 Appendix L

Verdict: `{verdict}`.

Route: `{route_row['route']}`.

Evidence: {route_row['evidence']}
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D415 Node: Boundary/Plateau Classifier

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
        "phase": "D415",
        "objective": "Appendix L boundary/plateau classifier",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "nonclaims": ["no_posterior_mode", "no_covariance", "no_mcmc", "no_appendix_l_replication", "no_final_bgs_truth"],
    }
    required = [PLAN, D404_SCRIPT, D414_CANDIDATE, D414_CLOUD, D414_RESULT, D412_PROPOSAL, D413_SCRIPT]
    missing = [path for path in required if not path.exists()]
    if missing:
        result.update({"verdict": "D415_APPENDIX_L_BOUNDARY_PLATEAU_BLOCKED_MISSING_INPUTS", "missing": [rel(path) for path in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2
    try:
        global D404
        D404 = load_module(D404_SCRIPT, "d415_d404_runner")
        names, vector, _candidate_summary = load_candidate(D414_CANDIDATE)
        proposal_payload = json.loads(D412_PROPOSAL.read_text(encoding="utf-8"))
        proposal_steps = {str(k): float(v) for k, v in proposal_payload["proposal_steps"].items()}
        mod, loaded, _obs_cov = D404.setup_model(D404.SELECTED_YAML, D404.DATA_PATH)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if prior_names != names:
            raise RuntimeError("D414 candidate parameter names do not match D404 model prior_names")
        offenders = d414_offenders()
        base = evaluate(mod, vector)
        if not base["all_finite"]:
            raise RuntimeError(f"D414 candidate no longer finite: {base['error']}")
        profile_rows, profile_summary = profile_ladder(mod, names, vector, base, offenders)
        repaired, post, trace = continuation(mod, names, vector, offenders)
        cloud_rows, cloud_summaries = scaled_clouds(mod, names, repaired, post, proposal_steps)
        best_cloud = sorted(cloud_summaries, key=lambda row: (not row["pass_gate"], -row["finite_rate"], row["improving_rate"], row["best_gain"]))[0]
        accepted_rows = [row for row in trace if row.get("accepted")]
        summary = {
            "candidate": "d401_v2_forward_rp_qp",
            "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
            "d414_candidate_json": rel(D414_CANDIDATE),
            "d414_candidate_json_sha256": sha256(D414_CANDIDATE),
            "d414_lprior": base["lprior"],
            "d414_llike": base["llike"],
            "d414_lprob": base["lprob"],
            "post_lprior": post["lprior"],
            "post_llike": post["llike"],
            "post_lprob": post["lprob"],
            "post_lprob_gain_vs_d414": float(post["lprob"] - base["lprob"]) if post["all_finite"] else math.nan,
            "post_all_finite": post["all_finite"],
            "accepted_step_count": post.get("accepted_step_count", 0),
            "accepted_steps": ";".join(f"{row['parameter']}:{row['direction']}:{safe_float(row['gain_vs_current']):.8g}" for row in accepted_rows),
            "offender_count": len(offenders),
            "offenders": ";".join(f"{row['parameter']}:{row['direction']}:{safe_float(row['gain_vs_center']):.8g}" for row in offenders[:20]),
            "best_scale": best_cloud.get("scale"),
            "best_scale_finite_rate": best_cloud.get("finite_rate"),
            "best_scale_improving_rate": best_cloud.get("improving_rate"),
            "best_scale_best_gain": best_cloud.get("best_gain"),
            "best_scale_top_improvers": best_cloud.get("top_improvers"),
            "best_scale_nonfinite_rows": best_cloud.get("nonfinite_rows"),
            **profile_summary,
        }
        candidate_json, candidate_npz = save_candidate(names, repaired, summary)
        summary["candidate_json"] = rel(candidate_json)
        summary["candidate_npz"] = rel(candidate_npz)
        summary["candidate_json_sha256"] = sha256(candidate_json)
        summary["candidate_npz_sha256"] = sha256(candidate_npz)
        route_row = classify_route(summary, best_cloud)
        verdict = {
            "nearby_plateau_proposal_pass": "D415_APPENDIX_L_NEARBY_PLATEAU_PROPOSAL_PASS_D416_NOMINATED",
            "interior_continuation_still_progressing": "D415_APPENDIX_L_INTERIOR_CONTINUATION_STILL_PROGRESSING_D416_NOMINATED",
            "boundary_monotone_geometry_blocker": "D415_APPENDIX_L_BOUNDARY_MONOTONE_GEOMETRY_BLOCKER_D416_NOMINATED",
        }.get(route_row["route"], "D415_APPENDIX_L_BOUNDARY_PLATEAU_BLOCKED")
        write_tsv(OFFENDER_TSV, offenders, ["scale", "parameter", "direction", "sign", "source_step", "gain_vs_center", "trial_value", "center_value"])
        write_tsv(PROFILE_TSV, profile_rows, ["parameter", "direction", "base_step", "multiplier", "trial_value", "lprior", "llike", "lprob", "gain_vs_center", "all_finite", "error"])
        write_tsv(TRACE_TSV, trace, ["parameter", "direction", "source_gain_vs_center", "multiplier", "step", "base_value", "trial_value", "lprior", "llike", "lprob", "gain_vs_current", "all_finite", "accepted", "error"])
        write_tsv(CLOUD_TSV, cloud_rows, ["scale", "parameter", "direction", "proposal_step", "trial_value", "lprior", "llike", "lprob", "gain_vs_center", "all_finite", "error"])
        write_tsv(SUMMARY_TSV, [summary], list(summary.keys()))
        write_tsv(ROUTE_TSV, [{**route_row, "phase": "D415"}], ["phase", "route", "status", "evidence", "next_action", "nonclaim"])
        write_tsv(STOP_AUDIT_TSV, stop_audit(route_row), ["audit_question", "answer", "evidence"])
        write_markdown(verdict, summary, best_cloud, route_row)
        result.update({"verdict": verdict, "elapsed_seconds": time.time() - started, "summary": rel(SUMMARY_TSV), "route_matrix": rel(ROUTE_TSV), "phase_result": rel(PHASE_RESULT), "senior_readout": rel(SENIOR_READOUT), "route": route_row, "summary_row": summary, "best_cloud": best_cloud})
    except Exception as exc:  # noqa: BLE001
        result.update({"verdict": "D415_APPENDIX_L_BOUNDARY_PLATEAU_BLOCKED", "elapsed_seconds": time.time() - started, "error": f"{type(exc).__name__}: {exc}", "traceback_tail": traceback.format_exc().splitlines()[-24:]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2

    manifest = []
    for kind, path in [
        ("plan", PLAN),
        ("script", Path(__file__).resolve()),
        ("d414_candidate", D414_CANDIDATE),
        ("d414_cloud", D414_CLOUD),
        ("offenders", OFFENDER_TSV),
        ("profile", PROFILE_TSV),
        ("trace", TRACE_TSV),
        ("cloud", CLOUD_TSV),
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
