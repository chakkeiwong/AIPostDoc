#!/usr/bin/env python3
"""D289 posterior/convergence dossier from the captured author sampler.

This script does not rerun MCMC. It reads the public author HDF sampler
captured in D270 and computes diagnostics that help decide what posterior and
convergence claims are defensible.
"""

from __future__ import annotations

import csv
import hashlib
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

import h5py
import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
FIGDIR = PKG / "generated_figures"

D270 = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/"
    / "bgs_d270_final_scientific_replication_8h_goal_2026_07_01"
)
SAMPLER = D270 / "output/bgs_final0_sampler.h5"
SUMMARY = D270 / "run/d270_mcmc_summary.tsv"
OFFICIAL_APPENDIX_TEXT = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/"
    / "bgs_d266_published_results_graph_table_replication_dossier_2026_06_30/"
    / "extracted_official_text/res_appendix_published_text.txt"
)

RESULT_JSON = RUN / "d289_author_sampler_posterior_convergence_result.json"
STRUCTURE_TSV = RUN / "d289_structure_reconciliation.tsv"
ACCEPTANCE_TSV = RUN / "d289_acceptance_summary.tsv"
PARAMETER_TSV = RUN / "d289_parameter_diagnostics.tsv"
WINDOW_TSV = RUN / "d289_window_summary.tsv"
LOGPROB_TSV = RUN / "d289_log_prob_windows.tsv"
WORST_TSV = RUN / "d289_worst_diagnostics.tsv"
MANIFEST_TSV = RUN / "d289_artifact_manifest.tsv"
FIG_PNG = FIGDIR / "d289_author_sampler_convergence_diagnostics.png"
FIG_PDF = FIGDIR / "d289_author_sampler_convergence_diagnostics.pdf"

WINDOWS = [500, 1000, 2000, 4500]
IAT_MAX_LAG = 50


def rel(path: Path) -> str:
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
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return proc.stdout.strip() or f"UNKNOWN:{proc.stderr.strip()}"


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def read_parameter_names(path: Path) -> list[str]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        if not reader.fieldnames:
            raise ValueError(f"missing fieldnames in {path}")
        name_field = reader.fieldnames[0]
        return [row[name_field] for row in reader]


def load_sampler(path: Path) -> tuple[np.ndarray, np.ndarray, np.ndarray, dict[str, Any]]:
    with h5py.File(path, "r") as handle:
        group = handle["mcmc"]
        attrs = {key: serializable(value) for key, value in group.attrs.items()}
        chain = np.asarray(group["chain"])
        log_prob = np.asarray(group["log_prob"])
        accepted = np.asarray(group["accepted"])
    return chain, log_prob, accepted, attrs


def serializable(value: Any) -> Any:
    if isinstance(value, np.ndarray):
        if value.size > 12:
            return f"array(shape={value.shape}, dtype={value.dtype})"
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    return value


def structure_rows(chain: np.ndarray, log_prob: np.ndarray, accepted: np.ndarray, attrs: dict[str, Any]) -> list[dict[str, Any]]:
    stored_steps, walkers, ndim = chain.shape
    official_total_samples = 5000
    official_retained_steps = 500
    official_chains = 200
    official_retained_draws_arithmetic = official_retained_steps * official_chains
    captured_retained_draws = min(official_retained_steps, stored_steps) * walkers
    rows = [
        {
            "item": "stored_chain_shape",
            "official_appendix_description": "5000 total samples, 200 chains, 54 parameters",
            "captured_hdf_value": f"{stored_steps}x{walkers}x{ndim}",
            "status": "MISMATCH_TOTAL_STEPS_AND_CHAINS",
            "interpretation": "Captured HDF can support sampler-backed diagnostics but not exact Appendix N sampler-structure identity.",
        },
        {
            "item": "stored_log_prob_shape",
            "official_appendix_description": "one log posterior per sample and chain",
            "captured_hdf_value": "x".join(str(x) for x in log_prob.shape),
            "status": "AVAILABLE",
            "interpretation": "Log-probability path can be inspected for the captured 199 walkers.",
        },
        {
            "item": "accepted_shape",
            "official_appendix_description": "not separately reported in Appendix N text",
            "captured_hdf_value": str(accepted.shape[0]),
            "status": "AVAILABLE",
            "interpretation": "Acceptance counts are available by walker.",
        },
        {
            "item": "retained_draw_count",
            "official_appendix_description": f"{official_retained_steps} x {official_chains} = {official_retained_draws_arithmetic}",
            "captured_hdf_value": str(captured_retained_draws),
            "status": "MISMATCH_BY_ONE_CHAIN",
            "interpretation": "Last-500 retained window gives 99,500 captured draws instead of 100,000 implied by 500 x 200.",
        },
        {
            "item": "hdf_backend_attrs",
            "official_appendix_description": "not reported in Appendix N text",
            "captured_hdf_value": json.dumps(attrs, sort_keys=True),
            "status": "RECORDED",
            "interpretation": "HDF backend metadata is preserved for reproducibility.",
        },
    ]
    return rows


def split_rhat(samples: np.ndarray) -> float:
    nstep, nchain = samples.shape
    half = nstep // 2
    if half < 2 or nchain < 2:
        return float("nan")
    split = np.concatenate([samples[:half].T, samples[-half:].T], axis=0)
    m, n = split.shape
    chain_means = split.mean(axis=1)
    chain_vars = split.var(axis=1, ddof=1)
    b = n * chain_means.var(ddof=1)
    w = chain_vars.mean()
    if not np.isfinite(w) or w <= 0:
        return float("nan")
    var_hat = ((n - 1.0) / n) * w + b / n
    return float(math.sqrt(max(var_hat / w, 0.0)))


def autocorr_tau_c50(samples: np.ndarray) -> tuple[float, float, float, float]:
    """Return tau_truncated, tau_positive, min/max rho for lags 1..50.

    ``samples`` has shape nstep x nwalkers. We compute autocorrelation along
    the step axis and average across walkers. This is an IAT-style diagnostic
    with the same window-size spirit as Appendix N, not an exact replacement
    for the author's internal convergence routine.
    """

    x = np.asarray(samples, dtype=float)
    centered = x - np.mean(x)
    denom = float(np.mean(centered * centered))
    if not np.isfinite(denom) or denom <= 0:
        return float("nan"), float("nan"), float("nan"), float("nan")
    rhos: list[float] = []
    max_lag = min(IAT_MAX_LAG, x.shape[0] - 1)
    for lag in range(1, max_lag + 1):
        rho = float(np.mean(centered[:-lag] * centered[lag:]) / denom)
        rhos.append(rho)
    if not rhos:
        return float("nan"), float("nan"), float("nan"), float("nan")
    tau_truncated = 1.0 + 2.0 * sum(rhos)
    tau_positive = 1.0
    for rho in rhos:
        if rho < 0:
            break
        tau_positive += 2.0 * rho
    return float(tau_truncated), float(tau_positive), float(min(rhos)), float(max(rhos))


def emcee_iat_map(retained: np.ndarray, names: list[str]) -> tuple[dict[str, float], str]:
    try:
        import emcee

        tau = emcee.autocorr.integrated_time(retained, c=IAT_MAX_LAG, tol=0, quiet=True)
        return {name: float(tau[idx]) for idx, name in enumerate(names)}, "emcee.integrated_time_c50_tol0"
    except Exception as exc:  # noqa: BLE001
        method = f"unavailable:{type(exc).__name__}:{exc}"
        return {name: float("nan") for name in names}, method


def parameter_diagnostics(chain: np.ndarray, names: list[str], window: int) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    retained = chain[-window:]
    flat = retained.reshape(-1, retained.shape[-1])
    emcee_tau, emcee_tau_method = emcee_iat_map(retained, names)
    rows: list[dict[str, Any]] = []
    for idx, name in enumerate(names):
        vals = flat[:, idx]
        data = retained[:, :, idx]
        sd = float(np.std(vals, ddof=1))
        first_mean = float(np.mean(data[: window // 2]))
        second_mean = float(np.mean(data[window // 2 :]))
        split_diff = abs(first_mean - second_mean) / (sd + 1e-12)
        tau_trunc, tau_pos, rho_min, rho_max = autocorr_tau_c50(data)
        tau_emcee = emcee_tau.get(name, float("nan"))
        draw_count = int(vals.size)
        ess_trunc = draw_count / tau_trunc if np.isfinite(tau_trunc) and tau_trunc > 0 else float("nan")
        ess_pos = draw_count / tau_pos if np.isfinite(tau_pos) and tau_pos > 0 else float("nan")
        ess_emcee = draw_count / tau_emcee if np.isfinite(tau_emcee) and tau_emcee > 0 else float("nan")
        chain_means = data.mean(axis=0)
        rhat = split_rhat(data)
        rows.append(
            {
                "window_steps": window,
                "parameter": name,
                "draw_count": draw_count,
                "chains": int(retained.shape[1]),
                "mean": float(np.mean(vals)),
                "sd": sd,
                "p05": float(np.quantile(vals, 0.05)),
                "median": float(np.quantile(vals, 0.50)),
                "p95": float(np.quantile(vals, 0.95)),
                "first_half_mean": first_mean,
                "second_half_mean": second_mean,
                "split_mean_diff_in_sd": float(split_diff),
                "split_rhat": rhat,
                "iat_emcee_c50": tau_emcee,
                "iat_emcee_method": emcee_tau_method,
                "iat_truncated_c50": tau_trunc,
                "iat_positive_c50": tau_pos,
                "iat_min_lag_rho_c50": rho_min,
                "iat_max_lag_rho_c50": rho_max,
                "ess_emcee_c50": ess_emcee,
                "ess_truncated_c50": ess_trunc,
                "ess_positive_c50": ess_pos,
                "iat_emcee_less_than_window_over_50": bool(np.isfinite(tau_emcee) and tau_emcee < window / 50.0),
                "iat_positive_less_than_window_over_50": bool(np.isfinite(tau_pos) and tau_pos < window / 50.0),
                "split_rhat_le_1p1": bool(np.isfinite(rhat) and rhat <= 1.1),
                "chain_mean_sd_over_total_sd": float(np.std(chain_means, ddof=1) / (sd + 1e-12)),
            }
        )
    split_rhats = [row["split_rhat"] for row in rows]
    tau_emcee_values = [row["iat_emcee_c50"] for row in rows]
    tau_pos_values = [row["iat_positive_c50"] for row in rows]
    ess_emcee_values = [row["ess_emcee_c50"] for row in rows]
    ess_pos_values = [row["ess_positive_c50"] for row in rows]
    meta = {
        "window_steps": window,
        "draw_count": int(flat.shape[0]),
        "max_split_rhat": safe_nanmax(split_rhats),
        "parameters_split_rhat_gt_1p1": int(sum(np.isfinite(v) and v > 1.1 for v in split_rhats)),
        "parameters_split_rhat_gt_1p5": int(sum(np.isfinite(v) and v > 1.5 for v in split_rhats)),
        "iat_emcee_method": emcee_tau_method,
        "max_iat_emcee_c50": safe_nanmax(tau_emcee_values),
        "min_ess_emcee_c50": safe_nanmin(ess_emcee_values),
        "parameters_iat_emcee_ge_window_over_50": int(
            sum(np.isfinite(v) and v >= window / 50.0 for v in tau_emcee_values)
        ),
        "max_iat_positive_c50": safe_nanmax(tau_pos_values),
        "min_ess_positive_c50": safe_nanmin(ess_pos_values),
        "parameters_iat_positive_ge_window_over_50": int(
            sum(np.isfinite(v) and v >= window / 50.0 for v in tau_pos_values)
        ),
    }
    return rows, meta


def safe_nanmax(values: list[float]) -> float:
    arr = np.asarray(values, dtype=float)
    return float(np.nanmax(arr)) if np.isfinite(arr).any() else float("nan")


def safe_nanmin(values: list[float]) -> float:
    arr = np.asarray(values, dtype=float)
    return float(np.nanmin(arr)) if np.isfinite(arr).any() else float("nan")


def acceptance_rows(accepted: np.ndarray, iterations: int) -> list[dict[str, Any]]:
    fractions = accepted / iterations
    rows = [
        {"metric": "walker_count", "value": int(accepted.size), "interpretation": "Captured HDF walkers."},
        {"metric": "min_accept_count", "value": float(np.min(accepted)), "interpretation": "Lowest accepted-move count across walkers."},
        {"metric": "median_accept_count", "value": float(np.median(accepted)), "interpretation": "Median accepted-move count across walkers."},
        {"metric": "max_accept_count", "value": float(np.max(accepted)), "interpretation": "Highest accepted-move count across walkers."},
        {"metric": "mean_accept_count", "value": float(np.mean(accepted)), "interpretation": "Mean accepted-move count across walkers."},
        {"metric": "min_accept_fraction", "value": float(np.min(fractions)), "interpretation": "Accepted count divided by stored HDF iterations."},
        {"metric": "median_accept_fraction", "value": float(np.median(fractions)), "interpretation": "Accepted count divided by stored HDF iterations."},
        {"metric": "max_accept_fraction", "value": float(np.max(fractions)), "interpretation": "Accepted count divided by stored HDF iterations."},
        {"metric": "mean_accept_fraction", "value": float(np.mean(fractions)), "interpretation": "Accepted count divided by stored HDF iterations."},
        {"metric": "fraction_walkers_below_0p05", "value": float(np.mean(fractions < 0.05)), "interpretation": "Low-acceptance warning share."},
        {"metric": "fraction_walkers_above_0p15", "value": float(np.mean(fractions > 0.15)), "interpretation": "High-acceptance share under this scale."},
    ]
    return rows


def log_prob_rows(log_prob: np.ndarray, windows: list[int]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    finite = np.isfinite(log_prob)
    best_idx = np.unravel_index(np.nanargmax(np.where(finite, log_prob, np.nan)), log_prob.shape)
    for window in windows:
        data = log_prob[-window:]
        flat = data.reshape(-1)
        finite_flat = np.isfinite(flat)
        finite_values = flat[finite_flat]
        first = data[: window // 2].reshape(-1)
        second = data[window // 2 :].reshape(-1)
        first_finite = first[np.isfinite(first)]
        second_finite = second[np.isfinite(second)]
        rows.append(
            {
                "window_steps": window,
                "finite_fraction": float(np.mean(finite_flat)),
                "draw_count": int(flat.size),
                "finite_mean": float(np.mean(finite_values)) if finite_values.size else float("nan"),
                "finite_median": float(np.median(finite_values)) if finite_values.size else float("nan"),
                "finite_p05": float(np.quantile(finite_values, 0.05)) if finite_values.size else float("nan"),
                "finite_p95": float(np.quantile(finite_values, 0.95)) if finite_values.size else float("nan"),
                "finite_max": float(np.max(finite_values)) if finite_values.size else float("nan"),
                "first_half_finite_mean": float(np.mean(first_finite)) if first_finite.size else float("nan"),
                "second_half_finite_mean": float(np.mean(second_finite)) if second_finite.size else float("nan"),
                "second_minus_first_finite_mean": float(np.mean(second_finite) - np.mean(first_finite))
                if first_finite.size and second_finite.size
                else float("nan"),
                "global_best_step": int(best_idx[0]),
                "global_best_walker": int(best_idx[1]),
                "global_best_log_prob": float(log_prob[best_idx]),
                "best_inside_window": bool(best_idx[0] >= log_prob.shape[0] - window),
            }
        )
    return rows


def window_summary_rows(metas: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for meta in metas:
        window = int(meta["window_steps"])
        structure_exact = window == 500
        diag_pass = (
            meta["parameters_split_rhat_gt_1p1"] == 0
            and meta["parameters_iat_emcee_ge_window_over_50"] == 0
            and np.isfinite(meta["min_ess_positive_c50"])
        )
        rows.append(
            {
                **meta,
                "official_retained_window": bool(structure_exact),
                "conservative_convergence_certificate": "PASS" if diag_pass else "FAIL",
                "interpretation": "Window is diagnostic; exact Appendix N identity still requires 200 chains and 5000 total samples."
                if structure_exact
                else "Sensitivity window not directly described by Appendix N.",
            }
        )
    return rows


def worst_rows(parameter_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    last500 = [row for row in parameter_rows if row["window_steps"] == 500]
    rows: list[dict[str, Any]] = []
    for metric, reverse in [
        ("split_rhat", True),
        ("iat_positive_c50", True),
        ("ess_positive_c50", False),
        ("chain_mean_sd_over_total_sd", True),
    ]:
        sorted_rows = sorted(
            last500,
            key=lambda row: (not np.isfinite(float(row[metric])), float(row[metric])),
            reverse=reverse,
        )
        for rank, row in enumerate(sorted_rows[:12], start=1):
            rows.append(
                {
                    "window_steps": 500,
                    "metric": metric,
                    "rank": rank,
                    "parameter": row["parameter"],
                    "value": row[metric],
                    "split_rhat": row["split_rhat"],
                    "iat_positive_c50": row["iat_positive_c50"],
                    "iat_emcee_c50": row["iat_emcee_c50"],
                    "iat_emcee_method": row["iat_emcee_method"],
                    "ess_positive_c50": row["ess_positive_c50"],
                    "ess_emcee_c50": row["ess_emcee_c50"],
                    "interpretation": "Worst retained-window diagnostic contributor; explanatory, not a standalone paper-error claim.",
                }
            )
    return rows


def make_figure(log_prob: np.ndarray, accepted: np.ndarray, parameter_rows: list[dict[str, Any]]) -> None:
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    FIGDIR.mkdir(parents=True, exist_ok=True)
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    last500 = [row for row in parameter_rows if row["window_steps"] == 500]
    worst_rhat = sorted(last500, key=lambda row: float(row["split_rhat"]), reverse=True)[:10]
    worst_tau = sorted(last500, key=lambda row: float(row["iat_emcee_c50"]), reverse=True)[:10]

    steps = np.arange(log_prob.shape[0])
    logp_median = np.nanmedian(log_prob, axis=1)
    logp_max = np.nanmax(log_prob, axis=1)
    accept_frac = accepted / log_prob.shape[0]

    fig, axes = plt.subplots(2, 2, figsize=(12.5, 8.5), constrained_layout=True)
    ax = axes[0, 0]
    ax.plot(steps, logp_median, color="#2F6EA3", lw=0.9, label="median")
    ax.plot(steps, logp_max, color="#A23B2A", lw=0.9, label="max")
    ax.axvline(log_prob.shape[0] - 500, color="black", ls="--", lw=0.8)
    ax.set_title("Captured author sampler log probability")
    ax.set_xlabel("stored iteration")
    ax.set_ylabel("log probability")
    ax.legend(fontsize=8)

    ax = axes[0, 1]
    ax.hist(accept_frac, bins=28, color="#4C78A8", alpha=0.85)
    ax.axvline(np.mean(accept_frac), color="#A23B2A", lw=1.1)
    ax.set_title("Acceptance fraction by walker")
    ax.set_xlabel("accepted moves / 4500")
    ax.set_ylabel("walkers")

    ax = axes[1, 0]
    ax.barh([row["parameter"] for row in reversed(worst_rhat)], [row["split_rhat"] for row in reversed(worst_rhat)], color="#7A5195")
    ax.axvline(1.1, color="black", ls="--", lw=0.8)
    ax.set_title("Largest split-chain R-hat style values, last 500")
    ax.set_xlabel("split R-hat style diagnostic")

    ax = axes[1, 1]
    ax.barh([row["parameter"] for row in reversed(worst_tau)], [row["iat_emcee_c50"] for row in reversed(worst_tau)], color="#4F8F6B")
    ax.axvline(10.0, color="black", ls="--", lw=0.8)
    ax.set_title("Largest emcee IAT-style values, last 500")
    ax.set_xlabel("emcee integrated_time c=50")

    fig.suptitle("D289 captured-author-sampler posterior/convergence diagnostics", fontsize=12)
    fig.savefig(FIG_PNG, dpi=180)
    fig.savefig(FIG_PDF)
    plt.close(fig)


def result_status(structure: list[dict[str, Any]], window_rows: list[dict[str, Any]], chain: np.ndarray, log_prob: np.ndarray) -> str:
    finite_ok = bool(np.isfinite(chain).all() and np.isfinite(log_prob).all())
    structure_exact = not any(row["status"].startswith("MISMATCH") for row in structure)
    last500 = next(row for row in window_rows if int(row["window_steps"]) == 500)
    cert_pass = last500["conservative_convergence_certificate"] == "PASS"
    if finite_ok and structure_exact and cert_pass:
        return "D289_AUTHOR_SAMPLER_POSTERIOR_CONVERGENCE_CERTIFICATE_WITH_LIMITS"
    return "D289_AUTHOR_SAMPLER_POSTERIOR_CONVERGENCE_BLOCKED_BY_STRUCTURE_OR_DIAGNOSTICS"


def main() -> int:
    start = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    FIGDIR.mkdir(parents=True, exist_ok=True)
    try:
        names = read_parameter_names(SUMMARY)
        chain, log_prob, accepted, attrs = load_sampler(SAMPLER)
        if chain.shape[-1] != len(names):
            raise ValueError(f"parameter name count {len(names)} does not match sampler ndim {chain.shape[-1]}")

        structure = structure_rows(chain, log_prob, accepted, attrs)
        write_tsv(STRUCTURE_TSV, structure, ["item", "official_appendix_description", "captured_hdf_value", "status", "interpretation"])

        acceptance = acceptance_rows(accepted, chain.shape[0])
        write_tsv(ACCEPTANCE_TSV, acceptance, ["metric", "value", "interpretation"])

        parameter_rows: list[dict[str, Any]] = []
        metas: list[dict[str, Any]] = []
        for window in WINDOWS:
            rows, meta = parameter_diagnostics(chain, names, window)
            parameter_rows.extend(rows)
            metas.append(meta)
        parameter_fields = [
            "window_steps",
            "parameter",
            "draw_count",
            "chains",
            "mean",
            "sd",
            "p05",
            "median",
            "p95",
            "first_half_mean",
            "second_half_mean",
            "split_mean_diff_in_sd",
            "split_rhat",
            "iat_emcee_c50",
            "iat_emcee_method",
            "iat_truncated_c50",
            "iat_positive_c50",
            "iat_min_lag_rho_c50",
            "iat_max_lag_rho_c50",
            "ess_emcee_c50",
            "ess_truncated_c50",
            "ess_positive_c50",
            "iat_emcee_less_than_window_over_50",
            "iat_positive_less_than_window_over_50",
            "split_rhat_le_1p1",
            "chain_mean_sd_over_total_sd",
        ]
        write_tsv(PARAMETER_TSV, parameter_rows, parameter_fields)

        window_rows = window_summary_rows(metas)
        write_tsv(
            WINDOW_TSV,
            window_rows,
            [
                "window_steps",
                "draw_count",
                "max_split_rhat",
                "parameters_split_rhat_gt_1p1",
                "parameters_split_rhat_gt_1p5",
                "iat_emcee_method",
                "max_iat_emcee_c50",
                "min_ess_emcee_c50",
                "parameters_iat_emcee_ge_window_over_50",
                "max_iat_positive_c50",
                "min_ess_positive_c50",
                "parameters_iat_positive_ge_window_over_50",
                "official_retained_window",
                "conservative_convergence_certificate",
                "interpretation",
            ],
        )

        log_rows = log_prob_rows(log_prob, WINDOWS)
        write_tsv(
            LOGPROB_TSV,
            log_rows,
            [
                "window_steps",
                "finite_fraction",
                "draw_count",
                "finite_mean",
                "finite_median",
                "finite_p05",
                "finite_p95",
                "finite_max",
                "first_half_finite_mean",
                "second_half_finite_mean",
                "second_minus_first_finite_mean",
                "global_best_step",
                "global_best_walker",
                "global_best_log_prob",
                "best_inside_window",
            ],
        )

        worst = worst_rows(parameter_rows)
        write_tsv(
            WORST_TSV,
            worst,
            [
                "window_steps",
                "metric",
                "rank",
                "parameter",
                "value",
                "split_rhat",
                "iat_positive_c50",
                "iat_emcee_c50",
                "iat_emcee_method",
                "ess_positive_c50",
                "ess_emcee_c50",
                "interpretation",
            ],
        )

        make_figure(log_prob, accepted, parameter_rows)

        artifacts = [
            {"artifact": "structure_reconciliation", "path": rel(STRUCTURE_TSV), "sha256": sha256(STRUCTURE_TSV)},
            {"artifact": "acceptance_summary", "path": rel(ACCEPTANCE_TSV), "sha256": sha256(ACCEPTANCE_TSV)},
            {"artifact": "parameter_diagnostics", "path": rel(PARAMETER_TSV), "sha256": sha256(PARAMETER_TSV)},
            {"artifact": "window_summary", "path": rel(WINDOW_TSV), "sha256": sha256(WINDOW_TSV)},
            {"artifact": "log_prob_windows", "path": rel(LOGPROB_TSV), "sha256": sha256(LOGPROB_TSV)},
            {"artifact": "worst_diagnostics", "path": rel(WORST_TSV), "sha256": sha256(WORST_TSV)},
            {"artifact": "diagnostic_figure_png", "path": rel(FIG_PNG), "sha256": sha256(FIG_PNG)},
            {"artifact": "diagnostic_figure_pdf", "path": rel(FIG_PDF), "sha256": sha256(FIG_PDF)},
        ]
        write_tsv(MANIFEST_TSV, artifacts, ["artifact", "path", "sha256"])

        last500 = next(row for row in window_rows if int(row["window_steps"]) == 500)
        result = {
            "status": result_status(structure, window_rows, chain, log_prob),
            "git_commit": git_commit(),
            "python": sys.executable,
            "platform": platform.platform(),
            "wall_time_seconds": time.time() - start,
            "sampler": rel(SAMPLER),
            "sampler_size_bytes": SAMPLER.stat().st_size,
            "sampler_sha256": sha256(SAMPLER),
            "summary": rel(SUMMARY),
            "official_appendix_text": rel(OFFICIAL_APPENDIX_TEXT),
            "hdf_shape": {
                "chain": list(chain.shape),
                "log_prob": list(log_prob.shape),
                "accepted": list(accepted.shape),
            },
            "finite": {
                "chain_fraction": float(np.mean(np.isfinite(chain))),
                "log_prob_fraction": float(np.mean(np.isfinite(log_prob))),
            },
            "acceptance": {
                "mean_fraction": float(np.mean(accepted / chain.shape[0])),
                "min_fraction": float(np.min(accepted / chain.shape[0])),
                "max_fraction": float(np.max(accepted / chain.shape[0])),
            },
            "last500": {
                "draw_count": int(last500["draw_count"]),
                "max_split_rhat": float(last500["max_split_rhat"]),
                "parameters_split_rhat_gt_1p1": int(last500["parameters_split_rhat_gt_1p1"]),
                "parameters_split_rhat_gt_1p5": int(last500["parameters_split_rhat_gt_1p5"]),
                "iat_emcee_method": last500["iat_emcee_method"],
                "max_iat_emcee_c50": float(last500["max_iat_emcee_c50"]),
                "min_ess_emcee_c50": float(last500["min_ess_emcee_c50"]),
                "parameters_iat_emcee_ge_window_over_50": int(last500["parameters_iat_emcee_ge_window_over_50"]),
                "max_iat_positive_c50": float(last500["max_iat_positive_c50"]),
                "min_ess_positive_c50": float(last500["min_ess_positive_c50"]),
                "parameters_iat_positive_ge_window_over_50": int(last500["parameters_iat_positive_ge_window_over_50"]),
                "conservative_convergence_certificate": last500["conservative_convergence_certificate"],
            },
            "structure_status": "HDF_HAS_4500_STEPS_199_CHAINS_VS_APPENDIX_N_5000_STEPS_200_CHAINS",
            "claim_change": "D289 supports sampler-backed posterior/convergence diagnostics with limits; it blocks publication-grade convergence certification under the conservative structure-plus-diagnostics gate.",
            "nonclaims": [
                "No new posterior sampling or independent estimation was run.",
                "The author sampler remains strong evidence for printed table reproduction, not an independent convergence proof.",
                "The HDF structure prevents exact Appendix N sampler-structure identity.",
                "Split-chain diagnostics are additional warnings and not the same diagnostic reported in Appendix N.",
                "The emcee IAT-style diagnostic and the stricter positive-sequence diagnostic are reported separately because their conventions differ.",
                "D289 does not close OBC, final full-BGS surface, or Appendix I-L same-object robustness blockers.",
            ],
            "artifacts": dict(
                [(row["artifact"], row["path"]) for row in artifacts]
                + [("manifest", rel(MANIFEST_TSV))]
            ),
        }
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0
    except Exception as exc:  # noqa: BLE001
        result = {
            "status": "D289_AUTHOR_SAMPLER_RUNTIME_BLOCKED",
            "error_type": type(exc).__name__,
            "error": str(exc),
            "traceback_tail": traceback.format_exc().splitlines()[-40:],
            "wall_time_seconds": time.time() - start,
        }
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
