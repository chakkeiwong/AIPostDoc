#!/usr/bin/env python3
"""D363 Appendix K regularized proposal sampler smoke.

This is a bounded mechanics diagnostic. It uses the D361 candidate and D362
regularized SVD proposal to test short random-walk acceptance/finiteness only.
It does not claim posterior convergence or Appendix K replication.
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

os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))

PLAN = ROOT / "docs/plans/bgs_d363_appendix_k_regularized_sampler_smoke_plan_2026_07_03.md"
D349_SCRIPT = BASE / "bgs_d349_appendix_ijk_constrained_source_continuation_2026_07_02/run/d349_appendix_ijk_constrained_source_continuation.py"
D356_SCRIPT = BASE / "bgs_d356_appendix_k_source_guarded_continuation_2026_07_02/run/d356_appendix_k_source_guarded_continuation.py"
D361_CANDIDATE = BASE / "bgs_d361_appendix_k_late_stage_boundary_closure_2026_07_03/local_outputs/appendix_k_extended_1983q1_2019q4_d361_late_stage_boundary_candidate.json"
D362_PROPOSAL_JSON = BASE / "bgs_d362_appendix_k_mode_covariance_preflight_2026_07_03/local_outputs/appendix_k_d361_d362_mode_covariance_preflight.json"
D362_PROPOSAL_NPZ = BASE / "bgs_d362_appendix_k_mode_covariance_preflight_2026_07_03/local_outputs/appendix_k_d361_d362_mode_covariance_preflight.npz"

RESULT_JSON = RUN / "d363_appendix_k_regularized_sampler_smoke_result.json"
BASELINE_TSV = RUN / "d363_baseline_screen.tsv"
TRACE_TSV = RUN / "d363_sampler_trace.tsv"
CHAIN_TSV = RUN / "d363_chain_summary.tsv"
PARAM_TSV = RUN / "d363_parameter_summary.tsv"
WATCHED_TSV = RUN / "d363_watched_parameter_ranges.tsv"
REJECTION_TSV = RUN / "d363_rejection_classification.tsv"
ROUTE_TSV = RUN / "d363_route_matrix.tsv"
MANIFEST_TSV = RUN / "d363_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d363_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d363.md"
NODE_CARD = NODE_DIR / "d363_node_appendix_k_regularized_sampler_smoke.md"

SEED_NAME = "appendix_k_extended_1983q1_2019q4"
WATCHED = ["pac", "lamb_cbl", "sig_cbl", "rho_z", "rho_g", "LEV", "sig_l", "rho_w"]
CHAIN_SEEDS = [36301, 36302, 36303]
STEPS = 240
BURN = 40
PROPOSAL_SCALE = 0.35
MIN_ACCEPTANCE = 0.02
MAX_ACCEPTANCE = 0.80
MIN_FINITE_PROPOSAL_RATE = 0.80
MAX_SOURCE_GUARD_REJECT_RATE = 0.05
MAX_BEST_GAIN = 2.0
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


def load_candidate() -> tuple[list[str], np.ndarray, dict[str, Any]]:
    payload = json.loads(D361_CANDIDATE.read_text(encoding="utf-8"))
    return [str(x) for x in payload["parameter_names"]], np.asarray(payload["candidate_vector"], dtype=float), payload


def load_proposal() -> tuple[list[str], np.ndarray, list[str], np.ndarray, dict[str, float], dict[str, Any]]:
    meta = json.loads(D362_PROPOSAL_JSON.read_text(encoding="utf-8"))
    npz = np.load(D362_PROPOSAL_NPZ, allow_pickle=True)
    all_names = [str(x) for x in npz["parameter_names"].tolist()]
    center = np.asarray(npz["center_vector"], dtype=float)
    selected = [str(x) for x in npz["selected_parameters"].tolist()]
    cov = np.asarray(npz["selected_covariance"], dtype=float)
    step_names = [str(x) for x in npz["proposal_step_names"].tolist()]
    steps = [float(x) for x in np.asarray(npz["proposal_steps"], dtype=float).tolist()]
    return all_names, center, selected, cov, dict(zip(step_names, steps)), meta


def values(names: list[str], vector: np.ndarray) -> dict[str, float]:
    return {name: float(vector[i]) for i, name in enumerate(names)}


def evaluate(d309: Any, mod: Any, vector: np.ndarray) -> dict[str, Any]:
    return d309.evaluate_components(mod, vector)


def clipped_to_bounds(d349: Any, mod: Any, vector: np.ndarray) -> tuple[np.ndarray, str]:
    bounds = d349.D309.bounds_for(mod, len(vector))
    out = vector.copy()
    issues: list[str] = []
    for idx, (lower, upper) in enumerate(bounds):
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


def embed_selected(names: list[str], selected: list[str], step: np.ndarray) -> np.ndarray:
    out = np.zeros(len(names), dtype=float)
    for j, name in enumerate(selected):
        out[names.index(name)] = float(step[j])
    return out


def proposal_cholesky(cov: np.ndarray) -> tuple[np.ndarray, str]:
    sym = 0.5 * (cov + cov.T)
    eigvals, eigvecs = np.linalg.eigh(sym)
    min_eig = float(np.min(eigvals))
    if min_eig <= 0:
        eigvals = np.maximum(eigvals, 1e-12)
        status = f"eigen_floor_applied:min_eig={min_eig:.6g}"
    else:
        status = f"pd:min_eig={min_eig:.6g}"
    sqrt_cov = eigvecs @ np.diag(np.sqrt(eigvals))
    return sqrt_cov, status


def run_chain(
    d349: Any,
    d356: Any,
    mod: Any,
    names: list[str],
    center: np.ndarray,
    selected: list[str],
    sqrt_cov: np.ndarray,
    chain_seed: int,
    base_lprob: float,
) -> tuple[dict[str, Any], list[dict[str, Any]], list[np.ndarray], list[float], dict[str, int]]:
    rng = np.random.default_rng(chain_seed)
    current = center.copy()
    current_eval = evaluate(d349.D309, mod, current)
    if not current_eval["all_finite"]:
        raise RuntimeError(f"chain start nonfinite: {current_eval['error']}")
    trace_rows: list[dict[str, Any]] = []
    draws: list[np.ndarray] = []
    lprobs: list[float] = []
    rejects = {"source_guard": 0, "nonfinite": 0, "exception": 0, "mh_reject": 0}
    accepted = 0
    finite_proposals = 0
    proposal_norms: list[float] = []
    best_lprob = float(current_eval["lprob"])
    best_gain = 0.0

    for step_idx in range(1, STEPS + 1):
        selected_step = PROPOSAL_SCALE * (sqrt_cov @ rng.normal(size=len(selected)))
        proposal = current + embed_selected(names, selected, selected_step)
        proposal, clip_status = clipped_to_bounds(d349, mod, proposal)
        guard_ok, guard_issues = d356.source_guard(names, proposal)
        accept = False
        proposal_lprob = math.nan
        error = ""
        reason = ""
        if not guard_ok:
            rejects["source_guard"] += 1
            reason = f"source_guard:{guard_issues}"
        else:
            try:
                prop_eval = evaluate(d349.D309, mod, proposal)
                proposal_lprob = float(prop_eval["lprob"])
                if prop_eval["all_finite"] and math.isfinite(proposal_lprob):
                    finite_proposals += 1
                    log_alpha = proposal_lprob - float(current_eval["lprob"])
                    accept = bool(log_alpha >= 0 or math.log(rng.uniform()) < log_alpha)
                    if accept:
                        current = proposal
                        current_eval = prop_eval
                        accepted += 1
                        reason = "accepted"
                    else:
                        rejects["mh_reject"] += 1
                        reason = "mh_reject"
                else:
                    rejects["nonfinite"] += 1
                    reason = "nonfinite"
                    error = prop_eval.get("error", "")
            except Exception as exc:  # noqa: BLE001
                rejects["exception"] += 1
                reason = "exception"
                error = f"{type(exc).__name__}: {exc}"

        current_lprob = float(current_eval["lprob"])
        best_lprob = max(best_lprob, current_lprob)
        best_gain = best_lprob - base_lprob
        proposal_norms.append(float(np.linalg.norm(selected_step)))
        if step_idx > BURN:
            draws.append(current.copy())
            lprobs.append(current_lprob)
        vals = values(names, current)
        trace_rows.append(
            {
                "chain_seed": chain_seed,
                "step": step_idx,
                "accepted": accept,
                "reason": reason,
                "proposal_lprob": proposal_lprob,
                "current_lprob": current_lprob,
                "gain_vs_start": current_lprob - base_lprob,
                "best_gain_vs_start": best_gain,
                "proposal_norm_selected": proposal_norms[-1],
                "clip_status": clip_status,
                "error": error,
                "pac": vals.get("pac", math.nan),
                "lamb_cbl": vals.get("lamb_cbl", math.nan),
                "sig_cbl": vals.get("sig_cbl", math.nan),
                "rho_z": vals.get("rho_z", math.nan),
                "rho_g": vals.get("rho_g", math.nan),
                "LEV": vals.get("LEV", math.nan),
            }
        )

    acceptance = accepted / max(1, STEPS)
    finite_rate = finite_proposals / max(1, STEPS)
    summary = {
        "chain_seed": chain_seed,
        "steps": STEPS,
        "burn": BURN,
        "stored_draws": len(draws),
        "accepted_moves": accepted,
        "acceptance_fraction": acceptance,
        "finite_proposal_rate": finite_rate,
        "source_guard_reject_rate": rejects["source_guard"] / max(1, STEPS),
        "nonfinite_reject_rate": rejects["nonfinite"] / max(1, STEPS),
        "exception_reject_rate": rejects["exception"] / max(1, STEPS),
        "mh_reject_rate": rejects["mh_reject"] / max(1, STEPS),
        "start_lprob": base_lprob,
        "final_lprob": float(current_eval["lprob"]),
        "best_lprob": best_lprob,
        "best_gain_vs_start": best_gain,
        "log_prob_all_finite": bool(np.isfinite(lprobs).all()) if lprobs else False,
        "proposal_norm_median": float(np.median(proposal_norms)) if proposal_norms else math.nan,
        "proposal_norm_q95": float(np.quantile(proposal_norms, 0.95)) if proposal_norms else math.nan,
    }
    return summary, trace_rows, draws, lprobs, rejects


def parameter_summaries(names: list[str], chain_draws: dict[int, list[np.ndarray]], chain_lprobs: dict[int, list[float]]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    param_rows: list[dict[str, Any]] = []
    watched_rows: list[dict[str, Any]] = []
    for seed, draws in chain_draws.items():
        if not draws:
            continue
        arr = np.asarray(draws, dtype=float)
        for idx, name in enumerate(names):
            series = arr[:, idx]
            if name in WATCHED:
                watched_rows.append(
                    {
                        "chain_seed": seed,
                        "parameter": name,
                        "min": float(np.min(series)),
                        "q05": float(np.quantile(series, 0.05)),
                        "q50": float(np.quantile(series, 0.50)),
                        "q95": float(np.quantile(series, 0.95)),
                        "max": float(np.max(series)),
                        "sd": float(np.std(series)),
                    }
                )
            param_rows.append(
                {
                    "chain_seed": seed,
                    "parameter": name,
                    "mean": float(np.mean(series)),
                    "sd": float(np.std(series)),
                    "q05": float(np.quantile(series, 0.05)),
                    "q50": float(np.quantile(series, 0.50)),
                    "q95": float(np.quantile(series, 0.95)),
                }
            )
    return param_rows, watched_rows


def classify_route(chain_rows: list[dict[str, Any]], watched_rows: list[dict[str, Any]], base_lprob: float) -> dict[str, str]:
    all_finite = all(bool(row["log_prob_all_finite"]) for row in chain_rows)
    moving = all(int(row["accepted_moves"]) > 0 for row in chain_rows)
    acceptance_ok = all(MIN_ACCEPTANCE <= float(row["acceptance_fraction"]) <= MAX_ACCEPTANCE for row in chain_rows)
    finite_ok = all(float(row["finite_proposal_rate"]) >= MIN_FINITE_PROPOSAL_RATE for row in chain_rows)
    guard_ok = all(float(row["source_guard_reject_rate"]) <= MAX_SOURCE_GUARD_REJECT_RATE for row in chain_rows)
    best_gain = max((float(row["best_gain_vs_start"]) for row in chain_rows), default=math.inf)
    best_gain_ok = best_gain <= MAX_BEST_GAIN
    boundary_note = "pac_lamb_cbl_remain_near_zero_source_sensitive"
    watched_min = {row["parameter"]: min(float(x["min"]) for x in watched_rows if x["parameter"] == row["parameter"]) for row in watched_rows}
    boundary_collapse = False
    for name in ["pac", "lamb_cbl", "sig_cbl"]:
        if name in watched_min and watched_min[name] <= 1e-6:
            boundary_collapse = True
    pass_gate = all_finite and moving and acceptance_ok and finite_ok and guard_ok and best_gain_ok and not boundary_collapse
    weak_gate = all_finite and moving and finite_ok and guard_ok and not boundary_collapse
    evidence = (
        f"chains={len(chain_rows)} all_finite={all_finite} moving={moving} "
        f"acceptance={[round(float(r['acceptance_fraction']),4) for r in chain_rows]} "
        f"finite={[round(float(r['finite_proposal_rate']),4) for r in chain_rows]} "
        f"guard_reject={[round(float(r['source_guard_reject_rate']),4) for r in chain_rows]} "
        f"best_gain={best_gain} base_lprob={base_lprob} boundary={boundary_note}"
    )
    if pass_gate:
        return {
            "route": "appendix_k_regularized_sampler_smoke_pass_with_boundary_caveat",
            "status": "weak_pass",
            "evidence": evidence,
            "next_action": "plan bounded Appendix K posterior/convergence dossier; keep pac/lamb_cbl caveat live",
            "nonclaim": "smoke mechanics only; no convergence or replication",
        }
    if weak_gate:
        return {
            "route": "appendix_k_sampler_smoke_mechanics_weak_boundary_or_tuning_issue",
            "status": "weak_partial",
            "evidence": evidence,
            "next_action": "repair proposal scale or boundary treatment before convergence dossier",
            "nonclaim": "finite moving sampler is not convergence",
        }
    return {
        "route": "appendix_k_regularized_sampler_smoke_blocked",
        "status": "blocked",
        "evidence": evidence,
        "next_action": "classify failure: proposal scale, boundary collapse, source guard, or pydsge runtime mechanics",
        "nonclaim": "no sampler mechanics certificate",
    }


def write_markdown(verdict: str, baseline: dict[str, Any], route: dict[str, str], chain_rows: list[dict[str, Any]], artifacts: dict[str, str]) -> None:
    PHASE_RESULT.write_text(
        "# D363 Phase Result: Appendix K Regularized Sampler Smoke\n\n"
        "Date: 2026-07-03 HKT\n\n"
        f"Verdict: `{verdict}`\n\n"
        "D363 ran a bounded random-walk sampler smoke test around the D361 "
        "Appendix K candidate using the D362 regularized SVD proposal. It did "
        "not edit source YAML/data/model files and did not run production MCMC, "
        "counterfactuals, Appendix table/figure replication, or final BGS truth claims.\n\n"
        "## Baseline\n\n"
        f"- lprior: `{baseline.get('lprior')}`\n"
        f"- llike: `{baseline.get('llike')}`\n"
        f"- lprob: `{baseline.get('lprob')}`\n"
        f"- source guard: `{baseline.get('source_guard_ok')}:{baseline.get('source_guard_issues')}`\n"
        f"- pac: `{baseline.get('pac')}`\n"
        f"- lamb_cbl: `{baseline.get('lamb_cbl')}`\n\n"
        "## Chain Summary\n\n"
        + "\n".join(
            f"- seed `{row['chain_seed']}`: acceptance `{row['acceptance_fraction']}`, finite proposal rate `{row['finite_proposal_rate']}`, best gain `{row['best_gain_vs_start']}`"
            for row in chain_rows
        )
        + "\n\n"
        "## Route Decision\n\n"
        f"- Route: `{route.get('route')}`\n"
        f"- Status: `{route.get('status')}`\n"
        f"- Evidence: {route.get('evidence')}\n"
        f"- Next action: {route.get('next_action')}\n\n"
        "## Artifacts\n\n"
        f"- Result JSON: `{artifacts.get('result_json')}`\n"
        f"- Chain summary: `{artifacts.get('chain_summary')}`\n"
        f"- Trace: `{artifacts.get('trace')}`\n"
        f"- Watched ranges: `{artifacts.get('watched')}`\n\n"
        "## Nonclaims\n\n"
        "D363 is not posterior convergence, posterior validity, production MCMC, "
        "Appendix K replication, Dynare agreement, final BGS truth, paper-error "
        "proof, or committee submission readiness.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "# Senior-PI Readout D363\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Route: `{route.get('route')}`. {route.get('evidence')}\n\n"
        f"Next: {route.get('next_action')}.\n\n"
        "Boundary caveat remains live: `pac` and `lamb_cbl` are near zero "
        "relative to the published calibration/prior anchors.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D363 Node: Appendix K Regularized Sampler Smoke\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Evidence: `{artifacts.get('result_json')}`.\n\n"
        "Interpretation: bounded sampler mechanics only; convergence and "
        "Appendix K replication remain separate gates.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in (RUN, LOCAL, NODE_DIR, Path(os.environ["MPLCONFIGDIR"]), Path(os.environ["NUMBA_CACHE_DIR"])):
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D363",
        "objective": "Appendix K regularized sampler smoke",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "runtime": {
            "chain_seeds": CHAIN_SEEDS,
            "steps": STEPS,
            "burn": BURN,
            "proposal_scale": PROPOSAL_SCALE,
        },
        "thresholds": {
            "min_acceptance": MIN_ACCEPTANCE,
            "max_acceptance": MAX_ACCEPTANCE,
            "min_finite_proposal_rate": MIN_FINITE_PROPOSAL_RATE,
            "max_source_guard_reject_rate": MAX_SOURCE_GUARD_REJECT_RATE,
            "max_best_gain": MAX_BEST_GAIN,
        },
        "nonclaims": [
            "no_posterior_convergence",
            "no_posterior_validity",
            "no_production_mcmc",
            "no_appendix_k_replication",
            "no_dynare_agreement",
            "no_final_bgs_truth",
            "no_paper_error_proof",
            "no_committee_submission_readiness",
        ],
    }
    try:
        required = [PLAN, D349_SCRIPT, D356_SCRIPT, D361_CANDIDATE, D362_PROPOSAL_JSON, D362_PROPOSAL_NPZ]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            raise RuntimeError(f"missing required artifacts: {missing}")

        d349 = load_module(D349_SCRIPT, "d363_d349")
        d356 = load_module(D356_SCRIPT, "d363_d356")
        d349.PKG = PKG
        d349.RUN = RUN
        d349.LOCAL = LOCAL
        d349.NODE_DIR = NODE_DIR
        d349.PLAN = PLAN
        d349.RESULT_JSON = RESULT_JSON
        d349.D309 = d349.load_module(d349.D309_SCRIPT, "d363_d349_d309")
        d349.D341 = d349.load_module(d349.D341_SCRIPT, "d363_d349_d341")
        d349.D341.D309 = d349.D309
        seed_info = next(item for item in d349.D309.SEEDS if item["seed"] == SEED_NAME)
        mod, loaded = d349.D309.setup_model(seed_info)

        cand_names, cand_vector, cand_payload = load_candidate()
        prop_names, prop_center, selected, cov, prop_steps, prop_meta = load_proposal()
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if cand_names != prior_names:
            raise RuntimeError("D361 candidate names do not match live pydsge prior names")
        if prop_names != cand_names:
            raise RuntimeError("D362 proposal parameter names do not match D361 candidate names")
        if not np.allclose(prop_center, cand_vector, rtol=0, atol=1e-12):
            raise RuntimeError("D362 proposal center differs from D361 candidate")
        if cov.shape != (len(selected), len(selected)):
            raise RuntimeError(f"D362 covariance shape mismatch: {cov.shape} for selected={len(selected)}")

        guard_ok, guard_issues = d356.source_guard(cand_names, cand_vector)
        base = evaluate(d349.D309, mod, cand_vector)
        vals = values(cand_names, cand_vector)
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
            "sig_cbl": vals.get("sig_cbl", math.nan),
            "rho_z": vals.get("rho_z", math.nan),
            "rho_g": vals.get("rho_g", math.nan),
            "LEV": vals.get("LEV", math.nan),
            "d361_candidate": rel(D361_CANDIDATE),
            "d362_proposal": rel(D362_PROPOSAL_NPZ),
            "d361_sha256": sha256(D361_CANDIDATE),
            "d362_npz_sha256": sha256(D362_PROPOSAL_NPZ),
            "error": base.get("error", ""),
        }
        write_tsv(BASELINE_TSV, [baseline], list(baseline.keys()))
        if not guard_ok:
            raise RuntimeError(f"baseline source guard failed: {guard_issues}")
        if not base["all_finite"]:
            raise RuntimeError(f"baseline posterior kernel nonfinite: {base.get('error', '')}")

        sqrt_cov, sqrt_status = proposal_cholesky(cov)
        all_trace: list[dict[str, Any]] = []
        chain_rows: list[dict[str, Any]] = []
        rejection_rows: list[dict[str, Any]] = []
        chain_draws: dict[int, list[np.ndarray]] = {}
        chain_lprobs: dict[int, list[float]] = {}
        for seed in CHAIN_SEEDS:
            summary, trace_rows, draws, lprobs, rejects = run_chain(
                d349=d349,
                d356=d356,
                mod=mod,
                names=cand_names,
                center=cand_vector,
                selected=selected,
                sqrt_cov=sqrt_cov,
                chain_seed=seed,
                base_lprob=float(base["lprob"]),
            )
            summary["proposal_sqrt_status"] = sqrt_status
            chain_rows.append(summary)
            all_trace.extend(trace_rows)
            chain_draws[seed] = draws
            chain_lprobs[seed] = lprobs
            for reason, count in rejects.items():
                rejection_rows.append({"chain_seed": seed, "reason": reason, "count": count, "rate": count / max(1, STEPS)})

        param_rows, watched_rows = parameter_summaries(cand_names, chain_draws, chain_lprobs)
        route = classify_route(chain_rows, watched_rows, float(base["lprob"]))
        verdict = {
            "weak_pass": "D363_APPENDIX_K_REGULARIZED_SAMPLER_SMOKE_PASS_WITH_BOUNDARY_CAVEAT",
            "weak_partial": "D363_APPENDIX_K_REGULARIZED_SAMPLER_SMOKE_WEAK_PARTIAL",
            "blocked": "D363_APPENDIX_K_REGULARIZED_SAMPLER_SMOKE_BLOCKED",
        }[route["status"]]

        write_tsv(TRACE_TSV, all_trace, list(all_trace[0].keys()) if all_trace else ["chain_seed"])
        write_tsv(CHAIN_TSV, chain_rows, list(chain_rows[0].keys()) if chain_rows else ["chain_seed"])
        write_tsv(REJECTION_TSV, rejection_rows, ["chain_seed", "reason", "count", "rate"])
        write_tsv(PARAM_TSV, param_rows, list(param_rows[0].keys()) if param_rows else ["chain_seed", "parameter"])
        write_tsv(WATCHED_TSV, watched_rows, list(watched_rows[0].keys()) if watched_rows else ["chain_seed", "parameter"])
        write_tsv(ROUTE_TSV, [{**route, "phase": "D363"}], ["phase", "route", "status", "evidence", "next_action", "nonclaim"])

        artifacts = {
            "result_json": rel(RESULT_JSON),
            "baseline": rel(BASELINE_TSV),
            "trace": rel(TRACE_TSV),
            "chain_summary": rel(CHAIN_TSV),
            "parameter_summary": rel(PARAM_TSV),
            "watched": rel(WATCHED_TSV),
            "rejections": rel(REJECTION_TSV),
            "route": rel(ROUTE_TSV),
            "phase_result": rel(PHASE_RESULT),
            "senior_readout": rel(SENIOR_READOUT),
            "node_card": rel(NODE_CARD),
        }
        write_markdown(verdict, baseline, route, chain_rows, artifacts)
        result.update(
            {
                "verdict": verdict,
                "elapsed_seconds": time.time() - started,
                "baseline": baseline,
                "proposal": {
                    "selected_parameters": selected,
                    "sqrt_status": sqrt_status,
                    "proposal_meta_summary": prop_meta.get("summary", {}),
                },
                "chain_summary": chain_rows,
                "route": route,
                "artifacts": artifacts,
            }
        )
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D363_APPENDIX_K_REGULARIZED_SAMPLER_SMOKE_BLOCKED",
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
        ("trace", TRACE_TSV),
        ("chain_summary", CHAIN_TSV),
        ("parameter_summary", PARAM_TSV),
        ("watched_ranges", WATCHED_TSV),
        ("rejection_classification", REJECTION_TSV),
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
    return 0 if result["route"]["status"] != "blocked" else 2


if __name__ == "__main__":
    raise SystemExit(main())
