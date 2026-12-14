#!/usr/bin/env python3
"""D312 bounded proposal-cloud preflight for Appendix I/J/K candidates.

This diagnostic converts D311 diagonal curvature into conservative proposal
scales and tests a deterministic local cloud around D310 candidates. It is not
MCMC and does not certify a mode, covariance, convergence, table, or figure.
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
LOCAL = PKG / "local_outputs"
NODE_DIR = PKG / "node_cards"

PLAN = ROOT / "docs/plans/bgs_d312_appendix_i_j_k_bounded_proposal_cloud_preflight_plan_2026_07_02.md"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D310_RESULT = BASE / "bgs_d310_appendix_i_j_k_bounded_mode_candidate_artifacts_2026_07_02/run/d310_appendix_i_j_k_bounded_mode_candidates_result.json"
D311_RESULT = BASE / "bgs_d311_appendix_i_j_k_bounded_curvature_feasibility_2026_07_02/run/d311_appendix_i_j_k_bounded_curvature_feasibility_result.json"
D311_CURVATURE = BASE / "bgs_d311_appendix_i_j_k_bounded_curvature_feasibility_2026_07_02/run/d311_diagonal_curvature_table.tsv"

RESULT_JSON = RUN / "d312_appendix_i_j_k_bounded_proposal_cloud_preflight_result.json"
SUMMARY_TSV = RUN / "d312_proposal_cloud_seed_summary.tsv"
CLOUD_TSV = RUN / "d312_proposal_cloud_table.tsv"
ROUTE_TSV = RUN / "d312_appendix_i_j_k_proposal_cloud_route_matrix.tsv"
MANIFEST_TSV = RUN / "d312_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d312_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d312.md"
NODE_CARD = NODE_DIR / "d312_node_001_proposal_cloud_preflight.md"

IMPROVEMENT_TOL = 1e-4
FINITE_RATE_PASS = 0.95
IMPROVEMENT_RATE_MAX = 0.20
CURVATURE_SCALE_MULTIPLIER = 0.25
FALLBACK_SCALE_FRACTION = 0.0025
MAX_SCALE_FRACTION = 0.02
MIN_SCALE = 1e-5
LPROB_RESIDUAL_TOL = 1e-5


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


def evaluate(mod: Any, vector: np.ndarray) -> dict[str, Any]:
    comp = D309.evaluate_components(mod, vector)
    return {
        "lprior": comp["lprior"],
        "llike": comp["llike"],
        "lprob": comp["lprob"],
        "all_finite": comp["all_finite"],
        "error": comp["error"],
    }


def find_seed(seed_name: str) -> dict[str, Any]:
    for seed in D309.SEEDS:
        if seed["seed"] == seed_name:
            return seed
    raise KeyError(f"seed not found in D309.SEEDS: {seed_name}")


def load_candidate(path: Path) -> tuple[list[str], np.ndarray, dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    names = [str(name) for name in payload["parameter_names"]]
    vector = np.asarray(payload["candidate_vector"], dtype=float)
    return names, vector, dict(payload.get("summary", {}))


def safe_float(value: str) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return math.nan


def curvature_rows_by_seed() -> dict[str, list[dict[str, str]]]:
    rows: dict[str, list[dict[str, str]]] = {}
    for row in read_tsv(D311_CURVATURE):
        rows.setdefault(row["seed"], []).append(row)
    for seed_rows in rows.values():
        seed_rows.sort(key=lambda row: int(row["parameter_index"]))
    return rows


def proposal_scale(center: float, curvature: float, curvature_status: str) -> tuple[float, str]:
    max_scale = max(MIN_SCALE, MAX_SCALE_FRACTION * max(abs(center), 1.0))
    fallback = max(MIN_SCALE, FALLBACK_SCALE_FRACTION * max(abs(center), 1.0))
    if math.isfinite(curvature) and curvature < 0.0 and curvature_status == "negative":
        raw = CURVATURE_SCALE_MULTIPLIER / math.sqrt(max(-curvature, 1e-12))
        return min(max(raw, MIN_SCALE), max_scale), "negative_curvature"
    return min(fallback, max_scale), "fallback_nonnegative_or_unusable_curvature"


def candidate_name(seed: str) -> str:
    return "".join(ch if ch.isalnum() or ch in ("_", "-") else "_" for ch in seed)


def save_proposal(seed: str, names: list[str], center: np.ndarray, scales: np.ndarray, scale_sources: list[str], summary: dict[str, Any]) -> tuple[Path, Path]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    stem = candidate_name(seed)
    json_path = LOCAL / f"{stem}_proposal_scale_preflight.json"
    npz_path = LOCAL / f"{stem}_proposal_scale_preflight.npz"
    payload = {
        "seed": seed,
        "parameter_names": names,
        "center_vector": [float(x) for x in center],
        "proposal_scales": [float(x) for x in scales],
        "scale_sources": scale_sources,
        "summary": summary,
        "nonclaims": [
            "not_covariance_matrix",
            "not_positive_definite_proposal_matrix",
            "not_posterior_mode",
            "not_mcmc",
            "not_appendix_table_or_figure_replication",
        ],
    }
    json_path.write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    np.savez(
        npz_path,
        parameter_names=np.asarray(names, dtype=object),
        center_vector=np.asarray(center, dtype=float),
        proposal_scales=np.asarray(scales, dtype=float),
        scale_sources=np.asarray(scale_sources, dtype=object),
    )
    return json_path, npz_path


def run_seed(d310_row: dict[str, Any], curvature_by_seed: dict[str, list[dict[str, str]]]) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    seed_name = d310_row["seed"]
    cloud_rows: list[dict[str, Any]] = []
    summary: dict[str, Any] = {
        "seed": seed_name,
        "appendix": d310_row.get("appendix", ""),
        "setup_status": "not_run",
        "proposal_status": "not_run",
        "error": "",
        "traceback_tail": [],
    }
    try:
        candidate_json = ROOT / d310_row["candidate_json"]
        names, center, candidate_summary = load_candidate(candidate_json)
        seed = find_seed(seed_name)
        mod, loaded = D309.setup_model(seed)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if prior_names != names:
            summary.update({"setup_status": "OK", "proposal_status": "blocked_parameter_name_mismatch", "candidate_json": rel(candidate_json)})
            return summary, cloud_rows
        rows = curvature_by_seed.get(seed_name, [])
        if len(rows) != len(names):
            summary.update({"setup_status": "OK", "proposal_status": "blocked_curvature_row_mismatch", "curvature_row_count": len(rows), "dimension_count": len(names)})
            return summary, cloud_rows
        base = evaluate(mod, center)
        recorded = float(candidate_summary.get("candidate_lprob", math.nan))
        residual = float(base["lprob"] - recorded) if base["all_finite"] and math.isfinite(recorded) else math.nan
        summary.update(
            {
                "setup_status": "OK",
                "candidate_json": rel(candidate_json),
                "candidate_json_sha256": sha256(candidate_json),
                "ndim": len(names),
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                "base_lprior": base["lprior"],
                "base_llike": base["llike"],
                "base_lprob": base["lprob"],
                "recorded_d310_lprob": recorded,
                "candidate_lprob_residual": residual,
                "candidate_lprob_residual_abs": abs(residual) if math.isfinite(residual) else math.nan,
                "base_all_finite": base["all_finite"],
                "base_error": base["error"],
            }
        )
        if not base["all_finite"]:
            summary["proposal_status"] = "blocked_nonfinite_candidate_base"
            return summary, cloud_rows
        residual_ok = bool(math.isfinite(summary["candidate_lprob_residual_abs"]) and summary["candidate_lprob_residual_abs"] <= LPROB_RESIDUAL_TOL)
        bounds = D309.bounds_for(mod, len(names))
        scales: list[float] = []
        scale_sources: list[str] = []
        fallback_count = 0
        negative_scale_count = 0
        for idx, row in enumerate(rows):
            curvature = safe_float(row.get("diagonal_curvature", "nan"))
            scale, source = proposal_scale(float(center[idx]), curvature, row.get("curvature_status", ""))
            lower, upper = bounds[idx]
            if math.isfinite(lower):
                scale = min(scale, max(MIN_SCALE, 0.25 * max(float(center[idx]) - lower - 1e-9, 0.0)))
            if math.isfinite(upper):
                scale = min(scale, max(MIN_SCALE, 0.25 * max(upper - float(center[idx]) - 1e-9, 0.0)))
            scales.append(float(max(scale, MIN_SCALE)))
            scale_sources.append(source)
            fallback_count += int(source.startswith("fallback"))
            negative_scale_count += int(source == "negative_curvature")
        scale_arr = np.asarray(scales, dtype=float)
        if not np.isfinite(scale_arr).all() or np.any(scale_arr <= 0):
            summary.update({"proposal_status": "blocked_nonpositive_or_nonfinite_scale", "proposal_scale_min": float(np.nanmin(scale_arr)), "proposal_scale_max": float(np.nanmax(scale_arr))})
            return summary, cloud_rows

        finite_count = 0
        improve_count = 0
        best_gain = -math.inf
        worst_gain = math.inf
        improving_parameters: list[tuple[str, float]] = []
        total = 0
        for idx, name in enumerate(names):
            lower, upper = bounds[idx]
            for direction, sign in [("minus", -1), ("plus", 1)]:
                trial, trial_value, move_status = D309.clipped_perturb(center, idx, sign, float(scale_arr[idx]), lower, upper)
                comp = evaluate(mod, trial)
                total += 1
                gain = float(comp["lprob"] - base["lprob"]) if comp["all_finite"] else math.nan
                if comp["all_finite"]:
                    finite_count += 1
                    best_gain = max(best_gain, gain)
                    worst_gain = min(worst_gain, gain)
                    if gain > IMPROVEMENT_TOL:
                        improve_count += 1
                        improving_parameters.append((f"{name}:{direction}", gain))
                cloud_rows.append(
                    {
                        "seed": seed_name,
                        "appendix": d310_row.get("appendix", ""),
                        "parameter_index": idx,
                        "parameter": name,
                        "direction": direction,
                        "center_value": float(center[idx]),
                        "proposal_scale": float(scale_arr[idx]),
                        "scale_source": scale_sources[idx],
                        "trial_value": trial_value,
                        "lprior": comp["lprior"],
                        "llike": comp["llike"],
                        "lprob": comp["lprob"],
                        "gain_vs_center": gain,
                        "all_finite": comp["all_finite"],
                        "move_status": move_status,
                        "error": comp["error"],
                    }
                )
        finite_rate = finite_count / total if total else 0.0
        improvement_rate = improve_count / finite_count if finite_count else 1.0
        improving_parameters.sort(key=lambda item: item[1], reverse=True)
        summary.update(
            {
                "cloud_point_count": total,
                "finite_cloud_count": finite_count,
                "finite_cloud_rate": finite_rate,
                "improving_cloud_count": improve_count,
                "improving_cloud_rate": improvement_rate,
                "best_cloud_gain": best_gain if math.isfinite(best_gain) else math.nan,
                "worst_cloud_gain": worst_gain if math.isfinite(worst_gain) else math.nan,
                "top_improving_cloud_parameters": ";".join(f"{name}:{gain:.8g}" for name, gain in improving_parameters[:10]),
                "negative_curvature_scale_count": negative_scale_count,
                "fallback_scale_count": fallback_count,
                "proposal_scale_min": float(np.min(scale_arr)),
                "proposal_scale_median": float(np.median(scale_arr)),
                "proposal_scale_max": float(np.max(scale_arr)),
                "residual_gate_pass": residual_ok,
            }
        )
        if finite_rate >= FINITE_RATE_PASS and improvement_rate < IMPROVEMENT_RATE_MAX and residual_ok:
            status = "proposal_cloud_preflight_pass"
        elif finite_rate >= FINITE_RATE_PASS and residual_ok:
            status = "proposal_cloud_finite_but_stationarity_warning"
        elif finite_rate > 0.0:
            status = "proposal_cloud_partial"
        else:
            status = "proposal_cloud_blocked"
        summary["proposal_status"] = status
        json_path, npz_path = save_proposal(seed_name, names, center, scale_arr, scale_sources, summary)
        summary["proposal_json"] = rel(json_path)
        summary["proposal_npz"] = rel(npz_path)
        summary["proposal_json_sha256"] = sha256(json_path)
        summary["proposal_npz_sha256"] = sha256(npz_path)
    except Exception as exc:  # noqa: BLE001
        summary["setup_status"] = "ERROR"
        summary["proposal_status"] = "blocked_exception"
        summary["error"] = f"{type(exc).__name__}: {exc}"
        summary["traceback_tail"] = traceback.format_exc().splitlines()[-80:]
    return summary, cloud_rows


def build_route_rows(summaries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for row in summaries:
        status = row.get("proposal_status", "unknown")
        if status == "proposal_cloud_preflight_pass":
            effect = "proposal-scale artifact can nominate a later bounded sampler smoke test"
        elif status == "proposal_cloud_finite_but_stationarity_warning":
            effect = "proposal cloud is finite but candidate is locally improvable; use as warm start, not mode"
        else:
            effect = "preserve exact proposal-cloud blocker before sampler frontier"
        rows.append(
            {
                "gate": row["seed"],
                "status": status,
                "evidence": (
                    f"finite={row.get('finite_cloud_count')}/{row.get('cloud_point_count')} "
                    f"improving={row.get('improving_cloud_count')} "
                    f"improve_rate={row.get('improving_cloud_rate')} "
                    f"best_gain={row.get('best_cloud_gain')} "
                    f"fallback_scales={row.get('fallback_scale_count')} "
                    f"top_improvers={row.get('top_improving_cloud_parameters', '')}"
                ),
                "committee_effect": effect,
                "nonclaim": "proposal-cloud diagnostic only; not certified covariance, posterior mode, sampler, table, or figure replication",
                "next_action": "if pass, write a separate bounded sampler-smoke or optimizer-stationarity plan; if warning, improve/stationarity-check candidate first",
            }
        )
    return rows


def write_markdown(verdict: str, summaries: list[dict[str, Any]], routes: list[dict[str, Any]]) -> None:
    summary_lines = "\n".join(
        f"- `{row['seed']}`: `{row.get('proposal_status')}`, finite cloud `{row.get('finite_cloud_count')}/{row.get('cloud_point_count')}`, improving points `{row.get('improving_cloud_count')}`, best gain `{row.get('best_cloud_gain')}`, fallback scales `{row.get('fallback_scale_count')}`."
        for row in summaries
    )
    route_lines = "\n".join(
        f"| {row['gate']} | {row['status']} | {row['evidence']} | {row['committee_effect']} | {row['nonclaim']} |"
        for row in routes
    )
    PHASE_RESULT.write_text(
        f"""# D312 Phase Result: Appendix I/J/K Proposal-Cloud Preflight

Date: 2026-07-02

Verdict: `{verdict}`

D312 converts the D311 diagonal curvature screen into conservative proposal
scale artifacts and tests deterministic plus/minus one-scale local clouds
around the D310 candidates. This is a pre-sampler artifact and stationarity
screen. It is not MCMC, posterior convergence, a mode certificate, or a
covariance certificate.

## Seed Results

{summary_lines}

## Route Matrix

| seed | status | evidence | committee effect | nonclaim |
| --- | --- | --- | --- | --- |
{route_lines}
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D312 Proposal-Cloud Preflight

D312 verdict: `{verdict}`.

This rung asks whether the D310/D311 candidate layer can support explicit
bounded proposal-scale artifacts. Passing means a later sampler smoke test is
mechanically better posed. A stationarity warning means the candidate remains a
warm start rather than a mode. No posterior or appendix table claim follows.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D312 Node 001: Proposal-Cloud Preflight

- Node type: bounded deterministic proposal-cloud diagnostic.
- Verdict: `{verdict}`.
- Inputs: D310 candidate vectors; D311 diagonal curvature table; D309 setup path.
- Nonclaim: no posterior mode, covariance matrix, MCMC, appendix table,
  appendix figure, OBC validation, structural effect-size, or paper-error claim.
""",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D312",
        "objective": "Appendix I/J/K bounded proposal-cloud preflight around D310/D311 candidates",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "finite_rate_pass": FINITE_RATE_PASS,
        "improvement_rate_max": IMPROVEMENT_RATE_MAX,
        "nonclaims": [
            "no_posterior_mode",
            "no_covariance_matrix_certificate",
            "no_hessian_matrix_certificate",
            "no_mcmc",
            "no_appendix_table_or_figure_replication",
            "no_obc_validation",
            "no_paper_error_claim",
        ],
    }
    missing = [path for path in [PLAN, D309_SCRIPT, D310_RESULT, D311_RESULT, D311_CURVATURE] if not path.exists()]
    if missing:
        result.update({"verdict": "D312_APPENDIX_I_J_K_PROPOSAL_CLOUD_PREFLIGHT_BLOCKED", "missing": [rel(path) for path in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1
    d310 = json.loads(D310_RESULT.read_text(encoding="utf-8"))
    d311 = json.loads(D311_RESULT.read_text(encoding="utf-8"))
    if d310.get("verdict") != "D310_APPENDIX_I_J_K_BOUNDED_MODE_CANDIDATES_PASS" or d311.get("verdict") != "D311_APPENDIX_I_J_K_CURVATURE_FEASIBILITY_PASS":
        result.update(
            {
                "verdict": "D312_APPENDIX_I_J_K_PROPOSAL_CLOUD_PREFLIGHT_BLOCKED",
                "blocker": "required_predecessor_not_pass",
                "d310_verdict": d310.get("verdict"),
                "d311_verdict": d311.get("verdict"),
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1

    global D309
    D309 = load_module(D309_SCRIPT, "d312_d309")
    curvature_by_seed = curvature_rows_by_seed()

    summaries: list[dict[str, Any]] = []
    cloud_rows: list[dict[str, Any]] = []
    for row in d310["summaries"]:
        summary, rows = run_seed(row, curvature_by_seed)
        summaries.append(summary)
        cloud_rows.extend(rows)
    routes = build_route_rows(summaries)
    pass_count = sum(1 for row in summaries if row.get("proposal_status") == "proposal_cloud_preflight_pass")
    warning_count = sum(1 for row in summaries if row.get("proposal_status") == "proposal_cloud_finite_but_stationarity_warning")
    partial_count = sum(1 for row in summaries if row.get("proposal_status") == "proposal_cloud_partial")
    if pass_count == len(summaries):
        verdict = "D312_APPENDIX_I_J_K_PROPOSAL_CLOUD_PREFLIGHT_PASS"
    elif pass_count or warning_count or partial_count:
        verdict = "D312_APPENDIX_I_J_K_PROPOSAL_CLOUD_PREFLIGHT_PARTIAL"
    else:
        verdict = "D312_APPENDIX_I_J_K_PROPOSAL_CLOUD_PREFLIGHT_BLOCKED"

    write_tsv(
        SUMMARY_TSV,
        summaries,
        [
            "seed",
            "appendix",
            "setup_status",
            "proposal_status",
            "ndim",
            "loaded_rows",
            "candidate_json",
            "candidate_json_sha256",
            "base_lprior",
            "base_llike",
            "base_lprob",
            "recorded_d310_lprob",
            "candidate_lprob_residual",
            "candidate_lprob_residual_abs",
            "residual_gate_pass",
            "base_all_finite",
            "cloud_point_count",
            "finite_cloud_count",
            "finite_cloud_rate",
            "improving_cloud_count",
            "improving_cloud_rate",
            "best_cloud_gain",
            "worst_cloud_gain",
            "top_improving_cloud_parameters",
            "negative_curvature_scale_count",
            "fallback_scale_count",
            "proposal_scale_min",
            "proposal_scale_median",
            "proposal_scale_max",
            "proposal_json",
            "proposal_npz",
            "proposal_json_sha256",
            "proposal_npz_sha256",
            "error",
            "base_error",
        ],
    )
    write_tsv(
        CLOUD_TSV,
        cloud_rows,
        [
            "seed",
            "appendix",
            "parameter_index",
            "parameter",
            "direction",
            "center_value",
            "proposal_scale",
            "scale_source",
            "trial_value",
            "lprior",
            "llike",
            "lprob",
            "gain_vs_center",
            "all_finite",
            "move_status",
            "error",
        ],
    )
    write_tsv(ROUTE_TSV, routes, ["gate", "status", "evidence", "committee_effect", "nonclaim", "next_action"])
    write_markdown(verdict, summaries, routes)

    artifacts = [PLAN, D309_SCRIPT, D310_RESULT, D311_RESULT, D311_CURVATURE, SUMMARY_TSV, CLOUD_TSV, ROUTE_TSV, PHASE_RESULT, SENIOR_READOUT, NODE_CARD]
    artifacts.extend(Path(row["proposal_json"]) for row in summaries if row.get("proposal_json"))
    artifacts.extend(Path(row["proposal_npz"]) for row in summaries if row.get("proposal_npz"))
    manifest = [
        {"artifact": path.name, "path": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else "", "bytes": path.stat().st_size if path.exists() else 0}
        for path in artifacts
    ]
    write_tsv(MANIFEST_TSV, manifest, ["artifact", "path", "exists", "sha256", "bytes"])
    result.update(
        {
            "verdict": verdict,
            "seed_count": len(summaries),
            "pass_count": pass_count,
            "warning_count": warning_count,
            "partial_count": partial_count,
            "summaries": summaries,
            "summary_table": rel(SUMMARY_TSV),
            "cloud_table": rel(CLOUD_TSV),
            "route_matrix": rel(ROUTE_TSV),
            "artifact_manifest": rel(MANIFEST_TSV),
            "phase_result": rel(PHASE_RESULT),
            "senior_readout": rel(SENIOR_READOUT),
            "wall_time_seconds": round(time.time() - started, 6),
        }
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0 if pass_count or warning_count or partial_count else 2


if __name__ == "__main__":
    raise SystemExit(main())
