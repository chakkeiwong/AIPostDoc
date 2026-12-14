#!/usr/bin/env python3
"""D346 bounded continuation from Appendix I/K root-repaired warm starts."""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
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

PLAN = ROOT / "docs/plans/bgs_d346_appendix_ik_root_repaired_continuation_plan_2026_07_02.md"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D341_SCRIPT = BASE / "bgs_d341_appendix_i_j_k_honest_budget_mode_continuation_2026_07_02/run/d341_appendix_i_j_k_honest_budget_mode_continuation.py"
D341_SUMMARY = BASE / "bgs_d341_appendix_i_j_k_honest_budget_mode_continuation_2026_07_02/run/d341_mode_continuation_seed_summary.tsv"
D341_I_CANDIDATE = BASE / "bgs_d341_appendix_i_j_k_honest_budget_mode_continuation_2026_07_02/local_outputs/appendix_i_endogenous_qe_source_seed_honest_budget_mode_continuation_candidate.json"
D345_SCREEN = BASE / "bgs_d345_appendix_ik_ordered_root_restart_screen_2026_07_02/run/d345_ordered_root_restart_screen.tsv"
D345_CLOUD = BASE / "bgs_d345_appendix_ik_ordered_root_restart_screen_2026_07_02/run/d345_ordered_root_restart_cloud.tsv"
D345_K_CANDIDATE = BASE / "bgs_d345_appendix_ik_ordered_root_restart_screen_2026_07_02/local_outputs/appendix_k_extended_1983q1_2019q4_hybrid_mid_high_ordered_root_restart_candidate.json"

RESULT_JSON = RUN / "d346_appendix_ik_root_repaired_continuation_result.json"
SUMMARY_TSV = RUN / "d346_root_repaired_continuation_summary.tsv"
TRACE_TSV = RUN / "d346_root_repaired_continuation_trace.tsv"
ROUND_TSV = RUN / "d346_root_repaired_continuation_round_summary.tsv"
FINAL_CLOUD_TSV = RUN / "d346_root_repaired_final_cloud.tsv"
ROUTE_TSV = RUN / "d346_root_repaired_route_matrix.tsv"
MANIFEST_TSV = RUN / "d346_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d346_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d346.md"
NODE_CARD = NODE_DIR / "d346_node_001_root_repaired_continuation.md"

MAX_ROUNDS = 10
TOP_DIRECTIONS_PER_ROUND = 16
MAX_TOTAL_EVALS_PER_SEED = 2200
STEP_MULTIPLIERS = [1.0, 0.5, 0.25, 0.125]
IMPROVEMENT_TOL = 1e-6
CLOUD_IMPROVEMENT_TOL = 1e-4
FINITE_RATE_PASS = 0.95
IMPROVEMENT_RATE_PASS = 0.20
BEST_GAIN_PASS = 1.0

ROOT_NAMES = ["rootb1", "rootb2", "rootk1", "rootk2"]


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


def safe_float(value: Any) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return math.nan


def load_candidate(path: Path) -> tuple[list[str], np.ndarray, dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    return [str(x) for x in payload["parameter_names"]], np.asarray(payload["candidate_vector"], dtype=float), dict(payload.get("summary", {}))


def set_values(names: list[str], vector: np.ndarray, values: dict[str, float]) -> np.ndarray:
    out = vector.copy()
    idx = {name: i for i, name in enumerate(names)}
    for name, value in values.items():
        out[idx[name]] = float(value)
    return out


def candidate_roots(names: list[str], vector: np.ndarray) -> dict[str, float]:
    idx = {name: i for i, name in enumerate(names)}
    return {name: float(vector[idx[name]]) for name in ROOT_NAMES}


def root_gap(values: dict[str, float]) -> float:
    return min(abs(values["rootb1"] - values["rootb2"]), abs(values["rootk1"] - values["rootk2"]))


def classify_parameter(name: str) -> str:
    if name in {"rootb1", "rootb2", "rootk1", "rootk2"}:
        return "duplicated_qe_ar_roots"
    if name in {"sig_qe_b", "sig_qe_k", "phi_qeb", "phi_qek"}:
        return "qe_policy_or_shock_scale"
    if name.startswith("rho_") or name in {"rho", "zeta_w", "zeta_p", "mu_w", "mu_p", "i_w", "i_p"}:
        return "persistence_or_nominal_shape"
    if name.startswith("sig_"):
        return "shock_or_preference_scale"
    if name in {"LEV", "theta", "lamb_cbl", "mean_spread", "mean_term_spread", "mean_l"}:
        return "financial_or_measurement_level"
    return "other_structural"


def top_family_string(top: str) -> str:
    out = []
    for item in [x for x in str(top).split(";") if x]:
        parts = item.split(":")
        if len(parts) >= 2:
            out.append(f"{parts[1]}={classify_parameter(parts[1])}")
    return ";".join(out[:12])


def d341_comparators() -> dict[str, dict[str, float]]:
    out = {}
    for row in read_tsv(D341_SUMMARY):
        if row["seed"] in {"appendix_i_endogenous_qe_source_seed", "appendix_k_extended_1983q1_2019q4"}:
            out[row["seed"]] = {
                "final_lprob": safe_float(row.get("final_lprob")),
                "final_improving_cloud_rate": safe_float(row.get("final_improving_cloud_rate")),
                "final_best_cloud_gain": safe_float(row.get("final_best_cloud_gain")),
            }
    return out


def d345_i_values() -> dict[str, float]:
    rows = [
        row
        for row in read_tsv(D345_SCREEN)
        if row.get("seed") == "appendix_i_endogenous_qe_source_seed" and row.get("restart") == "yaml_calibration"
    ]
    if not rows:
        raise RuntimeError("missing D345 Appendix I yaml_calibration screen row")
    row = rows[0]
    return {name: safe_float(row[f"{name}_value"]) for name in ROOT_NAMES}


def d345_cloud_rows(seed: str, restart: str) -> list[dict[str, str]]:
    return [row for row in read_tsv(D345_CLOUD) if row.get("seed") == seed and row.get("restart") == restart]


def new_counter() -> dict[str, int]:
    return {"base": 0, "cloud": 0, "trial": 0, "total": 0}


def counted_evaluate(mod: Any, vector: np.ndarray, category: str, counter: dict[str, int]) -> dict[str, Any]:
    counter[category] += 1
    counter["total"] += 1
    return D309.evaluate_components(mod, vector)


def cloud_size(names: list[str]) -> int:
    return 2 * len(names)


def enough_for_full_cloud(counter: dict[str, int], names: list[str]) -> bool:
    return counter["total"] + cloud_size(names) <= MAX_TOTAL_EVALS_PER_SEED


def scale_lookup(rows: list[dict[str, str]]) -> dict[tuple[int, str], dict[str, str]]:
    out = {}
    for row in rows:
        try:
            idx = int(row.get("parameter_index", "-1"))
        except ValueError:
            continue
        direction = row.get("direction", "")
        if idx >= 0 and direction in {"minus", "plus"}:
            out[(idx, direction)] = row
    return out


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
            scale = safe_float(source.get("proposal_scale")) if source else math.nan
            scale_source = source.get("scale_source", "") if source else "fallback_missing_d345_row"
            if not math.isfinite(scale) or scale <= 0:
                scale = max(1e-5, 0.0025 * max(abs(float(center[idx])), 1.0))
                scale_source = "fallback_bad_d345_scale"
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
    return (
        {
            "cloud_complete": complete and total == cloud_size(names),
            "cloud_point_count": total,
            "finite_cloud_count": finite_count,
            "finite_cloud_rate": finite_count / total if total else 0.0,
            "improving_cloud_count": improve_count,
            "improving_cloud_rate": improve_count / finite_count if finite_count else 1.0,
            "best_cloud_gain": best_gain if math.isfinite(best_gain) else math.nan,
            "worst_cloud_gain": worst_gain if math.isfinite(worst_gain) else math.nan,
            "top_improving_cloud_parameters": ";".join(f"{name}:{gain:.8g}" for name, gain in improvers[:12]),
        },
        rows,
    )


def cloud_pass(summary: dict[str, Any]) -> bool:
    return bool(
        summary.get("cloud_complete", False)
        and summary.get("finite_cloud_rate", 0.0) >= FINITE_RATE_PASS
        and summary.get("improving_cloud_rate", 1.0) < IMPROVEMENT_RATE_PASS
        and summary.get("best_cloud_gain", math.inf) < BEST_GAIN_PASS
    )


def save_candidate(seed: str, restart: str, names: list[str], vector: np.ndarray, summary: dict[str, Any]) -> tuple[Path, Path]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    stem = f"{seed}_{restart}_d346_root_repaired_continuation_candidate"
    json_path = LOCAL / f"{stem}.json"
    npz_path = LOCAL / f"{stem}.npz"
    payload = {
        "seed": seed,
        "restart": restart,
        "parameter_names": names,
        "candidate_vector": [float(x) for x in vector],
        "summary": summary,
        "nonclaims": [
            "not_certified_posterior_mode",
            "not_covariance_matrix",
            "not_mcmc",
            "not_appendix_i_k_replication",
        ],
    }
    json_path.write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    np.savez(npz_path, parameter_names=np.asarray(names, dtype=object), candidate_vector=vector)
    return json_path, npz_path


def run_seed(seed_name: str, restart: str, candidate_path: Path, root_override: dict[str, float] | None) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    counter = new_counter()
    trace_rows: list[dict[str, Any]] = []
    round_rows: list[dict[str, Any]] = []
    final_cloud_rows: list[dict[str, Any]] = []
    summary: dict[str, Any] = {"seed": seed_name, "restart": restart, "setup_status": "not_run", "continuation_status": "not_run", "error": ""}
    try:
        names, start_vector, _ = load_candidate(candidate_path)
        if root_override:
            start_vector = set_values(names, start_vector, root_override)
        seed = D341.find_seed(seed_name)
        mod, loaded = D309.setup_model(seed)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if prior_names != names:
            raise RuntimeError("parameter names mismatch")
        current = start_vector.copy()
        base = counted_evaluate(mod, current, "base", counter)
        comp = d341_comparators()[seed_name]
        summary.update(
            {
                "setup_status": "OK",
                "appendix": seed.get("appendix", ""),
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                "base_lprior": base["lprior"],
                "base_llike": base["llike"],
                "base_lprob": base["lprob"],
                "base_all_finite": base["all_finite"],
                "base_error": base["error"],
                "d341_lprob": comp["final_lprob"],
                "base_lprob_gain_vs_d341": float(base["lprob"] - comp["final_lprob"]) if base["all_finite"] else math.nan,
            }
        )
        if not base["all_finite"]:
            summary["continuation_status"] = "blocked_nonfinite_base"
            return summary, trace_rows, round_rows, final_cloud_rows
        current_comp = base
        accepted = 0
        total_gain = 0.0
        seed_cloud_rows = d345_cloud_rows(seed_name, restart)
        bounds = D309.bounds_for(mod, len(names))
        stop_reason = "max_rounds_exhausted"
        for round_no in range(1, MAX_ROUNDS + 1):
            if counter["total"] + 2 * cloud_size(names) > MAX_TOTAL_EVALS_PER_SEED:
                stop_reason = "reserved_final_cloud_margin_before_round"
                break
            cloud_summary, cloud_rows = deterministic_cloud(mod, current, names, seed_cloud_rows, float(current_comp["lprob"]), counter)
            round_rows.append(
                {
                    "seed": seed_name,
                    "restart": restart,
                    "round": round_no,
                    "pre_round_lprob": current_comp["lprob"],
                    "pre_improving_cloud_rate": cloud_summary["improving_cloud_rate"],
                    "pre_best_cloud_gain": cloud_summary["best_cloud_gain"],
                    "pre_top_improving_cloud_parameters": cloud_summary["top_improving_cloud_parameters"],
                    "pre_top_families": top_family_string(cloud_summary["top_improving_cloud_parameters"]),
                    "accepted_this_round": 0,
                    "round_lprob_gain": 0.0,
                    "round_stop_reason": "",
                }
            )
            if not cloud_summary["cloud_complete"]:
                stop_reason = "cloud_incomplete"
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
            accepted_this_round = 0
            round_gain = 0.0
            for cloud_row in improving[:TOP_DIRECTIONS_PER_ROUND]:
                if counter["total"] + cloud_size(names) > MAX_TOTAL_EVALS_PER_SEED:
                    stop_reason = "reserved_final_cloud_margin_during_moves"
                    break
                idx = int(cloud_row["parameter_index"])
                direction = str(cloud_row["direction"])
                sign = -1 if direction == "minus" else 1
                step = safe_float(cloud_row["proposal_scale"])
                if not math.isfinite(step) or step <= 0:
                    continue
                lower, upper = bounds[idx]
                for multiplier in STEP_MULTIPLIERS:
                    trial, trial_value, move_status = D309.clipped_perturb(current, idx, sign, multiplier * step, lower, upper)
                    comp_trial = counted_evaluate(mod, trial, "trial", counter)
                    gain = float(comp_trial["lprob"] - current_comp["lprob"]) if comp_trial["all_finite"] else math.nan
                    take = bool(comp_trial["all_finite"] and gain > IMPROVEMENT_TOL)
                    trace_rows.append(
                        {
                            "seed": seed_name,
                            "restart": restart,
                            "round": round_no,
                            "parameter_index": idx,
                            "parameter": names[idx],
                            "family": classify_parameter(names[idx]),
                            "direction": direction,
                            "multiplier": multiplier,
                            "step": step,
                            "trial_value": trial_value,
                            "previous_lprob": current_comp["lprob"],
                            "trial_lprob": comp_trial["lprob"],
                            "gain_vs_previous": gain,
                            "accepted": take,
                            "move_status": move_status,
                            "error": comp_trial["error"],
                        }
                    )
                    if take:
                        current = trial
                        current_comp = comp_trial
                        accepted += 1
                        accepted_this_round += 1
                        round_gain += gain
                        total_gain += gain
                        break
            round_rows[-1]["accepted_this_round"] = accepted_this_round
            round_rows[-1]["round_lprob_gain"] = round_gain
            if stop_reason == "reserved_final_cloud_margin_during_moves":
                round_rows[-1]["round_stop_reason"] = stop_reason
                break
            if accepted_this_round == 0:
                stop_reason = "round_no_accepted_moves"
                round_rows[-1]["round_stop_reason"] = stop_reason
                break
            round_rows[-1]["round_stop_reason"] = "round_completed"

        if enough_for_full_cloud(counter, names):
            final_summary, final_cloud = deterministic_cloud(mod, current, names, seed_cloud_rows, float(current_comp["lprob"]), counter)
        else:
            final_summary, final_cloud = (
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
            row["restart"] = restart
            row["family"] = classify_parameter(str(row.get("parameter", "")))
        final_cloud_rows.extend(final_cloud)
        roots = candidate_roots(names, current)
        status = "root_repaired_continuation_pass" if cloud_pass(final_summary) else "root_repaired_continuation_partial_warning"
        if not final_summary.get("cloud_complete", False):
            status = "root_repaired_continuation_blocked"
        summary.update(
            {
                "continuation_status": status,
                "final_lprior": current_comp["lprior"],
                "final_llike": current_comp["llike"],
                "final_lprob": current_comp["lprob"],
                "final_lprob_gain_vs_base": float(current_comp["lprob"] - base["lprob"]),
                "final_lprob_gain_vs_d341": float(current_comp["lprob"] - comp["final_lprob"]),
                "accepted_move_count": accepted,
                "round_count": len(round_rows),
                "stop_reason": stop_reason,
                "eval_total": counter["total"],
                "eval_base": counter["base"],
                "eval_cloud": counter["cloud"],
                "eval_trial": counter["trial"],
                "final_cloud_complete": final_summary["cloud_complete"],
                "final_finite_cloud_count": final_summary["finite_cloud_count"],
                "final_cloud_point_count": final_summary["cloud_point_count"],
                "final_finite_cloud_rate": final_summary["finite_cloud_rate"],
                "final_improving_cloud_count": final_summary["improving_cloud_count"],
                "final_improving_cloud_rate": final_summary["improving_cloud_rate"],
                "final_best_cloud_gain": final_summary["best_cloud_gain"],
                "final_worst_cloud_gain": final_summary["worst_cloud_gain"],
                "final_top_improving_cloud_parameters": final_summary["top_improving_cloud_parameters"],
                "final_top_families": top_family_string(final_summary["top_improving_cloud_parameters"]),
                "rootb1": roots["rootb1"],
                "rootb2": roots["rootb2"],
                "rootk1": roots["rootk1"],
                "rootk2": roots["rootk2"],
                "root_gap_min": root_gap(roots),
                "d341_best_cloud_gain": comp["final_best_cloud_gain"],
                "d341_improving_cloud_rate": comp["final_improving_cloud_rate"],
            }
        )
        json_path, npz_path = save_candidate(seed_name, restart, names, current, summary)
        summary["candidate_json"] = rel(json_path)
        summary["candidate_npz"] = rel(npz_path)
        summary["candidate_json_sha256"] = sha256(json_path)
        summary["candidate_npz_sha256"] = sha256(npz_path)
    except Exception as exc:  # noqa: BLE001
        summary["setup_status"] = "ERROR"
        summary["continuation_status"] = "blocked_exception"
        summary["error"] = f"{type(exc).__name__}: {exc}"
        summary["traceback_tail"] = "\n".join(traceback.format_exc().splitlines()[-60:])
    return summary, trace_rows, round_rows, final_cloud_rows


def route_rows(summaries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows = []
    for s in summaries:
        status = s.get("continuation_status", "unknown")
        if status == "root_repaired_continuation_pass":
            effect = "cloud screen cleared; candidate can be used in a separate covariance preflight"
            next_action = "patch bounded covariance/mode-certificate preflight"
        elif status == "root_repaired_continuation_partial_warning":
            effect = "candidate improved but remains pre-sampler"
            next_action = "classify remaining top families and continue bounded mode search or preserve blocker"
        else:
            effect = "root-repaired continuation blocked"
            next_action = "inspect exception/nonfinite/incomplete-cloud blocker"
        rows.append(
            {
                "seed": s.get("seed"),
                "restart": s.get("restart"),
                "status": status,
                "evidence": (
                    f"gain_vs_base={s.get('final_lprob_gain_vs_base')} gain_vs_d341={s.get('final_lprob_gain_vs_d341')} "
                    f"accepted={s.get('accepted_move_count')} evals={s.get('eval_total')} "
                    f"final_finite={s.get('final_finite_cloud_count')}/{s.get('final_cloud_point_count')} "
                    f"improve_rate={s.get('final_improving_cloud_rate')} best_gain={s.get('final_best_cloud_gain')} "
                    f"top_families={s.get('final_top_families')}"
                ),
                "committee_effect": effect,
                "nonclaim": "bounded deterministic continuation only; not posterior/covariance/MCMC/Appendix replication",
                "next_action": next_action,
            }
        )
    return rows


def main() -> int:
    started = time.time()
    for path in [RUN, LOCAL, NODE_DIR, Path(os.environ["MPLCONFIGDIR"]), Path(os.environ["NUMBA_CACHE_DIR"])]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D346",
        "objective": "Appendix I/K root-repaired bounded continuation",
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "max_rounds": MAX_ROUNDS,
        "max_total_evals_per_seed": MAX_TOTAL_EVALS_PER_SEED,
        "nonclaims": ["no_posterior_mode", "no_covariance", "no_mcmc", "no_appendix_replication", "no_paper_error"],
    }
    missing = [p for p in [PLAN, D309_SCRIPT, D341_SCRIPT, D341_SUMMARY, D341_I_CANDIDATE, D345_SCREEN, D345_CLOUD, D345_K_CANDIDATE] if not p.exists()]
    if missing:
        result.update({"verdict": "D346_ROOT_REPAIRED_CONTINUATION_BLOCKED", "missing": [rel(p) for p in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1

    global D309, D341
    D309 = load_module(D309_SCRIPT, "d346_d309")
    D341 = load_module(D341_SCRIPT, "d346_d341")
    D341.D309 = D309

    tasks = [
        ("appendix_i_endogenous_qe_source_seed", "yaml_calibration", D341_I_CANDIDATE, d345_i_values()),
        ("appendix_k_extended_1983q1_2019q4", "hybrid_mid_high", D345_K_CANDIDATE, None),
    ]
    summaries: list[dict[str, Any]] = []
    traces: list[dict[str, Any]] = []
    rounds: list[dict[str, Any]] = []
    clouds: list[dict[str, Any]] = []
    for task in tasks:
        summary, trace, round_rows, cloud_rows = run_seed(*task)
        summaries.append(summary)
        traces.extend(trace)
        rounds.extend(round_rows)
        clouds.extend(cloud_rows)
    routes = route_rows(summaries)
    if summaries and all(s.get("continuation_status") == "root_repaired_continuation_pass" for s in summaries):
        verdict = "D346_ROOT_REPAIRED_CONTINUATION_PASS"
    elif any(str(s.get("continuation_status", "")).startswith("root_repaired_continuation_partial") or s.get("continuation_status") == "root_repaired_continuation_pass" for s in summaries):
        verdict = "D346_ROOT_REPAIRED_CONTINUATION_PARTIAL"
    else:
        verdict = "D346_ROOT_REPAIRED_CONTINUATION_BLOCKED"

    write_tsv(
        SUMMARY_TSV,
        summaries,
        [
            "seed",
            "restart",
            "appendix",
            "setup_status",
            "continuation_status",
            "loaded_rows",
            "base_lprob",
            "base_lprob_gain_vs_d341",
            "final_lprob",
            "final_lprob_gain_vs_base",
            "final_lprob_gain_vs_d341",
            "accepted_move_count",
            "round_count",
            "stop_reason",
            "eval_total",
            "eval_base",
            "eval_cloud",
            "eval_trial",
            "final_cloud_complete",
            "final_finite_cloud_count",
            "final_cloud_point_count",
            "final_finite_cloud_rate",
            "final_improving_cloud_count",
            "final_improving_cloud_rate",
            "final_best_cloud_gain",
            "final_worst_cloud_gain",
            "final_top_improving_cloud_parameters",
            "final_top_families",
            "rootb1",
            "rootb2",
            "rootk1",
            "rootk2",
            "root_gap_min",
            "d341_best_cloud_gain",
            "d341_improving_cloud_rate",
            "candidate_json",
            "candidate_npz",
            "candidate_json_sha256",
            "candidate_npz_sha256",
            "error",
            "traceback_tail",
        ],
    )
    write_tsv(
        TRACE_TSV,
        traces,
        [
            "seed",
            "restart",
            "round",
            "parameter_index",
            "parameter",
            "family",
            "direction",
            "multiplier",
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
        ROUND_TSV,
        rounds,
        [
            "seed",
            "restart",
            "round",
            "pre_round_lprob",
            "pre_improving_cloud_rate",
            "pre_best_cloud_gain",
            "pre_top_improving_cloud_parameters",
            "pre_top_families",
            "accepted_this_round",
            "round_lprob_gain",
            "round_stop_reason",
        ],
    )
    write_tsv(
        FINAL_CLOUD_TSV,
        clouds,
        [
            "seed",
            "restart",
            "family",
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
    write_tsv(ROUTE_TSV, routes, ["seed", "restart", "status", "evidence", "committee_effect", "nonclaim", "next_action"])
    result.update(
        {
            "verdict": verdict,
            "elapsed_seconds": time.time() - started,
            "summaries": summaries,
            "artifacts": {
                "summary": rel(SUMMARY_TSV),
                "trace": rel(TRACE_TSV),
                "rounds": rel(ROUND_TSV),
                "final_cloud": rel(FINAL_CLOUD_TSV),
                "route": rel(ROUTE_TSV),
                "phase_result": rel(PHASE_RESULT),
            },
        }
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    MANIFEST_TSV.write_text(
        "artifact\tpath\tsha256\n"
        + "\n".join(
            f"{name}\t{rel(path)}\t{sha256(path) if path.exists() else ''}"
            for name, path in [
                ("plan", PLAN),
                ("script", Path(__file__).resolve()),
                ("result_json", RESULT_JSON),
                ("summary", SUMMARY_TSV),
                ("trace", TRACE_TSV),
                ("rounds", ROUND_TSV),
                ("cloud", FINAL_CLOUD_TSV),
                ("route", ROUTE_TSV),
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    route_lines = "\n".join(
        f"| {r['seed']} | {r['restart']} | {r['status']} | {r['evidence']} | {r['committee_effect']} | {r['nonclaim']} | {r['next_action']} |"
        for r in routes
    )
    PHASE_RESULT.write_text(
        f"""# D346 Phase Result: Appendix I/K Root-Repaired Continuation

Date: 2026-07-02

Verdict: `{verdict}`

D346 continued bounded deterministic mode search from D345 root-repaired warm
starts. It did not edit source YAML/data/model files and did not run covariance
construction, MCMC, posterior sampling, counterfactuals, or Appendix I/K
replication commands.

## Route Matrix

| seed | restart | status | evidence | committee effect | nonclaim | next action |
| --- | --- | --- | --- | --- | --- | --- |
{route_lines}

## Artifacts

- Summary: `run/d346_root_repaired_continuation_summary.tsv`
- Trace: `run/d346_root_repaired_continuation_trace.tsv`
- Round summary: `run/d346_root_repaired_continuation_round_summary.tsv`
- Final cloud: `run/d346_root_repaired_final_cloud.tsv`
- Route matrix: `run/d346_root_repaired_route_matrix.tsv`

## Nonclaims

- No Appendix I/K posterior mode, covariance, or sampler readiness is
  certified.
- No Appendix I/K table/figure replication is certified.
- No source YAML edit or published-paper error claim is made.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D346 Root-Repaired Continuation

D346 verdict: `{verdict}`.

This phase uses D344/D345 source-backed root repairs as warm starts and asks
whether a bounded continuation clears the local cloud screen. It remains
pre-sampler evidence only.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D346 Node 001: Root-Repaired Continuation

- Node type: bounded deterministic Appendix I/K mode-continuation diagnostic.
- Verdict: `{verdict}`.
- Inputs: D345 Appendix K nominated hybrid root candidate and Appendix I
  diagnostic YAML-calibration root warm start.
- Nonclaim: no posterior mode, covariance, MCMC, appendix replication, OBC
  validation, structural effect-size, paper-error, or final full-BGS claim.
""",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0 if verdict != "D346_ROOT_REPAIRED_CONTINUATION_BLOCKED" else 2


if __name__ == "__main__":
    raise SystemExit(main())
