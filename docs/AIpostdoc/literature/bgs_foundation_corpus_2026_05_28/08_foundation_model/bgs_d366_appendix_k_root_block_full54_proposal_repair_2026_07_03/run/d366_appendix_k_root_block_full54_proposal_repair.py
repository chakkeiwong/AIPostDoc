#!/usr/bin/env python3
"""D366 Appendix K root-block repair for full-54 proposal feasibility."""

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

PLAN = ROOT / "docs/plans/bgs_d366_appendix_k_root_block_full54_proposal_repair_plan_2026_07_03.md"
D349_SCRIPT = BASE / "bgs_d349_appendix_ijk_constrained_source_continuation_2026_07_02/run/d349_appendix_ijk_constrained_source_continuation.py"
D356_SCRIPT = BASE / "bgs_d356_appendix_k_source_guarded_continuation_2026_07_02/run/d356_appendix_k_source_guarded_continuation.py"
D361_CANDIDATE = BASE / "bgs_d361_appendix_k_late_stage_boundary_closure_2026_07_03/local_outputs/appendix_k_extended_1983q1_2019q4_d361_late_stage_boundary_candidate.json"
D365_PROPOSAL_NPZ = BASE / "bgs_d365_appendix_k_full54_guarded_proposal_feasibility_2026_07_03/local_outputs/appendix_k_d365_full54_guarded_proposal.npz"
D365_SCALE = BASE / "bgs_d365_appendix_k_full54_guarded_proposal_feasibility_2026_07_03/run/d365_full54_proposal_scales.tsv"
D365_RANDOM = BASE / "bgs_d365_appendix_k_full54_guarded_proposal_feasibility_2026_07_03/run/d365_random_full54_cloud.tsv"
D365_RESULT = BASE / "bgs_d365_appendix_k_full54_guarded_proposal_feasibility_2026_07_03/run/d365_appendix_k_full54_guarded_proposal_feasibility_result.json"

RESULT_JSON = RUN / "d366_appendix_k_root_block_full54_proposal_repair_result.json"
BASELINE_TSV = RUN / "d366_baseline_screen.tsv"
SCALE_TSV = RUN / "d366_repaired_proposal_scales.tsv"
DETERMINISTIC_TSV = RUN / "d366_deterministic_full54_cloud.tsv"
RANDOM_TSV = RUN / "d366_random_full54_cloud.tsv"
ROOT_COMPARE_TSV = RUN / "d366_root_rejection_comparison.tsv"
SUMMARY_TSV = RUN / "d366_summary.tsv"
ROUTE_TSV = RUN / "d366_route_matrix.tsv"
MANIFEST_TSV = RUN / "d366_artifact_manifest.tsv"
PROPOSAL_JSON = LOCAL / "appendix_k_d366_root_block_full54_proposal.json"
PROPOSAL_NPZ = LOCAL / "appendix_k_d366_root_block_full54_proposal.npz"
PHASE_RESULT = PKG / "d366_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d366.md"
NODE_CARD = NODE_DIR / "d366_node_appendix_k_root_block_full54_proposal_repair.md"

SEED_NAME = "appendix_k_extended_1983q1_2019q4"
ROOT_PAIRS = [("rootb1", "rootb2"), ("rootk1", "rootk2")]
ROOT_NAMES = {"rootb1", "rootb2", "rootk1", "rootk2"}
MIN_ROOT_GAP = 0.003
ROOT_SD_MAX = 0.00045
RANDOM_DRAWS = 240
RANDOM_SCALE = 0.20
DET_SCALE = 0.50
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


def load_d365_proposal() -> tuple[list[str], np.ndarray, np.ndarray]:
    npz = np.load(D365_PROPOSAL_NPZ, allow_pickle=True)
    return [str(x) for x in npz["parameter_names"].tolist()], np.asarray(npz["center_vector"], dtype=float), np.asarray(npz["proposal_covariance"], dtype=float)


def values(names: list[str], vector: np.ndarray) -> dict[str, float]:
    return {name: float(vector[idx]) for idx, name in enumerate(names)}


def evaluate(d309: Any, mod: Any, vector: np.ndarray) -> dict[str, Any]:
    return d309.evaluate_components(mod, vector)


def repair_covariance(names: list[str], center: np.ndarray, cov: np.ndarray) -> tuple[np.ndarray, list[dict[str, Any]]]:
    repaired = np.array(cov, dtype=float, copy=True)
    scale_rows = {row["parameter"]: dict(row) for row in read_tsv(D365_SCALE)}
    vals = values(names, center)
    for a, b in ROOT_PAIRS:
        ia = names.index(a)
        ib = names.index(b)
        gap = abs(vals[a] - vals[b])
        sd = min(ROOT_SD_MAX, max(1e-6, 0.10 * max(gap - MIN_ROOT_GAP, 1e-6)))
        repaired[ia, :] = 0.0
        repaired[:, ia] = 0.0
        repaired[ib, :] = 0.0
        repaired[:, ib] = 0.0
        repaired[ia, ia] = sd * sd
        repaired[ib, ib] = sd * sd
        # Positive correlation moves roots together, reducing random gap erosion.
        repaired[ia, ib] = 0.80 * sd * sd
        repaired[ib, ia] = 0.80 * sd * sd
        for name in (a, b):
            row = scale_rows.get(name, {"parameter": name, "parameter_index": names.index(name), "center_value": vals[name]})
            row.update(
                {
                    "proposal_sd": sd,
                    "provenance": "d366_root_block_gap_preserving_repair",
                    "root_gap_at_center": gap,
                    "root_pair": f"{a}:{b}",
                }
            )
            scale_rows[name] = row
    sym = 0.5 * (repaired + repaired.T)
    eigvals, eigvecs = np.linalg.eigh(sym)
    floored = np.maximum(eigvals, 1e-12)
    repaired = eigvecs @ np.diag(floored) @ eigvecs.T
    repaired = 0.5 * (repaired + repaired.T)
    rows = []
    for idx, name in enumerate(names):
        row = scale_rows.get(name, {"parameter": name, "parameter_index": idx, "center_value": vals[name], "provenance": "d365_inherited"})
        row["parameter_index"] = idx
        row["parameter"] = name
        row["center_value"] = vals[name]
        row["proposal_sd"] = math.sqrt(max(float(repaired[idx, idx]), 0.0))
        rows.append(row)
    return repaired, rows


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


def cloud_summary(rows: list[dict[str, Any]]) -> dict[str, Any]:
    finite = [r for r in rows if r.get("all_finite")]
    guard = [r for r in rows if not r.get("source_guard_ok")]
    gains = [safe_float(r.get("gain_vs_center")) for r in finite]
    improving = [g for g in gains if math.isfinite(g) and g > 1e-4]
    return {
        "points": len(rows),
        "finite_count": len(finite),
        "finite_rate": len(finite) / max(1, len(rows)),
        "source_guard_reject_count": len(guard),
        "source_guard_reject_rate": len(guard) / max(1, len(rows)),
        "root_gap_reject_count": sum("root_gap_below" in str(r.get("source_guard_issues", "")) for r in guard),
        "improving_count": len(improving),
        "improving_rate": len(improving) / max(1, len(rows)),
        "best_gain": max(gains) if gains else math.nan,
        "worst_gain": min(gains) if gains else math.nan,
    }


def deterministic_cloud(d349: Any, d356: Any, mod: Any, names: list[str], center: np.ndarray, cov: np.ndarray, base_lprob: float) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for idx, name in enumerate(names):
        sd = math.sqrt(max(float(cov[idx, idx]), 1e-12))
        for direction, sign in [("minus", -1), ("plus", 1)]:
            trial = center.copy()
            trial[idx] += sign * DET_SCALE * sd
            trial, clip_status = clipped_to_bounds(d349, mod, trial)
            guard_ok, guard_issues = d356.source_guard(names, trial)
            if guard_ok:
                comp = evaluate(d349.D309, mod, trial)
            else:
                comp = {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": f"source_guard:{guard_issues}"}
            rows.append(
                {
                    "parameter_index": idx,
                    "parameter": name,
                    "direction": direction,
                    "proposal_sd": sd,
                    "trial_value": float(trial[idx]),
                    "source_guard_ok": guard_ok,
                    "source_guard_issues": guard_issues,
                    "clip_status": clip_status,
                    "lprior": comp["lprior"],
                    "llike": comp["llike"],
                    "lprob": comp["lprob"],
                    "gain_vs_center": float(comp["lprob"] - base_lprob) if comp["all_finite"] else math.nan,
                    "all_finite": comp["all_finite"],
                    "error": comp.get("error", ""),
                }
            )
    return rows


def random_cloud(d349: Any, d356: Any, mod: Any, names: list[str], center: np.ndarray, cov: np.ndarray, base_lprob: float) -> list[dict[str, Any]]:
    rng = np.random.default_rng(36601)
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
                "gain_vs_center": float(comp["lprob"] - base_lprob) if comp["all_finite"] else math.nan,
                "all_finite": comp["all_finite"],
                "error": comp.get("error", ""),
                "rootb_gap": abs(vals["rootb1"] - vals["rootb2"]),
                "rootk_gap": abs(vals["rootk1"] - vals["rootk2"]),
                "pac": vals.get("pac", math.nan),
                "lamb_cbl": vals.get("lamb_cbl", math.nan),
                "rho_z": vals.get("rho_z", math.nan),
                "rho": vals.get("rho", math.nan),
            }
        )
    return rows


def d365_root_reject_count() -> int:
    rows = read_tsv(D365_RANDOM)
    return sum("root_gap_below" in row.get("source_guard_issues", "") for row in rows if row.get("source_guard_ok") != "True")


def classify(summary: dict[str, Any]) -> dict[str, str]:
    root_reduction = 1.0 - summary["random_root_gap_reject_count"] / max(1, summary["d365_root_gap_reject_count"])
    det_ok = summary["det_finite_rate"] >= 0.95 and summary["det_source_guard_reject_rate"] <= 0.05 and summary["det_improving_rate"] <= 0.25 and summary["det_best_gain"] <= 1.0
    rand_ok = summary["random_finite_rate"] >= 0.85 and summary["random_source_guard_reject_rate"] <= 0.05 and summary["random_best_gain"] <= 2.0
    reduction_ok = root_reduction >= 0.80
    evidence = (
        f"det_finite={summary['det_finite_rate']} det_guard={summary['det_source_guard_reject_rate']} "
        f"random_finite={summary['random_finite_rate']} random_guard={summary['random_source_guard_reject_rate']} "
        f"root_reduction={root_reduction} random_best={summary['random_best_gain']}"
    )
    if det_ok and rand_ok and reduction_ok:
        return {
            "route": "appendix_k_root_block_full54_proposal_repair_pass",
            "status": "proposal_repaired",
            "evidence": evidence,
            "next_action": "plan bounded full-54 sampler smoke using D366 repaired proposal",
            "nonclaim": "proposal repair only; no full posterior convergence",
        }
    return {
        "route": "appendix_k_root_block_full54_proposal_repair_blocked_or_partial",
        "status": "blocked_or_partial",
        "evidence": evidence,
        "next_action": "treat full-54 random proposal as blocked by source-root parameterization or design stricter transformed-root proposal",
        "nonclaim": "no full-54 sampler nomination",
    }


def save_outputs(names: list[str], center: np.ndarray, cov: np.ndarray, scale_rows: list[dict[str, Any]], summary: dict[str, Any]) -> None:
    payload = {
        "parameter_names": names,
        "center_vector": center,
        "proposal_covariance": cov,
        "scale_rows": scale_rows,
        "summary": summary,
        "nonclaims": ["proposal_repair_only", "no_full54_posterior_convergence"],
    }
    PROPOSAL_JSON.write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    np.savez_compressed(PROPOSAL_NPZ, parameter_names=np.asarray(names, dtype=object), center_vector=center, proposal_covariance=cov)


def write_markdown(verdict: str, summary: dict[str, Any], route: dict[str, str]) -> None:
    PHASE_RESULT.write_text(
        "# D366 Phase Result: Appendix K Root-Block Full-54 Proposal Repair\n\n"
        "Date: 2026-07-03 HKT\n\n"
        f"Verdict: `{verdict}`\n\n"
        "D366 repaired the D365 full-54 proposal by shrinking and coupling QE "
        "root-pair movement. It did not run full-54 MCMC or certify posterior "
        "convergence.\n\n"
        f"- D365 root-gap rejects: `{summary.get('d365_root_gap_reject_count')}`\n"
        f"- D366 random root-gap rejects: `{summary.get('random_root_gap_reject_count')}`\n"
        f"- D366 random finite rate: `{summary.get('random_finite_rate')}`\n"
        f"- D366 random source-guard reject rate: `{summary.get('random_source_guard_reject_rate')}`\n"
        f"- D366 random best gain: `{summary.get('random_best_gain')}`\n\n"
        "## Route Decision\n\n"
        f"- Route: `{route.get('route')}`\n"
        f"- Status: `{route.get('status')}`\n"
        f"- Evidence: {route.get('evidence')}\n"
        f"- Next action: {route.get('next_action')}\n\n"
        "## Nonclaims\n\n"
        "D366 is proposal-repair evidence only, not full posterior convergence, "
        "Appendix K replication, Dynare agreement, final BGS truth, or committee "
        "readiness.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "# Senior-PI Readout D366\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"{route.get('evidence')}\n\n"
        f"Next: {route.get('next_action')}.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D366 Node: Root-Block Full-54 Proposal Repair\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in (RUN, LOCAL, NODE_DIR, Path(os.environ["MPLCONFIGDIR"]), Path(os.environ["NUMBA_CACHE_DIR"])):
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D366",
        "objective": "Appendix K root-block full-54 proposal repair",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": ["no_full54_posterior_convergence", "no_mcmc", "no_appendix_k_replication"],
    }
    try:
        required = [PLAN, D349_SCRIPT, D356_SCRIPT, D361_CANDIDATE, D365_PROPOSAL_NPZ, D365_RANDOM, D365_RESULT, D365_SCALE]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            raise RuntimeError(f"missing required artifacts: {missing}")
        d349 = load_module(D349_SCRIPT, "d366_d349")
        d356 = load_module(D356_SCRIPT, "d366_d356")
        d349.PKG = PKG
        d349.RUN = RUN
        d349.LOCAL = LOCAL
        d349.NODE_DIR = NODE_DIR
        d349.PLAN = PLAN
        d349.RESULT_JSON = RESULT_JSON
        d349.D309 = d349.load_module(d349.D309_SCRIPT, "d366_d349_d309")
        d349.D341 = d349.load_module(d349.D341_SCRIPT, "d366_d349_d341")
        d349.D341.D309 = d349.D309
        seed_info = next(item for item in d349.D309.SEEDS if item["seed"] == SEED_NAME)
        mod, loaded = d349.D309.setup_model(seed_info)

        names, center = load_candidate()
        prop_names, prop_center, d365_cov = load_d365_proposal()
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if names != prior_names or prop_names != names or not np.allclose(center, prop_center, rtol=0, atol=1e-12):
            raise RuntimeError("candidate/proposal/model alignment failed")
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
            "rootb_gap": abs(vals["rootb1"] - vals["rootb2"]),
            "rootk_gap": abs(vals["rootk1"] - vals["rootk2"]),
        }
        write_tsv(BASELINE_TSV, [baseline], list(baseline.keys()))
        if not guard_ok or not base["all_finite"]:
            raise RuntimeError(f"baseline failed guard={guard_ok}:{guard_issues} finite={base['all_finite']}")

        repaired_cov, scale_rows = repair_covariance(names, center, d365_cov)
        eigvals = np.linalg.eigvalsh(0.5 * (repaired_cov + repaired_cov.T))
        if not np.all(np.isfinite(eigvals)) or float(np.min(eigvals)) <= 0:
            raise RuntimeError(f"repaired covariance not PD: min_eig={float(np.min(eigvals)) if eigvals.size else 'none'}")
        det_rows = deterministic_cloud(d349, d356, mod, names, center, repaired_cov, float(base["lprob"]))
        rand_rows = random_cloud(d349, d356, mod, names, center, repaired_cov, float(base["lprob"]))
        det = cloud_summary(det_rows)
        rand = cloud_summary(rand_rows)
        d365_roots = d365_root_reject_count()
        summary = {
            "baseline_lprob": base["lprob"],
            "cov_min_eigenvalue": float(np.min(eigvals)),
            "cov_max_eigenvalue": float(np.max(eigvals)),
            "d365_root_gap_reject_count": d365_roots,
            "det_finite_rate": det["finite_rate"],
            "det_source_guard_reject_rate": det["source_guard_reject_rate"],
            "det_improving_rate": det["improving_rate"],
            "det_best_gain": det["best_gain"],
            "random_finite_rate": rand["finite_rate"],
            "random_source_guard_reject_rate": rand["source_guard_reject_rate"],
            "random_root_gap_reject_count": rand["root_gap_reject_count"],
            "random_improving_rate": rand["improving_rate"],
            "random_best_gain": rand["best_gain"],
            "random_worst_gain": rand["worst_gain"],
        }
        route = classify(summary)
        verdict = {
            "proposal_repaired": "D366_APPENDIX_K_ROOT_BLOCK_FULL54_PROPOSAL_REPAIR_PASS",
            "blocked_or_partial": "D366_APPENDIX_K_ROOT_BLOCK_FULL54_PROPOSAL_REPAIR_BLOCKED_OR_PARTIAL",
        }[route["status"]]
        save_outputs(names, center, repaired_cov, scale_rows, summary)
        root_compare = [
            {"metric": "d365_root_gap_reject_count", "value": d365_roots},
            {"metric": "d366_random_root_gap_reject_count", "value": rand["root_gap_reject_count"]},
            {"metric": "root_reject_reduction", "value": 1.0 - rand["root_gap_reject_count"] / max(1, d365_roots)},
        ]
        write_tsv(SCALE_TSV, scale_rows, list(scale_rows[0].keys()) if scale_rows else ["parameter"])
        write_tsv(DETERMINISTIC_TSV, det_rows, list(det_rows[0].keys()) if det_rows else ["parameter"])
        write_tsv(RANDOM_TSV, rand_rows, list(rand_rows[0].keys()) if rand_rows else ["draw"])
        write_tsv(ROOT_COMPARE_TSV, root_compare, ["metric", "value"])
        write_tsv(SUMMARY_TSV, [summary], list(summary.keys()))
        write_tsv(ROUTE_TSV, [{**route, "phase": "D366"}], ["phase", "route", "status", "evidence", "next_action", "nonclaim"])
        write_markdown(verdict, summary, route)
        result.update(
            {
                "verdict": verdict,
                "elapsed_seconds": time.time() - started,
                "baseline": baseline,
                "summary": summary,
                "route": route,
                "artifacts": {
                    "proposal_json": rel(PROPOSAL_JSON),
                    "proposal_npz": rel(PROPOSAL_NPZ),
                    "random_cloud": rel(RANDOM_TSV),
                    "root_compare": rel(ROOT_COMPARE_TSV),
                    "phase_result": rel(PHASE_RESULT),
                },
            }
        )
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D366_APPENDIX_K_ROOT_BLOCK_FULL54_PROPOSAL_REPAIR_BLOCKED",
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
        ("scales", SCALE_TSV),
        ("deterministic", DETERMINISTIC_TSV),
        ("random", RANDOM_TSV),
        ("root_compare", ROOT_COMPARE_TSV),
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
