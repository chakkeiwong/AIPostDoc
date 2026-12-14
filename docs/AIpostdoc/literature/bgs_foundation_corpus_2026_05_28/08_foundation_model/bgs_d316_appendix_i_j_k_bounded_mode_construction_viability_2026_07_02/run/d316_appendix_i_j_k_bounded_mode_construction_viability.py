#!/usr/bin/env python3
"""D316 bounded mode-construction viability ladder for Appendix I/J/K.

This diagnostic starts from D315 refined candidates and asks whether a bounded
deterministic cloud/retry ladder can clear the pre-sampler stationarity screen.
It is not an unbounded optimizer, posterior mode certificate, covariance
certificate, sampler, or appendix replication run.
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

PLAN = ROOT / "docs/plans/bgs_d316_appendix_i_j_k_bounded_mode_construction_viability_plan_2026_07_02.md"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D315_RESULT = BASE / "bgs_d315_appendix_i_j_k_profile_directed_refinement_2026_07_02/run/d315_appendix_i_j_k_profile_directed_refinement_result.json"
D315_POST_CLOUD = BASE / "bgs_d315_appendix_i_j_k_profile_directed_refinement_2026_07_02/run/d315_post_refinement_cloud_table.tsv"

RESULT_JSON = RUN / "d316_appendix_i_j_k_bounded_mode_construction_viability_result.json"
SUMMARY_TSV = RUN / "d316_mode_construction_seed_summary.tsv"
TRACE_TSV = RUN / "d316_mode_construction_trace.tsv"
ROUND_TSV = RUN / "d316_mode_construction_round_summary.tsv"
FINAL_CLOUD_TSV = RUN / "d316_final_cloud_table.tsv"
ROUTE_TSV = RUN / "d316_appendix_i_j_k_mode_construction_route_matrix.tsv"
MANIFEST_TSV = RUN / "d316_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d316_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d316.md"
NODE_CARD = NODE_DIR / "d316_node_001_mode_construction_viability.md"

MAX_ROUNDS = 6
TOP_DIRECTIONS_PER_ROUND = 16
STEP_MULTIPLIERS = [1.0, 0.5, 0.25, 0.125]
MAX_EVALS_PER_SEED = 500
IMPROVEMENT_TOL = 1e-6
CLOUD_IMPROVEMENT_TOL = 1e-4
FINITE_RATE_PASS = 0.95
IMPROVEMENT_RATE_PASS = 0.20
BEST_GAIN_PASS = 1.0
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


def safe_float(value: Any) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return math.nan


def safe_int(value: Any) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return -1


def candidate_name(seed: str) -> str:
    return "".join(ch if ch.isalnum() or ch in ("_", "-") else "_" for ch in seed)


def evaluate(mod: Any, vector: np.ndarray) -> dict[str, Any]:
    comp = D309.evaluate_components(mod, vector)
    return {
        "lprior": comp["lprior"],
        "llike": comp["llike"],
        "lprob": comp["lprob"],
        "all_finite": comp["all_finite"],
        "error": comp["error"],
    }


def load_refined(path: Path) -> tuple[list[str], np.ndarray, dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    return [str(name) for name in payload["parameter_names"]], np.asarray(payload["refined_vector"], dtype=float), dict(payload.get("summary", {}))


def find_seed(seed_name: str) -> dict[str, Any]:
    for seed in D309.SEEDS:
        if seed["seed"] == seed_name:
            return seed
    raise KeyError(f"seed not found in D309.SEEDS: {seed_name}")


def post_cloud_rows_by_seed() -> dict[str, list[dict[str, str]]]:
    rows: dict[str, list[dict[str, str]]] = {}
    for row in read_tsv(D315_POST_CLOUD):
        rows.setdefault(row["seed"], []).append(row)
    return rows


def scale_lookup(seed_rows: list[dict[str, str]]) -> dict[tuple[int, str], dict[str, str]]:
    lookup: dict[tuple[int, str], dict[str, str]] = {}
    for row in seed_rows:
        idx = safe_int(row.get("parameter_index"))
        direction = row.get("direction", "")
        if idx >= 0 and direction in {"minus", "plus"}:
            lookup[(idx, direction)] = row
    return lookup


def deterministic_cloud(
    mod: Any,
    center: np.ndarray,
    names: list[str],
    seed_cloud_rows: list[dict[str, str]],
    base_lprob: float,
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    bounds = D309.bounds_for(mod, len(names))
    lookup = scale_lookup(seed_cloud_rows)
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
            source = lookup.get((idx, direction))
            if source is None:
                scale = max(1e-5, 0.0025 * max(abs(float(center[idx])), 1.0))
                scale_source = "fallback_missing_d315_row"
            else:
                scale = safe_float(source.get("proposal_scale", "nan"))
                scale_source = source.get("scale_source", "")
                if not math.isfinite(scale) or scale <= 0:
                    scale = max(1e-5, 0.0025 * max(abs(float(center[idx])), 1.0))
                    scale_source = "fallback_bad_d315_scale"
            trial, trial_value, move_status = D309.clipped_perturb(center, idx, sign, scale, lower, upper)
            comp = evaluate(mod, trial)
            total += 1
            gain = float(comp["lprob"] - base_lprob) if comp["all_finite"] else math.nan
            if comp["all_finite"]:
                finite_count += 1
                best_gain = max(best_gain, gain)
                worst_gain = min(worst_gain, gain)
                if gain > CLOUD_IMPROVEMENT_TOL:
                    improve_count += 1
                    improvers.append((f"{idx}:{name}:{direction}", gain))
            rows.append(
                {
                    "parameter_index": idx,
                    "parameter": name,
                    "direction": direction,
                    "sign": sign,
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


def cloud_pass(summary: dict[str, Any]) -> bool:
    return bool(
        summary.get("finite_cloud_rate", 0.0) >= FINITE_RATE_PASS
        and summary.get("improving_cloud_rate", 1.0) < IMPROVEMENT_RATE_PASS
        and summary.get("best_cloud_gain", math.inf) < BEST_GAIN_PASS
    )


def save_candidate(seed: str, names: list[str], vector: np.ndarray, summary: dict[str, Any]) -> tuple[Path, Path]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    stem = candidate_name(seed)
    json_path = LOCAL / f"{stem}_bounded_mode_construction_candidate.json"
    npz_path = LOCAL / f"{stem}_bounded_mode_construction_candidate.npz"
    payload = {
        "seed": seed,
        "parameter_names": names,
        "candidate_vector": [float(x) for x in vector],
        "summary": summary,
        "nonclaims": [
            "not_certified_posterior_mode",
            "not_covariance_matrix",
            "not_mcmc",
            "not_appendix_table_or_figure_replication",
        ],
    }
    json_path.write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    np.savez(npz_path, parameter_names=np.asarray(names, dtype=object), candidate_vector=np.asarray(vector, dtype=float))
    return json_path, npz_path


def run_seed(d315_row: dict[str, Any], seed_cloud_rows: list[dict[str, str]]) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    seed_name = d315_row["seed"]
    trace_rows: list[dict[str, Any]] = []
    round_rows: list[dict[str, Any]] = []
    final_cloud_rows: list[dict[str, Any]] = []
    summary: dict[str, Any] = {
        "seed": seed_name,
        "appendix": d315_row.get("appendix", ""),
        "setup_status": "not_run",
        "mode_construction_status": "not_run",
        "error": "",
        "traceback_tail": [],
    }
    try:
        names, vector, refined_summary = load_refined(ROOT / d315_row["refined_json"])
        seed = find_seed(seed_name)
        mod, loaded = D309.setup_model(seed)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if prior_names != names:
            summary.update({"setup_status": "OK", "mode_construction_status": "blocked_parameter_name_mismatch"})
            return summary, trace_rows, round_rows, final_cloud_rows
        base = evaluate(mod, vector)
        recorded = float(refined_summary.get("refined_lprob", math.nan))
        residual = float(base["lprob"] - recorded) if base["all_finite"] and math.isfinite(recorded) else math.nan
        summary.update(
            {
                "setup_status": "OK",
                "ndim": len(names),
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                "base_lprior": base["lprior"],
                "base_llike": base["llike"],
                "base_lprob": base["lprob"],
                "recorded_d315_lprob": recorded,
                "base_lprob_residual_abs": abs(residual) if math.isfinite(residual) else math.nan,
                "base_all_finite": base["all_finite"],
                "base_error": base["error"],
                "d315_refined_lprob_gain": refined_summary.get("refined_lprob_gain", math.nan),
                "d315_post_improving_cloud_rate": refined_summary.get("post_improving_cloud_rate", math.nan),
                "d315_post_best_cloud_gain": refined_summary.get("post_best_cloud_gain", math.nan),
            }
        )
        if not base["all_finite"]:
            summary["mode_construction_status"] = "blocked_nonfinite_base"
            return summary, trace_rows, round_rows, final_cloud_rows
        if not (math.isfinite(summary["base_lprob_residual_abs"]) and summary["base_lprob_residual_abs"] <= LPROB_RESIDUAL_TOL):
            summary["mode_construction_status"] = "blocked_lprob_residual"
            return summary, trace_rows, round_rows, final_cloud_rows

        bounds = D309.bounds_for(mod, len(names))
        current = vector.copy()
        current_comp = base
        eval_count = 1
        accepted = 0
        total_gain = 0.0
        last_cloud_summary: dict[str, Any] = {}
        last_cloud_rows: list[dict[str, Any]] = []
        stop_reason = "max_rounds_exhausted"
        for round_no in range(1, MAX_ROUNDS + 1):
            cloud_summary, cloud_rows = deterministic_cloud(mod, current, names, seed_cloud_rows, float(current_comp["lprob"]))
            last_cloud_summary = cloud_summary
            last_cloud_rows = cloud_rows
            round_rows.append(
                {
                    "seed": seed_name,
                    "appendix": d315_row.get("appendix", ""),
                    "round": round_no,
                    "pre_round_lprob": current_comp["lprob"],
                    "pre_finite_cloud_rate": cloud_summary["finite_cloud_rate"],
                    "pre_improving_cloud_rate": cloud_summary["improving_cloud_rate"],
                    "pre_best_cloud_gain": cloud_summary["best_cloud_gain"],
                    "pre_top_improving_cloud_parameters": cloud_summary["top_improving_cloud_parameters"],
                    "accepted_this_round": 0,
                    "round_lprob_gain": 0.0,
                    "eval_count_after_round": eval_count,
                    "round_stop_reason": "",
                }
            )
            if cloud_pass(cloud_summary):
                stop_reason = "cloud_pass_before_round_moves"
                round_rows[-1]["round_stop_reason"] = stop_reason
                break
            improving = [row for row in cloud_rows if row["all_finite"] and row["gain_vs_center"] > CLOUD_IMPROVEMENT_TOL]
            improving.sort(key=lambda row: row["gain_vs_center"], reverse=True)
            if not improving:
                stop_reason = "no_finite_improving_cloud_directions"
                round_rows[-1]["round_stop_reason"] = stop_reason
                break
            round_gain = 0.0
            accepted_this_round = 0
            used_indices: set[tuple[int, str]] = set()
            for cloud_row in improving[:TOP_DIRECTIONS_PER_ROUND]:
                if eval_count >= MAX_EVALS_PER_SEED:
                    stop_reason = "eval_cap_reached"
                    break
                idx = int(cloud_row["parameter_index"])
                direction = str(cloud_row["direction"])
                if (idx, direction) in used_indices:
                    continue
                used_indices.add((idx, direction))
                sign = -1 if direction == "minus" else 1
                step = float(cloud_row["proposal_scale"])
                if not math.isfinite(step) or step <= 0.0:
                    continue
                lower, upper = bounds[idx]
                accepted_move = False
                for multiplier in STEP_MULTIPLIERS:
                    if eval_count >= MAX_EVALS_PER_SEED:
                        stop_reason = "eval_cap_reached"
                        break
                    trial, trial_value, move_status = D309.clipped_perturb(current, idx, sign, multiplier * step, lower, upper)
                    comp = evaluate(mod, trial)
                    eval_count += 1
                    gain = float(comp["lprob"] - current_comp["lprob"]) if comp["all_finite"] else math.nan
                    take = bool(comp["all_finite"] and gain > IMPROVEMENT_TOL)
                    trace_rows.append(
                        {
                            "seed": seed_name,
                            "appendix": d315_row.get("appendix", ""),
                            "round": round_no,
                            "parameter_index": idx,
                            "parameter": names[idx],
                            "direction": direction,
                            "multiplier": multiplier,
                            "step": step,
                            "trial_value": trial_value,
                            "previous_lprob": current_comp["lprob"],
                            "trial_lprob": comp["lprob"],
                            "gain_vs_previous": gain,
                            "accepted": take,
                            "move_status": move_status,
                            "source_cloud_gain": cloud_row["gain_vs_center"],
                            "error": comp["error"],
                        }
                    )
                    if take:
                        current = trial
                        current_comp = comp
                        accepted += 1
                        accepted_this_round += 1
                        round_gain += gain
                        total_gain += gain
                        accepted_move = True
                        break
                if stop_reason == "eval_cap_reached":
                    break
                if not accepted_move:
                    continue
            round_rows[-1]["accepted_this_round"] = accepted_this_round
            round_rows[-1]["round_lprob_gain"] = round_gain
            round_rows[-1]["eval_count_after_round"] = eval_count
            if stop_reason == "eval_cap_reached":
                round_rows[-1]["round_stop_reason"] = stop_reason
                break
            if accepted_this_round == 0:
                stop_reason = "round_no_accepted_moves"
                round_rows[-1]["round_stop_reason"] = stop_reason
                break
            round_rows[-1]["round_stop_reason"] = "round_completed"

        final_cloud_summary, final_cloud = deterministic_cloud(mod, current, names, seed_cloud_rows, float(current_comp["lprob"]))
        last_cloud_summary = final_cloud_summary
        last_cloud_rows = final_cloud
        for row in final_cloud:
            row["seed"] = seed_name
            row["appendix"] = d315_row.get("appendix", "")
        final_cloud_rows.extend(final_cloud)
        if cloud_pass(final_cloud_summary):
            status = "mode_construction_viability_pass"
        elif current_comp["all_finite"] and total_gain >= -IMPROVEMENT_TOL:
            status = "mode_construction_viability_partial_warning"
        else:
            status = "mode_construction_viability_blocked"
        moved = np.abs(current - vector)
        moved_idx = np.where(moved > 1e-12)[0]
        top_moved = sorted([(names[i], float(moved[i])) for i in moved_idx], key=lambda item: item[1], reverse=True)[:15]
        summary.update(
            {
                "mode_construction_status": status,
                "final_lprior": current_comp["lprior"],
                "final_llike": current_comp["llike"],
                "final_lprob": current_comp["lprob"],
                "final_lprob_gain_vs_d315": float(current_comp["lprob"] - base["lprob"]),
                "final_all_finite": current_comp["all_finite"],
                "eval_count": eval_count,
                "accepted_move_count": accepted,
                "round_count": len(round_rows),
                "stop_reason": stop_reason,
                "hit_eval_cap": eval_count >= MAX_EVALS_PER_SEED,
                "moved_parameter_count": int(len(moved_idx)),
                "top_moved_parameters": ";".join(f"{name}:{delta:.8g}" for name, delta in top_moved),
                "final_finite_cloud_count": final_cloud_summary["finite_cloud_count"],
                "final_cloud_point_count": final_cloud_summary["cloud_point_count"],
                "final_finite_cloud_rate": final_cloud_summary["finite_cloud_rate"],
                "final_improving_cloud_count": final_cloud_summary["improving_cloud_count"],
                "final_improving_cloud_rate": final_cloud_summary["improving_cloud_rate"],
                "final_best_cloud_gain": final_cloud_summary["best_cloud_gain"],
                "final_worst_cloud_gain": final_cloud_summary["worst_cloud_gain"],
                "final_top_improving_cloud_parameters": final_cloud_summary["top_improving_cloud_parameters"],
            }
        )
        json_path, npz_path = save_candidate(seed_name, names, current, summary)
        summary["candidate_json"] = rel(json_path)
        summary["candidate_npz"] = rel(npz_path)
        summary["candidate_json_sha256"] = sha256(json_path)
        summary["candidate_npz_sha256"] = sha256(npz_path)
    except Exception as exc:  # noqa: BLE001
        summary["setup_status"] = "ERROR"
        summary["mode_construction_status"] = "blocked_exception"
        summary["error"] = f"{type(exc).__name__}: {exc}"
        summary["traceback_tail"] = traceback.format_exc().splitlines()[-80:]
    return summary, trace_rows, round_rows, final_cloud_rows


def build_route_rows(summaries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    routes: list[dict[str, Any]] = []
    for row in summaries:
        status = row.get("mode_construction_status", "unknown")
        if status == "mode_construction_viability_pass":
            effect = "bounded deterministic mode-construction viability clears cloud screen and can nominate a separate sampler-smoke plan"
            next_action = "write bounded covariance/sampler-smoke plan with explicit nonclaims"
        elif status.startswith("mode_construction_viability_partial"):
            effect = "bounded ladder improves candidate but pre-sampler stationarity warning remains"
            next_action = "preserve Appendix I/J/K pre-sampler blocker or design a stronger bounded mode protocol"
        else:
            effect = "bounded mode-construction viability blocked"
            next_action = "inspect exact blocker before any further runtime work"
        routes.append(
            {
                "gate": row["seed"],
                "status": status,
                "evidence": (
                    f"gain_vs_d315={row.get('final_lprob_gain_vs_d315')} accepted={row.get('accepted_move_count')} "
                    f"evals={row.get('eval_count')} rounds={row.get('round_count')} stop={row.get('stop_reason')} "
                    f"final_finite={row.get('final_finite_cloud_count')}/{row.get('final_cloud_point_count')} "
                    f"final_improve_rate={row.get('final_improving_cloud_rate')} "
                    f"final_best_gain={row.get('final_best_cloud_gain')} top_remaining={row.get('final_top_improving_cloud_parameters', '')}"
                ),
                "committee_effect": effect,
                "nonclaim": "bounded deterministic viability only; not certified mode, covariance, sampler, table, figure, or final BGS replication",
                "next_action": next_action,
            }
        )
    return routes


def write_markdown(verdict: str, summaries: list[dict[str, Any]], routes: list[dict[str, Any]]) -> None:
    summary_lines = "\n".join(
        f"- `{row['seed']}`: `{row.get('mode_construction_status')}`, gain vs D315 `{row.get('final_lprob_gain_vs_d315')}`, accepted moves `{row.get('accepted_move_count')}`, final cloud improving rate `{row.get('final_improving_cloud_rate')}`, final best gain `{row.get('final_best_cloud_gain')}`."
        for row in summaries
    )
    route_lines = "\n".join(
        f"| {row['gate']} | {row['status']} | {row['evidence']} | {row['committee_effect']} | {row['nonclaim']} | {row['next_action']} |"
        for row in routes
    )
    PHASE_RESULT.write_text(
        f"""# D316 Phase Result: Appendix I/J/K Bounded Mode-Construction Viability

Date: 2026-07-02

Verdict: `{verdict}`

D316 starts from D315 refined candidates and runs a bounded deterministic
cloud/retry ladder. It does not use pydsge optimizers, MCMC, posterior
sampling, covariance estimation, counterfactuals, table reconstruction, or
figure reconstruction. A pass only nominates a later sampler-smoke plan; a
partial result preserves the pre-sampler blocker.

## Seed Results

{summary_lines}

## Route Matrix

| seed | status | evidence | committee effect | nonclaim | next action |
| --- | --- | --- | --- | --- | --- |
{route_lines}
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D316 Mode-Construction Viability

D316 verdict: `{verdict}`.

This is the discriminating Appendix I/J/K runtime gate after D315. The question
is no longer whether another bounded move can improve the objective; D313-D315
already showed that. The question is whether a bounded deterministic ladder can
clear the local cloud screen enough to justify any sampler-smoke frontier.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D316 Node 001: Bounded Mode-Construction Viability

- Node type: bounded deterministic cloud/retry mode-construction viability.
- Verdict: `{verdict}`.
- Inputs: D315 refined candidates, D315 cloud scales, D309 setup path.
- Nonclaim: no certified posterior mode, covariance, MCMC, appendix table,
  appendix figure, OBC validation, structural effect-size, paper-error, or
  final full-BGS claim.
""",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D316",
        "objective": "Appendix I/J/K bounded mode-construction viability",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "max_rounds": MAX_ROUNDS,
        "top_directions_per_round": TOP_DIRECTIONS_PER_ROUND,
        "max_evals_per_seed": MAX_EVALS_PER_SEED,
        "pass_criteria": {
            "finite_rate_at_least": FINITE_RATE_PASS,
            "improving_rate_below": IMPROVEMENT_RATE_PASS,
            "best_gain_below": BEST_GAIN_PASS,
        },
        "nonclaims": [
            "no_posterior_mode",
            "no_covariance_matrix_certificate",
            "no_mcmc",
            "no_appendix_table_or_figure_replication",
            "no_obc_validation",
            "no_paper_error_claim",
        ],
    }
    missing = [path for path in [PLAN, D309_SCRIPT, D315_RESULT, D315_POST_CLOUD] if not path.exists()]
    if missing:
        result.update({"verdict": "D316_APPENDIX_I_J_K_MODE_CONSTRUCTION_VIABILITY_BLOCKED", "missing": [rel(path) for path in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1
    d315 = json.loads(D315_RESULT.read_text(encoding="utf-8"))
    if d315.get("verdict") != "D315_APPENDIX_I_J_K_PROFILE_DIRECTED_REFINEMENT_PARTIAL":
        result.update({"verdict": "D316_APPENDIX_I_J_K_MODE_CONSTRUCTION_VIABILITY_BLOCKED", "blocker": "required_d315_partial_state_not_met", "d315_verdict": d315.get("verdict")})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1

    global D309
    D309 = load_module(D309_SCRIPT, "d316_d309")
    cloud_by_seed = post_cloud_rows_by_seed()

    summaries: list[dict[str, Any]] = []
    traces: list[dict[str, Any]] = []
    rounds: list[dict[str, Any]] = []
    final_clouds: list[dict[str, Any]] = []
    for row in d315.get("summaries", []):
        summary, trace, round_rows, cloud_rows = run_seed(row, cloud_by_seed.get(row["seed"], []))
        summaries.append(summary)
        traces.extend(trace)
        rounds.extend(round_rows)
        final_clouds.extend(cloud_rows)
    routes = build_route_rows(summaries)
    pass_count = sum(1 for row in summaries if row.get("mode_construction_status") == "mode_construction_viability_pass")
    partial_count = sum(1 for row in summaries if str(row.get("mode_construction_status", "")).startswith("mode_construction_viability_partial"))
    if pass_count == len(summaries):
        verdict = "D316_APPENDIX_I_J_K_MODE_CONSTRUCTION_VIABILITY_PASS"
    elif pass_count or partial_count:
        verdict = "D316_APPENDIX_I_J_K_MODE_CONSTRUCTION_VIABILITY_PARTIAL"
    else:
        verdict = "D316_APPENDIX_I_J_K_MODE_CONSTRUCTION_VIABILITY_BLOCKED"

    write_tsv(
        SUMMARY_TSV,
        summaries,
        [
            "seed",
            "appendix",
            "setup_status",
            "mode_construction_status",
            "ndim",
            "loaded_rows",
            "base_lprob",
            "recorded_d315_lprob",
            "base_lprob_residual_abs",
            "base_all_finite",
            "d315_refined_lprob_gain",
            "d315_post_improving_cloud_rate",
            "d315_post_best_cloud_gain",
            "final_lprior",
            "final_llike",
            "final_lprob",
            "final_lprob_gain_vs_d315",
            "final_all_finite",
            "eval_count",
            "accepted_move_count",
            "round_count",
            "stop_reason",
            "hit_eval_cap",
            "moved_parameter_count",
            "top_moved_parameters",
            "final_finite_cloud_count",
            "final_cloud_point_count",
            "final_finite_cloud_rate",
            "final_improving_cloud_count",
            "final_improving_cloud_rate",
            "final_best_cloud_gain",
            "final_worst_cloud_gain",
            "final_top_improving_cloud_parameters",
            "candidate_json",
            "candidate_npz",
            "candidate_json_sha256",
            "candidate_npz_sha256",
            "error",
            "base_error",
        ],
    )
    write_tsv(
        TRACE_TSV,
        traces,
        [
            "seed",
            "appendix",
            "round",
            "parameter_index",
            "parameter",
            "direction",
            "multiplier",
            "step",
            "trial_value",
            "previous_lprob",
            "trial_lprob",
            "gain_vs_previous",
            "accepted",
            "move_status",
            "source_cloud_gain",
            "error",
        ],
    )
    write_tsv(
        ROUND_TSV,
        rounds,
        [
            "seed",
            "appendix",
            "round",
            "pre_round_lprob",
            "pre_finite_cloud_rate",
            "pre_improving_cloud_rate",
            "pre_best_cloud_gain",
            "pre_top_improving_cloud_parameters",
            "accepted_this_round",
            "round_lprob_gain",
            "eval_count_after_round",
            "round_stop_reason",
        ],
    )
    write_tsv(
        FINAL_CLOUD_TSV,
        final_clouds,
        [
            "seed",
            "appendix",
            "parameter_index",
            "parameter",
            "direction",
            "sign",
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

    artifacts = [PLAN, D309_SCRIPT, D315_RESULT, D315_POST_CLOUD, SUMMARY_TSV, TRACE_TSV, ROUND_TSV, FINAL_CLOUD_TSV, ROUTE_TSV, PHASE_RESULT, SENIOR_READOUT, NODE_CARD]
    artifacts.extend(ROOT / row["candidate_json"] for row in summaries if row.get("candidate_json"))
    artifacts.extend(ROOT / row["candidate_npz"] for row in summaries if row.get("candidate_npz"))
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
            "trace_table": rel(TRACE_TSV),
            "round_table": rel(ROUND_TSV),
            "final_cloud_table": rel(FINAL_CLOUD_TSV),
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
