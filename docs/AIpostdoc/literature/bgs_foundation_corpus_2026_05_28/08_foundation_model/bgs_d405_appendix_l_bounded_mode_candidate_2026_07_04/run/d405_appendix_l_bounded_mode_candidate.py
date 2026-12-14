#!/usr/bin/env python3
"""D405 bounded mode-candidate construction for Appendix L.

This diagnostic starts from the D404 source-preferred Appendix L prior-mean
vector and runs a small transparent coordinate search. It produces a candidate
vector only; it does not certify a posterior mode, run MCMC, or replicate
Appendix L tables/figures.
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
LOCAL = PKG / "local_outputs"
NODE_DIR = PKG / "node_cards"

PLAN = ROOT / "docs/plans/bgs_d405_appendix_l_bounded_mode_candidate_plan_2026_07_04.md"
D404_SCRIPT = BASE / "bgs_d404_appendix_l_source_preferred_mode_readiness_2026_07_04/run/d404_appendix_l_source_preferred_mode_readiness.py"
D404_RESULT = BASE / "bgs_d404_appendix_l_source_preferred_mode_readiness_2026_07_04/run/d404_appendix_l_source_preferred_mode_readiness_result.json"
D404_PROBE = BASE / "bgs_d404_appendix_l_source_preferred_mode_readiness_2026_07_04/run/d404_local_prior_mean_probe_table.tsv"

RESULT_JSON = RUN / "d405_appendix_l_bounded_mode_candidate_result.json"
SUMMARY_TSV = RUN / "d405_mode_candidate_summary.tsv"
TRACE_TSV = RUN / "d405_coordinate_search_trace.tsv"
APPENDIX_L_TRACE_TSV = RUN / "d405_appendix_l_coordinate_trace.tsv"
STOP_AUDIT_TSV = RUN / "d405_stop_audit.tsv"
MANIFEST_TSV = RUN / "d405_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d405_phase_result.md"
READOUT = PKG / "senior_pi_readout_d405.md"
NODE_CARD = NODE_DIR / "d405_node_001_bounded_mode_candidate.md"

MAX_SWEEPS = 2
MAX_EVALS = 260
STEP_FRACTIONS = [1.0, 0.5]
IMPROVEMENT_TOL = 1e-6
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


def save_candidate(names: list[str], vector: np.ndarray, summary: dict[str, Any]) -> tuple[Path, Path]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    json_path = LOCAL / "d405_appendix_l_bounded_mode_candidate.json"
    npz_path = LOCAL / "d405_appendix_l_bounded_mode_candidate.npz"
    payload = {
        "candidate": "d401_v2_forward_rp_qp",
        "parameter_names": names,
        "candidate_vector": [float(x) for x in vector],
        "summary": summary,
        "nonclaims": [
            "not_posterior_mode",
            "not_hessian_or_covariance",
            "not_table_l8_or_figure_l16_l17_replication",
            "not_mcmc",
        ],
    }
    json_path.write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    np.savez(npz_path, parameter_names=np.asarray(names, dtype=object), candidate_vector=np.asarray(vector, dtype=float))
    return json_path, npz_path


def bounded_search() -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]:
    trace: list[dict[str, Any]] = []
    summary: dict[str, Any] = {
        "candidate": "d401_v2_forward_rp_qp",
        "setup_status": "not_run",
        "candidate_status": "not_run",
        "error": "",
        "traceback_tail": "",
    }
    try:
        d404_payload = json.loads(D404_RESULT.read_text(encoding="utf-8"))
        if d404_payload.get("verdict") != "D404_APPENDIX_L_SOURCE_PREFERRED_MODE_READINESS_PASS_D405_NOMINATED":
            summary.update(
                {
                    "setup_status": "blocked",
                    "candidate_status": "blocked_d404_not_mode_ready",
                    "error": f"D404 verdict was {d404_payload.get('verdict')}",
                }
            )
            return summary, trace, []

        mod, loaded, _obs_cov = D404.setup_model(D404.SELECTED_YAML, D404.DATA_PATH)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        vector, missing = D404.build_test_vector(D404.SELECTED_YAML, prior_names)
        if missing or not np.isfinite(vector).all():
            summary.update({"setup_status": "OK", "candidate_status": "blocked_missing_seed_vector", "missing": ",".join(missing)})
            return summary, trace, []
        base = evaluate(mod, vector)
        if not base["all_finite"]:
            summary.update({"setup_status": "OK", "candidate_status": "blocked_nonfinite_base", "base_error": base["error"]})
            return summary, trace, []

        current = vector.copy()
        current_comp = base
        bounds = D404.bounds_for(mod, len(prior_names))
        eval_count = 1
        accepted = 0
        nonfinite_proposal_count = 0
        for sweep in range(MAX_SWEEPS):
            for idx, name in enumerate(prior_names):
                lower, upper = bounds[idx]
                base_step = D404.local_step(float(current[idx]), lower, upper)
                accepted_this_parameter = False
                for frac in STEP_FRACTIONS:
                    if accepted_this_parameter:
                        break
                    step = base_step * frac
                    best_trial: dict[str, Any] | None = None
                    for direction, sign in [("minus", -1), ("plus", 1)]:
                        if eval_count >= MAX_EVALS:
                            break
                        trial, trial_value, move_status = D404.clipped_perturb(current, idx, sign, step, lower, upper)
                        comp = evaluate(mod, trial)
                        eval_count += 1
                        if not comp["all_finite"]:
                            nonfinite_proposal_count += 1
                        gain = float(comp["lprob"] - current_comp["lprob"]) if comp["all_finite"] else -math.inf
                        row = {
                            "candidate": "d401_v2_forward_rp_qp",
                            "sweep": sweep + 1,
                            "parameter_index": idx,
                            "parameter": name,
                            "is_appendix_l_parameter": name in APPENDIX_L_PARAMS,
                            "direction": direction,
                            "step_fraction": frac,
                            "base_value": float(current[idx]),
                            "trial_value": trial_value,
                            "lprior": comp["lprior"],
                            "llike": comp["llike"],
                            "lprob": comp["lprob"],
                            "gain_vs_current": gain,
                            "all_finite": comp["all_finite"],
                            "move_status": move_status,
                            "accepted": False,
                            "error": comp["error"],
                        }
                        trace.append(row)
                        if comp["all_finite"] and gain > IMPROVEMENT_TOL:
                            if best_trial is None or comp["lprob"] > best_trial["comp"]["lprob"]:
                                best_trial = {"trial": trial, "comp": comp, "row_index": len(trace) - 1}
                    if best_trial is not None:
                        current = best_trial["trial"]
                        current_comp = best_trial["comp"]
                        trace[best_trial["row_index"]]["accepted"] = True
                        accepted += 1
                        accepted_this_parameter = True
                    if eval_count >= MAX_EVALS:
                        break
                if eval_count >= MAX_EVALS:
                    break
            if eval_count >= MAX_EVALS:
                break

        moved = np.abs(current - vector)
        moved_idx = np.where(moved > 1e-12)[0]
        top = sorted([(prior_names[i], float(moved[i])) for i in moved_idx], key=lambda item: item[1], reverse=True)[:20]
        appendix_l_moves = [
            {"parameter": name, "base": float(vector[prior_names.index(name)]), "candidate": float(current[prior_names.index(name)]), "delta": float(current[prior_names.index(name)] - vector[prior_names.index(name)])}
            for name in APPENDIX_L_PARAMS
            if name in prior_names
        ]
        gain = float(current_comp["lprob"] - base["lprob"])
        if current_comp["all_finite"] and gain > IMPROVEMENT_TOL:
            status = "improved_candidate"
        elif current_comp["all_finite"]:
            status = "finite_no_improvement"
        else:
            status = "blocked_nonfinite_final"
        summary.update(
            {
                "setup_status": "OK",
                "candidate_status": status,
                "ndim": len(prior_names),
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                "base_lprior": base["lprior"],
                "base_llike": base["llike"],
                "base_lprob": base["lprob"],
                "candidate_lprior": current_comp["lprior"],
                "candidate_llike": current_comp["llike"],
                "candidate_lprob": current_comp["lprob"],
                "candidate_lprob_gain": gain,
                "candidate_all_finite": current_comp["all_finite"],
                "eval_count": eval_count,
                "accepted_step_count": accepted,
                "nonfinite_proposal_count": nonfinite_proposal_count,
                "moved_parameter_count": int(len(moved_idx)),
                "top_moved_parameters": ";".join(f"{name}:{delta:.8g}" for name, delta in top),
                "appendix_l_moves": ";".join(f"{row['parameter']}:{row['base']:.8g}->{row['candidate']:.8g}" for row in appendix_l_moves),
                "hit_eval_cap": eval_count >= MAX_EVALS,
            }
        )
        json_path, npz_path = save_candidate(prior_names, current, summary)
        summary["candidate_json"] = rel(json_path)
        summary["candidate_npz"] = rel(npz_path)
        summary["candidate_json_sha256"] = sha256(json_path)
        summary["candidate_npz_sha256"] = sha256(npz_path)
        appendix_l_trace = [row for row in trace if row["parameter"] in APPENDIX_L_PARAMS]
        return summary, trace, appendix_l_trace
    except Exception as exc:  # noqa: BLE001
        summary["setup_status"] = "ERROR"
        summary["candidate_status"] = "blocked_exception"
        summary["error"] = f"{type(exc).__name__}: {exc}"
        summary["traceback_tail"] = "\n".join(traceback.format_exc().splitlines()[-80:])
        return summary, trace, []


def determine_verdict(summary: dict[str, Any]) -> tuple[str, str]:
    status = str(summary.get("candidate_status", "unknown"))
    if status == "improved_candidate":
        return (
            "D405_APPENDIX_L_BOUNDED_MODE_CANDIDATE_PASS_D406_NOMINATED",
            "D406 Appendix L bounded curvature/proposal preflight from D405 candidate",
        )
    if status == "finite_no_improvement":
        return (
            "D405_APPENDIX_L_BOUNDED_MODE_CANDIDATE_FINITE_NO_IMPROVEMENT",
            "D406 inspect D404/D405 flat directions and choose repair or curvature preflight",
        )
    return (
        "D405_APPENDIX_L_BOUNDED_MODE_CANDIDATE_BLOCKED",
        "D406 repair D405 candidate-construction blocker before curvature/proposal work",
    )


def build_stop_audit(next_frontier: str) -> list[dict[str, Any]]:
    return [
        {
            "audit_question": "active_goal_final_gates_pass",
            "answer": "no",
            "evidence": "D405 is bounded candidate construction only; final code/report gates are not passed",
        },
        {
            "audit_question": "declared_time_or_budget_frontier_exhausted",
            "answer": "no",
            "evidence": "D405 is a bounded continuation and not a declared time frontier",
        },
        {
            "audit_question": "every_safe_next_frontier_has_true_blocker_certificate",
            "answer": "no",
            "evidence": next_frontier,
        },
        {
            "audit_question": "senior_pi_decision_or_permission_boundary_crossed",
            "answer": "no",
            "evidence": "D406 can at least patch/review a bounded curvature/proposal preflight before posterior/MCMC",
        },
        {
            "audit_question": "environment_prevents_all_independent_safe_work",
            "answer": "no",
            "evidence": "D405 package-local pydsge candidate diagnostic ran or localized a concrete blocker",
        },
    ]


def write_markdown(result: dict[str, Any], summary: dict[str, Any], next_frontier: str) -> None:
    verdict = str(result["verdict"])
    PHASE_RESULT.write_text(
        f"""# D405 Appendix L Bounded Mode-Candidate Result

Date: 2026-07-04 HKT

Verdict:

```text
{verdict}
```

D405 started from the D404 source-preferred Appendix L prior-mean vector and ran
a bounded coordinate search. The output is a candidate vector, not a posterior
mode.

Primary numerical status:

```text
candidate_status = {summary.get("candidate_status")}
base_lprob = {summary.get("base_lprob")}
candidate_lprob = {summary.get("candidate_lprob")}
candidate_lprob_gain = {summary.get("candidate_lprob_gain")}
eval_count = {summary.get("eval_count")}
accepted_step_count = {summary.get("accepted_step_count")}
moved_parameter_count = {summary.get("moved_parameter_count")}
nonfinite_proposal_count = {summary.get("nonfinite_proposal_count")}
hit_eval_cap = {summary.get("hit_eval_cap")}
appendix_l_moves = {summary.get("appendix_l_moves")}
top_moved_parameters = {summary.get("top_moved_parameters")}
```

Primary diagnostics:

```text
run/d405_mode_candidate_summary.tsv
run/d405_coordinate_search_trace.tsv
run/d405_appendix_l_coordinate_trace.tsv
local_outputs/d405_appendix_l_bounded_mode_candidate.json
local_outputs/d405_appendix_l_bounded_mode_candidate.npz
run/d405_stop_audit.tsv
run/d405_appendix_l_bounded_mode_candidate_result.json
```

Next frontier: {next_frontier}.

Stop audit: D405 is not overall BGS committee-submission completion. The active
goal final gates are not passed, and a safe next frontier is named.

Nonclaims: D405 does not establish posterior convergence, a true posterior
mode, Hessian/covariance validity, MCMC readiness, Table L.8 replication,
Figure L.16--L.17 replication, exact author code, paper error, or final BGS
committee-submission completion.
""",
        encoding="utf-8",
    )
    READOUT.write_text(
        f"""# Senior-PI Readout: D405 Appendix L

Verdict: `{verdict}`.

D405 produced a bounded candidate layer for the source-preferred Appendix L
object. This is the right artifact before curvature/proposal or posterior work,
but it remains below publication-grade mode or sampler evidence.

Next scientifically legitimate step: {next_frontier}.

This remains a phase result, not overall BGS goal completion.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D405 Node 001: Bounded Appendix L Mode Candidate

- Node type: bounded coordinate-search candidate artifact.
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
    LOCAL.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D405",
        "objective": "Appendix L bounded mode-candidate construction",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "nonclaims": [
            "no_posterior_convergence",
            "no_true_posterior_mode",
            "no_hessian_covariance_validity",
            "no_mcmc",
            "no_table_l8_replication",
            "no_figure_l16_l17_replication",
            "no_exact_author_code_claim",
            "no_paper_error_claim",
            "no_final_bgs_committee_submission_completion",
        ],
    }
    required = [PLAN, D404_SCRIPT, D404_RESULT, D404_PROBE]
    missing = [path for path in required if not path.exists()]
    if missing:
        next_frontier = "D406 missing-input repair before curvature/proposal work"
        result.update(
            {
                "verdict": "D405_APPENDIX_L_BOUNDED_MODE_CANDIDATE_BLOCKED_MISSING_INPUTS",
                "blocker": "missing_required_inputs",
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
    D404 = load_module(D404_SCRIPT, "d405_d404_runner")

    summary, trace, appendix_l_trace = bounded_search()
    verdict, next_frontier = determine_verdict(summary)
    stop_rows = build_stop_audit(next_frontier)

    summary_fields = [
        "candidate",
        "setup_status",
        "candidate_status",
        "ndim",
        "loaded_rows",
        "base_lprior",
        "base_llike",
        "base_lprob",
        "candidate_lprior",
        "candidate_llike",
        "candidate_lprob",
        "candidate_lprob_gain",
        "candidate_all_finite",
        "eval_count",
        "accepted_step_count",
        "nonfinite_proposal_count",
        "moved_parameter_count",
        "top_moved_parameters",
        "appendix_l_moves",
        "hit_eval_cap",
        "candidate_json",
        "candidate_npz",
        "candidate_json_sha256",
        "candidate_npz_sha256",
        "error",
        "traceback_tail",
    ]
    trace_fields = [
        "candidate",
        "sweep",
        "parameter_index",
        "parameter",
        "is_appendix_l_parameter",
        "direction",
        "step_fraction",
        "base_value",
        "trial_value",
        "lprior",
        "llike",
        "lprob",
        "gain_vs_current",
        "all_finite",
        "move_status",
        "accepted",
        "error",
    ]
    write_tsv(SUMMARY_TSV, [summary], summary_fields)
    write_tsv(TRACE_TSV, trace, trace_fields)
    write_tsv(APPENDIX_L_TRACE_TSV, appendix_l_trace, trace_fields)
    write_tsv(STOP_AUDIT_TSV, stop_rows, ["audit_question", "answer", "evidence"])

    artifact_paths = [
        PLAN,
        D404_SCRIPT,
        D404_RESULT,
        D404_PROBE,
        SUMMARY_TSV,
        TRACE_TSV,
        APPENDIX_L_TRACE_TSV,
        STOP_AUDIT_TSV,
        RESULT_JSON,
        PHASE_RESULT,
        READOUT,
        NODE_CARD,
    ]
    if summary.get("candidate_json"):
        artifact_paths.append(ROOT / str(summary["candidate_json"]))
    if summary.get("candidate_npz"):
        artifact_paths.append(ROOT / str(summary["candidate_npz"]))
    manifest = [
        {
            "artifact": path.name,
            "path": rel(path),
            "exists": path.exists(),
            "sha256": sha256(path) if path.exists() else "",
            "bytes": path.stat().st_size if path.exists() else 0,
        }
        for path in artifact_paths
    ]
    write_tsv(MANIFEST_TSV, manifest, ["artifact", "path", "exists", "sha256", "bytes"])

    result.update(
        {
            "verdict": verdict,
            "summary": summary,
            "summary_table": rel(SUMMARY_TSV),
            "trace_table": rel(TRACE_TSV),
            "appendix_l_trace": rel(APPENDIX_L_TRACE_TSV),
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
    return 0 if summary.get("candidate_status") in {"improved_candidate", "finite_no_improvement"} else 2


if __name__ == "__main__":
    raise SystemExit(main())
