#!/usr/bin/env python3
"""D360 Appendix K source-guarded profile/mode construction.

Bounded pre-sampler diagnostic only. This script creates package-local
candidate artifacts; it never edits source YAML/data/model files.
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

PLAN = ROOT / "docs/plans/bgs_d360_appendix_k_guarded_profile_mode_construction_plan_2026_07_03.md"
D356_SCRIPT = BASE / "bgs_d356_appendix_k_source_guarded_continuation_2026_07_02/run/d356_appendix_k_source_guarded_continuation.py"
D357_CANDIDATE = BASE / "bgs_d357_appendix_k_source_guarded_continuation_extension_2026_07_02/local_outputs/appendix_k_extended_1983q1_2019q4_published_named_roots_sigl_0p1_d356_d356_source_guarded_candidate.json"
D357_CLOUD = BASE / "bgs_d357_appendix_k_source_guarded_continuation_extension_2026_07_02/run/d357_final_cloud.tsv"
D359_DECOMP = BASE / "bgs_d359_appendix_k_cbl_persistence_source_likelihood_decomposition_2026_07_02/run/d359_top_direction_decomposition.tsv"

RESULT_JSON = RUN / "d360_appendix_k_guarded_profile_mode_construction_result.json"
BASELINE_TSV = RUN / "d360_baseline_screen.tsv"
PROFILE_TSV = RUN / "d360_parameter_profiles.tsv"
TRACE_TSV = RUN / "d360_guarded_line_search_trace.tsv"
ROUND_TSV = RUN / "d360_round_summary.tsv"
FINAL_CLOUD_TSV = RUN / "d360_final_cloud.tsv"
SUMMARY_TSV = RUN / "d360_summary.tsv"
ROUTE_TSV = RUN / "d360_route_matrix.tsv"
MANIFEST_TSV = RUN / "d360_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d360_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d360.md"
NODE_CARD = NODE_DIR / "d360_node_appendix_k_guarded_profile_mode_construction.md"

SEED = "appendix_k_extended_1983q1_2019q4"
START_VARIANT = "published_named_roots_sigl_0.1_d356"

PROFILE_PARAMS = [
    "sig_cbl",
    "rho_z",
    "rho_g",
    "mean_term_spread",
    "lamb_cbl",
    "rho_cbl",
    "zeta_p",
    "trend",
    "LEV",
    "sig_p",
    "h",
    "sig_w",
    "psi",
    "sig_qe_k",
    "rho_u",
    "mu_p",
    "sig_u",
]

MAX_ROUNDS = 42
TOP_DIRECTIONS_PER_ROUND = 18
MAX_TOTAL_EVALS = 9500
PROFILE_MULTIPLIERS = [-128, -64, -32, -16, -8, -4, -2, -1, -0.5, 0, 0.5, 1, 2, 4, 8, 16, 32, 64, 128]
LINE_MULTIPLIERS = [1, 2, 4, 8, 16, 32, 64]
IMPROVEMENT_TOL = 1e-6
CLOUD_IMPROVEMENT_TOL = 1e-4
FINITE_RATE_PASS = 0.95
IMPROVEMENT_RATE_PASS = 0.20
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


def load_module(path: Path, name: str):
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


def load_candidate() -> tuple[list[str], np.ndarray, dict[str, Any]]:
    payload = json.loads(D357_CANDIDATE.read_text(encoding="utf-8"))
    return [str(x) for x in payload["parameter_names"]], np.asarray(payload["candidate_vector"], dtype=float), payload


def values(names: list[str], vector: np.ndarray) -> dict[str, float]:
    return {name: float(vector[idx]) for idx, name in enumerate(names)}


def d357_scale_map() -> dict[tuple[int, str], dict[str, str]]:
    out: dict[tuple[int, str], dict[str, str]] = {}
    for row in read_tsv(D357_CLOUD):
        if row.get("start_variant") != START_VARIANT:
            continue
        try:
            idx = int(row.get("parameter_index", "-1"))
        except ValueError:
            continue
        direction = row.get("direction", "")
        if idx >= 0 and direction in {"minus", "plus"}:
            out[(idx, direction)] = row
    return out


def scale_for(scale_map: dict[tuple[int, str], dict[str, str]], idx: int, direction: str, value: float) -> tuple[float, str]:
    row = scale_map.get((idx, direction))
    scale = safe_float(row.get("proposal_scale")) if row else math.nan
    source = "d357_final_cloud" if row else "fallback_missing_d357_row"
    if not math.isfinite(scale) or scale <= 0:
        scale = max(1e-5, 0.0025 * max(abs(value), 1.0))
        source = "fallback_bad_d357_scale"
    return scale, source


def counted_eval(d309: Any, mod: Any, vector: np.ndarray, counter: dict[str, int], kind: str) -> dict[str, Any]:
    counter[kind] = counter.get(kind, 0) + 1
    counter["total"] = counter.get("total", 0) + 1
    return d309.evaluate_components(mod, vector)


def source_cloud_pass(summary: dict[str, Any]) -> bool:
    return bool(
        summary.get("cloud_complete")
        and safe_float(summary.get("finite_cloud_rate")) >= FINITE_RATE_PASS
        and safe_float(summary.get("improving_cloud_rate")) < IMPROVEMENT_RATE_PASS
        and safe_float(summary.get("best_cloud_gain")) < BEST_GAIN_PASS
    )


def perturb_guarded(d356: Any, d349: Any, names: list[str], vector: np.ndarray, idx: int, sign: int, step: float, lower: float, upper: float) -> tuple[np.ndarray, float, str]:
    return d356.constrained_perturb(d349, names, vector, idx, sign, step, lower, upper)


def profile_parameters(d356: Any, d349: Any, mod: Any, names: list[str], center: np.ndarray, base_lprob: float, scale_map: dict[tuple[int, str], dict[str, str]], counter: dict[str, int], stage: str) -> list[dict[str, Any]]:
    bounds = d349.D309.bounds_for(mod, len(names))
    rows: list[dict[str, Any]] = []
    seen: set[tuple[str, float]] = set()
    base_comp = d349.D309.evaluate_components(mod, center)
    for name in PROFILE_PARAMS:
        if name not in names:
            continue
        idx = names.index(name)
        lower, upper = bounds[idx]
        center_value = float(center[idx])
        plus_scale, plus_source = scale_for(scale_map, idx, "plus", center_value)
        minus_scale, minus_source = scale_for(scale_map, idx, "minus", center_value)
        for mult in PROFILE_MULTIPLIERS:
            if counter["total"] >= MAX_TOTAL_EVALS:
                break
            if mult == 0:
                trial = center.copy()
                trial_value = center_value
                comp = base_comp
                direction = "center"
                scale = 0.0
                scale_source = "center"
                move_status = "center"
            else:
                direction = "plus" if mult > 0 else "minus"
                sign = 1 if mult > 0 else -1
                scale = plus_scale if sign > 0 else minus_scale
                scale_source = plus_source if sign > 0 else minus_source
                trial, trial_value, move_status = perturb_guarded(
                    d356,
                    d349,
                    names,
                    center,
                    idx,
                    sign,
                    abs(float(mult)) * scale,
                    lower,
                    upper,
                )
                key = (name, round(float(trial_value), 12))
                if key in seen:
                    continue
                seen.add(key)
                if move_status.startswith("source_guard_rejected"):
                    comp = {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": move_status}
                else:
                    comp = counted_eval(d349.D309, mod, trial, counter, f"profile_{stage}")
            rows.append(
                {
                    "stage": stage,
                    "parameter_index": idx,
                    "parameter": name,
                    "multiplier": mult,
                    "direction": direction,
                    "center_value": center_value,
                    "trial_value": trial_value,
                    "step_scale": scale,
                    "scale_source": scale_source,
                    "lprior": comp["lprior"],
                    "llike": comp["llike"],
                    "lprob": comp["lprob"],
                    "gain_vs_stage_center": float(comp["lprob"] - base_lprob) if comp.get("all_finite") else math.nan,
                    "all_finite": comp["all_finite"],
                    "move_status": move_status,
                    "error": comp["error"],
                }
            )
    return rows


def line_search_move(
    d356: Any,
    d349: Any,
    mod: Any,
    names: list[str],
    current: np.ndarray,
    current_comp: dict[str, Any],
    cloud_row: dict[str, Any],
    scale_map: dict[tuple[int, str], dict[str, str]],
    counter: dict[str, int],
    round_no: int,
) -> tuple[np.ndarray, dict[str, Any], list[dict[str, Any]], bool]:
    bounds = d349.D309.bounds_for(mod, len(names))
    idx = int(cloud_row["parameter_index"])
    name = names[idx]
    direction = str(cloud_row["direction"])
    sign = -1 if direction == "minus" else 1
    base_value = float(current[idx])
    step, scale_source = scale_for(scale_map, idx, direction, base_value)
    lower, upper = bounds[idx]
    rows: list[dict[str, Any]] = []
    best_gain = -math.inf
    best_trial: np.ndarray | None = None
    best_comp: dict[str, Any] | None = None
    best_trace_index = -1
    for multiplier in LINE_MULTIPLIERS:
        if counter["total"] >= MAX_TOTAL_EVALS:
            break
        trial, trial_value, move_status = perturb_guarded(
            d356,
            d349,
            names,
            current,
            idx,
            sign,
            multiplier * step,
            lower,
            upper,
        )
        if move_status.startswith("source_guard_rejected"):
            comp = {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": move_status}
            gain = math.nan
        else:
            comp = counted_eval(d349.D309, mod, trial, counter, "line_search")
            gain = float(comp["lprob"] - current_comp["lprob"]) if comp["all_finite"] else math.nan
        row = {
            "round": round_no,
            "parameter_index": idx,
            "parameter": name,
            "family": d356.family(name),
            "direction": direction,
            "multiplier": multiplier,
            "step": step,
            "scale_source": scale_source,
            "previous_value": base_value,
            "trial_value": trial_value,
            "previous_lprior": current_comp["lprior"],
            "previous_llike": current_comp["llike"],
            "previous_lprob": current_comp["lprob"],
            "trial_lprior": comp["lprior"],
            "trial_llike": comp["llike"],
            "trial_lprob": comp["lprob"],
            "delta_lprior": float(comp["lprior"] - current_comp["lprior"]) if comp["all_finite"] else math.nan,
            "delta_llike": float(comp["llike"] - current_comp["llike"]) if comp["all_finite"] else math.nan,
            "gain_vs_previous": gain,
            "accepted": False,
            "move_status": move_status,
            "error": comp["error"],
        }
        rows.append(row)
        if math.isfinite(gain) and gain > best_gain:
            best_gain = gain
            best_trial = trial
            best_comp = comp
            best_trace_index = len(rows) - 1
    if best_trial is not None and best_comp is not None and best_gain > IMPROVEMENT_TOL:
        rows[best_trace_index]["accepted"] = True
        return best_trial, best_comp, rows, True
    return current, current_comp, rows, False


def save_candidate(names: list[str], vector: np.ndarray, summary: dict[str, Any]) -> tuple[Path, Path]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    stem = f"{SEED}_{START_VARIANT.replace('.', 'p')}_d360_guarded_profile_candidate"
    json_path = LOCAL / f"{stem}.json"
    npz_path = LOCAL / f"{stem}.npz"
    payload = {
        "seed": SEED,
        "start_variant": START_VARIANT,
        "parameter_names": names,
        "candidate_vector": [float(x) for x in vector],
        "summary": summary,
        "source_candidate": rel(D357_CANDIDATE),
        "nonclaims": [
            "not_posterior_mode",
            "not_covariance",
            "not_mcmc",
            "not_appendix_replication",
            "not_final_bgs_truth",
        ],
    }
    json_path.write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    np.savez(npz_path, parameter_names=np.asarray(names, dtype=object), candidate_vector=vector)
    return json_path, npz_path


def profile_class(rows: list[dict[str, Any]], stage: str, parameter: str, direction: str) -> dict[str, Any]:
    relevant = [
        row for row in rows
        if row.get("stage") == stage
        and row.get("parameter") == parameter
        and row.get("direction") == direction
        and row.get("all_finite") is True
        and math.isfinite(safe_float(row.get("gain_vs_stage_center")))
    ]
    if not relevant:
        return {"parameter": parameter, "stage": stage, "classification": "no_finite_profile", "best_gain": math.nan, "best_multiplier": math.nan, "best_value": math.nan}
    relevant.sort(key=lambda row: safe_float(row["multiplier"]))
    best = max(relevant, key=lambda row: safe_float(row["gain_vs_stage_center"]))
    largest = relevant[-1]
    monotone_edge = bool(
        safe_float(best["multiplier"]) == safe_float(largest["multiplier"])
        and safe_float(best["gain_vs_stage_center"]) > 0.25
    )
    return {
        "parameter": parameter,
        "stage": stage,
        "classification": "monotone_edge_pressure" if monotone_edge else "interior_or_weak_profile",
        "best_gain": safe_float(best["gain_vs_stage_center"]),
        "best_multiplier": safe_float(best["multiplier"]),
        "best_value": safe_float(best["trial_value"]),
    }


def route_decision(summary: dict[str, Any], profile_rows: list[dict[str, Any]]) -> dict[str, Any]:
    if summary.get("final_status") == "guarded_profile_construction_pass":
        route = "appendix_k_guarded_candidate_cloud_gate_pass"
        status = "pass"
        next_action = "plan covariance/mode-certificate preflight for the D360 package-local Appendix K candidate"
    else:
        sig_final = profile_class(profile_rows, "final", "sig_cbl", "plus")
        if sig_final["classification"] == "monotone_edge_pressure":
            route = "appendix_k_sig_cbl_likelihood_profile_boundary"
            status = "source_guarded_pre_sampler_blocker"
            next_action = "document sig_cbl likelihood/data pressure and inspect whether Appendix K observable/scaling or model interpretation explains the monotone profile before covariance or sampler work"
        elif safe_float(summary.get("final_lprob_gain_vs_start")) > 5.0:
            route = "appendix_k_unfinished_pre_mode_construction"
            status = "pre_mode_incomplete"
            next_action = "continue bounded source-root-guarded construction only if remaining top directions are source-backed and not guard artifacts"
        else:
            route = "appendix_k_guarded_construction_blocked_or_stalled"
            status = "blocked_or_stalled"
            next_action = "inspect exact guard/runtime blockers and source/code evidence before further runtime"
    evidence = (
        f"final_lprob={summary.get('final_lprob')} gain={summary.get('final_lprob_gain_vs_start')} "
        f"finite={summary.get('final_finite_cloud_count')}/{summary.get('final_evaluated_cloud_count')} "
        f"improve_rate={summary.get('final_improving_cloud_rate')} best_gain={summary.get('final_best_cloud_gain')} "
        f"top={summary.get('final_top_improving_cloud_parameters')} guard={summary.get('final_guard_ok')}:{summary.get('final_guard_issues')}"
    )
    return {
        "route": route,
        "status": status,
        "evidence": evidence,
        "next_action": next_action,
        "nonclaim": "pre-sampler profile/mode-construction diagnostic only; not posterior mode, covariance, sampler readiness, Appendix replication, final BGS truth, or paper-error proof",
    }


def write_markdown(verdict: str, summary: dict[str, Any], route: dict[str, Any], profile_rows: list[dict[str, Any]]) -> None:
    profile_bits = [
        profile_class(profile_rows, "initial", "sig_cbl", "plus"),
        profile_class(profile_rows, "final", "sig_cbl", "plus"),
        profile_class(profile_rows, "final", "rho_z", "plus"),
        profile_class(profile_rows, "final", "mean_term_spread", "plus"),
        profile_class(profile_rows, "final", "lamb_cbl", "minus"),
    ]
    profile_lines = "\n".join(
        f"| {row['stage']} | {row['parameter']} | {row['classification']} | {row['best_gain']} | {row['best_multiplier']} | {row['best_value']} |"
        for row in profile_bits
    )
    PHASE_RESULT.write_text(
        f"""# D360 Phase Result: Appendix K Guarded Profile Mode Construction

Date: 2026-07-03 HKT

Verdict: `{verdict}`

D360 started from the D357 best Appendix K source-root-guarded candidate and
ran bounded profile/line-search construction under the same source-root and
positivity guards. It did not edit source YAML/data/model files and did not run
covariance, posterior sampling, MCMC, counterfactuals, or Appendix-output
replication.

## Candidate Summary

- Final status: `{summary.get('final_status')}`
- Start lprob: `{summary.get('start_lprob')}`
- Final lprob: `{summary.get('final_lprob')}`
- Lprob gain versus D357 start: `{summary.get('final_lprob_gain_vs_start')}`
- Accepted moves: `{summary.get('accepted_move_count')}`
- Evaluation count: `{summary.get('eval_total')}`
- Final guard: `{summary.get('final_guard_ok')}:{summary.get('final_guard_issues')}`
- Final cloud finite rate: `{summary.get('final_finite_cloud_rate')}`
- Final cloud improving rate: `{summary.get('final_improving_cloud_rate')}`
- Final best cloud gain: `{summary.get('final_best_cloud_gain')}`
- Final top directions: `{summary.get('final_top_improving_cloud_parameters')}`

## Profile Classification

| stage | parameter | classification | best gain | best multiplier | best value |
| --- | --- | --- | --- | --- | --- |
{profile_lines}

## Route Decision

- Route: `{route['route']}`
- Status: `{route['status']}`
- Evidence: {route['evidence']}
- Next action: {route['next_action']}

## Artifacts

- Baseline screen: `run/d360_baseline_screen.tsv`
- Parameter profiles: `run/d360_parameter_profiles.tsv`
- Line-search trace: `run/d360_guarded_line_search_trace.tsv`
- Round summary: `run/d360_round_summary.tsv`
- Final cloud: `run/d360_final_cloud.tsv`
- Summary: `run/d360_summary.tsv`
- Route matrix: `run/d360_route_matrix.tsv`
- JSON result: `run/d360_appendix_k_guarded_profile_mode_construction_result.json`

## Nonclaims

No posterior mode, covariance, sampler readiness, Dynare agreement, Appendix K
table/figure replication, final BGS truth, paper-error proof, or committee
submission readiness is certified by D360.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D360 Appendix K Guarded Profile Mode Construction

D360 verdict: `{verdict}`.

Route: `{route['route']}`. Evidence: {route['evidence']}

Use this only as Appendix K pre-sampler evidence. It either nominates a
covariance/mode-certificate preflight if the cloud gate passed, or sharpens the
remaining Appendix K blocker if it did not.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D360 Node: Appendix K Guarded Profile Mode Construction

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
        "phase": "D360",
        "objective": "Appendix K guarded profile/mode construction",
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
    required = [PLAN, D356_SCRIPT, D357_CANDIDATE, D357_CLOUD, D359_DECOMP]
    missing = [path for path in required if not path.exists()]
    if missing:
        result.update({"verdict": "D360_APPENDIX_K_GUARDED_PROFILE_MODE_CONSTRUCTION_BLOCKED", "missing": [rel(path) for path in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2

    try:
        d356 = load_module(D356_SCRIPT, "d360_d356")
        d349 = d356.load_module(d356.D349_SCRIPT, "d360_d349")
        d349.PKG = PKG
        d349.RUN = RUN
        d349.LOCAL = LOCAL
        d349.NODE_DIR = NODE_DIR
        d349.PLAN = PLAN
        d349.RESULT_JSON = RESULT_JSON
        d349.D309 = d349.load_module(d349.D309_SCRIPT, "d360_d349_d309")
        d349.D341 = d349.load_module(d349.D341_SCRIPT, "d360_d349_d341")
        d349.D341.D309 = d349.D309
        seed_info = next(item for item in d349.D309.SEEDS if item["seed"] == SEED)
        mod, loaded = d349.D309.setup_model(seed_info)
        names, current, source_payload = load_candidate()
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if names != prior_names:
            raise RuntimeError("parameter names mismatch between D357 candidate and pydsge model")

        counter: dict[str, int] = {"total": 0, "profile_initial": 0, "profile_final": 0, "line_search": 0, "cloud": 0}
        baseline_ok, baseline_issues = d356.source_guard(names, current)
        start_comp = d349.D309.evaluate_components(mod, current) if baseline_ok else {
            "lprior": math.nan,
            "llike": math.nan,
            "lprob": math.nan,
            "all_finite": False,
            "error": f"source_guard_rejected:{baseline_issues}",
        }
        vals = values(names, current)
        baseline_rows = [{
            "start_variant": START_VARIANT,
            "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
            "source_guard_ok": baseline_ok,
            "source_guard_issues": baseline_issues,
            "lprior": start_comp["lprior"],
            "llike": start_comp["llike"],
            "lprob": start_comp["lprob"],
            "all_finite": start_comp["all_finite"],
            "sig_cbl": vals.get("sig_cbl", math.nan),
            "rho_z": vals.get("rho_z", math.nan),
            "rho_g": vals.get("rho_g", math.nan),
            "mean_term_spread": vals.get("mean_term_spread", math.nan),
            "lamb_cbl": vals.get("lamb_cbl", math.nan),
            "rho_cbl": vals.get("rho_cbl", math.nan),
            "root_gap_min": d356.root_gap(vals),
            "source_candidate_json": rel(D357_CANDIDATE),
            "error": start_comp["error"],
        }]
        write_tsv(
            BASELINE_TSV,
            baseline_rows,
            ["start_variant", "loaded_rows", "source_guard_ok", "source_guard_issues", "lprior", "llike", "lprob", "all_finite", "sig_cbl", "rho_z", "rho_g", "mean_term_spread", "lamb_cbl", "rho_cbl", "root_gap_min", "source_candidate_json", "error"],
        )
        if not start_comp["all_finite"]:
            raise RuntimeError(f"baseline candidate is not finite: {start_comp['error']}")

        scale_map = d357_scale_map()
        profile_rows = profile_parameters(d356, d349, mod, names, current, float(start_comp["lprob"]), scale_map, counter, "initial")

        trace_rows: list[dict[str, Any]] = []
        round_rows: list[dict[str, Any]] = []
        current_comp = start_comp
        accepted_moves = 0
        stop_reason = "max_rounds_exhausted"
        for round_no in range(1, MAX_ROUNDS + 1):
            if counter["total"] + 2 * len(names) > MAX_TOTAL_EVALS:
                stop_reason = "eval_budget_reserved_for_final_cloud"
                break
            cloud_counter = {"total": 0, "cloud": 0, "trial": 0, "rejected": 0}
            cloud_summary, cloud_rows = d356.deterministic_cloud(d349, mod, current, names, scale_map, float(current_comp["lprob"]), cloud_counter)
            counter["total"] += cloud_counter["total"]
            counter["cloud"] += cloud_counter.get("cloud", 0)
            improving = [row for row in cloud_rows if row["all_finite"] and safe_float(row["gain_vs_center"]) > CLOUD_IMPROVEMENT_TOL]
            improving.sort(key=lambda row: safe_float(row["gain_vs_center"]), reverse=True)
            round_row = {
                "round": round_no,
                "pre_round_lprior": current_comp["lprior"],
                "pre_round_llike": current_comp["llike"],
                "pre_round_lprob": current_comp["lprob"],
                "pre_improving_cloud_rate": cloud_summary["improving_cloud_rate"],
                "pre_best_cloud_gain": cloud_summary["best_cloud_gain"],
                "pre_top_improving_cloud_parameters": cloud_summary["top_improving_cloud_parameters"],
                "accepted_this_round": 0,
                "round_lprob_gain": 0.0,
                "round_stop_reason": "completed",
            }
            if source_cloud_pass(cloud_summary):
                stop_reason = "cloud_pass_before_round_moves"
                round_row["round_stop_reason"] = stop_reason
                round_rows.append(round_row)
                break
            if not improving:
                stop_reason = "no_improving_cloud_directions"
                round_row["round_stop_reason"] = stop_reason
                round_rows.append(round_row)
                break
            before_lprob = float(current_comp["lprob"])
            for cloud_row in improving[:TOP_DIRECTIONS_PER_ROUND]:
                if counter["total"] >= MAX_TOTAL_EVALS:
                    stop_reason = "eval_budget_exhausted_during_line_search"
                    break
                current, current_comp, rows, took = line_search_move(
                    d356,
                    d349,
                    mod,
                    names,
                    current,
                    current_comp,
                    cloud_row,
                    scale_map,
                    counter,
                    round_no,
                )
                trace_rows.extend(rows)
                if took:
                    accepted_moves += 1
                    round_row["accepted_this_round"] += 1
                if counter["total"] >= MAX_TOTAL_EVALS:
                    stop_reason = "eval_budget_exhausted_during_line_search"
                    break
            round_row["round_lprob_gain"] = float(current_comp["lprob"] - before_lprob)
            if round_row["accepted_this_round"] == 0 and stop_reason == "max_rounds_exhausted":
                stop_reason = "no_accepted_moves_this_round"
            if stop_reason != "max_rounds_exhausted":
                round_row["round_stop_reason"] = stop_reason
                round_rows.append(round_row)
                break
            round_rows.append(round_row)

        final_profile_rows = profile_parameters(d356, d349, mod, names, current, float(current_comp["lprob"]), scale_map, counter, "final")
        profile_rows.extend(final_profile_rows)
        final_counter = {"total": 0, "cloud": 0, "trial": 0, "rejected": 0}
        final_cloud_summary, final_cloud_rows = d356.deterministic_cloud(d349, mod, current, names, scale_map, float(current_comp["lprob"]), final_counter)
        counter["total"] += final_counter["total"]
        counter["cloud"] += final_counter.get("cloud", 0)
        for row in final_cloud_rows:
            row.update({"start_variant": START_VARIANT, "stage": "final"})
        final_ok, final_issues = d356.source_guard(names, current)
        final_status = "guarded_profile_construction_pass" if source_cloud_pass(final_cloud_summary) and final_ok else "guarded_profile_construction_partial"
        final_vals = values(names, current)
        summary = {
            "seed": SEED,
            "appendix": "K",
            "start_variant": START_VARIANT,
            "final_status": final_status,
            "stop_reason": stop_reason,
            "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
            "start_lprior": start_comp["lprior"],
            "start_llike": start_comp["llike"],
            "start_lprob": start_comp["lprob"],
            "final_lprior": current_comp["lprior"],
            "final_llike": current_comp["llike"],
            "final_lprob": current_comp["lprob"],
            "final_lprior_gain_vs_start": float(current_comp["lprior"] - start_comp["lprior"]),
            "final_llike_gain_vs_start": float(current_comp["llike"] - start_comp["llike"]),
            "final_lprob_gain_vs_start": float(current_comp["lprob"] - start_comp["lprob"]),
            "accepted_move_count": accepted_moves,
            "eval_total": counter["total"],
            "eval_profile_initial": counter.get("profile_initial", 0),
            "eval_profile_final": counter.get("profile_final", 0),
            "eval_line_search": counter.get("line_search", 0),
            "eval_cloud": counter.get("cloud", 0),
            "final_guard_ok": final_ok,
            "final_guard_issues": final_issues,
            "final_cloud_complete": final_cloud_summary["cloud_complete"],
            "final_cloud_point_count": final_cloud_summary["cloud_point_count"],
            "final_evaluated_cloud_count": final_cloud_summary["evaluated_cloud_count"],
            "final_rejected_cloud_count": final_cloud_summary["rejected_cloud_count"],
            "final_finite_cloud_count": final_cloud_summary["finite_cloud_count"],
            "final_finite_cloud_rate": final_cloud_summary["finite_cloud_rate"],
            "final_improving_cloud_count": final_cloud_summary["improving_cloud_count"],
            "final_improving_cloud_rate": final_cloud_summary["improving_cloud_rate"],
            "final_best_cloud_gain": final_cloud_summary["best_cloud_gain"],
            "final_worst_cloud_gain": final_cloud_summary["worst_cloud_gain"],
            "final_top_improving_cloud_parameters": final_cloud_summary["top_improving_cloud_parameters"],
            "final_top_families": d356.top_family_string(final_cloud_summary["top_improving_cloud_parameters"]),
            "sig_cbl": final_vals.get("sig_cbl", math.nan),
            "rho_z": final_vals.get("rho_z", math.nan),
            "rho_g": final_vals.get("rho_g", math.nan),
            "mean_term_spread": final_vals.get("mean_term_spread", math.nan),
            "lamb_cbl": final_vals.get("lamb_cbl", math.nan),
            "rho_cbl": final_vals.get("rho_cbl", math.nan),
            "rootb1": final_vals.get("rootb1", math.nan),
            "rootb2": final_vals.get("rootb2", math.nan),
            "rootk1": final_vals.get("rootk1", math.nan),
            "rootk2": final_vals.get("rootk2", math.nan),
            "root_gap_min": d356.root_gap(final_vals),
        }
        json_path, npz_path = save_candidate(names, current, summary)
        summary["candidate_json"] = rel(json_path)
        summary["candidate_npz"] = rel(npz_path)
        summary["candidate_json_sha256"] = sha256(json_path)
        summary["candidate_npz_sha256"] = sha256(npz_path)
        route = route_decision(summary, profile_rows)
        if route["status"] == "pass":
            verdict = "D360_APPENDIX_K_GUARDED_PROFILE_MODE_CONSTRUCTION_PASS"
        elif route["route"] == "appendix_k_sig_cbl_likelihood_profile_boundary":
            verdict = "D360_APPENDIX_K_SIG_CBL_PROFILE_BOUNDARY_CLASSIFIED"
        else:
            verdict = "D360_APPENDIX_K_GUARDED_PROFILE_MODE_CONSTRUCTION_PARTIAL"

        write_tsv(
            PROFILE_TSV,
            profile_rows,
            ["stage", "parameter_index", "parameter", "multiplier", "direction", "center_value", "trial_value", "step_scale", "scale_source", "lprior", "llike", "lprob", "gain_vs_stage_center", "all_finite", "move_status", "error"],
        )
        write_tsv(
            TRACE_TSV,
            trace_rows,
            ["round", "parameter_index", "parameter", "family", "direction", "multiplier", "step", "scale_source", "previous_value", "trial_value", "previous_lprior", "previous_llike", "previous_lprob", "trial_lprior", "trial_llike", "trial_lprob", "delta_lprior", "delta_llike", "gain_vs_previous", "accepted", "move_status", "error"],
        )
        write_tsv(
            ROUND_TSV,
            round_rows,
            ["round", "pre_round_lprior", "pre_round_llike", "pre_round_lprob", "pre_improving_cloud_rate", "pre_best_cloud_gain", "pre_top_improving_cloud_parameters", "accepted_this_round", "round_lprob_gain", "round_stop_reason"],
        )
        write_tsv(
            FINAL_CLOUD_TSV,
            final_cloud_rows,
            ["stage", "start_variant", "parameter_index", "parameter", "family", "direction", "sign", "center_value", "proposal_scale", "scale_source", "trial_value", "lprior", "llike", "lprob", "gain_vs_center", "all_finite", "move_status", "error"],
        )
        write_tsv(
            SUMMARY_TSV,
            [summary],
            [
                "seed",
                "appendix",
                "start_variant",
                "final_status",
                "stop_reason",
                "loaded_rows",
                "start_lprior",
                "start_llike",
                "start_lprob",
                "final_lprior",
                "final_llike",
                "final_lprob",
                "final_lprior_gain_vs_start",
                "final_llike_gain_vs_start",
                "final_lprob_gain_vs_start",
                "accepted_move_count",
                "eval_total",
                "eval_profile_initial",
                "eval_profile_final",
                "eval_line_search",
                "eval_cloud",
                "final_guard_ok",
                "final_guard_issues",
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
                "sig_cbl",
                "rho_z",
                "rho_g",
                "mean_term_spread",
                "lamb_cbl",
                "rho_cbl",
                "rootb1",
                "rootb2",
                "rootk1",
                "rootk2",
                "root_gap_min",
                "candidate_json",
                "candidate_npz",
                "candidate_json_sha256",
                "candidate_npz_sha256",
            ],
        )
        write_tsv(ROUTE_TSV, [{**route, "phase": "D360", "seed": SEED}], ["phase", "seed", "route", "status", "evidence", "next_action", "nonclaim"])
        write_markdown(verdict, summary, route, profile_rows)
        result.update(
            {
                "verdict": verdict,
                "elapsed_seconds": time.time() - started,
                "summary": rel(SUMMARY_TSV),
                "route_matrix": rel(ROUTE_TSV),
                "phase_result": rel(PHASE_RESULT),
                "route": route,
                "summary_row": summary,
                "profile_classification": {
                    "initial_sig_cbl_plus": profile_class(profile_rows, "initial", "sig_cbl", "plus"),
                    "final_sig_cbl_plus": profile_class(profile_rows, "final", "sig_cbl", "plus"),
                },
            }
        )
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D360_APPENDIX_K_GUARDED_PROFILE_MODE_CONSTRUCTION_BLOCKED",
                "elapsed_seconds": time.time() - started,
                "error": f"{type(exc).__name__}: {exc}",
                "traceback_tail": traceback.format_exc().splitlines()[-16:],
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2

    manifest_rows = []
    for kind, path in [
        ("plan", PLAN),
        ("script", Path(__file__).resolve()),
        ("baseline_screen", BASELINE_TSV),
        ("parameter_profiles", PROFILE_TSV),
        ("line_search_trace", TRACE_TSV),
        ("round_summary", ROUND_TSV),
        ("final_cloud", FINAL_CLOUD_TSV),
        ("summary", SUMMARY_TSV),
        ("route_matrix", ROUTE_TSV),
        ("phase_result", PHASE_RESULT),
        ("senior_readout", SENIOR_READOUT),
        ("node_card", NODE_CARD),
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
