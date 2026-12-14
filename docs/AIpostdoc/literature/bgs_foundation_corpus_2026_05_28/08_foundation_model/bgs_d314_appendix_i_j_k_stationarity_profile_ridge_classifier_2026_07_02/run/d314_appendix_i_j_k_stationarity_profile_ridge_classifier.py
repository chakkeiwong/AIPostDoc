#!/usr/bin/env python3
"""D314 bounded profile/ridge classifier for Appendix I/J/K warnings.

This diagnostic profiles the post-D313 warm starts. It classifies why the
deterministic proposal-cloud stationarity warnings persist. It is not an
optimizer, posterior mode certificate, covariance certificate, sampler, or
appendix replication run.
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

PLAN = ROOT / "docs/plans/bgs_d314_appendix_i_j_k_stationarity_profile_ridge_classifier_plan_2026_07_02.md"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D313_RESULT = BASE / "bgs_d313_appendix_i_j_k_bounded_stationarity_repair_2026_07_02/run/d313_appendix_i_j_k_bounded_stationarity_repair_result.json"
D313_POST_CLOUD = BASE / "bgs_d313_appendix_i_j_k_bounded_stationarity_repair_2026_07_02/run/d313_post_repair_proposal_cloud_table.tsv"

RESULT_JSON = RUN / "d314_appendix_i_j_k_stationarity_profile_ridge_classifier_result.json"
SUMMARY_TSV = RUN / "d314_stationarity_profile_seed_summary.tsv"
PROFILE_TSV = RUN / "d314_profile_1d_table.tsv"
HALF_PROFILE_TSV = RUN / "d314_profile_half_scale_table.tsv"
PAIR_TSV = RUN / "d314_pair_profile_table.tsv"
DIRECTION_TSV = RUN / "d314_direction_classifier_table.tsv"
ROUTE_TSV = RUN / "d314_appendix_i_j_k_profile_ridge_route_matrix.tsv"
MANIFEST_TSV = RUN / "d314_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d314_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d314.md"
NODE_CARD = NODE_DIR / "d314_node_001_profile_ridge_classifier.md"

TOP_DIRECTION_COUNT = 8
PROFILE_MULTIPLIERS = [-2.0, -1.0, -0.5, 0.0, 0.5, 1.0, 2.0]
PAIR_MULTIPLIERS = [0.0, 1.0, 2.0]
MAX_EVALS_PER_SEED = 180
IMPROVEMENT_TOL = 1e-4
MATERIAL_GAIN = 1.0
SMALL_GAIN = 0.1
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
    names = [str(name) for name in payload["parameter_names"]]
    vector = np.asarray(payload["repaired_vector"], dtype=float)
    return names, vector, dict(payload.get("summary", {}))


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
        seed_rows.sort(key=lambda row: safe_float(row.get("gain_vs_center", "nan")), reverse=True)
    return rows


def select_top_directions(seed_rows: list[dict[str, str]]) -> list[dict[str, Any]]:
    chosen: list[dict[str, Any]] = []
    seen: set[int] = set()
    for row in seed_rows:
        gain = safe_float(row.get("gain_vs_center", "nan"))
        idx = safe_int(row.get("parameter_index"))
        if idx in seen or idx < 0:
            continue
        if row.get("all_finite") != "True" or not math.isfinite(gain) or gain <= IMPROVEMENT_TOL:
            continue
        scale = safe_float(row.get("proposal_scale", "nan"))
        if not math.isfinite(scale) or scale <= 0:
            continue
        direction = str(row.get("direction", ""))
        if direction not in {"minus", "plus"}:
            continue
        chosen.append(
            {
                "parameter_index": idx,
                "parameter": row.get("parameter", f"idx_{idx}"),
                "direction": direction,
                "direction_sign": -1 if direction == "minus" else 1,
                "proposal_scale": scale,
                "d313_cloud_gain": gain,
                "scale_source": row.get("scale_source", ""),
            }
        )
        seen.add(idx)
        if len(chosen) >= TOP_DIRECTION_COUNT:
            break
    return chosen


def signed_perturb(center: np.ndarray, idx: int, signed_step: float, lower: float, upper: float) -> tuple[np.ndarray, float, str]:
    if signed_step == 0.0:
        return center.copy(), float(center[idx]), "center"
    sign = 1 if signed_step > 0 else -1
    return D309.clipped_perturb(center, idx, sign, abs(float(signed_step)), lower, upper)


def profile_direction(
    mod: Any,
    center: np.ndarray,
    center_lprob: float,
    bounds: list[tuple[float, float]],
    direction: dict[str, Any],
    scale_factor: float,
) -> tuple[list[dict[str, Any]], dict[str, Any], int]:
    idx = int(direction["parameter_index"])
    lower, upper = bounds[idx]
    rows: list[dict[str, Any]] = []
    eval_count = 0
    for mult in PROFILE_MULTIPLIERS:
        signed_step = float(mult) * float(scale_factor) * int(direction["direction_sign"]) * float(direction["proposal_scale"])
        trial, trial_value, move_status = signed_perturb(center, idx, signed_step, lower, upper)
        if mult == 0.0:
            comp = {"lprior": math.nan, "llike": math.nan, "lprob": center_lprob, "all_finite": True, "error": ""}
        else:
            comp = evaluate(mod, trial)
            eval_count += 1
        gain = float(comp["lprob"] - center_lprob) if comp["all_finite"] else math.nan
        rows.append(
            {
                "parameter_index": idx,
                "parameter": direction["parameter"],
                "d313_direction": direction["direction"],
                "d313_cloud_gain": direction["d313_cloud_gain"],
                "scale_factor": scale_factor,
                "multiplier": mult,
                "proposal_scale": direction["proposal_scale"],
                "signed_step": signed_step,
                "center_value": float(center[idx]),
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
    finite_rows = [row for row in rows if row["all_finite"]]
    finite_rate = len(finite_rows) / len(rows) if rows else 0.0
    finite_noncenter = [row for row in finite_rows if row["multiplier"] != 0.0]
    best = max(finite_rows, key=lambda row: row["gain_vs_center"]) if finite_rows else {}
    same_rows = [row for row in finite_noncenter if row["multiplier"] > 0.0]
    opposite_rows = [row for row in finite_noncenter if row["multiplier"] < 0.0]
    same_best = max([row["gain_vs_center"] for row in same_rows], default=math.nan)
    opposite_best = max([row["gain_vs_center"] for row in opposite_rows], default=math.nan)
    clipping_rate = sum(1 for row in rows if row["move_status"] == "clipped") / len(rows) if rows else 0.0
    best_gain = float(best.get("gain_vs_center", math.nan))
    best_mult = float(best.get("multiplier", math.nan))
    if finite_rate < 0.8:
        shape = "profile_nonfinite"
    elif clipping_rate >= 0.5:
        shape = "boundary_artifact"
    elif not math.isfinite(best_gain) or best_gain <= IMPROVEMENT_TOL:
        shape = "center_locally_stationary_at_profile_scale"
    elif math.isfinite(same_best) and math.isfinite(opposite_best) and same_best > MATERIAL_GAIN and opposite_best > MATERIAL_GAIN:
        shape = "two_sided_improvement_saddle_or_ridge"
    elif best_mult == 2.0 and same_best > MATERIAL_GAIN:
        shape = "one_dimensional_climb_continues"
    elif best_mult in {0.5, 1.0} and same_best > IMPROVEMENT_TOL:
        shape = "nearby_one_dimensional_peak_candidate"
    elif best_mult < 0.0 and opposite_best > IMPROVEMENT_TOL:
        shape = "direction_reversal_or_center_off"
    else:
        shape = "weak_or_mixed_profile"
    summary = {
        "parameter_index": idx,
        "parameter": direction["parameter"],
        "d313_direction": direction["direction"],
        "scale_factor": scale_factor,
        "d313_cloud_gain": direction["d313_cloud_gain"],
        "finite_rate": finite_rate,
        "best_gain": best_gain,
        "best_multiplier": best_mult,
        "same_direction_best_gain": same_best,
        "opposite_direction_best_gain": opposite_best,
        "clipping_rate": clipping_rate,
        "shape_class": shape,
    }
    return rows, summary, eval_count


def build_pairs(directions: list[dict[str, Any]]) -> list[tuple[dict[str, Any], dict[str, Any], str]]:
    pairs: list[tuple[dict[str, Any], dict[str, Any], str]] = []
    by_name = {row["parameter"]: row for row in directions}
    natural_names = [
        ("rootb1", "rootb2"),
        ("rootk1", "rootk2"),
        ("sig_qe_b", "sig_qe_k"),
        ("rho_w", "zeta_w"),
        ("rho_u", "sig_u"),
        ("mu_w", "zeta_w"),
        ("rho_i", "sig_i"),
    ]
    seen: set[tuple[int, int]] = set()
    for left, right in natural_names:
        if left in by_name and right in by_name:
            a = by_name[left]
            b = by_name[right]
            key = tuple(sorted([a["parameter_index"], b["parameter_index"]]))
            if key not in seen:
                pairs.append((a, b, "natural_pair"))
                seen.add(key)
    for i in range(0, min(len(directions), TOP_DIRECTION_COUNT - 1), 2):
        a = directions[i]
        b = directions[i + 1]
        key = tuple(sorted([a["parameter_index"], b["parameter_index"]]))
        if a["parameter_index"] != b["parameter_index"] and key not in seen:
            pairs.append((a, b, "top_rank_pair"))
            seen.add(key)
        if len(pairs) >= 5:
            break
    return pairs[:5]


def profile_pair(
    mod: Any,
    center: np.ndarray,
    center_lprob: float,
    bounds: list[tuple[float, float]],
    first: dict[str, Any],
    second: dict[str, Any],
    one_d_best: dict[int, float],
    pair_source: str,
) -> tuple[list[dict[str, Any]], dict[str, Any], int]:
    rows: list[dict[str, Any]] = []
    eval_count = 0
    idx_a = int(first["parameter_index"])
    idx_b = int(second["parameter_index"])
    lower_a, upper_a = bounds[idx_a]
    lower_b, upper_b = bounds[idx_b]
    for mult_a in PAIR_MULTIPLIERS:
        for mult_b in PAIR_MULTIPLIERS:
            trial = center.copy()
            step_a = float(mult_a) * int(first["direction_sign"]) * float(first["proposal_scale"])
            trial, value_a, status_a = signed_perturb(trial, idx_a, step_a, lower_a, upper_a)
            step_b = float(mult_b) * int(second["direction_sign"]) * float(second["proposal_scale"])
            trial, value_b, status_b = signed_perturb(trial, idx_b, step_b, lower_b, upper_b)
            if mult_a == 0.0 and mult_b == 0.0:
                comp = {"lprior": math.nan, "llike": math.nan, "lprob": center_lprob, "all_finite": True, "error": ""}
            else:
                comp = evaluate(mod, trial)
                eval_count += 1
            gain = float(comp["lprob"] - center_lprob) if comp["all_finite"] else math.nan
            rows.append(
                {
                    "pair_source": pair_source,
                    "parameter_a_index": idx_a,
                    "parameter_a": first["parameter"],
                    "direction_a": first["direction"],
                    "multiplier_a": mult_a,
                    "trial_value_a": value_a,
                    "move_status_a": status_a,
                    "parameter_b_index": idx_b,
                    "parameter_b": second["parameter"],
                    "direction_b": second["direction"],
                    "multiplier_b": mult_b,
                    "trial_value_b": value_b,
                    "move_status_b": status_b,
                    "lprior": comp["lprior"],
                    "llike": comp["llike"],
                    "lprob": comp["lprob"],
                    "gain_vs_center": gain,
                    "all_finite": comp["all_finite"],
                    "error": comp["error"],
                }
            )
    finite_rows = [row for row in rows if row["all_finite"]]
    best = max(finite_rows, key=lambda row: row["gain_vs_center"]) if finite_rows else {}
    best_gain = float(best.get("gain_vs_center", math.nan))
    best_mult_a = float(best.get("multiplier_a", math.nan))
    best_mult_b = float(best.get("multiplier_b", math.nan))
    best_individual = max(one_d_best.get(idx_a, 0.0), one_d_best.get(idx_b, 0.0))
    synergy = best_gain - best_individual if math.isfinite(best_gain) else math.nan
    clipping_rate = sum(
        1
        for row in rows
        if row["move_status_a"] == "clipped" or row["move_status_b"] == "clipped"
    ) / len(rows) if rows else 0.0
    if len(finite_rows) / len(rows) < 0.8:
        pair_class = "pair_nonfinite"
    elif clipping_rate >= 0.5:
        pair_class = "pair_boundary_artifact"
    elif math.isfinite(synergy) and synergy > MATERIAL_GAIN and not (best_mult_a == 2.0 and best_mult_b == 2.0):
        pair_class = "joint_profile_synergy"
    elif best_mult_a == 2.0 and best_mult_b == 2.0 and best_gain > MATERIAL_GAIN:
        pair_class = "two_dimensional_climb_continues"
    elif best_gain <= IMPROVEMENT_TOL:
        pair_class = "pair_center_stationary"
    else:
        pair_class = "pair_additive_or_weak"
    summary = {
        "pair_source": pair_source,
        "parameter_a": first["parameter"],
        "parameter_b": second["parameter"],
        "best_gain": best_gain,
        "best_multiplier_a": best_mult_a,
        "best_multiplier_b": best_mult_b,
        "best_individual_gain": best_individual,
        "synergy_gain": synergy,
        "finite_rate": len(finite_rows) / len(rows) if rows else 0.0,
        "clipping_rate": clipping_rate,
        "pair_class": pair_class,
    }
    return rows, summary, eval_count


def classify_seed(direction_summaries: list[dict[str, Any]], half_summaries: dict[int, dict[str, Any]], pair_summaries: list[dict[str, Any]]) -> tuple[str, str]:
    if not direction_summaries:
        return "blocked_no_profile_directions", "no finite post-D313 improving directions were available for classification"
    boundary_count = sum(1 for row in direction_summaries if row["shape_class"] == "boundary_artifact")
    nonfinite_count = sum(1 for row in direction_summaries if row["shape_class"] == "profile_nonfinite")
    two_sided_count = sum(1 for row in direction_summaries if row["shape_class"] == "two_sided_improvement_saddle_or_ridge")
    climb_count = sum(1 for row in direction_summaries if row["shape_class"] == "one_dimensional_climb_continues")
    nearby_count = sum(1 for row in direction_summaries if row["shape_class"] == "nearby_one_dimensional_peak_candidate")
    material_count = sum(1 for row in direction_summaries if row.get("best_gain", 0.0) > MATERIAL_GAIN)
    scale_artifact_count = 0
    half_persistent_count = 0
    for row in direction_summaries:
        half = half_summaries.get(int(row["parameter_index"]), {})
        if row.get("best_gain", 0.0) > MATERIAL_GAIN and half.get("best_gain", 0.0) <= SMALL_GAIN:
            scale_artifact_count += 1
        if half.get("best_gain", 0.0) > SMALL_GAIN:
            half_persistent_count += 1
    joint_synergy_count = sum(1 for row in pair_summaries if row["pair_class"] == "joint_profile_synergy")
    pair_climb_count = sum(1 for row in pair_summaries if row["pair_class"] == "two_dimensional_climb_continues")
    if nonfinite_count:
        label = "profile_inconclusive_nonfinite"
    elif boundary_count >= max(2, len(direction_summaries) // 2):
        label = "boundary_artifact"
    elif scale_artifact_count >= max(2, len(direction_summaries) // 2):
        label = "scale_artifact"
    elif climb_count >= 3 and half_persistent_count >= 3:
        label = "candidate_repair_insufficiency"
    elif two_sided_count >= 2 or joint_synergy_count >= 2:
        label = "ridge_or_profile_geometry"
    elif (two_sided_count or joint_synergy_count) and (climb_count or nearby_count):
        label = "mixed_geometry"
    elif climb_count or nearby_count:
        label = "one_dimensional_climb"
    elif material_count:
        label = "weak_or_mixed_profile_geometry"
    else:
        label = "center_locally_stationary_at_profile_scale"
    rationale = (
        f"material_profiles={material_count}; one_dimensional_climbs={climb_count}; "
        f"nearby_peaks={nearby_count}; two_sided={two_sided_count}; "
        f"joint_synergy_pairs={joint_synergy_count}; pair_climbs={pair_climb_count}; "
        f"scale_artifact_candidates={scale_artifact_count}; half_scale_persistent={half_persistent_count}; "
        f"boundary_profiles={boundary_count}; nonfinite_profiles={nonfinite_count}"
    )
    return label, rationale


def save_classifier_payload(seed: str, payload: dict[str, Any]) -> Path:
    LOCAL.mkdir(parents=True, exist_ok=True)
    path = LOCAL / f"{candidate_name(seed)}_profile_ridge_classifier.json"
    path.write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    return path


def run_seed(d313_row: dict[str, Any], cloud_rows: list[dict[str, str]]) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    seed_name = d313_row["seed"]
    profile_rows: list[dict[str, Any]] = []
    half_profile_rows: list[dict[str, Any]] = []
    pair_rows: list[dict[str, Any]] = []
    direction_rows: list[dict[str, Any]] = []
    pair_summary_rows: list[dict[str, Any]] = []
    summary: dict[str, Any] = {
        "seed": seed_name,
        "appendix": d313_row.get("appendix", ""),
        "setup_status": "not_run",
        "classifier_status": "not_run",
        "error": "",
        "traceback_tail": [],
    }
    try:
        names, center, repaired_summary = load_repaired(ROOT / d313_row["repaired_json"])
        seed = find_seed(seed_name)
        mod, loaded = D309.setup_model(seed)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if prior_names != names:
            summary.update({"setup_status": "OK", "classifier_status": "blocked_parameter_name_mismatch"})
            return summary, profile_rows, half_profile_rows, pair_rows, direction_rows, pair_summary_rows
        center_comp = evaluate(mod, center)
        recorded = float(repaired_summary.get("repaired_lprob", math.nan))
        residual = float(center_comp["lprob"] - recorded) if center_comp["all_finite"] and math.isfinite(recorded) else math.nan
        summary.update(
            {
                "setup_status": "OK",
                "ndim": len(names),
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                "center_lprior": center_comp["lprior"],
                "center_llike": center_comp["llike"],
                "center_lprob": center_comp["lprob"],
                "recorded_d313_lprob": recorded,
                "center_lprob_residual_abs": abs(residual) if math.isfinite(residual) else math.nan,
                "center_all_finite": center_comp["all_finite"],
                "center_error": center_comp["error"],
                "d313_repaired_lprob_gain": repaired_summary.get("repaired_lprob_gain", math.nan),
                "d313_post_improving_cloud_rate": repaired_summary.get("post_improving_cloud_rate", math.nan),
                "d313_post_best_cloud_gain": repaired_summary.get("post_best_cloud_gain", math.nan),
            }
        )
        if not center_comp["all_finite"]:
            summary["classifier_status"] = "blocked_nonfinite_d313_center"
            return summary, profile_rows, half_profile_rows, pair_rows, direction_rows, pair_summary_rows
        if not (math.isfinite(summary["center_lprob_residual_abs"]) and summary["center_lprob_residual_abs"] <= LPROB_RESIDUAL_TOL):
            summary["classifier_status"] = "blocked_lprob_residual"
            return summary, profile_rows, half_profile_rows, pair_rows, direction_rows, pair_summary_rows
        directions = select_top_directions(cloud_rows)
        if not directions:
            summary["classifier_status"] = "blocked_no_finite_improving_directions"
            return summary, profile_rows, half_profile_rows, pair_rows, direction_rows, pair_summary_rows
        bounds = D309.bounds_for(mod, len(names))
        eval_count = 1
        full_summaries: list[dict[str, Any]] = []
        half_summaries_by_idx: dict[int, dict[str, Any]] = {}
        one_d_best: dict[int, float] = {}
        for direction in directions:
            rows, full, used = profile_direction(mod, center, float(center_comp["lprob"]), bounds, direction, 1.0)
            eval_count += used
            for row in rows:
                row["seed"] = seed_name
                row["appendix"] = d313_row.get("appendix", "")
            profile_rows.extend(rows)
            full_summaries.append(full)
            one_d_best[int(full["parameter_index"])] = max(0.0, float(full.get("best_gain", 0.0)))
            rows_half, half, used_half = profile_direction(mod, center, float(center_comp["lprob"]), bounds, direction, 0.5)
            eval_count += used_half
            for row in rows_half:
                row["seed"] = seed_name
                row["appendix"] = d313_row.get("appendix", "")
            half_profile_rows.extend(rows_half)
            half_summaries_by_idx[int(half["parameter_index"])] = half
            direction_rows.append(
                {
                    "seed": seed_name,
                    "appendix": d313_row.get("appendix", ""),
                    "parameter_index": full["parameter_index"],
                    "parameter": full["parameter"],
                    "d313_direction": full["d313_direction"],
                    "d313_cloud_gain": full["d313_cloud_gain"],
                    "full_best_gain": full["best_gain"],
                    "full_best_multiplier": full["best_multiplier"],
                    "full_same_direction_best_gain": full["same_direction_best_gain"],
                    "full_opposite_direction_best_gain": full["opposite_direction_best_gain"],
                    "full_shape_class": full["shape_class"],
                    "half_best_gain": half["best_gain"],
                    "half_best_multiplier": half["best_multiplier"],
                    "half_shape_class": half["shape_class"],
                    "full_clipping_rate": full["clipping_rate"],
                    "half_clipping_rate": half["clipping_rate"],
                    "scale_artifact_candidate": bool(full["best_gain"] > MATERIAL_GAIN and half["best_gain"] <= SMALL_GAIN),
                }
            )
        if eval_count > MAX_EVALS_PER_SEED:
            summary["classifier_status"] = "blocked_eval_cap_exceeded_before_pairs"
            return summary, profile_rows, half_profile_rows, pair_rows, direction_rows, pair_summary_rows
        pairs = build_pairs(directions)
        for first, second, pair_source in pairs:
            if eval_count >= MAX_EVALS_PER_SEED:
                break
            rows, pair_summary, used = profile_pair(mod, center, float(center_comp["lprob"]), bounds, first, second, one_d_best, pair_source)
            eval_count += used
            for row in rows:
                row["seed"] = seed_name
                row["appendix"] = d313_row.get("appendix", "")
            pair_rows.extend(rows)
            pair_summary = {"seed": seed_name, "appendix": d313_row.get("appendix", ""), **pair_summary}
            pair_summary_rows.append(pair_summary)
        label, rationale = classify_seed(full_summaries, half_summaries_by_idx, pair_summary_rows)
        max_full_gain = max([float(row["best_gain"]) for row in full_summaries], default=math.nan)
        max_half_gain = max([float(row["best_gain"]) for row in half_summaries_by_idx.values()], default=math.nan)
        max_pair_gain = max([float(row["best_gain"]) for row in pair_summary_rows], default=math.nan)
        top_profiles = sorted(full_summaries, key=lambda row: float(row["best_gain"]), reverse=True)[:5]
        top_profile_text = ";".join(
            f"{row['parameter']}:{row['d313_direction']}:{row['best_gain']:.8g}@{row['best_multiplier']}"
            for row in top_profiles
        )
        status = "classified_" + label
        summary.update(
            {
                "classifier_status": status,
                "profile_classification": label,
                "classification_rationale": rationale,
                "top_direction_count": len(directions),
                "pair_count": len(pair_summary_rows),
                "eval_count": eval_count,
                "hit_eval_cap": eval_count >= MAX_EVALS_PER_SEED,
                "max_full_profile_gain": max_full_gain,
                "max_half_profile_gain": max_half_gain,
                "max_pair_profile_gain": max_pair_gain,
                "top_profile_gains": top_profile_text,
                "material_profile_count": sum(1 for row in full_summaries if float(row["best_gain"]) > MATERIAL_GAIN),
                "one_dimensional_climb_count": sum(1 for row in full_summaries if row["shape_class"] == "one_dimensional_climb_continues"),
                "two_sided_profile_count": sum(1 for row in full_summaries if row["shape_class"] == "two_sided_improvement_saddle_or_ridge"),
                "joint_pair_count": sum(1 for row in pair_summary_rows if row["pair_class"] in {"joint_profile_synergy", "two_dimensional_climb_continues"}),
                "joint_synergy_pair_count": sum(1 for row in pair_summary_rows if row["pair_class"] == "joint_profile_synergy"),
                "two_dimensional_climb_pair_count": sum(1 for row in pair_summary_rows if row["pair_class"] == "two_dimensional_climb_continues"),
                "scale_artifact_candidate_count": sum(1 for row in direction_rows if row["scale_artifact_candidate"]),
            }
        )
        classifier_json = save_classifier_payload(
            seed_name,
            {
                "seed": seed_name,
                "summary": summary,
                "direction_summaries": direction_rows,
                "pair_summaries": pair_summary_rows,
                "nonclaims": [
                    "not_posterior_mode",
                    "not_covariance_matrix",
                    "not_mcmc",
                    "not_appendix_table_or_figure_replication",
                ],
            },
        )
        summary["classifier_json"] = rel(classifier_json)
        summary["classifier_json_sha256"] = sha256(classifier_json)
    except Exception as exc:  # noqa: BLE001
        summary["setup_status"] = "ERROR"
        summary["classifier_status"] = "blocked_exception"
        summary["error"] = f"{type(exc).__name__}: {exc}"
        summary["traceback_tail"] = traceback.format_exc().splitlines()[-80:]
    return summary, profile_rows, half_profile_rows, pair_rows, direction_rows, pair_summary_rows


def build_route_rows(summaries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for row in summaries:
        label = row.get("profile_classification", "unknown")
        if label in {"candidate_repair_insufficiency", "one_dimensional_climb"}:
            effect = "MCMC remains blocked; next work is another bounded source-backed candidate repair or a mode protocol, not a sampler launch"
            next_action = "continue bounded repair/mode construction using the named profile directions"
        elif label in {"ridge_or_profile_geometry", "mixed_geometry", "weak_or_mixed_profile_geometry"}:
            effect = "MCMC remains blocked; persistent warning is profile/ridge geometry requiring ridge-aware mode protocol or explicit blocker"
            next_action = "write ridge-aware warm-start or blocker plan before posterior work"
        elif label == "scale_artifact":
            effect = "MCMC remains blocked until proposal scale contract is recalibrated"
            next_action = "recalibrate proposal scale and rerun cloud/profile checks"
        elif label == "boundary_artifact":
            effect = "MCMC remains blocked pending prior/bounds/source support inspection"
            next_action = "inspect prior bounds and source priors for clipped dimensions"
        else:
            effect = "classification incomplete; preserve pre-sampler blocker"
            next_action = "inspect D314 rows and repair the classifier or source seed"
        rows.append(
            {
                "gate": row["seed"],
                "status": row.get("classifier_status", "unknown"),
                "classification": label,
                "evidence": (
                    f"max_full_gain={row.get('max_full_profile_gain')} "
                    f"max_half_gain={row.get('max_half_profile_gain')} "
                    f"max_pair_gain={row.get('max_pair_profile_gain')} "
                    f"material_profiles={row.get('material_profile_count')} "
                    f"climbs={row.get('one_dimensional_climb_count')} "
                    f"two_sided={row.get('two_sided_profile_count')} "
                    f"joint_pairs={row.get('joint_pair_count')} "
                    f"joint_synergy_pairs={row.get('joint_synergy_pair_count')} "
                    f"pair_climbs={row.get('two_dimensional_climb_pair_count')} "
                    f"scale_artifacts={row.get('scale_artifact_candidate_count')} "
                    f"top_profiles={row.get('top_profile_gains', '')}"
                ),
                "committee_effect": effect,
                "nonclaim": "bounded profile/ridge classifier only; not a certified mode, covariance, sampler, table, figure, or final BGS replication",
                "next_action": next_action,
            }
        )
    return rows


def write_markdown(verdict: str, summaries: list[dict[str, Any]], routes: list[dict[str, Any]]) -> None:
    summary_lines = "\n".join(
        f"- `{row['seed']}`: `{row.get('profile_classification')}`, max full-profile gain `{row.get('max_full_profile_gain')}`, max half-scale gain `{row.get('max_half_profile_gain')}`, top profiles `{row.get('top_profile_gains')}`."
        for row in summaries
    )
    route_lines = "\n".join(
        f"| {row['gate']} | {row['status']} | {row['classification']} | {row['evidence']} | {row['committee_effect']} | {row['nonclaim']} | {row['next_action']} |"
        for row in routes
    )
    PHASE_RESULT.write_text(
        f"""# D314 Phase Result: Appendix I/J/K Stationarity Profile-Ridge Classifier

Date: 2026-07-02

Verdict: `{verdict}`

D314 responds to the persistent D313 post-repair stationarity warnings. It
profiles the top remaining improving directions and a bounded set of 2D pairs.
It does not optimize, run MCMC, estimate a covariance matrix, certify a mode,
or replicate appendix tables or figures.

## Seed Results

{summary_lines}

## Route Matrix

| seed | status | classification | evidence | committee effect | nonclaim | next action |
| --- | --- | --- | --- | --- | --- | --- |
{route_lines}
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D314 Profile-Ridge Classifier

D314 verdict: `{verdict}`.

The important committee-facing result is not that Appendix I/J/K posterior work
is solved. It is that the post-D313 warning now has a named geometry class for
each warm start. Any next posterior or sampler work remains blocked until the
named geometry is addressed by a bounded repair/mode protocol or explicitly
accepted as a non-replication boundary.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D314 Node 001: Profile-Ridge Classifier

- Node type: bounded 1D/2D local profile classifier around D313 warm starts.
- Verdict: `{verdict}`.
- Inputs: D313 repaired candidates, D313 post-repair cloud table, D309 setup path.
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
        "phase": "D314",
        "objective": "Appendix I/J/K bounded stationarity profile-ridge classifier",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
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
    missing = [path for path in [PLAN, D309_SCRIPT, D313_RESULT, D313_POST_CLOUD] if not path.exists()]
    if missing:
        result.update({"verdict": "D314_APPENDIX_I_J_K_PROFILE_RIDGE_CLASSIFIER_BLOCKED", "missing": [rel(path) for path in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1
    d313 = json.loads(D313_RESULT.read_text(encoding="utf-8"))
    if d313.get("verdict") != "D313_APPENDIX_I_J_K_STATIONARITY_REPAIR_PARTIAL":
        result.update(
            {
                "verdict": "D314_APPENDIX_I_J_K_PROFILE_RIDGE_CLASSIFIER_BLOCKED",
                "blocker": "required_d313_partial_state_not_met",
                "d313_verdict": d313.get("verdict"),
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1

    global D309
    D309 = load_module(D309_SCRIPT, "d314_d309")
    cloud_by_seed = post_cloud_rows_by_seed()

    summaries: list[dict[str, Any]] = []
    profile_rows: list[dict[str, Any]] = []
    half_rows: list[dict[str, Any]] = []
    pair_rows: list[dict[str, Any]] = []
    direction_rows: list[dict[str, Any]] = []
    pair_summary_rows: list[dict[str, Any]] = []
    for row in d313.get("summaries", []):
        summary, profiles, half_profiles, pairs, directions, pair_summaries = run_seed(row, cloud_by_seed.get(row["seed"], []))
        summaries.append(summary)
        profile_rows.extend(profiles)
        half_rows.extend(half_profiles)
        pair_rows.extend(pairs)
        direction_rows.extend(directions)
        pair_summary_rows.extend(pair_summaries)
    routes = build_route_rows(summaries)
    classified_count = sum(1 for row in summaries if str(row.get("classifier_status", "")).startswith("classified_"))
    blocked_count = len(summaries) - classified_count
    if classified_count == len(summaries):
        verdict = "D314_APPENDIX_I_J_K_PROFILE_RIDGE_CLASSIFIER_PASS"
    elif classified_count:
        verdict = "D314_APPENDIX_I_J_K_PROFILE_RIDGE_CLASSIFIER_PARTIAL"
    else:
        verdict = "D314_APPENDIX_I_J_K_PROFILE_RIDGE_CLASSIFIER_BLOCKED"

    write_tsv(
        SUMMARY_TSV,
        summaries,
        [
            "seed",
            "appendix",
            "setup_status",
            "classifier_status",
            "profile_classification",
            "classification_rationale",
            "ndim",
            "loaded_rows",
            "center_lprob",
            "recorded_d313_lprob",
            "center_lprob_residual_abs",
            "center_all_finite",
            "d313_repaired_lprob_gain",
            "d313_post_improving_cloud_rate",
            "d313_post_best_cloud_gain",
            "top_direction_count",
            "pair_count",
            "eval_count",
            "hit_eval_cap",
            "max_full_profile_gain",
            "max_half_profile_gain",
            "max_pair_profile_gain",
            "material_profile_count",
            "one_dimensional_climb_count",
            "two_sided_profile_count",
            "joint_pair_count",
            "joint_synergy_pair_count",
            "two_dimensional_climb_pair_count",
            "scale_artifact_candidate_count",
            "top_profile_gains",
            "classifier_json",
            "classifier_json_sha256",
            "error",
            "center_error",
        ],
    )
    profile_fields = [
        "seed",
        "appendix",
        "parameter_index",
        "parameter",
        "d313_direction",
        "d313_cloud_gain",
        "scale_factor",
        "multiplier",
        "proposal_scale",
        "signed_step",
        "center_value",
        "trial_value",
        "lprior",
        "llike",
        "lprob",
        "gain_vs_center",
        "all_finite",
        "move_status",
        "error",
    ]
    write_tsv(PROFILE_TSV, profile_rows, profile_fields)
    write_tsv(HALF_PROFILE_TSV, half_rows, profile_fields)
    write_tsv(
        PAIR_TSV,
        pair_rows,
        [
            "seed",
            "appendix",
            "pair_source",
            "parameter_a_index",
            "parameter_a",
            "direction_a",
            "multiplier_a",
            "trial_value_a",
            "move_status_a",
            "parameter_b_index",
            "parameter_b",
            "direction_b",
            "multiplier_b",
            "trial_value_b",
            "move_status_b",
            "lprior",
            "llike",
            "lprob",
            "gain_vs_center",
            "all_finite",
            "error",
        ],
    )
    write_tsv(
        DIRECTION_TSV,
        direction_rows,
        [
            "seed",
            "appendix",
            "parameter_index",
            "parameter",
            "d313_direction",
            "d313_cloud_gain",
            "full_best_gain",
            "full_best_multiplier",
            "full_same_direction_best_gain",
            "full_opposite_direction_best_gain",
            "full_shape_class",
            "half_best_gain",
            "half_best_multiplier",
            "half_shape_class",
            "full_clipping_rate",
            "half_clipping_rate",
            "scale_artifact_candidate",
        ],
    )
    write_tsv(
        ROUTE_TSV,
        routes,
        ["gate", "status", "classification", "evidence", "committee_effect", "nonclaim", "next_action"],
    )
    write_markdown(verdict, summaries, routes)

    artifacts = [
        PLAN,
        D309_SCRIPT,
        D313_RESULT,
        D313_POST_CLOUD,
        SUMMARY_TSV,
        PROFILE_TSV,
        HALF_PROFILE_TSV,
        PAIR_TSV,
        DIRECTION_TSV,
        ROUTE_TSV,
        PHASE_RESULT,
        SENIOR_READOUT,
        NODE_CARD,
    ]
    artifacts.extend(ROOT / row["classifier_json"] for row in summaries if row.get("classifier_json"))
    manifest = [
        {"artifact": path.name, "path": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else "", "bytes": path.stat().st_size if path.exists() else 0}
        for path in artifacts
    ]
    write_tsv(MANIFEST_TSV, manifest, ["artifact", "path", "exists", "sha256", "bytes"])
    labels = {row.get("profile_classification", "unknown"): sum(1 for other in summaries if other.get("profile_classification", "unknown") == row.get("profile_classification", "unknown")) for row in summaries}
    result.update(
        {
            "verdict": verdict,
            "seed_count": len(summaries),
            "classified_count": classified_count,
            "blocked_count": blocked_count,
            "classification_counts": labels,
            "summaries": summaries,
            "summary_table": rel(SUMMARY_TSV),
            "profile_table": rel(PROFILE_TSV),
            "half_profile_table": rel(HALF_PROFILE_TSV),
            "pair_profile_table": rel(PAIR_TSV),
            "direction_classifier_table": rel(DIRECTION_TSV),
            "route_matrix": rel(ROUTE_TSV),
            "artifact_manifest": rel(MANIFEST_TSV),
            "phase_result": rel(PHASE_RESULT),
            "senior_readout": rel(SENIOR_READOUT),
            "wall_time_seconds": round(time.time() - started, 6),
        }
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0 if classified_count else 2


if __name__ == "__main__":
    raise SystemExit(main())
