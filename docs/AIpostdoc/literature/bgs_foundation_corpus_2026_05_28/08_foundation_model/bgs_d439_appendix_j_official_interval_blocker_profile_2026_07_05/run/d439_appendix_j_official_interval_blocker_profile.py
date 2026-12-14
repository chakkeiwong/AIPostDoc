#!/usr/bin/env python3
"""D439 Appendix J official interval blocker profile."""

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

PLAN = ROOT / "docs/plans/bgs_d439_appendix_j_official_interval_blocker_profile_plan_2026_07_05.md"
D438_SCRIPT = BASE / "bgs_d438_appendix_j_official_table_mode_replay_2026_07_05/run/d438_appendix_j_official_table_mode_replay.py"
D438_RESULT = BASE / "bgs_d438_appendix_j_official_table_mode_replay_2026_07_05/run/d438_appendix_j_official_table_mode_replay_result.json"
D437_SCRIPT = BASE / "bgs_d437_appendix_j_official_rhog_covariance_frontier_preflight_2026_07_05/run/d437_appendix_j_official_rhog_covariance_frontier_preflight.py"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
OFFICIAL_TEXT = BASE / "bgs_d264_official_res_pdf_source_integrity_and_runtime_report_patch_2026_06_30/run/official_res_appendix_boehl24_text.txt"

J_CANDIDATES = {
    "appendix_j_strict_1983q1_2008q2": BASE
    / "bgs_d351_appendix_j_late_stage_cloud_closure_2026_07_02/local_outputs/appendix_j_strict_1983q1_2008q2_d347_constrained_d349_constrained_source_candidate.json",
    "appendix_j_strict_1983q1_2008q3": BASE
    / "bgs_d351_appendix_j_late_stage_cloud_closure_2026_07_02/local_outputs/appendix_j_strict_1983q1_2008q3_d347_constrained_d349_constrained_source_candidate.json",
}

RESULT_JSON = RUN / "d439_appendix_j_official_interval_blocker_profile_result.json"
INTERVAL_MAP_TSV = RUN / "d439_official_interval_map.tsv"
PROFILE_TSV = RUN / "d439_appendix_j_interval_profiles.tsv"
REPAIR_TSV = RUN / "d439_appendix_j_repair_replay.tsv"
DIAG_TSV = RUN / "d439_appendix_j_post_repair_diagonal.tsv"
PROPOSAL_TSV = RUN / "d439_appendix_j_post_repair_proposal.tsv"
ROUTE_TSV = RUN / "d439_appendix_j_route_matrix.tsv"
MANIFEST_TSV = RUN / "d439_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d439_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d439.md"
NODE_CARD = NODE_DIR / "d439_node_appendix_j_interval_profile.md"

# mode, mean, p5, p95 from official Appendix Tables J.4--J.5.
INTERVALS = {
    "pac": {"mean": 0.350, "mode": 0.101, "p5": 0.044, "p95": 0.256, "source": "Table J.4", "line": "1591", "symbol": "kappa"},
    "mean_term_spread": {"mean": 0.503, "mode": 0.406, "p5": 0.351, "p95": 0.647, "source": "Table J.4", "line": "1594", "symbol": "termspread"},
    "sig_i": {"mean": 0.616, "mode": 0.612, "p5": 0.474, "p95": 0.727, "source": "Table J.5", "line": "1623", "symbol": "sigma_i"},
    "rho_z": {"mean": 0.916, "mode": 0.927, "p5": 0.870, "p95": 0.960, "source": "Table J.5", "line": "1612", "symbol": "rho_z"},
    "phi_pi": {"mean": 1.906, "mode": 1.979, "p5": 1.398, "p95": 2.345, "source": "Table J.4", "line": "1585", "symbol": "phi_pi"},
    "sig_w": {"mean": 0.391, "mode": 0.390, "p5": 0.267, "p95": 0.491, "source": "Table J.5", "line": "1625", "symbol": "sigma_w"},
    "trend": {"mean": 0.455, "mode": 0.446, "p5": 0.416, "p95": 0.507, "source": "Table J.4", "line": "1596", "symbol": "gamma"},
    "rho_gz": {"mean": 0.368, "mode": 0.375, "p5": 0.239, "p95": 0.518, "source": "Table J.5", "line": "1619", "symbol": "rho_gz"},
    "h": {"mean": 0.691, "mode": 0.745, "p5": 0.606, "p95": 0.769, "source": "Table J.4", "line": "1576", "symbol": "h"},
    "alpha": {"mean": 0.207, "mode": 0.195, "p5": 0.190, "p95": 0.227, "source": "Table J.4", "line": "1580", "symbol": "alpha"},
    "rho_g": {"mean": 0.967, "mode": 0.976, "p5": 0.946, "p95": 0.991, "source": "Table J.5", "line": "1610", "symbol": "rho_g"},
}

WATCHED = {
    "appendix_j_strict_1983q1_2008q2": ["pac"],
    "appendix_j_strict_1983q1_2008q3": ["mean_term_spread", "sig_i", "rho_z", "phi_pi", "sig_w", "trend", "rho_gz", "h", "alpha", "rho_g"],
}

RESOLVE_GAIN_TOL = 0.5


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


def load_candidate(path: Path) -> tuple[list[str], np.ndarray]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    return [str(name) for name in payload["parameter_names"]], np.asarray(payload["candidate_vector"], dtype=float)


def seed_for(d309: Any, seed_name: str) -> dict[str, Any]:
    for seed in d309.SEEDS:
        if seed["seed"] == seed_name:
            return seed
    raise KeyError(seed_name)


def d438_best_vector(d438: Any, names: list[str], raw: np.ndarray) -> np.ndarray:
    mode_names = d438.selected_mode_names(names, "all_printed_modes_without_constants")
    return d438.vector_with_modes(names, raw, mode_names)


def profile_values(center: float, meta: dict[str, Any]) -> list[tuple[str, float]]:
    candidates = [
        ("official_5pct", float(meta["p5"])),
        ("official_mean", float(meta["mean"])),
        ("official_mode", float(meta["mode"])),
        ("official_95pct", float(meta["p95"])),
    ]
    span = max(abs(float(meta["p95"]) - float(meta["p5"])), 1e-6)
    for frac in [-0.10, -0.05, 0.05, 0.10]:
        val = min(float(meta["p95"]), max(float(meta["p5"]), center + frac * span))
        candidates.append((f"local_{frac:+.2f}_span", val))
    dedup: list[tuple[str, float]] = []
    seen = set()
    for label, value in candidates:
        key = round(value, 10)
        if key not in seen:
            dedup.append((label, value))
            seen.add(key)
    return dedup


def write_markdown(result: dict[str, Any]) -> None:
    lines = []
    for row in result["endpoint_results"]:
        lines.append(
            f"- `{row['endpoint']}`: `{row['classification']}`. {row['classification_reason']} "
            f"best repair `{row.get('repair_label')}`, repair lprob `{row.get('repair_lprob')}`, "
            f"best remaining profile gain `{row.get('max_remaining_profile_gain')}`, proposal gain `{row.get('proposal_best_gain')}`."
        )
    PHASE_RESULT.write_text(
        f"""# D439 Appendix J Official-Interval Blocker Profile Result

Date: 2026-07-05 HKT

Verdict: `{result['overall_verdict']}`

D439 profiles the remaining D438 Appendix J blockers inside the published
Table J.4--J.5 5--95 percent intervals. It is source-backed local route
evidence only.

## Endpoint Results

{chr(10).join(lines)}

## Nonclaims

No Appendix J posterior mode, MCMC convergence, Tables J.4--J.5 replication,
Figures J.11--J.12 replication, paper-error claim, final Appendix J truth
claim, or overall BGS completion is certified.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D439 Appendix J Official Interval Profile

Overall verdict: `{result['overall_verdict']}`.

The run asks whether the remaining D438 Appendix J blockers can be absorbed
inside the official Table J.4--J.5 intervals. It is not posterior replication.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D439 Node: Appendix J Official Interval Profile

Node type: `source_interval_blocker_profile`

Verdict: `{result['overall_verdict']}`

Evidence:

- interval map: `{rel(INTERVAL_MAP_TSV)}`
- profiles: `{rel(PROFILE_TSV)}`
- repair replay: `{rel(REPAIR_TSV)}`
- post-repair diagonal: `{rel(DIAG_TSV)}`
- post-repair proposal: `{rel(PROPOSAL_TSV)}`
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
        D438_SCRIPT,
        D438_RESULT,
        D437_SCRIPT,
        D309_SCRIPT,
        OFFICIAL_TEXT,
        *J_CANDIDATES.values(),
        RESULT_JSON,
        INTERVAL_MAP_TSV,
        PROFILE_TSV,
        REPAIR_TSV,
        DIAG_TSV,
        PROPOSAL_TSV,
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
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python": sys.executable,
        "platform": platform.platform(),
        "endpoint_results": [],
        "errors": [],
    }
    interval_rows: list[dict[str, Any]] = []
    profile_rows: list[dict[str, Any]] = []
    repair_rows: list[dict[str, Any]] = []
    diag_rows: list[dict[str, Any]] = []
    proposal_rows: list[dict[str, Any]] = []
    route_rows: list[dict[str, Any]] = []
    try:
        d438 = load_module(D438_SCRIPT, "d439_d438")
        d437 = load_module(D437_SCRIPT, "d439_d437")
        d309 = d437.load_module(D309_SCRIPT, "d439_d309")
        for name, meta in INTERVALS.items():
            interval_rows.append({"parameter": name, **meta})
        for endpoint, candidate_path in J_CANDIDATES.items():
            names, raw = load_candidate(candidate_path)
            seed = seed_for(d309, endpoint)
            mod, loaded = d309.setup_model(seed)
            prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
            if prior_names != names:
                raise RuntimeError(f"{endpoint}: candidate parameter names do not match model prior names")
            bounds = d309.bounds_for(mod, len(names))
            base_vector = d438_best_vector(d438, names, raw)
            base = d437.evaluate(d309, mod, base_vector)
            repair_vector = base_vector.copy()
            max_remaining_gain = -math.inf
            watched_results = []
            for param in WATCHED[endpoint]:
                if param not in names:
                    raise RuntimeError(f"{endpoint}: watched parameter missing from prior names: {param}")
                meta = INTERVALS[param]
                idx = names.index(param)
                best_param = {"gain": -math.inf, "label": "none", "value": float(base_vector[idx]), "comp": base}
                for label, value in profile_values(float(base_vector[idx]), meta):
                    trial = base_vector.copy()
                    trial[idx] = value
                    comp = d437.evaluate(d309, mod, trial)
                    gain = comp["lprob"] - base["lprob"] if comp["all_finite"] and base["all_finite"] else math.nan
                    profile_rows.append(
                        {
                            "endpoint": endpoint,
                            "parameter": param,
                            "profile_label": label,
                            "value": value,
                            "base_value": float(base_vector[idx]),
                            "lprior": comp["lprior"],
                            "llike": comp["llike"],
                            "lprob": comp["lprob"],
                            "gain_vs_base": gain,
                            "all_finite": comp["all_finite"],
                            "error": comp["error"],
                            "source": meta["source"],
                            "source_line": meta["line"],
                        }
                    )
                    if comp["all_finite"] and gain > best_param["gain"]:
                        best_param = {"gain": gain, "label": label, "value": value, "comp": comp}
                if best_param["gain"] > 0:
                    repair_vector[idx] = float(best_param["value"])
                max_remaining_gain = max(max_remaining_gain, float(best_param["gain"]))
                watched_results.append(f"{param}:{best_param['label']}:{best_param['value']}:{best_param['gain']:.8g}")
            repair = d437.evaluate(d309, mod, repair_vector)
            repair_gain = repair["lprob"] - base["lprob"] if repair["all_finite"] and base["all_finite"] else math.nan
            repair_rows.append(
                {
                    "endpoint": endpoint,
                    "repair_label": "interval_profile_joint_positive_moves",
                    "watched_results": ";".join(watched_results),
                    "base_lprob": base["lprob"],
                    "repair_lprob": repair["lprob"],
                    "repair_gain": repair_gain,
                    "all_finite": repair["all_finite"],
                    "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                    "error": repair["error"],
                }
            )
            proposal_summary: dict[str, Any] = {
                "diag_positive_count": math.nan,
                "diag_nonfinite_count": math.nan,
                "proposal_status": "skipped_nonfinite_repair",
                "proposal_best_gain": math.nan,
            }
            if repair["all_finite"]:
                drows, dsummary = d437.diagonal_curvature(d309, mod, endpoint, names, repair_vector, repair, bounds)
                diag_rows.extend(drows)
                proposal_summary.update(dsummary)
                if dsummary["diag_positive_count"] == 0 and dsummary["diag_nonfinite_count"] == 0:
                    _hrows, hsummary, precision, selected_indices = d437.selected_hessian(d309, mod, endpoint, names, repair_vector, repair, bounds)
                    proposal_summary.update(hsummary)
                    prows, psummary = d437.proposal_cloud(d309, mod, endpoint, names, repair_vector, repair, precision, selected_indices, bounds)
                    proposal_rows.extend(prows)
                    proposal_summary.update(psummary)
            if not repair["all_finite"]:
                classification = "appendix_j_interval_profile_runtime_blocked"
                reason = "interval repair replay is nonfinite"
            elif proposal_summary.get("diag_positive_count", 0) > 0 or proposal_summary.get("diag_nonfinite_count", 0) > 0:
                classification = "appendix_j_interval_profile_geometry_partial"
                reason = "interval repair remains blocked by diagonal geometry"
            elif proposal_summary.get("proposal_status") == "ran" and float(proposal_summary.get("proposal_best_gain", math.inf)) <= RESOLVE_GAIN_TOL:
                classification = "appendix_j_interval_profile_covariance_frontier_nominated"
                reason = "official interval repair passes bounded local proposal threshold"
            else:
                classification = "appendix_j_interval_profile_partial"
                reason = "official interval repair finite but proposal cloud remains improvable"
            summary = {
                "endpoint": endpoint,
                "classification": classification,
                "classification_reason": reason,
                "repair_label": "interval_profile_joint_positive_moves",
                "base_lprob": base["lprob"],
                "repair_lprob": repair["lprob"],
                "repair_gain": repair_gain,
                "max_remaining_profile_gain": max_remaining_gain,
                "watched_results": ";".join(watched_results),
                "diag_positive_count": proposal_summary.get("diag_positive_count"),
                "diag_nonfinite_count": proposal_summary.get("diag_nonfinite_count"),
                "precision_pd": proposal_summary.get("precision_pd"),
                "proposal_best_gain": proposal_summary.get("proposal_best_gain"),
                "proposal_improve_count": proposal_summary.get("proposal_improve_count"),
            }
            result["endpoint_results"].append(summary)
            route_rows.append(
                {
                    **summary,
                    "committee_effect": "Official interval profiles are bounded source-backed local diagnostics; Appendix J same-object posterior/output route remains absent unless posterior/draw/table/figure gates pass.",
                }
            )
        classes = {row["classification"] for row in result["endpoint_results"]}
        if classes == {"appendix_j_interval_profile_covariance_frontier_nominated"}:
            result["overall_verdict"] = "appendix_j_interval_profile_covariance_frontier_nominated"
        elif any("blocked" in cls for cls in classes):
            result["overall_verdict"] = "appendix_j_interval_profile_blocked"
        else:
            result["overall_verdict"] = "appendix_j_interval_profile_partial"
    except Exception as exc:  # noqa: BLE001
        result["overall_verdict"] = "appendix_j_interval_profile_runtime_blocked"
        result["errors"].append({"type": type(exc).__name__, "message": str(exc), "traceback_tail": traceback.format_exc().splitlines()[-20:]})
    finally:
        result["elapsed_seconds"] = time.time() - started
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_tsv(INTERVAL_MAP_TSV, interval_rows, ["parameter", "mean", "mode", "p5", "p95", "source", "line", "symbol"])
        write_tsv(PROFILE_TSV, profile_rows, ["endpoint", "parameter", "profile_label", "value", "base_value", "lprior", "llike", "lprob", "gain_vs_base", "all_finite", "error", "source", "source_line"])
        write_tsv(REPAIR_TSV, repair_rows, ["endpoint", "repair_label", "watched_results", "base_lprob", "repair_lprob", "repair_gain", "all_finite", "loaded_rows", "error"])
        write_tsv(
            DIAG_TSV,
            diag_rows,
            [
                "endpoint",
                "parameter_index",
                "parameter",
                "center_value",
                "step",
                "minus_value",
                "plus_value",
                "minus_lprob",
                "center_lprob",
                "plus_lprob",
                "diagonal_curvature",
                "status",
                "finite_pair",
                "minus_status",
                "plus_status",
                "minus_error",
                "plus_error",
            ],
        )
        write_tsv(
            PROPOSAL_TSV,
            proposal_rows,
            [
                "endpoint",
                "basis_parameter",
                "side",
                "scale",
                "lprior",
                "llike",
                "lprob",
                "gain_vs_base",
                "all_finite",
                "move_status",
                "error",
            ],
        )
        write_tsv(
            ROUTE_TSV,
            route_rows,
            [
                "endpoint",
                "classification",
                "classification_reason",
                "repair_label",
                "base_lprob",
                "repair_lprob",
                "repair_gain",
                "max_remaining_profile_gain",
                "watched_results",
                "diag_positive_count",
                "diag_nonfinite_count",
                "precision_pd",
                "proposal_best_gain",
                "proposal_improve_count",
                "committee_effect",
            ],
        )
        write_markdown(result)
        write_manifest()
    return 0 if not result["errors"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
