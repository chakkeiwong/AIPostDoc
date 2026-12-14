#!/usr/bin/env python3
"""D439 Appendix J full covariance preflight at D438 centers."""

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

PLAN = ROOT / "docs/plans/bgs_d439_appendix_j_d438_full_covariance_preflight_plan_2026_07_05.md"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D438_PKG = BASE / "bgs_d438_appendix_j_official_rhog_source_direction_refinement_2026_07_05"

J_CANDIDATES = {
    "appendix_j_strict_1983q1_2008q2": D438_PKG / "local_outputs/appendix_j_strict_1983q1_2008q2_d438_source_direction_candidate.json",
    "appendix_j_strict_1983q1_2008q3": D438_PKG / "local_outputs/appendix_j_strict_1983q1_2008q3_d438_source_direction_candidate.json",
}

HESSIAN_STEP_SCALE = 0.05
PROPOSAL_SCALE = 0.20
QUIET_GAIN = 0.25

RESULT_JSON = RUN / "d439_appendix_j_full_covariance_preflight_result.json"
SUMMARY_TSV = RUN / "d439_appendix_j_endpoint_summary.tsv"
HESS_TSV = RUN / "d439_appendix_j_full_hessian.tsv"
PROPOSAL_TSV = RUN / "d439_appendix_j_full_svd_proposal_cloud.tsv"
ROUTE_TSV = RUN / "d439_appendix_j_route_matrix.tsv"
MANIFEST_TSV = RUN / "d439_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d439_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d439.md"
NODE_CARD = NODE_DIR / "d439_node_appendix_j_full_covariance_preflight.md"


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


def trial_move(d309: Any, vector: np.ndarray, idx: int, delta: float, bounds: list[tuple[float, float]]) -> np.ndarray:
    lower, upper = bounds[idx]
    trial = vector.copy()
    proposed = float(vector[idx] + delta)
    if math.isfinite(lower):
        proposed = max(proposed, lower + 1e-9)
    if math.isfinite(upper):
        proposed = min(proposed, upper - 1e-9)
    trial[idx] = proposed
    return trial


def full_hessian(d309: Any, mod: Any, endpoint: str, names: list[str], vector: np.ndarray, base: dict[str, Any], bounds: list[tuple[float, float]]) -> tuple[np.ndarray, list[dict[str, Any]], dict[str, Any]]:
    n = len(names)
    H = np.full((n, n), np.nan)
    rows: list[dict[str, Any]] = []
    steps = [d309.local_step(float(vector[idx]), *bounds[idx]) * HESSIAN_STEP_SCALE for idx in range(n)]
    eval_cache: dict[tuple[int, ...], dict[str, Any]] = {tuple(0 for _ in range(n)): base}

    def eval_offset(offset: tuple[int, ...]) -> dict[str, Any]:
        if offset in eval_cache:
            return eval_cache[offset]
        trial = vector.copy()
        for idx, sign in enumerate(offset):
            if sign:
                trial = trial_move(d309, trial, idx, sign * steps[idx], bounds)
        comp = evaluate(d309, mod, trial)
        eval_cache[offset] = comp
        return comp

    nonfinite = 0
    for a in range(n):
        ep = [0] * n
        em = [0] * n
        ep[a] = 1
        em[a] = -1
        fp = eval_offset(tuple(ep))
        fm = eval_offset(tuple(em))
        if fp["all_finite"] and fm["all_finite"]:
            H[a, a] = (fp["lprob"] - 2.0 * base["lprob"] + fm["lprob"]) / (steps[a] * steps[a])
        else:
            nonfinite += 1
        rows.append(
            {
                "endpoint": endpoint,
                "row_parameter": names[a],
                "col_parameter": names[a],
                "hessian_value": H[a, a],
                "status": "finite" if math.isfinite(H[a, a]) else "nonfinite",
                "step_row": steps[a],
                "step_col": steps[a],
            }
        )
        for b in range(a + 1, n):
            epp = [0] * n
            epm = [0] * n
            emp = [0] * n
            emm = [0] * n
            epp[a] = epp[b] = 1
            epm[a] = 1
            epm[b] = -1
            emp[a] = -1
            emp[b] = 1
            emm[a] = emm[b] = -1
            fpp = eval_offset(tuple(epp))
            fpm = eval_offset(tuple(epm))
            fmp = eval_offset(tuple(emp))
            fmm = eval_offset(tuple(emm))
            if all(item["all_finite"] for item in [fpp, fpm, fmp, fmm]):
                val = (fpp["lprob"] - fpm["lprob"] - fmp["lprob"] + fmm["lprob"]) / (4.0 * steps[a] * steps[b])
                H[a, b] = H[b, a] = val
                status = "finite"
            else:
                val = math.nan
                status = "nonfinite"
                nonfinite += 1
            rows.append(
                {
                    "endpoint": endpoint,
                    "row_parameter": names[a],
                    "col_parameter": names[b],
                    "hessian_value": val,
                    "status": status,
                    "step_row": steps[a],
                    "step_col": steps[b],
                }
            )
            rows.append(
                {
                    "endpoint": endpoint,
                    "row_parameter": names[b],
                    "col_parameter": names[a],
                    "hessian_value": val,
                    "status": status,
                    "step_row": steps[b],
                    "step_col": steps[a],
                }
            )
    summary: dict[str, Any] = {
        "hessian_entry_count": len(rows),
        "hessian_nonfinite_count": nonfinite,
        "hessian_all_finite": bool(np.isfinite(H).all()),
    }
    if np.isfinite(H).all():
        precision = -0.5 * (H + H.T)
        eig = np.linalg.eigvalsh(precision)
        summary.update(
            {
                "precision_min_eigenvalue": float(np.min(eig)),
                "precision_max_eigenvalue": float(np.max(eig)),
                "precision_condition_abs": float(abs(np.max(eig)) / max(abs(np.min(eig)), 1e-12)),
                "precision_pd": bool(np.min(eig) > 1e-10),
                "precision_negative_eigen_count": int(np.sum(eig <= 1e-10)),
            }
        )
    else:
        summary.update(
            {
                "precision_min_eigenvalue": math.nan,
                "precision_max_eigenvalue": math.nan,
                "precision_condition_abs": math.nan,
                "precision_pd": False,
                "precision_negative_eigen_count": -1,
            }
        )
    return H, rows, summary


def proposal_cloud(d309: Any, mod: Any, endpoint: str, names: list[str], vector: np.ndarray, base: dict[str, Any], precision: np.ndarray | None, bounds: list[tuple[float, float]]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    if precision is None or not np.isfinite(precision).all():
        return [], {"proposal_status": "skipped_no_finite_precision"}
    eig = np.linalg.eigvalsh(precision)
    if np.min(eig) <= 1e-10:
        return [], {"proposal_status": "skipped_non_pd_precision"}
    cov = np.linalg.pinv(precision + 1e-8 * np.eye(precision.shape[0]))
    vals, vecs = np.linalg.eigh(cov)
    vals = np.maximum(vals, 0.0)
    rows: list[dict[str, Any]] = []
    finite = 0
    improve = 0
    best = -math.inf
    top: list[tuple[str, str, float]] = []
    for basis_idx in range(len(names)):
        scale = PROPOSAL_SCALE * math.sqrt(float(vals[basis_idx])) if basis_idx < len(vals) else 0.0
        if not math.isfinite(scale) or scale <= 0:
            scale = 0.0
        direction = vecs[:, basis_idx] * scale
        dominant = int(np.argmax(np.abs(direction))) if direction.size else basis_idx
        for side, sign in [("minus", -1), ("plus", 1)]:
            trial = vector.copy()
            for idx, delta in enumerate(sign * direction):
                if delta:
                    trial = trial_move(d309, trial, idx, float(delta), bounds)
            comp = evaluate(d309, mod, trial)
            gain = float(comp["lprob"] - base["lprob"]) if comp["all_finite"] and base["all_finite"] else math.nan
            if comp["all_finite"]:
                finite += 1
                best = max(best, gain)
                if gain > 0:
                    improve += 1
                    top.append((names[dominant], side, gain))
            rows.append(
                {
                    "endpoint": endpoint,
                    "basis_index": basis_idx,
                    "dominant_parameter": names[dominant],
                    "side": side,
                    "scale": scale,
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
        "proposal_status": "ran",
        "proposal_total": total,
        "proposal_finite": finite,
        "proposal_finite_rate": finite / total if total else 0.0,
        "proposal_improve_count": improve,
        "proposal_improve_rate": improve / total if total else 0.0,
        "proposal_best_gain": best if math.isfinite(best) else math.nan,
        "proposal_top_improving": ";".join(f"{name}:{side}:{gain:.8g}" for name, side, gain in top[:12]),
    }


def classify(summary: dict[str, Any]) -> tuple[str, str]:
    if not summary.get("base_all_finite"):
        return "appendix_j_d438_full_covariance_runtime_blocked", "base replay nonfinite"
    if not summary.get("hessian_all_finite"):
        return "appendix_j_d438_full_covariance_hessian_blocked", "full Hessian has nonfinite entries"
    if not summary.get("precision_pd"):
        return "appendix_j_d438_full_covariance_precision_blocked", "full precision is not positive definite"
    if summary.get("proposal_status") == "ran" and summary.get("proposal_best_gain", math.inf) <= QUIET_GAIN:
        return "appendix_j_d438_full_covariance_diagnostic_candidate", "full covariance/proposal preflight passes diagnostic gate"
    return "appendix_j_d438_full_covariance_proposal_partial", "full covariance proposal cloud remains locally improvable"


def write_markdown(result: dict[str, Any]) -> None:
    lines = []
    for row in result["endpoint_results"]:
        lines.append(
            f"- `{row['endpoint']}`: `{row['classification']}`. "
            f"min eigen `{row.get('precision_min_eigenvalue')}`, "
            f"condition `{row.get('precision_condition_abs')}`, "
            f"proposal best gain `{row.get('proposal_best_gain')}`, top `{row.get('proposal_top_improving')}`."
        )
    PHASE_RESULT.write_text(
        f"""# D439 Appendix J Full-Covariance Preflight Result

Date: 2026-07-05 HKT

Verdict: `{result['overall_verdict']}`

D439 tests full 45-parameter local covariance mechanics at the D438 locally
quiet Appendix J centers. It is a diagnostic covariance preflight only. It is
not posterior sampling, not table/figure replication, and not same-object
Appendix J replication.

## Endpoint Results

{chr(10).join(lines)}

## Nonclaims

No Appendix J posterior mode, MCMC convergence, Tables J.4--J.5 replication,
Figures J.11--J.12 replication, paper-error claim, final BGS truth claim, or
overall committee-submission completion is certified.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D439 Appendix J

Overall verdict: `{result['overall_verdict']}`.

D439 checks whether the D438 Appendix J centers support full 45-parameter
local covariance mechanics. This is still diagnostic-only and does not create
a posterior draw object, table route, or figure route.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D439 Node: Appendix J Full-Covariance Preflight

Node type: `full_covariance_preflight`

Verdict: `{result['overall_verdict']}`

Evidence:

- summary: `{rel(SUMMARY_TSV)}`
- full Hessian: `{rel(HESS_TSV)}`
- full proposal cloud: `{rel(PROPOSAL_TSV)}`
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
        *J_CANDIDATES.values(),
        RESULT_JSON,
        SUMMARY_TSV,
        HESS_TSV,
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
    summary_rows: list[dict[str, Any]] = []
    hess_rows: list[dict[str, Any]] = []
    proposal_rows: list[dict[str, Any]] = []
    route_rows: list[dict[str, Any]] = []
    try:
        d309 = load_module(D309_SCRIPT, "d439_d309")
        for endpoint, candidate_path in J_CANDIDATES.items():
            names, vector, candidate_summary = load_candidate(candidate_path)
            seed = seed_for(d309, endpoint)
            mod, loaded = d309.setup_model(seed)
            prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
            if prior_names != names:
                raise RuntimeError(f"{endpoint}: candidate parameter names do not match model prior names")
            bounds = d309.bounds_for(mod, len(names))
            base = evaluate(d309, mod, vector)
            H, hrows, hsummary = full_hessian(d309, mod, endpoint, names, vector, base, bounds)
            hess_rows.extend(hrows)
            precision = -0.5 * (H + H.T) if np.isfinite(H).all() else None
            prows, psummary = proposal_cloud(d309, mod, endpoint, names, vector, base, precision, bounds)
            proposal_rows.extend(prows)
            summary: dict[str, Any] = {
                "endpoint": endpoint,
                "appendix": "J",
                "candidate_json": rel(candidate_path),
                "candidate_sha256": sha256(candidate_path),
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                "ndim": len(names),
                "base_lprior": base["lprior"],
                "base_llike": base["llike"],
                "base_lprob": base["lprob"],
                "base_all_finite": base["all_finite"],
                "rho_g": float(vector[names.index("rho_g")]) if "rho_g" in names else math.nan,
                "candidate_summary": candidate_summary,
            }
            summary.update(hsummary)
            summary.update(psummary)
            classification, reason = classify(summary)
            summary.update({"classification": classification, "classification_reason": reason})
            summary_rows.append(summary)
            route_rows.append(
                {
                    "endpoint": endpoint,
                    "classification": classification,
                    "reason": reason,
                    "base_lprob": summary["base_lprob"],
                    "precision_min_eigenvalue": summary.get("precision_min_eigenvalue"),
                    "precision_condition_abs": summary.get("precision_condition_abs"),
                    "proposal_best_gain": summary.get("proposal_best_gain"),
                    "proposal_top_improving": summary.get("proposal_top_improving"),
                    "committee_effect": "Diagnostic-only full covariance preflight; same-object posterior/output route remains absent.",
                }
            )
            result["endpoint_results"].append(summary)
        classes = {row["classification"] for row in result["endpoint_results"]}
        if classes == {"appendix_j_d438_full_covariance_diagnostic_candidate"}:
            result["overall_verdict"] = "appendix_j_d438_full_covariance_diagnostic_candidate"
        elif any("blocked" in cls for cls in classes):
            result["overall_verdict"] = "appendix_j_d438_full_covariance_blocked"
        else:
            result["overall_verdict"] = "appendix_j_d438_full_covariance_partial"
    except Exception as exc:  # noqa: BLE001
        result["overall_verdict"] = "appendix_j_d438_full_covariance_runtime_blocked"
        result["errors"].append({"type": type(exc).__name__, "message": str(exc), "traceback_tail": traceback.format_exc().splitlines()[-20:]})
    finally:
        result["elapsed_seconds"] = time.time() - started
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_tsv(
            SUMMARY_TSV,
            summary_rows,
            [
                "endpoint",
                "appendix",
                "loaded_rows",
                "ndim",
                "rho_g",
                "base_lprior",
                "base_llike",
                "base_lprob",
                "base_all_finite",
                "hessian_entry_count",
                "hessian_nonfinite_count",
                "hessian_all_finite",
                "precision_min_eigenvalue",
                "precision_max_eigenvalue",
                "precision_condition_abs",
                "precision_pd",
                "precision_negative_eigen_count",
                "proposal_status",
                "proposal_total",
                "proposal_finite",
                "proposal_finite_rate",
                "proposal_improve_count",
                "proposal_improve_rate",
                "proposal_best_gain",
                "proposal_top_improving",
                "classification",
                "classification_reason",
            ],
        )
        write_tsv(HESS_TSV, hess_rows, ["endpoint", "row_parameter", "col_parameter", "hessian_value", "status", "step_row", "step_col"])
        write_tsv(
            PROPOSAL_TSV,
            proposal_rows,
            [
                "endpoint",
                "basis_index",
                "dominant_parameter",
                "side",
                "scale",
                "lprior",
                "llike",
                "lprob",
                "gain_vs_base",
                "all_finite",
                "error",
            ],
        )
        write_tsv(
            ROUTE_TSV,
            route_rows,
            [
                "endpoint",
                "classification",
                "reason",
                "base_lprob",
                "precision_min_eigenvalue",
                "precision_condition_abs",
                "proposal_best_gain",
                "proposal_top_improving",
                "committee_effect",
            ],
        )
        write_markdown(result)
        write_manifest()
    return 0 if result["overall_verdict"] != "appendix_j_d438_full_covariance_runtime_blocked" else 1


if __name__ == "__main__":
    raise SystemExit(main())
