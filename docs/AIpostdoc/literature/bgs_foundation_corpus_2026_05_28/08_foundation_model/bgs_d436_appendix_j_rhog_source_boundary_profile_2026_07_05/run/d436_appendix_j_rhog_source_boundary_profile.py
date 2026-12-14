#!/usr/bin/env python3
"""D436 Appendix J rho_g source-boundary profile.

This bounded diagnostic profiles only the government-spending persistence
parameter that blocked the D431 Appendix J curvature check. It is not MCMC,
not a full optimizer, and not Appendix J table/figure replication.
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
NODE_DIR = PKG / "node_cards"
OUT = PKG / "local_outputs"

PLAN = ROOT / "docs/plans/bgs_d436_appendix_j_rhog_source_boundary_profile_plan_2026_07_05.md"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D431_SUMMARY = BASE / "bgs_d431_appendix_j_mode_readiness_closure_2026_07_05/run/d431_appendix_j_endpoint_summary.tsv"

J_CANDIDATES = {
    "appendix_j_strict_1983q1_2008q2": BASE
    / "bgs_d351_appendix_j_late_stage_cloud_closure_2026_07_02/local_outputs/appendix_j_strict_1983q1_2008q2_d347_constrained_d349_constrained_source_candidate.json",
    "appendix_j_strict_1983q1_2008q3": BASE
    / "bgs_d351_appendix_j_late_stage_cloud_closure_2026_07_02/local_outputs/appendix_j_strict_1983q1_2008q3_d347_constrained_d349_constrained_source_candidate.json",
}

RESULT_JSON = RUN / "d436_appendix_j_rhog_source_boundary_profile_result.json"
PROFILE_TSV = RUN / "d436_appendix_j_rhog_profile.tsv"
CLOUD_TSV = RUN / "d436_appendix_j_best_profile_local_cloud.tsv"
SUMMARY_TSV = RUN / "d436_appendix_j_endpoint_summary.tsv"
ROUTE_TSV = RUN / "d436_appendix_j_route_matrix.tsv"
MANIFEST_TSV = RUN / "d436_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d436_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d436.md"
NODE_CARD = NODE_DIR / "d436_node_appendix_j_rhog_profile.md"

PROFILE_VALUES = [
    ("prior_mean", 0.5),
    ("source_parameter", 0.8),
    ("grid_0p70", 0.70),
    ("grid_0p75", 0.75),
    ("grid_0p80", 0.80),
    ("grid_0p85", 0.85),
    ("grid_0p90", 0.90),
    ("grid_0p95", 0.95),
    ("near_upper_0p98", 0.98),
    ("near_upper_0p99", 0.99),
    ("near_upper_0p995", 0.995),
]
CLOUD_STEP_SCALE = 0.25
FRONTIER_GAIN_TOL = 0.5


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
    comp = d309.evaluate_components(mod, vector)
    return {
        "lprior": comp["lprior"],
        "llike": comp["llike"],
        "lprob": comp["lprob"],
        "all_finite": comp["all_finite"],
        "error": comp["error"],
    }


def bounds_for_name(d309: Any, mod: Any, names: list[str], name: str) -> tuple[float, float]:
    bounds = d309.bounds_for(mod, len(names))
    lower, upper = bounds[names.index(name)]
    if name == "rho_g" and (not math.isfinite(lower) or not math.isfinite(upper)):
        # The YAML declares rho_g with a beta prior, whose effective support is
        # the unit interval even when pydsge does not expose finite bounds.
        lower = 1e-9
        upper = 1.0 - 1e-9
    return lower, upper


def classify_endpoint(summary: dict[str, Any]) -> str:
    if summary.get("setup_status") != "OK":
        return "appendix_j_rhog_runtime_blocked"
    if not summary.get("best_all_finite"):
        return "appendix_j_rhog_runtime_blocked"
    best_region = str(summary.get("best_region", ""))
    best_value = float(summary.get("best_rho_g", math.nan))
    upper = float(summary.get("rho_g_upper_bound", math.nan))
    final_gain = float(summary.get("best_profile_cloud_gain", math.inf))
    profile_gain = float(summary.get("best_profile_gain_vs_d431", math.inf))
    if best_region == "near_upper_bound" or (math.isfinite(upper) and best_value > upper - 0.02):
        return "appendix_j_rhog_profile_boundary_blocked"
    if profile_gain > FRONTIER_GAIN_TOL and best_value > float(summary.get("d431_rho_g", math.nan)):
        return "appendix_j_rhog_improved_but_still_partial"
    if final_gain <= FRONTIER_GAIN_TOL:
        return "appendix_j_rhog_covariance_frontier_nominated"
    return "appendix_j_rhog_improved_but_still_partial"


def endpoint_context() -> dict[str, dict[str, str]]:
    if not D431_SUMMARY.exists():
        return {}
    return {row["seed"]: row for row in read_tsv(D431_SUMMARY)}


def profile_endpoint(d309: Any, seed_name: str, candidate_path: Path, d431_rows: dict[str, dict[str, str]]) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]], dict[str, Any] | None]:
    profile_rows: list[dict[str, Any]] = []
    cloud_rows: list[dict[str, Any]] = []
    best_payload: dict[str, Any] | None = None
    summary: dict[str, Any] = {
        "seed": seed_name,
        "appendix": "J",
        "setup_status": "not_run",
        "classification": "not_run",
        "candidate_json": rel(candidate_path),
        "candidate_json_sha256": sha256(candidate_path),
        "error": "",
        "traceback_tail": [],
    }
    try:
        names, vector, candidate_summary = load_candidate(candidate_path)
        seed = seed_for(d309, seed_name)
        mod, loaded = d309.setup_model(seed)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if prior_names != names:
            summary.update(
                {
                    "setup_status": "OK",
                    "classification": "appendix_j_rhog_runtime_blocked",
                    "error": "parameter-name mismatch against D309 setup",
                }
            )
            return summary, profile_rows, cloud_rows, best_payload
        idx = prior_names.index("rho_g")
        lower, upper = bounds_for_name(d309, mod, prior_names, "rho_g")
        d431 = d431_rows.get(seed_name, {})
        base = evaluate(d309, mod, vector)
        recorded = float(candidate_summary.get("final_lprob", candidate_summary.get("candidate_lprob", math.nan)))
        summary.update(
            {
                "setup_status": "OK",
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                "ndim": len(prior_names),
                "rho_g_index": idx,
                "rho_g_lower_bound": lower,
                "rho_g_upper_bound": upper,
                "d431_rho_g": float(vector[idx]),
                "d431_lprior": base["lprior"],
                "d431_llike": base["llike"],
                "d431_lprob": base["lprob"],
                "d431_all_finite": base["all_finite"],
                "recorded_candidate_lprob": recorded,
                "recorded_candidate_lprob_residual_abs": abs(float(base["lprob"] - recorded)) if base["all_finite"] and math.isfinite(recorded) else math.nan,
                "d431_worst_positive_curvature": d431.get("worst_positive_curvature", ""),
                "d431_top_improving_cloud_parameters": d431.get("d351_top_improving_cloud_parameters", ""),
            }
        )
        if not base["all_finite"]:
            summary["classification"] = "appendix_j_rhog_runtime_blocked"
            summary["error"] = base["error"]
            return summary, profile_rows, cloud_rows, best_payload

        grid = list(PROFILE_VALUES)
        grid.append(("d431_center", float(vector[idx])))
        grid.append(("d431_plus_step", float(min(upper - 1e-9, vector[idx] + 0.005))))
        grid.append(("d431_minus_step", float(max(lower + 1e-9, vector[idx] - 0.005))))
        seen: set[float] = set()
        for tag, value in grid:
            value = float(value)
            if math.isfinite(lower):
                value = max(lower + 1e-9, value)
            if math.isfinite(upper):
                value = min(upper - 1e-9, value)
            key = round(value, 12)
            if key in seen:
                continue
            seen.add(key)
            trial = vector.copy()
            trial[idx] = value
            comp = evaluate(d309, mod, trial)
            if value >= 0.98 or (math.isfinite(upper) and value > upper - 0.02):
                region = "near_upper_bound"
            elif abs(value - 0.8) < 1e-12:
                region = "source_parameter"
            elif abs(value - 0.5) < 1e-12:
                region = "prior_mean"
            elif value > float(vector[idx]):
                region = "inside_upward_profile"
            elif value < float(vector[idx]):
                region = "inside_downward_profile"
            else:
                region = "d431_center"
            profile_rows.append(
                {
                    "seed": seed_name,
                    "tag": tag,
                    "rho_g": value,
                    "region": region,
                    "lprior": comp["lprior"],
                    "llike": comp["llike"],
                    "lprob": comp["lprob"],
                    "all_finite": comp["all_finite"],
                    "gain_vs_d431": float(comp["lprob"] - base["lprob"]) if comp["all_finite"] else math.nan,
                    "error": comp["error"],
                }
            )

        finite_profile = [row for row in profile_rows if row["all_finite"]]
        best = max(finite_profile, key=lambda row: float(row["lprob"])) if finite_profile else None
        if best is None:
            summary["classification"] = "appendix_j_rhog_runtime_blocked"
            summary["error"] = "no finite rho_g profile point"
            return summary, profile_rows, cloud_rows, best_payload

        best_vector = vector.copy()
        best_vector[idx] = float(best["rho_g"])
        best_payload = {
            "seed": seed_name,
            "parameter_names": prior_names,
            "candidate_vector": best_vector.tolist(),
            "summary": {
                "source": "D436 rho_g source-boundary profile",
                "best_profile_tag": best["tag"],
                "best_profile_region": best["region"],
                "best_rho_g": best["rho_g"],
                "best_lprior": best["lprior"],
                "best_llike": best["llike"],
                "best_lprob": best["lprob"],
                "gain_vs_d431": best["gain_vs_d431"],
            },
        }
        best_json = OUT / f"{seed_name}_d436_rhog_best_profile_candidate.json"
        best_json.write_text(json.dumps(best_payload, indent=2, sort_keys=True, default=json_default), encoding="utf-8")

        bounds = d309.bounds_for(mod, len(prior_names))
        best_comp = evaluate(d309, mod, best_vector)
        cloud_best_gain = -math.inf
        cloud_top: list[tuple[str, str, float]] = []
        finite_count = 0
        total_count = 0
        for j, name in enumerate(prior_names):
            lower_j, upper_j = bounds[j]
            step = d309.local_step(float(best_vector[j]), lower_j, upper_j) * CLOUD_STEP_SCALE
            for direction, sign in [("minus", -1), ("plus", 1)]:
                trial, trial_value, move_status = d309.clipped_perturb(best_vector, j, sign, step, lower_j, upper_j)
                comp = evaluate(d309, mod, trial)
                total_count += 1
                gain = float(comp["lprob"] - best_comp["lprob"]) if comp["all_finite"] else math.nan
                if comp["all_finite"]:
                    finite_count += 1
                    if gain > cloud_best_gain:
                        cloud_best_gain = gain
                    if gain > 0:
                        cloud_top.append((name, direction, gain))
                cloud_rows.append(
                    {
                        "seed": seed_name,
                        "center_tag": best["tag"],
                        "center_rho_g": best["rho_g"],
                        "parameter_index": j,
                        "parameter": name,
                        "direction": direction,
                        "trial_value": trial_value,
                        "step": step,
                        "move_status": move_status,
                        "lprior": comp["lprior"],
                        "llike": comp["llike"],
                        "lprob": comp["lprob"],
                        "all_finite": comp["all_finite"],
                        "gain_vs_best_profile": gain,
                        "error": comp["error"],
                    }
                )

        cloud_top_sorted = sorted(cloud_top, key=lambda item: item[2], reverse=True)
        summary.update(
            {
                "best_profile_tag": best["tag"],
                "best_region": best["region"],
                "best_rho_g": best["rho_g"],
                "best_lprior": best["lprior"],
                "best_llike": best["llike"],
                "best_lprob": best["lprob"],
                "best_all_finite": best["all_finite"],
                "best_profile_gain_vs_d431": best["gain_vs_d431"],
                "best_candidate_json": rel(best_json),
                "best_candidate_json_sha256": sha256(best_json),
                "best_profile_cloud_total": total_count,
                "best_profile_cloud_finite": finite_count,
                "best_profile_cloud_finite_rate": finite_count / total_count if total_count else 0.0,
                "best_profile_cloud_gain": cloud_best_gain if math.isfinite(cloud_best_gain) else math.nan,
                "best_profile_cloud_top_gains": ";".join(f"{name}:{direction}:{gain:.8g}" for name, direction, gain in cloud_top_sorted[:12]),
            }
        )
        summary["classification"] = classify_endpoint(summary)
    except Exception as exc:  # noqa: BLE001
        summary["setup_status"] = "ERROR"
        summary["classification"] = "appendix_j_rhog_runtime_blocked"
        summary["error"] = f"{type(exc).__name__}: {exc}"
        summary["traceback_tail"] = traceback.format_exc().splitlines()[-80:]
    return summary, profile_rows, cloud_rows, best_payload


def route_rows(summaries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for row in summaries:
        classification = row.get("classification", "unknown")
        if classification == "appendix_j_rhog_covariance_frontier_nominated":
            effect = "rho_g pressure appears locally close enough to justify a future covariance preflight"
        elif classification == "appendix_j_rhog_profile_boundary_blocked":
            effect = "Appendix J remains posterior/covariance blocked by high-persistence profile pressure"
        elif classification == "appendix_j_rhog_improved_but_still_partial":
            effect = "Appendix J improves after rho_g profiling but remains partial and not sampler-ready"
        else:
            effect = "runtime blocked"
        rows.append(
            {
                "seed": row.get("seed"),
                "classification": classification,
                "evidence": (
                    f"best_rho_g={row.get('best_rho_g')} region={row.get('best_region')} "
                    f"gain_vs_d431={row.get('best_profile_gain_vs_d431')} "
                    f"cloud_gain={row.get('best_profile_cloud_gain')} "
                    f"cloud_top={row.get('best_profile_cloud_top_gains', '')} "
                    f"error={row.get('error', '')}"
                ),
                "committee_effect": effect,
                "nonclaim": "not posterior, not covariance, not sampler, not Tables J.4-J.5, not Figures J.11-J.12",
            }
        )
    return rows


def write_markdown(verdict: str, summaries: list[dict[str, Any]], routes: list[dict[str, Any]]) -> None:
    summary_lines = "\n".join(
        f"- `{row['seed']}`: `{row.get('classification')}`, best `rho_g={row.get('best_rho_g')}`, "
        f"best lprob `{row.get('best_lprob')}`, gain versus D431 `{row.get('best_profile_gain_vs_d431')}`, "
        f"local-cloud best gain `{row.get('best_profile_cloud_gain')}`."
        for row in summaries
    )
    route_lines = "\n".join(
        f"| {row['seed']} | {row['classification']} | {row['evidence']} | {row['committee_effect']} | {row['nonclaim']} |"
        for row in routes
    )
    PHASE_RESULT.write_text(
        f"""# D436 Phase Result: Appendix J Rho-G Source-Boundary Profile

Date: 2026-07-05 HKT

Verdict: `{verdict}`

D436 profiles the single D431 positive-curvature direction, `rho_g`, for both
strict Appendix J pre-crisis endpoints. It does not run MCMC, does not compute
a full Hessian or covariance matrix, and does not reproduce Tables J.4--J.5 or
Figures J.11--J.12.

## Endpoint Results

{summary_lines}

## Route Matrix

| seed | classification | evidence | committee effect | nonclaim |
| --- | --- | --- | --- | --- |
{route_lines}

## Interpretation

Appendix J remains a constructible route, but D436 must be read only as a
source-boundary/profile diagnostic. A rising high-persistence profile is a
reason to keep the Appendix J posterior/output route blocked unless a
same-endpoint posterior or official output route explains the target object.

## Nonclaims

No Appendix J posterior mode, covariance matrix, MCMC convergence, Table
J.4--J.5 replication, Figure J.11--J.12 replication, paper-error claim, final
BGS truth claim, or overall committee-submission completion is certified.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D436 Appendix J Rho-G Profile

D436 verdict: `{verdict}`.

The committee-relevant question was whether the only D431 positive-curvature
direction could be closed locally. The route rows are:

{summary_lines}

The result should update Appendix J only as a route-status refinement. It does
not provide the missing Appendix J posterior/output objects.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D436 Node: Appendix J Rho-G Profile

- Node type: bounded source-boundary profile.
- Verdict: `{verdict}`.
- Baseline: D431 endpoint candidates and D308 strict Appendix J YAML/data.
- Parameter: `rho_g`.
- Nonclaim: no Appendix J posterior/covariance/sampler/table/figure
  replication.
""",
        encoding="utf-8",
    )


def write_manifest(start_time: float, paths: list[Path]) -> None:
    rows = []
    for path in paths:
        rows.append(
            {
                "path": rel(path),
                "exists": path.exists(),
                "sha256": sha256(path) if path.exists() and path.is_file() else "",
                "size_bytes": path.stat().st_size if path.exists() else "",
            }
        )
    rows.extend(
        [
            {"path": "git_commit", "exists": "N/A", "sha256": git_commit(), "size_bytes": ""},
            {"path": "python", "exists": "N/A", "sha256": sys.executable, "size_bytes": ""},
            {"path": "platform", "exists": "N/A", "sha256": platform.platform(), "size_bytes": ""},
            {"path": "wall_time_seconds", "exists": "N/A", "sha256": f"{time.time() - start_time:.3f}", "size_bytes": ""},
        ]
    )
    write_tsv(MANIFEST_TSV, rows, ["path", "exists", "sha256", "size_bytes"])


def main() -> int:
    start = time.time()
    for path in [RUN, NODE_DIR, OUT]:
        path.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)

    d309 = load_module(D309_SCRIPT, "d436_d309")
    d431_rows = endpoint_context()
    summaries: list[dict[str, Any]] = []
    profile_rows: list[dict[str, Any]] = []
    cloud_rows: list[dict[str, Any]] = []
    for seed_name, candidate_path in J_CANDIDATES.items():
        summary, profile, cloud, _payload = profile_endpoint(d309, seed_name, candidate_path, d431_rows)
        summaries.append(summary)
        profile_rows.extend(profile)
        cloud_rows.extend(cloud)

    routes = route_rows(summaries)
    classifications = {row.get("classification") for row in summaries}
    if "appendix_j_rhog_runtime_blocked" in classifications:
        verdict = "D436_APPENDIX_J_RHOG_RUNTIME_BLOCKED"
    elif classifications == {"appendix_j_rhog_covariance_frontier_nominated"}:
        verdict = "D436_APPENDIX_J_RHOG_COVARIANCE_FRONTIER_NOMINATED"
    elif "appendix_j_rhog_profile_boundary_blocked" in classifications:
        verdict = "D436_APPENDIX_J_RHOG_PROFILE_BOUNDARY_BLOCKED"
    else:
        verdict = "D436_APPENDIX_J_RHOG_IMPROVED_BUT_STILL_PARTIAL"

    write_tsv(
        SUMMARY_TSV,
        summaries,
        [
            "seed",
            "appendix",
            "setup_status",
            "classification",
            "loaded_rows",
            "ndim",
            "rho_g_index",
            "rho_g_lower_bound",
            "rho_g_upper_bound",
            "d431_rho_g",
            "d431_lprior",
            "d431_llike",
            "d431_lprob",
            "d431_all_finite",
            "d431_worst_positive_curvature",
            "best_profile_tag",
            "best_region",
            "best_rho_g",
            "best_lprior",
            "best_llike",
            "best_lprob",
            "best_all_finite",
            "best_profile_gain_vs_d431",
            "best_profile_cloud_total",
            "best_profile_cloud_finite",
            "best_profile_cloud_finite_rate",
            "best_profile_cloud_gain",
            "best_profile_cloud_top_gains",
            "best_candidate_json",
            "best_candidate_json_sha256",
            "candidate_json",
            "candidate_json_sha256",
            "error",
        ],
    )
    write_tsv(
        PROFILE_TSV,
        profile_rows,
        ["seed", "tag", "rho_g", "region", "lprior", "llike", "lprob", "all_finite", "gain_vs_d431", "error"],
    )
    write_tsv(
        CLOUD_TSV,
        cloud_rows,
        [
            "seed",
            "center_tag",
            "center_rho_g",
            "parameter_index",
            "parameter",
            "direction",
            "trial_value",
            "step",
            "move_status",
            "lprior",
            "llike",
            "lprob",
            "all_finite",
            "gain_vs_best_profile",
            "error",
        ],
    )
    write_tsv(ROUTE_TSV, routes, ["seed", "classification", "evidence", "committee_effect", "nonclaim"])
    RESULT_JSON.write_text(
        json.dumps(
            {
                "verdict": verdict,
                "summaries": summaries,
                "routes": routes,
                "profile_tsv": rel(PROFILE_TSV),
                "cloud_tsv": rel(CLOUD_TSV),
            },
            indent=2,
            sort_keys=True,
            default=json_default,
        ),
        encoding="utf-8",
    )
    write_markdown(verdict, summaries, routes)
    write_manifest(
        start,
        [
            PLAN,
            Path(__file__),
            RESULT_JSON,
            PROFILE_TSV,
            CLOUD_TSV,
            SUMMARY_TSV,
            ROUTE_TSV,
            PHASE_RESULT,
            SENIOR_READOUT,
            NODE_CARD,
            *J_CANDIDATES.values(),
        ],
    )
    print(verdict)
    for row in summaries:
        print(row.get("seed"), row.get("classification"), row.get("best_rho_g"), row.get("best_lprob"), row.get("best_profile_cloud_gain"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
