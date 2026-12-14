#!/usr/bin/env python3
"""D414 continue bounded Appendix L mode/proposal repair from D413."""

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

PLAN = ROOT / "docs/plans/bgs_d414_appendix_l_remaining_mode_proposal_repair_plan_2026_07_04.md"
D404_SCRIPT = BASE / "bgs_d404_appendix_l_source_preferred_mode_readiness_2026_07_04/run/d404_appendix_l_source_preferred_mode_readiness.py"
D413_SCRIPT = BASE / "bgs_d413_appendix_l_proposal_failure_localization_and_repair_2026_07_04/run/d413_appendix_l_proposal_failure_localization_and_repair.py"
D413_CANDIDATE = BASE / "bgs_d413_appendix_l_proposal_failure_localization_and_repair_2026_07_04/local_outputs/d413_appendix_l_repaired_candidate.json"
D413_CLOUD = BASE / "bgs_d413_appendix_l_proposal_failure_localization_and_repair_2026_07_04/run/d413_scaled_proposal_cloud.tsv"
D413_RESULT = BASE / "bgs_d413_appendix_l_proposal_failure_localization_and_repair_2026_07_04/run/d413_appendix_l_proposal_failure_localization_and_repair_result.json"
D412_PROPOSAL = BASE / "bgs_d412_appendix_l_proposal_covariance_preflight_2026_07_04/local_outputs/appendix_l_d411_d412_proposal_covariance_preflight.json"

RESULT_JSON = RUN / "d414_appendix_l_remaining_mode_proposal_repair_result.json"
OFFENDER_TSV = RUN / "d414_d413_offender_table.tsv"
TRACE_TSV = RUN / "d414_coordinate_repair_trace.tsv"
DIAG_TSV = RUN / "d414_post_repair_diagonal_curvature.tsv"
CLOUD_TSV = RUN / "d414_scaled_proposal_cloud.tsv"
SUMMARY_TSV = RUN / "d414_summary.tsv"
ROUTE_TSV = RUN / "d414_route_matrix.tsv"
STOP_AUDIT_TSV = RUN / "d414_stop_audit.tsv"
MANIFEST_TSV = RUN / "d414_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d414_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d414.md"
NODE_CARD = NODE_DIR / "d414_node_appendix_l_remaining_mode_proposal_repair.md"

IMPROVEMENT_TOL = 1e-4
MAX_REPAIR_ACCEPTS = 16
REPAIR_MULTIPLIERS = [1.0, 0.5, 0.25, 0.125]
SCALES_TO_TEST = [0.1, 0.05, 0.025]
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


def d413_small_scale_offenders() -> list[dict[str, Any]]:
    rows = read_tsv(D413_CLOUD)
    finite_scales = sorted({safe_float(row.get("scale")) for row in rows if math.isfinite(safe_float(row.get("scale")))})
    scale = min(finite_scales) if finite_scales else 0.1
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
                "center_value": safe_float(row.get("center_value")),
                "trial_value": safe_float(row.get("trial_value")),
                "gain_vs_center": gain,
                "all_finite": finite,
                "repair_allowed": True,
            }
        )
    offenders.sort(key=lambda item: safe_float(item["gain_vs_center"]), reverse=True)
    return offenders


def coordinate_repair(mod: Any, names: list[str], vector: np.ndarray, offenders: list[dict[str, Any]]) -> tuple[np.ndarray, dict[str, Any], list[dict[str, Any]]]:
    current = vector.copy()
    current_comp = evaluate(mod, current)
    trace: list[dict[str, Any]] = []
    accepts = 0
    if not current_comp["all_finite"]:
        return current, current_comp, trace
    for offender in offenders:
        if accepts >= MAX_REPAIR_ACCEPTS:
            break
        if offender["parameter"] not in names:
            continue
        idx = names.index(str(offender["parameter"]))
        sign = int(offender["sign"])
        source_step = safe_float(offender["source_step"])
        if not math.isfinite(source_step) or source_step <= 0:
            continue
        best: dict[str, Any] | None = None
        for multiplier in REPAIR_MULTIPLIERS:
            step = sign * source_step * multiplier
            trial = perturb(current, idx, step)
            comp = evaluate(mod, trial)
            gain = float(comp["lprob"] - current_comp["lprob"]) if comp["all_finite"] else -math.inf
            row = {
                "parameter": offender["parameter"],
                "direction": offender["direction"],
                "source_scale": offender["scale"],
                "source_gain_vs_center": offender["gain_vs_center"],
                "multiplier": multiplier,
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
        total = 2 * len(proposal_steps)
        top.sort(key=lambda item: item[1], reverse=True)
        finite_rate = finite / total if total else 0.0
        improving_rate = improving / finite if finite else 1.0
        summaries.append(
            {
                "scale": scale,
                "cloud_points": total,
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
    json_path = LOCAL / "d414_appendix_l_repaired_candidate.json"
    npz_path = LOCAL / "d414_appendix_l_repaired_candidate.npz"
    payload = {
        "source_candidate": rel(D413_CANDIDATE),
        "parameter_names": names,
        "candidate_vector": [float(x) for x in vector],
        "summary": summary,
        "nonclaims": ["not_posterior_mode", "not_covariance", "not_mcmc", "not_appendix_l_replication"],
    }
    json_path.write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    np.savez(npz_path, parameter_names=np.asarray(names, dtype=object), candidate_vector=vector)
    return json_path, npz_path


def route(summary: dict[str, Any], best_cloud: dict[str, Any]) -> dict[str, Any]:
    if best_cloud.get("pass_gate"):
        route_name = "remaining_mode_proposal_repair_pass"
        status = "weak_pass"
        next_action = "patch D415 bounded Appendix L sampler-smoke plan using D414 repaired candidate"
    elif safe_float(summary.get("post_lprob_gain_vs_d413")) > IMPROVEMENT_TOL:
        route_name = "candidate_improved_but_proposal_still_blocked"
        status = "blocked_with_progress"
        next_action = "patch D415 bounded continuation or blocker-classifier around remaining D414 small-cloud offenders"
    else:
        route_name = "proposal_failure_persistent_blocker"
        status = "blocked"
        next_action = "write final proposal blocker certificate for Appendix L candidate and integrate into committee report path"
    evidence = (
        f"d413_lprob={summary.get('d413_lprob')} post_lprob={summary.get('post_lprob')} accepted={summary.get('accepted_step_count')} "
        f"best_scale={best_cloud.get('scale')} finite={best_cloud.get('finite_rate')} improve={best_cloud.get('improving_rate')} "
        f"best_gain={best_cloud.get('best_gain')} top={best_cloud.get('top_improvers')}"
    )
    return {
        "route": route_name,
        "status": status,
        "evidence": evidence,
        "next_action": next_action,
        "nonclaim": "bounded deterministic repair only; not posterior mode, covariance, MCMC, Appendix L replication, paper-error proof, or final BGS completion",
    }


def stop_audit(route_row: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        {"audit_question": "active_goal_final_gates_pass", "answer": "no", "evidence": "D414 is remaining mode/proposal repair only; final code/report gates are not passed"},
        {"audit_question": "declared_time_or_budget_frontier_exhausted", "answer": "no", "evidence": "D414 is bounded and does not exhaust the active multi-phase goal"},
        {"audit_question": "every_safe_next_frontier_has_true_blocker_certificate", "answer": "no", "evidence": route_row["next_action"]},
        {"audit_question": "senior_pi_decision_or_permission_boundary_crossed", "answer": "no", "evidence": f"route={route_row['route']}; next action={route_row['next_action']}"},
        {"audit_question": "environment_prevents_all_independent_safe_work", "answer": "no", "evidence": "D414 package-local diagnostic ran or localized a concrete next frontier"},
    ]


def write_markdown(verdict: str, summary: dict[str, Any], best_cloud: dict[str, Any], route_row: dict[str, Any]) -> None:
    PHASE_RESULT.write_text(
        f"""# D414 Appendix L Remaining Mode/Proposal Repair Result

Date: 2026-07-04 HKT

Verdict:

```text
{verdict}
```

D414 continued the bounded deterministic repair from the D413 candidate using
only the remaining finite uphill rows in D413's smallest scaled proposal cloud.
It did not run an optimizer, MCMC, counterfactuals, shock extraction, or
Appendix L replication.

Primary numerical status:

```text
d413_lprob = {summary.get("d413_lprob")}
post_lprob = {summary.get("post_lprob")}
post_lprob_gain_vs_d413 = {summary.get("post_lprob_gain_vs_d413")}
accepted_step_count = {summary.get("accepted_step_count")}
offender_count = {summary.get("offender_count")}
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

Nonclaims: D414 is not posterior convergence, a certified mode, a posterior
covariance, Table L.8 replication, Figure L.16--L.17 replication, exact author
code, paper-error proof, or final BGS committee-submission completion.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D414 Appendix L

Verdict: `{verdict}`.

Route: `{route_row['route']}`.

Evidence: {route_row['evidence']}
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D414 Node: Remaining Mode/Proposal Repair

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
        "phase": "D414",
        "objective": "Appendix L remaining mode/proposal repair",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "nonclaims": ["no_posterior_mode", "no_covariance", "no_mcmc", "no_appendix_l_replication", "no_final_bgs_truth"],
    }
    required = [PLAN, D404_SCRIPT, D413_SCRIPT, D413_CANDIDATE, D413_CLOUD, D413_RESULT, D412_PROPOSAL]
    missing = [path for path in required if not path.exists()]
    if missing:
        result.update({"verdict": "D414_APPENDIX_L_REMAINING_REPAIR_BLOCKED_MISSING_INPUTS", "missing": [rel(path) for path in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2
    try:
        global D404
        D404 = load_module(D404_SCRIPT, "d414_d404_runner")
        d413 = load_module(D413_SCRIPT, "d414_d413_helper")
        d413.D404 = D404
        names, vector, _candidate_summary = load_candidate(D413_CANDIDATE)
        proposal_payload = json.loads(D412_PROPOSAL.read_text(encoding="utf-8"))
        proposal_steps = {str(k): float(v) for k, v in proposal_payload["proposal_steps"].items()}
        mod, loaded, _obs_cov = D404.setup_model(D404.SELECTED_YAML, D404.DATA_PATH)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if prior_names != names:
            raise RuntimeError("D413 candidate parameter names do not match D404 model prior_names")
        offenders = d413_small_scale_offenders()
        base = evaluate(mod, vector)
        if not base["all_finite"]:
            raise RuntimeError(f"D413 candidate no longer finite: {base['error']}")
        repaired, post, trace = coordinate_repair(mod, names, vector, offenders)
        diag_rows, diag_summary = d413.curvature_table(mod, names, repaired, post)
        cloud_rows, cloud_summaries = scaled_clouds(mod, names, repaired, post, proposal_steps)
        best_cloud = sorted(cloud_summaries, key=lambda row: (not row["pass_gate"], -row["finite_rate"], row["improving_rate"], row["best_gain"]))[0]
        accepted_rows = [row for row in trace if row.get("accepted")]
        summary = {
            "candidate": "d401_v2_forward_rp_qp",
            "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
            "d413_candidate_json": rel(D413_CANDIDATE),
            "d413_candidate_json_sha256": sha256(D413_CANDIDATE),
            "d413_lprior": base["lprior"],
            "d413_llike": base["llike"],
            "d413_lprob": base["lprob"],
            "post_lprior": post["lprior"],
            "post_llike": post["llike"],
            "post_lprob": post["lprob"],
            "post_lprob_gain_vs_d413": float(post["lprob"] - base["lprob"]) if post["all_finite"] else math.nan,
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
            **diag_summary,
        }
        candidate_json, candidate_npz = save_candidate(names, repaired, summary)
        summary["candidate_json"] = rel(candidate_json)
        summary["candidate_npz"] = rel(candidate_npz)
        summary["candidate_json_sha256"] = sha256(candidate_json)
        summary["candidate_npz_sha256"] = sha256(candidate_npz)
        route_row = route(summary, best_cloud)
        verdict = {
            "remaining_mode_proposal_repair_pass": "D414_APPENDIX_L_REMAINING_MODE_PROPOSAL_REPAIR_PASS_D415_NOMINATED",
            "candidate_improved_but_proposal_still_blocked": "D414_APPENDIX_L_CANDIDATE_IMPROVED_PROPOSAL_STILL_BLOCKED_D415_NOMINATED",
            "proposal_failure_persistent_blocker": "D414_APPENDIX_L_PROPOSAL_FAILURE_PERSISTENT_BLOCKER_D415_NOMINATED",
        }.get(route_row["route"], "D414_APPENDIX_L_REMAINING_REPAIR_BLOCKED")

        write_tsv(OFFENDER_TSV, offenders, ["scale", "parameter", "direction", "sign", "source_step", "center_value", "trial_value", "gain_vs_center", "all_finite", "repair_allowed"])
        write_tsv(TRACE_TSV, trace, ["parameter", "direction", "source_scale", "source_gain_vs_center", "multiplier", "step", "base_value", "trial_value", "lprior", "llike", "lprob", "gain_vs_current", "all_finite", "accepted", "error"])
        write_tsv(DIAG_TSV, diag_rows, ["parameter_index", "parameter", "is_appendix_l_parameter", "center_value", "step", "minus_value", "plus_value", "minus_lprob", "center_lprob", "plus_lprob", "diagonal_curvature", "curvature_status", "finite_pair", "symmetric_step_ok", "move_status", "minus_error", "plus_error"])
        write_tsv(CLOUD_TSV, cloud_rows, ["scale", "parameter", "direction", "center_value", "proposal_step", "trial_value", "lprior", "llike", "lprob", "gain_vs_center", "all_finite", "error"])
        write_tsv(SUMMARY_TSV, [summary], list(summary.keys()))
        write_tsv(ROUTE_TSV, [{**route_row, "phase": "D414"}], ["phase", "route", "status", "evidence", "next_action", "nonclaim"])
        write_tsv(STOP_AUDIT_TSV, stop_audit(route_row), ["audit_question", "answer", "evidence"])
        write_markdown(verdict, summary, best_cloud, route_row)
        result.update(
            {
                "verdict": verdict,
                "elapsed_seconds": time.time() - started,
                "summary": rel(SUMMARY_TSV),
                "route_matrix": rel(ROUTE_TSV),
                "phase_result": rel(PHASE_RESULT),
                "senior_readout": rel(SENIOR_READOUT),
                "route": route_row,
                "summary_row": summary,
                "best_cloud": best_cloud,
            }
        )
    except Exception as exc:  # noqa: BLE001
        result.update({"verdict": "D414_APPENDIX_L_REMAINING_REPAIR_BLOCKED", "elapsed_seconds": time.time() - started, "error": f"{type(exc).__name__}: {exc}", "traceback_tail": traceback.format_exc().splitlines()[-24:]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2

    manifest = []
    for kind, path in [
        ("plan", PLAN),
        ("script", Path(__file__).resolve()),
        ("d413_candidate", D413_CANDIDATE),
        ("d413_cloud", D413_CLOUD),
        ("offenders", OFFENDER_TSV),
        ("trace", TRACE_TSV),
        ("diagonal_curvature", DIAG_TSV),
        ("scaled_cloud", CLOUD_TSV),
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
