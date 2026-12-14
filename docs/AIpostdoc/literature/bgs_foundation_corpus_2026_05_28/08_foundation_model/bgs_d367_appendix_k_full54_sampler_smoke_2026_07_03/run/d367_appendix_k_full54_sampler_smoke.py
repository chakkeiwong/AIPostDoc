#!/usr/bin/env python3
"""D367 Appendix K full-54 sampler smoke using D366 proposal."""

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

PLAN = ROOT / "docs/plans/bgs_d367_appendix_k_full54_sampler_smoke_plan_2026_07_03.md"
D349_SCRIPT = BASE / "bgs_d349_appendix_ijk_constrained_source_continuation_2026_07_02/run/d349_appendix_ijk_constrained_source_continuation.py"
D356_SCRIPT = BASE / "bgs_d356_appendix_k_source_guarded_continuation_2026_07_02/run/d356_appendix_k_source_guarded_continuation.py"
D361_CANDIDATE = BASE / "bgs_d361_appendix_k_late_stage_boundary_closure_2026_07_03/local_outputs/appendix_k_extended_1983q1_2019q4_d361_late_stage_boundary_candidate.json"
D366_PROPOSAL_NPZ = BASE / "bgs_d366_appendix_k_root_block_full54_proposal_repair_2026_07_03/local_outputs/appendix_k_d366_root_block_full54_proposal.npz"
D366_RESULT = BASE / "bgs_d366_appendix_k_root_block_full54_proposal_repair_2026_07_03/run/d366_appendix_k_root_block_full54_proposal_repair_result.json"

RESULT_JSON = RUN / "d367_appendix_k_full54_sampler_smoke_result.json"
BASELINE_TSV = RUN / "d367_baseline_screen.tsv"
TRACE_TSV = RUN / "d367_sampler_trace.tsv"
CHAIN_TSV = RUN / "d367_chain_summary.tsv"
WATCHED_TSV = RUN / "d367_watched_parameter_ranges.tsv"
ROOT_TSV = RUN / "d367_root_gap_ranges.tsv"
REJECTION_TSV = RUN / "d367_rejection_classification.tsv"
ROUTE_TSV = RUN / "d367_route_matrix.tsv"
MANIFEST_TSV = RUN / "d367_artifact_manifest.tsv"
DRAWS_NPZ = LOCAL / "appendix_k_d367_full54_smoke_draws.npz"
PHASE_RESULT = PKG / "d367_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d367.md"
NODE_CARD = NODE_DIR / "d367_node_appendix_k_full54_sampler_smoke.md"

SEED_NAME = "appendix_k_extended_1983q1_2019q4"
CHAIN_SEEDS = [36701, 36702, 36703]
STEPS = 360
BURN = 60
PROPOSAL_SCALE = 0.15
MIN_ACCEPTANCE = 0.02
MAX_ACCEPTANCE = 0.75
MIN_FINITE_RATE = 0.70
MAX_GUARD_REJECT = 0.05
MAX_BEST_GAIN = 2.0
SUPPORT_EPS = 1e-9
WATCHED = ["pac", "lamb_cbl", "sig_cbl", "rho_z", "rho", "rho_w", "LEV", "sig_l"]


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


def load_candidate() -> tuple[list[str], np.ndarray]:
    payload = json.loads(D361_CANDIDATE.read_text(encoding="utf-8"))
    return [str(x) for x in payload["parameter_names"]], np.asarray(payload["candidate_vector"], dtype=float)


def load_proposal() -> tuple[list[str], np.ndarray, np.ndarray]:
    npz = np.load(D366_PROPOSAL_NPZ, allow_pickle=True)
    return [str(x) for x in npz["parameter_names"].tolist()], np.asarray(npz["center_vector"], dtype=float), np.asarray(npz["proposal_covariance"], dtype=float)


def values(names: list[str], vector: np.ndarray) -> dict[str, float]:
    return {name: float(vector[idx]) for idx, name in enumerate(names)}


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


def sqrt_covariance(cov: np.ndarray) -> tuple[np.ndarray, str]:
    eigvals, eigvecs = np.linalg.eigh(0.5 * (cov + cov.T))
    return eigvecs @ np.diag(np.sqrt(np.maximum(eigvals, 1e-12))), f"svd_sqrt:min_eig={float(np.min(eigvals)):.6g}"


def run_chain(d349: Any, d356: Any, mod: Any, names: list[str], center: np.ndarray, sqrt_cov: np.ndarray, seed: int, base_lprob: float) -> tuple[dict[str, Any], list[dict[str, Any]], np.ndarray, np.ndarray, dict[str, int]]:
    rng = np.random.default_rng(seed)
    current = center.copy()
    current_eval = evaluate(d349.D309, mod, current)
    if not current_eval["all_finite"]:
        raise RuntimeError(f"nonfinite chain start: {current_eval.get('error','')}")
    trace: list[dict[str, Any]] = []
    draws: list[np.ndarray] = []
    lprobs: list[float] = []
    rejects = {"source_guard": 0, "nonfinite": 0, "exception": 0, "mh_reject": 0}
    accepted = 0
    finite_props = 0
    best_lprob = float(current_eval["lprob"])
    for step in range(1, STEPS + 1):
        proposal = current + PROPOSAL_SCALE * (sqrt_cov @ rng.normal(size=len(names)))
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
                    finite_props += 1
                    log_alpha = prop_lprob - float(current_eval["lprob"])
                    accepted_this = bool(log_alpha >= 0 or math.log(rng.uniform()) < log_alpha)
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
        if step > BURN:
            draws.append(current.copy())
            lprobs.append(current_lprob)
        vals = values(names, current)
        if step <= 30 or step % 20 == 0:
            trace.append(
                {
                    "chain_seed": seed,
                    "step": step,
                    "accepted": accepted_this,
                    "reason": reason,
                    "proposal_lprob": prop_lprob,
                    "current_lprob": current_lprob,
                    "gain_vs_start": current_lprob - base_lprob,
                    "best_gain_vs_start": best_lprob - base_lprob,
                    "clip_status": clip_status,
                    "error": error,
                    "rootb_gap": abs(vals["rootb1"] - vals["rootb2"]),
                    "rootk_gap": abs(vals["rootk1"] - vals["rootk2"]),
                    "pac": vals.get("pac", math.nan),
                    "lamb_cbl": vals.get("lamb_cbl", math.nan),
                }
            )
    draws_arr = np.asarray(draws, dtype=float)
    lprobs_arr = np.asarray(lprobs, dtype=float)
    summary = {
        "chain_seed": seed,
        "steps": STEPS,
        "burn": BURN,
        "stored_draws": int(draws_arr.shape[0]),
        "accepted_moves": accepted,
        "acceptance_fraction": accepted / max(1, STEPS),
        "finite_proposal_rate": finite_props / max(1, STEPS),
        "source_guard_reject_rate": rejects["source_guard"] / max(1, STEPS),
        "nonfinite_reject_rate": rejects["nonfinite"] / max(1, STEPS),
        "exception_reject_rate": rejects["exception"] / max(1, STEPS),
        "mh_reject_rate": rejects["mh_reject"] / max(1, STEPS),
        "start_lprob": base_lprob,
        "final_lprob": float(current_eval["lprob"]),
        "best_lprob": best_lprob,
        "best_gain_vs_start": best_lprob - base_lprob,
        "stored_lprob_all_finite": bool(np.isfinite(lprobs_arr).all()) if lprobs_arr.size else False,
        "stored_lprob_q05": float(np.quantile(lprobs_arr, 0.05)) if lprobs_arr.size else math.nan,
        "stored_lprob_q50": float(np.quantile(lprobs_arr, 0.50)) if lprobs_arr.size else math.nan,
        "stored_lprob_q95": float(np.quantile(lprobs_arr, 0.95)) if lprobs_arr.size else math.nan,
    }
    return summary, trace, draws_arr, lprobs_arr, rejects


def summarize_ranges(names: list[str], chain_draws: list[np.ndarray]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    watched_rows: list[dict[str, Any]] = []
    root_rows: list[dict[str, Any]] = []
    for cidx, draws in enumerate(chain_draws):
        seed = CHAIN_SEEDS[cidx]
        for name in WATCHED:
            idx = names.index(name)
            series = draws[:, idx]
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
        vals_b = np.abs(draws[:, names.index("rootb1")] - draws[:, names.index("rootb2")])
        vals_k = np.abs(draws[:, names.index("rootk1")] - draws[:, names.index("rootk2")])
        for label, series in [("rootb_gap", vals_b), ("rootk_gap", vals_k)]:
            root_rows.append(
                {
                    "chain_seed": seed,
                    "gap": label,
                    "min": float(np.min(series)),
                    "q05": float(np.quantile(series, 0.05)),
                    "q50": float(np.quantile(series, 0.50)),
                    "q95": float(np.quantile(series, 0.95)),
                    "max": float(np.max(series)),
                }
            )
    return watched_rows, root_rows


def classify(chain_rows: list[dict[str, Any]], root_rows: list[dict[str, Any]]) -> dict[str, str]:
    finite = all(bool(r["stored_lprob_all_finite"]) for r in chain_rows)
    moving = all(int(r["accepted_moves"]) > 0 for r in chain_rows)
    accept_ok = all(MIN_ACCEPTANCE <= float(r["acceptance_fraction"]) <= MAX_ACCEPTANCE for r in chain_rows)
    finite_ok = all(float(r["finite_proposal_rate"]) >= MIN_FINITE_RATE for r in chain_rows)
    guard_ok = all(float(r["source_guard_reject_rate"]) <= MAX_GUARD_REJECT for r in chain_rows)
    best_gain = max(float(r["best_gain_vs_start"]) for r in chain_rows)
    best_ok = best_gain <= MAX_BEST_GAIN
    root_ok = all(float(r["min"]) > 0.003 - 1e-12 for r in root_rows)
    evidence = (
        f"chains={len(chain_rows)} finite={finite} moving={moving} "
        f"acceptance={[round(float(r['acceptance_fraction']),4) for r in chain_rows]} "
        f"finite_prop={[round(float(r['finite_proposal_rate']),4) for r in chain_rows]} "
        f"guard={[round(float(r['source_guard_reject_rate']),4) for r in chain_rows]} "
        f"best_gain={best_gain} root_ok={root_ok}"
    )
    if finite and moving and accept_ok and finite_ok and guard_ok and best_ok and root_ok:
        return {
            "route": "appendix_k_full54_sampler_smoke_pass",
            "status": "smoke_pass",
            "evidence": evidence,
            "next_action": "plan longer full-54 posterior mechanics dossier or integrate D361-D367 Appendix K status",
            "nonclaim": "full-54 smoke only; no convergence or replication",
        }
    return {
        "route": "appendix_k_full54_sampler_smoke_blocked_or_partial",
        "status": "blocked_or_partial",
        "evidence": evidence,
        "next_action": "repair full-54 proposal scale/root block or classify full-54 sampler as blocked",
        "nonclaim": "no full-54 smoke certificate",
    }


def write_markdown(verdict: str, route: dict[str, str], chain_rows: list[dict[str, Any]]) -> None:
    PHASE_RESULT.write_text(
        "# D367 Phase Result: Appendix K Full-54 Sampler Smoke\n\n"
        "Date: 2026-07-03 HKT\n\n"
        f"Verdict: `{verdict}`\n\n"
        "D367 ran bounded full-54 random-walk sampler smoke chains using the D366 "
        "root-block proposal. It did not run convergence diagnostics or Appendix "
        "K replication.\n\n"
        "## Chain Summary\n\n"
        + "\n".join(
            f"- seed `{r['chain_seed']}`: acceptance `{r['acceptance_fraction']}`, finite proposal `{r['finite_proposal_rate']}`, guard reject `{r['source_guard_reject_rate']}`, best gain `{r['best_gain_vs_start']}`"
            for r in chain_rows
        )
        + "\n\n"
        "## Route Decision\n\n"
        f"- Route: `{route.get('route')}`\n"
        f"- Status: `{route.get('status')}`\n"
        f"- Evidence: {route.get('evidence')}\n"
        f"- Next action: {route.get('next_action')}\n\n"
        "## Nonclaims\n\n"
        "D367 is full-54 sampler-smoke evidence only. It is not posterior "
        "convergence, production MCMC, Appendix K replication, Dynare agreement, "
        "final BGS truth, paper-error proof, or committee readiness.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "# Senior-PI Readout D367\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"{route.get('evidence')}\n\n"
        f"Next: {route.get('next_action')}.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D367 Node: Appendix K Full-54 Sampler Smoke\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in (RUN, LOCAL, NODE_DIR, Path(os.environ["MPLCONFIGDIR"]), Path(os.environ["NUMBA_CACHE_DIR"])):
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D367",
        "objective": "Appendix K full-54 sampler smoke",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "runtime": {"chain_seeds": CHAIN_SEEDS, "steps": STEPS, "burn": BURN, "proposal_scale": PROPOSAL_SCALE},
        "nonclaims": ["no_full54_posterior_convergence", "no_production_mcmc", "no_appendix_k_replication"],
    }
    try:
        required = [PLAN, D349_SCRIPT, D356_SCRIPT, D361_CANDIDATE, D366_PROPOSAL_NPZ, D366_RESULT]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            raise RuntimeError(f"missing required artifacts: {missing}")
        d366 = json.loads(D366_RESULT.read_text(encoding="utf-8"))
        if d366.get("route", {}).get("status") != "proposal_repaired":
            raise RuntimeError("D366 did not provide repaired proposal pass")
        d349 = load_module(D349_SCRIPT, "d367_d349")
        d356 = load_module(D356_SCRIPT, "d367_d356")
        d349.PKG = PKG
        d349.RUN = RUN
        d349.LOCAL = LOCAL
        d349.NODE_DIR = NODE_DIR
        d349.PLAN = PLAN
        d349.RESULT_JSON = RESULT_JSON
        d349.D309 = d349.load_module(d349.D309_SCRIPT, "d367_d349_d309")
        d349.D341 = d349.load_module(d349.D341_SCRIPT, "d367_d349_d341")
        d349.D341.D309 = d349.D309
        seed_info = next(item for item in d349.D309.SEEDS if item["seed"] == SEED_NAME)
        mod, loaded = d349.D309.setup_model(seed_info)

        names, center = load_candidate()
        prop_names, prop_center, cov = load_proposal()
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
        sqrt_cov, sqrt_status = sqrt_covariance(cov)
        chain_rows: list[dict[str, Any]] = []
        trace_rows: list[dict[str, Any]] = []
        rejection_rows: list[dict[str, Any]] = []
        draws_all: list[np.ndarray] = []
        lprobs_all: list[np.ndarray] = []
        for seed in CHAIN_SEEDS:
            summary, trace, draws, lprobs, rejects = run_chain(d349, d356, mod, names, center, sqrt_cov, seed, float(base["lprob"]))
            summary["proposal_sqrt_status"] = sqrt_status
            chain_rows.append(summary)
            trace_rows.extend(trace)
            draws_all.append(draws)
            lprobs_all.append(lprobs)
            for reason, count in rejects.items():
                rejection_rows.append({"chain_seed": seed, "reason": reason, "count": count, "rate": count / max(1, STEPS)})
            write_tsv(CHAIN_TSV, chain_rows, list(chain_rows[0].keys()))
            write_tsv(TRACE_TSV, trace_rows, list(trace_rows[0].keys()) if trace_rows else ["chain_seed"])
        watched_rows, root_rows = summarize_ranges(names, draws_all)
        route = classify(chain_rows, root_rows)
        verdict = {
            "smoke_pass": "D367_APPENDIX_K_FULL54_SAMPLER_SMOKE_PASS",
            "blocked_or_partial": "D367_APPENDIX_K_FULL54_SAMPLER_SMOKE_BLOCKED_OR_PARTIAL",
        }[route["status"]]
        min_draws = min(draw.shape[0] for draw in draws_all)
        np.savez_compressed(
            DRAWS_NPZ,
            parameter_names=np.asarray(names, dtype=object),
            chain_seeds=np.asarray(CHAIN_SEEDS, dtype=int),
            draws=np.asarray([draw[:min_draws] for draw in draws_all], dtype=float),
            lprobs=np.asarray([lp[:min_draws] for lp in lprobs_all], dtype=float),
        )
        write_tsv(REJECTION_TSV, rejection_rows, ["chain_seed", "reason", "count", "rate"])
        write_tsv(WATCHED_TSV, watched_rows, list(watched_rows[0].keys()) if watched_rows else ["chain_seed", "parameter"])
        write_tsv(ROOT_TSV, root_rows, list(root_rows[0].keys()) if root_rows else ["chain_seed", "gap"])
        write_tsv(ROUTE_TSV, [{**route, "phase": "D367"}], ["phase", "route", "status", "evidence", "next_action", "nonclaim"])
        write_markdown(verdict, route, chain_rows)
        result.update(
            {
                "verdict": verdict,
                "elapsed_seconds": time.time() - started,
                "baseline": baseline,
                "chain_summary": chain_rows,
                "route": route,
                "artifacts": {
                    "draws": rel(DRAWS_NPZ),
                    "chain_summary": rel(CHAIN_TSV),
                    "watched": rel(WATCHED_TSV),
                    "root_ranges": rel(ROOT_TSV),
                    "phase_result": rel(PHASE_RESULT),
                },
            }
        )
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D367_APPENDIX_K_FULL54_SAMPLER_SMOKE_BLOCKED",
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
        ("watched", WATCHED_TSV),
        ("root_ranges", ROOT_TSV),
        ("rejections", REJECTION_TSV),
        ("draws", DRAWS_NPZ),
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
