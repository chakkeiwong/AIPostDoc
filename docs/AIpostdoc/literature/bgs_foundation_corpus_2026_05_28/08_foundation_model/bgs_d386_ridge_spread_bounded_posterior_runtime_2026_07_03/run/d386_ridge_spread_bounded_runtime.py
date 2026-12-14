#!/usr/bin/env python3
"""D386 bounded ridge-spread active-lambda posterior diagnostic.

This launches a small, bounded set of package-local posterior-mechanics chains
from separated locations along the D384 theta/sig_i/sig_r ridge. It does not
edit source YAML/data/model files and it does not claim publication-grade MCMC.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import importlib.util
import json
import math
import multiprocessing as mp
import os
import platform
import re
import shutil
import subprocess
import sys
import time
import traceback
from pathlib import Path
from typing import Any

import h5py
import numpy as np


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
OUTPUT = RUN / "output"
LOGS = RUN / "logs"
NODE_DIR = PKG / "node_cards"

D281_SCRIPT = BASE / "bgs_d281_active_lambda_posterior_mechanics_preflight_2026_07_01/run/d281_active_lambda_posterior_mechanics_preflight.py"
D279 = BASE / "bgs_d279_paper_shadow_active_lambda_runtime_preflight_2026_07_01"
D280 = BASE / "bgs_d280_active_lambda_clean_dynare_objective_extraction_2026_07_01"
D281 = BASE / "bgs_d281_active_lambda_posterior_mechanics_preflight_2026_07_01"
D302 = BASE / "bgs_d302_actual_data_active_lambda_posterior_ridge_alignment_2026_07_02"
D384 = BASE / "bgs_d384_ridge_aware_bounded_posterior_protocol_2026_07_03"
D385 = BASE / "bgs_d385_existing_chain_ridge_posterior_diagnostic_2026_07_03"

D279_YAML = D279 / "local_inputs/bgs_rnk_exo_l68a_d279_paper_shadow_active_lambda.yaml"
D279_DATA = D279 / "local_inputs/BGS_est_data_d279_b16.csv"
D279_MODE = D279 / "local_inputs/d279_paper_shadow_active_lambda_mode.mat"
D279_MOD = D279 / "local_inputs/d279_paper_shadow_active_lambda_runtime.mod"
D279_RESULT = D279 / "run/d279_paper_shadow_active_lambda_result.json"
D280_RESULT = D280 / "run/d280_active_lambda_clean_dynare_objective_result.json"
D281_RESULT = D281 / "run/d281_active_lambda_posterior_mechanics_result.json"
D302_GRID = D302 / "run/d302_actual_data_ridge_grid.tsv"
D384_BASIS = D384 / "run/d384_ridge_basis.tsv"
D385_RESULT = D385 / "run/d385_existing_chain_ridge_diagnostic_result.json"
PLAN = ROOT / "docs/plans/bgs_d386_ridge_spread_bounded_posterior_runtime_plan_2026_07_03.md"

LOCAL_YAML = LOCAL / "bgs_rnk_exo_l68a_d386_active_lambda_copy.yaml"
LOCAL_DATA = LOCAL / "BGS_est_data_d386_b16.csv"
LOCAL_MODE = LOCAL / "d386_active_lambda_mode.mat"

RESULT_JSON = RUN / "d386_ridge_spread_bounded_runtime_result.json"
START_EVAL_TSV = RUN / "d386_ridge_start_evaluations.tsv"
START_ATTEMPTS_TSV = RUN / "d386_finite_start_attempts.tsv"
CHAIN_SUMMARY_TSV = RUN / "d386_ridge_chain_summary.tsv"
SPLIT_DIAG_TSV = RUN / "d386_ridge_split_diagnostics.tsv"
HIGH_LOGPROB_TSV = RUN / "d386_high_logprob_boundary.tsv"
FRACTION_Q_TSV = RUN / "d386_fraction_quantiles.tsv"
MANIFEST_TSV = RUN / "d386_artifact_manifest.tsv"
LIVE_PROGRESS = PKG / "d386_live_progress.md"
PHASE_RESULT = PKG / "d386_phase_result.md"
GAP_LEDGER = PKG / "d386_gap_ledger_update.md"
READOUT = PKG / "senior_pi_readout_d386.md"
NODE_CARD = NODE_DIR / "d386_node_001_ridge_spread_runtime.md"

EXPECTED_NDIM = 46
PARAMS = ["theta", "sig_i", "sig_r"]
D302_BOX_THETA = (0.0, 0.20)
D302_BOX_SIGMA = (-0.30, 0.0)
PASS_MIN_ACCEPTANCE = 0.03
RIDGE_SPLIT_RHAT_MAX = 1.30
FINAL_MEDIAN_SEP_MAX_POOLED_SD = 1.50
HIGH_LOGPROB_EDGE_MAX = 0.35
COMPARABLE_TOP_LOGPROB_SPREAD = 10.0

GLOBAL_MOD: Any | None = None


def install_global_mod(mod: Any) -> None:
    global GLOBAL_MOD
    GLOBAL_MOD = mod


def pool_lprob(point: np.ndarray) -> float:
    if GLOBAL_MOD is None:
        raise RuntimeError("GLOBAL_MOD is not installed")
    return float(GLOBAL_MOD.lprob(point, linear=True, verbose=False, lprob_seed="set"))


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


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), check=False, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    return proc.stdout.strip() or "UNKNOWN"


def json_default(obj: Any) -> Any:
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, Path):
        return rel(obj)
    return str(obj)


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fields})


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def append_progress(line: str) -> None:
    stamp = time.strftime("%Y-%m-%d %H:%M:%S %Z")
    LIVE_PROGRESS.parent.mkdir(parents=True, exist_ok=True)
    with LIVE_PROGRESS.open("a", encoding="utf-8") as handle:
        handle.write(f"- {stamp}: {line}\n")
    print(f"{stamp}: {line}", flush=True)


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def prepare_local_inputs() -> None:
    LOCAL.mkdir(parents=True, exist_ok=True)
    shutil.copy2(D279_YAML, LOCAL_YAML)
    shutil.copy2(D279_DATA, LOCAL_DATA)
    shutil.copy2(D279_MODE, LOCAL_MODE)


def setup_active_lambda_model() -> tuple[Any, Any, list[str], np.ndarray]:
    d281 = load_module(D281_SCRIPT, "d386_d281")
    d281.D279_YAML = LOCAL_YAML
    d281.D279_DATA = LOCAL_DATA
    d281.D279_MODE = LOCAL_MODE
    d281.D279_MOD = D279_MOD
    d281.RUN = RUN
    d281.LOCAL = LOCAL
    d281.OUTPUT = OUTPUT
    d281.NODE_DIR = NODE_DIR
    mod, loaded, names, raw_mode, _d139a = d281.setup_active_lambda_model()
    return mod, loaded, list(names), np.asarray(raw_mode, dtype=float)


def ridge_basis() -> tuple[np.ndarray, dict[str, str]]:
    rows = read_tsv(D384_BASIS)
    if len(rows) != 1:
        raise RuntimeError(f"expected one D384 basis row, found {len(rows)}")
    row = rows[0]
    basis = np.array([float(row["theta_unit"]), float(row["sig_i_unit"]), float(row["sig_r_unit"])], dtype=float)
    n = float(np.linalg.norm(basis))
    if not math.isfinite(n) or abs(n - 1.0) > 1e-4:
        raise RuntimeError(f"D384 basis is not unit length: {basis}")
    return basis, row


def active_lambda_center_from_d302() -> np.ndarray:
    for row in read_tsv(D302_GRID):
        if (
            row["anchor_label"] == "active_lambda_mode"
            and float(row["theta_frac"]) == 0.0
            and float(row["sig_i_frac"]) == 0.0
            and float(row["sig_r_frac"]) == 0.0
        ):
            return np.array([float(row["theta_value"]), float(row["sig_i_value"]), float(row["sig_r_value"])], dtype=float)
    raise RuntimeError(f"active_lambda_mode center not found in {rel(D302_GRID)}")


def support_adjust(vec: np.ndarray, names: list[str]) -> np.ndarray:
    out = vec.copy()
    for idx, name in enumerate(names):
        if name.startswith("sig") or name in {"tpr_beta", "kap_tau", "lamb_cbl", "pac", "LEV"}:
            out[idx] = max(float(out[idx]), 1e-8)
        if name.startswith("rho") or name in {"h", "i_p", "i_w", "zeta_p", "zeta_w"}:
            out[idx] = min(max(float(out[idx]), 0.011), 0.989)
        if name == "phi_pi":
            out[idx] = min(max(float(out[idx]), 1.0), 3.0)
        if name == "theta":
            out[idx] = min(max(float(out[idx]), 0.501), 0.979)
    return out


def evaluate(mod: Any, point: np.ndarray) -> dict[str, Any]:
    try:
        lprior = float(mod.lprior(point))
        llike = float(mod.llike(point, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
        lprob = float(mod.lprob(point, linear=True, verbose=False, lprob_seed="set"))
        return {"lprior": lprior, "llike": llike, "lprob": lprob, "finite": bool(np.isfinite([lprior, llike, lprob]).all()), "error": ""}
    except Exception as exc:  # noqa: BLE001
        return {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "finite": False, "error": f"{type(exc).__name__}: {exc}"}


def ridge_center(raw_mode: np.ndarray, names: list[str], basis: np.ndarray, offset: float) -> np.ndarray:
    out = raw_mode.copy()
    for pos, param in enumerate(PARAMS):
        idx = names.index(param)
        out[idx] = float(raw_mode[idx]) * (1.0 + offset * float(basis[pos]))
    return support_adjust(out, names)


def fractional_coords(point_or_chain: np.ndarray, names: list[str], center: np.ndarray) -> np.ndarray:
    idx = [names.index(param) for param in PARAMS]
    return point_or_chain[..., idx] / center - 1.0


def ridge_project(frac: np.ndarray, basis: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    ridge = np.tensordot(frac, basis, axes=([-1], [0]))
    orth = frac - ridge[..., None] * basis
    return ridge, np.linalg.norm(orth, axis=-1)


def finite_starts(
    mod: Any,
    names: list[str],
    center: np.ndarray,
    walkers: int,
    radius: float,
    seed: int,
    max_attempts: int,
    start_label: str,
) -> tuple[np.ndarray, list[dict[str, Any]]]:
    rng = np.random.default_rng(seed)
    starts: list[np.ndarray] = []
    rows: list[dict[str, Any]] = []
    scales = np.maximum(np.abs(center), 0.1) * radius
    attempts = 0
    while len(starts) < walkers and attempts < max_attempts:
        attempts += 1
        proposal = support_adjust(center + rng.normal(0.0, scales, size=center.shape), names)
        ev = evaluate(mod, proposal)
        rows.append(
            {
                "start_label": start_label,
                "seed": seed,
                "attempt": attempts,
                "accepted_as_start": ev["finite"] and len(starts) < walkers,
                "lprior": ev["lprior"],
                "llike": ev["llike"],
                "lprob": ev["lprob"],
                "error": ev["error"],
            }
        )
        if ev["finite"]:
            starts.append(proposal)
    if len(starts) < walkers:
        raise RuntimeError(f"{start_label}: constructed only {len(starts)} finite starts out of {walkers} after {attempts} attempts")
    return np.asarray(starts, dtype=float), rows


def active_hdf_steps(path: Path, fallback_steps: int) -> int:
    with h5py.File(path, "r") as handle:
        return int(handle["mcmc"].attrs.get("iteration", fallback_steps))


def rough_split_rhat(groups: list[np.ndarray]) -> float:
    if len(groups) < 2:
        return math.nan
    n = min(len(group) for group in groups)
    if n < 4:
        return math.nan
    truncated = [np.asarray(group[:n], dtype=float) for group in groups]
    means = np.array([float(np.nanmean(group)) for group in truncated], dtype=float)
    variances = np.array([float(np.nanvar(group, ddof=1)) for group in truncated], dtype=float)
    w = float(np.nanmean(variances))
    if not math.isfinite(w) or w <= 0:
        return math.nan
    b = float(n * np.nanvar(means, ddof=1))
    vhat = ((n - 1.0) / n) * w + b / n
    return float(math.sqrt(max(vhat / w, 0.0)))


def quantiles(values: np.ndarray) -> dict[str, float]:
    flat = np.asarray(values, dtype=float).reshape(-1)
    return {
        "q01": float(np.nanquantile(flat, 0.01)),
        "q05": float(np.nanquantile(flat, 0.05)),
        "q50": float(np.nanquantile(flat, 0.50)),
        "q95": float(np.nanquantile(flat, 0.95)),
        "q99": float(np.nanquantile(flat, 0.99)),
    }


def in_d302_box(frac: np.ndarray) -> np.ndarray:
    theta = frac[:, 0]
    sig_i = frac[:, 1]
    sig_r = frac[:, 2]
    return (
        (theta >= D302_BOX_THETA[0])
        & (theta <= D302_BOX_THETA[1])
        & (sig_i >= D302_BOX_SIGMA[0])
        & (sig_i <= D302_BOX_SIGMA[1])
        & (sig_r >= D302_BOX_SIGMA[0])
        & (sig_r <= D302_BOX_SIGMA[1])
    )


def near_d302_box_edge(frac: np.ndarray) -> np.ndarray:
    theta = frac[:, 0]
    sig_i = frac[:, 1]
    sig_r = frac[:, 2]
    return (
        np.isclose(theta, D302_BOX_THETA[0], atol=0.005)
        | np.isclose(theta, D302_BOX_THETA[1], atol=0.005)
        | np.isclose(sig_i, D302_BOX_SIGMA[0], atol=0.005)
        | np.isclose(sig_i, D302_BOX_SIGMA[1], atol=0.005)
        | np.isclose(sig_r, D302_BOX_SIGMA[0], atol=0.005)
        | np.isclose(sig_r, D302_BOX_SIGMA[1], atol=0.005)
    )


def summarize_backend(
    path: Path,
    names: list[str],
    basis: np.ndarray,
    d302_center: np.ndarray,
    start_label: str,
    start_offset: float,
    fallback_steps: int,
) -> tuple[dict[str, Any], list[dict[str, Any]], dict[str, np.ndarray]]:
    active_steps = active_hdf_steps(path, fallback_steps)
    with h5py.File(path, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"][:active_steps])
        log_prob = np.asarray(handle["mcmc/log_prob"][:active_steps])
        accepted = np.asarray(handle["mcmc/accepted"])
    frac = fractional_coords(chain, names, d302_center)
    ridge, orth_norm = ridge_project(frac, basis)
    ridge_flat = ridge.reshape(-1)
    orth_flat = orth_norm.reshape(-1)
    lp_flat = log_prob.reshape(-1)
    frac_flat = frac.reshape(-1, 3)
    ridge_q = quantiles(ridge_flat)
    orth_q = quantiles(orth_flat)
    lambda_vals = chain[:, :, names.index("lamb_cbl")].reshape(-1)
    lambda_q = quantiles(lambda_vals)
    top_mask = lp_flat >= float(np.nanquantile(lp_flat, 0.95))
    empirical_edge = (ridge_flat <= ridge_q["q05"]) | (ridge_flat >= ridge_q["q95"])
    d302_box = in_d302_box(frac_flat)
    d302_edge = near_d302_box_edge(frac_flat)
    half = max(1, active_steps // 2)
    first_half = ridge[:half].reshape(-1)
    last_half = ridge[half:].reshape(-1) if active_steps > half else ridge.reshape(-1)
    summary = {
        "start_label": start_label,
        "start_offset": start_offset,
        "backend": rel(path),
        "active_steps": active_steps,
        "draws": int(ridge_flat.size),
        "accepted_moves": int(np.asarray(accepted).sum()),
        "acceptance_fraction": float(np.asarray(accepted).sum() / max(1, ridge_flat.size)),
        "log_prob_q50": float(np.nanquantile(lp_flat, 0.50)),
        "log_prob_q95": float(np.nanquantile(lp_flat, 0.95)),
        "log_prob_max": float(np.nanmax(lp_flat)),
        "ridge_start_offset": start_offset,
        "ridge_mean": float(np.nanmean(ridge_flat)),
        "ridge_sd": float(np.nanstd(ridge_flat)),
        **{f"ridge_{key}": value for key, value in ridge_q.items()},
        "ridge_first_half_q50": float(np.nanquantile(first_half, 0.50)),
        "ridge_last_half_q50": float(np.nanquantile(last_half, 0.50)),
        "orthogonal_norm_mean": float(np.nanmean(orth_flat)),
        **{f"orthogonal_norm_{key}": value for key, value in orth_q.items()},
        **{f"lamb_cbl_{key}": value for key, value in lambda_q.items()},
        "lamb_cbl_share_below_0p05": float(np.nanmean(lambda_vals < 0.05)),
        "top5_empirical_ridge_edge_share": float(np.nanmean(empirical_edge[top_mask])),
        "top5_d302_box_share": float(np.nanmean(d302_box[top_mask])),
        "top5_d302_box_edge_share": float(np.nanmean(d302_edge[top_mask] & d302_box[top_mask])) if np.any(d302_box[top_mask]) else 0.0,
        "top5_ridge_q05": float(np.nanquantile(ridge_flat[top_mask], 0.05)),
        "top5_ridge_q50": float(np.nanquantile(ridge_flat[top_mask], 0.50)),
        "top5_ridge_q95": float(np.nanquantile(ridge_flat[top_mask], 0.95)),
    }
    frac_rows: list[dict[str, Any]] = []
    for pos, param in enumerate(PARAMS):
        q = quantiles(frac[:, :, pos])
        frac_rows.append({"start_label": start_label, "parameter": param, **q})
    groups = {
        "ridge_first": first_half,
        "ridge_last": last_half,
        "ridge_by_half": [first_half, last_half],
        "orthogonal_norm_first": orth_norm[:half].reshape(-1),
        "orthogonal_norm_last": orth_norm[half:].reshape(-1) if active_steps > half else orth_norm.reshape(-1),
    }
    return summary, frac_rows, groups


def run_chain(
    mod: Any,
    names: list[str],
    center: np.ndarray,
    start_label: str,
    seed: int,
    walkers: int,
    steps: int,
    processes: int,
    radius: float,
    max_attempts: int,
) -> tuple[Path, list[dict[str, Any]], bool]:
    import emcee

    backend_path = OUTPUT / f"d386_{start_label}_seed{seed}_{walkers}w{steps}s_{processes}p.h5"
    if backend_path.exists():
        append_progress(f"Reusing existing backend for {start_label}: {rel(backend_path)}")
        return backend_path, [], True
    starts, start_rows = finite_starts(mod, names, center, walkers, radius, seed, max_attempts, start_label)
    backend = emcee.backends.HDFBackend(str(backend_path))
    backend.reset(walkers, EXPECTED_NDIM)
    install_global_mod(mod)
    append_progress(f"Starting bounded chain {start_label} with seed {seed}, walkers={walkers}, steps={steps}")
    started = time.time()
    pool_obj = mp.get_context("fork").Pool(processes=processes)
    try:
        sampler = emcee.EnsembleSampler(walkers, EXPECTED_NDIM, pool_lprob, backend=backend, pool=pool_obj)
        sampler.run_mcmc(starts, steps, progress=False, skip_initial_state_check=True)
    finally:
        pool_obj.close()
        pool_obj.join()
    append_progress(f"Finished bounded chain {start_label} in {time.time() - started:.1f}s")
    return backend_path, start_rows, False


def write_markdown(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    decision = result.get("decision", {})
    summary = result.get("ridge_runtime_summary", {})
    remaining = result.get("remaining_blockers", [])
    PHASE_RESULT.write_text(
        "# D386 Phase Result: Ridge-Spread Bounded Posterior Runtime\n\n"
        "Date: 2026-07-03 HKT\n\n"
        "Verdict:\n\n"
        f"```text\n{verdict}\n```\n\n"
        "D386 ran bounded active-lambda chains from separated locations along the "
        "D384 theta/sig_i/sig_r ridge. It is a diagnostic runtime only; it does "
        "not certify publication-grade posterior convergence.\n\n"
        "Main diagnostics:\n\n"
        f"- successful chains: `{summary.get('successful_chain_count', 'unknown')}`\n"
        f"- start labels: `{summary.get('start_labels', [])}`\n"
        f"- final ridge median separation in pooled SD units: `{summary.get('final_ridge_median_separation_pooled_sd', 'unknown')}`\n"
        f"- rough split R-hat for ridge coordinate: `{summary.get('rough_split_rhat_ridge', 'unknown')}`\n"
        f"- top log-posterior spread: `{summary.get('top_logprob_spread', 'unknown')}`\n"
        f"- max high-log-probability ridge-edge share: `{summary.get('max_high_logprob_edge_share', 'unknown')}`\n\n"
        "Decision checks:\n\n"
        f"- finite moving chains: `{decision.get('finite_moving_ok', 'unknown')}`\n"
        f"- acceptance ok: `{decision.get('acceptance_ok', 'unknown')}`\n"
        f"- rough split R-hat ok: `{decision.get('ridge_rhat_ok', 'unknown')}`\n"
        f"- high-probability edge ok: `{decision.get('edge_ok', 'unknown')}`\n"
        f"- ridge-separated starts collapsed enough: `{decision.get('final_median_separation_ok', 'unknown')}`\n"
        f"- comparable top posterior values: `{decision.get('comparable_top_logprob', 'unknown')}`\n\n"
        "Remaining blockers:\n\n"
        + "".join(f"- {item}\n" for item in remaining)
        + "\nArtifacts:\n\n"
        f"- result JSON: `{rel(RESULT_JSON)}`\n"
        f"- chain summary: `{rel(CHAIN_SUMMARY_TSV)}`\n"
        f"- split diagnostics: `{rel(SPLIT_DIAG_TSV)}`\n"
        f"- live progress: `{rel(LIVE_PROGRESS)}`\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D386 Gap Ledger Update\n\n"
        f"Verdict: `{verdict}`.\n\n"
        "D386 updates the posterior/synthetic lane only. It does not close OBC, "
        "Appendix I--L, final full-BGS surface authority, or the final committee "
        "report gate.\n\n"
        "Remaining blockers:\n\n"
        + "".join(f"- {item}\n" for item in remaining),
        encoding="utf-8",
    )
    READOUT.write_text(
        "# Senior PI Readout: D386\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Final ridge median separation in pooled SD units: `{summary.get('final_ridge_median_separation_pooled_sd', 'unknown')}`.\n"
        f"Ridge rough split R-hat: `{summary.get('rough_split_rhat_ridge', 'unknown')}`.\n"
        f"Top log-posterior spread: `{summary.get('top_logprob_spread', 'unknown')}`.\n\n"
        "This is still not a final posterior convergence certificate. The next "
        "step is determined by the remaining blocker ledger, not by the fact that "
        "D386 itself closed.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D386 Node 001: Ridge-Spread Bounded Posterior Runtime\n\n"
        f"Verdict: `{verdict}`.\n\n"
        "Hypothesis: separated starts along the D384 ridge either collapse toward "
        "a common posterior region or reveal a live ridge/nonidentification "
        "blocker.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--walkers", type=int, default=96)
    parser.add_argument("--steps", type=int, default=96)
    parser.add_argument("--processes", type=int, default=2)
    parser.add_argument("--radius", type=float, default=0.01)
    parser.add_argument("--max-attempts", type=int, default=800)
    parser.add_argument("--offset", type=float, default=0.12)
    parser.add_argument("--seeds", type=int, nargs="+", default=[38601, 38602, 38603])
    args = parser.parse_args()

    started = time.time()
    for path in (RUN, LOCAL, OUTPUT, LOGS, NODE_DIR):
        path.mkdir(parents=True, exist_ok=True)
    for key in ["MPLCONFIGDIR", "NUMBA_CACHE_DIR", "XDG_CACHE_HOME"]:
        os.environ.setdefault(key, str(RUN / key.lower()))
        Path(os.environ[key]).mkdir(parents=True, exist_ok=True)
    LIVE_PROGRESS.write_text("# D386 Live Progress\n\n", encoding="utf-8")
    result: dict[str, Any] = {
        "phase": "D386",
        "objective": "ridge-spread bounded posterior runtime",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "runtime": vars(args),
        "thresholds": {
            "min_acceptance": PASS_MIN_ACCEPTANCE,
            "ridge_split_rhat_max": RIDGE_SPLIT_RHAT_MAX,
            "final_median_sep_max_pooled_sd": FINAL_MEDIAN_SEP_MAX_POOLED_SD,
            "high_logprob_edge_max": HIGH_LOGPROB_EDGE_MAX,
            "comparable_top_logprob_spread": COMPARABLE_TOP_LOGPROB_SPREAD,
        },
        "nonclaims": [
            "no_publication_grade_posterior_convergence",
            "no_final_full_bgs_surface_authority",
            "no_exact_obc_effect_size_validation",
            "no_appendix_i_l_replication_closure",
            "no_paper_error_claim",
        ],
    }
    try:
        required = [PLAN, D281_SCRIPT, D279_YAML, D279_DATA, D279_MODE, D279_MOD, D279_RESULT, D280_RESULT, D281_RESULT, D302_GRID, D384_BASIS, D385_RESULT]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result.update({"verdict": "D386_RIDGE_SPREAD_RUNTIME_BLOCKED_BY_RUNTIME_FAILURE", "missing": missing, "decision": {}, "remaining_blockers": ["restore missing D386 inputs"]})
            return 1
        if args.walkers < 2 * EXPECTED_NDIM:
            raise RuntimeError(f"walkers must be at least {2 * EXPECTED_NDIM} for {EXPECTED_NDIM} dimensions")
        if len(args.seeds) != 3:
            raise RuntimeError("D386 expects exactly three seeds for negative/zero/positive starts")

        append_progress("Preparing package-local D386 inputs")
        prepare_local_inputs()
        append_progress("Loading active-lambda model via D281 setup")
        mod, loaded, names, raw_mode = setup_active_lambda_model()
        if len(names) != EXPECTED_NDIM or int(getattr(mod, "ndim", len(names))) != EXPECTED_NDIM:
            raise RuntimeError(f"unexpected active-lambda dimension: ndim={getattr(mod, 'ndim', None)}, names={len(names)}")
        basis, basis_row = ridge_basis()
        d302_center = active_lambda_center_from_d302()
        start_specs = [
            ("ridge_negative", -abs(args.offset), int(args.seeds[0])),
            ("ridge_zero", 0.0, int(args.seeds[1])),
            ("ridge_positive", abs(args.offset), int(args.seeds[2])),
        ]
        raw_ev = evaluate(mod, raw_mode)
        if not raw_ev["finite"]:
            raise RuntimeError(f"raw mode is nonfinite: {raw_ev}")

        start_eval_rows: list[dict[str, Any]] = []
        start_attempt_rows: list[dict[str, Any]] = []
        backend_records: list[tuple[str, float, Path]] = []
        for label, offset, seed in start_specs:
            center = ridge_center(raw_mode, names, basis, offset)
            ev = evaluate(mod, center)
            used_offset = offset
            repaired = False
            if not ev["finite"] and offset != 0.0:
                used_offset = offset * (2.0 / 3.0)
                center = ridge_center(raw_mode, names, basis, used_offset)
                ev = evaluate(mod, center)
                repaired = True
            frac = fractional_coords(center, names, d302_center)
            ridge_coord, orth = ridge_project(frac, basis)
            start_eval_rows.append(
                {
                    "start_label": label,
                    "requested_offset": offset,
                    "used_offset": used_offset,
                    "repaired": repaired,
                    "ridge_coordinate": float(ridge_coord),
                    "orthogonal_norm": float(orth),
                    "theta_frac": float(frac[0]),
                    "sig_i_frac": float(frac[1]),
                    "sig_r_frac": float(frac[2]),
                    "lprior": ev["lprior"],
                    "llike": ev["llike"],
                    "lprob": ev["lprob"],
                    "finite": ev["finite"],
                    "error": ev["error"],
                }
            )
            write_tsv(START_EVAL_TSV, start_eval_rows, list(start_eval_rows[0].keys()))
            if not ev["finite"]:
                result.update({"verdict": "D386_RIDGE_SPREAD_RUNTIME_BLOCKED_BY_NONFINITE_STARTS", "start_evaluations": start_eval_rows, "decision": {}, "remaining_blockers": ["D386 ridge-offset starts are nonfinite under bounded repair"]})
                return 1
            backend, attempts, reused = run_chain(mod, names, center, label, seed, args.walkers, args.steps, args.processes, args.radius, args.max_attempts)
            start_attempt_rows.extend(attempts)
            if start_attempt_rows:
                write_tsv(START_ATTEMPTS_TSV, start_attempt_rows, list(start_attempt_rows[0].keys()))
            backend_records.append((label, used_offset, backend))

        chain_rows: list[dict[str, Any]] = []
        frac_rows: list[dict[str, Any]] = []
        split_groups: list[np.ndarray] = []
        for label, offset, backend in backend_records:
            summary, frows, groups = summarize_backend(backend, names, basis, d302_center, label, offset, args.steps)
            chain_rows.append(summary)
            frac_rows.extend(frows)
            split_groups.extend(groups["ridge_by_half"])
            write_tsv(CHAIN_SUMMARY_TSV, chain_rows, list(chain_rows[0].keys()))
            write_tsv(FRACTION_Q_TSV, frac_rows, list(frac_rows[0].keys()))

        final_medians = [float(row["ridge_last_half_q50"]) for row in chain_rows]
        ridge_sds = [float(row["ridge_sd"]) for row in chain_rows if float(row["ridge_sd"]) > 0]
        pooled_sd = math.sqrt(sum(sd * sd for sd in ridge_sds) / len(ridge_sds)) if ridge_sds else math.nan
        final_sep = max(final_medians) - min(final_medians)
        final_sep_z = final_sep / pooled_sd if math.isfinite(pooled_sd) and pooled_sd > 0 else math.inf
        top_values = [float(row["log_prob_max"]) for row in chain_rows]
        top_spread = max(top_values) - min(top_values)
        ridge_rhat = rough_split_rhat(split_groups)
        max_edge = max(float(row["top5_empirical_ridge_edge_share"]) for row in chain_rows)
        min_acceptance = min(float(row["acceptance_fraction"]) for row in chain_rows)
        finite_moving_ok = all(int(row["accepted_moves"]) > 0 and int(row["active_steps"]) > 0 for row in chain_rows)
        acceptance_ok = min_acceptance >= PASS_MIN_ACCEPTANCE
        ridge_rhat_ok = math.isfinite(ridge_rhat) and ridge_rhat <= RIDGE_SPLIT_RHAT_MAX
        edge_ok = max_edge <= HIGH_LOGPROB_EDGE_MAX
        final_median_separation_ok = final_sep_z <= FINAL_MEDIAN_SEP_MAX_POOLED_SD
        comparable_top = top_spread <= COMPARABLE_TOP_LOGPROB_SPREAD

        split_rows = [
            {
                "variable": "ridge_coordinate",
                "rough_split_rhat": ridge_rhat,
                "groups": len(split_groups),
                "group_size": min(len(group) for group in split_groups),
                "means": json.dumps([float(np.nanmean(group)) for group in split_groups]),
            }
        ]
        write_tsv(SPLIT_DIAG_TSV, split_rows, list(split_rows[0].keys()))
        high_rows = [
            {
                "start_label": row["start_label"],
                "top5_empirical_ridge_edge_share": row["top5_empirical_ridge_edge_share"],
                "top5_d302_box_share": row["top5_d302_box_share"],
                "top5_d302_box_edge_share": row["top5_d302_box_edge_share"],
                "top5_ridge_q05": row["top5_ridge_q05"],
                "top5_ridge_q50": row["top5_ridge_q50"],
                "top5_ridge_q95": row["top5_ridge_q95"],
            }
            for row in chain_rows
        ]
        write_tsv(HIGH_LOGPROB_TSV, high_rows, list(high_rows[0].keys()))

        if finite_moving_ok and acceptance_ok and ridge_rhat_ok and edge_ok and final_median_separation_ok:
            verdict = "D386_RIDGE_SPREAD_RUNTIME_SUPPORTS_RESTRICTED_POSTERIOR_WITH_LIMITS"
        elif finite_moving_ok and acceptance_ok and comparable_top and not final_median_separation_ok:
            verdict = "D386_RIDGE_SPREAD_RUNTIME_SUPPORTS_LIVE_RIDGE_BLOCKER"
        elif finite_moving_ok and acceptance_ok:
            verdict = "D386_RIDGE_SPREAD_RUNTIME_SUPPORTS_LIVE_RIDGE_BLOCKER"
        else:
            verdict = "D386_RIDGE_SPREAD_RUNTIME_BLOCKED_BY_RUNTIME_FAILURE"

        remaining = [
            "D386 is bounded posterior-mechanics evidence only; it is not publication-grade posterior convergence.",
            "OBC/effect-size validation remains blocked unless a same-object official-mask comparator or accepted approximation certificate is constructed.",
            "Appendix I--L same-object replication remains unresolved under current public/local artifacts.",
            "Final committee report/PDF must be rebuilt and audited after integrating D386 and remaining blocker statements.",
            "Final full-BGS surface authority remains blocked; restricted active-lambda is still the honest surface of record unless stronger gates pass.",
        ]
        manifest_paths = [START_EVAL_TSV, CHAIN_SUMMARY_TSV, SPLIT_DIAG_TSV, HIGH_LOGPROB_TSV, FRACTION_Q_TSV, LIVE_PROGRESS]
        if START_ATTEMPTS_TSV.exists():
            manifest_paths.append(START_ATTEMPTS_TSV)
        manifest_rows = [{"artifact": rel(path), "sha256": sha256(path), "role": path.name} for path in manifest_paths]
        write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "sha256", "role"])

        result.update(
            {
                "verdict": verdict,
                "basis_source": basis_row.get("source", ""),
                "ridge_unit_vector": [float(x) for x in basis],
                "raw_mode_evaluation": raw_ev,
                "start_evaluations": start_eval_rows,
                "chain_summaries": chain_rows,
                "decision": {
                    "finite_moving_ok": finite_moving_ok,
                    "acceptance_ok": acceptance_ok,
                    "ridge_rhat_ok": ridge_rhat_ok,
                    "edge_ok": edge_ok,
                    "final_median_separation_ok": final_median_separation_ok,
                    "comparable_top_logprob": comparable_top,
                    "pass_gate": verdict == "D386_RIDGE_SPREAD_RUNTIME_SUPPORTS_RESTRICTED_POSTERIOR_WITH_LIMITS",
                },
                "ridge_runtime_summary": {
                    "successful_chain_count": len(chain_rows),
                    "start_labels": [row["start_label"] for row in chain_rows],
                    "final_ridge_median_by_start": {row["start_label"]: row["ridge_last_half_q50"] for row in chain_rows},
                    "final_ridge_median_separation_pooled_sd": final_sep_z,
                    "rough_split_rhat_ridge": ridge_rhat,
                    "top_logprob_by_start": {row["start_label"]: row["log_prob_max"] for row in chain_rows},
                    "top_logprob_spread": top_spread,
                    "min_acceptance": min_acceptance,
                    "max_high_logprob_edge_share": max_edge,
                },
                "artifacts": {
                    "result_json": rel(RESULT_JSON),
                    "start_evaluations": rel(START_EVAL_TSV),
                    "chain_summary": rel(CHAIN_SUMMARY_TSV),
                    "split_diagnostics": rel(SPLIT_DIAG_TSV),
                    "high_logprob": rel(HIGH_LOGPROB_TSV),
                    "fraction_quantiles": rel(FRACTION_Q_TSV),
                    "manifest": rel(MANIFEST_TSV),
                    "live_progress": rel(LIVE_PROGRESS),
                },
                "input_hashes": {
                    "d279_yaml": sha256(D279_YAML),
                    "d279_mod": sha256(D279_MOD),
                    "d384_basis": sha256(D384_BASIS),
                    "d385_result": sha256(D385_RESULT),
                },
                "remaining_blockers": remaining,
                "next_frontier": "integrate D386 into committee report and continue OBC/effect-size or Appendix I-L blocker lanes; do not stop at D386",
            }
        )
        append_progress(f"D386 closed with verdict {verdict}")
        return 0 if verdict in {"D386_RIDGE_SPREAD_RUNTIME_SUPPORTS_RESTRICTED_POSTERIOR_WITH_LIMITS", "D386_RIDGE_SPREAD_RUNTIME_SUPPORTS_LIVE_RIDGE_BLOCKER"} else 1
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D386_RIDGE_SPREAD_RUNTIME_BLOCKED_BY_RUNTIME_FAILURE",
                "error_type": type(exc).__name__,
                "error": str(exc),
                "traceback_tail": traceback.format_exc().splitlines()[-120:],
                "decision": {},
                "remaining_blockers": [
                    "repair D386 runtime failure or lower to a smaller bounded smoke before using ridge-spread evidence",
                    "OBC/effect-size validation remains unresolved",
                    "Appendix I--L same-object replication remains unresolved",
                    "Final committee report/PDF remains incomplete",
                ],
            }
        )
        append_progress(f"D386 runtime failed: {type(exc).__name__}: {exc}")
        return 1
    finally:
        result["elapsed_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        if result.get("decision") is not None:
            write_markdown(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default), flush=True)


if __name__ == "__main__":
    raise SystemExit(main())
