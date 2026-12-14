#!/usr/bin/env python3
"""D432 Appendix I source-table anchor closure.

This diagnostic compares the D353 Appendix I source-root candidate with
official Appendix I table mean/mode anchors. It is bounded pre-posterior
evidence only.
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

PLAN = ROOT / "docs/plans/bgs_d432_appendix_i_source_table_anchor_closure_plan_2026_07_05.md"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D353_CANDIDATE = BASE / "bgs_d353_appendix_ik_source_anchor_projection_preflight_2026_07_02/local_outputs/appendix_i_endogenous_qe_source_seed_published_named_roots_sigl_0p1_d353_source_anchor_candidate.json"

RESULT_JSON = RUN / "d432_appendix_i_source_table_anchor_result.json"
VARIANT_TSV = RUN / "d432_appendix_i_variant_evaluation.tsv"
CLOUD_TSV = RUN / "d432_appendix_i_local_cloud.tsv"
ROUTE_TSV = RUN / "d432_appendix_i_route_matrix.tsv"
MANIFEST_TSV = RUN / "d432_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d432_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d432.md"
NODE_CARD = NODE_DIR / "d432_node_appendix_i_source_table_anchor.md"

APPENDIX_I_SEED = "appendix_i_endogenous_qe_source_seed"
STEP_SCALE = 0.25
FINITE_RATE_PASS = 0.95
BEST_GAIN_SMALL = 0.10
SOURCE_TABLE = {
    "mean": {
        "sig_c": 1.006,
        "sig_l": 1.161,
        "phi_pi": 1.546,
        "phi_y": 0.176,
        "phi_dy": 0.170,
        "phi_sprd": 0.152,
        "phi_qeb": 0.925,
        "phi_qek": 0.976,
        "rho": 0.781,
        "LEV": 3.154,
        "theta": 0.940,
        "lamb_cbl": 0.137,
        "rho_g": 0.953,
        "rho_i": 0.749,
        "rho_z": 0.884,
        "rho_u": 0.845,
        "rho_lk": 0.857,
        "rho_cbl": 0.659,
        "rootb1": 0.987,
        "rootb2": 0.004,
        "rootk1": 0.980,
        "rootk2": 0.004,
        "sig_g": 0.262,
        "sig_z": 0.337,
        "sig_r": 0.098,
        "sig_i": 0.487,
        "sig_p": 0.108,
        "sig_w": 0.595,
        "sig_u": 0.605,
        "sig_lk": 0.502,
        "sig_cbl": 0.723,
        "sig_qe_b": 0.396,
        "sig_qe_k": 0.128,
    },
    "mode": {
        "sig_c": 1.033,
        "sig_l": 1.057,
        "phi_pi": 1.617,
        "phi_y": 0.156,
        "phi_dy": 0.221,
        "phi_sprd": 0.158,
        "phi_qeb": 0.941,
        "phi_qek": 0.981,
        "rho": 0.818,
        "LEV": 3.163,
        "theta": 0.946,
        "lamb_cbl": 0.060,
        "rho_g": 0.958,
        "rho_i": 0.740,
        "rho_z": 0.893,
        "rho_u": 0.817,
        "rho_lk": 0.902,
        "rho_cbl": 0.662,
        "rootb1": 0.989,
        "rootb2": 0.0,
        "rootk1": 0.985,
        "rootk2": 0.0,
        "sig_g": 0.245,
        "sig_z": 0.336,
        "sig_r": 0.088,
        "sig_i": 0.456,
        "sig_p": 0.105,
        "sig_w": 0.644,
        "sig_u": 0.808,
        "sig_lk": 0.681,
        "sig_cbl": 0.758,
        "sig_qe_b": 0.380,
        "sig_qe_k": 0.125,
    },
}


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
        dict(payload.get("screen", payload.get("summary", {}))),
    )


def evaluate(d309: Any, mod: Any, vector: np.ndarray) -> dict[str, Any]:
    return d309.evaluate_components(mod, vector)


def bounds_status(names: list[str], vector: np.ndarray, bounds: list[tuple[float, float]]) -> tuple[bool, str]:
    issues: list[str] = []
    for idx, name in enumerate(names):
        value = float(vector[idx])
        lower, upper = bounds[idx]
        if math.isfinite(lower) and value <= lower:
            issues.append(f"{name}_below_or_at_lower:{value:g}<={lower:g}")
        if math.isfinite(upper) and value >= upper:
            issues.append(f"{name}_above_or_at_upper:{value:g}>={upper:g}")
    return not issues, ";".join(issues)


def root_gap_ok(names: list[str], vector: np.ndarray) -> tuple[bool, str]:
    idx = {name: pos for pos, name in enumerate(names)}
    issues: list[str] = []
    for left, right in [("rootb1", "rootb2"), ("rootk1", "rootk2")]:
        if left in idx and right in idx:
            gap = abs(float(vector[idx[left]]) - float(vector[idx[right]]))
            if gap < 0.01:
                issues.append(f"{left}_{right}_gap_below_0.01:{gap:g}")
    return not issues, ";".join(issues)


def set_values(names: list[str], base: np.ndarray, values: dict[str, float]) -> tuple[np.ndarray, str]:
    vector = base.copy()
    idx = {name: pos for pos, name in enumerate(names)}
    applied: list[str] = []
    for name, value in values.items():
        if name in idx:
            vector[idx[name]] = float(value)
            applied.append(f"{name}={value:g}")
    return vector, ";".join(applied)


def build_variants(names: list[str], base: np.ndarray) -> list[dict[str, Any]]:
    groups = {
        "cbl_qe_sensitive": ["sig_cbl", "sig_qe_b", "sig_qe_k", "lamb_cbl", "rho_cbl", "phi_qeb", "phi_qek", "rootb1", "rootb2", "rootk1", "rootk2"],
        "endogenous_qe_rule": ["phi_qeb", "phi_qek", "rootb1", "rootb2", "rootk1", "rootk2"],
        "shock_scales": ["sig_cbl", "sig_qe_b", "sig_qe_k"],
        "persistence_core": ["rho_g", "rho_i", "rho_z", "rho_u", "rho_lk", "rho_cbl"],
        "financial_core": ["LEV", "theta", "lamb_cbl"],
    }
    variants: list[dict[str, Any]] = [
        {"variant": "d353_source_root_candidate", "anchor": "d353", "family": "baseline", "values": {}, "reason": "D353 best source-root candidate"},
    ]
    for anchor in ["mean", "mode"]:
        table = SOURCE_TABLE[anchor]
        variants.append({"variant": f"official_table_{anchor}_selected_all", "anchor": anchor, "family": "selected_all", "values": table, "reason": f"official Appendix I posterior {anchor} selected anchors"})
        for family, members in groups.items():
            values = {name: table[name] for name in members if name in table}
            variants.append({"variant": f"official_table_{anchor}_{family}", "anchor": anchor, "family": family, "values": values, "reason": f"official Appendix I posterior {anchor} anchors for {family}"})
    built = []
    for item in variants:
        vector, applied = set_values(names, base, item["values"])
        copied = dict(item)
        copied["vector"] = vector
        copied["applied_values"] = applied
        built.append(copied)
    return built


def local_cloud(d309: Any, mod: Any, names: list[str], vector: np.ndarray, base_lprob: float, bounds: list[tuple[float, float]], variant: str) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    finite_count = 0
    improve_count = 0
    best_gain = -math.inf
    worst_gain = math.inf
    top: list[tuple[str, str, float]] = []
    for idx, name in enumerate(names):
        lower, upper = bounds[idx]
        step = d309.local_step(float(vector[idx]), lower, upper) * STEP_SCALE
        for direction, sign in [("minus", -1), ("plus", 1)]:
            trial, trial_value, move_status = d309.clipped_perturb(vector, idx, sign, step, lower, upper)
            comp = evaluate(d309, mod, trial)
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
                    "variant": variant,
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
    total = len(names) * 2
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


def classify(variant_rows: list[dict[str, Any]]) -> tuple[str, str, str]:
    finite_rows = [row for row in variant_rows if row.get("all_finite")]
    if not finite_rows:
        return (
            "appendix_i_source_table_anchor_surface_rejected",
            "No source-table anchored variant has finite lprior/llike/lprob.",
            "Appendix I remains blocked before posterior/output reconstruction.",
        )
    official_finite = [row for row in finite_rows if row["anchor"] in {"mean", "mode"}]
    official_full = [row for row in official_finite if row["family"] == "selected_all"]
    best_cloud = max((float(row.get("cloud_best_gain", math.nan)) for row in official_finite if row.get("cloud_ran")), default=math.nan)
    best_finite_rate = max((float(row.get("cloud_finite_rate", 0.0)) for row in official_finite if row.get("cloud_ran")), default=0.0)
    if official_full and best_finite_rate >= FINITE_RATE_PASS and math.isfinite(best_cloud) and best_cloud <= BEST_GAIN_SMALL:
        return (
            "appendix_i_source_table_anchor_covariance_frontier_nominated",
            "Official mean/mode table anchors replay finite and local cloud pressure is small.",
            "A bounded covariance/posterior-output plan may be justified next, with same-object nonclaims preserved.",
        )
    if official_finite:
        return (
            "appendix_i_source_table_anchor_partial_posterior_output_blocked",
            "Official table anchors replay finite, but local diagnostics still show material improvement pressure or partial-source tension.",
            "Appendix I remains constructible but posterior/output blocked; next work must target the named active directions.",
        )
    return (
        "appendix_i_source_table_anchor_surface_rejected",
        "Only the D353 baseline replay is finite; official table anchored variants are rejected or outside guards.",
        "Appendix I route becomes a stronger public/package-local surface blocker.",
    )


def write_markdown(verdict: str, route_reason: str, route_effect: str, rows: list[dict[str, Any]]) -> None:
    finite_count = sum(1 for row in rows if row.get("all_finite"))
    official_finite = sum(1 for row in rows if row.get("all_finite") and row.get("anchor") in {"mean", "mode"})
    best = sorted(
        [row for row in rows if row.get("all_finite")],
        key=lambda row: float(row.get("lprob_delta_vs_d353", -math.inf)),
        reverse=True,
    )[:5]
    best_lines = "\n".join(
        f"- `{row['variant']}`: lprob `{row.get('lprob')}`, delta vs D353 `{row.get('lprob_delta_vs_d353')}`, cloud best gain `{row.get('cloud_best_gain')}`, top `{row.get('cloud_top_improving')}`."
        for row in best
    )
    PHASE_RESULT.write_text(
        f"""# D432 Phase Result: Appendix I Source-Table Anchor Closure

Date: 2026-07-05 HKT

Verdict: `{verdict}`

D432 compares the D353 Appendix I source-root candidate with official Appendix
I table mean/mode anchors for endogenous-QE and CBL/QE-sensitive parameters.
It does not run posterior sampling, covariance construction, counterfactuals,
or Appendix I table/figure output reconstruction.

## Result

{route_reason}

Committee effect: {route_effect}

Finite variants: `{finite_count}/{len(rows)}`. Official mean/mode finite
variants: `{official_finite}`.

## Best Finite Variants

{best_lines}

## Nonclaims

No Appendix I posterior mode, covariance matrix, MCMC convergence, Tables
I.2--I.3 replication, Figures I.9--I.10 replication, paper-error claim, final
BGS truth claim, or overall committee-submission completion is certified.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D432 Appendix I

Verdict: `{verdict}`.

D432 tested whether the public/package-local Appendix I surface tolerates the
official Appendix I table anchors. {route_reason} The phase is still below
posterior and output replication.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D432 Node: Appendix I Source-Table Anchor

Status: `{verdict}`

Boundary: source-table finite replay and local diagnostics only. No posterior,
no covariance, no MCMC, no Tables I.2--I.3, and no Figures I.9--I.10.
""",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in [RUN, NODE_DIR, RUN / "mplconfig", RUN / "numba_cache"]:
        path.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    result: dict[str, Any] = {
        "phase": "D432",
        "objective": "Appendix I source-table anchor closure",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "source_table": SOURCE_TABLE,
        "nonclaims": [
            "no_mcmc",
            "no_covariance_matrix",
            "no_posterior_mode",
            "no_appendix_i_table_figure_replication",
        ],
    }
    required = [PLAN, D309_SCRIPT, D353_CANDIDATE]
    missing = [path for path in required if not path.exists()]
    if missing:
        result.update({"verdict": "D432_APPENDIX_I_SOURCE_TABLE_ANCHOR_BLOCKED", "missing": [rel(path) for path in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        return 1

    variant_rows: list[dict[str, Any]] = []
    cloud_rows: list[dict[str, Any]] = []
    try:
        d309 = load_module(D309_SCRIPT, "d432_d309")
        seed = seed_for(d309)
        mod, loaded = d309.setup_model(seed)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        candidate_names, candidate_vector, candidate_screen = load_candidate(D353_CANDIDATE)
        if prior_names != candidate_names:
            raise RuntimeError(f"parameter name mismatch: d309={len(prior_names)} candidate={len(candidate_names)}")
        bounds = d309.bounds_for(mod, len(prior_names))
        base = evaluate(d309, mod, candidate_vector)
        base_lprob = float(base["lprob"]) if base["all_finite"] else math.nan
        variants = build_variants(prior_names, candidate_vector)
        for item in variants:
            vector = item["vector"]
            bound_ok, bound_issues = bounds_status(prior_names, vector, bounds)
            gap_ok, gap_issues = root_gap_ok(prior_names, vector)
            comp = evaluate(d309, mod, vector) if bound_ok and gap_ok else {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": f"guard_rejected:{bound_issues};{gap_issues}"}
            row = {
                "variant": item["variant"],
                "anchor": item["anchor"],
                "family": item["family"],
                "reason": item["reason"],
                "applied_values": item["applied_values"],
                "bound_ok": bound_ok,
                "bound_issues": bound_issues,
                "root_gap_ok": gap_ok,
                "root_gap_issues": gap_issues,
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                "lprior": comp["lprior"],
                "llike": comp["llike"],
                "lprob": comp["lprob"],
                "all_finite": comp["all_finite"],
                "error": comp["error"],
                "lprob_delta_vs_d353": float(comp["lprob"] - base_lprob) if comp["all_finite"] and math.isfinite(base_lprob) else math.nan,
                "cloud_ran": False,
            }
            if comp["all_finite"]:
                rows, cloud_summary = local_cloud(d309, mod, prior_names, vector, float(comp["lprob"]), bounds, item["variant"])
                cloud_rows.extend(rows)
                row.update(cloud_summary)
                row["cloud_ran"] = True
            variant_rows.append(row)
        verdict, route_reason, route_effect = classify(variant_rows)
        route_rows = [
            {
                "appendix": "I",
                "verdict": verdict,
                "reason": route_reason,
                "committee_effect": route_effect,
                "nonclaim": "not posterior mode, covariance, MCMC, Tables I.2-I.3, or Figures I.9-I.10",
                "next_action": "use D432 classification to choose bounded covariance route or blocker integration",
            }
        ]
        write_tsv(
            VARIANT_TSV,
            variant_rows,
            [
                "variant",
                "anchor",
                "family",
                "reason",
                "applied_values",
                "bound_ok",
                "bound_issues",
                "root_gap_ok",
                "root_gap_issues",
                "loaded_rows",
                "lprior",
                "llike",
                "lprob",
                "all_finite",
                "lprob_delta_vs_d353",
                "cloud_ran",
                "cloud_total",
                "cloud_finite",
                "cloud_finite_rate",
                "cloud_improve_count",
                "cloud_improve_rate",
                "cloud_best_gain",
                "cloud_worst_gain",
                "cloud_top_improving",
                "error",
            ],
        )
        write_tsv(
            CLOUD_TSV,
            cloud_rows,
            [
                "variant",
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
        write_tsv(ROUTE_TSV, route_rows, ["appendix", "verdict", "reason", "committee_effect", "nonclaim", "next_action"])
        write_markdown(verdict, route_reason, route_effect, variant_rows)
        result.update(
            {
                "verdict": verdict,
                "route_reason": route_reason,
                "route_effect": route_effect,
                "candidate": rel(D353_CANDIDATE),
                "candidate_sha256": sha256(D353_CANDIDATE),
                "candidate_screen": candidate_screen,
                "base_replay": base,
                "variant_rows": variant_rows,
                "elapsed_seconds": time.time() - started,
                "artifacts": {
                    "variant_table": rel(VARIANT_TSV),
                    "cloud_table": rel(CLOUD_TSV),
                    "route_table": rel(ROUTE_TSV),
                    "phase_result": rel(PHASE_RESULT),
                },
            }
        )
    except Exception as exc:  # noqa: BLE001
        verdict = "appendix_i_source_table_anchor_runtime_blocked"
        result.update(
            {
                "verdict": verdict,
                "error": f"{type(exc).__name__}: {exc}",
                "traceback_tail": traceback.format_exc().splitlines()[-80:],
                "elapsed_seconds": time.time() - started,
            }
        )
        write_markdown(verdict, result["error"], "Runtime/setup blocker; no Appendix I promotion.", variant_rows)

    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    manifest_rows = []
    for path in [RESULT_JSON, VARIANT_TSV, CLOUD_TSV, ROUTE_TSV, PHASE_RESULT, SENIOR_READOUT, NODE_CARD]:
        manifest_rows.append({"artifact": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else ""})
    write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "exists", "sha256"])
    print(json.dumps({"verdict": result["verdict"], "variant_table": rel(VARIANT_TSV), "route": rel(ROUTE_TSV)}, indent=2))
    return 0 if not str(result["verdict"]).endswith("_runtime_blocked") else 1


if __name__ == "__main__":
    raise SystemExit(main())
