#!/usr/bin/env python3
"""D341 honest-budget deterministic mode continuation for Appendix I/J/K.

Starts from D316 finite candidates and continues bounded local
posterior-kernel improvement while counting every base, cloud, and trial
evaluation. This is not an optimizer, MCMC run, posterior mode certificate,
covariance certificate, or appendix replication run.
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

os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))

PLAN = ROOT / "docs/plans/bgs_d341_appendix_i_j_k_honest_budget_mode_continuation_plan_2026_07_02.md"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D316_RESULT = BASE / "bgs_d316_appendix_i_j_k_bounded_mode_construction_viability_2026_07_02/run/d316_appendix_i_j_k_bounded_mode_construction_viability_result.json"
D316_FINAL_CLOUD = BASE / "bgs_d316_appendix_i_j_k_bounded_mode_construction_viability_2026_07_02/run/d316_final_cloud_table.tsv"

RESULT_JSON = RUN / "d341_appendix_i_j_k_honest_budget_mode_continuation_result.json"
SUMMARY_TSV = RUN / "d341_mode_continuation_seed_summary.tsv"
TRACE_TSV = RUN / "d341_mode_continuation_trace.tsv"
ROUND_TSV = RUN / "d341_mode_continuation_round_summary.tsv"
FINAL_CLOUD_TSV = RUN / "d341_final_cloud_table.tsv"
EVAL_TSV = RUN / "d341_honest_evaluation_accounting.tsv"
ROUTE_TSV = RUN / "d341_appendix_i_j_k_mode_continuation_route_matrix.tsv"
MANIFEST_TSV = RUN / "d341_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d341_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d341.md"
NODE_CARD = NODE_DIR / "d341_node_001_honest_budget_mode_continuation.md"

MAX_ROUNDS = 16
TOP_DIRECTIONS_PER_ROUND = 24
STEP_MULTIPLIERS = [1.0, 0.5, 0.25, 0.125, 0.0625]
MAX_TOTAL_EVALS_PER_SEED = 4000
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
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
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


def load_candidate(path: Path) -> tuple[list[str], np.ndarray, dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    names = [str(name) for name in payload["parameter_names"]]
    if "candidate_vector" in payload:
        vector = np.asarray(payload["candidate_vector"], dtype=float)
    else:
        vector = np.asarray(payload["refined_vector"], dtype=float)
    return names, vector, dict(payload.get("summary", {}))


def find_seed(seed_name: str) -> dict[str, Any]:
    for seed in D309.SEEDS:
        if seed["seed"] == seed_name:
            return seed
    raise KeyError(f"seed not found in D309.SEEDS: {seed_name}")


def d316_cloud_rows_by_seed() -> dict[str, list[dict[str, str]]]:
    rows: dict[str, list[dict[str, str]]] = {}
    for row in read_tsv(D316_FINAL_CLOUD):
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


def new_counter() -> dict[str, int]:
    return {
        "base": 0,
        "cloud": 0,
        "trial": 0,
        "total": 0,
    }


def counted_evaluate(mod: Any, vector: np.ndarray, category: str, counter: dict[str, int]) -> dict[str, Any]:
    counter[category] += 1
    counter["total"] += 1
    return D309.evaluate_components(mod, vector)


def cloud_size(names: list[str]) -> int:
    return 2 * len(names)


def enough_for_full_cloud(counter: dict[str, int], names: list[str]) -> bool:
    return counter["total"] + cloud_size(names) <= MAX_TOTAL_EVALS_PER_SEED


def enough_for_round_and_final_cloud(counter: dict[str, int], names: list[str]) -> bool:
    return counter["total"] + 2 * cloud_size(names) <= MAX_TOTAL_EVALS_PER_SEED


def deterministic_cloud(
    mod: Any,
    center: np.ndarray,
    names: list[str],
    seed_cloud_rows: list[dict[str, str]],
    base_lprob: float,
    counter: dict[str, int],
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
    complete = True
    for idx, name in enumerate(names):
        lower, upper = bounds[idx]
        for direction, sign in [("minus", -1), ("plus", 1)]:
            if counter["total"] >= MAX_TOTAL_EVALS_PER_SEED:
                complete = False
                break
            source = lookup.get((idx, direction))
            if source is None:
                scale = max(1e-5, 0.0025 * max(abs(float(center[idx])), 1.0))
                scale_source = "fallback_missing_d316_row"
            else:
                scale = safe_float(source.get("proposal_scale", "nan"))
                scale_source = source.get("scale_source", "")
                if not math.isfinite(scale) or scale <= 0:
                    scale = max(1e-5, 0.0025 * max(abs(float(center[idx])), 1.0))
                    scale_source = "fallback_bad_d316_scale"
            trial, trial_value, move_status = D309.clipped_perturb(center, idx, sign, scale, lower, upper)
            comp = counted_evaluate(mod, trial, "cloud", counter)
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
        if not complete:
            break
    improvers.sort(key=lambda item: item[1], reverse=True)
    summary = {
        "cloud_complete": complete and total == cloud_size(names),
        "cloud_point_count": total,
        "finite_cloud_count": finite_count,
        "finite_cloud_rate": finite_count / total if total else 0.0,
        "improving_cloud_count": improve_count,
        "improving_cloud_rate": improve_count / finite_count if finite_count else 1.0,
        "best_cloud_gain": best_gain if math.isfinite(best_gain) else math.nan,
        "worst_cloud_gain": worst_gain if math.isfinite(worst_gain) else math.nan,
        "top_improving_cloud_parameters": ";".join(f"{name}:{gain:.8g}" for name, gain in improvers[:12]),
    }
    return summary, rows


def cloud_pass(summary: dict[str, Any]) -> bool:
    return bool(
        summary.get("cloud_complete", False)
        and summary.get("finite_cloud_rate", 0.0) >= FINITE_RATE_PASS
        and summary.get("improving_cloud_rate", 1.0) < IMPROVEMENT_RATE_PASS
        and summary.get("best_cloud_gain", math.inf) < BEST_GAIN_PASS
    )


def save_candidate(seed: str, names: list[str], vector: np.ndarray, summary: dict[str, Any]) -> tuple[Path, Path]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    stem = candidate_name(seed)
    json_path = LOCAL / f"{stem}_honest_budget_mode_continuation_candidate.json"
    npz_path = LOCAL / f"{stem}_honest_budget_mode_continuation_candidate.npz"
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


def run_seed(d316_row: dict[str, Any], seed_cloud_rows: list[dict[str, str]]) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    seed_name = d316_row["seed"]
    counter = new_counter()
    trace_rows: list[dict[str, Any]] = []
    round_rows: list[dict[str, Any]] = []
    final_cloud_rows: list[dict[str, Any]] = []
    eval_rows: list[dict[str, Any]] = []
    summary: dict[str, Any] = {
        "seed": seed_name,
        "appendix": d316_row.get("appendix", ""),
        "setup_status": "not_run",
        "mode_continuation_status": "not_run",
        "error": "",
        "traceback_tail": [],
    }
    try:
        candidate_path = ROOT / d316_row["candidate_json"]
        names, vector, candidate_summary = load_candidate(candidate_path)
        seed = find_seed(seed_name)
        mod, loaded = D309.setup_model(seed)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if prior_names != names:
            summary.update({"setup_status": "OK", "mode_continuation_status": "blocked_parameter_name_mismatch"})
            return summary, trace_rows, round_rows, final_cloud_rows, eval_rows
        base = counted_evaluate(mod, vector, "base", counter)
        recorded = float(d316_row.get("final_lprob", math.nan))
        residual = float(base["lprob"] - recorded) if base["all_finite"] and math.isfinite(recorded) else math.nan
        summary.update(
            {
                "setup_status": "OK",
                "ndim": len(names),
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                "base_lprior": base["lprior"],
                "base_llike": base["llike"],
                "base_lprob": base["lprob"],
                "recorded_d316_lprob": recorded,
                "base_lprob_residual_abs": abs(residual) if math.isfinite(residual) else math.nan,
                "base_all_finite": base["all_finite"],
                "base_error": base["error"],
                "d316_displayed_eval_count": d316_row.get("eval_count", math.nan),
                "d316_final_lprob_gain_vs_d315": d316_row.get("final_lprob_gain_vs_d315", math.nan),
                "d316_final_improving_cloud_rate": d316_row.get("final_improving_cloud_rate", math.nan),
                "d316_final_best_cloud_gain": d316_row.get("final_best_cloud_gain", math.nan),
                "d316_candidate_summary_status": candidate_summary.get("mode_construction_status", ""),
            }
        )
        if not base["all_finite"]:
            summary["mode_continuation_status"] = "blocked_nonfinite_base"
            return summary, trace_rows, round_rows, final_cloud_rows, eval_rows
        if not (math.isfinite(summary["base_lprob_residual_abs"]) and summary["base_lprob_residual_abs"] <= LPROB_RESIDUAL_TOL):
            summary["mode_continuation_status"] = "blocked_lprob_residual"
            return summary, trace_rows, round_rows, final_cloud_rows, eval_rows

        bounds = D309.bounds_for(mod, len(names))
        current = vector.copy()
        current_comp = base
        accepted = 0
        total_gain = 0.0
        stop_reason = "max_rounds_exhausted"
        for round_no in range(1, MAX_ROUNDS + 1):
            if not enough_for_round_and_final_cloud(counter, names):
                stop_reason = "reserved_final_cloud_margin_before_round"
                break
            pre_eval_total = counter["total"]
            cloud_summary, cloud_rows = deterministic_cloud(mod, current, names, seed_cloud_rows, float(current_comp["lprob"]), counter)
            round_rows.append(
                {
                    "seed": seed_name,
                    "appendix": d316_row.get("appendix", ""),
                    "round": round_no,
                    "pre_round_lprob": current_comp["lprob"],
                    "pre_finite_cloud_rate": cloud_summary["finite_cloud_rate"],
                    "pre_improving_cloud_rate": cloud_summary["improving_cloud_rate"],
                    "pre_best_cloud_gain": cloud_summary["best_cloud_gain"],
                    "pre_cloud_complete": cloud_summary["cloud_complete"],
                    "pre_top_improving_cloud_parameters": cloud_summary["top_improving_cloud_parameters"],
                    "accepted_this_round": 0,
                    "round_lprob_gain": 0.0,
                    "eval_count_before_cloud": pre_eval_total,
                    "eval_count_after_cloud": counter["total"],
                    "eval_count_after_round": counter["total"],
                    "round_stop_reason": "",
                }
            )
            if not cloud_summary["cloud_complete"]:
                stop_reason = "eval_cap_reached_during_cloud"
                round_rows[-1]["round_stop_reason"] = stop_reason
                break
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
                if not enough_for_full_cloud(counter, names):
                    stop_reason = "reserved_final_cloud_margin_during_moves"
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
                    if not enough_for_full_cloud(counter, names):
                        stop_reason = "reserved_final_cloud_margin_during_moves"
                        break
                    trial, trial_value, move_status = D309.clipped_perturb(current, idx, sign, multiplier * step, lower, upper)
                    comp = counted_evaluate(mod, trial, "trial", counter)
                    gain = float(comp["lprob"] - current_comp["lprob"]) if comp["all_finite"] else math.nan
                    take = bool(comp["all_finite"] and gain > IMPROVEMENT_TOL)
                    trace_rows.append(
                        {
                            "seed": seed_name,
                            "appendix": d316_row.get("appendix", ""),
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
                            "eval_total_after_trial": counter["total"],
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
                if stop_reason == "reserved_final_cloud_margin_during_moves":
                    break
                if not accepted_move:
                    continue
            round_rows[-1]["accepted_this_round"] = accepted_this_round
            round_rows[-1]["round_lprob_gain"] = round_gain
            round_rows[-1]["eval_count_after_round"] = counter["total"]
            if stop_reason == "reserved_final_cloud_margin_during_moves":
                round_rows[-1]["round_stop_reason"] = stop_reason
                break
            if accepted_this_round == 0:
                stop_reason = "round_no_accepted_moves"
                round_rows[-1]["round_stop_reason"] = stop_reason
                break
            round_rows[-1]["round_stop_reason"] = "round_completed"

        if enough_for_full_cloud(counter, names):
            final_cloud_summary, final_cloud = deterministic_cloud(mod, current, names, seed_cloud_rows, float(current_comp["lprob"]), counter)
        else:
            final_cloud_summary, final_cloud = (
                {
                    "cloud_complete": False,
                    "cloud_point_count": 0,
                    "finite_cloud_count": 0,
                    "finite_cloud_rate": 0.0,
                    "improving_cloud_count": 0,
                    "improving_cloud_rate": 1.0,
                    "best_cloud_gain": math.nan,
                    "worst_cloud_gain": math.nan,
                    "top_improving_cloud_parameters": "",
                },
                [],
            )
            stop_reason = "no_capacity_for_final_cloud"
        for row in final_cloud:
            row["seed"] = seed_name
            row["appendix"] = d316_row.get("appendix", "")
        final_cloud_rows.extend(final_cloud)
        if cloud_pass(final_cloud_summary):
            status = "honest_budget_mode_continuation_pass"
        elif current_comp["all_finite"] and final_cloud_summary.get("cloud_complete", False) and total_gain >= -IMPROVEMENT_TOL:
            status = "honest_budget_mode_continuation_partial_warning"
        else:
            status = "honest_budget_mode_continuation_blocked"
        moved = np.abs(current - vector)
        moved_idx = np.where(moved > 1e-12)[0]
        top_moved = sorted([(names[i], float(moved[i])) for i in moved_idx], key=lambda item: item[1], reverse=True)[:20]
        summary.update(
            {
                "mode_continuation_status": status,
                "final_lprior": current_comp["lprior"],
                "final_llike": current_comp["llike"],
                "final_lprob": current_comp["lprob"],
                "final_lprob_gain_vs_d316": float(current_comp["lprob"] - base["lprob"]),
                "final_all_finite": current_comp["all_finite"],
                "honest_total_eval_count": counter["total"],
                "honest_base_eval_count": counter["base"],
                "honest_cloud_eval_count": counter["cloud"],
                "honest_trial_eval_count": counter["trial"],
                "accepted_move_count": accepted,
                "round_count": len(round_rows),
                "stop_reason": stop_reason,
                "hit_eval_cap": counter["total"] >= MAX_TOTAL_EVALS_PER_SEED,
                "moved_parameter_count": int(len(moved_idx)),
                "top_moved_parameters": ";".join(f"{name}:{delta:.8g}" for name, delta in top_moved),
                "final_cloud_complete": final_cloud_summary["cloud_complete"],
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
        eval_rows.append(
            {
                "seed": seed_name,
                "appendix": d316_row.get("appendix", ""),
                "d316_displayed_eval_count": d316_row.get("eval_count", math.nan),
                "honest_total_eval_count": counter["total"],
                "honest_base_eval_count": counter["base"],
                "honest_cloud_eval_count": counter["cloud"],
                "honest_trial_eval_count": counter["trial"],
                "max_total_evals_per_seed": MAX_TOTAL_EVALS_PER_SEED,
                "hit_eval_cap": counter["total"] >= MAX_TOTAL_EVALS_PER_SEED,
            }
        )
        json_path, npz_path = save_candidate(seed_name, names, current, summary)
        summary["candidate_json"] = rel(json_path)
        summary["candidate_npz"] = rel(npz_path)
        summary["candidate_json_sha256"] = sha256(json_path)
        summary["candidate_npz_sha256"] = sha256(npz_path)
    except Exception as exc:  # noqa: BLE001
        summary["setup_status"] = "ERROR"
        summary["mode_continuation_status"] = "blocked_exception"
        summary["error"] = f"{type(exc).__name__}: {exc}"
        summary["traceback_tail"] = traceback.format_exc().splitlines()[-80:]
    return summary, trace_rows, round_rows, final_cloud_rows, eval_rows


def build_route_rows(summaries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    routes: list[dict[str, Any]] = []
    for row in summaries:
        status = row.get("mode_continuation_status", "unknown")
        if status == "honest_budget_mode_continuation_pass":
            effect = "honest-budget deterministic continuation clears cloud screen and can nominate a separate covariance/sampler-smoke plan"
            next_action = "write bounded covariance/sampler-smoke plan with explicit nonclaims"
        elif status.startswith("honest_budget_mode_continuation_partial"):
            effect = "honest-budget continuation improves candidate but pre-sampler stationarity warning remains"
            next_action = "preserve Appendix I/J/K pre-sampler blocker or inspect whether top directions imply source/model-boundary issue"
        else:
            effect = "honest-budget continuation blocked"
            next_action = "inspect exact blocker before further Appendix I/J/K runtime work"
        routes.append(
            {
                "gate": row["seed"],
                "status": status,
                "evidence": (
                    f"gain_vs_d316={row.get('final_lprob_gain_vs_d316')} accepted={row.get('accepted_move_count')} "
                    f"honest_evals={row.get('honest_total_eval_count')} cloud_evals={row.get('honest_cloud_eval_count')} "
                    f"trial_evals={row.get('honest_trial_eval_count')} rounds={row.get('round_count')} "
                    f"stop={row.get('stop_reason')} final_finite={row.get('final_finite_cloud_count')}/{row.get('final_cloud_point_count')} "
                    f"final_improve_rate={row.get('final_improving_cloud_rate')} "
                    f"final_best_gain={row.get('final_best_cloud_gain')} top_remaining={row.get('final_top_improving_cloud_parameters', '')}"
                ),
                "committee_effect": effect,
                "nonclaim": "bounded deterministic continuation only; not certified mode, covariance, sampler, table, figure, or final BGS replication",
                "next_action": next_action,
            }
        )
    return routes


def write_markdown(verdict: str, summaries: list[dict[str, Any]], routes: list[dict[str, Any]]) -> None:
    summary_lines = "\n".join(
        f"- `{row['seed']}`: `{row.get('mode_continuation_status')}`, gain vs D316 `{row.get('final_lprob_gain_vs_d316')}`, accepted moves `{row.get('accepted_move_count')}`, honest evaluations `{row.get('honest_total_eval_count')}`, final cloud improving rate `{row.get('final_improving_cloud_rate')}`, final best gain `{row.get('final_best_cloud_gain')}`."
        for row in summaries
    )
    route_lines = "\n".join(
        f"| {row['gate']} | {row['status']} | {row['evidence']} | {row['committee_effect']} | {row['nonclaim']} | {row['next_action']} |"
        for row in routes
    )
    PHASE_RESULT.write_text(
        f"""# D341 Phase Result: Appendix I/J/K Honest-Budget Mode Continuation

Date: 2026-07-02

Verdict: `{verdict}`

D341 starts from D316 final candidates and continues the bounded deterministic
mode-construction route while counting every posterior-kernel evaluation:
base, cloud, and trial. It does not use pydsge optimizers, MCMC, posterior
sampling, covariance estimation, counterfactuals, table reconstruction, or
figure reconstruction.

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
        f"""# Senior-PI Readout: D341 Honest-Budget Mode Continuation

D341 verdict: `{verdict}`.

This run repairs D316's evaluation-accounting weakness and asks whether a
longer bounded deterministic continuation can clear the Appendix I/J/K local
stationarity screen. It remains a pre-sampler diagnostic, not posterior
evidence.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D341 Node 001: Honest-Budget Mode Continuation

- Node type: bounded deterministic Appendix I/J/K mode continuation.
- Verdict: `{verdict}`.
- Inputs: D316 final candidates, D316 final cloud scales, D309 setup path.
- Accounting repair: base, cloud, and trial posterior-kernel evaluations are
  all counted.
- Nonclaim: no certified posterior mode, covariance, MCMC, appendix table,
  appendix figure, OBC validation, structural effect-size, paper-error, or
  final full-BGS claim.
""",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in [RUN, LOCAL, NODE_DIR, Path(os.environ["MPLCONFIGDIR"]), Path(os.environ["NUMBA_CACHE_DIR"])]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D341",
        "objective": "Appendix I/J/K honest-budget deterministic mode continuation",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "max_rounds": MAX_ROUNDS,
        "top_directions_per_round": TOP_DIRECTIONS_PER_ROUND,
        "max_total_evals_per_seed": MAX_TOTAL_EVALS_PER_SEED,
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
    missing = [path for path in [PLAN, D309_SCRIPT, D316_RESULT, D316_FINAL_CLOUD] if not path.exists()]
    if missing:
        result.update({"verdict": "D341_APPENDIX_I_J_K_HONEST_BUDGET_MODE_CONTINUATION_BLOCKED", "missing": [rel(path) for path in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1
    d316 = json.loads(D316_RESULT.read_text(encoding="utf-8"))
    if d316.get("verdict") not in {
        "D316_APPENDIX_I_J_K_MODE_CONSTRUCTION_VIABILITY_PARTIAL",
        "D316_APPENDIX_I_J_K_MODE_CONSTRUCTION_VIABILITY_PASS",
    }:
        result.update({"verdict": "D341_APPENDIX_I_J_K_HONEST_BUDGET_MODE_CONTINUATION_BLOCKED", "blocker": "required_d316_state_not_met", "d316_verdict": d316.get("verdict")})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1

    global D309
    D309 = load_module(D309_SCRIPT, "d341_d309")
    cloud_by_seed = d316_cloud_rows_by_seed()

    summaries: list[dict[str, Any]] = []
    traces: list[dict[str, Any]] = []
    rounds: list[dict[str, Any]] = []
    final_clouds: list[dict[str, Any]] = []
    eval_rows: list[dict[str, Any]] = []
    for row in d316.get("summaries", []):
        summary, trace, round_rows, cloud_rows, eval_accounting = run_seed(row, cloud_by_seed.get(row["seed"], []))
        summaries.append(summary)
        traces.extend(trace)
        rounds.extend(round_rows)
        final_clouds.extend(cloud_rows)
        eval_rows.extend(eval_accounting)
    routes = build_route_rows(summaries)
    pass_count = sum(1 for row in summaries if row.get("mode_continuation_status") == "honest_budget_mode_continuation_pass")
    partial_count = sum(1 for row in summaries if str(row.get("mode_continuation_status", "")).startswith("honest_budget_mode_continuation_partial"))
    if summaries and pass_count == len(summaries):
        verdict = "D341_APPENDIX_I_J_K_HONEST_BUDGET_MODE_CONTINUATION_PASS"
    elif pass_count or partial_count:
        verdict = "D341_APPENDIX_I_J_K_HONEST_BUDGET_MODE_CONTINUATION_PARTIAL"
    else:
        verdict = "D341_APPENDIX_I_J_K_HONEST_BUDGET_MODE_CONTINUATION_BLOCKED"

    write_tsv(
        SUMMARY_TSV,
        summaries,
        [
            "seed",
            "appendix",
            "setup_status",
            "mode_continuation_status",
            "ndim",
            "loaded_rows",
            "base_lprob",
            "recorded_d316_lprob",
            "base_lprob_residual_abs",
            "base_all_finite",
            "d316_displayed_eval_count",
            "d316_final_lprob_gain_vs_d315",
            "d316_final_improving_cloud_rate",
            "d316_final_best_cloud_gain",
            "final_lprior",
            "final_llike",
            "final_lprob",
            "final_lprob_gain_vs_d316",
            "final_all_finite",
            "honest_total_eval_count",
            "honest_base_eval_count",
            "honest_cloud_eval_count",
            "honest_trial_eval_count",
            "accepted_move_count",
            "round_count",
            "stop_reason",
            "hit_eval_cap",
            "moved_parameter_count",
            "top_moved_parameters",
            "final_cloud_complete",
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
            "eval_total_after_trial",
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
            "pre_cloud_complete",
            "pre_top_improving_cloud_parameters",
            "accepted_this_round",
            "round_lprob_gain",
            "eval_count_before_cloud",
            "eval_count_after_cloud",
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
    write_tsv(EVAL_TSV, eval_rows, ["seed", "appendix", "d316_displayed_eval_count", "honest_total_eval_count", "honest_base_eval_count", "honest_cloud_eval_count", "honest_trial_eval_count", "max_total_evals_per_seed", "hit_eval_cap"])
    write_tsv(ROUTE_TSV, routes, ["gate", "status", "evidence", "committee_effect", "nonclaim", "next_action"])
    write_markdown(verdict, summaries, routes)

    artifacts = [PLAN, D309_SCRIPT, D316_RESULT, D316_FINAL_CLOUD, SUMMARY_TSV, TRACE_TSV, ROUND_TSV, FINAL_CLOUD_TSV, EVAL_TSV, ROUTE_TSV, PHASE_RESULT, SENIOR_READOUT, NODE_CARD]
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
            "evaluation_accounting": rel(EVAL_TSV),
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
