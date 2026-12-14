#!/usr/bin/env python3
"""D313 bounded stationarity repair for Appendix I/J/K warm starts.

This diagnostic uses only D312 finite improving proposal-cloud directions to
repair D310 candidates and then reruns the same deterministic cloud screen. It
is not an optimizer certificate, MCMC, posterior convergence, or replication.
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

PLAN = ROOT / "docs/plans/bgs_d313_appendix_i_j_k_bounded_stationarity_repair_plan_2026_07_02.md"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D310_RESULT = BASE / "bgs_d310_appendix_i_j_k_bounded_mode_candidate_artifacts_2026_07_02/run/d310_appendix_i_j_k_bounded_mode_candidates_result.json"
D312_RESULT = BASE / "bgs_d312_appendix_i_j_k_bounded_proposal_cloud_preflight_2026_07_02/run/d312_appendix_i_j_k_bounded_proposal_cloud_preflight_result.json"
D312_CLOUD = BASE / "bgs_d312_appendix_i_j_k_bounded_proposal_cloud_preflight_2026_07_02/run/d312_proposal_cloud_table.tsv"

RESULT_JSON = RUN / "d313_appendix_i_j_k_bounded_stationarity_repair_result.json"
SUMMARY_TSV = RUN / "d313_stationarity_repair_seed_summary.tsv"
REPAIR_TRACE_TSV = RUN / "d313_stationarity_repair_trace.tsv"
POST_CLOUD_TSV = RUN / "d313_post_repair_proposal_cloud_table.tsv"
ROUTE_TSV = RUN / "d313_appendix_i_j_k_stationarity_repair_route_matrix.tsv"
MANIFEST_TSV = RUN / "d313_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d313_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d313.md"
NODE_CARD = NODE_DIR / "d313_node_001_stationarity_repair.md"

MAX_SWEEPS = 3
MAX_DIRECTIONS_PER_SWEEP = 20
MAX_EVALS_PER_SEED = 120
IMPROVEMENT_TOL = 1e-6
CLOUD_IMPROVEMENT_TOL = 1e-4
FINITE_RATE_PASS = 0.95
IMPROVEMENT_RATE_MAX = 0.20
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
    comp = D309.evaluate_components(mod, vector)
    return {
        "lprior": comp["lprior"],
        "llike": comp["llike"],
        "lprob": comp["lprob"],
        "all_finite": comp["all_finite"],
        "error": comp["error"],
    }


def safe_float(value: str) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return math.nan


def safe_int(value: str) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return -1


def load_candidate(path: Path) -> tuple[list[str], np.ndarray, dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    return [str(name) for name in payload["parameter_names"]], np.asarray(payload["candidate_vector"], dtype=float), dict(payload.get("summary", {}))


def find_seed(seed_name: str) -> dict[str, Any]:
    for seed in D309.SEEDS:
        if seed["seed"] == seed_name:
            return seed
    raise KeyError(f"seed not found in D309.SEEDS: {seed_name}")


def cloud_rows_by_seed() -> dict[str, list[dict[str, str]]]:
    rows: dict[str, list[dict[str, str]]] = {}
    for row in read_tsv(D312_CLOUD):
        rows.setdefault(row["seed"], []).append(row)
    for seed_rows in rows.values():
        seed_rows.sort(key=lambda row: safe_float(row.get("gain_vs_center", "nan")), reverse=True)
    return rows


def candidate_name(seed: str) -> str:
    return "".join(ch if ch.isalnum() or ch in ("_", "-") else "_" for ch in seed)


def save_repaired(seed: str, names: list[str], vector: np.ndarray, summary: dict[str, Any]) -> tuple[Path, Path]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    stem = candidate_name(seed)
    json_path = LOCAL / f"{stem}_stationarity_repaired_candidate.json"
    npz_path = LOCAL / f"{stem}_stationarity_repaired_candidate.npz"
    payload = {
        "seed": seed,
        "parameter_names": names,
        "repaired_vector": [float(x) for x in vector],
        "summary": summary,
        "nonclaims": [
            "not_posterior_mode",
            "not_covariance_matrix",
            "not_mcmc",
            "not_appendix_table_or_figure_replication",
        ],
    }
    json_path.write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    np.savez(npz_path, parameter_names=np.asarray(names, dtype=object), repaired_vector=np.asarray(vector, dtype=float))
    return json_path, npz_path


def deterministic_cloud(mod: Any, center: np.ndarray, names: list[str], direction_rows: list[dict[str, str]], base_lprob: float) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    bounds = D309.bounds_for(mod, len(names))
    by_index_direction: dict[tuple[int, str], dict[str, str]] = {}
    for row in direction_rows:
        by_index_direction[(safe_int(row["parameter_index"]), row["direction"])] = row
    rows: list[dict[str, Any]] = []
    finite_count = 0
    improve_count = 0
    total = 0
    best_gain = -math.inf
    worst_gain = math.inf
    improvers: list[tuple[str, float]] = []
    for idx, name in enumerate(names):
        lower, upper = bounds[idx]
        for direction, sign in [("minus", -1), ("plus", 1)]:
            source = by_index_direction.get((idx, direction))
            if source is None:
                scale = max(1e-5, 0.0025 * max(abs(float(center[idx])), 1.0))
                scale_source = "fallback_missing_d312_row"
            else:
                scale = safe_float(source.get("proposal_scale", "nan"))
                scale_source = source.get("scale_source", "")
                if not math.isfinite(scale) or scale <= 0:
                    scale = max(1e-5, 0.0025 * max(abs(float(center[idx])), 1.0))
                    scale_source = "fallback_bad_d312_scale"
            trial, trial_value, move_status = D309.clipped_perturb(center, idx, sign, float(scale), lower, upper)
            comp = evaluate(mod, trial)
            total += 1
            gain = float(comp["lprob"] - base_lprob) if comp["all_finite"] else math.nan
            if comp["all_finite"]:
                finite_count += 1
                best_gain = max(best_gain, gain)
                worst_gain = min(worst_gain, gain)
                if gain > CLOUD_IMPROVEMENT_TOL:
                    improve_count += 1
                    improvers.append((f"{name}:{direction}", gain))
            rows.append(
                {
                    "parameter_index": idx,
                    "parameter": name,
                    "direction": direction,
                    "center_value": float(center[idx]),
                    "proposal_scale": scale,
                    "scale_source": scale_source,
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
    improvers.sort(key=lambda item: item[1], reverse=True)
    summary = {
        "cloud_point_count": total,
        "finite_cloud_count": finite_count,
        "finite_cloud_rate": finite_count / total if total else 0.0,
        "improving_cloud_count": improve_count,
        "improving_cloud_rate": improve_count / finite_count if finite_count else 1.0,
        "best_cloud_gain": best_gain if math.isfinite(best_gain) else math.nan,
        "worst_cloud_gain": worst_gain if math.isfinite(worst_gain) else math.nan,
        "top_improving_cloud_parameters": ";".join(f"{name}:{gain:.8g}" for name, gain in improvers[:10]),
    }
    return summary, rows


def run_seed(d310_row: dict[str, Any], d312_summary: dict[str, Any], d312_cloud: list[dict[str, str]]) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]:
    seed_name = d310_row["seed"]
    trace_rows: list[dict[str, Any]] = []
    post_cloud_rows: list[dict[str, Any]] = []
    summary: dict[str, Any] = {
        "seed": seed_name,
        "appendix": d310_row.get("appendix", ""),
        "setup_status": "not_run",
        "repair_status": "not_run",
        "error": "",
        "traceback_tail": [],
    }
    try:
        names, vector, candidate_summary = load_candidate(ROOT / d310_row["candidate_json"])
        seed = find_seed(seed_name)
        mod, loaded = D309.setup_model(seed)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if prior_names != names:
            summary.update({"setup_status": "OK", "repair_status": "blocked_parameter_name_mismatch"})
            return summary, trace_rows, post_cloud_rows
        base = evaluate(mod, vector)
        recorded = float(candidate_summary.get("candidate_lprob", math.nan))
        residual = float(base["lprob"] - recorded) if base["all_finite"] and math.isfinite(recorded) else math.nan
        summary.update(
            {
                "setup_status": "OK",
                "ndim": len(names),
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                "base_lprior": base["lprior"],
                "base_llike": base["llike"],
                "base_lprob": base["lprob"],
                "recorded_d310_lprob": recorded,
                "candidate_lprob_residual_abs": abs(residual) if math.isfinite(residual) else math.nan,
                "pre_finite_cloud_rate": d312_summary.get("finite_cloud_rate"),
                "pre_improving_cloud_rate": d312_summary.get("improving_cloud_rate"),
                "pre_best_cloud_gain": d312_summary.get("best_cloud_gain"),
                "base_all_finite": base["all_finite"],
                "base_error": base["error"],
            }
        )
        if not base["all_finite"]:
            summary["repair_status"] = "blocked_nonfinite_base"
            return summary, trace_rows, post_cloud_rows
        if not (math.isfinite(summary["candidate_lprob_residual_abs"]) and summary["candidate_lprob_residual_abs"] <= LPROB_RESIDUAL_TOL):
            summary["repair_status"] = "blocked_lprob_residual"
            return summary, trace_rows, post_cloud_rows

        bounds = D309.bounds_for(mod, len(names))
        current = vector.copy()
        current_comp = base
        accepted = 0
        eval_count = 1
        direction_pool = [row for row in d312_cloud if row.get("all_finite") == "True" and safe_float(row.get("gain_vs_center", "nan")) > CLOUD_IMPROVEMENT_TOL]
        direction_pool.sort(key=lambda row: safe_float(row.get("gain_vs_center", "nan")), reverse=True)
        for sweep in range(MAX_SWEEPS):
            moved_this_sweep = 0
            for row in direction_pool[:MAX_DIRECTIONS_PER_SWEEP]:
                if eval_count >= MAX_EVALS_PER_SEED:
                    break
                idx = safe_int(row["parameter_index"])
                if idx < 0 or idx >= len(names):
                    continue
                sign = -1 if row["direction"] == "minus" else 1
                step = safe_float(row.get("proposal_scale", "nan"))
                if not math.isfinite(step) or step <= 0:
                    continue
                lower, upper = bounds[idx]
                trial, trial_value, move_status = D309.clipped_perturb(current, idx, sign, step, lower, upper)
                comp = evaluate(mod, trial)
                eval_count += 1
                gain = float(comp["lprob"] - current_comp["lprob"]) if comp["all_finite"] else math.nan
                accepted_move = bool(comp["all_finite"] and gain > IMPROVEMENT_TOL)
                trace_rows.append(
                    {
                        "seed": seed_name,
                        "appendix": d310_row.get("appendix", ""),
                        "sweep": sweep + 1,
                        "parameter_index": idx,
                        "parameter": names[idx],
                        "direction": row["direction"],
                        "step": step,
                        "trial_value": trial_value,
                        "previous_lprob": current_comp["lprob"],
                        "trial_lprob": comp["lprob"],
                        "gain_vs_previous": gain,
                        "accepted": accepted_move,
                        "move_status": move_status,
                        "error": comp["error"],
                    }
                )
                if accepted_move:
                    current = trial
                    current_comp = comp
                    accepted += 1
                    moved_this_sweep += 1
            if moved_this_sweep == 0 or eval_count >= MAX_EVALS_PER_SEED:
                break

        post_summary, post_rows = deterministic_cloud(mod, current, names, d312_cloud, float(current_comp["lprob"]))
        for row in post_rows:
            row["seed"] = seed_name
            row["appendix"] = d310_row.get("appendix", "")
        post_cloud_rows.extend(post_rows)
        moved = np.abs(current - vector)
        moved_idx = np.where(moved > 1e-12)[0]
        top_moved = sorted([(names[i], float(moved[i])) for i in moved_idx], key=lambda item: item[1], reverse=True)[:10]
        repaired_gain = float(current_comp["lprob"] - base["lprob"])
        finite_ok = post_summary["finite_cloud_rate"] >= FINITE_RATE_PASS
        stationarity_ok = post_summary["improving_cloud_rate"] < IMPROVEMENT_RATE_MAX
        if current_comp["all_finite"] and repaired_gain >= -IMPROVEMENT_TOL and finite_ok and stationarity_ok:
            status = "stationarity_repair_pass"
        elif current_comp["all_finite"] and repaired_gain >= -IMPROVEMENT_TOL and finite_ok:
            status = "stationarity_repair_partial_warning"
        elif current_comp["all_finite"] and repaired_gain >= -IMPROVEMENT_TOL:
            status = "stationarity_repair_partial_finite_candidate"
        else:
            status = "stationarity_repair_blocked"
        summary.update(
            {
                "repair_status": status,
                "repaired_lprior": current_comp["lprior"],
                "repaired_llike": current_comp["llike"],
                "repaired_lprob": current_comp["lprob"],
                "repaired_lprob_gain": repaired_gain,
                "repaired_all_finite": current_comp["all_finite"],
                "eval_count": eval_count,
                "accepted_repair_count": accepted,
                "moved_parameter_count": int(len(moved_idx)),
                "top_moved_parameters": ";".join(f"{name}:{delta:.8g}" for name, delta in top_moved),
                "hit_eval_cap": eval_count >= MAX_EVALS_PER_SEED,
                "post_finite_cloud_count": post_summary["finite_cloud_count"],
                "post_cloud_point_count": post_summary["cloud_point_count"],
                "post_finite_cloud_rate": post_summary["finite_cloud_rate"],
                "post_improving_cloud_count": post_summary["improving_cloud_count"],
                "post_improving_cloud_rate": post_summary["improving_cloud_rate"],
                "post_best_cloud_gain": post_summary["best_cloud_gain"],
                "post_worst_cloud_gain": post_summary["worst_cloud_gain"],
                "post_top_improving_cloud_parameters": post_summary["top_improving_cloud_parameters"],
            }
        )
        json_path, npz_path = save_repaired(seed_name, names, current, summary)
        summary["repaired_json"] = rel(json_path)
        summary["repaired_npz"] = rel(npz_path)
        summary["repaired_json_sha256"] = sha256(json_path)
        summary["repaired_npz_sha256"] = sha256(npz_path)
    except Exception as exc:  # noqa: BLE001
        summary["setup_status"] = "ERROR"
        summary["repair_status"] = "blocked_exception"
        summary["error"] = f"{type(exc).__name__}: {exc}"
        summary["traceback_tail"] = traceback.format_exc().splitlines()[-80:]
    return summary, trace_rows, post_cloud_rows


def build_route_rows(summaries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    routes: list[dict[str, Any]] = []
    for row in summaries:
        status = row.get("repair_status", "unknown")
        if status == "stationarity_repair_pass":
            effect = "repaired warm start can nominate a later bounded sampler-smoke plan"
        elif status.startswith("stationarity_repair_partial"):
            effect = "repair improves the candidate but preserves a pre-sampler stationarity warning"
        else:
            effect = "preserve exact stationarity blocker before sampler frontier"
        routes.append(
            {
                "gate": row["seed"],
                "status": status,
                "evidence": (
                    f"gain={row.get('repaired_lprob_gain')} accepted={row.get('accepted_repair_count')} "
                    f"evals={row.get('eval_count')} post_finite={row.get('post_finite_cloud_count')}/{row.get('post_cloud_point_count')} "
                    f"post_improve_rate={row.get('post_improving_cloud_rate')} "
                    f"post_best_gain={row.get('post_best_cloud_gain')} top_remaining={row.get('post_top_improving_cloud_parameters', '')}"
                ),
                "committee_effect": effect,
                "nonclaim": "bounded stationarity repair only; not certified mode, covariance, sampler, table, or figure replication",
                "next_action": "if pass, stage bounded sampler-smoke plan; if partial, continue source-bounded stationarity repair or record blocker",
            }
        )
    return routes


def write_markdown(verdict: str, summaries: list[dict[str, Any]], routes: list[dict[str, Any]]) -> None:
    summary_lines = "\n".join(
        f"- `{row['seed']}`: `{row.get('repair_status')}`, lprob gain `{row.get('repaired_lprob_gain')}`, accepted repairs `{row.get('accepted_repair_count')}`, post-cloud improving rate `{row.get('post_improving_cloud_rate')}`, post best gain `{row.get('post_best_cloud_gain')}`."
        for row in summaries
    )
    route_lines = "\n".join(
        f"| {row['gate']} | {row['status']} | {row['evidence']} | {row['committee_effect']} | {row['nonclaim']} |"
        for row in routes
    )
    PHASE_RESULT.write_text(
        f"""# D313 Phase Result: Appendix I/J/K Bounded Stationarity Repair

Date: 2026-07-02

Verdict: `{verdict}`

D313 responds to the D312 proposal-cloud stationarity warnings. It uses only
D312 finite improving directions, accepts only finite lprob-improving moves,
and reruns the deterministic cloud screen. This remains below posterior mode,
covariance, MCMC, and appendix replication.

## Seed Results

{summary_lines}

## Route Matrix

| seed | status | evidence | committee effect | nonclaim |
| --- | --- | --- | --- | --- |
{route_lines}
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D313 Stationarity Repair

D313 verdict: `{verdict}`.

The useful distinction is whether D312's finite proposal-scale layer becomes
sampler-smoke-ready after bounded stationarity repair. A pass still would not
be posterior evidence; it would only authorize a later bounded sampler smoke
plan. A partial result means the candidates improved but still need more
stationarity work before MCMC.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D313 Node 001: Stationarity Repair

- Node type: bounded D312-direction candidate repair and post-repair cloud test.
- Verdict: `{verdict}`.
- Inputs: D310 candidates, D312 proposal-cloud table, D309 setup path.
- Nonclaim: no posterior mode, covariance, MCMC, appendix table, appendix
  figure, OBC validation, structural effect-size, or paper-error claim.
""",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D313",
        "objective": "Appendix I/J/K bounded stationarity repair from D312 warnings",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "max_sweeps": MAX_SWEEPS,
        "max_directions_per_sweep": MAX_DIRECTIONS_PER_SWEEP,
        "max_evals_per_seed": MAX_EVALS_PER_SEED,
        "nonclaims": [
            "no_posterior_mode",
            "no_covariance_matrix_certificate",
            "no_mcmc",
            "no_appendix_table_or_figure_replication",
            "no_obc_validation",
            "no_paper_error_claim",
        ],
    }
    missing = [path for path in [PLAN, D309_SCRIPT, D310_RESULT, D312_RESULT, D312_CLOUD] if not path.exists()]
    if missing:
        result.update({"verdict": "D313_APPENDIX_I_J_K_STATIONARITY_REPAIR_BLOCKED", "missing": [rel(path) for path in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1
    d310 = json.loads(D310_RESULT.read_text(encoding="utf-8"))
    d312 = json.loads(D312_RESULT.read_text(encoding="utf-8"))
    if d310.get("verdict") != "D310_APPENDIX_I_J_K_BOUNDED_MODE_CANDIDATES_PASS" or d312.get("verdict") != "D312_APPENDIX_I_J_K_PROPOSAL_CLOUD_PREFLIGHT_PARTIAL":
        result.update(
            {
                "verdict": "D313_APPENDIX_I_J_K_STATIONARITY_REPAIR_BLOCKED",
                "blocker": "required_predecessor_state_not_met",
                "d310_verdict": d310.get("verdict"),
                "d312_verdict": d312.get("verdict"),
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1

    global D309
    D309 = load_module(D309_SCRIPT, "d313_d309")
    cloud_by_seed = cloud_rows_by_seed()
    d312_summaries = {row["seed"]: row for row in d312.get("summaries", [])}

    summaries: list[dict[str, Any]] = []
    traces: list[dict[str, Any]] = []
    post_cloud_rows: list[dict[str, Any]] = []
    for row in d310["summaries"]:
        summary, trace, post_cloud = run_seed(row, d312_summaries.get(row["seed"], {}), cloud_by_seed.get(row["seed"], []))
        summaries.append(summary)
        traces.extend(trace)
        post_cloud_rows.extend(post_cloud)
    routes = build_route_rows(summaries)
    pass_count = sum(1 for row in summaries if row.get("repair_status") == "stationarity_repair_pass")
    partial_count = sum(1 for row in summaries if str(row.get("repair_status", "")).startswith("stationarity_repair_partial"))
    if pass_count == len(summaries):
        verdict = "D313_APPENDIX_I_J_K_STATIONARITY_REPAIR_PASS"
    elif pass_count or partial_count:
        verdict = "D313_APPENDIX_I_J_K_STATIONARITY_REPAIR_PARTIAL"
    else:
        verdict = "D313_APPENDIX_I_J_K_STATIONARITY_REPAIR_BLOCKED"

    write_tsv(
        SUMMARY_TSV,
        summaries,
        [
            "seed",
            "appendix",
            "setup_status",
            "repair_status",
            "ndim",
            "loaded_rows",
            "base_lprob",
            "recorded_d310_lprob",
            "candidate_lprob_residual_abs",
            "pre_finite_cloud_rate",
            "pre_improving_cloud_rate",
            "pre_best_cloud_gain",
            "repaired_lprior",
            "repaired_llike",
            "repaired_lprob",
            "repaired_lprob_gain",
            "repaired_all_finite",
            "eval_count",
            "accepted_repair_count",
            "moved_parameter_count",
            "top_moved_parameters",
            "hit_eval_cap",
            "post_finite_cloud_count",
            "post_cloud_point_count",
            "post_finite_cloud_rate",
            "post_improving_cloud_count",
            "post_improving_cloud_rate",
            "post_best_cloud_gain",
            "post_worst_cloud_gain",
            "post_top_improving_cloud_parameters",
            "repaired_json",
            "repaired_npz",
            "repaired_json_sha256",
            "repaired_npz_sha256",
            "error",
            "base_error",
        ],
    )
    write_tsv(
        REPAIR_TRACE_TSV,
        traces,
        [
            "seed",
            "appendix",
            "sweep",
            "parameter_index",
            "parameter",
            "direction",
            "step",
            "trial_value",
            "previous_lprob",
            "trial_lprob",
            "gain_vs_previous",
            "accepted",
            "move_status",
            "error",
        ],
    )
    write_tsv(
        POST_CLOUD_TSV,
        post_cloud_rows,
        [
            "seed",
            "appendix",
            "parameter_index",
            "parameter",
            "direction",
            "center_value",
            "proposal_scale",
            "scale_source",
            "trial_value",
            "lprior",
            "llike",
            "lprob",
            "gain_vs_center",
            "all_finite",
            "move_status",
            "error",
        ],
    )
    write_tsv(ROUTE_TSV, routes, ["gate", "status", "evidence", "committee_effect", "nonclaim", "next_action"])
    write_markdown(verdict, summaries, routes)

    artifacts = [PLAN, D309_SCRIPT, D310_RESULT, D312_RESULT, D312_CLOUD, SUMMARY_TSV, REPAIR_TRACE_TSV, POST_CLOUD_TSV, ROUTE_TSV, PHASE_RESULT, SENIOR_READOUT, NODE_CARD]
    artifacts.extend(Path(row["repaired_json"]) for row in summaries if row.get("repaired_json"))
    artifacts.extend(Path(row["repaired_npz"]) for row in summaries if row.get("repaired_npz"))
    manifest = [
        {"artifact": path.name, "path": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else "", "bytes": path.stat().st_size if path.exists() else 0}
        for path in artifacts
    ]
    write_tsv(MANIFEST_TSV, manifest, ["artifact", "path", "exists", "sha256", "bytes"])
    result.update(
        {
            "verdict": verdict,
            "seed_count": len(summaries),
            "pass_count": pass_count,
            "partial_count": partial_count,
            "summaries": summaries,
            "summary_table": rel(SUMMARY_TSV),
            "repair_trace": rel(REPAIR_TRACE_TSV),
            "post_cloud_table": rel(POST_CLOUD_TSV),
            "route_matrix": rel(ROUTE_TSV),
            "artifact_manifest": rel(MANIFEST_TSV),
            "phase_result": rel(PHASE_RESULT),
            "senior_readout": rel(SENIOR_READOUT),
            "wall_time_seconds": round(time.time() - started, 6),
        }
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0 if pass_count or partial_count else 2


if __name__ == "__main__":
    raise SystemExit(main())
