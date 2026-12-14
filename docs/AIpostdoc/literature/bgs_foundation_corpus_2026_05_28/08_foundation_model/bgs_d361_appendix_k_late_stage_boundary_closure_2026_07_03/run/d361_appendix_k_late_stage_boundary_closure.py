#!/usr/bin/env python3
"""D361 Appendix K late-stage boundary closure.

This imports the D360 guarded profile machinery but writes D361-specific
artifacts and route classifications. Package-local diagnostic only.
"""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
import re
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

PLAN = ROOT / "docs/plans/bgs_d361_appendix_k_late_stage_boundary_closure_plan_2026_07_03.md"
D360_SCRIPT = BASE / "bgs_d360_appendix_k_guarded_profile_mode_construction_2026_07_03/run/d360_appendix_k_guarded_profile_mode_construction.py"
D360_CANDIDATE = BASE / "bgs_d360_appendix_k_guarded_profile_mode_construction_2026_07_03/local_outputs/appendix_k_extended_1983q1_2019q4_published_named_roots_sigl_0p1_d356_d360_guarded_profile_candidate.json"
D360_CLOUD = BASE / "bgs_d360_appendix_k_guarded_profile_mode_construction_2026_07_03/run/d360_final_cloud.tsv"
K_YAML = BASE / "bgs_d306_appendix_j_k_sample_variant_seed_preflight_2026_07_02/local_inputs/bgs_rnk_exo_appendix_k_extended_1983q1_2019q4_d306.yaml"

RESULT_JSON = RUN / "d361_appendix_k_late_stage_boundary_closure_result.json"
SOURCE_ANCHORS_TSV = RUN / "d361_source_anchor_table.tsv"
BASELINE_TSV = RUN / "d361_baseline_screen.tsv"
PROFILE_TSV = RUN / "d361_parameter_profiles.tsv"
TRACE_TSV = RUN / "d361_guarded_line_search_trace.tsv"
ROUND_TSV = RUN / "d361_round_summary.tsv"
FINAL_CLOUD_TSV = RUN / "d361_final_cloud.tsv"
SUMMARY_TSV = RUN / "d361_summary.tsv"
ROUTE_TSV = RUN / "d361_route_matrix.tsv"
MANIFEST_TSV = RUN / "d361_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d361_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d361.md"
NODE_CARD = NODE_DIR / "d361_node_appendix_k_late_stage_boundary_closure.md"

SEED = "appendix_k_extended_1983q1_2019q4"
START_VARIANT = "published_named_roots_sigl_0.1_d356_d360"

D361_PROFILE_PARAMS = [
    "pac",
    "lamb_cbl",
    "rho_lk",
    "alpha",
    "rho_u",
    "h",
    "mu_w",
    "LEV",
    "zeta_w",
    "Phi_p",
    "sig_c",
    "sig_i",
    "zeta_p",
    "sig_cbl",
    "rho_z",
    "rho_g",
    "mean_term_spread",
    "rho_cbl",
    "mean_l",
    "mean_Pi",
]

SOURCE_ANCHOR_PARAMS = [
    "pac",
    "lamb_cbl",
    "rho_lk",
    "alpha",
    "rho_u",
    "h",
    "mu_w",
    "LEV",
    "zeta_w",
    "Phi_p",
    "sig_c",
    "sig_i",
    "zeta_p",
    "sig_cbl",
    "rho_z",
    "rho_g",
    "mean_term_spread",
    "rho_cbl",
    "mean_l",
    "mean_Pi",
]

MAX_TOTAL_EVALS = 12500
MAX_ROUNDS = 52
TOP_DIRECTIONS_PER_ROUND = 20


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
    payload = json.loads(D360_CANDIDATE.read_text(encoding="utf-8"))
    return [str(x) for x in payload["parameter_names"]], np.asarray(payload["candidate_vector"], dtype=float), payload


def values(names: list[str], vector: np.ndarray) -> dict[str, float]:
    return {name: float(vector[idx]) for idx, name in enumerate(names)}


def parse_anchor_line(text: str, block_name: str, name: str) -> tuple[str, str, float | None]:
    lines = text.splitlines()
    in_block = False
    for lineno, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped.startswith(block_name + ":"):
            in_block = True
            continue
        if in_block and stripped and not line.startswith(" ") and not line.startswith("\t"):
            in_block = False
        if in_block and re.match(rf"^\s*{re.escape(name)}\s*:", line):
            raw = line.split(":", 1)[1].strip()
            match = re.search(r"[-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?", raw)
            value = None
            if match:
                try:
                    value = float(match.group(0))
                except ValueError:
                    value = None
            return f"L{lineno}: {stripped}", raw, value
    return "", "", None


def parse_prior_line(text: str, name: str) -> tuple[str, str, float | None, float | None]:
    lines = text.splitlines()
    in_estimation = False
    in_prior = False
    for lineno, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped.startswith("estimation:"):
            in_estimation = True
            in_prior = False
            continue
        if in_estimation and stripped.startswith("prior:"):
            in_prior = True
            continue
        if in_prior and re.match(rf"^\s*{re.escape(name)}\s*:", line):
            raw = line.split(":", 1)[1].strip()
            inside = raw.strip()
            if inside.startswith("[") and "]" in inside:
                inside = inside[1:inside.index("]")]
            tokens = [token.strip() for token in inside.split(",")]
            center = safe_float(tokens[1]) if len(tokens) >= 2 else math.nan
            spread = safe_float(tokens[2]) if len(tokens) >= 3 else math.nan
            return f"L{lineno}: {stripped}", raw, center, spread
    return "", "", None, None


def source_anchor_rows(names: list[str], vector: np.ndarray) -> list[dict[str, Any]]:
    text = K_YAML.read_text(encoding="utf-8")
    vals = values(names, vector)
    rows: list[dict[str, Any]] = []
    for name in SOURCE_ANCHOR_PARAMS:
        cal_line, cal_raw, cal_value = parse_anchor_line(text, "calibration", name)
        prior_line, prior_raw, prior_center, prior_spread = parse_prior_line(text, name)
        candidate = vals.get(name, math.nan)
        rows.append(
            {
                "parameter": name,
                "candidate_value": candidate,
                "calibration_value": cal_value,
                "prior_center": prior_center,
                "prior_spread": prior_spread,
                "candidate_minus_calibration": candidate - cal_value if math.isfinite(candidate) and cal_value is not None else math.nan,
                "candidate_minus_prior_center": candidate - prior_center if math.isfinite(candidate) and prior_center is not None else math.nan,
                "calibration_line": cal_line,
                "prior_line": prior_line,
                "calibration_raw": cal_raw,
                "prior_raw": prior_raw,
            }
        )
    return rows


def save_candidate(names: list[str], vector: np.ndarray, summary: dict[str, Any]) -> tuple[Path, Path]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    stem = f"{SEED}_d361_late_stage_boundary_candidate"
    json_path = LOCAL / f"{stem}.json"
    npz_path = LOCAL / f"{stem}.npz"
    payload = {
        "seed": SEED,
        "start_variant": START_VARIANT,
        "parameter_names": names,
        "candidate_vector": [float(x) for x in vector],
        "summary": summary,
        "source_candidate": rel(D360_CANDIDATE),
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


def profile_best(d360: Any, rows: list[dict[str, Any]], stage: str, parameter: str, direction: str) -> dict[str, Any]:
    return d360.profile_class(rows, stage, parameter, direction)


def route_decision(d360: Any, summary: dict[str, Any], profile_rows: list[dict[str, Any]]) -> dict[str, Any]:
    cloud_pass = d360.source_cloud_pass(
        {
            "cloud_complete": summary.get("final_cloud_complete"),
            "finite_cloud_rate": summary.get("final_finite_cloud_rate"),
            "improving_cloud_rate": summary.get("final_improving_cloud_rate"),
            "best_cloud_gain": summary.get("final_best_cloud_gain"),
        }
    )
    pac_minus = profile_best(d360, profile_rows, "final", "pac", "minus")
    lamb_minus = profile_best(d360, profile_rows, "final", "lamb_cbl", "minus")
    pac_value = safe_float(summary.get("pac"))
    lamb_value = safe_float(summary.get("lamb_cbl"))
    if cloud_pass and bool(summary.get("final_guard_ok")):
        route = "appendix_k_late_stage_cloud_gate_pass"
        status = "pass"
        next_action = "plan covariance/mode-certificate preflight for the D361 Appendix K candidate"
    elif pac_value <= 0.02 or (
        pac_minus["classification"] == "monotone_edge_pressure"
        and safe_float(pac_minus["best_gain"]) > 0.05
    ):
        route = "appendix_k_pac_near_zero_boundary"
        status = "source_prior_boundary_blocker"
        next_action = "document that Appendix K likelihood pushes portfolio adjustment cost toward zero before any covariance or sampler claim"
    elif lamb_value <= 0.10 and safe_float(lamb_minus["best_gain"]) > 0.05:
        route = "appendix_k_lamb_cbl_near_zero_boundary"
        status = "source_prior_boundary_blocker"
        next_action = "document that Appendix K likelihood pushes the CBL liquidity value toward near-zero before any covariance or sampler claim"
    else:
        route = "appendix_k_ordinary_late_stage_pre_mode"
        status = "pre_mode_incomplete"
        next_action = "continue bounded source-root-guarded construction only if remaining directions stay small and source-compatible"
    evidence = (
        f"final_lprob={summary.get('final_lprob')} gain={summary.get('final_lprob_gain_vs_start')} "
        f"finite={summary.get('final_finite_cloud_count')}/{summary.get('final_evaluated_cloud_count')} "
        f"improve_rate={summary.get('final_improving_cloud_rate')} best_gain={summary.get('final_best_cloud_gain')} "
        f"pac={summary.get('pac')} lamb_cbl={summary.get('lamb_cbl')} "
        f"pac_minus={pac_minus.get('classification')}:{pac_minus.get('best_gain')} "
        f"top={summary.get('final_top_improving_cloud_parameters')} guard={summary.get('final_guard_ok')}:{summary.get('final_guard_issues')}"
    )
    return {
        "route": route,
        "status": status,
        "evidence": evidence,
        "next_action": next_action,
        "nonclaim": "pre-sampler late-stage boundary diagnostic only; not posterior mode, covariance, sampler readiness, Appendix replication, final BGS truth, or paper-error proof",
    }


def write_markdown(d360: Any, verdict: str, summary: dict[str, Any], route: dict[str, Any], profile_rows: list[dict[str, Any]]) -> None:
    profile_bits = [
        profile_best(d360, profile_rows, "final", "pac", "minus"),
        profile_best(d360, profile_rows, "final", "lamb_cbl", "minus"),
        profile_best(d360, profile_rows, "final", "rho_lk", "plus"),
        profile_best(d360, profile_rows, "final", "alpha", "minus"),
        profile_best(d360, profile_rows, "final", "rho_u", "minus"),
    ]
    profile_lines = "\n".join(
        f"| {row['stage']} | {row['parameter']} | {row['classification']} | {row['best_gain']} | {row['best_multiplier']} | {row['best_value']} |"
        for row in profile_bits
    )
    PHASE_RESULT.write_text(
        f"""# D361 Phase Result: Appendix K Late-Stage Boundary Closure

Date: 2026-07-03 HKT

Verdict: `{verdict}`

D361 started from the D360 Appendix K candidate and continued bounded
source-root-guarded profile/line-search construction. It did not edit source
YAML/data/model files and did not run covariance, posterior sampling, MCMC,
counterfactuals, or Appendix-output replication.

## Candidate Summary

- Final status: `{summary.get('final_status')}`
- Start lprob: `{summary.get('start_lprob')}`
- Final lprob: `{summary.get('final_lprob')}`
- Lprob gain versus D360 start: `{summary.get('final_lprob_gain_vs_start')}`
- Accepted moves: `{summary.get('accepted_move_count')}`
- Evaluation count: `{summary.get('eval_total')}`
- Final guard: `{summary.get('final_guard_ok')}:{summary.get('final_guard_issues')}`
- Final cloud finite rate: `{summary.get('final_finite_cloud_rate')}`
- Final cloud improving rate: `{summary.get('final_improving_cloud_rate')}`
- Final best cloud gain: `{summary.get('final_best_cloud_gain')}`
- Final `pac`: `{summary.get('pac')}`
- Final `lamb_cbl`: `{summary.get('lamb_cbl')}`
- Final top directions: `{summary.get('final_top_improving_cloud_parameters')}`

## Boundary Profile Classification

| stage | parameter | classification | best gain | best multiplier | best value |
| --- | --- | --- | --- | --- | --- |
{profile_lines}

## Route Decision

- Route: `{route['route']}`
- Status: `{route['status']}`
- Evidence: {route['evidence']}
- Next action: {route['next_action']}

## Artifacts

- Source anchors: `run/d361_source_anchor_table.tsv`
- Baseline screen: `run/d361_baseline_screen.tsv`
- Parameter profiles: `run/d361_parameter_profiles.tsv`
- Line-search trace: `run/d361_guarded_line_search_trace.tsv`
- Round summary: `run/d361_round_summary.tsv`
- Final cloud: `run/d361_final_cloud.tsv`
- Summary: `run/d361_summary.tsv`
- Route matrix: `run/d361_route_matrix.tsv`
- JSON result: `run/d361_appendix_k_late_stage_boundary_closure_result.json`

## Nonclaims

No posterior mode, covariance, sampler readiness, Dynare agreement, Appendix K
table/figure replication, final BGS truth, paper-error proof, or committee
submission readiness is certified by D361.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D361 Appendix K Late-Stage Boundary Closure

D361 verdict: `{verdict}`.

Route: `{route['route']}`. Evidence: {route['evidence']}

Use this as Appendix K pre-sampler and boundary evidence only. A pass nominates
a covariance/mode-certificate preflight; a boundary route is a scientific
blocker to document before posterior or replication claims.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D361 Node: Appendix K Late-Stage Boundary Closure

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
        "phase": "D361",
        "objective": "Appendix K late-stage boundary closure",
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
    required = [PLAN, D360_SCRIPT, D360_CANDIDATE, D360_CLOUD, K_YAML]
    missing = [path for path in required if not path.exists()]
    if missing:
        result.update({"verdict": "D361_APPENDIX_K_LATE_STAGE_BOUNDARY_CLOSURE_BLOCKED", "missing": [rel(path) for path in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2
    try:
        d360 = load_module(D360_SCRIPT, "d361_d360")
        d360.PKG = PKG
        d360.RUN = RUN
        d360.LOCAL = LOCAL
        d360.NODE_DIR = NODE_DIR
        d360.PLAN = PLAN
        d360.D357_CANDIDATE = D360_CANDIDATE
        d360.D357_CLOUD = D360_CLOUD
        d360.RESULT_JSON = RESULT_JSON
        d360.START_VARIANT = "published_named_roots_sigl_0.1_d356"
        d360.PROFILE_PARAMS = D361_PROFILE_PARAMS
        d360.MAX_TOTAL_EVALS = MAX_TOTAL_EVALS
        d360.MAX_ROUNDS = MAX_ROUNDS
        d360.TOP_DIRECTIONS_PER_ROUND = TOP_DIRECTIONS_PER_ROUND

        d356 = d360.load_module(d360.D356_SCRIPT, "d361_d356")
        d349 = d356.load_module(d356.D349_SCRIPT, "d361_d349")
        d349.PKG = PKG
        d349.RUN = RUN
        d349.LOCAL = LOCAL
        d349.NODE_DIR = NODE_DIR
        d349.PLAN = PLAN
        d349.RESULT_JSON = RESULT_JSON
        d349.D309 = d349.load_module(d349.D309_SCRIPT, "d361_d349_d309")
        d349.D341 = d349.load_module(d349.D341_SCRIPT, "d361_d349_d341")
        d349.D341.D309 = d349.D309
        seed_info = next(item for item in d349.D309.SEEDS if item["seed"] == SEED)
        mod, loaded = d349.D309.setup_model(seed_info)
        names, current, _source_payload = load_candidate()
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if names != prior_names:
            raise RuntimeError("parameter names mismatch between D360 candidate and pydsge model")

        anchor_rows = source_anchor_rows(names, current)
        write_tsv(
            SOURCE_ANCHORS_TSV,
            anchor_rows,
            ["parameter", "candidate_value", "calibration_value", "prior_center", "prior_spread", "candidate_minus_calibration", "candidate_minus_prior_center", "calibration_line", "prior_line", "calibration_raw", "prior_raw"],
        )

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
        write_tsv(
            BASELINE_TSV,
            [{
                "start_variant": START_VARIANT,
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                "source_guard_ok": baseline_ok,
                "source_guard_issues": baseline_issues,
                "lprior": start_comp["lprior"],
                "llike": start_comp["llike"],
                "lprob": start_comp["lprob"],
                "all_finite": start_comp["all_finite"],
                "pac": vals.get("pac", math.nan),
                "lamb_cbl": vals.get("lamb_cbl", math.nan),
                "sig_cbl": vals.get("sig_cbl", math.nan),
                "rho_lk": vals.get("rho_lk", math.nan),
                "root_gap_min": d356.root_gap(vals),
                "source_candidate_json": rel(D360_CANDIDATE),
                "error": start_comp["error"],
            }],
            ["start_variant", "loaded_rows", "source_guard_ok", "source_guard_issues", "lprior", "llike", "lprob", "all_finite", "pac", "lamb_cbl", "sig_cbl", "rho_lk", "root_gap_min", "source_candidate_json", "error"],
        )
        if not start_comp["all_finite"]:
            raise RuntimeError(f"baseline candidate is not finite: {start_comp['error']}")

        scale_map = d360.d357_scale_map()
        profile_rows = d360.profile_parameters(d356, d349, mod, names, current, float(start_comp["lprob"]), scale_map, counter, "initial")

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
            improving = [row for row in cloud_rows if row["all_finite"] and safe_float(row["gain_vs_center"]) > d360.CLOUD_IMPROVEMENT_TOL]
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
            if d360.source_cloud_pass(cloud_summary):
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
                current, current_comp, rows, took = d360.line_search_move(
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

        final_profile_rows = d360.profile_parameters(d356, d349, mod, names, current, float(current_comp["lprob"]), scale_map, counter, "final")
        profile_rows.extend(final_profile_rows)
        final_counter = {"total": 0, "cloud": 0, "trial": 0, "rejected": 0}
        final_cloud_summary, final_cloud_rows = d356.deterministic_cloud(d349, mod, current, names, scale_map, float(current_comp["lprob"]), final_counter)
        counter["total"] += final_counter["total"]
        counter["cloud"] += final_counter.get("cloud", 0)
        for row in final_cloud_rows:
            row.update({"stage": "final", "start_variant": START_VARIANT})
        final_ok, final_issues = d356.source_guard(names, current)
        final_status = "late_stage_boundary_closure_pass" if d360.source_cloud_pass(final_cloud_summary) and final_ok else "late_stage_boundary_closure_partial"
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
            "pac": final_vals.get("pac", math.nan),
            "lamb_cbl": final_vals.get("lamb_cbl", math.nan),
            "sig_cbl": final_vals.get("sig_cbl", math.nan),
            "rho_lk": final_vals.get("rho_lk", math.nan),
            "alpha": final_vals.get("alpha", math.nan),
            "rho_u": final_vals.get("rho_u", math.nan),
            "rho_z": final_vals.get("rho_z", math.nan),
            "rho_g": final_vals.get("rho_g", math.nan),
            "mean_term_spread": final_vals.get("mean_term_spread", math.nan),
            "LEV": final_vals.get("LEV", math.nan),
            "root_gap_min": d356.root_gap(final_vals),
        }
        json_path, npz_path = save_candidate(names, current, summary)
        summary["candidate_json"] = rel(json_path)
        summary["candidate_npz"] = rel(npz_path)
        summary["candidate_json_sha256"] = sha256(json_path)
        summary["candidate_npz_sha256"] = sha256(npz_path)
        route = route_decision(d360, summary, profile_rows)
        if route["status"] == "pass":
            verdict = "D361_APPENDIX_K_LATE_STAGE_BOUNDARY_CLOSURE_PASS"
        elif "boundary" in route["route"]:
            verdict = "D361_APPENDIX_K_BOUNDARY_BLOCKER_CLASSIFIED"
        else:
            verdict = "D361_APPENDIX_K_LATE_STAGE_BOUNDARY_CLOSURE_PARTIAL"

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
                "pac",
                "lamb_cbl",
                "sig_cbl",
                "rho_lk",
                "alpha",
                "rho_u",
                "rho_z",
                "rho_g",
                "mean_term_spread",
                "LEV",
                "root_gap_min",
                "candidate_json",
                "candidate_npz",
                "candidate_json_sha256",
                "candidate_npz_sha256",
            ],
        )
        write_tsv(ROUTE_TSV, [{**route, "phase": "D361", "seed": SEED}], ["phase", "seed", "route", "status", "evidence", "next_action", "nonclaim"])
        write_markdown(d360, verdict, summary, route, profile_rows)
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
                    "final_pac_minus": profile_best(d360, profile_rows, "final", "pac", "minus"),
                    "final_lamb_cbl_minus": profile_best(d360, profile_rows, "final", "lamb_cbl", "minus"),
                },
            }
        )
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D361_APPENDIX_K_LATE_STAGE_BOUNDARY_CLOSURE_BLOCKED",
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
        ("source_anchors", SOURCE_ANCHORS_TSV),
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
