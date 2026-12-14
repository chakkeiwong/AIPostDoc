#!/usr/bin/env python3
"""D433 Appendix I QE-anchor directed refinement.

Bounded deterministic coordinate refinement for Appendix I after D432. This is
not posterior sampling, covariance construction, or Appendix output
replication.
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
OUT = PKG / "local_outputs"
NODE_DIR = PKG / "node_cards"

PLAN = ROOT / "docs/plans/bgs_d433_appendix_i_qe_anchor_directed_refinement_plan_2026_07_05.md"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D353_CANDIDATE = BASE / "bgs_d353_appendix_ik_source_anchor_projection_preflight_2026_07_02/local_outputs/appendix_i_endogenous_qe_source_seed_published_named_roots_sigl_0p1_d353_source_anchor_candidate.json"
D432_VARIANTS = BASE / "bgs_d432_appendix_i_source_table_anchor_closure_2026_07_05/run/d432_appendix_i_variant_evaluation.tsv"

RESULT_JSON = RUN / "d433_appendix_i_qe_anchor_result.json"
INIT_TSV = RUN / "d433_appendix_i_initialization.tsv"
TRACE_TSV = RUN / "d433_appendix_i_refinement_trace.tsv"
ROUND_TSV = RUN / "d433_appendix_i_round_summary.tsv"
CLOUD_TSV = RUN / "d433_appendix_i_final_cloud.tsv"
ROUTE_TSV = RUN / "d433_appendix_i_route_matrix.tsv"
MANIFEST_TSV = RUN / "d433_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d433_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d433.md"
NODE_CARD = NODE_DIR / "d433_node_appendix_i_qe_anchor.md"
CANDIDATE_JSON = OUT / "appendix_i_qe_anchor_d433_candidate.json"
CANDIDATE_NPZ = OUT / "appendix_i_qe_anchor_d433_candidate.npz"

APPENDIX_I_SEED = "appendix_i_endogenous_qe_source_seed"
SHOCK_SCALE_MEAN = {"sig_cbl": 0.723, "sig_qe_b": 0.396, "sig_qe_k": 0.128}
ACTIVE_COORDINATES = [
    "sig_qe_k",
    "rootk1",
    "rootk2",
    "sig_qe_b",
    "rootb1",
    "rootb2",
    "sig_cbl",
    "rho_u",
    "rho_z",
    "rho_i",
    "rho_cbl",
    "sig_w",
    "trend",
    "sig_p",
]
ROUND_COUNT = 12
INITIAL_STEP_SCALE = 0.35
STEP_DECAY = 0.72
MIN_STEP_SCALE = 0.08
FRONTIER_GAIN = 0.5
FINITE_RATE_PASS = 0.95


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


def seed_for(d309: Any) -> dict[str, Any]:
    for seed in d309.SEEDS:
        if seed["seed"] == APPENDIX_I_SEED:
            return seed
    raise KeyError(APPENDIX_I_SEED)


def load_candidate(path: Path) -> tuple[list[str], np.ndarray, dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    return (
        [str(name) for name in payload["parameter_names"]],
        np.asarray(payload["candidate_vector"], dtype=float),
        dict(payload.get("screen", payload.get("summary", {}))),
    )


def evaluate(d309: Any, mod: Any, vector: np.ndarray) -> dict[str, Any]:
    return d309.evaluate_components(mod, vector)


def set_named(names: list[str], vector: np.ndarray, values: dict[str, float]) -> np.ndarray:
    idx = {name: pos for pos, name in enumerate(names)}
    out = vector.copy()
    for name, value in values.items():
        if name in idx:
            out[idx[name]] = float(value)
    return out


def guard_vector(names: list[str], vector: np.ndarray, bounds: list[tuple[float, float]]) -> tuple[bool, str]:
    issues: list[str] = []
    for idx, name in enumerate(names):
        value = float(vector[idx])
        lower, upper = bounds[idx]
        if math.isfinite(lower) and value <= lower:
            issues.append(f"{name}_lower:{value:g}<={lower:g}")
        if math.isfinite(upper) and value >= upper:
            issues.append(f"{name}_upper:{value:g}>={upper:g}")
    name_to_idx = {name: pos for pos, name in enumerate(names)}
    for left, right in [("rootb1", "rootb2"), ("rootk1", "rootk2")]:
        if left in name_to_idx and right in name_to_idx:
            gap = abs(float(vector[name_to_idx[left]]) - float(vector[name_to_idx[right]]))
            if gap < 0.01:
                issues.append(f"{left}_{right}_gap:{gap:g}<0.01")
    return not issues, ";".join(issues)


def one_cloud(d309: Any, mod: Any, names: list[str], vector: np.ndarray, base_lprob: float, bounds: list[tuple[float, float]], step_scale: float, coordinates: list[str] | None = None) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    name_to_idx = {name: pos for pos, name in enumerate(names)}
    coord_names = coordinates or names
    finite_count = 0
    improve_count = 0
    best_gain = -math.inf
    worst_gain = math.inf
    top: list[tuple[str, str, float]] = []
    for name in coord_names:
        if name not in name_to_idx:
            continue
        idx = name_to_idx[name]
        lower, upper = bounds[idx]
        step = d309.local_step(float(vector[idx]), lower, upper) * step_scale
        for direction, sign in [("minus", -1), ("plus", 1)]:
            trial, trial_value, move_status = d309.clipped_perturb(vector, idx, sign, step, lower, upper)
            ok, issue = guard_vector(names, trial, bounds)
            comp = evaluate(d309, mod, trial) if ok else {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": f"guard_rejected:{issue}"}
            gain = float(comp["lprob"] - base_lprob) if comp["all_finite"] else math.nan
            if comp["all_finite"]:
                finite_count += 1
                best_gain = max(best_gain, gain)
                worst_gain = min(worst_gain, gain)
                if gain > 0:
                    improve_count += 1
                    top.append((name, direction, gain))
            rows.append(
                {
                    "parameter": name,
                    "parameter_index": idx,
                    "direction": direction,
                    "base_value": float(vector[idx]),
                    "trial_value": trial_value,
                    "step": step,
                    "step_scale": step_scale,
                    "move_status": move_status,
                    "guard_ok": ok,
                    "guard_issue": issue,
                    "lprior": comp["lprior"],
                    "llike": comp["llike"],
                    "lprob": comp["lprob"],
                    "gain_vs_base": gain,
                    "all_finite": comp["all_finite"],
                    "error": comp["error"],
                }
            )
    total = len(rows)
    top.sort(key=lambda item: item[2], reverse=True)
    summary = {
        "cloud_total": total,
        "cloud_finite": finite_count,
        "cloud_finite_rate": finite_count / total if total else 0.0,
        "cloud_improve_count": improve_count,
        "cloud_improve_rate": improve_count / total if total else 0.0,
        "cloud_best_gain": best_gain if math.isfinite(best_gain) else math.nan,
        "cloud_worst_gain": worst_gain if math.isfinite(worst_gain) else math.nan,
        "cloud_top_improving": ";".join(f"{name}:{direction}:{gain:.8g}" for name, direction, gain in top[:12]),
    }
    return rows, summary


def refine(d309: Any, mod: Any, names: list[str], start: np.ndarray, bounds: list[tuple[float, float]]) -> tuple[np.ndarray, dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]:
    vector = start.copy()
    base = evaluate(d309, mod, vector)
    if not base["all_finite"]:
        raise RuntimeError(f"nonfinite D433 start: {base}")
    current = float(base["lprob"])
    trace_rows: list[dict[str, Any]] = []
    round_rows: list[dict[str, Any]] = []
    accepted = 0
    evaluations = 0
    for round_idx in range(1, ROUND_COUNT + 1):
        step_scale = max(MIN_STEP_SCALE, INITIAL_STEP_SCALE * (STEP_DECAY ** (round_idx - 1)))
        rows, summary = one_cloud(d309, mod, names, vector, current, bounds, step_scale, ACTIVE_COORDINATES)
        best_row = None
        for row in rows:
            evaluations += 1
            row["round"] = round_idx
            trace_rows.append(row)
            if row["all_finite"] and float(row["gain_vs_base"]) > 0:
                if best_row is None or float(row["gain_vs_base"]) > float(best_row["gain_vs_base"]):
                    best_row = row
        if best_row is None:
            stop = "no_positive_move"
            round_rows.append({"round": round_idx, "step_scale": step_scale, "lprob": current, "accepted_parameter": "", "accepted_direction": "", "accepted_gain": 0.0, "stop": stop, **summary})
            break
        idx = int(best_row["parameter_index"])
        vector[idx] = float(best_row["trial_value"])
        current += float(best_row["gain_vs_base"])
        accepted += 1
        round_rows.append(
            {
                "round": round_idx,
                "step_scale": step_scale,
                "lprob": current,
                "accepted_parameter": best_row["parameter"],
                "accepted_direction": best_row["direction"],
                "accepted_gain": best_row["gain_vs_base"],
                "accepted_value": best_row["trial_value"],
                "stop": "continue",
                **summary,
            }
        )
        if float(summary["cloud_best_gain"]) <= FRONTIER_GAIN:
            round_rows[-1]["stop"] = "frontier_gain_threshold"
            break
    final = evaluate(d309, mod, vector)
    final.update({"accepted_moves": accepted, "evaluations": evaluations})
    return vector, final, trace_rows, round_rows


def full_cloud_rows(d309: Any, mod: Any, names: list[str], vector: np.ndarray, bounds: list[tuple[float, float]]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    base = evaluate(d309, mod, vector)
    if not base["all_finite"]:
        raise RuntimeError(f"nonfinite final vector: {base}")
    rows, summary = one_cloud(d309, mod, names, vector, float(base["lprob"]), bounds, MIN_STEP_SCALE, None)
    for row in rows:
        row["variant"] = "d433_final"
    summary["base_lprob"] = base["lprob"]
    return rows, summary


def classify(final: dict[str, Any], cloud: dict[str, Any], gain_vs_start: float) -> tuple[str, str, str]:
    best_gain = float(cloud.get("cloud_best_gain", math.inf))
    finite_rate = float(cloud.get("cloud_finite_rate", 0.0))
    top = str(cloud.get("cloud_top_improving", ""))
    if final.get("all_finite") and finite_rate >= FINITE_RATE_PASS and best_gain <= FRONTIER_GAIN:
        return (
            "appendix_i_qe_anchor_covariance_frontier_nominated",
            f"D433 finite candidate gained {gain_vs_start:.3f} log units and final cloud best gain is {best_gain:.3f}.",
            "A bounded covariance/posterior-output preflight may be justified next, with Appendix I nonclaims preserved.",
        )
    if final.get("all_finite"):
        return (
            "appendix_i_qe_anchor_improved_but_posterior_output_blocked",
            f"D433 finite candidate gained {gain_vs_start:.3f} log units, but final cloud best gain is {best_gain:.3f}; top remaining directions are {top}.",
            "Appendix I remains constructible but posterior/output blocked; the remaining named directions must be resolved or certified.",
        )
    return (
        "appendix_i_qe_anchor_source_surface_blocker",
        "D433 did not produce a finite improved QE-anchor candidate.",
        "Appendix I remains blocked before posterior/output reconstruction.",
    )


def save_candidate(names: list[str], vector: np.ndarray, summary: dict[str, Any]) -> None:
    payload = {
        "seed": APPENDIX_I_SEED,
        "parameter_names": names,
        "candidate_vector": vector.tolist(),
        "summary": summary,
        "nonclaims": ["not_posterior_mode", "not_covariance", "not_mcmc", "not_appendix_i_replication"],
    }
    CANDIDATE_JSON.write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    np.savez(CANDIDATE_NPZ, vector=vector, parameter_names=np.asarray(names, dtype=object))


def write_markdown(verdict: str, reason: str, effect: str, start_lprob: float, final_lprob: float, cloud: dict[str, Any]) -> None:
    PHASE_RESULT.write_text(
        f"""# D433 Phase Result: Appendix I QE-Anchor Directed Refinement

Date: 2026-07-05 HKT

Verdict: `{verdict}`

D433 starts from the D353 Appendix I source-root candidate with official
Appendix I shock-scale means for `sig_cbl`, `sig_qe_b`, and `sig_qe_k`, then
runs bounded deterministic coordinate refinement only on the D432-nominated QE
and shock-scale/root directions. It does not run covariance construction,
posterior sampling, MCMC, counterfactuals, or Appendix I table/figure output.

## Result

{reason}

Committee effect: {effect}

Start lprob: `{start_lprob}`. Final lprob: `{final_lprob}`. Final cloud finite
rate: `{cloud.get('cloud_finite_rate')}`. Final best remaining gain:
`{cloud.get('cloud_best_gain')}`.

Top remaining directions:

```text
{cloud.get('cloud_top_improving')}
```

## Candidate

- JSON: `{rel(CANDIDATE_JSON)}`
- NPZ: `{rel(CANDIDATE_NPZ)}`

## Nonclaims

No Appendix I posterior mode, covariance matrix, MCMC convergence, Tables
I.2--I.3 replication, Figures I.9--I.10 replication, paper-error claim, final
BGS truth claim, or overall committee-submission completion is certified.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D433 Appendix I

Verdict: `{verdict}`.

{reason} This is still bounded deterministic pre-posterior evidence, not
Appendix I same-object replication.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D433 Node: Appendix I QE-Anchor Directed Refinement

Status: `{verdict}`

Boundary: bounded deterministic refinement only. No posterior, covariance,
MCMC, Tables I.2--I.3, or Figures I.9--I.10.
""",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in [RUN, OUT, NODE_DIR, RUN / "mplconfig", RUN / "numba_cache"]:
        path.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    result: dict[str, Any] = {
        "phase": "D433",
        "objective": "Appendix I QE-anchor directed refinement",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "active_coordinates": ACTIVE_COORDINATES,
        "nonclaims": ["no_mcmc", "no_covariance_matrix", "no_posterior_mode", "no_appendix_i_table_figure_replication"],
    }
    trace_rows: list[dict[str, Any]] = []
    round_rows: list[dict[str, Any]] = []
    final_cloud_rows: list[dict[str, Any]] = []
    route_rows: list[dict[str, Any]] = []
    init_rows: list[dict[str, Any]] = []
    try:
        required = [PLAN, D309_SCRIPT, D353_CANDIDATE, D432_VARIANTS]
        missing = [path for path in required if not path.exists()]
        if missing:
            raise RuntimeError(f"missing required inputs: {[rel(path) for path in missing]}")
        d309 = load_module(D309_SCRIPT, "d433_d309")
        seed = seed_for(d309)
        mod, loaded = d309.setup_model(seed)
        names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        candidate_names, d353_vector, d353_screen = load_candidate(D353_CANDIDATE)
        if names != candidate_names:
            raise RuntimeError(f"parameter name mismatch: d309={len(names)} candidate={len(candidate_names)}")
        bounds = d309.bounds_for(mod, len(names))
        d353_eval = evaluate(d309, mod, d353_vector)
        start_vector = set_named(names, d353_vector, SHOCK_SCALE_MEAN)
        guard_ok, guard_issue = guard_vector(names, start_vector, bounds)
        if not guard_ok:
            raise RuntimeError(f"D433 start guard rejected: {guard_issue}")
        start_eval = evaluate(d309, mod, start_vector)
        if not start_eval["all_finite"]:
            raise RuntimeError(f"D433 start nonfinite: {start_eval}")
        init_rows.append(
            {
                "initialization": "d353_source_roots_plus_official_shock_scale_means",
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                "d353_lprob": d353_eval.get("lprob"),
                "start_lprob": start_eval.get("lprob"),
                "start_gain_vs_d353": float(start_eval["lprob"] - d353_eval["lprob"]) if d353_eval.get("all_finite") else math.nan,
                "shock_scale_mean": json.dumps(SHOCK_SCALE_MEAN, sort_keys=True),
                "guard_ok": guard_ok,
                "guard_issue": guard_issue,
            }
        )
        final_vector, final_eval, trace_rows, round_rows = refine(d309, mod, names, start_vector, bounds)
        final_cloud_rows, final_cloud = full_cloud_rows(d309, mod, names, final_vector, bounds)
        gain_vs_start = float(final_eval["lprob"] - start_eval["lprob"]) if final_eval["all_finite"] else math.nan
        verdict, reason, effect = classify(final_eval, final_cloud, gain_vs_start)
        candidate_summary = {
            "verdict": verdict,
            "reason": reason,
            "start_lprob": start_eval["lprob"],
            "final_lprob": final_eval["lprob"],
            "gain_vs_start": gain_vs_start,
            "gain_vs_d353": float(final_eval["lprob"] - d353_eval["lprob"]) if d353_eval.get("all_finite") and final_eval["all_finite"] else math.nan,
            "final_cloud": final_cloud,
            "final_eval": final_eval,
        }
        save_candidate(names, final_vector, candidate_summary)
        route_rows = [
            {
                "appendix": "I",
                "verdict": verdict,
                "reason": reason,
                "committee_effect": effect,
                "nonclaim": "not posterior mode, covariance, MCMC, Tables I.2-I.3, or Figures I.9-I.10",
                "next_action": "use D433 classification to choose covariance preflight, another named-direction repair, or blocker integration",
            }
        ]
        write_markdown(verdict, reason, effect, float(start_eval["lprob"]), float(final_eval["lprob"]), final_cloud)
        result.update(
            {
                "verdict": verdict,
                "reason": reason,
                "committee_effect": effect,
                "d353_candidate": rel(D353_CANDIDATE),
                "d353_candidate_sha256": sha256(D353_CANDIDATE),
                "d353_screen": d353_screen,
                "d353_eval": d353_eval,
                "start_eval": start_eval,
                "final_eval": final_eval,
                "gain_vs_start": gain_vs_start,
                "final_cloud": final_cloud,
                "elapsed_seconds": time.time() - started,
                "artifacts": {
                    "candidate_json": rel(CANDIDATE_JSON),
                    "candidate_npz": rel(CANDIDATE_NPZ),
                    "trace": rel(TRACE_TSV),
                    "final_cloud": rel(CLOUD_TSV),
                    "route": rel(ROUTE_TSV),
                },
            }
        )
    except Exception as exc:  # noqa: BLE001
        verdict = "appendix_i_qe_anchor_runtime_blocked"
        reason = f"{type(exc).__name__}: {exc}"
        effect = "Runtime/setup blocker; no Appendix I promotion."
        result.update({"verdict": verdict, "reason": reason, "committee_effect": effect, "traceback_tail": traceback.format_exc().splitlines()[-80:], "elapsed_seconds": time.time() - started})
        write_markdown(verdict, reason, effect, math.nan, math.nan, {})
        route_rows = [{"appendix": "I", "verdict": verdict, "reason": reason, "committee_effect": effect, "nonclaim": "not posterior/covariance/output", "next_action": "inspect runtime blocker"}]

    write_tsv(INIT_TSV, init_rows, ["initialization", "loaded_rows", "d353_lprob", "start_lprob", "start_gain_vs_d353", "shock_scale_mean", "guard_ok", "guard_issue"])
    write_tsv(
        TRACE_TSV,
        trace_rows,
        ["round", "parameter", "parameter_index", "direction", "base_value", "trial_value", "step", "step_scale", "move_status", "guard_ok", "guard_issue", "lprior", "llike", "lprob", "gain_vs_base", "all_finite", "error"],
    )
    write_tsv(
        ROUND_TSV,
        round_rows,
        ["round", "step_scale", "lprob", "accepted_parameter", "accepted_direction", "accepted_gain", "accepted_value", "stop", "cloud_total", "cloud_finite", "cloud_finite_rate", "cloud_improve_count", "cloud_improve_rate", "cloud_best_gain", "cloud_worst_gain", "cloud_top_improving"],
    )
    write_tsv(
        CLOUD_TSV,
        final_cloud_rows,
        ["variant", "parameter", "parameter_index", "direction", "base_value", "trial_value", "step", "step_scale", "move_status", "guard_ok", "guard_issue", "lprior", "llike", "lprob", "gain_vs_base", "all_finite", "error"],
    )
    write_tsv(ROUTE_TSV, route_rows, ["appendix", "verdict", "reason", "committee_effect", "nonclaim", "next_action"])
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    manifest_rows = []
    for path in [RESULT_JSON, INIT_TSV, TRACE_TSV, ROUND_TSV, CLOUD_TSV, ROUTE_TSV, PHASE_RESULT, SENIOR_READOUT, NODE_CARD, CANDIDATE_JSON, CANDIDATE_NPZ]:
        manifest_rows.append({"artifact": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else ""})
    write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "exists", "sha256"])
    print(json.dumps({"verdict": result["verdict"], "route": rel(ROUTE_TSV), "candidate": rel(CANDIDATE_JSON)}, indent=2))
    return 0 if result["verdict"] != "appendix_i_qe_anchor_runtime_blocked" else 1


if __name__ == "__main__":
    raise SystemExit(main())
