#!/usr/bin/env python3
"""D270 Appendix D.1 and Appendix N sampler-backed dossier.

This script does not rerun MCMC. It reads the captured author sampler HDF
backend, the exact D270 ``mcmc_summary`` table, and the printed RES appendix
Table D.1 values extracted from the official appendix text.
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
OUT = PKG / "output"
FIGDIR = PKG / "generated_figures"
TABLEDIR = PKG / "generated_tables"

SAMPLER = OUT / "bgs_final0_sampler.h5"
SUMMARY = RUN / "d270_mcmc_summary.tsv"
OFFICIAL_APPENDIX_TEXT = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/"
    / "bgs_d266_published_results_graph_table_replication_dossier_2026_06_30/"
    / "extracted_official_text/res_appendix_published_text.txt"
)

RESULT_JSON = RUN / "d270_appendix_d1_n_sampler_dossier_result.json"
D1_TSV = TABLEDIR / "table_d1_exact_sampler_comparison.tsv"
N_DIAG_TSV = RUN / "d270_appendix_n_convergence_diagnostics.tsv"
N_STATUS_TSV = RUN / "d270_appendix_n_traceplot_status.tsv"
MANIFEST_TSV = RUN / "d270_appendix_d1_n_sampler_manifest.tsv"

TUNE = 500
IAT_WINDOW_C = 50
MAX_TRACE_CHAINS_DRAWN = 199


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


def read_exact_summary(path: Path) -> dict[str, dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        first = reader.fieldnames[0] if reader.fieldnames else None
        if first in ("", None):
            name_field = first
        else:
            name_field = reader.fieldnames[0]
        rows: dict[str, dict[str, str]] = {}
        for row in reader:
            name = row.pop(name_field)
            rows[name] = row
    return rows


def r3(value: Any) -> float:
    return round(float(value), 3)


def fmt(value: Any) -> str:
    if value is None or value == "":
        return ""
    f = float(value)
    if not math.isfinite(f):
        return str(value)
    return f"{f:.6g}"


def official_table_d1_rows() -> list[dict[str, Any]]:
    """Printed RES Appendix Table D.1 values from official appendix text.

    Source witness: ``res_appendix_published_text.txt`` around the Table D.1
    anchor extracted from the official RES appendix PDF.
    """

    return [
        {"printed_symbol": "rho_g", "description": "AR(1) fiscal", "summary_name": "rho_g", "dist": "beta", "prior_mean": 0.500, "prior_sd": 0.200, "mean": 0.704, "sd": 0.145, "hpd_5": 0.547, "hpd_95": 0.985},
        {"printed_symbol": "rho_r", "description": "AR(1) monetary", "summary_name": "rho_r", "dist": "beta", "prior_mean": 0.500, "prior_sd": 0.200, "mean": 0.751, "sd": 0.086, "hpd_5": 0.620, "hpd_95": 0.895},
        {"printed_symbol": "rho_z", "description": "AR(1) technology", "summary_name": "rho_z", "dist": "beta", "prior_mean": 0.500, "prior_sd": 0.200, "mean": 0.983, "sd": 0.018, "hpd_5": 0.960, "hpd_95": 0.999},
        {"printed_symbol": "rho_i", "description": "AR(1) MEI", "summary_name": "rho_i", "dist": "beta", "prior_mean": 0.500, "prior_sd": 0.200, "mean": 0.721, "sd": 0.070, "hpd_5": 0.611, "hpd_95": 0.833},
        {"printed_symbol": "rho_p", "description": "AR(1) price markup", "summary_name": "rho_p", "dist": "beta", "prior_mean": 0.500, "prior_sd": 0.200, "mean": 0.744, "sd": 0.124, "hpd_5": 0.541, "hpd_95": 0.940},
        {"printed_symbol": "rho_w", "description": "AR(1) wage markup", "summary_name": "rho_w", "dist": "beta", "prior_mean": 0.500, "prior_sd": 0.200, "mean": 0.273, "sd": 0.110, "hpd_5": 0.096, "hpd_95": 0.453},
        {"printed_symbol": "rho_u", "description": "AR(1) risk premium", "summary_name": "rho_u", "dist": "beta", "prior_mean": 0.500, "prior_sd": 0.200, "mean": 0.880, "sd": 0.019, "hpd_5": 0.849, "hpd_95": 0.912},
        {"printed_symbol": "rho_lk", "description": "AR(1) financial", "summary_name": "rho_lk", "dist": "beta", "prior_mean": 0.500, "prior_sd": 0.200, "mean": 0.915, "sd": 0.031, "hpd_5": 0.864, "hpd_95": 0.965},
        {"printed_symbol": "mu_p", "description": "MA(1) price markup", "summary_name": "mu_p", "dist": "beta", "prior_mean": 0.500, "prior_sd": 0.200, "mean": 0.641, "sd": 0.158, "hpd_5": 0.392, "hpd_95": 0.884},
        {"printed_symbol": "mu_w", "description": "MA(1) wage markup", "summary_name": "mu_w", "dist": "beta", "prior_mean": 0.500, "prior_sd": 0.200, "mean": 0.425, "sd": 0.093, "hpd_5": 0.275, "hpd_95": 0.567},
        {"printed_symbol": "rho_gz", "description": "Fiscal technology", "summary_name": "rho_gz", "dist": "normal", "prior_mean": 0.500, "prior_sd": 0.250, "mean": 0.574, "sd": 0.138, "hpd_5": 0.325, "hpd_95": 0.777},
        {"printed_symbol": "sig_g", "description": "Std. dev. fiscal", "summary_name": "sig_g", "dist": "inv. gamma", "prior_mean": 0.100, "prior_sd": 0.250, "mean": 0.202, "sd": 0.051, "hpd_5": 0.129, "hpd_95": 0.296},
        {"printed_symbol": "sig_r", "description": "Std. dev. monetary", "summary_name": "sig_r", "dist": "inv. gamma", "prior_mean": 0.100, "prior_sd": 0.250, "mean": 0.076, "sd": 0.007, "hpd_5": 0.065, "hpd_95": 0.087},
        {"printed_symbol": "sig_z", "description": "Std. dev. technology", "summary_name": "sig_z", "dist": "inv. gamma", "prior_mean": 0.100, "prior_sd": 0.250, "mean": 0.349, "sd": 0.036, "hpd_5": 0.290, "hpd_95": 0.407},
        {"printed_symbol": "sig_i", "description": "Std. dev. MEI", "summary_name": "sig_i", "dist": "inv. gamma", "prior_mean": 0.100, "prior_sd": 0.250, "mean": 0.435, "sd": 0.055, "hpd_5": 0.340, "hpd_95": 0.517},
        {"printed_symbol": "sig_p", "description": "Std. dev. price markup", "summary_name": "sig_p", "dist": "inv. gamma", "prior_mean": 0.100, "prior_sd": 0.250, "mean": 0.114, "sd": 0.015, "hpd_5": 0.091, "hpd_95": 0.138},
        {"printed_symbol": "sig_w", "description": "Std. dev. wage markup", "summary_name": "sig_w", "dist": "inv. gamma", "prior_mean": 0.100, "prior_sd": 0.250, "mean": 0.605, "sd": 0.049, "hpd_5": 0.521, "hpd_95": 0.683},
        {"printed_symbol": "sig_u", "description": "Std. dev. risk premium", "summary_name": "sig_u", "dist": "inv. gamma", "prior_mean": 0.100, "prior_sd": 0.250, "mean": 0.570, "sd": 0.102, "hpd_5": 0.395, "hpd_95": 0.723},
        {"printed_symbol": "sig_lk", "description": "Std. dev. financial", "summary_name": "sig_lk", "dist": "inv. gamma", "prior_mean": 0.100, "prior_sd": 0.250, "mean": 0.412, "sd": 0.095, "hpd_5": 0.269, "hpd_95": 0.587},
    ]


def compare_table_d1(summary: dict[str, dict[str, str]]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    missing = 0
    mismatches = 0
    for official in official_table_d1_rows():
        name = official["summary_name"]
        exact = summary.get(name)
        if exact is None:
            missing += 1
            rows.append({**official, "comparison_status": "missing_from_exact_summary"})
            continue
        row: dict[str, Any] = {
            "printed_symbol": official["printed_symbol"],
            "description": official["description"],
            "summary_name": name,
            "official_source": rel(OFFICIAL_APPENDIX_TEXT),
            "official_dist": official["dist"],
            "exact_dist": exact["distribution"],
            "official_prior_mean": fmt(official["prior_mean"]),
            "exact_prior_mean": fmt(exact["pst_mean"]),
            "official_prior_sd": fmt(official["prior_sd"]),
            "exact_prior_sd": fmt(exact["sd/df"]),
            "official_mean": fmt(official["mean"]),
            "exact_mean": fmt(exact["mean"]),
            "official_sd": fmt(official["sd"]),
            "exact_sd": fmt(exact["sd"]),
            "official_hpd_5": fmt(official["hpd_5"]),
            "exact_hpd_5": fmt(exact["hpd_5"]),
            "official_hpd_95": fmt(official["hpd_95"]),
            "exact_hpd_95": fmt(exact["hpd_95"]),
            "exact_mc_error": fmt(exact.get("mc_error", "")),
        }
        checks = []
        for label, exact_col in (
            ("prior_mean", "pst_mean"),
            ("prior_sd", "sd/df"),
            ("mean", "mean"),
            ("sd", "sd"),
            ("hpd_5", "hpd_5"),
            ("hpd_95", "hpd_95"),
        ):
            ok = r3(official[label]) == r3(exact[exact_col])
            checks.append(ok)
            row[f"{label}_match_3dp"] = ok
        row["dist_match_normalized"] = official["dist"].replace(".", "").replace(" ", "_") in exact["distribution"].replace(".", "").replace(" ", "_")
        row["comparison_status"] = "match_3dp" if all(checks) else "mismatch_3dp"
        if not all(checks):
            mismatches += 1
        rows.append(row)
    result = {
        "rows_compared": len(rows),
        "missing_count": missing,
        "mismatch_count": mismatches,
        "status": "PASS_TABLE_D1_EXACT_SAMPLER_MATCHES_PRINTED_3DP" if missing == 0 and mismatches == 0 else "BLOCKED_TABLE_D1_EXACT_SAMPLER_MISMATCH",
    }
    return rows, result


def load_sampler() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    with h5py.File(SAMPLER, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"])
        log_prob = np.asarray(handle["mcmc/log_prob"])
        accepted = np.asarray(handle["mcmc/accepted"])
    return chain, log_prob, accepted


def split_rhat(samples: np.ndarray) -> float:
    """Compute split R-hat using chains split in half over the retained window."""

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
    if w <= 0:
        return float("nan")
    var_hat = ((n - 1) / n) * w + b / n
    return float(math.sqrt(var_hat / w))


def fallback_iat_1d(x: np.ndarray, max_lag: int = IAT_WINDOW_C) -> float:
    y = np.asarray(x, dtype=float)
    y = y - np.mean(y)
    denom = float(np.dot(y, y))
    if denom <= 0:
        return float("nan")
    rho_sum = 0.0
    for lag in range(1, min(max_lag, y.size - 1) + 1):
        rho = float(np.dot(y[:-lag], y[lag:]) / denom)
        if rho < 0:
            break
        rho_sum += rho
    return float(1.0 + 2.0 * rho_sum)


def iat_by_parameter(retained: np.ndarray, names: list[str]) -> tuple[dict[str, float], str]:
    try:
        import emcee

        tau = emcee.autocorr.integrated_time(retained, c=IAT_WINDOW_C, tol=0, quiet=True)
        return {name: float(tau[idx]) for idx, name in enumerate(names)}, "emcee.integrated_time_c50_tol0"
    except Exception:
        tau_map: dict[str, float] = {}
        for idx, name in enumerate(names):
            per_chain = [fallback_iat_1d(retained[:, c, idx]) for c in range(retained.shape[1])]
            tau_map[name] = float(np.nanmedian(per_chain))
        return tau_map, "fallback_median_per_chain_positive_sequence_c50"


def convergence_rows(chain: np.ndarray, log_prob: np.ndarray, accepted: np.ndarray, names: list[str]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    retained = chain[-TUNE:]
    first = retained[: TUNE // 2]
    second = retained[TUNE // 2 :]
    flat = retained.reshape(-1, retained.shape[-1])
    tau, tau_method = iat_by_parameter(retained, names)
    rows: list[dict[str, Any]] = []
    for idx, name in enumerate(names):
        vals = flat[:, idx]
        sd = float(np.std(vals, ddof=1))
        first_mean = float(np.mean(first[:, :, idx]))
        second_mean = float(np.mean(second[:, :, idx]))
        split_diff_sd = abs(first_mean - second_mean) / (sd + 1e-12)
        tau_val = tau.get(name, float("nan"))
        rows.append(
            {
                "parameter": name,
                "retained_draw_count": int(flat.shape[0]),
                "retained_steps": int(retained.shape[0]),
                "chains": int(retained.shape[1]),
                "mean": float(np.mean(vals)),
                "sd": sd,
                "p05": float(np.quantile(vals, 0.05)),
                "median": float(np.quantile(vals, 0.50)),
                "p95": float(np.quantile(vals, 0.95)),
                "first_half_mean": first_mean,
                "second_half_mean": second_mean,
                "split_mean_diff_in_sd": float(split_diff_sd),
                "split_rhat": split_rhat(retained[:, :, idx]),
                "iat_c50": tau_val,
                "iat_method": tau_method,
                "iat_less_than_n_over_50": bool(np.isfinite(tau_val) and tau_val < retained.shape[0] / 50.0),
            }
        )
    max_tau = float(np.nanmax([row["iat_c50"] for row in rows]))
    min_tau = float(np.nanmin([row["iat_c50"] for row in rows]))
    max_rhat = float(np.nanmax([row["split_rhat"] for row in rows]))
    max_split_diff = float(np.nanmax([row["split_mean_diff_in_sd"] for row in rows]))
    meta = {
        "chain_shape": "x".join(str(x) for x in chain.shape),
        "log_prob_shape": "x".join(str(x) for x in log_prob.shape),
        "accepted_shape": "x".join(str(x) for x in accepted.shape),
        "retained_steps": TUNE,
        "retained_chains": int(chain.shape[1]),
        "retained_draws": int(TUNE * chain.shape[1]),
        "mean_acceptance_fraction": float(np.mean(accepted / chain.shape[0])),
        "max_log_prob_retained": float(np.max(log_prob[-TUNE:])),
        "iat_method": tau_method,
        "iat_window_c": IAT_WINDOW_C,
        "min_iat_c50": min_tau,
        "max_iat_c50": max_tau,
        "max_split_rhat": max_rhat,
        "max_split_mean_diff_in_sd": max_split_diff,
        "appendix_text_claimed_total_samples": 5000,
        "appendix_text_claimed_kept_samples": 500,
        "appendix_text_claimed_chains": 200,
        "captured_hdf_total_samples": int(chain.shape[0]),
        "captured_hdf_chains": int(chain.shape[1]),
        "structure_status": "HDF_HAS_4500_STEPS_199_CHAINS_VS_APPENDIX_TEXT_5000_STEPS_200_CHAINS",
    }
    return rows, meta


def plot_appendix_n(chain: np.ndarray, names: list[str]) -> list[dict[str, Any]]:
    import matplotlib

    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    FIGDIR.mkdir(parents=True, exist_ok=True)
    status_rows: list[dict[str, Any]] = []
    warmup_end = max(0, chain.shape[0] - TUNE)
    chunks = [names[i : i + 8] for i in range(0, len(names), 8)]
    for fig_idx, chunk in enumerate(chunks, start=18):
        if fig_idx > 24:
            break
        nrows = len(chunk)
        fig, axes = plt.subplots(nrows, 2, figsize=(13.0, max(3.0, 1.65 * nrows)), constrained_layout=True)
        if nrows == 1:
            axes = np.asarray([axes])
        for local_idx, name in enumerate(chunk):
            param_idx = names.index(name)
            data = chain[:, :, param_idx]
            retained = data[-TUNE:].reshape(-1)
            ax_hist = axes[local_idx, 0]
            ax_trace = axes[local_idx, 1]
            ax_hist.hist(retained, bins=40, density=True, color="#4C78A8", alpha=0.82)
            ax_hist.axvline(np.mean(retained), color="#A23B2A", lw=1.2)
            ax_hist.set_title(name, fontsize=8)
            ax_hist.tick_params(labelsize=6)
            ax_trace.plot(np.arange(warmup_end), data[:warmup_end, :MAX_TRACE_CHAINS_DRAWN], color="#7A2E2E", alpha=0.018, lw=0.35)
            ax_trace.plot(np.arange(warmup_end, chain.shape[0]), data[warmup_end:, :MAX_TRACE_CHAINS_DRAWN], color="#2F6EA3", alpha=0.035, lw=0.45)
            ax_trace.plot(np.arange(chain.shape[0]), np.median(data, axis=1), color="black", lw=0.7)
            ax_trace.axvline(warmup_end, color="black", ls="--", lw=0.6, alpha=0.55)
            ax_trace.tick_params(labelsize=6)
            ax_trace.set_xlim(0, chain.shape[0] - 1)
        fig.suptitle(f"Appendix N.{fig_idx} sampler-backed trace dossier from captured author HDF", fontsize=10)
        pdf = FIGDIR / f"figure_n{fig_idx}_sampler_trace_dossier.pdf"
        png = FIGDIR / f"figure_n{fig_idx}_sampler_trace_dossier.png"
        fig.savefig(pdf)
        fig.savefig(png, dpi=170)
        plt.close(fig)
        status_rows.append(
            {
                "appendix_figure": f"N.{fig_idx}",
                "parameters": ",".join(chunk),
                "generated_pdf": rel(pdf),
                "generated_png": rel(png),
                "trace_source": rel(SAMPLER),
                "claim_status": "sampler_backed_trace_dossier_not_pixel_identity",
                "nonclaim": "does_not_certify_exact_published_traceplot_layout_or_missing_200th_chain",
            }
        )
    return status_rows


def main() -> int:
    start = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)
    TABLEDIR.mkdir(parents=True, exist_ok=True)
    try:
        summary = read_exact_summary(SUMMARY)
        names = list(summary.keys())
        d1_rows, d1_meta = compare_table_d1(summary)
        write_tsv(
            D1_TSV,
            d1_rows,
            [
                "printed_symbol",
                "description",
                "summary_name",
                "official_source",
                "official_dist",
                "exact_dist",
                "official_prior_mean",
                "exact_prior_mean",
                "prior_mean_match_3dp",
                "official_prior_sd",
                "exact_prior_sd",
                "prior_sd_match_3dp",
                "official_mean",
                "exact_mean",
                "mean_match_3dp",
                "official_sd",
                "exact_sd",
                "sd_match_3dp",
                "official_hpd_5",
                "exact_hpd_5",
                "hpd_5_match_3dp",
                "official_hpd_95",
                "exact_hpd_95",
                "hpd_95_match_3dp",
                "exact_mc_error",
                "comparison_status",
            ],
        )
        chain, log_prob, accepted = load_sampler()
        n_rows, n_meta = convergence_rows(chain, log_prob, accepted, names)
        write_tsv(
            N_DIAG_TSV,
            n_rows,
            [
                "parameter",
                "retained_draw_count",
                "retained_steps",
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
                "iat_c50",
                "iat_method",
                "iat_less_than_n_over_50",
            ],
        )
        status_rows = plot_appendix_n(chain, names)
        write_tsv(
            N_STATUS_TSV,
            status_rows,
            ["appendix_figure", "parameters", "generated_pdf", "generated_png", "trace_source", "claim_status", "nonclaim"],
        )
        manifest_rows = [
            {"key": "git_commit", "value": git_commit()},
            {"key": "python", "value": sys.executable},
            {"key": "platform", "value": platform.platform()},
            {"key": "sampler", "value": rel(SAMPLER)},
            {"key": "sampler_size_bytes", "value": SAMPLER.stat().st_size},
            {"key": "sampler_sha256", "value": sha256(SAMPLER)},
            {"key": "exact_summary", "value": rel(SUMMARY)},
            {"key": "official_appendix_text", "value": rel(OFFICIAL_APPENDIX_TEXT)},
            {"key": "table_d1_comparison", "value": rel(D1_TSV)},
            {"key": "appendix_n_diagnostics", "value": rel(N_DIAG_TSV)},
            {"key": "appendix_n_status", "value": rel(N_STATUS_TSV)},
        ]
        write_tsv(MANIFEST_TSV, manifest_rows, ["key", "value"])
        status = "PASS_APPENDIX_D1_AND_N_SAMPLER_DOSSIER_WRITTEN"
        if d1_meta["status"] != "PASS_TABLE_D1_EXACT_SAMPLER_MATCHES_PRINTED_3DP":
            status = "BLOCKED_APPENDIX_D1_MISMATCH_APPENDIX_N_DOSSIER_WRITTEN"
        result = {
            "status": status,
            "wall_time_seconds": time.time() - start,
            "table_d1": d1_meta,
            "appendix_n": n_meta,
            "trace_figures_written": len(status_rows),
            "artifacts": {
                "table_d1_comparison": rel(D1_TSV),
                "appendix_n_diagnostics": rel(N_DIAG_TSV),
                "appendix_n_status": rel(N_STATUS_TSV),
                "manifest": rel(MANIFEST_TSV),
            },
            "nonclaims": [
                "Appendix N figures are sampler-backed diagnostic dossiers, not pixel-identical reproductions of the published traceplot pages.",
                "The captured HDF has 4500 stored iterations and 199 chains, while the appendix text describes 5000 total samples and 200 chains.",
                "This does not close OBC exactness, final full-BGS surface selection, active-CBL design, or pydsge/Dynare final-code matching.",
            ],
        }
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0 if status.startswith("PASS") else 2
    except Exception as exc:  # noqa: BLE001
        result = {
            "status": "BLOCKED_APPENDIX_D1_N_DOSSIER_EXCEPTION",
            "error_type": type(exc).__name__,
            "error": str(exc),
            "traceback_tail": traceback.format_exc().splitlines()[-20:],
            "wall_time_seconds": time.time() - start,
        }
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
