#!/usr/bin/env python3
"""D364 Appendix K selected-subspace posterior mechanics dossier."""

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

PLAN = ROOT / "docs/plans/bgs_d364_appendix_k_selected_subspace_convergence_dossier_plan_2026_07_03.md"
D349_SCRIPT = BASE / "bgs_d349_appendix_ijk_constrained_source_continuation_2026_07_02/run/d349_appendix_ijk_constrained_source_continuation.py"
D356_SCRIPT = BASE / "bgs_d356_appendix_k_source_guarded_continuation_2026_07_02/run/d356_appendix_k_source_guarded_continuation.py"
D361_CANDIDATE = BASE / "bgs_d361_appendix_k_late_stage_boundary_closure_2026_07_03/local_outputs/appendix_k_extended_1983q1_2019q4_d361_late_stage_boundary_candidate.json"
D362_PROPOSAL_JSON = BASE / "bgs_d362_appendix_k_mode_covariance_preflight_2026_07_03/local_outputs/appendix_k_d361_d362_mode_covariance_preflight.json"
D362_PROPOSAL_NPZ = BASE / "bgs_d362_appendix_k_mode_covariance_preflight_2026_07_03/local_outputs/appendix_k_d361_d362_mode_covariance_preflight.npz"
D363_RESULT = BASE / "bgs_d363_appendix_k_regularized_sampler_smoke_2026_07_03/run/d363_appendix_k_regularized_sampler_smoke_result.json"

RESULT_JSON = RUN / "d364_appendix_k_selected_subspace_convergence_dossier_result.json"
BASELINE_TSV = RUN / "d364_baseline_screen.tsv"
TRACE_TSV = RUN / "d364_sampler_trace.tsv"
DRAWS_NPZ = LOCAL / "appendix_k_d364_selected_subspace_draws.npz"
CHAIN_TSV = RUN / "d364_chain_summary.tsv"
RHAT_TSV = RUN / "d364_selected_parameter_rhat_proxy.tsv"
WATCHED_TSV = RUN / "d364_watched_parameter_ranges.tsv"
SPREAD_TSV = RUN / "d364_watched_cross_chain_spread.tsv"
REJECTION_TSV = RUN / "d364_rejection_classification.tsv"
ROUTE_TSV = RUN / "d364_route_matrix.tsv"
MANIFEST_TSV = RUN / "d364_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d364_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d364.md"
NODE_CARD = NODE_DIR / "d364_node_appendix_k_selected_subspace_convergence_dossier.md"

SEED_NAME = "appendix_k_extended_1983q1_2019q4"
CHAIN_SEEDS = [36401, 36402, 36403, 36404]
STEPS = 1200
BURN = 300
PROPOSAL_SCALE = 0.25
MIN_ACCEPTANCE = 0.05
MAX_ACCEPTANCE = 0.65
MIN_FINITE_PROPOSAL_RATE = 0.75
MAX_SOURCE_GUARD_REJECT_RATE = 0.05
MAX_BEST_GAIN = 2.0
RHAT_PASS = 1.25
RHAT_PASS_FRACTION = 0.80
SUPPORT_EPS = 1e-9
WATCHED = ["pac", "lamb_cbl", "sig_cbl", "rho_z", "rho_g", "LEV", "sig_l", "rho_w"]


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


def load_proposal() -> tuple[list[str], np.ndarray, list[str], np.ndarray, dict[str, Any]]:
    meta = json.loads(D362_PROPOSAL_JSON.read_text(encoding="utf-8"))
    npz = np.load(D362_PROPOSAL_NPZ, allow_pickle=True)
    return (
        [str(x) for x in npz["parameter_names"].tolist()],
        np.asarray(npz["center_vector"], dtype=float),
        [str(x) for x in npz["selected_parameters"].tolist()],
        np.asarray(npz["selected_covariance"], dtype=float),
        meta,
    )


def values(names: list[str], vector: np.ndarray) -> dict[str, float]:
    return {name: float(vector[i]) for i, name in enumerate(names)}


def evaluate(d309: Any, mod: Any, vector: np.ndarray) -> dict[str, Any]:
    return d309.evaluate_components(mod, vector)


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


def proposal_sqrt(cov: np.ndarray) -> tuple[np.ndarray, str]:
    sym = 0.5 * (cov + cov.T)
    eigvals, eigvecs = np.linalg.eigh(sym)
    min_eig = float(np.min(eigvals))
    eigvals = np.maximum(eigvals, 1e-12)
    return eigvecs @ np.diag(np.sqrt(eigvals)), f"svd_sqrt:min_eig={min_eig:.6g}"


def embed(names: list[str], selected: list[str], selected_step: np.ndarray) -> np.ndarray:
    out = np.zeros(len(names), dtype=float)
    for idx, name in enumerate(selected):
        out[names.index(name)] = float(selected_step[idx])
    return out


def run_chain(d349: Any, d356: Any, mod: Any, names: list[str], selected: list[str], sqrt_cov: np.ndarray, start: np.ndarray, seed: int, base_lprob: float) -> tuple[dict[str, Any], list[dict[str, Any]], np.ndarray, np.ndarray, dict[str, int]]:
    rng = np.random.default_rng(seed)
    current = start.copy()
    current_eval = evaluate(d349.D309, mod, current)
    if not current_eval["all_finite"]:
        raise RuntimeError(f"nonfinite chain start for seed {seed}: {current_eval.get('error', '')}")
    trace_rows: list[dict[str, Any]] = []
    stored_draws: list[np.ndarray] = []
    stored_lprobs: list[float] = []
    rejects = {"source_guard": 0, "nonfinite": 0, "exception": 0, "mh_reject": 0}
    accepted = 0
    finite_proposals = 0
    best_lprob = float(current_eval["lprob"])
    proposal_norms: list[float] = []

    for step in range(1, STEPS + 1):
        selected_step = PROPOSAL_SCALE * (sqrt_cov @ rng.normal(size=len(selected)))
        proposal = current + embed(names, selected, selected_step)
        proposal, clip_status = clipped_to_bounds(d349, mod, proposal)
        guard_ok, guard_issues = d356.source_guard(names, proposal)
        reason = ""
        error = ""
        accepted_this = False
        prop_lprob = math.nan
        if not guard_ok:
            rejects["source_guard"] += 1
            reason = f"source_guard:{guard_issues}"
        else:
            try:
                prop_eval = evaluate(d349.D309, mod, proposal)
                prop_lprob = float(prop_eval["lprob"])
                if prop_eval["all_finite"] and math.isfinite(prop_lprob):
                    finite_proposals += 1
                    log_alpha = prop_lprob - float(current_eval["lprob"])
                    accepted_this = bool(log_alpha >= 0.0 or math.log(rng.uniform()) < log_alpha)
                    if accepted_this:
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
        proposal_norms.append(float(np.linalg.norm(selected_step)))
        if step > BURN:
            stored_draws.append(current.copy())
            stored_lprobs.append(current_lprob)
        vals = values(names, current)
        if step <= 40 or step % 20 == 0:
            trace_rows.append(
                {
                    "chain_seed": seed,
                    "step": step,
                    "accepted": accepted_this,
                    "reason": reason,
                    "proposal_lprob": prop_lprob,
                    "current_lprob": current_lprob,
                    "gain_vs_start": current_lprob - base_lprob,
                    "best_gain_vs_start": best_lprob - base_lprob,
                    "proposal_norm_selected": proposal_norms[-1],
                    "clip_status": clip_status,
                    "error": error,
                    "pac": vals.get("pac", math.nan),
                    "lamb_cbl": vals.get("lamb_cbl", math.nan),
                    "rho_z": vals.get("rho_z", math.nan),
                    "rho_w": vals.get("rho_w", math.nan),
                }
            )
    draws = np.asarray(stored_draws, dtype=float)
    lprobs = np.asarray(stored_lprobs, dtype=float)
    summary = {
        "chain_seed": seed,
        "steps": STEPS,
        "burn": BURN,
        "stored_draws": int(draws.shape[0]),
        "accepted_moves": accepted,
        "acceptance_fraction": accepted / max(1, STEPS),
        "finite_proposal_rate": finite_proposals / max(1, STEPS),
        "source_guard_reject_rate": rejects["source_guard"] / max(1, STEPS),
        "nonfinite_reject_rate": rejects["nonfinite"] / max(1, STEPS),
        "exception_reject_rate": rejects["exception"] / max(1, STEPS),
        "mh_reject_rate": rejects["mh_reject"] / max(1, STEPS),
        "start_lprob": base_lprob,
        "final_lprob": float(current_eval["lprob"]),
        "best_lprob": best_lprob,
        "best_gain_vs_start": best_lprob - base_lprob,
        "stored_lprob_all_finite": bool(np.isfinite(lprobs).all()) if lprobs.size else False,
        "stored_lprob_q05": float(np.quantile(lprobs, 0.05)) if lprobs.size else math.nan,
        "stored_lprob_q50": float(np.quantile(lprobs, 0.50)) if lprobs.size else math.nan,
        "stored_lprob_q95": float(np.quantile(lprobs, 0.95)) if lprobs.size else math.nan,
        "proposal_norm_median": float(np.median(proposal_norms)) if proposal_norms else math.nan,
        "proposal_norm_q95": float(np.quantile(proposal_norms, 0.95)) if proposal_norms else math.nan,
    }
    return summary, trace_rows, draws, lprobs, rejects


def split_rhat(chains: np.ndarray, selected_indices: list[int], names: list[str], selected: list[str]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    n_chains, n_draws, _ = chains.shape
    half = n_draws // 2
    split = np.concatenate([chains[:, :half, :], chains[:, half : 2 * half, :]], axis=0)
    m = split.shape[0]
    n = split.shape[1]
    for name, idx in zip(selected, selected_indices):
        data = split[:, :, idx]
        chain_means = np.mean(data, axis=1)
        chain_vars = np.var(data, axis=1, ddof=1)
        within = float(np.mean(chain_vars))
        between = float(n * np.var(chain_means, ddof=1))
        if within > 0 and math.isfinite(within):
            var_hat = ((n - 1) / n) * within + between / n
            rhat = float(math.sqrt(max(var_hat / within, 0.0)))
        else:
            rhat = math.inf
        flat = chains[:, :, idx].reshape(-1)
        rows.append(
            {
                "parameter": name,
                "rhat_proxy": rhat,
                "within_variance": within,
                "between_variance": between,
                "q05": float(np.quantile(flat, 0.05)),
                "q50": float(np.quantile(flat, 0.50)),
                "q95": float(np.quantile(flat, 0.95)),
                "pass_rhat_proxy": bool(math.isfinite(rhat) and rhat <= RHAT_PASS),
            }
        )
    return rows


def watched_tables(chains: np.ndarray, names: list[str]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    range_rows: list[dict[str, Any]] = []
    spread_rows: list[dict[str, Any]] = []
    for chain_idx in range(chains.shape[0]):
        seed = CHAIN_SEEDS[chain_idx]
        for name in WATCHED:
            idx = names.index(name)
            series = chains[chain_idx, :, idx]
            range_rows.append(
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
    for name in WATCHED:
        idx = names.index(name)
        medians = [float(np.quantile(chains[c, :, idx], 0.50)) for c in range(chains.shape[0])]
        sds = [float(np.std(chains[c, :, idx])) for c in range(chains.shape[0])]
        pooled_sd = math.sqrt(float(np.mean(np.square(sds)))) if sds else math.nan
        spread = max(medians) - min(medians) if medians else math.nan
        spread_rows.append(
            {
                "parameter": name,
                "median_min": min(medians) if medians else math.nan,
                "median_max": max(medians) if medians else math.nan,
                "median_spread": spread,
                "pooled_sd": pooled_sd,
                "spread_over_pooled_sd": spread / pooled_sd if pooled_sd and math.isfinite(pooled_sd) and pooled_sd > 0 else math.inf,
            }
        )
    return range_rows, spread_rows


def classify(chain_rows: list[dict[str, Any]], rhat_rows: list[dict[str, Any]], watched_ranges: list[dict[str, Any]], base_lprob: float) -> dict[str, str]:
    finite = all(bool(row["stored_lprob_all_finite"]) for row in chain_rows)
    moving = all(int(row["accepted_moves"]) > 0 for row in chain_rows)
    acceptance_ok = all(MIN_ACCEPTANCE <= float(row["acceptance_fraction"]) <= MAX_ACCEPTANCE for row in chain_rows)
    finite_prop_ok = all(float(row["finite_proposal_rate"]) >= MIN_FINITE_PROPOSAL_RATE for row in chain_rows)
    guard_ok = all(float(row["source_guard_reject_rate"]) <= MAX_SOURCE_GUARD_REJECT_RATE for row in chain_rows)
    best_gain = max((float(row["best_gain_vs_start"]) for row in chain_rows), default=math.inf)
    best_gain_ok = best_gain <= MAX_BEST_GAIN
    rhat_pass_count = sum(1 for row in rhat_rows if row["pass_rhat_proxy"])
    rhat_fraction = rhat_pass_count / max(1, len(rhat_rows))
    rhat_ok = rhat_fraction >= RHAT_PASS_FRACTION
    boundary_collapse = any(row["parameter"] in {"pac", "lamb_cbl", "sig_cbl"} and float(row["min"]) <= 1e-7 for row in watched_ranges)
    evidence = (
        f"chains={len(chain_rows)} finite={finite} moving={moving} "
        f"acceptance={[round(float(r['acceptance_fraction']),4) for r in chain_rows]} "
        f"finite_prop={[round(float(r['finite_proposal_rate']),4) for r in chain_rows]} "
        f"best_gain={best_gain} rhat_pass_fraction={rhat_fraction} "
        f"boundary_collapse={boundary_collapse} base_lprob={base_lprob}"
    )
    if finite and moving and acceptance_ok and finite_prop_ok and guard_ok and best_gain_ok and rhat_ok and not boundary_collapse:
        return {
            "route": "appendix_k_selected_subspace_posterior_mechanics_support",
            "status": "selected_subspace_support",
            "evidence": evidence,
            "next_action": "plan full-54 feasibility/proposal or integrate selected-subspace caveat into Appendix K report",
            "nonclaim": "selected 18-parameter subspace only; no full posterior convergence",
        }
    if finite and moving and finite_prop_ok and guard_ok and not boundary_collapse:
        return {
            "route": "appendix_k_selected_subspace_incoherent_or_tuning_partial",
            "status": "weak_partial",
            "evidence": evidence,
            "next_action": "inspect R-hat/watched spreads and repair proposal/tuning or mode before full-54 gate",
            "nonclaim": "selected-subspace chains moved but do not support convergence",
        }
    return {
        "route": "appendix_k_selected_subspace_convergence_blocked",
        "status": "blocked",
        "evidence": evidence,
        "next_action": "classify failure source: finite proposals, boundary, candidate improvability, or runtime mechanics",
        "nonclaim": "no selected-subspace posterior mechanics support",
    }


def write_markdown(verdict: str, route: dict[str, str], chain_rows: list[dict[str, Any]], rhat_rows: list[dict[str, Any]], artifacts: dict[str, str]) -> None:
    worst_rhat = max((float(row["rhat_proxy"]) for row in rhat_rows if math.isfinite(float(row["rhat_proxy"]))), default=math.nan)
    pass_fraction = sum(1 for row in rhat_rows if row["pass_rhat_proxy"]) / max(1, len(rhat_rows))
    PHASE_RESULT.write_text(
        "# D364 Phase Result: Appendix K Selected-Subspace Convergence Dossier\n\n"
        "Date: 2026-07-03 HKT\n\n"
        f"Verdict: `{verdict}`\n\n"
        "D364 ran a bounded selected-subspace posterior-mechanics diagnostic "
        "using the D361 candidate and D362 regularized SVD proposal. It did not "
        "edit source YAML/data/model files and does not certify the full "
        "54-parameter posterior.\n\n"
        "## Chain Summary\n\n"
        + "\n".join(
            f"- seed `{row['chain_seed']}`: acceptance `{row['acceptance_fraction']}`, finite proposal `{row['finite_proposal_rate']}`, best gain `{row['best_gain_vs_start']}`"
            for row in chain_rows
        )
        + "\n\n"
        "## Split-Chain Proxy\n\n"
        f"- selected dimensions: `{len(rhat_rows)}`\n"
        f"- pass fraction at R-hat proxy <= 1.25: `{pass_fraction}`\n"
        f"- worst finite R-hat proxy: `{worst_rhat}`\n\n"
        "## Route Decision\n\n"
        f"- Route: `{route.get('route')}`\n"
        f"- Status: `{route.get('status')}`\n"
        f"- Evidence: {route.get('evidence')}\n"
        f"- Next action: {route.get('next_action')}\n\n"
        "## Artifacts\n\n"
        f"- Result JSON: `{artifacts.get('result_json')}`\n"
        f"- Chain summary: `{artifacts.get('chain_summary')}`\n"
        f"- R-hat proxy: `{artifacts.get('rhat')}`\n"
        f"- Watched ranges: `{artifacts.get('watched')}`\n\n"
        "## Nonclaims\n\n"
        "D364 is selected-subspace posterior-mechanics evidence only. It is not "
        "full-54 posterior convergence, production MCMC, Appendix K replication, "
        "Dynare agreement, final BGS truth, paper-error proof, or committee "
        "submission readiness.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "# Senior-PI Readout D364\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Route: `{route.get('route')}`. {route.get('evidence')}\n\n"
        f"Next: {route.get('next_action')}.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D364 Node: Appendix K Selected-Subspace Convergence Dossier\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Evidence: `{artifacts.get('result_json')}`.\n\n"
        "This node is selected-subspace only and cannot close full Appendix K "
        "posterior or replication gates.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in (RUN, LOCAL, NODE_DIR, Path(os.environ["MPLCONFIGDIR"]), Path(os.environ["NUMBA_CACHE_DIR"])):
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D364",
        "objective": "Appendix K selected-subspace convergence dossier",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "runtime": {"chain_seeds": CHAIN_SEEDS, "steps": STEPS, "burn": BURN, "proposal_scale": PROPOSAL_SCALE},
        "nonclaims": [
            "no_full_54_posterior_convergence",
            "no_exact_posterior_covariance",
            "no_production_mcmc_validity",
            "no_appendix_k_replication",
            "no_dynare_agreement",
            "no_final_bgs_truth",
            "no_paper_error_claim",
            "no_committee_submission_readiness",
        ],
    }
    try:
        required = [PLAN, D349_SCRIPT, D356_SCRIPT, D361_CANDIDATE, D362_PROPOSAL_JSON, D362_PROPOSAL_NPZ, D363_RESULT]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            raise RuntimeError(f"missing required artifacts: {missing}")
        d363_payload = json.loads(D363_RESULT.read_text(encoding="utf-8"))
        if d363_payload.get("route", {}).get("status") != "weak_pass":
            raise RuntimeError("D363 did not provide the required weak-pass smoke certificate")

        d349 = load_module(D349_SCRIPT, "d364_d349")
        d356 = load_module(D356_SCRIPT, "d364_d356")
        d349.PKG = PKG
        d349.RUN = RUN
        d349.LOCAL = LOCAL
        d349.NODE_DIR = NODE_DIR
        d349.PLAN = PLAN
        d349.RESULT_JSON = RESULT_JSON
        d349.D309 = d349.load_module(d349.D309_SCRIPT, "d364_d349_d309")
        d349.D341 = d349.load_module(d349.D341_SCRIPT, "d364_d349_d341")
        d349.D341.D309 = d349.D309
        seed_info = next(item for item in d349.D309.SEEDS if item["seed"] == SEED_NAME)
        mod, loaded = d349.D309.setup_model(seed_info)

        names, center, _candidate = load_candidate()
        prop_names, prop_center, selected, cov, prop_meta = load_proposal()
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
            "d361_sha256": sha256(D361_CANDIDATE),
            "d362_npz_sha256": sha256(D362_PROPOSAL_NPZ),
            "d363_result_sha256": sha256(D363_RESULT),
        }
        write_tsv(BASELINE_TSV, [baseline], list(baseline.keys()))
        if not guard_ok or not base["all_finite"]:
            raise RuntimeError(f"baseline failed: guard={guard_ok}:{guard_issues} finite={base['all_finite']} error={base.get('error','')}")

        sqrt_cov, sqrt_status = proposal_sqrt(cov)
        chain_rows: list[dict[str, Any]] = []
        trace_rows: list[dict[str, Any]] = []
        rejection_rows: list[dict[str, Any]] = []
        draws_by_chain: list[np.ndarray] = []
        lprobs_by_chain: list[np.ndarray] = []
        for seed in CHAIN_SEEDS:
            summary, trace, draws, lprobs, rejects = run_chain(d349, d356, mod, names, selected, sqrt_cov, center, seed, float(base["lprob"]))
            summary["proposal_sqrt_status"] = sqrt_status
            chain_rows.append(summary)
            trace_rows.extend(trace)
            draws_by_chain.append(draws)
            lprobs_by_chain.append(lprobs)
            for reason, count in rejects.items():
                rejection_rows.append({"chain_seed": seed, "reason": reason, "count": count, "rate": count / max(1, STEPS)})
            write_tsv(CHAIN_TSV, chain_rows, list(chain_rows[0].keys()))
            write_tsv(TRACE_TSV, trace_rows, list(trace_rows[0].keys()) if trace_rows else ["chain_seed"])

        min_draws = min(draw.shape[0] for draw in draws_by_chain)
        chains = np.asarray([draw[:min_draws] for draw in draws_by_chain], dtype=float)
        lprobs = np.asarray([lp[:min_draws] for lp in lprobs_by_chain], dtype=float)
        selected_indices = [names.index(name) for name in selected]
        rhat_rows = split_rhat(chains, selected_indices, names, selected)
        watched_rows, spread_rows = watched_tables(chains, names)
        route = classify(chain_rows, rhat_rows, watched_rows, float(base["lprob"]))
        verdict = {
            "selected_subspace_support": "D364_APPENDIX_K_SELECTED_SUBSPACE_POSTERIOR_MECHANICS_SUPPORT",
            "weak_partial": "D364_APPENDIX_K_SELECTED_SUBSPACE_INCOHERENT_OR_TUNING_PARTIAL",
            "blocked": "D364_APPENDIX_K_SELECTED_SUBSPACE_CONVERGENCE_BLOCKED",
        }[route["status"]]

        np.savez_compressed(
            DRAWS_NPZ,
            parameter_names=np.asarray(names, dtype=object),
            selected_parameters=np.asarray(selected, dtype=object),
            chain_seeds=np.asarray(CHAIN_SEEDS, dtype=int),
            draws=chains,
            lprobs=lprobs,
        )
        write_tsv(REJECTION_TSV, rejection_rows, ["chain_seed", "reason", "count", "rate"])
        write_tsv(RHAT_TSV, rhat_rows, list(rhat_rows[0].keys()) if rhat_rows else ["parameter"])
        write_tsv(WATCHED_TSV, watched_rows, list(watched_rows[0].keys()) if watched_rows else ["chain_seed", "parameter"])
        write_tsv(SPREAD_TSV, spread_rows, list(spread_rows[0].keys()) if spread_rows else ["parameter"])
        write_tsv(ROUTE_TSV, [{**route, "phase": "D364"}], ["phase", "route", "status", "evidence", "next_action", "nonclaim"])

        artifacts = {
            "result_json": rel(RESULT_JSON),
            "baseline": rel(BASELINE_TSV),
            "trace": rel(TRACE_TSV),
            "draws": rel(DRAWS_NPZ),
            "chain_summary": rel(CHAIN_TSV),
            "rhat": rel(RHAT_TSV),
            "watched": rel(WATCHED_TSV),
            "spread": rel(SPREAD_TSV),
            "route": rel(ROUTE_TSV),
            "phase_result": rel(PHASE_RESULT),
            "senior_readout": rel(SENIOR_READOUT),
            "node_card": rel(NODE_CARD),
        }
        write_markdown(verdict, route, chain_rows, rhat_rows, artifacts)
        result.update(
            {
                "verdict": verdict,
                "elapsed_seconds": time.time() - started,
                "baseline": baseline,
                "proposal": {
                    "selected_parameters": selected,
                    "sqrt_status": sqrt_status,
                    "d362_summary": prop_meta.get("summary", {}),
                },
                "chain_summary": chain_rows,
                "rhat_pass_fraction": sum(1 for row in rhat_rows if row["pass_rhat_proxy"]) / max(1, len(rhat_rows)),
                "worst_finite_rhat_proxy": max((float(row["rhat_proxy"]) for row in rhat_rows if math.isfinite(float(row["rhat_proxy"]))), default=math.nan),
                "route": route,
                "artifacts": artifacts,
            }
        )
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D364_APPENDIX_K_SELECTED_SUBSPACE_CONVERGENCE_BLOCKED",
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
        ("draws", DRAWS_NPZ),
        ("chain_summary", CHAIN_TSV),
        ("rhat", RHAT_TSV),
        ("watched", WATCHED_TSV),
        ("spread", SPREAD_TSV),
        ("rejections", REJECTION_TSV),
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
