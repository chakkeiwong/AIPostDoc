#!/usr/bin/env python3
"""D365 Appendix K guarded full-54 proposal feasibility."""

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

PLAN = ROOT / "docs/plans/bgs_d365_appendix_k_full54_guarded_proposal_feasibility_plan_2026_07_03.md"
D349_SCRIPT = BASE / "bgs_d349_appendix_ijk_constrained_source_continuation_2026_07_02/run/d349_appendix_ijk_constrained_source_continuation.py"
D356_SCRIPT = BASE / "bgs_d356_appendix_k_source_guarded_continuation_2026_07_02/run/d356_appendix_k_source_guarded_continuation.py"
D361_CANDIDATE = BASE / "bgs_d361_appendix_k_late_stage_boundary_closure_2026_07_03/local_outputs/appendix_k_extended_1983q1_2019q4_d361_late_stage_boundary_candidate.json"
D361_CLOUD = BASE / "bgs_d361_appendix_k_late_stage_boundary_closure_2026_07_03/run/d361_final_cloud.tsv"
D362_PROPOSAL_NPZ = BASE / "bgs_d362_appendix_k_mode_covariance_preflight_2026_07_03/local_outputs/appendix_k_d361_d362_mode_covariance_preflight.npz"
D362_PROPOSAL_JSON = BASE / "bgs_d362_appendix_k_mode_covariance_preflight_2026_07_03/local_outputs/appendix_k_d361_d362_mode_covariance_preflight.json"
D362_DIAG = BASE / "bgs_d362_appendix_k_mode_covariance_preflight_2026_07_03/run/d362_diagonal_curvature.tsv"
D364_RESULT = BASE / "bgs_d364_appendix_k_selected_subspace_convergence_dossier_2026_07_03/run/d364_appendix_k_selected_subspace_convergence_dossier_result.json"

RESULT_JSON = RUN / "d365_appendix_k_full54_guarded_proposal_feasibility_result.json"
BASELINE_TSV = RUN / "d365_baseline_screen.tsv"
SCALE_TSV = RUN / "d365_full54_proposal_scales.tsv"
DETERMINISTIC_TSV = RUN / "d365_deterministic_full54_cloud.tsv"
RANDOM_TSV = RUN / "d365_random_full54_cloud.tsv"
ROOT_GUARD_TSV = RUN / "d365_root_guard_rows.tsv"
SUMMARY_TSV = RUN / "d365_summary.tsv"
ROUTE_TSV = RUN / "d365_route_matrix.tsv"
MANIFEST_TSV = RUN / "d365_artifact_manifest.tsv"
PROPOSAL_JSON = LOCAL / "appendix_k_d365_full54_guarded_proposal.json"
PROPOSAL_NPZ = LOCAL / "appendix_k_d365_full54_guarded_proposal.npz"
PHASE_RESULT = PKG / "d365_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d365.md"
NODE_CARD = NODE_DIR / "d365_node_appendix_k_full54_guarded_proposal_feasibility.md"

SEED_NAME = "appendix_k_extended_1983q1_2019q4"
ROOT_NAMES = {"rootb1", "rootb2", "rootk1", "rootk2"}
RANDOM_DRAWS = 160
RANDOM_SCALE = 0.20
DET_SCALE = 0.50
FINITE_RATE_PASS = 0.90
RANDOM_FINITE_RATE_PASS = 0.75
SOURCE_GUARD_REJECT_MAX = 0.10
IMPROVE_RATE_MAX = 0.25
DET_BEST_GAIN_MAX = 1.0
RANDOM_BEST_GAIN_MAX = 2.0
MIN_SCALE = 1e-6
MAX_SCALE_FRAC = 0.02
SUPPORT_EPS = 1e-9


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


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def safe_float(value: Any) -> float:
    try:
        if value in {None, ""}:
            return math.nan
        return float(value)
    except (TypeError, ValueError):
        return math.nan


def load_candidate() -> tuple[list[str], np.ndarray]:
    payload = json.loads(D361_CANDIDATE.read_text(encoding="utf-8"))
    return [str(x) for x in payload["parameter_names"]], np.asarray(payload["candidate_vector"], dtype=float)


def load_selected_proposal() -> tuple[list[str], np.ndarray, list[str], np.ndarray, dict[str, Any]]:
    payload = json.loads(D362_PROPOSAL_JSON.read_text(encoding="utf-8"))
    npz = np.load(D362_PROPOSAL_NPZ, allow_pickle=True)
    return (
        [str(x) for x in npz["parameter_names"].tolist()],
        np.asarray(npz["center_vector"], dtype=float),
        [str(x) for x in npz["selected_parameters"].tolist()],
        np.asarray(npz["selected_covariance"], dtype=float),
        payload,
    )


def values(names: list[str], vector: np.ndarray) -> dict[str, float]:
    return {name: float(vector[idx]) for idx, name in enumerate(names)}


def evaluate(d309: Any, mod: Any, vector: np.ndarray) -> dict[str, Any]:
    return d309.evaluate_components(mod, vector)


def d361_cloud_scales() -> dict[tuple[str, str], float]:
    out: dict[tuple[str, str], float] = {}
    for row in read_tsv(D361_CLOUD):
        name = row.get("parameter", "")
        direction = row.get("direction", "")
        scale = safe_float(row.get("proposal_scale"))
        if name and direction in {"minus", "plus"} and math.isfinite(scale) and scale > 0:
            out[(name, direction)] = scale
    return out


def diag_curvatures() -> dict[str, dict[str, str]]:
    return {row["parameter"]: row for row in read_tsv(D362_DIAG)}


def construct_full_cov(names: list[str], center: np.ndarray, selected: list[str], selected_cov: np.ndarray) -> tuple[np.ndarray, list[dict[str, Any]]]:
    scale_map = d361_cloud_scales()
    diag_map = diag_curvatures()
    cov = np.zeros((len(names), len(names)), dtype=float)
    scale_rows: list[dict[str, Any]] = []
    selected_index = {name: i for i, name in enumerate(selected)}
    for name in selected:
        idx = names.index(name)
        cov[idx, idx] = max(float(selected_cov[selected_index[name], selected_index[name]]), MIN_SCALE**2)
    for a, name_a in enumerate(selected):
        ia = names.index(name_a)
        for b, name_b in enumerate(selected):
            ib = names.index(name_b)
            cov[ia, ib] = float(selected_cov[a, b])

    for idx, name in enumerate(names):
        value = float(center[idx])
        row = diag_map.get(name, {})
        curvature = safe_float(row.get("diagonal_curvature"))
        if name in selected_index:
            scale = math.sqrt(max(cov[idx, idx], MIN_SCALE**2))
            provenance = "d362_selected_covariance"
        elif math.isfinite(curvature) and curvature < 0:
            scale = math.sqrt(min(1.0 / max(-curvature, 1e-12), (MAX_SCALE_FRAC * max(abs(value), 1.0)) ** 2))
            provenance = "d362_diagonal_curvature"
        else:
            minus = scale_map.get((name, "minus"), math.nan)
            plus = scale_map.get((name, "plus"), math.nan)
            good = [x for x in [minus, plus] if math.isfinite(x) and x > 0]
            scale = min(good) if good else MAX_SCALE_FRAC * max(abs(value), 1.0)
            provenance = "d361_cloud_or_fallback"
        if name in ROOT_NAMES:
            scale *= 0.35
            provenance += "|root_guard_shrunk"
        scale = min(max(scale, MIN_SCALE), MAX_SCALE_FRAC * max(abs(value), 1.0))
        if name not in selected_index:
            cov[idx, idx] = scale * scale
        scale_rows.append(
            {
                "parameter_index": idx,
                "parameter": name,
                "center_value": value,
                "proposal_sd": math.sqrt(max(cov[idx, idx], 0.0)),
                "provenance": provenance,
                "diagonal_curvature": curvature,
                "d362_curvature_status": row.get("curvature_status", ""),
            }
        )
    sym = 0.5 * (cov + cov.T)
    eigvals, eigvecs = np.linalg.eigh(sym)
    floored = np.maximum(eigvals, 1e-12)
    repaired = eigvecs @ np.diag(floored) @ eigvecs.T
    repaired = 0.5 * (repaired + repaired.T)
    return repaired, scale_rows


def clipped_to_bounds(d349: Any, mod: Any, vector: np.ndarray) -> tuple[np.ndarray, str]:
    out = vector.copy()
    issues: list[str] = []
    for idx, (lower, upper) in enumerate(d349.D309.bounds_for(mod, len(vector))):
        before = float(out[idx])
        after = before
        if math.isfinite(lower):
            after = max(after, lower + SUPPORT_EPS)
        if math.isfinite(upper):
            after = min(after, upper - SUPPORT_EPS)
        if after != before:
            issues.append(f"{idx}:{before}->{after}")
            out[idx] = after
    return out, ";".join(issues) if issues else "ok"


def deterministic_cloud(d349: Any, d356: Any, mod: Any, names: list[str], center: np.ndarray, cov: np.ndarray, base_lprob: float) -> tuple[list[dict[str, Any]], dict[str, Any], list[dict[str, Any]]]:
    rows: list[dict[str, Any]] = []
    root_rows: list[dict[str, Any]] = []
    for idx, name in enumerate(names):
        sd = math.sqrt(max(float(cov[idx, idx]), MIN_SCALE**2))
        for direction, sign in [("minus", -1), ("plus", 1)]:
            trial = center.copy()
            trial[idx] += sign * DET_SCALE * sd
            trial, clip_status = clipped_to_bounds(d349, mod, trial)
            guard_ok, guard_issues = d356.source_guard(names, trial)
            if guard_ok:
                comp = evaluate(d349.D309, mod, trial)
            else:
                comp = {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": f"source_guard:{guard_issues}"}
            gain = float(comp["lprob"] - base_lprob) if comp["all_finite"] else math.nan
            row = {
                "parameter_index": idx,
                "parameter": name,
                "direction": direction,
                "center_value": float(center[idx]),
                "proposal_sd": sd,
                "trial_value": float(trial[idx]),
                "source_guard_ok": guard_ok,
                "source_guard_issues": guard_issues,
                "clip_status": clip_status,
                "lprior": comp["lprior"],
                "llike": comp["llike"],
                "lprob": comp["lprob"],
                "gain_vs_center": gain,
                "all_finite": comp["all_finite"],
                "error": comp.get("error", ""),
            }
            rows.append(row)
            if name in ROOT_NAMES or not guard_ok:
                root_rows.append(row)
    summary = cloud_summary(rows, base_lprob)
    return rows, summary, root_rows


def random_cloud(d349: Any, d356: Any, mod: Any, names: list[str], center: np.ndarray, cov: np.ndarray, base_lprob: float) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    rng = np.random.default_rng(36501)
    eigvals, eigvecs = np.linalg.eigh(0.5 * (cov + cov.T))
    sqrt_cov = eigvecs @ np.diag(np.sqrt(np.maximum(eigvals, 1e-12)))
    rows: list[dict[str, Any]] = []
    for draw in range(RANDOM_DRAWS):
        trial = center + RANDOM_SCALE * (sqrt_cov @ rng.normal(size=len(names)))
        trial, clip_status = clipped_to_bounds(d349, mod, trial)
        guard_ok, guard_issues = d356.source_guard(names, trial)
        if guard_ok:
            comp = evaluate(d349.D309, mod, trial)
        else:
            comp = {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": f"source_guard:{guard_issues}"}
        gain = float(comp["lprob"] - base_lprob) if comp["all_finite"] else math.nan
        vals = values(names, trial)
        rows.append(
            {
                "draw": draw,
                "source_guard_ok": guard_ok,
                "source_guard_issues": guard_issues,
                "clip_status": clip_status,
                "lprior": comp["lprior"],
                "llike": comp["llike"],
                "lprob": comp["lprob"],
                "gain_vs_center": gain,
                "all_finite": comp["all_finite"],
                "error": comp.get("error", ""),
                "pac": vals.get("pac", math.nan),
                "lamb_cbl": vals.get("lamb_cbl", math.nan),
                "rho_z": vals.get("rho_z", math.nan),
                "rho": vals.get("rho", math.nan),
            }
        )
    return rows, cloud_summary(rows, base_lprob)


def cloud_summary(rows: list[dict[str, Any]], base_lprob: float) -> dict[str, Any]:
    total = len(rows)
    finite = [row for row in rows if row.get("all_finite")]
    guard_reject = [row for row in rows if not row.get("source_guard_ok")]
    gains = [safe_float(row.get("gain_vs_center")) for row in finite]
    improving = [g for g in gains if math.isfinite(g) and g > 1e-4]
    return {
        "points": total,
        "finite_count": len(finite),
        "finite_rate": len(finite) / max(1, total),
        "source_guard_reject_count": len(guard_reject),
        "source_guard_reject_rate": len(guard_reject) / max(1, total),
        "improving_count": len(improving),
        "improving_rate": len(improving) / max(1, total),
        "best_gain": max(gains) if gains else math.nan,
        "worst_gain": min(gains) if gains else math.nan,
        "base_lprob": base_lprob,
    }


def route(summary: dict[str, Any]) -> dict[str, str]:
    det_ok = (
        summary["det_finite_rate"] >= FINITE_RATE_PASS
        and summary["det_source_guard_reject_rate"] <= SOURCE_GUARD_REJECT_MAX
        and summary["det_improving_rate"] <= IMPROVE_RATE_MAX
        and summary["det_best_gain"] <= DET_BEST_GAIN_MAX
    )
    rand_ok = (
        summary["random_finite_rate"] >= RANDOM_FINITE_RATE_PASS
        and summary["random_source_guard_reject_rate"] <= SOURCE_GUARD_REJECT_MAX
        and summary["random_best_gain"] <= RANDOM_BEST_GAIN_MAX
    )
    evidence = (
        f"det_finite={summary['det_finite_rate']} det_guard={summary['det_source_guard_reject_rate']} "
        f"det_improve={summary['det_improving_rate']} det_best={summary['det_best_gain']} "
        f"random_finite={summary['random_finite_rate']} random_guard={summary['random_source_guard_reject_rate']} "
        f"random_best={summary['random_best_gain']} min_eig={summary['cov_min_eigenvalue']}"
    )
    if det_ok and rand_ok:
        return {
            "route": "appendix_k_full54_guarded_proposal_feasibility_pass",
            "status": "proposal_feasible",
            "evidence": evidence,
            "next_action": "plan bounded full-54 sampler smoke using D365 proposal",
            "nonclaim": "proposal cloud only; no full posterior convergence",
        }
    return {
        "route": "appendix_k_full54_guarded_proposal_feasibility_blocked_or_partial",
        "status": "blocked_or_partial",
        "evidence": evidence,
        "next_action": "repair root guards, diagonal scales, or selected/nonselected covariance bridge before full-54 sampler",
        "nonclaim": "no full-54 sampler nomination",
    }


def save_proposal(names: list[str], center: np.ndarray, cov: np.ndarray, scale_rows: list[dict[str, Any]], summary: dict[str, Any]) -> None:
    payload = {
        "parameter_names": names,
        "center_vector": center,
        "proposal_covariance": cov,
        "scale_rows": scale_rows,
        "summary": summary,
        "nonclaims": ["proposal_feasibility_only", "no_full54_posterior_convergence", "no_appendix_k_replication"],
    }
    PROPOSAL_JSON.write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    np.savez_compressed(PROPOSAL_NPZ, parameter_names=np.asarray(names, dtype=object), center_vector=center, proposal_covariance=cov)


def write_markdown(verdict: str, summary: dict[str, Any], route_row: dict[str, str]) -> None:
    PHASE_RESULT.write_text(
        "# D365 Phase Result: Appendix K Full-54 Guarded Proposal Feasibility\n\n"
        "Date: 2026-07-03 HKT\n\n"
        f"Verdict: `{verdict}`\n\n"
        "D365 built and tested a guarded full-54 proposal around the D361 "
        "Appendix K candidate. It did not run full-54 MCMC or certify posterior "
        "convergence.\n\n"
        "## Summary\n\n"
        f"- covariance min eigenvalue: `{summary.get('cov_min_eigenvalue')}`\n"
        f"- deterministic finite rate: `{summary.get('det_finite_rate')}`\n"
        f"- deterministic source-guard reject rate: `{summary.get('det_source_guard_reject_rate')}`\n"
        f"- deterministic best gain: `{summary.get('det_best_gain')}`\n"
        f"- random finite rate: `{summary.get('random_finite_rate')}`\n"
        f"- random source-guard reject rate: `{summary.get('random_source_guard_reject_rate')}`\n"
        f"- random best gain: `{summary.get('random_best_gain')}`\n\n"
        "## Route Decision\n\n"
        f"- Route: `{route_row.get('route')}`\n"
        f"- Status: `{route_row.get('status')}`\n"
        f"- Evidence: {route_row.get('evidence')}\n"
        f"- Next action: {route_row.get('next_action')}\n\n"
        "## Nonclaims\n\n"
        "D365 is proposal-feasibility evidence only. It is not full-54 posterior "
        "convergence, production MCMC, Appendix K replication, Dynare agreement, "
        "final BGS truth, paper-error proof, or committee readiness.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "# Senior-PI Readout D365\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"{route_row.get('evidence')}\n\n"
        f"Next: {route_row.get('next_action')}.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D365 Node: Appendix K Full-54 Guarded Proposal Feasibility\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in (RUN, LOCAL, NODE_DIR, Path(os.environ["MPLCONFIGDIR"]), Path(os.environ["NUMBA_CACHE_DIR"])):
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D365",
        "objective": "Appendix K full-54 guarded proposal feasibility",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": ["no_full54_posterior_convergence", "no_mcmc", "no_appendix_k_replication", "no_final_bgs_truth"],
    }
    try:
        required = [PLAN, D349_SCRIPT, D356_SCRIPT, D361_CANDIDATE, D361_CLOUD, D362_PROPOSAL_JSON, D362_PROPOSAL_NPZ, D362_DIAG, D364_RESULT]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            raise RuntimeError(f"missing required artifacts: {missing}")
        d364 = json.loads(D364_RESULT.read_text(encoding="utf-8"))
        if d364.get("route", {}).get("status") != "selected_subspace_support":
            raise RuntimeError("D364 did not provide selected-subspace support")

        d349 = load_module(D349_SCRIPT, "d365_d349")
        d356 = load_module(D356_SCRIPT, "d365_d356")
        d349.PKG = PKG
        d349.RUN = RUN
        d349.LOCAL = LOCAL
        d349.NODE_DIR = NODE_DIR
        d349.PLAN = PLAN
        d349.RESULT_JSON = RESULT_JSON
        d349.D309 = d349.load_module(d349.D309_SCRIPT, "d365_d349_d309")
        d349.D341 = d349.load_module(d349.D341_SCRIPT, "d365_d349_d341")
        d349.D341.D309 = d349.D309
        seed_info = next(item for item in d349.D309.SEEDS if item["seed"] == SEED_NAME)
        mod, loaded = d349.D309.setup_model(seed_info)

        names, center = load_candidate()
        prop_names, prop_center, selected, selected_cov, prop_meta = load_selected_proposal()
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if names != prior_names or prop_names != names or not np.allclose(center, prop_center, rtol=0, atol=1e-12):
            raise RuntimeError("parameter/candidate/proposal alignment failed")
        guard_ok, guard_issues = d356.source_guard(names, center)
        base = evaluate(d349.D309, mod, center)
        vals = values(names, center)
        baseline = {
            "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
            "source_guard_ok": guard_ok,
            "source_guard_issues": guard_issues,
            "lprior": base["lprior"],
            "llike": base["llike"],
            "lprob": base["lprob"],
            "all_finite": base["all_finite"],
            "pac": vals.get("pac", math.nan),
            "lamb_cbl": vals.get("lamb_cbl", math.nan),
            "rho_z": vals.get("rho_z", math.nan),
        }
        write_tsv(BASELINE_TSV, [baseline], list(baseline.keys()))
        if not guard_ok or not base["all_finite"]:
            raise RuntimeError(f"baseline failed guard={guard_ok}:{guard_issues} finite={base['all_finite']}")

        cov, scale_rows = construct_full_cov(names, center, selected, selected_cov)
        eigvals = np.linalg.eigvalsh(0.5 * (cov + cov.T))
        if not np.all(np.isfinite(eigvals)) or float(np.min(eigvals)) <= 0:
            raise RuntimeError(f"constructed covariance not PD: min_eig={np.min(eigvals) if eigvals.size else 'none'}")
        det_rows, det_summary, root_rows = deterministic_cloud(d349, d356, mod, names, center, cov, float(base["lprob"]))
        random_rows, random_summary = random_cloud(d349, d356, mod, names, center, cov, float(base["lprob"]))
        summary = {
            "loaded_rows": baseline["loaded_rows"],
            "baseline_lprob": base["lprob"],
            "cov_min_eigenvalue": float(np.min(eigvals)),
            "cov_max_eigenvalue": float(np.max(eigvals)),
            "cov_condition_abs": float(np.max(np.abs(eigvals)) / max(np.min(np.abs(eigvals)), 1e-300)),
            "selected_dimensions": len(selected),
            "full_dimensions": len(names),
            "det_finite_rate": det_summary["finite_rate"],
            "det_source_guard_reject_rate": det_summary["source_guard_reject_rate"],
            "det_improving_rate": det_summary["improving_rate"],
            "det_best_gain": det_summary["best_gain"],
            "det_worst_gain": det_summary["worst_gain"],
            "random_finite_rate": random_summary["finite_rate"],
            "random_source_guard_reject_rate": random_summary["source_guard_reject_rate"],
            "random_improving_rate": random_summary["improving_rate"],
            "random_best_gain": random_summary["best_gain"],
            "random_worst_gain": random_summary["worst_gain"],
            "d362_proposal_status": prop_meta.get("summary", {}).get("selected_covariance_status", ""),
        }
        route_row = route(summary)
        verdict = {
            "proposal_feasible": "D365_APPENDIX_K_FULL54_GUARDED_PROPOSAL_FEASIBILITY_PASS",
            "blocked_or_partial": "D365_APPENDIX_K_FULL54_GUARDED_PROPOSAL_FEASIBILITY_BLOCKED_OR_PARTIAL",
        }[route_row["status"]]

        save_proposal(names, center, cov, scale_rows, summary)
        write_tsv(SCALE_TSV, scale_rows, list(scale_rows[0].keys()) if scale_rows else ["parameter"])
        write_tsv(DETERMINISTIC_TSV, det_rows, list(det_rows[0].keys()) if det_rows else ["parameter"])
        write_tsv(ROOT_GUARD_TSV, root_rows, list(root_rows[0].keys()) if root_rows else ["parameter"])
        write_tsv(RANDOM_TSV, random_rows, list(random_rows[0].keys()) if random_rows else ["draw"])
        write_tsv(SUMMARY_TSV, [summary], list(summary.keys()))
        write_tsv(ROUTE_TSV, [{**route_row, "phase": "D365"}], ["phase", "route", "status", "evidence", "next_action", "nonclaim"])
        write_markdown(verdict, summary, route_row)
        result.update(
            {
                "verdict": verdict,
                "elapsed_seconds": time.time() - started,
                "baseline": baseline,
                "summary": summary,
                "route": route_row,
                "artifacts": {
                    "proposal_json": rel(PROPOSAL_JSON),
                    "proposal_npz": rel(PROPOSAL_NPZ),
                    "scale_table": rel(SCALE_TSV),
                    "deterministic_cloud": rel(DETERMINISTIC_TSV),
                    "random_cloud": rel(RANDOM_TSV),
                    "root_guard": rel(ROOT_GUARD_TSV),
                    "phase_result": rel(PHASE_RESULT),
                },
            }
        )
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D365_APPENDIX_K_FULL54_GUARDED_PROPOSAL_FEASIBILITY_BLOCKED",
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
        ("scale_table", SCALE_TSV),
        ("deterministic_cloud", DETERMINISTIC_TSV),
        ("random_cloud", RANDOM_TSV),
        ("root_guard", ROOT_GUARD_TSV),
        ("summary", SUMMARY_TSV),
        ("proposal_json", PROPOSAL_JSON),
        ("proposal_npz", PROPOSAL_NPZ),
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
    return 0 if result["route"]["status"] != "blocked_or_partial" else 2


if __name__ == "__main__":
    raise SystemExit(main())
