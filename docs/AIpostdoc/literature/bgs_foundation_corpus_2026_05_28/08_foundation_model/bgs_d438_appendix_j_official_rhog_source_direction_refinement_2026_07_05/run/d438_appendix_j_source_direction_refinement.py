#!/usr/bin/env python3
"""D438 Appendix J official-rho_g source-direction refinement."""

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

PLAN = ROOT / "docs/plans/bgs_d438_appendix_j_official_rhog_source_direction_refinement_plan_2026_07_05.md"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D437_PKG = BASE / "bgs_d437_appendix_j_official_rhog_covariance_frontier_preflight_2026_07_05"
D437_SUMMARY = D437_PKG / "run/d437_appendix_j_endpoint_summary.tsv"

J_CANDIDATES = {
    "appendix_j_strict_1983q1_2008q2": BASE
    / "bgs_d351_appendix_j_late_stage_cloud_closure_2026_07_02/local_outputs/appendix_j_strict_1983q1_2008q2_d347_constrained_d349_constrained_source_candidate.json",
    "appendix_j_strict_1983q1_2008q3": BASE
    / "bgs_d351_appendix_j_late_stage_cloud_closure_2026_07_02/local_outputs/appendix_j_strict_1983q1_2008q3_d347_constrained_d349_constrained_source_candidate.json",
}

OFFICIAL_RHOG_MODE = 0.976
WATCHED_NAMES = [
    "rho_gz",
    "mean_term_spread",
    "rho",
    "phi_y",
    "rho_z",
    "rho_u",
    "trend",
    "sig_i",
    "h",
    "theta",
    "phi_pi",
    "alpha",
    "sig_w",
    "rho_g",
]
PASS_SCALES = [0.12, 0.06, 0.03, 0.015]
FINAL_STEP_SCALE = 0.04
QUIET_GAIN = 0.25

RESULT_JSON = RUN / "d438_appendix_j_source_direction_refinement_result.json"
TRACE_TSV = RUN / "d438_appendix_j_refinement_trace.tsv"
CLOUD_TSV = RUN / "d438_appendix_j_final_cloud.tsv"
SUMMARY_TSV = RUN / "d438_appendix_j_endpoint_summary.tsv"
ROUTE_TSV = RUN / "d438_appendix_j_route_matrix.tsv"
MANIFEST_TSV = RUN / "d438_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d438_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d438.md"
NODE_CARD = NODE_DIR / "d438_node_appendix_j_source_direction_refinement.md"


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


def seed_for(d309: Any, seed_name: str) -> dict[str, Any]:
    for seed in d309.SEEDS:
        if seed["seed"] == seed_name:
            return seed
    raise KeyError(seed_name)


def load_candidate(path: Path) -> tuple[list[str], np.ndarray, dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    return (
        [str(name) for name in payload["parameter_names"]],
        np.asarray(payload["candidate_vector"], dtype=float),
        dict(payload.get("summary", {})),
    )


def evaluate(d309: Any, mod: Any, vector: np.ndarray) -> dict[str, Any]:
    return d309.evaluate_components(mod, vector)


def official_vector(names: list[str], vector: np.ndarray) -> np.ndarray:
    out = vector.copy()
    out[names.index("rho_g")] = OFFICIAL_RHOG_MODE
    return out


def bounds_clip(value: float, lower: float, upper: float) -> tuple[float, str]:
    status = "raw"
    proposed = value
    if math.isfinite(lower):
        clipped = max(proposed, lower + 1e-9)
        status = "clipped" if clipped != proposed else status
        proposed = clipped
    if math.isfinite(upper):
        clipped = min(proposed, upper - 1e-9)
        status = "clipped" if clipped != proposed else status
        proposed = clipped
    return proposed, status


def trial_move(vector: np.ndarray, idx: int, delta: float, bounds: list[tuple[float, float]]) -> tuple[np.ndarray, float, str]:
    out = vector.copy()
    proposed, status = bounds_clip(float(vector[idx] + delta), *bounds[idx])
    if proposed == vector[idx]:
        status = "no_movement_after_clipping"
    out[idx] = proposed
    return out, proposed, status


def refine_endpoint(d309: Any, endpoint: str, names: list[str], vector: np.ndarray, mod: Any, bounds: list[tuple[float, float]]) -> tuple[np.ndarray, dict[str, Any], list[dict[str, Any]]]:
    current = vector.copy()
    current_eval = evaluate(d309, mod, current)
    trace: list[dict[str, Any]] = []
    watched = [name for name in WATCHED_NAMES if name in names]
    total_gain = 0.0
    accepted_count = 0
    for pass_idx, scale_mult in enumerate(PASS_SCALES, start=1):
        pass_accepted = 0
        for name in watched:
            idx = names.index(name)
            step = d309.local_step(float(current[idx]), *bounds[idx]) * scale_mult
            candidates: list[dict[str, Any]] = []
            for side, sign in [("minus", -1), ("plus", 1)]:
                trial, proposed, status = trial_move(current, idx, sign * step, bounds)
                comp = evaluate(d309, mod, trial)
                gain = float(comp["lprob"] - current_eval["lprob"]) if comp["all_finite"] and current_eval["all_finite"] else math.nan
                candidates.append(
                    {
                        "endpoint": endpoint,
                        "pass": pass_idx,
                        "parameter": name,
                        "side": side,
                        "step": step,
                        "old_value": float(current[idx]),
                        "new_value": proposed,
                        "move_status": status,
                        "old_lprob": current_eval["lprob"],
                        "new_lprior": comp["lprior"],
                        "new_llike": comp["llike"],
                        "new_lprob": comp["lprob"],
                        "gain": gain,
                        "all_finite": comp["all_finite"],
                        "accepted": False,
                        "error": comp["error"],
                        "base_for_step": "current",
                    }
                )
            best = max(candidates, key=lambda row: row["gain"] if math.isfinite(row["gain"]) else -math.inf)
            if math.isfinite(best["gain"]) and best["gain"] > 1e-9:
                trial, _, _ = trial_move(current, idx, (1 if best["side"] == "plus" else -1) * step, bounds)
                current = trial
                current_eval = evaluate(d309, mod, current)
                best["accepted"] = True
                pass_accepted += 1
                accepted_count += 1
                total_gain += float(best["gain"])
            trace.extend(candidates)
        if pass_accepted == 0:
            break
    summary = {
        "endpoint": endpoint,
        "final_lprior": current_eval["lprior"],
        "final_llike": current_eval["llike"],
        "final_lprob": current_eval["lprob"],
        "final_all_finite": current_eval["all_finite"],
        "accepted_moves": accepted_count,
        "total_coordinate_gain": total_gain,
    }
    return current, summary, trace


def final_cloud(d309: Any, endpoint: str, names: list[str], vector: np.ndarray, mod: Any, bounds: list[tuple[float, float]], base: dict[str, Any]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    watched = [name for name in WATCHED_NAMES if name in names]
    finite = 0
    improve = 0
    best = -math.inf
    top: list[tuple[str, str, float]] = []
    for name in watched:
        idx = names.index(name)
        step = d309.local_step(float(vector[idx]), *bounds[idx]) * FINAL_STEP_SCALE
        for side, sign in [("minus", -1), ("plus", 1)]:
            trial, proposed, status = trial_move(vector, idx, sign * step, bounds)
            comp = evaluate(d309, mod, trial)
            gain = float(comp["lprob"] - base["lprob"]) if comp["all_finite"] and base["all_finite"] else math.nan
            if comp["all_finite"]:
                finite += 1
                best = max(best, gain)
                if gain > 0:
                    improve += 1
                    top.append((name, side, gain))
            rows.append(
                {
                    "endpoint": endpoint,
                    "parameter": name,
                    "side": side,
                    "step": step,
                    "old_value": float(vector[idx]),
                    "new_value": proposed,
                    "move_status": status,
                    "base_lprob": base["lprob"],
                    "lprior": comp["lprior"],
                    "llike": comp["llike"],
                    "lprob": comp["lprob"],
                    "gain": gain,
                    "all_finite": comp["all_finite"],
                    "error": comp["error"],
                }
            )
    total = len(rows)
    top.sort(key=lambda item: item[2], reverse=True)
    return rows, {
        "final_cloud_total": total,
        "final_cloud_finite": finite,
        "final_cloud_finite_rate": finite / total if total else 0.0,
        "final_cloud_improve_count": improve,
        "final_cloud_improve_rate": improve / total if total else 0.0,
        "final_cloud_best_gain": best if math.isfinite(best) else math.nan,
        "final_cloud_top_improving": ";".join(f"{name}:{side}:{gain:.8g}" for name, side, gain in top[:12]),
    }


def classify(summary: dict[str, Any]) -> tuple[str, str]:
    if not summary.get("final_all_finite"):
        return "appendix_j_source_direction_runtime_blocked", "final refined point is nonfinite"
    best_gain = summary.get("final_cloud_best_gain", math.inf)
    if math.isfinite(best_gain) and best_gain <= QUIET_GAIN:
        return "appendix_j_source_direction_quieted_diagnostic_only", "bounded source-direction cloud is locally quiet but no posterior/output object exists"
    return "appendix_j_source_direction_partial_still_improvable", "bounded source-direction cloud still has material local improvement"


def write_markdown(result: dict[str, Any]) -> None:
    lines = []
    for row in result["endpoint_results"]:
        lines.append(
            f"- `{row['endpoint']}`: `{row['classification']}`. "
            f"coordinate gain `{row.get('total_coordinate_gain')}`, final lprob `{row.get('final_lprob')}`, "
            f"final cloud best gain `{row.get('final_cloud_best_gain')}`, top `{row.get('final_cloud_top_improving')}`."
        )
    PHASE_RESULT.write_text(
        f"""# D438 Appendix J Source-Direction Refinement Result

Date: 2026-07-05 HKT

Verdict: `{result['overall_verdict']}`

D438 refines the D437 official-`rho_g` Appendix J centers only along
source-relevant directions nominated by the D437 proposal cloud. It is a
bounded local diagnostic. It is not posterior sampling, not table/figure
replication, and not Appendix J same-object replication.

## Endpoint Results

{chr(10).join(lines)}

## Nonclaims

No Appendix J posterior mode, full covariance matrix, MCMC convergence,
Tables J.4--J.5 replication, Figures J.11--J.12 replication, paper-error
claim, final BGS truth claim, or overall committee-submission completion is
certified.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D438 Appendix J

Overall verdict: `{result['overall_verdict']}`.

D438 pursued the source-relevant Appendix J directions left open by D437. The
result remains diagnostic-only: it can sharpen the local route status, but it
does not create a same-endpoint posterior, draw file, table route, or figure
route.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D438 Node: Appendix J Source-Direction Refinement

Node type: `bounded_source_direction_refinement`

Verdict: `{result['overall_verdict']}`

Evidence:

- trace: `{rel(TRACE_TSV)}`
- final cloud: `{rel(CLOUD_TSV)}`
- endpoint summary: `{rel(SUMMARY_TSV)}`
- route matrix: `{rel(ROUTE_TSV)}`
- result JSON: `{rel(RESULT_JSON)}`

Boundary: no posterior/MCMC/table/figure replication claim.
""",
        encoding="utf-8",
    )


def write_manifest() -> None:
    paths = [
        PLAN,
        Path(__file__),
        D309_SCRIPT,
        D437_SUMMARY,
        *J_CANDIDATES.values(),
        RESULT_JSON,
        TRACE_TSV,
        CLOUD_TSV,
        SUMMARY_TSV,
        ROUTE_TSV,
        PHASE_RESULT,
        SENIOR_READOUT,
        NODE_CARD,
    ]
    rows = []
    for path in paths:
        rows.append(
            {
                "path": rel(path),
                "exists": path.exists(),
                "sha256": sha256(path) if path.exists() and path.is_file() else "",
                "size": path.stat().st_size if path.exists() and path.is_file() else "",
            }
        )
    write_tsv(MANIFEST_TSV, rows, ["path", "exists", "sha256", "size"])


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    (RUN / "mplconfig").mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python": sys.executable,
        "platform": platform.platform(),
        "official_rho_g_mode": OFFICIAL_RHOG_MODE,
        "watched_names": WATCHED_NAMES,
        "pass_scales": PASS_SCALES,
        "endpoint_results": [],
        "errors": [],
    }
    trace_rows: list[dict[str, Any]] = []
    cloud_rows: list[dict[str, Any]] = []
    summary_rows: list[dict[str, Any]] = []
    route_rows: list[dict[str, Any]] = []
    try:
        d309 = load_module(D309_SCRIPT, "d438_d309")
        for endpoint, candidate_path in J_CANDIDATES.items():
            names, raw_vector, candidate_summary = load_candidate(candidate_path)
            vector = official_vector(names, raw_vector)
            seed = seed_for(d309, endpoint)
            mod, loaded = d309.setup_model(seed)
            prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
            if prior_names != names:
                raise RuntimeError(f"{endpoint}: candidate parameter names do not match model prior names")
            bounds = d309.bounds_for(mod, len(names))
            base = evaluate(d309, mod, vector)
            refined, summary, trace = refine_endpoint(d309, endpoint, names, vector, mod, bounds)
            trace_rows.extend(trace)
            final_base = evaluate(d309, mod, refined)
            clouds, cloud_summary = final_cloud(d309, endpoint, names, refined, mod, bounds, final_base)
            cloud_rows.extend(clouds)
            summary.update(cloud_summary)
            summary.update(
                {
                    "endpoint": endpoint,
                    "appendix": "J",
                    "candidate_json": rel(candidate_path),
                    "candidate_sha256": sha256(candidate_path),
                    "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                    "ndim": len(names),
                    "start_lprior": base["lprior"],
                    "start_llike": base["llike"],
                    "start_lprob": base["lprob"],
                    "start_all_finite": base["all_finite"],
                    "rho_g": float(refined[names.index("rho_g")]),
                    "candidate_summary": candidate_summary,
                }
            )
            classification, reason = classify(summary)
            summary.update({"classification": classification, "classification_reason": reason})
            out_json = OUT / f"{endpoint}_d438_source_direction_candidate.json"
            out_npz = OUT / f"{endpoint}_d438_source_direction_candidate.npz"
            out_json.write_text(
                json.dumps(
                    {
                        "endpoint": endpoint,
                        "parameter_names": names,
                        "candidate_vector": refined.tolist(),
                        "summary": summary,
                    },
                    indent=2,
                    sort_keys=True,
                    default=json_default,
                )
                + "\n",
                encoding="utf-8",
            )
            np.savez(out_npz, parameter_names=np.asarray(names, dtype=object), candidate_vector=refined)
            summary["output_json"] = rel(out_json)
            summary["output_npz"] = rel(out_npz)
            summary_rows.append(summary)
            route_rows.append(
                {
                    "endpoint": endpoint,
                    "classification": classification,
                    "reason": reason,
                    "start_lprob": summary["start_lprob"],
                    "final_lprob": summary["final_lprob"],
                    "total_coordinate_gain": summary["total_coordinate_gain"],
                    "final_cloud_best_gain": summary["final_cloud_best_gain"],
                    "final_cloud_top_improving": summary["final_cloud_top_improving"],
                    "committee_effect": "Diagnostic-only Appendix J refinement; same-object posterior/output route remains absent.",
                }
            )
            result["endpoint_results"].append(summary)
        classes = {row["classification"] for row in result["endpoint_results"]}
        if classes == {"appendix_j_source_direction_quieted_diagnostic_only"}:
            result["overall_verdict"] = "appendix_j_source_direction_quieted_diagnostic_only"
        elif any("blocked" in cls for cls in classes):
            result["overall_verdict"] = "appendix_j_source_direction_runtime_blocked"
        else:
            result["overall_verdict"] = "appendix_j_source_direction_partial_still_improvable"
    except Exception as exc:  # noqa: BLE001
        result["overall_verdict"] = "appendix_j_source_direction_runtime_blocked"
        result["errors"].append({"type": type(exc).__name__, "message": str(exc), "traceback_tail": traceback.format_exc().splitlines()[-20:]})
    finally:
        result["elapsed_seconds"] = time.time() - started
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_tsv(
            TRACE_TSV,
            trace_rows,
            [
                "endpoint",
                "pass",
                "parameter",
                "side",
                "step",
                "old_value",
                "new_value",
                "move_status",
                "old_lprob",
                "new_lprior",
                "new_llike",
                "new_lprob",
                "gain",
                "all_finite",
                "accepted",
                "error",
                "base_for_step",
            ],
        )
        write_tsv(
            CLOUD_TSV,
            cloud_rows,
            [
                "endpoint",
                "parameter",
                "side",
                "step",
                "old_value",
                "new_value",
                "move_status",
                "base_lprob",
                "lprior",
                "llike",
                "lprob",
                "gain",
                "all_finite",
                "error",
            ],
        )
        write_tsv(
            SUMMARY_TSV,
            summary_rows,
            [
                "endpoint",
                "appendix",
                "loaded_rows",
                "ndim",
                "rho_g",
                "start_lprior",
                "start_llike",
                "start_lprob",
                "start_all_finite",
                "final_lprior",
                "final_llike",
                "final_lprob",
                "final_all_finite",
                "accepted_moves",
                "total_coordinate_gain",
                "final_cloud_total",
                "final_cloud_finite",
                "final_cloud_finite_rate",
                "final_cloud_improve_count",
                "final_cloud_improve_rate",
                "final_cloud_best_gain",
                "final_cloud_top_improving",
                "classification",
                "classification_reason",
                "output_json",
                "output_npz",
            ],
        )
        write_tsv(
            ROUTE_TSV,
            route_rows,
            [
                "endpoint",
                "classification",
                "reason",
                "start_lprob",
                "final_lprob",
                "total_coordinate_gain",
                "final_cloud_best_gain",
                "final_cloud_top_improving",
                "committee_effect",
            ],
        )
        write_markdown(result)
        write_manifest()
    return 0 if result["overall_verdict"] != "appendix_j_source_direction_runtime_blocked" else 1


if __name__ == "__main__":
    raise SystemExit(main())
