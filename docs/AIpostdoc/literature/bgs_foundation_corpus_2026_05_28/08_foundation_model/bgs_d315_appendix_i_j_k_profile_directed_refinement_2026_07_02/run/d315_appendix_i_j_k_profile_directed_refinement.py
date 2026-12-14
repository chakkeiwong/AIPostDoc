#!/usr/bin/env python3
"""D315 bounded profile-directed refinement for Appendix I/J/K warm starts.

This run uses D314's candidate-repair-insufficiency evidence to make a bounded
warm-start refinement. It is not an optimizer, certified posterior mode,
covariance certificate, sampler, or appendix replication run.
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

PLAN = ROOT / "docs/plans/bgs_d315_appendix_i_j_k_profile_directed_refinement_plan_2026_07_02.md"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D313_RESULT = BASE / "bgs_d313_appendix_i_j_k_bounded_stationarity_repair_2026_07_02/run/d313_appendix_i_j_k_bounded_stationarity_repair_result.json"
D313_POST_CLOUD = BASE / "bgs_d313_appendix_i_j_k_bounded_stationarity_repair_2026_07_02/run/d313_post_repair_proposal_cloud_table.tsv"
D314_RESULT = BASE / "bgs_d314_appendix_i_j_k_stationarity_profile_ridge_classifier_2026_07_02/run/d314_appendix_i_j_k_stationarity_profile_ridge_classifier_result.json"
D314_DIRECTION = BASE / "bgs_d314_appendix_i_j_k_stationarity_profile_ridge_classifier_2026_07_02/run/d314_direction_classifier_table.tsv"

RESULT_JSON = RUN / "d315_appendix_i_j_k_profile_directed_refinement_result.json"
SUMMARY_TSV = RUN / "d315_profile_directed_refinement_seed_summary.tsv"
TRACE_TSV = RUN / "d315_profile_directed_refinement_trace.tsv"
POST_CLOUD_TSV = RUN / "d315_post_refinement_cloud_table.tsv"
ROUTE_TSV = RUN / "d315_appendix_i_j_k_profile_directed_refinement_route_matrix.tsv"
MANIFEST_TSV = RUN / "d315_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d315_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d315.md"
NODE_CARD = NODE_DIR / "d315_node_001_profile_directed_refinement.md"

MAX_SWEEPS = 3
TOP_DIRECTION_COUNT = 12
STEP_MULTIPLIERS = [2.0, 1.0, 0.5]
MAX_EVALS_PER_SEED = 180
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


def load_repaired(path: Path) -> tuple[list[str], np.ndarray, dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    return [str(name) for name in payload["parameter_names"]], np.asarray(payload["repaired_vector"], dtype=float), dict(payload.get("summary", {}))


def find_seed(seed_name: str) -> dict[str, Any]:
    for seed in D309.SEEDS:
        if seed["seed"] == seed_name:
            return seed
    raise KeyError(f"seed not found in D309.SEEDS: {seed_name}")


def post_cloud_rows_by_seed() -> dict[str, list[dict[str, str]]]:
    rows: dict[str, list[dict[str, str]]] = {}
    for row in read_tsv(D313_POST_CLOUD):
        rows.setdefault(row["seed"], []).append(row)
    for seed_rows in rows.values():
        seed_rows.sort(key=lambda row: safe_int(row.get("parameter_index")))
    return rows


def direction_rows_by_seed() -> dict[str, list[dict[str, str]]]:
    rows: dict[str, list[dict[str, str]]] = {}
    for row in read_tsv(D314_DIRECTION):
        rows.setdefault(row["seed"], []).append(row)
    for seed_rows in rows.values():
        seed_rows.sort(key=lambda row: safe_float(row.get("full_best_gain")), reverse=True)
    return rows


def cloud_scale_lookup(seed_rows: list[dict[str, str]]) -> dict[tuple[int, str], dict[str, str]]:
    lookup: dict[tuple[int, str], dict[str, str]] = {}
    for row in seed_rows:
        idx = safe_int(row.get("parameter_index"))
        direction = row.get("direction", "")
        if idx >= 0 and direction in {"minus", "plus"}:
            lookup[(idx, direction)] = row
    return lookup


def save_refined(seed: str, names: list[str], vector: np.ndarray, summary: dict[str, Any]) -> tuple[Path, Path]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    stem = candidate_name(seed)
    json_path = LOCAL / f"{stem}_profile_directed_refined_candidate.json"
    npz_path = LOCAL / f"{stem}_profile_directed_refined_candidate.npz"
    payload = {
        "seed": seed,
        "parameter_names": names,
        "refined_vector": [float(x) for x in vector],
        "summary": summary,
        "nonclaims": [
            "not_posterior_mode",
            "not_covariance_matrix",
            "not_mcmc",
            "not_appendix_table_or_figure_replication",
        ],
    }
    json_path.write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    np.savez(npz_path, parameter_names=np.asarray(names, dtype=object), refined_vector=np.asarray(vector, dtype=float))
    return json_path, npz_path


def deterministic_cloud(
    mod: Any,
    center: np.ndarray,
    names: list[str],
    d313_cloud_rows: list[dict[str, str]],
    base_lprob: float,
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    bounds = D309.bounds_for(mod, len(names))
    lookup = cloud_scale_lookup(d313_cloud_rows)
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
                scale_source = "fallback_missing_d313_row"
            else:
                scale = safe_float(source.get("proposal_scale", "nan"))
                scale_source = source.get("scale_source", "")
                if not math.isfinite(scale) or scale <= 0:
                    scale = max(1e-5, 0.0025 * max(abs(float(center[idx])), 1.0))
                    scale_source = "fallback_bad_d313_scale"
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


def run_seed(d313_row: dict[str, Any], d314_summary: dict[str, Any], d314_dirs: list[dict[str, str]], d313_cloud: list[dict[str, str]]) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]:
    seed_name = d313_row["seed"]
    trace_rows: list[dict[str, Any]] = []
    cloud_rows: list[dict[str, Any]] = []
    summary: dict[str, Any] = {
        "seed": seed_name,
        "appendix": d313_row.get("appendix", ""),
        "setup_status": "not_run",
        "refinement_status": "not_run",
        "error": "",
        "traceback_tail": [],
    }
    try:
        names, vector, repaired_summary = load_repaired(ROOT / d313_row["repaired_json"])
        seed = find_seed(seed_name)
        mod, loaded = D309.setup_model(seed)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if prior_names != names:
            summary.update({"setup_status": "OK", "refinement_status": "blocked_parameter_name_mismatch"})
            return summary, trace_rows, cloud_rows
        base = evaluate(mod, vector)
        recorded = float(repaired_summary.get("repaired_lprob", math.nan))
        residual = float(base["lprob"] - recorded) if base["all_finite"] and math.isfinite(recorded) else math.nan
        summary.update(
            {
                "setup_status": "OK",
                "ndim": len(names),
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                "base_lprior": base["lprior"],
                "base_llike": base["llike"],
                "base_lprob": base["lprob"],
                "recorded_d313_lprob": recorded,
                "base_lprob_residual_abs": abs(residual) if math.isfinite(residual) else math.nan,
                "base_all_finite": base["all_finite"],
                "base_error": base["error"],
                "d314_classification": d314_summary.get("profile_classification", ""),
            }
        )
        if not base["all_finite"]:
            summary["refinement_status"] = "blocked_nonfinite_base"
            return summary, trace_rows, cloud_rows
        if not (math.isfinite(summary["base_lprob_residual_abs"]) and summary["base_lprob_residual_abs"] <= LPROB_RESIDUAL_TOL):
            summary["refinement_status"] = "blocked_lprob_residual"
            return summary, trace_rows, cloud_rows
        if d314_summary.get("profile_classification") != "candidate_repair_insufficiency":
            summary["refinement_status"] = "blocked_d314_classification_not_repair_insufficient"
            return summary, trace_rows, cloud_rows

        bounds = D309.bounds_for(mod, len(names))
        current = vector.copy()
        current_comp = base
        accepted = 0
        eval_count = 1
        moved_parameters: set[int] = set()
        directions = [
            row for row in d314_dirs
            if row.get("full_shape_class") == "one_dimensional_climb_continues"
            and safe_float(row.get("full_best_gain")) > CLOUD_IMPROVEMENT_TOL
        ][:TOP_DIRECTION_COUNT]
        for sweep in range(MAX_SWEEPS):
            accepted_this_sweep = 0
            for row in directions:
                idx = safe_int(row.get("parameter_index"))
                direction = row.get("d313_direction", "")
                if idx < 0 or idx >= len(names) or direction not in {"minus", "plus"}:
                    continue
                source = next((cloud for cloud in d313_cloud if safe_int(cloud.get("parameter_index")) == idx and cloud.get("direction") == direction), {})
                step = safe_float(source.get("proposal_scale", "nan"))
                if not math.isfinite(step) or step <= 0:
                    continue
                sign = -1 if direction == "minus" else 1
                lower, upper = bounds[idx]
                accepted_move = False
                for multiplier in STEP_MULTIPLIERS:
                    if eval_count >= MAX_EVALS_PER_SEED:
                        break
                    trial, trial_value, move_status = D309.clipped_perturb(current, idx, sign, multiplier * step, lower, upper)
                    comp = evaluate(mod, trial)
                    eval_count += 1
                    gain = float(comp["lprob"] - current_comp["lprob"]) if comp["all_finite"] else math.nan
                    take = bool(comp["all_finite"] and gain > IMPROVEMENT_TOL)
                    trace_rows.append(
                        {
                            "seed": seed_name,
                            "appendix": d313_row.get("appendix", ""),
                            "sweep": sweep + 1,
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
                            "source_full_best_gain": row.get("full_best_gain"),
                            "source_half_best_gain": row.get("half_best_gain"),
                            "error": comp["error"],
                        }
                    )
                    if take:
                        current = trial
                        current_comp = comp
                        accepted += 1
                        accepted_this_sweep += 1
                        moved_parameters.add(idx)
                        accepted_move = True
                        break
                if eval_count >= MAX_EVALS_PER_SEED:
                    break
                if not accepted_move:
                    continue
            if accepted_this_sweep == 0 or eval_count >= MAX_EVALS_PER_SEED:
                break

        post_summary, post_rows = deterministic_cloud(mod, current, names, d313_cloud, float(current_comp["lprob"]))
        for row in post_rows:
            row["seed"] = seed_name
            row["appendix"] = d313_row.get("appendix", "")
        cloud_rows.extend(post_rows)
        moved = np.abs(current - vector)
        moved_idx = np.where(moved > 1e-12)[0]
        top_moved = sorted([(names[i], float(moved[i])) for i in moved_idx], key=lambda item: item[1], reverse=True)[:12]
        refined_gain = float(current_comp["lprob"] - base["lprob"])
        finite_ok = post_summary["finite_cloud_rate"] >= FINITE_RATE_PASS
        stationarity_ok = post_summary["improving_cloud_rate"] < IMPROVEMENT_RATE_MAX
        if current_comp["all_finite"] and refined_gain >= -IMPROVEMENT_TOL and finite_ok and stationarity_ok:
            status = "profile_directed_refinement_pass"
        elif current_comp["all_finite"] and refined_gain >= -IMPROVEMENT_TOL and finite_ok:
            status = "profile_directed_refinement_partial_warning"
        elif current_comp["all_finite"] and refined_gain >= -IMPROVEMENT_TOL:
            status = "profile_directed_refinement_partial_finite_candidate"
        else:
            status = "profile_directed_refinement_blocked"
        summary.update(
            {
                "refinement_status": status,
                "refined_lprior": current_comp["lprior"],
                "refined_llike": current_comp["llike"],
                "refined_lprob": current_comp["lprob"],
                "refined_lprob_gain": refined_gain,
                "refined_all_finite": current_comp["all_finite"],
                "eval_count": eval_count,
                "accepted_refinement_count": accepted,
                "direction_count": len(directions),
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
        json_path, npz_path = save_refined(seed_name, names, current, summary)
        summary["refined_json"] = rel(json_path)
        summary["refined_npz"] = rel(npz_path)
        summary["refined_json_sha256"] = sha256(json_path)
        summary["refined_npz_sha256"] = sha256(npz_path)
    except Exception as exc:  # noqa: BLE001
        summary["setup_status"] = "ERROR"
        summary["refinement_status"] = "blocked_exception"
        summary["error"] = f"{type(exc).__name__}: {exc}"
        summary["traceback_tail"] = traceback.format_exc().splitlines()[-80:]
    return summary, trace_rows, cloud_rows


def build_route_rows(summaries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    routes: list[dict[str, Any]] = []
    for row in summaries:
        status = row.get("refinement_status", "unknown")
        if status == "profile_directed_refinement_pass":
            effect = "refined warm start can nominate a later bounded covariance/sampler-smoke plan"
            next_action = "write explicit bounded covariance or sampler-smoke plan with nonclaims"
        elif status.startswith("profile_directed_refinement_partial"):
            effect = "candidate improved but pre-sampler stationarity warning remains"
            next_action = "continue bounded mode construction or record Appendix I/J/K pre-sampler blocker"
        else:
            effect = "preserve exact pre-sampler blocker"
            next_action = "inspect trace and source/code contracts before any further runtime work"
        routes.append(
            {
                "gate": row["seed"],
                "status": status,
                "evidence": (
                    f"gain={row.get('refined_lprob_gain')} accepted={row.get('accepted_refinement_count')} "
                    f"evals={row.get('eval_count')} post_finite={row.get('post_finite_cloud_count')}/{row.get('post_cloud_point_count')} "
                    f"post_improve_rate={row.get('post_improving_cloud_rate')} "
                    f"post_best_gain={row.get('post_best_cloud_gain')} top_remaining={row.get('post_top_improving_cloud_parameters', '')}"
                ),
                "committee_effect": effect,
                "nonclaim": "bounded profile-directed refinement only; not certified mode, covariance, sampler, table, figure, or final BGS replication",
                "next_action": next_action,
            }
        )
    return routes


def write_markdown(verdict: str, summaries: list[dict[str, Any]], routes: list[dict[str, Any]]) -> None:
    summary_lines = "\n".join(
        f"- `{row['seed']}`: `{row.get('refinement_status')}`, lprob gain `{row.get('refined_lprob_gain')}`, accepted moves `{row.get('accepted_refinement_count')}`, post-cloud improving rate `{row.get('post_improving_cloud_rate')}`, post best gain `{row.get('post_best_cloud_gain')}`."
        for row in summaries
    )
    route_lines = "\n".join(
        f"| {row['gate']} | {row['status']} | {row['evidence']} | {row['committee_effect']} | {row['nonclaim']} | {row['next_action']} |"
        for row in routes
    )
    PHASE_RESULT.write_text(
        f"""# D315 Phase Result: Appendix I/J/K Profile-Directed Refinement

Date: 2026-07-02

Verdict: `{verdict}`

D315 responds to D314's candidate-repair-insufficiency classification. It uses
only D314 top one-dimensional climb directions, accepts only finite
posterior-kernel-improving moves, and reruns the deterministic cloud screen.
It does not optimize, estimate a covariance matrix, run MCMC, certify a mode,
or replicate appendix tables or figures.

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
        f"""# Senior-PI Readout: D315 Profile-Directed Refinement

D315 verdict: `{verdict}`.

The useful distinction is whether the D314 candidate-repair-insufficiency
diagnosis can be reduced by one bounded profile-directed refinement pass. A
pass still would not be posterior evidence; it would only nominate a later
bounded covariance or sampler-smoke plan. A partial result means the Appendix
I/J/K route remains pre-sampler blocked.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D315 Node 001: Profile-Directed Refinement

- Node type: bounded D314-direction warm-start refinement and cloud recheck.
- Verdict: `{verdict}`.
- Inputs: D313 repaired candidates, D314 profile-direction classifier table,
  D313 post-repair cloud scales, D309 setup path.
- Nonclaim: no posterior mode, covariance, MCMC, appendix table, appendix
  figure, OBC validation, structural effect-size, paper-error, or final full-BGS claim.
""",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D315",
        "objective": "Appendix I/J/K bounded profile-directed refinement",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "max_sweeps": MAX_SWEEPS,
        "top_direction_count": TOP_DIRECTION_COUNT,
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
    missing = [path for path in [PLAN, D309_SCRIPT, D313_RESULT, D313_POST_CLOUD, D314_RESULT, D314_DIRECTION] if not path.exists()]
    if missing:
        result.update({"verdict": "D315_APPENDIX_I_J_K_PROFILE_DIRECTED_REFINEMENT_BLOCKED", "missing": [rel(path) for path in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1
    d313 = json.loads(D313_RESULT.read_text(encoding="utf-8"))
    d314 = json.loads(D314_RESULT.read_text(encoding="utf-8"))
    if d314.get("verdict") != "D314_APPENDIX_I_J_K_PROFILE_RIDGE_CLASSIFIER_PASS":
        result.update({"verdict": "D315_APPENDIX_I_J_K_PROFILE_DIRECTED_REFINEMENT_BLOCKED", "blocker": "required_d314_pass_state_not_met", "d314_verdict": d314.get("verdict")})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1

    global D309
    D309 = load_module(D309_SCRIPT, "d315_d309")
    d314_by_seed = {row["seed"]: row for row in d314.get("summaries", [])}
    dirs_by_seed = direction_rows_by_seed()
    cloud_by_seed = post_cloud_rows_by_seed()

    summaries: list[dict[str, Any]] = []
    traces: list[dict[str, Any]] = []
    clouds: list[dict[str, Any]] = []
    for row in d313.get("summaries", []):
        summary, trace, cloud = run_seed(row, d314_by_seed.get(row["seed"], {}), dirs_by_seed.get(row["seed"], []), cloud_by_seed.get(row["seed"], []))
        summaries.append(summary)
        traces.extend(trace)
        clouds.extend(cloud)
    routes = build_route_rows(summaries)
    pass_count = sum(1 for row in summaries if row.get("refinement_status") == "profile_directed_refinement_pass")
    partial_count = sum(1 for row in summaries if str(row.get("refinement_status", "")).startswith("profile_directed_refinement_partial"))
    if pass_count == len(summaries):
        verdict = "D315_APPENDIX_I_J_K_PROFILE_DIRECTED_REFINEMENT_PASS"
    elif pass_count or partial_count:
        verdict = "D315_APPENDIX_I_J_K_PROFILE_DIRECTED_REFINEMENT_PARTIAL"
    else:
        verdict = "D315_APPENDIX_I_J_K_PROFILE_DIRECTED_REFINEMENT_BLOCKED"

    write_tsv(
        SUMMARY_TSV,
        summaries,
        [
            "seed",
            "appendix",
            "setup_status",
            "refinement_status",
            "d314_classification",
            "ndim",
            "loaded_rows",
            "base_lprob",
            "recorded_d313_lprob",
            "base_lprob_residual_abs",
            "base_all_finite",
            "refined_lprior",
            "refined_llike",
            "refined_lprob",
            "refined_lprob_gain",
            "refined_all_finite",
            "eval_count",
            "accepted_refinement_count",
            "direction_count",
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
            "refined_json",
            "refined_npz",
            "refined_json_sha256",
            "refined_npz_sha256",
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
            "sweep",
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
            "source_full_best_gain",
            "source_half_best_gain",
            "error",
        ],
    )
    write_tsv(
        POST_CLOUD_TSV,
        clouds,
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

    artifacts = [PLAN, D309_SCRIPT, D313_RESULT, D313_POST_CLOUD, D314_RESULT, D314_DIRECTION, SUMMARY_TSV, TRACE_TSV, POST_CLOUD_TSV, ROUTE_TSV, PHASE_RESULT, SENIOR_READOUT, NODE_CARD]
    artifacts.extend(ROOT / row["refined_json"] for row in summaries if row.get("refined_json"))
    artifacts.extend(ROOT / row["refined_npz"] for row in summaries if row.get("refined_npz"))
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
            "refinement_trace": rel(TRACE_TSV),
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
