#!/usr/bin/env python3
"""D310 bounded Appendix I/J/K mode-candidate artifacts.

This diagnostic starts from D309 finite local mode-ready seeds and runs a
small transparent coordinate search. It produces candidate vectors only; it
does not certify a posterior mode, run MCMC, or replicate appendix tables.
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
import pandas as pd


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_outputs"
NODE_DIR = PKG / "node_cards"

PLAN = ROOT / "docs/plans/bgs_d310_appendix_i_j_k_bounded_mode_candidate_artifacts_plan_2026_07_02.md"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D309_RESULT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_result.json"

RESULT_JSON = RUN / "d310_appendix_i_j_k_bounded_mode_candidates_result.json"
SUMMARY_TSV = RUN / "d310_mode_candidate_summary.tsv"
TRACE_TSV = RUN / "d310_coordinate_search_trace.tsv"
ROUTE_TSV = RUN / "d310_appendix_i_j_k_candidate_route_matrix.tsv"
MANIFEST_TSV = RUN / "d310_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d310_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d310.md"
NODE_CARD = NODE_DIR / "d310_node_001_bounded_mode_candidates.md"

MAX_SWEEPS = 2
MAX_EVALS_PER_SEED = 260
STEP_FRACTIONS = [1.0, 0.5]
IMPROVEMENT_TOL = 1e-6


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


def candidate_name(seed: str) -> str:
    safe = "".join(ch if ch.isalnum() or ch in ("_", "-") else "_" for ch in seed)
    return safe


def evaluate(mod: Any, vector: np.ndarray) -> dict[str, Any]:
    comp = D309.evaluate_components(mod, vector)
    return {
        "lprior": comp["lprior"],
        "llike": comp["llike"],
        "lprob": comp["lprob"],
        "all_finite": comp["all_finite"],
        "error": comp["error"],
    }


def save_candidate(seed: str, names: list[str], vector: np.ndarray, summary: dict[str, Any]) -> tuple[Path, Path]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    stem = candidate_name(seed)
    json_path = LOCAL / f"{stem}_bounded_mode_candidate.json"
    npz_path = LOCAL / f"{stem}_bounded_mode_candidate.npz"
    payload = {
        "seed": seed,
        "parameter_names": names,
        "candidate_vector": [float(x) for x in vector],
        "summary": summary,
        "nonclaims": [
            "not_posterior_mode",
            "not_hessian_or_covariance",
            "not_appendix_table_or_figure_replication",
            "not_mcmc",
        ],
    }
    json_path.write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    np.savez(npz_path, parameter_names=np.asarray(names, dtype=object), candidate_vector=np.asarray(vector, dtype=float))
    return json_path, npz_path


def bounded_search(seed: dict[str, Any]) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    trace: list[dict[str, Any]] = []
    summary: dict[str, Any] = {
        "seed": seed["seed"],
        "appendix": seed["appendix"],
        "setup_status": "not_run",
        "candidate_status": "not_run",
        "error": "",
        "traceback_tail": [],
    }
    try:
        mod, loaded = D309.setup_model(seed)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        vector, missing = D309.build_test_vector(seed["yaml"], prior_names)
        if missing or not np.isfinite(vector).all():
            summary.update({"setup_status": "OK", "candidate_status": "blocked_missing_seed_vector", "missing": ",".join(missing)})
            return summary, trace
        base = evaluate(mod, vector)
        if not base["all_finite"]:
            summary.update({"setup_status": "OK", "candidate_status": "blocked_nonfinite_base", "base_error": base["error"]})
            return summary, trace
        current = vector.copy()
        current_comp = base
        bounds = D309.bounds_for(mod, len(prior_names))
        eval_count = 1
        accepted = 0
        for sweep in range(MAX_SWEEPS):
            for idx, name in enumerate(prior_names):
                lower, upper = bounds[idx]
                base_step = D309.local_step(float(current[idx]), lower, upper)
                accepted_this_parameter = False
                for frac in STEP_FRACTIONS:
                    if accepted_this_parameter:
                        break
                    step = base_step * frac
                    best_trial: dict[str, Any] | None = None
                    for direction, sign in [("minus", -1), ("plus", 1)]:
                        if eval_count >= MAX_EVALS_PER_SEED:
                            break
                        trial, trial_value, move_status = D309.clipped_perturb(current, idx, sign, step, lower, upper)
                        comp = evaluate(mod, trial)
                        eval_count += 1
                        gain = float(comp["lprob"] - current_comp["lprob"]) if comp["all_finite"] else -math.inf
                        row = {
                            "seed": seed["seed"],
                            "appendix": seed["appendix"],
                            "sweep": sweep + 1,
                            "parameter_index": idx,
                            "parameter": name,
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
                    if eval_count >= MAX_EVALS_PER_SEED:
                        break
                if eval_count >= MAX_EVALS_PER_SEED:
                    break
            if eval_count >= MAX_EVALS_PER_SEED:
                break

        moved = np.abs(current - vector)
        moved_idx = np.where(moved > 1e-12)[0]
        top = sorted([(prior_names[i], float(moved[i])) for i in moved_idx], key=lambda item: item[1], reverse=True)[:10]
        gain = float(current_comp["lprob"] - base["lprob"])
        status = "improved_candidate" if current_comp["all_finite"] and gain > IMPROVEMENT_TOL else "finite_no_improvement" if current_comp["all_finite"] else "blocked_nonfinite_final"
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
                "moved_parameter_count": int(len(moved_idx)),
                "top_moved_parameters": ";".join(f"{name}:{delta:.8g}" for name, delta in top),
                "hit_eval_cap": eval_count >= MAX_EVALS_PER_SEED,
            }
        )
        json_path, npz_path = save_candidate(seed["seed"], prior_names, current, summary)
        summary["candidate_json"] = rel(json_path)
        summary["candidate_npz"] = rel(npz_path)
        summary["candidate_json_sha256"] = sha256(json_path)
        summary["candidate_npz_sha256"] = sha256(npz_path)
    except Exception as exc:  # noqa: BLE001
        summary["setup_status"] = "ERROR"
        summary["candidate_status"] = "blocked_exception"
        summary["error"] = f"{type(exc).__name__}: {exc}"
        summary["traceback_tail"] = traceback.format_exc().splitlines()[-80:]
    return summary, trace


def build_route_rows(summaries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows = []
    for row in summaries:
        rows.append(
            {
                "gate": row["seed"],
                "status": row.get("candidate_status", "unknown"),
                "evidence": (
                    f"base={row.get('base_lprob')} candidate={row.get('candidate_lprob')} "
                    f"gain={row.get('candidate_lprob_gain')} evals={row.get('eval_count')} "
                    f"accepted={row.get('accepted_step_count')} moved={row.get('moved_parameter_count')} "
                    f"error={row.get('error', '')}"
                ),
                "nonclaim": "bounded candidate only; not posterior mode, convergence, table, or figure replication",
                "next_action": "if committee needs appendix output, run a separate bounded posterior/mode/Hessian plan from this candidate",
            }
        )
    return rows


def write_markdown(verdict: str, summaries: list[dict[str, Any]], routes: list[dict[str, Any]]) -> None:
    summary_lines = "\n".join(
        f"- `{row['seed']}`: `{row.get('candidate_status')}`, lprob gain `{row.get('candidate_lprob_gain')}`, evals `{row.get('eval_count')}`, accepted steps `{row.get('accepted_step_count')}`."
        for row in summaries
    )
    route_lines = "\n".join(
        f"| {row['gate']} | {row['status']} | {row['evidence']} | {row['nonclaim']} |"
        for row in routes
    )
    PHASE_RESULT.write_text(
        f"""# D310 Phase Result: Appendix I/J/K Bounded Mode Candidates

Date: 2026-07-02

Verdict: `{verdict}`

D310 starts from the D309 mode-ready seeds and runs a transparent bounded
coordinate search. The output is a set of candidate vectors and objective
improvement diagnostics. These candidates are useful starting points for a
future appendix posterior or table-replication plan, but they are not posterior
modes and they do not certify convergence.

## Candidate Results

{summary_lines}

## Route Matrix

| seed | status | evidence | nonclaim |
| --- | --- | --- | --- |
{route_lines}
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D310 Appendix I/J/K Mode Candidates

D310 verdict: `{verdict}`.

The result is a bounded candidate artifact layer. If a seed improved, it now has
a concrete candidate vector and trace. This is the right next artifact before a
posterior/Hessian/table frontier, but it remains below publication-grade mode
or posterior evidence.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D310 Node 001: Bounded Mode Candidates

- Node type: bounded coordinate-search candidate artifact.
- Verdict: `{verdict}`.
- Nonclaim: no posterior mode, Hessian, covariance, MCMC, table, figure, OBC,
  structural effect-size, or paper-error claim.
""",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D310",
        "objective": "Appendix I/J/K bounded mode-candidate artifacts",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "max_sweeps": MAX_SWEEPS,
        "max_evals_per_seed": MAX_EVALS_PER_SEED,
        "nonclaims": [
            "no_posterior_mode",
            "no_hessian_or_covariance_certificate",
            "no_mcmc",
            "no_appendix_table_or_figure_replication",
            "no_obc_validation",
            "no_paper_error_claim",
        ],
    }
    missing = [path for path in [PLAN, D309_SCRIPT, D309_RESULT] if not path.exists()]
    if missing:
        result.update({"verdict": "D310_APPENDIX_I_J_K_BOUNDED_MODE_CANDIDATES_BLOCKED", "missing": [rel(path) for path in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1
    d309_result = json.loads(D309_RESULT.read_text(encoding="utf-8"))
    if d309_result.get("verdict") != "D309_APPENDIX_I_J_K_MODE_READINESS_PASS":
        result.update({"verdict": "D310_APPENDIX_I_J_K_BOUNDED_MODE_CANDIDATES_BLOCKED", "blocker": "d309_not_pass", "d309_verdict": d309_result.get("verdict")})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1

    global D309
    D309 = load_module(D309_SCRIPT, "d310_d309")

    summaries: list[dict[str, Any]] = []
    traces: list[dict[str, Any]] = []
    for seed in D309.SEEDS:
        summary, trace = bounded_search(seed)
        summaries.append(summary)
        traces.extend(trace)
    routes = build_route_rows(summaries)
    improved_count = sum(1 for row in summaries if row.get("candidate_status") == "improved_candidate")
    finite_count = sum(1 for row in summaries if row.get("candidate_status") in {"improved_candidate", "finite_no_improvement"})
    if improved_count == len(summaries):
        verdict = "D310_APPENDIX_I_J_K_BOUNDED_MODE_CANDIDATES_PASS"
    elif finite_count > 0:
        verdict = "D310_APPENDIX_I_J_K_BOUNDED_MODE_CANDIDATES_PARTIAL"
    else:
        verdict = "D310_APPENDIX_I_J_K_BOUNDED_MODE_CANDIDATES_BLOCKED"

    write_tsv(
        SUMMARY_TSV,
        summaries,
        [
            "seed",
            "appendix",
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
            "moved_parameter_count",
            "top_moved_parameters",
            "hit_eval_cap",
            "candidate_json",
            "candidate_npz",
            "candidate_json_sha256",
            "candidate_npz_sha256",
            "error",
        ],
    )
    write_tsv(
        TRACE_TSV,
        traces,
        [
            "seed",
            "appendix",
            "sweep",
            "parameter_index",
            "parameter",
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
        ],
    )
    write_tsv(ROUTE_TSV, routes, ["gate", "status", "evidence", "nonclaim", "next_action"])
    write_markdown(verdict, summaries, routes)

    artifacts = [PLAN, D309_RESULT, D309_SCRIPT, SUMMARY_TSV, TRACE_TSV, ROUTE_TSV, PHASE_RESULT, SENIOR_READOUT, NODE_CARD]
    artifacts.extend(Path(row["candidate_json"]) for row in summaries if row.get("candidate_json"))
    artifacts.extend(Path(row["candidate_npz"]) for row in summaries if row.get("candidate_npz"))
    manifest = [
        {"artifact": path.name, "path": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else "", "bytes": path.stat().st_size if path.exists() else 0}
        for path in artifacts
    ]
    write_tsv(MANIFEST_TSV, manifest, ["artifact", "path", "exists", "sha256", "bytes"])
    result.update(
        {
            "verdict": verdict,
            "improved_count": improved_count,
            "finite_count": finite_count,
            "seed_count": len(summaries),
            "summaries": summaries,
            "summary_table": rel(SUMMARY_TSV),
            "trace_table": rel(TRACE_TSV),
            "route_matrix": rel(ROUTE_TSV),
            "artifact_manifest": rel(MANIFEST_TSV),
            "phase_result": rel(PHASE_RESULT),
            "senior_readout": rel(SENIOR_READOUT),
            "wall_time_seconds": round(time.time() - started, 6),
        }
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0 if finite_count else 2


if __name__ == "__main__":
    raise SystemExit(main())
