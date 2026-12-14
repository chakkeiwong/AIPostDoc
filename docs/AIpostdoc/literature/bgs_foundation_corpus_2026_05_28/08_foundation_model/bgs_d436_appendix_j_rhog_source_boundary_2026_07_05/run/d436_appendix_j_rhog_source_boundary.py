#!/usr/bin/env python3
"""D436 Appendix J rho_g source-boundary diagnostic.

This diagnostic profiles the single positive-curvature D431 direction in the
two strict Appendix J endpoint candidates. It is not MCMC, not covariance
construction, and not Appendix J table or figure replication.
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

PLAN = ROOT / "docs/plans/bgs_d436_appendix_j_rhog_source_boundary_plan_2026_07_05.md"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D431_CURVATURE = BASE / "bgs_d431_appendix_j_mode_readiness_closure_2026_07_05/run/d431_appendix_j_diagonal_curvature.tsv"
J_CANDIDATES = {
    "appendix_j_strict_1983q1_2008q2": BASE
    / "bgs_d351_appendix_j_late_stage_cloud_closure_2026_07_02/local_outputs/appendix_j_strict_1983q1_2008q2_d347_constrained_d349_constrained_source_candidate.json",
    "appendix_j_strict_1983q1_2008q3": BASE
    / "bgs_d351_appendix_j_late_stage_cloud_closure_2026_07_02/local_outputs/appendix_j_strict_1983q1_2008q3_d347_constrained_d349_constrained_source_candidate.json",
}

RESULT_JSON = RUN / "d436_appendix_j_rhog_source_boundary_result.json"
PROFILE_TSV = RUN / "d436_rhog_profile.tsv"
CLOUD_TSV = RUN / "d436_rhog_cloud.tsv"
ROUTE_TSV = RUN / "d436_route_matrix.tsv"
MANIFEST_TSV = RUN / "d436_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d436_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d436.md"
NODE_CARD = NODE_DIR / "d436_node_appendix_j_rhog_source_boundary.md"

RHOG = "rho_g"
SOURCE_CALIBRATION = 0.8
PRIOR_MEAN = 0.5
FRONTIER_GAIN = 0.5
STEP_SCALE = 0.08
PROFILE_VALUES = [
    ("prior_mean_0p500", 0.500, "inside_prior_support"),
    ("source_calibration_0p800", 0.800, "source_calibration"),
    ("probe_0p850", 0.850, "inside_prior_support"),
    ("probe_0p900", 0.900, "inside_prior_support"),
    ("probe_0p950", 0.950, "inside_prior_support"),
    ("near_upper_0p990", 0.990, "inside_prior_support_near_upper"),
    ("near_upper_0p998", 0.998, "inside_prior_support_near_upper"),
]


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


def load_candidate(path: Path) -> tuple[list[str], np.ndarray, dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    return (
        [str(name) for name in payload["parameter_names"]],
        np.asarray(payload["candidate_vector"], dtype=float),
        dict(payload.get("summary", {})),
    )


def seed_for(d309: Any, seed_name: str) -> dict[str, Any]:
    for seed in d309.SEEDS:
        if seed["seed"] == seed_name:
            return seed
    raise KeyError(seed_name)


def evaluate(d309: Any, mod: Any, vector: np.ndarray) -> dict[str, Any]:
    return d309.evaluate_components(mod, vector)


def cloud(d309: Any, mod: Any, names: list[str], vector: np.ndarray, base_lprob: float, bounds: list[tuple[float, float]], endpoint: str) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    finite = 0
    improve = 0
    best = -math.inf
    worst = math.inf
    top: list[tuple[str, str, float]] = []
    for idx, name in enumerate(names):
        lower, upper = bounds[idx]
        step = d309.local_step(float(vector[idx]), lower, upper) * STEP_SCALE
        for direction, sign in [("minus", -1), ("plus", 1)]:
            trial, trial_value, move_status = d309.clipped_perturb(vector, idx, sign, step, lower, upper)
            comp = evaluate(d309, mod, trial)
            gain = float(comp["lprob"] - base_lprob) if comp["all_finite"] else math.nan
            if comp["all_finite"]:
                finite += 1
                best = max(best, gain)
                worst = min(worst, gain)
                if gain > 0:
                    improve += 1
                    top.append((name, direction, gain))
            rows.append(
                {
                    "endpoint": endpoint,
                    "parameter_index": idx,
                    "parameter": name,
                    "direction": direction,
                    "base_value": float(vector[idx]),
                    "trial_value": trial_value,
                    "step": step,
                    "move_status": move_status,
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
    return rows, {
        "cloud_total": total,
        "cloud_finite": finite,
        "cloud_finite_rate": finite / total if total else 0.0,
        "cloud_improve_count": improve,
        "cloud_improve_rate": improve / total if total else 0.0,
        "cloud_best_gain": best if math.isfinite(best) else math.nan,
        "cloud_worst_gain": worst if math.isfinite(worst) else math.nan,
        "cloud_top_improving": ";".join(f"{name}:{direction}:{gain:.8g}" for name, direction, gain in top[:12]),
    }


def classify(endpoint: str, base_row: dict[str, Any], best_row: dict[str, Any] | None, cloud_summary: dict[str, Any]) -> tuple[str, str, str]:
    if best_row is None:
        return (
            "appendix_j_rhog_runtime_blocked",
            f"{endpoint}: no finite rho_g profile value was available.",
            "Appendix J cannot be promoted.",
        )
    best_value = float(best_row["rho_g"])
    base_value = float(base_row["rho_g"])
    gain_vs_base = float(best_row["gain_vs_base"])
    best_cloud_gain = float(cloud_summary.get("cloud_best_gain", math.inf))
    near_upper = best_value >= 0.95
    moves_up = best_value > base_value and gain_vs_base > 0
    if near_upper and moves_up:
        return (
            "appendix_j_rhog_prior_boundary_tension",
            f"{endpoint}: rho_g profile improves from center {base_value:.6g} to near-upper value {best_value:.6g}, gaining {gain_vs_base:.6g} log units.",
            "Preserve Appendix J as boundary/tension blocked rather than covariance-ready.",
        )
    if best_cloud_gain <= FRONTIER_GAIN:
        return (
            "appendix_j_rhog_covariance_frontier_nominated",
            f"{endpoint}: best finite rho_g profile value {best_value:.6g} leaves final cloud best gain {best_cloud_gain:.6g}.",
            "A bounded covariance preflight may be justified, but still no Appendix J posterior/output claim.",
        )
    return (
        "appendix_j_rhog_improved_but_preposterior_blocked",
        f"{endpoint}: best finite rho_g profile value {best_value:.6g} gains {gain_vs_base:.6g}, but final cloud best gain remains {best_cloud_gain:.6g}.",
        "Appendix J remains constructible but pre-posterior.",
    )


def write_markdown(route_rows: list[dict[str, Any]], profile_rows: list[dict[str, Any]], cloud_summaries: dict[str, dict[str, Any]]) -> None:
    endpoint_lines = "\n".join(
        f"- `{row['endpoint']}`: `{row['verdict']}`. {row['reason']}"
        for row in route_rows
    )
    profile_lines = "\n".join(
        f"- `{row['endpoint']}` `{row['tag']}` rho_g `{row['rho_g']}` ({row['source_region']}): lprob `{row['lprob']}`, gain `{row['gain_vs_base']}`."
        for row in sorted([row for row in profile_rows if row.get("all_finite")], key=lambda item: (item["endpoint"], -float(item["lprob"])))[:16]
    )
    cloud_lines = "\n".join(
        f"- `{endpoint}` final cloud best gain `{summary.get('cloud_best_gain')}`; top `{summary.get('cloud_top_improving')}`."
        for endpoint, summary in cloud_summaries.items()
    )
    PHASE_RESULT.write_text(
        f"""# D436 Phase Result: Appendix J Rho-G Source Boundary

Date: 2026-07-05 HKT

D436 profiles the single D431 positive-curvature direction, `rho_g`, for both
strict Appendix J endpoint hypotheses. The source equation is the
government-spending law `g = rho_g*g(-1) + e_g + rho_gz*e_z`. The source YAML
calibrates `rho_g` at `0.8` and estimates it with a beta prior centered at
`0.5`.

## Endpoint Verdicts

{endpoint_lines}

## Profile Highlights

{profile_lines}

## Final Clouds

{cloud_lines}

## Nonclaims

No Appendix J posterior mode, covariance matrix, MCMC convergence, Tables
J.4--J.5 replication, Figures J.11--J.12 replication, paper-error claim, final
BGS truth claim, or overall committee-submission completion is certified.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "# Senior-PI Readout: D436 Appendix J\n\n"
        + "\n".join(f"- {row['endpoint']}: {row['verdict']} -- {row['reason']}" for row in route_rows)
        + "\n\nD436 is a bounded source-boundary diagnostic, not Appendix J same-object replication.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D436 Node: Appendix J Rho-G Source Boundary\n\n"
        "Boundary: one-parameter rho_g profile at both strict Appendix J endpoints.\n"
        "Nonclaim: no posterior/covariance/MCMC/table/figure replication.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in [RUN, OUT, NODE_DIR, RUN / "mplconfig", RUN / "numba_cache"]:
        path.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    result: dict[str, Any] = {
        "phase": "D436",
        "objective": "Appendix J rho_g source-boundary diagnostic",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "source_law": "g = rho_g*g(-1) + e_g + rho_gz*e_z",
        "source_calibration": SOURCE_CALIBRATION,
        "prior_mean": PRIOR_MEAN,
    }
    profile_rows: list[dict[str, Any]] = []
    cloud_rows: list[dict[str, Any]] = []
    cloud_summaries: dict[str, dict[str, Any]] = {}
    route_rows: list[dict[str, Any]] = []
    try:
        missing = [path for path in [PLAN, D309_SCRIPT, D431_CURVATURE, *J_CANDIDATES.values()] if not path.exists()]
        if missing:
            raise RuntimeError(f"missing required inputs: {[rel(path) for path in missing]}")
        d309 = load_module(D309_SCRIPT, "d436_d309")
        for endpoint, candidate_path in J_CANDIDATES.items():
            seed = seed_for(d309, endpoint)
            mod, loaded = d309.setup_model(seed)
            names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
            candidate_names, vector, candidate_summary = load_candidate(candidate_path)
            if names != candidate_names:
                raise RuntimeError(f"{endpoint}: parameter name mismatch")
            idx = names.index(RHOG)
            bounds = d309.bounds_for(mod, len(names))
            lower, upper = bounds[idx]
            base_eval = evaluate(d309, mod, vector)
            if not base_eval["all_finite"]:
                raise RuntimeError(f"{endpoint}: base replay nonfinite: {base_eval}")
            base_row = {
                "endpoint": endpoint,
                "tag": "d431_center",
                "rho_g": float(vector[idx]),
                "source_region": "d431_center",
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                "lprior": base_eval["lprior"],
                "llike": base_eval["llike"],
                "lprob": base_eval["lprob"],
                "all_finite": base_eval["all_finite"],
                "gain_vs_base": 0.0,
                "lower_bound": lower,
                "upper_bound": upper,
                "error": base_eval["error"],
            }
            profile_rows.append(base_row)
            for tag, value, region in PROFILE_VALUES:
                trial = vector.copy()
                in_support = (not math.isfinite(lower) or value > lower) and (not math.isfinite(upper) or value < upper)
                if in_support:
                    trial[idx] = value
                    comp = evaluate(d309, mod, trial)
                else:
                    comp = {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": "prior_bound_rejected"}
                profile_rows.append(
                    {
                        "endpoint": endpoint,
                        "tag": tag,
                        "rho_g": value,
                        "source_region": region,
                        "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                        "lprior": comp["lprior"],
                        "llike": comp["llike"],
                        "lprob": comp["lprob"],
                        "all_finite": comp["all_finite"],
                        "gain_vs_base": float(comp["lprob"] - base_eval["lprob"]) if comp["all_finite"] else math.nan,
                        "lower_bound": lower,
                        "upper_bound": upper,
                        "error": comp["error"],
                    }
                )
            finite = [row for row in profile_rows if row["endpoint"] == endpoint and row.get("all_finite")]
            best = max(finite, key=lambda row: float(row["lprob"])) if finite else None
            final_vector = vector.copy()
            if best is not None:
                final_vector[idx] = float(best["rho_g"])
                final_eval = evaluate(d309, mod, final_vector)
                endpoint_cloud_rows, cloud_summary = cloud(d309, mod, names, final_vector, float(final_eval["lprob"]), bounds, endpoint)
                cloud_rows.extend(endpoint_cloud_rows)
                cloud_summaries[endpoint] = cloud_summary
                payload = {
                    "endpoint": endpoint,
                    "parameter_names": names,
                    "candidate_vector": final_vector.tolist(),
                    "summary": {
                        "best_profile": best,
                        "cloud_summary": cloud_summary,
                        "base_lprob": base_eval["lprob"],
                        "candidate_summary": candidate_summary,
                    },
                    "nonclaims": ["not_posterior_mode", "not_covariance", "not_mcmc", "not_appendix_j_replication"],
                }
                out_json = OUT / f"{endpoint}_rhog_d436_candidate.json"
                out_npz = OUT / f"{endpoint}_rhog_d436_candidate.npz"
                out_json.write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
                np.savez(out_npz, vector=final_vector, parameter_names=np.asarray(names, dtype=object))
            verdict, reason, effect = classify(endpoint, base_row, best, cloud_summaries.get(endpoint, {}))
            route_rows.append(
                {
                    "appendix": "J",
                    "endpoint": endpoint,
                    "verdict": verdict,
                    "reason": reason,
                    "committee_effect": effect,
                    "nonclaim": "not posterior mode, covariance, MCMC, Tables J.4-J.5, or Figures J.11-J.12",
                    "next_action": "integrate boundary certificate or plan covariance preflight only if source/output contract is accepted",
                }
            )
        write_markdown(route_rows, profile_rows, cloud_summaries)
        result.update(
            {
                "verdict": "D436_APPENDIX_J_RHOG_SOURCE_BOUNDARY_COMPLETE",
                "routes": route_rows,
                "cloud_summaries": cloud_summaries,
                "elapsed_seconds": time.time() - started,
                "artifacts": {
                    "profile": rel(PROFILE_TSV),
                    "cloud": rel(CLOUD_TSV),
                    "route": rel(ROUTE_TSV),
                    "phase_result": rel(PHASE_RESULT),
                },
            }
        )
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D436_APPENDIX_J_RHOG_RUNTIME_BLOCKED",
                "reason": f"{type(exc).__name__}: {exc}",
                "traceback_tail": traceback.format_exc().splitlines()[-80:],
                "elapsed_seconds": time.time() - started,
            }
        )
        route_rows = [
            {
                "appendix": "J",
                "endpoint": "both",
                "verdict": "appendix_j_rhog_runtime_blocked",
                "reason": result["reason"],
                "committee_effect": "runtime/setup blocker; no Appendix J promotion",
                "nonclaim": "not posterior/covariance/output",
                "next_action": "inspect runtime blocker",
            }
        ]
        write_markdown(route_rows, profile_rows, cloud_summaries)
    write_tsv(
        PROFILE_TSV,
        profile_rows,
        ["endpoint", "tag", "rho_g", "source_region", "loaded_rows", "lprior", "llike", "lprob", "all_finite", "gain_vs_base", "lower_bound", "upper_bound", "error"],
    )
    write_tsv(
        CLOUD_TSV,
        cloud_rows,
        ["endpoint", "parameter_index", "parameter", "direction", "base_value", "trial_value", "step", "move_status", "lprior", "llike", "lprob", "gain_vs_base", "all_finite", "error"],
    )
    write_tsv(ROUTE_TSV, route_rows, ["appendix", "endpoint", "verdict", "reason", "committee_effect", "nonclaim", "next_action"])
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    manifest_rows = []
    for path in [RESULT_JSON, PROFILE_TSV, CLOUD_TSV, ROUTE_TSV, PHASE_RESULT, SENIOR_READOUT, NODE_CARD, *OUT.glob("*")]:
        manifest_rows.append({"artifact": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else ""})
    write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "exists", "sha256"])
    print(json.dumps({"verdict": result["verdict"], "route": rel(ROUTE_TSV), "profile": rel(PROFILE_TSV)}, indent=2))
    return 0 if result["verdict"] != "D436_APPENDIX_J_RHOG_RUNTIME_BLOCKED" else 1


if __name__ == "__main__":
    raise SystemExit(main())
