#!/usr/bin/env python3
"""D370 Appendix K block-sampler preflight."""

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

PLAN = ROOT / "docs/plans/bgs_d370_appendix_k_block_sampler_preflight_plan_2026_07_03.md"
D349_SCRIPT = BASE / "bgs_d349_appendix_ijk_constrained_source_continuation_2026_07_02/run/d349_appendix_ijk_constrained_source_continuation.py"
D356_SCRIPT = BASE / "bgs_d356_appendix_k_source_guarded_continuation_2026_07_02/run/d356_appendix_k_source_guarded_continuation.py"
D361_CANDIDATE = BASE / "bgs_d361_appendix_k_late_stage_boundary_closure_2026_07_03/local_outputs/appendix_k_extended_1983q1_2019q4_d361_late_stage_boundary_candidate.json"
D366_PROPOSAL_NPZ = BASE / "bgs_d366_appendix_k_root_block_full54_proposal_repair_2026_07_03/local_outputs/appendix_k_d366_root_block_full54_proposal.npz"
D368_RESULT = BASE / "bgs_d368_appendix_k_full54_posterior_mechanics_dossier_2026_07_03/run/d368_appendix_k_full54_posterior_mechanics_dossier_result.json"
D369_FAMILY = BASE / "bgs_d369_appendix_k_full54_status_and_next_debug_2026_07_03/run/d369_rhat_failure_family_classification.tsv"

RESULT_JSON = RUN / "d370_appendix_k_block_sampler_preflight_result.json"
BASELINE_TSV = RUN / "d370_baseline_screen.tsv"
BLOCKS_TSV = RUN / "d370_blocks.tsv"
CLOUD_TSV = RUN / "d370_block_cloud.tsv"
CHAIN_TSV = RUN / "d370_chain_summary.tsv"
BLOCK_MOVE_TSV = RUN / "d370_block_movement_summary.tsv"
RHAT_TSV = RUN / "d370_rhat_proxy.tsv"
WATCHED_TSV = RUN / "d370_watched_parameter_ranges.tsv"
ROUTE_TSV = RUN / "d370_route_matrix.tsv"
MANIFEST_TSV = RUN / "d370_artifact_manifest.tsv"
DRAWS_NPZ = LOCAL / "appendix_k_d370_block_sampler_draws.npz"
PHASE_RESULT = PKG / "d370_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d370.md"
NODE_CARD = NODE_DIR / "d370_node_appendix_k_block_sampler_preflight.md"

SEED_NAME = "appendix_k_extended_1983q1_2019q4"
CHAIN_SEEDS = [37001, 37002, 37003, 37004]
CYCLES = 170
BURN = 40
BLOCK_SCALE = 0.22
CLOUD_DRAWS_PER_BLOCK = 32
RHAT_PASS = 1.35
D368_PASS_COUNT = 8
IMPROVE_TARGET = 20
ROOT_GAP_MIN = 0.003
SUPPORT_EPS = 1e-9
WATCHED = ["pac", "lamb_cbl", "sig_cbl", "rho_z", "rho", "rho_w", "LEV", "sig_l", "sig_c"]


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


def build_blocks(names: list[str]) -> list[dict[str, Any]]:
    family_rows = {row["parameter"]: row["family"] for row in read_tsv(D369_FAMILY)}
    ordered_families = [
        "persistence",
        "nominal_real_rigidity",
        "shock_scale",
        "financial_cbl_boundary",
        "measurement_or_steady_state",
        "policy_or_spread_rule",
        "qe_root_pair",
        "other",
    ]
    blocks: list[dict[str, Any]] = []
    for fam in ordered_families:
        params = [name for name in names if family_rows.get(name, "other") == fam]
        if params:
            scale = BLOCK_SCALE
            if fam == "qe_root_pair":
                scale = 0.10
            elif fam in {"nominal_real_rigidity", "measurement_or_steady_state"}:
                scale = 0.18
            elif fam == "financial_cbl_boundary":
                scale = 0.16
            blocks.append({"block": fam, "parameters": params, "scale": scale})
    return blocks


def sqrt_block(cov: np.ndarray, indices: list[int]) -> np.ndarray:
    sub = 0.5 * (cov[np.ix_(indices, indices)] + cov[np.ix_(indices, indices)].T)
    eigvals, eigvecs = np.linalg.eigh(sub)
    return eigvecs @ np.diag(np.sqrt(np.maximum(eigvals, 1e-12)))


def propose_block(names: list[str], current: np.ndarray, indices: list[int], sqrt_sub: np.ndarray, rng: np.random.Generator, scale: float) -> np.ndarray:
    trial = current.copy()
    step = scale * (sqrt_sub @ rng.normal(size=len(indices)))
    for j, idx in enumerate(indices):
        trial[idx] += step[j]
    return trial


def block_cloud(d349: Any, d356: Any, mod: Any, names: list[str], center: np.ndarray, cov: np.ndarray, blocks: list[dict[str, Any]], base_lprob: float) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    rng = np.random.default_rng(37000)
    rows: list[dict[str, Any]] = []
    block_rows: list[dict[str, Any]] = []
    for block in blocks:
        indices = [names.index(p) for p in block["parameters"]]
        sqrt_sub = sqrt_block(cov, indices)
        block_records: list[dict[str, Any]] = []
        for draw in range(CLOUD_DRAWS_PER_BLOCK):
            trial = propose_block(names, center, indices, sqrt_sub, rng, float(block["scale"]))
            trial, clip_status = clipped_to_bounds(d349, mod, trial)
            guard_ok, guard_issues = d356.source_guard(names, trial)
            if guard_ok:
                comp = evaluate(d349.D309, mod, trial)
            else:
                comp = {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": f"source_guard:{guard_issues}"}
            row = {
                "block": block["block"],
                "draw": draw,
                "source_guard_ok": guard_ok,
                "source_guard_issues": guard_issues,
                "clip_status": clip_status,
                "lprob": comp["lprob"],
                "gain_vs_center": float(comp["lprob"] - base_lprob) if comp["all_finite"] else math.nan,
                "all_finite": comp["all_finite"],
                "error": comp.get("error", ""),
            }
            rows.append(row)
            block_records.append(row)
        finite = [r for r in block_records if r["all_finite"]]
        guard = [r for r in block_records if not r["source_guard_ok"]]
        gains = [float(r["gain_vs_center"]) for r in finite]
        block_rows.append(
            {
                "block": block["block"],
                "n_parameters": len(block["parameters"]),
                "scale": block["scale"],
                "finite_rate": len(finite) / len(block_records),
                "source_guard_reject_rate": len(guard) / len(block_records),
                "best_gain": max(gains) if gains else math.nan,
                "worst_gain": min(gains) if gains else math.nan,
                "cloud_pass": bool(len(finite) / len(block_records) >= 0.75 and len(guard) / len(block_records) <= 0.10),
            }
        )
    return rows, block_rows


def run_chain(d349: Any, d356: Any, mod: Any, names: list[str], center: np.ndarray, cov: np.ndarray, blocks: list[dict[str, Any]], seed: int, base_lprob: float) -> tuple[dict[str, Any], list[np.ndarray], list[float], list[dict[str, Any]], list[dict[str, Any]]]:
    rng = np.random.default_rng(seed)
    current = center.copy()
    current_eval = evaluate(d349.D309, mod, current)
    if not current_eval["all_finite"]:
        raise RuntimeError("nonfinite chain start")
    block_state = {
        block["block"]: {
            "accepted": 0,
            "finite": 0,
            "guard": 0,
            "nonfinite": 0,
            "mh_reject": 0,
            "attempts": 0,
        }
        for block in blocks
    }
    trace: list[dict[str, Any]] = []
    draws: list[np.ndarray] = []
    lprobs: list[float] = []
    best_lprob = float(current_eval["lprob"])
    sqrt_cache = {block["block"]: sqrt_block(cov, [names.index(p) for p in block["parameters"]]) for block in blocks}
    idx_cache = {block["block"]: [names.index(p) for p in block["parameters"]] for block in blocks}
    for cycle in range(1, CYCLES + 1):
        for block in blocks:
            bname = block["block"]
            state = block_state[bname]
            state["attempts"] += 1
            proposal = propose_block(names, current, idx_cache[bname], sqrt_cache[bname], rng, float(block["scale"]))
            proposal, clip_status = clipped_to_bounds(d349, mod, proposal)
            guard_ok, guard_issues = d356.source_guard(names, proposal)
            if not guard_ok:
                state["guard"] += 1
                reason = f"source_guard:{guard_issues}"
            else:
                prop_eval = evaluate(d349.D309, mod, proposal)
                if prop_eval["all_finite"] and math.isfinite(float(prop_eval["lprob"])):
                    state["finite"] += 1
                    log_alpha = float(prop_eval["lprob"]) - float(current_eval["lprob"])
                    if log_alpha >= 0 or math.log(rng.uniform()) < log_alpha:
                        current = proposal
                        current_eval = prop_eval
                        state["accepted"] += 1
                        reason = "accepted"
                    else:
                        state["mh_reject"] += 1
                        reason = "mh_reject"
                else:
                    state["nonfinite"] += 1
                    reason = "nonfinite"
            best_lprob = max(best_lprob, float(current_eval["lprob"]))
        if cycle > BURN:
            draws.append(current.copy())
            lprobs.append(float(current_eval["lprob"]))
        if cycle <= 10 or cycle % 25 == 0:
            vals = values(names, current)
            trace.append(
                {
                    "chain_seed": seed,
                    "cycle": cycle,
                    "current_lprob": float(current_eval["lprob"]),
                    "best_gain_vs_start": best_lprob - base_lprob,
                    "rootb_gap": abs(vals["rootb1"] - vals["rootb2"]),
                    "rootk_gap": abs(vals["rootk1"] - vals["rootk2"]),
                    "pac": vals.get("pac", math.nan),
                    "lamb_cbl": vals.get("lamb_cbl", math.nan),
                    "rho_z": vals.get("rho_z", math.nan),
                }
            )
    block_rows: list[dict[str, Any]] = []
    total_attempts = 0
    total_accepted = 0
    total_finite = 0
    total_guard = 0
    total_nonfinite = 0
    for bname, state in block_state.items():
        attempts = max(1, state["attempts"])
        total_attempts += state["attempts"]
        total_accepted += state["accepted"]
        total_finite += state["finite"]
        total_guard += state["guard"]
        total_nonfinite += state["nonfinite"]
        block_rows.append(
            {
                "chain_seed": seed,
                "block": bname,
                "attempts": state["attempts"],
                "accepted": state["accepted"],
                "acceptance_rate": state["accepted"] / attempts,
                "finite_rate": state["finite"] / attempts,
                "guard_rate": state["guard"] / attempts,
                "nonfinite_rate": state["nonfinite"] / attempts,
            }
        )
    draws_arr = np.asarray(draws, dtype=float)
    lprobs_arr = np.asarray(lprobs, dtype=float)
    summary = {
        "chain_seed": seed,
        "cycles": CYCLES,
        "burn": BURN,
        "stored_draws": int(draws_arr.shape[0]),
        "total_attempts": total_attempts,
        "accepted_moves": total_accepted,
        "acceptance_fraction": total_accepted / max(1, total_attempts),
        "finite_proposal_rate": total_finite / max(1, total_attempts),
        "source_guard_reject_rate": total_guard / max(1, total_attempts),
        "nonfinite_reject_rate": total_nonfinite / max(1, total_attempts),
        "final_lprob": float(current_eval["lprob"]),
        "best_lprob": best_lprob,
        "best_gain_vs_start": best_lprob - base_lprob,
        "stored_lprob_all_finite": bool(np.isfinite(lprobs_arr).all()) if lprobs_arr.size else False,
        "stored_lprob_q50": float(np.quantile(lprobs_arr, 0.50)) if lprobs_arr.size else math.nan,
    }
    return summary, draws_arr, lprobs_arr, trace, block_rows


def split_rhat(chains: np.ndarray, names: list[str]) -> list[dict[str, Any]]:
    half = chains.shape[1] // 2
    split = np.concatenate([chains[:, :half, :], chains[:, half : 2 * half, :]], axis=0)
    m, n, _ = split.shape
    rows = []
    for idx, name in enumerate(names):
        data = split[:, :, idx]
        means = np.mean(data, axis=1)
        variances = np.var(data, axis=1, ddof=1)
        within = float(np.mean(variances))
        between = float(n * np.var(means, ddof=1))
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
                "q05": float(np.quantile(flat, 0.05)),
                "q50": float(np.quantile(flat, 0.50)),
                "q95": float(np.quantile(flat, 0.95)),
                "pass_rhat_proxy": bool(math.isfinite(rhat) and rhat <= RHAT_PASS),
            }
        )
    return rows


def watched_ranges(names: list[str], chains: np.ndarray) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for cidx, seed in enumerate(CHAIN_SEEDS):
        for name in WATCHED:
            idx = names.index(name)
            series = chains[cidx, :, idx]
            rows.append(
                {
                    "chain_seed": seed,
                    "parameter": name,
                    "min": float(np.min(series)),
                    "q50": float(np.quantile(series, 0.50)),
                    "max": float(np.max(series)),
                    "sd": float(np.std(series)),
                }
            )
    return rows


def classify(chain_rows: list[dict[str, Any]], block_move_rows: list[dict[str, Any]], rhat_rows: list[dict[str, Any]]) -> dict[str, str]:
    finite = all(bool(r["stored_lprob_all_finite"]) for r in chain_rows)
    moving = all(int(r["accepted_moves"]) > 0 for r in chain_rows)
    guard_ok = all(float(r["source_guard_reject_rate"]) <= 0.05 for r in chain_rows)
    best_gain = max(float(r["best_gain_vs_start"]) for r in chain_rows)
    block_zero = [r for r in block_move_rows if int(r["accepted"]) == 0]
    pass_count = sum(1 for r in rhat_rows if r["pass_rhat_proxy"])
    evidence = (
        f"finite={finite} moving={moving} guard_ok={guard_ok} best_gain={best_gain} "
        f"rhat_pass={pass_count}/54 zero_blocks={len(block_zero)}"
    )
    if finite and moving and guard_ok and best_gain <= 2.0 and not block_zero and pass_count >= IMPROVE_TARGET:
        return {
            "route": "appendix_k_block_sampler_preflight_improves_full54_coherence",
            "status": "block_preflight_improvement",
            "evidence": evidence,
            "next_action": "plan longer block-sampler dossier or integrate as improved but nonfinal posterior mechanics",
            "nonclaim": "block preflight only; no final convergence",
        }
    if finite and moving and guard_ok and best_gain <= 2.0:
        return {
            "route": "appendix_k_block_sampler_preflight_runs_but_no_coherence_breakthrough",
            "status": "runs_no_breakthrough",
            "evidence": evidence,
            "next_action": "report full54 mixing/nonidentification blocker or design stronger transformed sampler",
            "nonclaim": "no coherence improvement sufficient for posterior claim",
        }
    return {
        "route": "appendix_k_block_sampler_preflight_blocked",
        "status": "blocked",
        "evidence": evidence,
        "next_action": "repair block clouds/scales or classify sampler mechanics blocker",
        "nonclaim": "no block sampler support",
    }


def write_markdown(verdict: str, route: dict[str, str], chain_rows: list[dict[str, Any]], pass_count: int) -> None:
    PHASE_RESULT.write_text(
        "# D370 Phase Result: Appendix K Block Sampler Preflight\n\n"
        "Date: 2026-07-03 HKT\n\n"
        f"Verdict: `{verdict}`\n\n"
        "D370 tested family-block sampler updates motivated by D369. It is a "
        "bounded preflight, not a publication-grade posterior run.\n\n"
        "## Chain Summary\n\n"
        + "\n".join(
            f"- seed `{r['chain_seed']}`: acceptance `{r['acceptance_fraction']}`, finite `{r['finite_proposal_rate']}`, guard `{r['source_guard_reject_rate']}`, best gain `{r['best_gain_vs_start']}`"
            for r in chain_rows
        )
        + f"\n\nR-hat proxy pass count: `{pass_count}/54`.\n\n"
        "## Route Decision\n\n"
        f"- Route: `{route.get('route')}`\n"
        f"- Status: `{route.get('status')}`\n"
        f"- Evidence: {route.get('evidence')}\n"
        f"- Next action: {route.get('next_action')}\n\n"
        "## Nonclaims\n\n"
        "D370 does not certify posterior convergence, Appendix K replication, "
        "Dynare agreement, final BGS truth, or committee readiness.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "# Senior-PI Readout D370\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"{route.get('evidence')}\n\n"
        f"Next: {route.get('next_action')}.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D370 Node: Appendix K Block Sampler Preflight\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in (RUN, LOCAL, NODE_DIR, Path(os.environ["MPLCONFIGDIR"]), Path(os.environ["NUMBA_CACHE_DIR"])):
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D370",
        "objective": "Appendix K block sampler preflight",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "runtime": {"chain_seeds": CHAIN_SEEDS, "cycles": CYCLES, "burn": BURN},
        "nonclaims": ["no_final_posterior_convergence", "no_appendix_k_replication"],
    }
    try:
        required = [PLAN, D349_SCRIPT, D356_SCRIPT, D361_CANDIDATE, D366_PROPOSAL_NPZ, D368_RESULT, D369_FAMILY]
        missing = [rel(p) for p in required if not p.exists()]
        if missing:
            raise RuntimeError(f"missing required artifacts: {missing}")
        d368 = json.loads(D368_RESULT.read_text(encoding="utf-8"))
        if d368.get("route", {}).get("status") != "weak_incoherent_partial":
            raise RuntimeError("D368 did not provide expected weak incoherent partial status")
        d349 = load_module(D349_SCRIPT, "d370_d349")
        d356 = load_module(D356_SCRIPT, "d370_d356")
        d349.PKG = PKG
        d349.RUN = RUN
        d349.LOCAL = LOCAL
        d349.NODE_DIR = NODE_DIR
        d349.PLAN = PLAN
        d349.RESULT_JSON = RESULT_JSON
        d349.D309 = d349.load_module(d349.D309_SCRIPT, "d370_d349_d309")
        d349.D341 = d349.load_module(d349.D341_SCRIPT, "d370_d349_d341")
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
            raise RuntimeError("baseline failed")
        blocks = build_blocks(names)
        block_rows = [
            {"block": b["block"], "scale": b["scale"], "n_parameters": len(b["parameters"]), "parameters": ";".join(b["parameters"])}
            for b in blocks
        ]
        write_tsv(BLOCKS_TSV, block_rows, ["block", "scale", "n_parameters", "parameters"])
        cloud_rows, block_cloud_rows = block_cloud(d349, d356, mod, names, center, cov, blocks, float(base["lprob"]))
        write_tsv(CLOUD_TSV, cloud_rows, list(cloud_rows[0].keys()) if cloud_rows else ["block"])
        if any(not row["cloud_pass"] for row in block_cloud_rows):
            route = {
                "route": "appendix_k_block_sampler_preflight_cloud_blocked",
                "status": "cloud_blocked",
                "evidence": "one or more block proposal clouds failed finite/source guard gates",
                "next_action": "repair failed block scales before sampler",
                "nonclaim": "no block sampler run",
            }
            verdict = "D370_APPENDIX_K_BLOCK_SAMPLER_PREFLIGHT_CLOUD_BLOCKED"
            chain_rows: list[dict[str, Any]] = []
            block_move_rows: list[dict[str, Any]] = []
            rhat_rows: list[dict[str, Any]] = []
            pass_count = 0
        else:
            chain_rows = []
            block_move_rows = []
            trace_rows = []
            draws_all = []
            lprobs_all = []
            for seed in CHAIN_SEEDS:
                summary, draws, lprobs, trace, moves = run_chain(d349, d356, mod, names, center, cov, blocks, seed, float(base["lprob"]))
                chain_rows.append(summary)
                draws_all.append(draws)
                lprobs_all.append(lprobs)
                trace_rows.extend(trace)
                block_move_rows.extend(moves)
                write_tsv(CHAIN_TSV, chain_rows, list(chain_rows[0].keys()))
            min_draws = min(draw.shape[0] for draw in draws_all)
            chains = np.asarray([draw[:min_draws] for draw in draws_all], dtype=float)
            lprobs = np.asarray([lp[:min_draws] for lp in lprobs_all], dtype=float)
            rhat_rows = split_rhat(chains, names)
            watched_rows = watched_ranges(names, chains)
            pass_count = sum(1 for r in rhat_rows if r["pass_rhat_proxy"])
            route = classify(chain_rows, block_move_rows, rhat_rows)
            verdict = {
                "block_preflight_improvement": "D370_APPENDIX_K_BLOCK_SAMPLER_PREFLIGHT_IMPROVEMENT",
                "runs_no_breakthrough": "D370_APPENDIX_K_BLOCK_SAMPLER_PREFLIGHT_RUNS_NO_BREAKTHROUGH",
                "blocked": "D370_APPENDIX_K_BLOCK_SAMPLER_PREFLIGHT_BLOCKED",
            }[route["status"]]
            np.savez_compressed(DRAWS_NPZ, parameter_names=np.asarray(names, dtype=object), chain_seeds=np.asarray(CHAIN_SEEDS, dtype=int), draws=chains, lprobs=lprobs)
            write_tsv(WATCHED_TSV, watched_rows, list(watched_rows[0].keys()) if watched_rows else ["chain_seed", "parameter"])
            write_tsv(BLOCK_MOVE_TSV, block_move_rows, list(block_move_rows[0].keys()) if block_move_rows else ["chain_seed", "block"])
            write_tsv(RHAT_TSV, rhat_rows, list(rhat_rows[0].keys()) if rhat_rows else ["parameter"])
        write_tsv(ROUTE_TSV, [{**route, "phase": "D370"}], ["phase", "route", "status", "evidence", "next_action", "nonclaim"])
        write_markdown(verdict, route, chain_rows, pass_count)
        result.update(
            {
                "verdict": verdict,
                "elapsed_seconds": time.time() - started,
                "baseline": baseline,
                "block_cloud": block_cloud_rows,
                "chain_summary": chain_rows,
                "rhat_pass_count": pass_count,
                "route": route,
                "artifacts": {
                    "blocks": rel(BLOCKS_TSV),
                    "cloud": rel(CLOUD_TSV),
                    "chain_summary": rel(CHAIN_TSV),
                    "block_movement": rel(BLOCK_MOVE_TSV),
                    "rhat": rel(RHAT_TSV),
                    "phase_result": rel(PHASE_RESULT),
                },
            }
        )
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D370_APPENDIX_K_BLOCK_SAMPLER_PREFLIGHT_BLOCKED",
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
        ("blocks", BLOCKS_TSV),
        ("cloud", CLOUD_TSV),
        ("chain_summary", CHAIN_TSV),
        ("block_movement", BLOCK_MOVE_TSV),
        ("rhat", RHAT_TSV),
        ("watched", WATCHED_TSV),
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
    return 0 if result["route"]["status"] != "blocked" else 2


if __name__ == "__main__":
    raise SystemExit(main())
