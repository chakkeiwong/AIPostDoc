#!/usr/bin/env python3
"""D435 Appendix J rho_g source-boundary profile.

This diagnostic profiles the two strict Appendix J endpoint candidates from
D351/D431 against the official Appendix J Table J.5 rho_g source interval. It
does not run MCMC, build a covariance matrix, or replicate Appendix J tables or
figures.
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

PLAN = ROOT / "docs/plans/bgs_d435_appendix_i_l_supervised_same_object_reconstruction_plan_2026_07_05.md"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"

J_CANDIDATES = {
    "appendix_j_strict_1983q1_2008q2": BASE
    / "bgs_d351_appendix_j_late_stage_cloud_closure_2026_07_02/local_outputs/appendix_j_strict_1983q1_2008q2_d347_constrained_d349_constrained_source_candidate.json",
    "appendix_j_strict_1983q1_2008q3": BASE
    / "bgs_d351_appendix_j_late_stage_cloud_closure_2026_07_02/local_outputs/appendix_j_strict_1983q1_2008q3_d347_constrained_d349_constrained_source_candidate.json",
}

RESULT_JSON = RUN / "d435_appendix_j_rhog_source_profile_result.json"
PROFILE_TSV = RUN / "d435_appendix_j_rhog_profile.tsv"
CLOUD_TSV = RUN / "d435_appendix_j_rhog_cloud.tsv"
ROUTE_TSV = RUN / "d435_appendix_j_route_matrix.tsv"
MANIFEST_TSV = RUN / "d435_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d435_appendix_j_rhog_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d435_appendix_j.md"
NODE_CARD = NODE_DIR / "d435_node_appendix_j_rhog_source_profile.md"

RHOG = "rho_g"
SOURCE_PRIOR_MEAN = 0.500
SOURCE_CALIBRATION = 0.800
SOURCE_POSTERIOR_MODE = 0.976
SOURCE_POSTERIOR_5 = 0.946
SOURCE_POSTERIOR_95 = 0.991
PROFILE_VALUES = [
    ("source_prior_mean", SOURCE_PRIOR_MEAN, "source_prior_anchor"),
    ("source_calibration", SOURCE_CALIBRATION, "source_calibration_anchor"),
    ("official_5pct", SOURCE_POSTERIOR_5, "official_table_interval"),
    ("official_mode", SOURCE_POSTERIOR_MODE, "official_table_interval"),
    ("official_95pct", SOURCE_POSTERIOR_95, "official_table_interval"),
    ("near_upper_0p995", 0.995, "bounded_upper_probe"),
]
STEP_SCALE = 0.05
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


def cloud(
    d309: Any,
    mod: Any,
    names: list[str],
    vector: np.ndarray,
    base_lprob: float,
    bounds: list[tuple[float, float]],
    endpoint: str,
    tag: str,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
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


def classify(endpoint: str, base: dict[str, Any], profile_rows: list[dict[str, Any]], cloud_summary: dict[str, Any]) -> tuple[str, str, str]:
    finite_rows = [row for row in profile_rows if row["endpoint"] == endpoint and row.get("all_finite")]
    if not finite_rows:
        return (
            "appendix_j_rhog_runtime_blocked",
            "No finite rho_g profile values were available.",
            "Appendix J cannot be promoted.",
        )
    best = max(finite_rows, key=lambda row: float(row["lprob"]))
    official_mode = next(row for row in finite_rows if row["tag"] == "official_mode")
    official_95 = next(row for row in finite_rows if row["tag"] == "official_95pct")
    best_gain = float(best["gain_vs_candidate"])
    cloud_best_gain = float(cloud_summary.get("cloud_best_gain", math.inf))
    if best["tag"] in {"official_mode", "official_95pct"} and best_gain > FRONTIER_GAIN:
        if cloud_best_gain <= FRONTIER_GAIN:
            return (
                "appendix_j_rhog_official_region_frontier_nominated",
                f"{endpoint}: official rho_g region dominates the D431 candidate; best tag {best['tag']} has gain {best_gain}, with final cloud best gain {cloud_best_gain}.",
                "A bounded covariance-frontier preflight may be justified, but no sampler/output route exists yet.",
            )
        return (
            "appendix_j_rhog_official_region_improved_but_not_frontier",
            f"{endpoint}: official rho_g region improves the D431 candidate by {best_gain}, but local cloud remains improvable with best gain {cloud_best_gain}.",
            "Appendix J remains partial; next node should refine the official-region candidate before covariance/sampler claims.",
        )
    if float(official_mode["gain_vs_candidate"]) < -FRONTIER_GAIN and float(official_95["gain_vs_candidate"]) < -FRONTIER_GAIN:
        return (
            "appendix_j_rhog_official_table_tension",
            f"{endpoint}: official Table J.5 rho_g values lower the package-local kernel relative to D431.",
            "Appendix J remains blocked by table/surface tension and missing posterior/output route.",
        )
    return (
        "appendix_j_rhog_partial_unclosed",
        f"{endpoint}: rho_g profile is finite but does not close the covariance frontier.",
        "Appendix J remains partial and pre-sampler.",
    )


def write_outputs(result: dict[str, Any], profile_rows: list[dict[str, Any]], cloud_rows: list[dict[str, Any]]) -> None:
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    write_tsv(
        PROFILE_TSV,
        profile_rows,
        [
            "endpoint",
            "tag",
            "rho_g",
            "source_region",
            "lprior",
            "llike",
            "lprob",
            "gain_vs_candidate",
            "candidate_lprob",
            "all_finite",
            "error",
        ],
    )
    write_tsv(
        CLOUD_TSV,
        cloud_rows,
        [
            "endpoint",
            "tag",
            "parameter_index",
            "parameter",
            "direction",
            "base_value",
            "trial_value",
            "step",
            "move_status",
            "lprior",
            "llike",
            "lprob",
            "gain_vs_base",
            "all_finite",
            "error",
        ],
    )
    route_rows = []
    for row in result["endpoint_results"]:
        route_rows.append(
            {
                "endpoint": row["endpoint"],
                "classification": row["classification"],
                "reason": row["reason"],
                "committee_effect": row["committee_effect"],
                "best_profile_tag": row.get("best_profile_tag", ""),
                "best_profile_rho_g": row.get("best_profile_rho_g", ""),
                "best_profile_gain": row.get("best_profile_gain", ""),
                "cloud_best_gain": row.get("cloud_best_gain", ""),
            }
        )
    write_tsv(
        ROUTE_TSV,
        route_rows,
        [
            "endpoint",
            "classification",
            "reason",
            "committee_effect",
            "best_profile_tag",
            "best_profile_rho_g",
            "best_profile_gain",
            "cloud_best_gain",
        ],
    )


def write_markdown(result: dict[str, Any], profile_rows: list[dict[str, Any]]) -> None:
    lines = []
    for endpoint in J_CANDIDATES:
        rows = [row for row in profile_rows if row["endpoint"] == endpoint and row.get("all_finite")]
        rows = sorted(rows, key=lambda row: float(row["lprob"]), reverse=True)
        top = "\n".join(
            f"- `{row['tag']}` rho_g `{row['rho_g']}` ({row['source_region']}): lprob `{row['lprob']}`, gain `{row['gain_vs_candidate']}`."
            for row in rows[:8]
        )
        erow = next(item for item in result["endpoint_results"] if item["endpoint"] == endpoint)
        lines.append(
            f"""### {endpoint}

Verdict: `{erow['classification']}`

{erow['reason']}

{top}
"""
        )
    body = "\n".join(lines)
    PHASE_RESULT.write_text(
        f"""# D435 Appendix J rho_g Source Profile Result

Date: 2026-07-05 HKT

Verdict: `{result['overall_verdict']}`

D435 profiles `rho_g` for both strict Appendix J endpoint candidates against
the official Appendix J Table J.5 source anchors: prior mean `0.500`, source
calibration `0.800`, posterior mode `0.976`, and 5--95 interval
`0.946--0.991`. It does not run MCMC, build a covariance matrix, or reproduce
Tables J.4--J.5 or Figures J.11--J.12.

## Endpoint Results

{body}

## Nonclaims

No Appendix J posterior mode, covariance matrix, sampler convergence,
Tables J.4--J.5, Figures J.11--J.12, paper-error claim, final BGS truth claim,
or overall committee-submission completion is certified.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D435 Appendix J rho_g Source Profile

The diagnostic tested whether the D431 positive `rho_g` curvature is a
spurious local issue or a source-table direction. The official Table J.5
posterior region for `rho_g` is high, with mode `0.976` and interval
`0.946--0.991`; D431 candidates were lower, around `0.77` and `0.79`.

Overall verdict: `{result['overall_verdict']}`.

Report action: patch the Appendix J paragraph if this changes the lane status.

Nonclaim: this is still not Appendix J same-object replication, because the
same-endpoint posterior/draw/output route remains absent.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D435 Node: Appendix J rho_g Source Profile

Node type: `source_backed_appendix_j_subnode`

Question: Does the D431 `rho_g` positive curvature point toward the official
Appendix J Table J.5 high-persistence region?

Verdict: `{result['overall_verdict']}`

Evidence:

- profile table: `{rel(PROFILE_TSV)}`
- cloud table: `{rel(CLOUD_TSV)}`
- route table: `{rel(ROUTE_TSV)}`
- result JSON: `{rel(RESULT_JSON)}`

Boundary: no posterior, no MCMC, no covariance, no table/figure replication.
""",
        encoding="utf-8",
    )


def write_manifest() -> None:
    paths = [
        PLAN,
        Path(__file__),
        D309_SCRIPT,
        *J_CANDIDATES.values(),
        RESULT_JSON,
        PROFILE_TSV,
        CLOUD_TSV,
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
        "started_epoch": started,
        "official_table_j5_rho_g": {
            "prior_mean": SOURCE_PRIOR_MEAN,
            "calibration": SOURCE_CALIBRATION,
            "posterior_mode": SOURCE_POSTERIOR_MODE,
            "posterior_5": SOURCE_POSTERIOR_5,
            "posterior_95": SOURCE_POSTERIOR_95,
        },
        "endpoint_results": [],
        "errors": [],
    }
    profile_rows: list[dict[str, Any]] = []
    cloud_rows: list[dict[str, Any]] = []
    try:
        d309 = load_module(D309_SCRIPT, "d435_d309")
        for endpoint, candidate_path in J_CANDIDATES.items():
            names, vector, summary = load_candidate(candidate_path)
            seed = seed_for(d309, endpoint)
            mod, loaded = d309.setup_model(seed)
            prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
            if prior_names != names:
                raise RuntimeError(f"{endpoint}: candidate parameter names do not match model prior names")
            idx = names.index(RHOG)
            base = evaluate(d309, mod, vector)
            if not base["all_finite"]:
                raise RuntimeError(f"{endpoint}: base candidate is nonfinite: {base['error']}")
            endpoint_rows: list[dict[str, Any]] = []
            values = [("d431_candidate", float(vector[idx]), "package_local_candidate")] + PROFILE_VALUES
            for tag, value, region in values:
                trial = vector.copy()
                trial[idx] = float(value)
                comp = evaluate(d309, mod, trial)
                row = {
                    "endpoint": endpoint,
                    "tag": tag,
                    "rho_g": float(value),
                    "source_region": region,
                    "lprior": comp["lprior"],
                    "llike": comp["llike"],
                    "lprob": comp["lprob"],
                    "gain_vs_candidate": float(comp["lprob"] - base["lprob"]) if comp["all_finite"] else math.nan,
                    "candidate_lprob": base["lprob"],
                    "all_finite": comp["all_finite"],
                    "error": comp["error"],
                }
                profile_rows.append(row)
                endpoint_rows.append(row)
            finite_rows = [row for row in endpoint_rows if row["all_finite"]]
            best_row = max(finite_rows, key=lambda row: float(row["lprob"]))
            best_vector = vector.copy()
            best_vector[idx] = float(best_row["rho_g"])
            bounds = d309.bounds_for(mod, len(names))
            rows, csummary = cloud(d309, mod, names, best_vector, float(best_row["lprob"]), bounds, endpoint, str(best_row["tag"]))
            cloud_rows.extend(rows)
            classification, reason, effect = classify(endpoint, base, endpoint_rows, csummary)
            result["endpoint_results"].append(
                {
                    "endpoint": endpoint,
                    "classification": classification,
                    "reason": reason,
                    "committee_effect": effect,
                    "candidate_json": rel(candidate_path),
                    "candidate_sha256": sha256(candidate_path),
                    "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                    "base_lprob": base["lprob"],
                    "base_lprior": base["lprior"],
                    "base_llike": base["llike"],
                    "d351_summary": summary,
                    "best_profile_tag": best_row["tag"],
                    "best_profile_rho_g": best_row["rho_g"],
                    "best_profile_lprob": best_row["lprob"],
                    "best_profile_gain": best_row["gain_vs_candidate"],
                    **csummary,
                }
            )
        classifications = {row["classification"] for row in result["endpoint_results"]}
        if all(cls == "appendix_j_rhog_official_region_frontier_nominated" for cls in classifications):
            verdict = "appendix_j_rhog_official_region_covariance_frontier_nominated"
        elif any("official_region" in cls for cls in classifications):
            verdict = "appendix_j_rhog_official_region_improves_but_partial"
        elif any(cls == "appendix_j_rhog_official_table_tension" for cls in classifications):
            verdict = "appendix_j_rhog_table_surface_tension"
        else:
            verdict = "appendix_j_rhog_partial_unclosed"
        result["overall_verdict"] = verdict
    except Exception as exc:  # noqa: BLE001
        result["overall_verdict"] = "appendix_j_rhog_runtime_blocked"
        result["errors"].append({"type": type(exc).__name__, "message": str(exc), "traceback_tail": traceback.format_exc().splitlines()[-20:]})
    finally:
        result["elapsed_seconds"] = time.time() - started
        write_outputs(result, profile_rows, cloud_rows)
        write_markdown(result, profile_rows)
        write_manifest()
    return 0 if not result["errors"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

