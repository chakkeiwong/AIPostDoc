#!/usr/bin/env python3
"""D374 Appendix K source-block geometry audit."""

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

PLAN = ROOT / "docs/plans/bgs_d374_appendix_k_source_block_geometry_audit_plan_2026_07_03.md"
D372_SCRIPT = BASE / "bgs_d372_appendix_k_source_model_identification_replay_2026_07_03/run/d372_appendix_k_source_model_identification_replay.py"
D372_PROFILE = BASE / "bgs_d372_appendix_k_source_model_identification_replay_2026_07_03/run/d372_parameter_profile_summary.tsv"
D372_RESULT = BASE / "bgs_d372_appendix_k_source_model_identification_replay_2026_07_03/run/d372_appendix_k_source_model_identification_replay_result.json"

RESULT_JSON = RUN / "d374_appendix_k_source_block_geometry_audit_result.json"
BASELINE_TSV = RUN / "d374_baseline.tsv"
BLOCK_TSV = RUN / "d374_block_profile.tsv"
ROOT_TSV = RUN / "d374_root_transform_profile.tsv"
HYPOTHESIS_TSV = RUN / "d374_hypothesis_nodes.tsv"
ROUTE_TSV = RUN / "d374_route_matrix.tsv"
MANIFEST_TSV = RUN / "d374_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d374_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d374.md"
NODE_CARD = NODE_DIR / "d374_node_appendix_k_source_block_geometry_audit.md"

MULTIPLIERS = [-2.0, -1.0, -0.5, 0.5, 1.0, 2.0]
ROOT_MULTIPLIERS = [-2.0, -1.0, 1.0, 2.0]
SUPPORT_EPS = 1e-9

BLOCKS = [
    {
        "block": "flat_financial_cbl",
        "role": "CBL effect, leverage, portfolio adjustment, and CBL persistence",
        "parameters": ["lamb_cbl", "LEV", "rho_cbl", "pac"],
        "source_basis": "D372 flat/comparable financial-CBL profile and CBL/YAML anchors",
    },
    {
        "block": "flat_measurement_trend",
        "role": "measurement means and discount/growth transform",
        "parameters": ["tpr_beta", "mean_l", "mean_Pi"],
        "source_basis": "D372 flat/comparable measurement profile",
    },
    {
        "block": "flat_nominal_investment",
        "role": "price indexation and investment/utilization elasticity",
        "parameters": ["i_p", "psi"],
        "source_basis": "D372 flat/comparable nominal-investment profile",
    },
    {
        "block": "flat_shock_scale",
        "role": "shock-scale directions with local comparability",
        "parameters": ["sig_l", "sig_r", "sig_z"],
        "source_basis": "D372 flat/comparable shock-scale profile",
    },
    {
        "block": "sharp_markup_nominal",
        "role": "wage/price markup MA and price stickiness",
        "parameters": ["mu_w", "mu_p", "zeta_p"],
        "source_basis": "D372 locally sharp nominal markup profile",
    },
    {
        "block": "sharp_banker_technology",
        "role": "banker survival and technology persistence",
        "parameters": ["theta", "rho_z"],
        "source_basis": "D372 locally sharp theta/rho_z profile",
    },
    {
        "block": "mixed_consumption_labor_curvature",
        "role": "consumption and labor curvature/shock scale",
        "parameters": ["sig_c", "sig_l"],
        "source_basis": "D372 mixed sig_c and flat sig_l profile",
    },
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


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, check=False, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return proc.stdout.strip() or "UNKNOWN"


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def safe_float(value: Any, default: float = math.nan) -> float:
    try:
        if value in {None, ""}:
            return default
        return float(value)
    except (TypeError, ValueError):
        return default


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def clip_to_bounds(value: float, lower: float, upper: float) -> float:
    out = value
    if math.isfinite(lower):
        out = max(out, lower + SUPPORT_EPS)
    if math.isfinite(upper):
        out = min(out, upper - SUPPORT_EPS)
    return out


def profile_step_by_parameter(profile_rows: list[dict[str, str]]) -> dict[str, float]:
    steps: dict[str, list[float]] = {}
    for row in profile_rows:
        parameter = row["parameter"]
        span = abs(safe_float(row.get("max_gain_vs_d361_lprob"), 0.0) - safe_float(row.get("min_gain_vs_d361_lprob"), 0.0))
        # Use D372 gain span only to damp very sharp dimensions; actual step sizes
        # are recomputed from bounds below.
        steps.setdefault(parameter, []).append(span)
    return {name: float(np.mean(vals)) for name, vals in steps.items()}


def local_step(value: float, lower: float, upper: float, sharpness_span: float) -> float:
    if math.isfinite(lower) and math.isfinite(upper) and upper > lower:
        step = min(0.015 * (upper - lower), 0.20 * max(abs(value), 0.05))
    else:
        step = 0.04 * max(abs(value), 0.05)
    if math.isfinite(sharpness_span) and sharpness_span > 10.0:
        step *= 0.35
    return max(step, 1e-6)


def evaluate_trial(d372: Any, mod: Any, names: list[str], vector: np.ndarray, base: dict[str, Any]) -> dict[str, Any]:
    guard_ok, guard_issues = d372.source_guard(names, vector)
    comp = d372.evaluate(mod, vector) if guard_ok else {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": f"source_guard:{guard_issues}"}
    return {
        "source_guard_ok": guard_ok,
        "source_guard_issues": guard_issues,
        "lprior": comp["lprior"],
        "llike": comp["llike"],
        "lprob": comp["lprob"],
        "gain_vs_d361_lprior": comp["lprior"] - base["lprior"] if comp["all_finite"] else math.nan,
        "gain_vs_d361_llike": comp["llike"] - base["llike"] if comp["all_finite"] else math.nan,
        "gain_vs_d361_lprob": comp["lprob"] - base["lprob"] if comp["all_finite"] else math.nan,
        "all_finite": comp["all_finite"],
        "error": comp.get("error", ""),
    }


def profile_blocks(d372: Any, mod: Any, names: list[str], center: np.ndarray, base: dict[str, Any], profile_rows: list[dict[str, str]]) -> list[dict[str, Any]]:
    bounds = d372.bounds_for(mod, len(names))
    sharpness = profile_step_by_parameter(profile_rows)
    rows: list[dict[str, Any]] = []
    for block in BLOCKS:
        idxs = [names.index(name) for name in block["parameters"] if name in names]
        step_by_idx = {}
        for idx in idxs:
            lower, upper = bounds[idx]
            name = names[idx]
            step_by_idx[idx] = local_step(float(center[idx]), lower, upper, sharpness.get(name, 0.0))
        for direction in ["plus", "minus"]:
            sign = 1.0 if direction == "plus" else -1.0
            for multiplier in MULTIPLIERS:
                vector = center.copy()
                moved = []
                for idx in idxs:
                    lower, upper = bounds[idx]
                    before = float(vector[idx])
                    after = clip_to_bounds(before + sign * abs(multiplier) * step_by_idx[idx], lower, upper)
                    vector[idx] = after
                    moved.append(f"{names[idx]}:{before:.6g}->{after:.6g}")
                comp = evaluate_trial(d372, mod, names, vector, base)
                rows.append(
                    {
                        "block": block["block"],
                        "role": block["role"],
                        "source_basis": block["source_basis"],
                        "parameters": ";".join(block["parameters"]),
                        "direction": direction,
                        "multiplier": multiplier,
                        "moved": ";".join(moved),
                        **comp,
                    }
                )
    return rows


def root_transform_profiles(d372: Any, mod: Any, names: list[str], center: np.ndarray, base: dict[str, Any]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    specs = [
        ("bond_qe_roots", "rootb1", "rootb2", 0.00016),
        ("capital_qe_roots", "rootk1", "rootk2", 0.00008),
    ]
    for block, a, b, step in specs:
        ia = names.index(a)
        ib = names.index(b)
        for coordinate in ["sum_preserving_gap", "gap_widen", "gap_narrow"]:
            for multiplier in ROOT_MULTIPLIERS:
                vector = center.copy()
                if coordinate == "sum_preserving_gap":
                    vector[ia] += multiplier * step
                    vector[ib] += multiplier * step
                elif coordinate == "gap_widen":
                    vector[ia] += abs(multiplier) * step / 2.0
                    vector[ib] -= abs(multiplier) * step / 2.0
                else:
                    vector[ia] -= abs(multiplier) * step / 2.0
                    vector[ib] += abs(multiplier) * step / 2.0
                comp = evaluate_trial(d372, mod, names, vector, base)
                rows.append(
                    {
                        "block": block,
                        "root_a": a,
                        "root_b": b,
                        "coordinate": coordinate,
                        "multiplier": multiplier,
                        "root_a_value": float(vector[ia]),
                        "root_b_value": float(vector[ib]),
                        "root_gap": abs(float(vector[ia] - vector[ib])),
                        **comp,
                    }
                )
    return rows


def summarize_block_rows(block_rows: list[dict[str, Any]], root_rows: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], dict[str, str]]:
    hypotheses: list[dict[str, Any]] = []
    for block in BLOCKS:
        rows = [row for row in block_rows if row["block"] == block["block"]]
        gains = [safe_float(row["gain_vs_d361_lprob"]) for row in rows if bool(row["all_finite"])]
        finite_rate = len(gains) / max(1, len(rows))
        comparable = sum(1 for gain in gains if gain >= -1.0)
        flat = sum(1 for gain in gains if abs(gain) <= 0.5)
        best = max(gains) if gains else math.nan
        worst = min(gains) if gains else math.nan
        if finite_rate < 0.75:
            node = "support_or_coordinate_blocker"
            next_action = "inspect support/source bounds before runtime"
        elif comparable >= 4 or flat >= 3:
            node = "weak_or_flat_source_block"
            next_action = "source/model identification audit and possible prior/observable contract check"
        elif best < -2.0:
            node = "locally_sharp_source_block"
            next_action = "keep fixed or use tight local-mode discipline before sampler"
        else:
            node = "mixed_curvature_source_block"
            next_action = "targeted local profile refinement"
        hypotheses.append(
            {
                "node_id": f"D374-{block['block']}",
                "block": block["block"],
                "parameters": ";".join(block["parameters"]),
                "node_class": node,
                "finite_rate": finite_rate,
                "best_gain_vs_d361_lprob": best,
                "worst_gain_vs_d361_lprob": worst,
                "comparable_points_gain_ge_minus1": comparable,
                "flat_points_abs_gain_le_0_5": flat,
                "source_basis": block["source_basis"],
                "next_action": next_action,
                "nonclaim": "diagnostic source-block node only",
            }
        )
    for root_block in sorted(set(row["block"] for row in root_rows)):
        rows = [row for row in root_rows if row["block"] == root_block]
        by_coordinate = {}
        for row in rows:
            by_coordinate.setdefault(row["coordinate"], []).append(row)
        coordinate_summary = []
        for coord, coord_rows in sorted(by_coordinate.items()):
            gains = [safe_float(row["gain_vs_d361_lprob"]) for row in coord_rows if bool(row["all_finite"])]
            coordinate_summary.append(f"{coord}:finite={len(gains)}/{len(coord_rows)},best={max(gains) if gains else math.nan:.6g}")
        hypotheses.append(
            {
                "node_id": f"D374-{root_block}",
                "block": root_block,
                "parameters": "root pair",
                "node_class": "root_sum_gap_coordinate_node",
                "finite_rate": sum(1 for row in rows if bool(row["all_finite"])) / max(1, len(rows)),
                "best_gain_vs_d361_lprob": max([safe_float(row["gain_vs_d361_lprob"]) for row in rows if bool(row["all_finite"])] or [math.nan]),
                "worst_gain_vs_d361_lprob": min([safe_float(row["gain_vs_d361_lprob"]) for row in rows if bool(row["all_finite"])] or [math.nan]),
                "comparable_points_gain_ge_minus1": sum(1 for row in rows if bool(row["all_finite"]) and safe_float(row["gain_vs_d361_lprob"]) >= -1.0),
                "flat_points_abs_gain_le_0_5": sum(1 for row in rows if bool(row["all_finite"]) and abs(safe_float(row["gain_vs_d361_lprob"])) <= 0.5),
                "source_basis": "; ".join(coordinate_summary),
                "next_action": "use sum/gap transformed root handling; avoid independent raw-root moves",
                "nonclaim": "root coordinate diagnostic only",
            }
        )
    flat_nodes = sum(1 for row in hypotheses if row["node_class"] == "weak_or_flat_source_block")
    sharp_nodes = sum(1 for row in hypotheses if row["node_class"] == "locally_sharp_source_block")
    root_nodes = sum(1 for row in hypotheses if row["node_class"] == "root_sum_gap_coordinate_node")
    route = {
        "route": "appendix_k_blockwise_source_geometry_nodes_ready",
        "status": "d375_targeted_source_model_or_mode_refinement_next",
        "evidence": f"flat_nodes={flat_nodes}; sharp_nodes={sharp_nodes}; root_nodes={root_nodes}; total_nodes={len(hypotheses)}",
        "next_action": "Patch D375 to prioritize weak/flat source blocks and transformed root handling before any new posterior sampler.",
        "nonclaim": "D374 nodes do not certify posterior convergence or Appendix K replication.",
    }
    return hypotheses, route


def write_markdown(route: dict[str, str], hypotheses: list[dict[str, Any]]) -> None:
    PHASE_RESULT.write_text(
        "# D374 Phase Result: Appendix K Source-Block Geometry Audit\n\n"
        "Date: 2026-07-03 HKT\n\n"
        "Verdict: `D374_APPENDIX_K_SOURCE_BLOCK_GEOMETRY_NODES_READY`\n\n"
        "D374 profiled named source blocks around the D361 Appendix K candidate "
        "and tested QE root sum/gap moves. It is a bounded source-block "
        "diagnostic, not a posterior run.\n\n"
        "## Route Decision\n\n"
        f"- Route: `{route['route']}`\n"
        f"- Status: `{route['status']}`\n"
        f"- Evidence: {route['evidence']}\n"
        f"- Next action: {route['next_action']}\n\n"
        "## Hypothesis Nodes\n\n"
        + "\n".join(
            f"- `{row['node_id']}`: `{row['node_class']}` for `{row['block']}`; "
            f"best gain `{row['best_gain_vs_d361_lprob']}`, comparable points `{row['comparable_points_gain_ge_minus1']}`; "
            f"next `{row['next_action']}`"
            for row in hypotheses
        )
        + "\n\n## Nonclaims\n\n"
        "No posterior convergence, Appendix K same-object replication, final BGS "
        "truth, or paper-error claim.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "# Senior-PI Readout D374\n\n"
        "Verdict: `D374_APPENDIX_K_SOURCE_BLOCK_GEOMETRY_NODES_READY`.\n\n"
        f"{route['evidence']}\n\n"
        f"Next: {route['next_action']}\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D374 Node: Appendix K Source-Block Geometry Audit\n\n"
        f"Route: `{route['route']}`.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in (RUN, LOCAL, NODE_DIR, Path(os.environ["MPLCONFIGDIR"]), Path(os.environ["NUMBA_CACHE_DIR"])):
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D374",
        "objective": "Appendix K source-block geometry audit",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": ["no_mcmc", "no_posterior_convergence", "no_appendix_k_replication", "no_final_bgs_truth"],
    }
    try:
        required = [PLAN, D372_SCRIPT, D372_PROFILE, D372_RESULT]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            raise RuntimeError(f"missing required artifacts: {missing}")
        d372_result = json.loads(D372_RESULT.read_text(encoding="utf-8"))
        if d372_result.get("route", {}).get("status") != "ridge_supported_report_and_source_audit_next":
            raise RuntimeError("D372 route is not the expected source-audit-next status")
        d372 = load_module(D372_SCRIPT, "d374_d372")
        d372.RUN = RUN
        names, center = d372.load_candidate()
        mod, loaded = d372.setup_appendix_k_model()
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if prior_names != names:
            raise RuntimeError("model/candidate parameter names mismatch")
        base_guard_ok, base_guard_issues = d372.source_guard(names, center)
        base = d372.evaluate(mod, center) if base_guard_ok else {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": f"source_guard:{base_guard_issues}"}
        baseline = {
            "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
            "source_guard_ok": base_guard_ok,
            "source_guard_issues": base_guard_issues,
            "lprior": base["lprior"],
            "llike": base["llike"],
            "lprob": base["lprob"],
            "all_finite": base["all_finite"],
        }
        write_tsv(BASELINE_TSV, [baseline], list(baseline.keys()))
        if not base["all_finite"]:
            raise RuntimeError(f"D361 baseline is not finite: {base.get('error', '')}")
        profile_rows = read_tsv(D372_PROFILE)
        block_rows = profile_blocks(d372, mod, names, center, base, profile_rows)
        root_rows = root_transform_profiles(d372, mod, names, center, base)
        hypotheses, route = summarize_block_rows(block_rows, root_rows)
        write_tsv(BLOCK_TSV, block_rows, list(block_rows[0].keys()))
        write_tsv(ROOT_TSV, root_rows, list(root_rows[0].keys()))
        write_tsv(HYPOTHESIS_TSV, hypotheses, list(hypotheses[0].keys()))
        write_tsv(ROUTE_TSV, [{**route, "phase": "D374"}], ["phase", "route", "status", "evidence", "next_action", "nonclaim"])
        write_markdown(route, hypotheses)
        result.update(
            {
                "verdict": "D374_APPENDIX_K_SOURCE_BLOCK_GEOMETRY_NODES_READY",
                "elapsed_seconds": time.time() - started,
                "baseline": baseline,
                "route": route,
                "artifacts": {
                    "baseline": rel(BASELINE_TSV),
                    "block_profile": rel(BLOCK_TSV),
                    "root_profile": rel(ROOT_TSV),
                    "hypothesis_nodes": rel(HYPOTHESIS_TSV),
                    "route": rel(ROUTE_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "senior_readout": rel(SENIOR_READOUT),
                },
            }
        )
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D374_APPENDIX_K_SOURCE_BLOCK_GEOMETRY_AUDIT_BLOCKED",
                "elapsed_seconds": time.time() - started,
                "error": f"{type(exc).__name__}: {exc}",
                "traceback_tail": traceback.format_exc().splitlines()[-24:],
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2
    manifest_rows = []
    for kind, path in [
        ("plan", PLAN),
        ("script", Path(__file__).resolve()),
        ("baseline", BASELINE_TSV),
        ("block_profile", BLOCK_TSV),
        ("root_profile", ROOT_TSV),
        ("hypothesis_nodes", HYPOTHESIS_TSV),
        ("route", ROUTE_TSV),
        ("phase_result", PHASE_RESULT),
        ("senior_readout", SENIOR_READOUT),
        ("node_card", NODE_CARD),
        ("result_json", RESULT_JSON),
    ]:
        if path.exists():
            manifest_rows.append({"artifact": kind, "path": rel(path), "sha256": sha256(path)})
    write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "path", "sha256"])
    result["artifact_manifest"] = rel(MANIFEST_TSV)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

