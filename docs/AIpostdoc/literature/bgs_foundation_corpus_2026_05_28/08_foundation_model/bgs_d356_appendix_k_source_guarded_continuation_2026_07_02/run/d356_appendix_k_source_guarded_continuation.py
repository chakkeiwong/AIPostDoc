#!/usr/bin/env python3
"""D356 Appendix K source-guarded continuation."""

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

PLAN = ROOT / "docs/plans/bgs_d356_appendix_k_source_guarded_continuation_plan_2026_07_02.md"
D349_SCRIPT = BASE / "bgs_d349_appendix_ijk_constrained_source_continuation_2026_07_02/run/d349_appendix_ijk_constrained_source_continuation.py"
D350_CLOUD = BASE / "bgs_d350_appendix_ijk_constrained_continuation_extension_2026_07_02/run/d350_constrained_extension_final_cloud.tsv"
D355_CLOUD_SUMMARY = BASE / "bgs_d355_appendix_k_gap_default_argument_repair_2026_07_02/run/d355_k_projection_cloud_summary.tsv"

RESULT_JSON = RUN / "d356_appendix_k_source_guarded_continuation_result.json"
START_TSV = RUN / "d356_start_screen.tsv"
TRACE_TSV = RUN / "d356_source_guarded_trace.tsv"
ROUND_TSV = RUN / "d356_round_summary.tsv"
FINAL_CLOUD_TSV = RUN / "d356_final_cloud.tsv"
SUMMARY_TSV = RUN / "d356_summary.tsv"
ROUTE_TSV = RUN / "d356_route_matrix.tsv"
MANIFEST_TSV = RUN / "d356_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d356_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d356.md"

SEED = "appendix_k_extended_1983q1_2019q4"
START_VARIANTS = {"published_named_roots_sigl_0.1", "published_named_roots_sigl_0.25"}
MAX_ROUNDS = 20
TOP_DIRECTIONS_PER_ROUND = 18
MAX_TOTAL_EVALS_PER_START = 4200
STEP_MULTIPLIERS = [1.0, 0.5, 0.25, 0.125, 0.0625]
IMPROVEMENT_TOL = 1e-6
CLOUD_IMPROVEMENT_TOL = 1e-4
FINITE_RATE_PASS = 0.95
IMPROVEMENT_RATE_PASS = 0.20
BEST_GAIN_PASS = 1.0
ROOT_BAND = {
    "rootb1": (0.890, 0.898),
    "rootb2": (0.890, 0.898),
    "rootk1": (0.884, 0.901),
    "rootk2": (0.884, 0.901),
}
MIN_ROOT_GAP = 0.003
MIN_SIG_L = 0.05
MIN_POSITIVE_SCALE = 1e-8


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


def safe_float(value: Any) -> float:
    try:
        if value is None or value == "":
            return math.nan
        return float(value)
    except (TypeError, ValueError):
        return math.nan


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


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
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=ROOT,
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return proc.stdout.strip() or "UNKNOWN"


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


def load_candidate(path: Path) -> tuple[list[str], np.ndarray, dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    return [str(x) for x in payload["parameter_names"]], np.asarray(payload["candidate_vector"], dtype=float), dict(payload.get("screen", {}))


def values(names: list[str], vector: np.ndarray) -> dict[str, float]:
    return {name: float(vector[i]) for i, name in enumerate(names)}


def root_gap(vals: dict[str, float]) -> float:
    return min(abs(vals["rootb1"] - vals["rootb2"]), abs(vals["rootk1"] - vals["rootk2"]))


def source_guard(names: list[str], vector: np.ndarray) -> tuple[bool, str]:
    vals = values(names, vector)
    issues: list[str] = []
    for name, (lower, upper) in ROOT_BAND.items():
        if name in vals and not (lower <= vals[name] <= upper):
            issues.append(f"{name}_outside_source_band_{lower:g}_{upper:g}")
    if all(name in vals for name in ["rootb1", "rootb2", "rootk1", "rootk2"]):
        if root_gap(vals) < MIN_ROOT_GAP - 1e-12:
            issues.append(f"root_gap_below_{MIN_ROOT_GAP:g}")
    for name, value in vals.items():
        if name == "sig_l" and value < MIN_SIG_L:
            issues.append(f"sig_l_below_{MIN_SIG_L:g}")
        elif name.startswith("sig_") and value <= MIN_POSITIVE_SCALE:
            issues.append(f"{name}_nonpositive")
    return not issues, ";".join(issues) if issues else "ok"


def cloud_size(names: list[str]) -> int:
    return 2 * len(names)


def family(name: str) -> str:
    if name in ROOT_BAND:
        return "qe_ar2_root_source_guarded"
    if name in {"sig_cbl", "rho_cbl", "lamb_cbl", "sig_qe_b", "sig_qe_k"}:
        return "cbl_qe_source_sensitive"
    if name in {"rho_i", "rho_u", "rho_z", "rho_g", "rho_w", "rho_p", "rho"}:
        return "persistence"
    if name.startswith("sig_"):
        return "shock_scale_or_preference"
    if name in {"LEV", "theta", "mean_term_spread"}:
        return "financial_or_measurement"
    return "other"


def top_family_string(top: str) -> str:
    out = []
    for item in [x for x in str(top).split(";") if x]:
        parts = item.split(":")
        if len(parts) >= 2:
            out.append(f"{parts[1]}={family(parts[1])}")
    return ";".join(out[:12])


def source_scale_lookup() -> dict[tuple[int, str], dict[str, str]]:
    out = {}
    for row in read_tsv(D350_CLOUD):
        if row.get("seed") != SEED:
            continue
        try:
            idx = int(row.get("parameter_index", "-1"))
        except ValueError:
            continue
        direction = row.get("direction", "")
        if idx >= 0 and direction in {"minus", "plus"}:
            out[(idx, direction)] = row
    return out


def constrained_perturb(d349: Any, names: list[str], base: np.ndarray, idx: int, sign: int, step: float, lower: float, upper: float) -> tuple[np.ndarray, float, str]:
    trial, value, status = d349.D309.clipped_perturb(base, idx, sign, step, lower, upper)
    ok, issues = source_guard(names, trial)
    if not ok:
        return trial, value, f"source_guard_rejected:{issues}"
    return trial, value, status


def deterministic_cloud(d349: Any, mod: Any, center: np.ndarray, names: list[str], lookup: dict[tuple[int, str], dict[str, str]], base_lprob: float, counter: dict[str, int]) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    bounds = d349.D309.bounds_for(mod, len(names))
    rows: list[dict[str, Any]] = []
    finite_count = 0
    evaluated_count = 0
    improve_count = 0
    best_gain = -math.inf
    worst_gain = math.inf
    improvers: list[tuple[str, float]] = []
    complete = True
    for idx, name in enumerate(names):
        lower, upper = bounds[idx]
        for direction, sign in [("minus", -1), ("plus", 1)]:
            if counter["total"] >= MAX_TOTAL_EVALS_PER_START:
                complete = False
                break
            source = lookup.get((idx, direction))
            scale = safe_float(source.get("proposal_scale")) if source else math.nan
            scale_source = source.get("scale_source", "") if source else "fallback_missing_d350_row"
            if not math.isfinite(scale) or scale <= 0:
                scale = max(1e-5, 0.0025 * max(abs(float(center[idx])), 1.0))
                scale_source = "fallback_bad_d350_scale"
            trial, trial_value, move_status = constrained_perturb(d349, names, center, idx, sign, scale, lower, upper)
            if move_status.startswith("source_guard_rejected"):
                counter["rejected"] += 1
                comp = {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": move_status}
                gain = math.nan
            else:
                counter["cloud"] += 1
                counter["total"] += 1
                comp = d349.D309.evaluate_components(mod, trial)
                evaluated_count += 1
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
                    "family": family(name),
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
            "cloud_complete": complete and len(rows) == cloud_size(names),
            "cloud_point_count": len(rows),
            "evaluated_cloud_count": evaluated_count,
            "rejected_cloud_count": len(rows) - evaluated_count,
            "finite_cloud_count": finite_count,
            "finite_cloud_rate": finite_count / evaluated_count if evaluated_count else 0.0,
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
        summary.get("cloud_complete")
        and safe_float(summary.get("finite_cloud_rate")) >= FINITE_RATE_PASS
        and safe_float(summary.get("improving_cloud_rate")) < IMPROVEMENT_RATE_PASS
        and safe_float(summary.get("best_cloud_gain")) < BEST_GAIN_PASS
    )


def save_candidate(start_variant: str, names: list[str], vector: np.ndarray, summary: dict[str, Any]) -> tuple[Path, Path]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    safe_variant = start_variant.replace(".", "p").replace("-", "m")
    stem = f"{SEED}_{safe_variant}_d356_source_guarded_candidate"
    json_path = LOCAL / f"{stem}.json"
    npz_path = LOCAL / f"{stem}.npz"
    payload = {
        "seed": SEED,
        "start_variant": start_variant,
        "parameter_names": names,
        "candidate_vector": [float(x) for x in vector],
        "summary": summary,
        "source_guards": {
            "root_band": ROOT_BAND,
            "min_root_gap": MIN_ROOT_GAP,
            "min_sig_l": MIN_SIG_L,
            "min_positive_scale": MIN_POSITIVE_SCALE,
        },
        "nonclaims": [
            "not_posterior_mode",
            "not_covariance",
            "not_mcmc",
            "not_appendix_replication",
        ],
    }
    json_path.write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    np.savez(npz_path, parameter_names=np.asarray(names, dtype=object), candidate_vector=vector)
    return json_path, npz_path


def run_start(d349: Any, mod: Any, loaded: Any, start_row: dict[str, str]) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    start_variant = start_row["variant"]
    names, vector, _screen = load_candidate(ROOT / start_row["candidate_json"])
    prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
    if names != prior_names:
        raise RuntimeError("parameter names mismatch")
    counter = {"cloud": 0, "trial": 0, "total": 0, "rejected": 0}
    trace_rows: list[dict[str, Any]] = []
    round_rows: list[dict[str, Any]] = []
    final_cloud_rows: list[dict[str, Any]] = []
    start_screen_rows: list[dict[str, Any]] = []
    ok, issues = source_guard(names, vector)
    comp = d349.D309.evaluate_components(mod, vector) if ok else {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": f"source_guard_rejected:{issues}"}
    vals = values(names, vector)
    start_screen_rows.append(
        {
            "start_variant": start_variant,
            "constraint_ok": ok,
            "constraint_issues": issues,
            "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
            "lprior": comp["lprior"],
            "llike": comp["llike"],
            "lprob": comp["lprob"],
            "all_finite": comp["all_finite"],
            "sig_l": vals.get("sig_l", math.nan),
            "rootb1": vals.get("rootb1", math.nan),
            "rootb2": vals.get("rootb2", math.nan),
            "rootk1": vals.get("rootk1", math.nan),
            "rootk2": vals.get("rootk2", math.nan),
            "root_gap_min": root_gap(vals),
            "error": comp["error"],
            "source_candidate_json": start_row["candidate_json"],
        }
    )
    summary: dict[str, Any] = {
        "seed": SEED,
        "appendix": "K",
        "start_variant": start_variant,
        "status": "not_run",
        "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
        "start_lprob": comp["lprob"],
        "error": "",
    }
    if not comp["all_finite"]:
        summary["status"] = "blocked_nonfinite_start"
        return summary, start_screen_rows, trace_rows, round_rows, final_cloud_rows

    current = vector.copy()
    current_comp = comp
    lookup = source_scale_lookup()
    bounds = d349.D309.bounds_for(mod, len(names))
    accepted = 0
    stop_reason = "max_rounds_exhausted"
    for round_no in range(1, MAX_ROUNDS + 1):
        if counter["total"] + 2 * cloud_size(names) > MAX_TOTAL_EVALS_PER_START:
            stop_reason = "reserved_final_cloud_margin_before_round"
            break
        cloud_summary, cloud_rows = deterministic_cloud(d349, mod, current, names, lookup, float(current_comp["lprob"]), counter)
        round_rows.append(
            {
                "start_variant": start_variant,
                "round": round_no,
                "pre_round_lprob": current_comp["lprob"],
                "pre_improving_cloud_rate": cloud_summary["improving_cloud_rate"],
                "pre_best_cloud_gain": cloud_summary["best_cloud_gain"],
                "pre_rejected_cloud_count": cloud_summary["rejected_cloud_count"],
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
        improving = [row for row in cloud_rows if row["all_finite"] and safe_float(row["gain_vs_center"]) > CLOUD_IMPROVEMENT_TOL]
        improving.sort(key=lambda row: safe_float(row["gain_vs_center"]), reverse=True)
        if not improving:
            stop_reason = "no_finite_improving_cloud_directions"
            round_rows[-1]["round_stop_reason"] = stop_reason
            break
        accepted_this_round = 0
        round_gain = 0.0
        for cloud_row in improving[:TOP_DIRECTIONS_PER_ROUND]:
            if counter["total"] + cloud_size(names) > MAX_TOTAL_EVALS_PER_START:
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
                trial, trial_value, move_status = constrained_perturb(d349, names, current, idx, sign, multiplier * step, lower, upper)
                if move_status.startswith("source_guard_rejected"):
                    counter["rejected"] += 1
                    comp_trial = {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": move_status}
                    gain = math.nan
                    take = False
                else:
                    counter["trial"] += 1
                    counter["total"] += 1
                    comp_trial = d349.D309.evaluate_components(mod, trial)
                    gain = float(comp_trial["lprob"] - current_comp["lprob"]) if comp_trial["all_finite"] else math.nan
                    take = bool(comp_trial["all_finite"] and gain > IMPROVEMENT_TOL)
                trace_rows.append(
                    {
                        "start_variant": start_variant,
                        "round": round_no,
                        "parameter_index": idx,
                        "parameter": names[idx],
                        "family": family(names[idx]),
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
                    break
        round_rows[-1]["accepted_this_round"] = accepted_this_round
        round_rows[-1]["round_lprob_gain"] = round_gain
        round_rows[-1]["round_stop_reason"] = stop_reason if stop_reason.startswith("reserved") else "completed"
        if accepted_this_round == 0:
            stop_reason = "no_accepted_moves_this_round"
            round_rows[-1]["round_stop_reason"] = stop_reason
            break
        if stop_reason == "reserved_final_cloud_margin_during_moves":
            break

    final_summary, final_cloud = deterministic_cloud(d349, mod, current, names, lookup, float(current_comp["lprob"]), counter)
    for row in final_cloud:
        row.update({"start_variant": start_variant})
    final_cloud_rows.extend(final_cloud)
    final_ok, final_issues = source_guard(names, current)
    status = "source_guarded_continuation_pass" if cloud_pass(final_summary) and final_ok else "source_guarded_continuation_partial"
    vals = values(names, current)
    summary.update(
        {
            "status": status,
            "stop_reason": stop_reason,
            "final_guard_ok": final_ok,
            "final_guard_issues": final_issues,
            "final_lprob": current_comp["lprob"],
            "final_lprob_gain_vs_start": float(current_comp["lprob"] - comp["lprob"]),
            "accepted_move_count": accepted,
            "eval_total": counter["total"],
            "eval_cloud": counter["cloud"],
            "eval_trial": counter["trial"],
            "constraint_rejected_count": counter["rejected"],
            "final_cloud_complete": final_summary["cloud_complete"],
            "final_cloud_point_count": final_summary["cloud_point_count"],
            "final_evaluated_cloud_count": final_summary["evaluated_cloud_count"],
            "final_rejected_cloud_count": final_summary["rejected_cloud_count"],
            "final_finite_cloud_count": final_summary["finite_cloud_count"],
            "final_finite_cloud_rate": final_summary["finite_cloud_rate"],
            "final_improving_cloud_count": final_summary["improving_cloud_count"],
            "final_improving_cloud_rate": final_summary["improving_cloud_rate"],
            "final_best_cloud_gain": final_summary["best_cloud_gain"],
            "final_worst_cloud_gain": final_summary["worst_cloud_gain"],
            "final_top_improving_cloud_parameters": final_summary["top_improving_cloud_parameters"],
            "final_top_families": top_family_string(final_summary["top_improving_cloud_parameters"]),
            "sig_l": vals.get("sig_l", math.nan),
            "rootb1": vals.get("rootb1", math.nan),
            "rootb2": vals.get("rootb2", math.nan),
            "rootk1": vals.get("rootk1", math.nan),
            "rootk2": vals.get("rootk2", math.nan),
            "root_gap_min": root_gap(vals),
        }
    )
    json_path, npz_path = save_candidate(start_variant, names, current, summary)
    summary["candidate_json"] = rel(json_path)
    summary["candidate_npz"] = rel(npz_path)
    summary["candidate_json_sha256"] = sha256(json_path)
    summary["candidate_npz_sha256"] = sha256(npz_path)
    return summary, start_screen_rows, trace_rows, round_rows, final_cloud_rows


def build_route(summaries: list[dict[str, Any]]) -> dict[str, Any]:
    if not summaries:
        return {
            "route": "blocked_no_summaries",
            "status": "blocked",
            "evidence": "no summaries produced",
            "next_action": "inspect D356 execution",
        }
    passes = [row for row in summaries if row.get("status") == "source_guarded_continuation_pass"]
    if passes:
        best = sorted(passes, key=lambda row: safe_float(row.get("final_lprob")), reverse=True)[0]
        route = "appendix_k_source_guarded_candidate_passes_cloud_gate"
        status = "pass"
        next_action = "plan covariance/mode-certificate preflight for the package-local K candidate"
    else:
        best = sorted(summaries, key=lambda row: (safe_float(row.get("final_best_cloud_gain")), safe_float(row.get("final_improving_cloud_rate"))))[0]
        route = "appendix_k_source_guarded_continuation_partial_blocker"
        status = "partial_blocked"
        next_action = "integrate as Appendix K source-guarded pre-sampler blocker unless a narrower source-backed CBL/persistence repair is found"
    evidence = (
        f"best_start={best.get('start_variant')} final_lprob={best.get('final_lprob')} "
        f"gain={best.get('final_lprob_gain_vs_start')} finite={best.get('final_finite_cloud_count')}/{best.get('final_evaluated_cloud_count')} "
        f"improve_rate={best.get('final_improving_cloud_rate')} best_gain={best.get('final_best_cloud_gain')} "
        f"top={best.get('final_top_improving_cloud_parameters')} guard={best.get('final_guard_ok')}:{best.get('final_guard_issues')}"
    )
    return {
        "route": route,
        "status": status,
        "evidence": evidence,
        "next_action": next_action,
        "nonclaim": "pre-sampler source-guarded continuation only; not posterior mode, covariance, MCMC, Appendix replication, final BGS truth, paper-error proof, or committee submission",
    }


def write_markdown(verdict: str, summaries: list[dict[str, Any]], route: dict[str, Any]) -> None:
    summary_lines = "\n".join(
        f"| {row['start_variant']} | {row['status']} | {row['final_lprob']} | {row['final_improving_cloud_rate']} | {row['final_best_cloud_gain']} | {row['final_guard_ok']} | {row['final_top_improving_cloud_parameters']} |"
        for row in summaries
    )
    PHASE_RESULT.write_text(
        f"""# D356 Phase Result: Appendix K Source-Guarded Continuation

Date: 2026-07-02

Verdict: `{verdict}`

D356 ran bounded Appendix K-only continuation from D355 source-root projected
candidates while enforcing source-root anchor bands and positivity guards at
every trial. It did not edit source YAML/data/model files and did not run
covariance, posterior sampling, MCMC, counterfactuals, or Appendix-output
replication.

## Candidate Summary

| start | status | final lprob | improve rate | best gain | guard ok | top remaining directions |
| --- | --- | --- | --- | --- | --- | --- |
{summary_lines}

## Route Decision

- Route: `{route['route']}`
- Status: `{route['status']}`
- Evidence: {route['evidence']}
- Next action: {route['next_action']}

## Artifacts

- Summary: `run/d356_summary.tsv`
- Start screen: `run/d356_start_screen.tsv`
- Trace: `run/d356_source_guarded_trace.tsv`
- Round summary: `run/d356_round_summary.tsv`
- Final cloud: `run/d356_final_cloud.tsv`
- Route matrix: `run/d356_route_matrix.tsv`
- JSON result: `run/d356_appendix_k_source_guarded_continuation_result.json`

## Nonclaims

- No Appendix K posterior mode, covariance, sampler readiness, table/figure
  replication, final BGS replication, paper-error proof, or committee
  submission readiness is certified.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D356 Appendix K Source-Guarded Continuation

D356 verdict: `{verdict}`.

Route: `{route['route']}`. Evidence: {route['evidence']}

This is still pre-sampler evidence. The result should be integrated into the
committee report only as a source-guarded K continuation result or blocker, not
as posterior or Appendix replication evidence.
""",
        encoding="utf-8",
    )
    node = NODE_DIR / f"d356_node_k_{route['route']}.md"
    node.write_text(
        f"""# D356 Node: Appendix K {route['route']}

- Route: `{route['route']}`
- Status: `{route['status']}`
- Evidence: {route['evidence']}
- Next action: {route['next_action']}
- Nonclaim: {route['nonclaim']}
""",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in [RUN, LOCAL, NODE_DIR, Path(os.environ["MPLCONFIGDIR"]), Path(os.environ["NUMBA_CACHE_DIR"])]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D356",
        "objective": "Appendix K source-guarded continuation",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "plan": rel(PLAN),
        "nonclaims": [
            "no_posterior_mode",
            "no_covariance",
            "no_mcmc",
            "no_appendix_replication",
            "no_final_bgs_truth",
            "no_paper_error_proof",
        ],
    }
    required = [PLAN, D349_SCRIPT, D350_CLOUD, D355_CLOUD_SUMMARY]
    missing = [path for path in required if not path.exists()]
    if missing:
        result.update({"verdict": "D356_APPENDIX_K_SOURCE_GUARDED_CONTINUATION_BLOCKED", "missing": [rel(path) for path in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2
    try:
        d349 = load_module(D349_SCRIPT, "d356_d349")
        d349.PKG = PKG
        d349.RUN = RUN
        d349.LOCAL = LOCAL
        d349.NODE_DIR = NODE_DIR
        d349.PLAN = PLAN
        d349.RESULT_JSON = RESULT_JSON
        d349.D309 = d349.load_module(d349.D309_SCRIPT, "d356_d349_d309")
        d349.D341 = d349.load_module(d349.D341_SCRIPT, "d356_d349_d341")
        d349.D341.D309 = d349.D309
        seed_info = next(item for item in d349.D309.SEEDS if item["seed"] == SEED)
        mod, loaded = d349.D309.setup_model(seed_info)
        start_rows = [row for row in read_tsv(D355_CLOUD_SUMMARY) if row.get("variant") in START_VARIANTS]
        summaries: list[dict[str, Any]] = []
        starts: list[dict[str, Any]] = []
        traces: list[dict[str, Any]] = []
        rounds: list[dict[str, Any]] = []
        final_clouds: list[dict[str, Any]] = []
        for row in start_rows:
            summary, start_screen, trace, round_rows, cloud_rows = run_start(d349, mod, loaded, row)
            summaries.append(summary)
            starts.extend(start_screen)
            traces.extend(trace)
            rounds.extend(round_rows)
            final_clouds.extend(cloud_rows)
        route = build_route(summaries)
        if route["status"] == "pass":
            verdict = "D356_APPENDIX_K_SOURCE_GUARDED_CONTINUATION_PASS"
        elif summaries:
            verdict = "D356_APPENDIX_K_SOURCE_GUARDED_CONTINUATION_PARTIAL"
        else:
            verdict = "D356_APPENDIX_K_SOURCE_GUARDED_CONTINUATION_BLOCKED"

        write_tsv(
            START_TSV,
            starts,
            ["start_variant", "constraint_ok", "constraint_issues", "loaded_rows", "lprior", "llike", "lprob", "all_finite", "sig_l", "rootb1", "rootb2", "rootk1", "rootk2", "root_gap_min", "error", "source_candidate_json"],
        )
        write_tsv(
            SUMMARY_TSV,
            summaries,
            [
                "seed",
                "appendix",
                "start_variant",
                "status",
                "loaded_rows",
                "start_lprob",
                "stop_reason",
                "final_guard_ok",
                "final_guard_issues",
                "final_lprob",
                "final_lprob_gain_vs_start",
                "accepted_move_count",
                "eval_total",
                "eval_cloud",
                "eval_trial",
                "constraint_rejected_count",
                "final_cloud_complete",
                "final_cloud_point_count",
                "final_evaluated_cloud_count",
                "final_rejected_cloud_count",
                "final_finite_cloud_count",
                "final_finite_cloud_rate",
                "final_improving_cloud_count",
                "final_improving_cloud_rate",
                "final_best_cloud_gain",
                "final_worst_cloud_gain",
                "final_top_improving_cloud_parameters",
                "final_top_families",
                "sig_l",
                "rootb1",
                "rootb2",
                "rootk1",
                "rootk2",
                "root_gap_min",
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
            ["start_variant", "round", "parameter_index", "parameter", "family", "direction", "multiplier", "step", "trial_value", "previous_lprob", "trial_lprob", "gain_vs_previous", "accepted", "move_status", "error"],
        )
        write_tsv(
            ROUND_TSV,
            rounds,
            ["start_variant", "round", "pre_round_lprob", "pre_improving_cloud_rate", "pre_best_cloud_gain", "pre_rejected_cloud_count", "pre_top_improving_cloud_parameters", "pre_top_families", "accepted_this_round", "round_lprob_gain", "round_stop_reason"],
        )
        write_tsv(
            FINAL_CLOUD_TSV,
            final_clouds,
            ["start_variant", "parameter_index", "parameter", "family", "direction", "sign", "center_value", "proposal_scale", "scale_source", "trial_value", "lprior", "llike", "lprob", "gain_vs_center", "all_finite", "move_status", "error"],
        )
        write_tsv(
            ROUTE_TSV,
            [{**route, "phase": "D356", "seed": SEED}],
            ["phase", "seed", "route", "status", "evidence", "next_action", "nonclaim"],
        )
        write_markdown(verdict, summaries, route)
        result.update(
            {
                "verdict": verdict,
                "elapsed_seconds": time.time() - started,
                "summary": rel(SUMMARY_TSV),
                "route_matrix": rel(ROUTE_TSV),
                "phase_result": rel(PHASE_RESULT),
                "route": route,
                "summaries": summaries,
            }
        )
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D356_APPENDIX_K_SOURCE_GUARDED_CONTINUATION_BLOCKED",
                "error": f"{type(exc).__name__}: {exc}",
                "traceback_tail": traceback.format_exc().splitlines()[-12:],
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2

    manifest_rows = []
    for kind, path in [
        ("plan", PLAN),
        ("script", Path(__file__).resolve()),
        ("summary", SUMMARY_TSV),
        ("start_screen", START_TSV),
        ("trace", TRACE_TSV),
        ("round_summary", ROUND_TSV),
        ("final_cloud", FINAL_CLOUD_TSV),
        ("route_matrix", ROUTE_TSV),
        ("phase_result", PHASE_RESULT),
        ("senior_readout", SENIOR_READOUT),
        ("json_result", RESULT_JSON),
    ]:
        if path.exists():
            manifest_rows.append({"artifact": kind, "path": rel(path), "sha256": sha256(path)})
    write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "path", "sha256"])
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
