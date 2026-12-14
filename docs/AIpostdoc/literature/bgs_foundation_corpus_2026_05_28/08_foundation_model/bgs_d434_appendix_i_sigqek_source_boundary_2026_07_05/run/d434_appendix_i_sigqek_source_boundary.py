#!/usr/bin/env python3
"""D434 Appendix I sigma_qe_k source-boundary diagnostic."""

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

PLAN = ROOT / "docs/plans/bgs_d434_appendix_i_sigqek_source_boundary_plan_2026_07_05.md"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D433_CANDIDATE = BASE / "bgs_d433_appendix_i_qe_anchor_directed_refinement_2026_07_05/local_outputs/appendix_i_qe_anchor_d433_candidate.json"

RESULT_JSON = RUN / "d434_appendix_i_sigqek_source_boundary_result.json"
PROFILE_TSV = RUN / "d434_sigqek_profile.tsv"
CLOUD_TSV = RUN / "d434_sigqek_cloud.tsv"
ROUTE_TSV = RUN / "d434_route_matrix.tsv"
MANIFEST_TSV = RUN / "d434_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d434_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d434.md"
NODE_CARD = NODE_DIR / "d434_node_appendix_i_sigqek_source_boundary.md"
CANDIDATE_JSON = OUT / "appendix_i_sigqek_d434_candidate.json"
CANDIDATE_NPZ = OUT / "appendix_i_sigqek_d434_candidate.npz"

APPENDIX_I_SEED = "appendix_i_endogenous_qe_source_seed"
SIGQEK = "sig_qe_k"
SOURCE_LOW = 0.089
SOURCE_MODE = 0.125
SOURCE_MEAN = 0.128
SOURCE_HIGH = 0.162
PROFILE_VALUES = [
    ("official_5pct", SOURCE_LOW, "inside_source_interval"),
    ("official_mode", SOURCE_MODE, "inside_source_interval"),
    ("official_mean", SOURCE_MEAN, "inside_source_interval"),
    ("d433_current", 0.15936270591999993, "inside_source_interval"),
    ("official_95pct", SOURCE_HIGH, "inside_source_interval"),
    ("just_outside_0p166", 0.166, "outside_source_interval_probe"),
    ("outside_0p175", 0.175, "outside_source_interval_probe"),
    ("outside_0p190", 0.190, "outside_source_interval_probe"),
]
STEP_SCALE = 0.08
FRONTIER_GAIN = 0.5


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
        dict(payload.get("summary", {})),
    )


def evaluate(d309: Any, mod: Any, vector: np.ndarray) -> dict[str, Any]:
    return d309.evaluate_components(mod, vector)


def cloud(d309: Any, mod: Any, names: list[str], vector: np.ndarray, base_lprob: float, bounds: list[tuple[float, float]], tag: str) -> tuple[list[dict[str, Any]], dict[str, Any]]:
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
                    "tag": tag,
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


def classify(best_inside: dict[str, Any] | None, best_overall: dict[str, Any] | None, inside_cloud: dict[str, Any]) -> tuple[str, str, str]:
    if best_inside is None or best_overall is None:
        return (
            "appendix_i_sigqek_runtime_blocked",
            "No finite sigma_qe_k profile value was available.",
            "Appendix I cannot be promoted.",
        )
    inside_value = float(best_inside["sig_qe_k"])
    overall_value = float(best_overall["sig_qe_k"])
    inside_best_gain = float(inside_cloud.get("cloud_best_gain", math.inf))
    if best_overall["source_region"] != "inside_source_interval" and float(best_overall["lprob"]) > float(best_inside["lprob"]):
        return (
            "appendix_i_sigqek_source_surface_tension",
            f"Profile keeps improving beyond official 95 percent endpoint: best inside value {inside_value} has lprob {best_inside['lprob']}, but best overall value {overall_value} has lprob {best_overall['lprob']}.",
            "Preserve Appendix I posterior/output blocker as source-surface tension around sigma_qe_k.",
        )
    if inside_best_gain <= FRONTIER_GAIN:
        return (
            "appendix_i_sigqek_source_interval_frontier_nominated",
            f"Best source-interval value {inside_value} has final cloud best gain {inside_best_gain}.",
            "A bounded covariance/posterior-output preflight may be justified next, with nonclaims preserved.",
        )
    return (
        "appendix_i_sigqek_improved_but_posterior_output_blocked",
        f"Best source-interval value {inside_value} remains finite, but final cloud best gain is {inside_best_gain}.",
        "Appendix I remains posterior/output blocked after sigma_qe_k source-boundary closure.",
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


def write_markdown(verdict: str, reason: str, effect: str, profile_rows: list[dict[str, Any]], cloud_summary: dict[str, Any]) -> None:
    best_lines = "\n".join(
        f"- `{row['tag']}` `{row['sig_qe_k']}` ({row['source_region']}): lprob `{row['lprob']}`, gain vs D433 `{row['gain_vs_d433']}`."
        for row in sorted([row for row in profile_rows if row.get("all_finite")], key=lambda item: float(item["lprob"]), reverse=True)[:8]
    )
    PHASE_RESULT.write_text(
        f"""# D434 Phase Result: Appendix I Sigma-QE-K Source Boundary

Date: 2026-07-05 HKT

Verdict: `{verdict}`

D434 profiles the single dominant D433 residual direction, `sig_qe_k`, against
the official Appendix I Table I.3 interval. It does not run covariance
construction, posterior sampling, MCMC, counterfactuals, or Appendix I
table/figure output.

## Result

{reason}

Committee effect: {effect}

## Profile

{best_lines}

## Final Cloud

Final cloud best gain: `{cloud_summary.get('cloud_best_gain')}`.

Top remaining directions:

```text
{cloud_summary.get('cloud_top_improving')}
```

## Nonclaims

No Appendix I posterior mode, covariance matrix, MCMC convergence, Tables
I.2--I.3 replication, Figures I.9--I.10 replication, paper-error claim, final
BGS truth claim, or overall committee-submission completion is certified.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D434 Appendix I

Verdict: `{verdict}`.

{reason} This is still source-boundary and local-cloud evidence, not Appendix I
same-object posterior/output replication.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D434 Node: Appendix I Sigma-QE-K Source Boundary

Status: `{verdict}`

Boundary: sigma_qe_k source-boundary profile only. No posterior, covariance,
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
        "phase": "D434",
        "objective": "Appendix I sigma_qe_k source-boundary diagnostic",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "source_interval": {"low": SOURCE_LOW, "mode": SOURCE_MODE, "mean": SOURCE_MEAN, "high": SOURCE_HIGH},
    }
    profile_rows: list[dict[str, Any]] = []
    cloud_rows: list[dict[str, Any]] = []
    cloud_summary: dict[str, Any] = {}
    route_rows: list[dict[str, Any]] = []
    try:
        missing = [path for path in [PLAN, D309_SCRIPT, D433_CANDIDATE] if not path.exists()]
        if missing:
            raise RuntimeError(f"missing required inputs: {[rel(path) for path in missing]}")
        d309 = load_module(D309_SCRIPT, "d434_d309")
        seed = seed_for(d309)
        mod, loaded = d309.setup_model(seed)
        names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        candidate_names, d433_vector, d433_summary = load_candidate(D433_CANDIDATE)
        if names != candidate_names:
            raise RuntimeError(f"parameter name mismatch: d309={len(names)} candidate={len(candidate_names)}")
        idx = names.index(SIGQEK)
        bounds = d309.bounds_for(mod, len(names))
        d433_eval = evaluate(d309, mod, d433_vector)
        if not d433_eval["all_finite"]:
            raise RuntimeError(f"D433 replay nonfinite: {d433_eval}")
        for tag, value, region in PROFILE_VALUES:
            vector = d433_vector.copy()
            vector[idx] = value
            lower, upper = bounds[idx]
            bound_ok = (not math.isfinite(lower) or value > lower) and (not math.isfinite(upper) or value < upper)
            comp = evaluate(d309, mod, vector) if bound_ok else {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": "bound_rejected"}
            profile_rows.append(
                {
                    "tag": tag,
                    "sig_qe_k": value,
                    "source_region": region,
                    "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                    "lprior": comp["lprior"],
                    "llike": comp["llike"],
                    "lprob": comp["lprob"],
                    "all_finite": comp["all_finite"],
                    "gain_vs_d433": float(comp["lprob"] - d433_eval["lprob"]) if comp["all_finite"] else math.nan,
                    "error": comp["error"],
                }
            )
        finite = [row for row in profile_rows if row.get("all_finite")]
        finite_inside = [row for row in finite if row["source_region"] == "inside_source_interval"]
        best_inside = max(finite_inside, key=lambda row: float(row["lprob"])) if finite_inside else None
        best_overall = max(finite, key=lambda row: float(row["lprob"])) if finite else None
        final_vector = d433_vector.copy()
        if best_inside is not None:
            final_vector[idx] = float(best_inside["sig_qe_k"])
            final_eval = evaluate(d309, mod, final_vector)
            cloud_rows, cloud_summary = cloud(d309, mod, names, final_vector, float(final_eval["lprob"]), bounds, f"best_inside_{best_inside['tag']}")
        verdict, reason, effect = classify(best_inside, best_overall, cloud_summary)
        summary = {
            "verdict": verdict,
            "reason": reason,
            "committee_effect": effect,
            "best_inside": best_inside,
            "best_overall": best_overall,
            "cloud_summary": cloud_summary,
            "d433_lprob": d433_eval["lprob"],
        }
        save_candidate(names, final_vector, summary)
        route_rows = [{"appendix": "I", "verdict": verdict, "reason": reason, "committee_effect": effect, "nonclaim": "not posterior mode, covariance, MCMC, Tables I.2-I.3, or Figures I.9-I.10", "next_action": "use D434 to nominate covariance preflight or source-surface blocker integration"}]
        write_markdown(verdict, reason, effect, profile_rows, cloud_summary)
        result.update({"verdict": verdict, "reason": reason, "committee_effect": effect, "profile_rows": profile_rows, "cloud_summary": cloud_summary, "d433_summary": d433_summary, "elapsed_seconds": time.time() - started, "artifacts": {"profile": rel(PROFILE_TSV), "cloud": rel(CLOUD_TSV), "route": rel(ROUTE_TSV), "candidate": rel(CANDIDATE_JSON)}})
    except Exception as exc:  # noqa: BLE001
        verdict = "appendix_i_sigqek_runtime_blocked"
        reason = f"{type(exc).__name__}: {exc}"
        effect = "Runtime/setup blocker; no Appendix I promotion."
        result.update({"verdict": verdict, "reason": reason, "committee_effect": effect, "traceback_tail": traceback.format_exc().splitlines()[-80:], "elapsed_seconds": time.time() - started})
        route_rows = [{"appendix": "I", "verdict": verdict, "reason": reason, "committee_effect": effect, "nonclaim": "not posterior/covariance/output", "next_action": "inspect runtime blocker"}]
        write_markdown(verdict, reason, effect, profile_rows, cloud_summary)
    write_tsv(PROFILE_TSV, profile_rows, ["tag", "sig_qe_k", "source_region", "loaded_rows", "lprior", "llike", "lprob", "all_finite", "gain_vs_d433", "error"])
    write_tsv(CLOUD_TSV, cloud_rows, ["tag", "parameter_index", "parameter", "direction", "base_value", "trial_value", "step", "move_status", "lprior", "llike", "lprob", "gain_vs_base", "all_finite", "error"])
    write_tsv(ROUTE_TSV, route_rows, ["appendix", "verdict", "reason", "committee_effect", "nonclaim", "next_action"])
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    manifest_rows = []
    for path in [RESULT_JSON, PROFILE_TSV, CLOUD_TSV, ROUTE_TSV, PHASE_RESULT, SENIOR_READOUT, NODE_CARD, CANDIDATE_JSON, CANDIDATE_NPZ]:
        manifest_rows.append({"artifact": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else ""})
    write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "exists", "sha256"])
    print(json.dumps({"verdict": result["verdict"], "route": rel(ROUTE_TSV), "profile": rel(PROFILE_TSV)}, indent=2))
    return 0 if result["verdict"] != "appendix_i_sigqek_runtime_blocked" else 1


if __name__ == "__main__":
    raise SystemExit(main())
