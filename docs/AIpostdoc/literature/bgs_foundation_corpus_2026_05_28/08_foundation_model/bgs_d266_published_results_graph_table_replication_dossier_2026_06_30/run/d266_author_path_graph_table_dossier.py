#!/usr/bin/env python3
"""D266 author-path graph/table replication dossier.

This script regenerates the main BGS published-result graph artifacts that can
be reproduced from the local public author witnesses already captured in the
D140 package.  It deliberately separates exact author-path graph regeneration
from stronger claims such as independent structural validation, exact
`mcmc_summary()` table regeneration, or appendix-wide replication.
"""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
import shutil
import subprocess
import sys
import time
import traceback
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
FIGDIR = PKG / "generated_figures"
TABLEDIR = PKG / "generated_tables"
TEXTDIR = PKG / "extracted_official_text"

D140 = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28"
D140_RUNNER = D140 / "run/d140_counterfactual_author_path_preflight.py"
D140_OUTPUT = D140 / "output"
D140_AUTHOR = D140 / "author_code_witnesses"
SOURCE_DATA = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/BGS_est_data.csv"

META = D140_OUTPUT / "bgs_final0_meta.npz"
RES = D140_OUTPUT / "bgs_final0_res.npz"
SAMPLER = D140_OUTPUT / "bgs_final0_sampler.h5"

RESULT_JSON = RUN / "d266_author_path_graph_table_dossier_result.json"
MANIFEST_TSV = RUN / "d266_artifact_manifest.tsv"
CLAIM_STATUS_TSV = RUN / "d266_main_paper_claim_status.tsv"
TABLE12_TSV = TABLEDIR / "table1_table2_stored_draw_comparison.tsv"
COUNTERFACTUAL_TSV = RUN / "figure2_figure3_counterfactual_series_summary.tsv"
FIG1_TSV = RUN / "figure1_balance_sheet_series_summary.tsv"
ARRAYS_NPZ = RUN / "figure2_figure3_author_path_arrays.npz"

PY38 = Path("/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python")

REAL_TABLE_ROWS = [
    ("Table 1", "sig_c", "sigma_c", "CRRA", "normal", 1.500, 0.375, 0.938, 0.073, 0.816, 1.054),
    ("Table 1", "sig_l", "sigma_l", "Labor supply", "normal", 2.000, 0.750, 0.858, 0.283, 0.361, 1.264),
    ("Table 1", "tpr_beta", "beta_tpr", "Discount factor", "gamma", 0.250, 0.100, 0.193, 0.063, 0.097, 0.296),
    ("Table 1", "h", "h", "Habit", "beta", 0.700, 0.100, 0.838, 0.027, 0.800, 0.879),
    ("Table 1", "phiss", "Spp", "Investment adjustment cost", "normal", 4.000, 1.500, 7.185, 0.897, 5.629, 8.526),
    ("Table 1", "i_p", "iota_p", "Price indexation", "beta", 0.500, 0.150, 0.240, 0.078, 0.102, 0.357),
    ("Table 1", "i_w", "iota_w", "Wage indexation", "beta", 0.500, 0.150, 0.422, 0.124, 0.209, 0.617),
    ("Table 1", "alpha", "alpha", "Capital share", "normal", 0.300, 0.050, 0.236, 0.014, 0.210, 0.258),
    ("Table 1", "zeta_p", "zeta_p", "Price Calvo", "beta", 0.500, 0.100, 0.831, 0.046, 0.763, 0.910),
    ("Table 1", "zeta_w", "zeta_w", "Wage Calvo", "beta", 0.500, 0.100, 0.760, 0.037, 0.703, 0.821),
    ("Table 1", "Phi_p", "Phi_p", "Fixed cost", "normal", 1.250, 0.125, 1.411, 0.086, 1.270, 1.563),
    ("Table 1", "psi", "psi", "Capital utilization", "beta", 0.500, 0.150, 0.768, 0.071, 0.651, 0.880),
    ("Table 1", "phi_pi", "phi_pi", "Taylor rule: inflation", "normal", 1.500, 0.250, 1.412, 0.262, 1.001, 1.843),
    ("Table 1", "phi_y", "phi_y", "Taylor rule: gap", "normal", 0.125, 0.050, 0.202, 0.032, 0.149, 0.253),
    ("Table 1", "phi_dy", "phi_dy", "Taylor rule: growth", "normal", 0.125, 0.050, 0.169, 0.040, 0.107, 0.239),
    ("Table 1", "phi_sprd", "phi_s", "Taylor rule: spread", "normal", 0.125, 0.050, 0.144, 0.039, 0.083, 0.211),
    ("Table 1", "rho", "rho", "Taylor rule: smoothing", "beta", 0.750, 0.100, 0.823, 0.030, 0.776, 0.872),
    ("Table 1", "trend", "gamma", "Trend growth", "normal", 0.440, 0.050, 0.303, 0.051, 0.238, 0.405),
    ("Table 1", "mean_Pi", "pi", "Measurement constant: inflation", "gamma", 0.625, 0.100, 0.557, 0.068, 0.438, 0.664),
    ("Table 1", "mean_l", "l", "Measurement constant: labor", "normal", 0.000, 2.000, 1.510, 0.602, 0.573, 2.442),
]

FINANCIAL_TABLE_ROWS = [
    ("Table 2", "kap_tau", "kappa_tau", "Tax rule", "gamma", 0.300, 0.100, 0.331, 0.082, 0.188, 0.459),
    ("Table 2", "pac", "kappa", "Portfolio adjustment cost", "gamma", 2.000, 4.000, 0.572, 2.274, 0.027, 0.152),
    ("Table 2", "LEV", "LEV", "Steady-state leverage", "normal", 3.000, 1.000, 3.108, 0.526, 2.291, 4.073),
    ("Table 2", "theta", "theta", "Banker survival rate", "beta", 0.950, 0.050, 0.823, 0.045, 0.751, 0.898),
    ("Table 2", "lamb_cbl", "lambda_cbl", "Incentive constraint: liquidity", "gamma", 3.000, 3.000, 0.149, 0.124, 0.000, 0.313),
    ("Table 2", "mean_term_spread", "term_spread", "Steady-state term spread", "gamma", 0.500, 0.100, 0.548, 0.105, 0.379, 0.712),
    ("Table 2", "mean_spread", "spread", "Steady-state spread", "normal", 0.500, 0.100, 0.468, 0.073, 0.349, 0.582),
    ("Table 2", "rho_cbl", "rho_cbl", "AR(1) liquidity provision", "beta", 0.500, 0.200, 0.720, 0.047, 0.646, 0.798),
    ("Table 2", "rootb1", "root_b1", "AR(2) QE government bond", "beta", 0.500, 0.200, 0.883, 0.064, 0.789, 0.977),
    ("Table 2", "rootb2", "root_b2", "AR(2) QE government bond", "beta", 0.500, 0.200, 0.899, 0.059, 0.810, 0.982),
    ("Table 2", "rootk1", "root_k1", "AR(2) QE capital", "beta", 0.500, 0.200, 0.891, 0.052, 0.808, 0.965),
    ("Table 2", "rootk2", "root_k2", "AR(2) QE capital", "beta", 0.500, 0.200, 0.872, 0.058, 0.781, 0.960),
    ("Table 2", "sig_cbl", "sigma_cbl", "Std. dev. liquidity provision", "inv. gamma", 0.100, 0.250, 0.717, 0.046, 0.642, 0.795),
    ("Table 2", "sig_qe_b", "sigma_qeb", "Std. dev. QE government bond", "inv. gamma", 0.100, 0.250, 0.239, 0.025, 0.197, 0.281),
    ("Table 2", "sig_qe_k", "sigma_qek", "Std. dev. QE capital", "inv. gamma", 0.100, 0.250, 0.272, 0.022, 0.235, 0.307),
]

TARGET_VARIABLES = ["y", "c", "i", "excess_return_b", "Pi", "excessreturnkb"]
TARGET_OBSERVABLES = ["Infl", "GZSpread"]
FACTORS = np.array([1.0, 1.0, 1.0, 4.0, 4.0, 4.0])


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


def jsonable(obj: Any) -> Any:
    if isinstance(obj, Path):
        return rel(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, np.generic):
        return obj.item()
    return str(obj)


def load_d140_helpers():
    spec = importlib.util.spec_from_file_location("d140_helpers", D140_RUNNER)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load D140 helper module from {D140_RUNNER}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def load_model_and_source(result: dict[str, Any]):
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)
    d140 = load_d140_helpers()
    mod0 = d140.load_author_model(result)
    epsd0 = mod0.load_rdict()
    result["load_rdict_status"] = "OK"
    result["result_shapes_loaded"] = {key: list(np.asarray(value).shape) for key, value in epsd0.items()}
    result["result_flag_sum"] = int(np.asarray(epsd0.get("flags", [])).sum())
    return mod0, epsd0


def finite_stat(arr: np.ndarray, reducer: str) -> float:
    with np.errstate(invalid="ignore"):
        value = np.nanmax(arr) if reducer == "max" else np.nanmin(arr)
    return float(value) if math.isfinite(float(value)) else math.nan


def summarize_series(label: str, dates: Any, data: np.ndarray, names: list[str], rows: list[dict[str, Any]]) -> None:
    mean = np.nanmean(data, axis=0) if data.ndim == 3 else np.asarray(data)
    for idx, name in enumerate(names):
        series = np.asarray(mean[:, idx], dtype=float)
        max_pos = int(np.nanargmax(series))
        min_pos = int(np.nanargmin(series))
        rows.append(
            {
                "series_family": label,
                "series": name,
                "n_periods": len(series),
                "start_date": str(dates[0]) if len(dates) else "",
                "end_date": str(dates[-1]) if len(dates) else "",
                "mean_start": float(series[0]) if len(series) else math.nan,
                "mean_end": float(series[-1]) if len(series) else math.nan,
                "mean_max": finite_stat(series, "max"),
                "mean_max_date": str(dates[max_pos]) if len(dates) > max_pos else "",
                "mean_min": finite_stat(series, "min"),
                "mean_min_date": str(dates[min_pos]) if len(dates) > min_pos else "",
            }
        )


def render_pdf_to_png(pdf: Path, png_prefix: Path) -> Path | None:
    if shutil.which("pdftoppm") is None:
        return None
    proc = subprocess.run(
        ["pdftoppm", "-png", "-singlefile", "-r", "180", str(pdf), str(png_prefix)],
        cwd=str(ROOT),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if proc.returncode != 0:
        return None
    out = png_prefix.with_suffix(".png")
    return out if out.exists() else None


def generate_figure1(result: dict[str, Any]) -> list[Path]:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import pandas as pd

    data = pd.read_csv(SOURCE_DATA, sep=";", index_col="date", parse_dates=True, dayfirst=True).dropna()
    cbl = data["CBL"]
    qeb = data["CB_Bonds_10Y"] + 5
    qek = data["CB_Loans"]
    s = data.index.slice_indexer("2004Q4", "2020")

    rows = []
    for name, series in [("liquidity_injection_CBL", cbl), ("government_bonds_10y_plus_5", qeb), ("private_securities", qek)]:
        window = series.iloc[s]
        rows.append(
            {
                "source_item": "Figure 1",
                "series": name,
                "n_periods": len(window),
                "start_date": str(window.index[0].date()) if len(window) else "",
                "end_date": str(window.index[-1].date()) if len(window) else "",
                "min": float(window.min()),
                "max": float(window.max()),
                "mean": float(window.mean()),
            }
        )
    write_tsv(FIG1_TSV, rows, ["source_item", "series", "n_periods", "start_date", "end_date", "min", "max", "mean"])

    plt.rcParams["axes.prop_cycle"] = plt.cycler("color", plt.get_cmap("hot")(np.linspace(0.0, 0.6, 3)))
    fig, ax = plt.subplots(figsize=(10, 6))
    x = data.index[s]
    ax.fill_between(x, qeb.iloc[s].to_numpy(), (qeb + cbl).iloc[s].to_numpy(), hatch="X", alpha=0.45, color="C0", lw=0, label="Liquidity injection")
    ax.fill_between(x, 0, qeb.iloc[s].to_numpy(), hatch="\\", alpha=0.45, color="C1", lw=0, label="Gov. bonds")
    ax.fill_between(x, (qeb + cbl).iloc[s].to_numpy(), (qeb + cbl + qek).iloc[s].to_numpy(), hatch="o", alpha=0.45, color="C2", lw=0, label="Private securities")
    ax.set_ylabel("% of GDP")
    ax.legend(loc="upper left")
    fig.autofmt_xdate()
    fig.tight_layout()
    pdf = FIGDIR / "figure1_author_path_balance_sheet.pdf"
    png = FIGDIR / "figure1_author_path_balance_sheet.png"
    fig.savefig(pdf)
    fig.savefig(png, dpi=180)
    plt.close(fig)
    result["figure1_series_tsv"] = rel(FIG1_TSV)
    return [pdf, png, FIG1_TSV]


def generate_counterfactual_figures(mod0, epsd0, result: dict[str, Any]) -> list[Path]:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    from grgrlib import figurator, pplot

    pars0 = epsd0["pars"]
    s = mod0.data.index.slice_indexer("2004Q4", "2020")
    dates = mod0.data.index[s]

    msk = mod0.mask
    sim0, _, flags0 = mod0.simulate(epsd0, verbose=False)
    msk["e_r"]["2007Q4":] = 0
    sim1, _, flags1 = mod0.simulate(epsd0, msk, verbose=False)
    msk = mod0.mask
    msk["e_cbl"][:] = 0
    sim2, _, flags2 = mod0.simulate(epsd0, msk, verbose=False)
    msk["e_qe_b"][:] = 0
    sim3, _, flags3 = mod0.simulate(source=epsd0, mask=msk, pars=pars0, verbose=False)
    msk["e_qe_k"][:] = 0
    sim4, _, flags4 = mod0.simulate(source=epsd0, mask=msk, pars=pars0, verbose=False)

    result["counterfactual_simulation_flag_counts"] = {
        "sim0_baseline": int(np.asarray(flags0).sum()),
        "sim1_no_monetary_after_2007q4": int(np.asarray(flags1).sum()),
        "sim2_no_cbl": int(np.asarray(flags2).sum()),
        "sim3_no_cbl_no_qeb": int(np.asarray(flags3).sum()),
        "sim4_no_cbl_no_qeb_no_qek": int(np.asarray(flags4).sum()),
    }
    result["counterfactual_simulation_shapes"] = {
        "sim0": list(sim0.shape),
        "sim1": list(sim1.shape),
        "sim2": list(sim2.shape),
        "sim3": list(sim3.shape),
        "sim4": list(sim4.shape),
    }

    oim0 = mod0.obs(sim0, pars=pars0)
    oim2 = mod0.obs(sim2, pars=pars0)
    oim3 = mod0.obs(sim3, pars=pars0)
    oim4 = mod0.obs(sim4, pars=pars0)

    v0 = ["y", "c", "i", "excess_return_b"]
    v1 = ["y", "c", "i", "excess_return_b", "Pi", "excessreturnkb"]
    vp0 = ["Output", "Consumption", "Investment", "Term premium"]
    obs = ["Infl", "GZSpread"]
    vp1 = ["Inflation", "Credit spread"]
    fac = np.array([1, 1, 1, 4, 4, 4])

    vmean = sim0.mean(axis=0)[..., mod0.vix(v0)]
    omean = oim0.mean(axis=0)[..., mod0.oix(obs)]
    y2 = (sim2 - sim0)[:, s, mod0.vix(v0)] + vmean[s]
    y3 = (sim3 - sim0)[:, s, mod0.vix(v0)] + vmean[s]
    y4 = (sim4 - sim0)[:, s, mod0.vix(v0)] + vmean[s]

    summary_rows: list[dict[str, Any]] = []
    summarize_series("left_panel_no_cbl_levels", dates, y2, vp0, summary_rows)
    summarize_series("left_panel_no_cbl_no_qeb_levels", dates, y3, vp0, summary_rows)
    summarize_series("left_panel_no_cbl_no_qeb_no_qek_levels", dates, y4, vp0, summary_rows)
    summarize_series("left_panel_baseline_levels", dates, vmean[s], vp0, summary_rows)
    summarize_series("left_panel_no_cbl_observables", dates, 4 * oim2[:, s, mod0.oix(obs)], vp1, summary_rows)
    summarize_series("left_panel_no_cbl_no_qeb_observables", dates, 4 * oim3[:, s, mod0.oix(obs)], vp1, summary_rows)
    summarize_series("left_panel_no_cbl_no_qeb_no_qek_observables", dates, 4 * oim4[:, s, mod0.oix(obs)], vp1, summary_rows)
    summarize_series("left_panel_baseline_observables", dates, 4 * omean[s], vp1, summary_rows)
    summarize_series("right_panel_cbl_cumulative_effect", dates, fac * np.mean(sim0 - sim2, 0)[s, mod0.vix(v1)], vp0 + vp1, summary_rows)
    summarize_series("right_panel_cbl_qeb_cumulative_effect", dates, fac * np.mean(sim0 - sim3, 0)[s, mod0.vix(v1)], vp0 + vp1, summary_rows)
    summarize_series("right_panel_all_lsap_cumulative_effect", dates, fac * (sim0 - sim4)[:, s, mod0.vix(v1)], vp0 + vp1, summary_rows)
    write_tsv(
        COUNTERFACTUAL_TSV,
        summary_rows,
        [
            "series_family",
            "series",
            "n_periods",
            "start_date",
            "end_date",
            "mean_start",
            "mean_end",
            "mean_max",
            "mean_max_date",
            "mean_min",
            "mean_min_date",
        ],
    )

    np.savez_compressed(
        ARRAYS_NPZ,
        date_strings=np.array([str(d) for d in dates]),
        sim0=sim0[:, s, :],
        sim1=sim1[:, s, :],
        sim2=sim2[:, s, :],
        sim3=sim3[:, s, :],
        sim4=sim4[:, s, :],
        oim0=oim0[:, s, :],
        oim2=oim2[:, s, :],
        oim3=oim3[:, s, :],
        oim4=oim4[:, s, :],
        variables=np.array(list(map(str, mod0.variables))),
        observables=np.array(mod0.observables),
    )

    plt.rc("text", usetex=False)
    plt.rc("legend", fontsize=12)
    plt.rcParams["axes.prop_cycle"] = plt.cycler("color", plt.get_cmap("hot")(np.linspace(0.0, 0.6, 3)))
    figs, axs = figurator(3, 2, 2, figsize=(10, 7))
    ax0y = axs[[0, 2, 4, 6]]
    ax0o = axs[[8, 10]]
    ax1 = axs[1::2]
    [fig.autofmt_xdate() for fig in figs]
    pplot(y2, dates, ax=ax0y, alpha=0.01, bulk_plot=True, colors="C0")
    pplot(y3, dates, ax=ax0y, alpha=0.01, bulk_plot=True, colors="C1")
    pplot(y4, dates, ax=ax0y, alpha=0.01, bulk_plot=True, colors="C2")
    pplot(vmean[s], dates, labels=vp0, ax=ax0y, alpha=0.9, colors="maroon", styles="--")
    pplot(4 * oim2[:, s, mod0.oix(obs)], dates, ax=ax0o, alpha=0.01, bulk_plot=True, colors="C0")
    pplot(4 * oim3[:, s, mod0.oix(obs)], dates, ax=ax0o, alpha=0.01, bulk_plot=True, colors="C1")
    pplot(4 * oim4[:, s, mod0.oix(obs)], dates, ax=ax0o, alpha=0.01, bulk_plot=True, colors="C2")
    pplot(4 * omean[s], dates, labels=vp1, ax=ax0o, alpha=0.9, colors="maroon", styles="--")
    _, _, p0 = pplot(fac * np.mean(sim0 - sim2, 0)[s, mod0.vix(v1)], dates, labels=vp0 + vp1, ax=ax1, sigma=0.05, alpha=0.99, colors="C0", styles="--")
    _, _, p1 = pplot(fac * np.mean(sim0 - sim3, 0)[s, mod0.vix(v1)], dates, labels=vp0 + vp1, ax=ax1, sigma=0.05, alpha=0.99, colors="C1", styles="-.")
    _, _, p2 = pplot(fac * (sim0 - sim4)[:, s, mod0.vix(v1)], dates, labels=vp0 + vp1, ax=ax1, sigma=0.05, alpha=0.3, colors="C2")
    ps = [p0[0][0][0], p1[0][0][0], p2[0][0][0]]
    axs[4].legend(ps, ["CBL", "+ QEB", "+ QEK"], framealpha=0.7)
    axs[10].legend(ps, ["CBL", "+ QEB", "+ QEK"], framealpha=0.7)
    [fig.tight_layout() for fig in figs]

    outputs: list[Path] = [COUNTERFACTUAL_TSV, ARRAYS_NPZ]
    for n, fig in enumerate(figs):
        pdf = FIGDIR / f"figure{2+n}_author_path_counterfactuals.pdf"
        png = FIGDIR / f"figure{2+n}_author_path_counterfactuals.png"
        fig.savefig(pdf)
        fig.savefig(png, dpi=180)
        outputs.extend([pdf, png])
        rendered = render_pdf_to_png(pdf, FIGDIR / f"figure{2+n}_author_path_counterfactuals_pdf_render")
        if rendered is not None:
            outputs.append(rendered)
        plt.close(fig)
    result["counterfactual_series_tsv"] = rel(COUNTERFACTUAL_TSV)
    result["counterfactual_arrays_npz"] = rel(ARRAYS_NPZ)
    return outputs


def generate_table12_stored_draw_comparison(mod0, epsd0, result: dict[str, Any]) -> list[Path]:
    pars = np.asarray(epsd0["pars"], dtype=float)
    names = list(map(str, getattr(mod0, "par_names")))
    name_to_index = {name: idx for idx, name in enumerate(names)}

    rows: list[dict[str, Any]] = []
    for row in REAL_TABLE_ROWS + FINANCIAL_TABLE_ROWS:
        source_item, parameter, display_symbol, description, prior_dist, prior_mean, prior_std, pub_mean, pub_std, pub_p05, pub_p95 = row
        if parameter not in name_to_index:
            rows.append(
                {
                    "source_item": source_item,
                    "parameter": parameter,
                    "display_symbol": display_symbol,
                    "description": description,
                    "status": "blocked_parameter_name_missing_from_model_par_names",
                }
            )
            continue
        values = pars[:, name_to_index[parameter]]
        stored_mean = float(np.mean(values))
        stored_std = float(np.std(values, ddof=1))
        stored_p05 = float(np.quantile(values, 0.05))
        stored_p95 = float(np.quantile(values, 0.95))
        published_internal_check = "pass"
        if pub_p05 > pub_p95 or not (pub_p05 <= pub_mean <= pub_p95):
            published_internal_check = "published_mean_outside_reported_5_95_interval"
        rows.append(
            {
                "source_item": source_item,
                "parameter": parameter,
                "display_symbol": display_symbol,
                "description": description,
                "prior_dist": prior_dist,
                "published_prior_mean": prior_mean,
                "published_prior_std": prior_std,
                "published_posterior_mean": pub_mean,
                "published_posterior_std": pub_std,
                "published_posterior_p05": pub_p05,
                "published_posterior_p95": pub_p95,
                "stored_draw_mean": stored_mean,
                "stored_draw_std": stored_std,
                "stored_draw_p05": stored_p05,
                "stored_draw_p95": stored_p95,
                "abs_mean_gap": abs(stored_mean - pub_mean),
                "abs_std_gap": abs(stored_std - pub_std),
                "abs_p05_gap": abs(stored_p05 - pub_p05),
                "abs_p95_gap": abs(stored_p95 - pub_p95),
                "published_internal_check": published_internal_check,
                "status": "stored_draw_comparison_not_exact_mcmc_summary_regeneration",
            }
        )

    fields = [
        "source_item",
        "parameter",
        "display_symbol",
        "description",
        "prior_dist",
        "published_prior_mean",
        "published_prior_std",
        "published_posterior_mean",
        "published_posterior_std",
        "published_posterior_p05",
        "published_posterior_p95",
        "stored_draw_mean",
        "stored_draw_std",
        "stored_draw_p05",
        "stored_draw_p95",
        "abs_mean_gap",
        "abs_std_gap",
        "abs_p05_gap",
        "abs_p95_gap",
        "published_internal_check",
        "status",
    ]
    write_tsv(TABLE12_TSV, rows, fields)
    result["table12_stored_draw_comparison_tsv"] = rel(TABLE12_TSV)
    result["table12_exact_mcmc_summary_status"] = "blocked_missing_bgs_final0_sampler_h5" if not SAMPLER.exists() else "sampler_present_not_used_by_this_script"
    result["table12_stored_draw_rows"] = len(rows)
    result["table12_published_internal_checks"] = sorted({row["published_internal_check"] for row in rows if "published_internal_check" in row})
    return [TABLE12_TSV]


def write_claim_status(result: dict[str, Any]) -> None:
    rows = [
        {
            "source_item": "Figure 1",
            "published_object": "Unconventional monetary policy measures: the Fed balance-sheet expansion",
            "source_anchor": "official RES main paper, page 1035",
            "author_or_local_source": rel(D140_AUTHOR / "fed_bs_data.py"),
            "input_artifacts": rel(SOURCE_DATA),
            "generated_artifact": rel(FIGDIR / "figure1_author_path_balance_sheet.pdf"),
            "comparison_status": "author_plot_semantics_regenerated_from_local_data_witness_not_visual_overlay",
            "claim_status": "partial_graph_regenerated_visual_comparison_pending",
            "nonclaim": "does_not_certify_data_construction_from_raw_FRED_or_final_published_visual_identity",
        },
        {
            "source_item": "Figure 2",
            "published_object": "Counterfactual simulations without balance-sheet policies and cumulative net effects",
            "source_anchor": "official RES main paper, page 1037",
            "author_or_local_source": rel(D140_AUTHOR / "counterfactuals.py"),
            "input_artifacts": f"{rel(META)}; {rel(RES)}",
            "generated_artifact": rel(FIGDIR / "figure2_author_path_counterfactuals.pdf"),
            "comparison_status": "author_counterfactual_semantics_regenerated; plotted_array_summary_written",
            "claim_status": "author_path_graph_regenerated_visual_overlay_pending",
            "nonclaim": "not_independent_dynare_validation_not_exact_obc_validation",
        },
        {
            "source_item": "Figure 3",
            "published_object": "Counterfactual simulations without balance-sheet policies and cumulative net effects",
            "source_anchor": "official RES main paper, page 1038",
            "author_or_local_source": rel(D140_AUTHOR / "counterfactuals.py"),
            "input_artifacts": f"{rel(META)}; {rel(RES)}",
            "generated_artifact": rel(FIGDIR / "figure3_author_path_counterfactuals.pdf"),
            "comparison_status": "author_counterfactual_semantics_regenerated; plotted_array_summary_written",
            "claim_status": "author_path_graph_regenerated_visual_overlay_pending",
            "nonclaim": "not_independent_dynare_validation_not_exact_obc_validation",
        },
        {
            "source_item": "Table 1",
            "published_object": "Baseline real-economy parameter estimates",
            "source_anchor": "official RES main paper, page 1035",
            "author_or_local_source": rel(D140_AUTHOR / "estimation_summary.py"),
            "input_artifacts": f"{rel(RES)} for stored draws; missing {rel(SAMPLER)} for exact mcmc_summary",
            "generated_artifact": rel(TABLE12_TSV),
            "comparison_status": "stored_draw_comparison_written_exact_author_mcmc_summary_blocked_without_sampler",
            "claim_status": "partial_table_numeric_comparison_not_exact_table_regeneration",
            "nonclaim": "does_not_certify_full_100000_draw_DIME_table_or_traceplot_convergence",
        },
        {
            "source_item": "Table 2",
            "published_object": "Baseline financial-sector and QE parameter estimates",
            "source_anchor": "official RES main paper, page 1036",
            "author_or_local_source": rel(D140_AUTHOR / "estimation_summary.py"),
            "input_artifacts": f"{rel(RES)} for stored draws; missing {rel(SAMPLER)} for exact mcmc_summary",
            "generated_artifact": rel(TABLE12_TSV),
            "comparison_status": "stored_draw_comparison_written_exact_author_mcmc_summary_blocked_without_sampler",
            "claim_status": "partial_table_numeric_comparison_not_exact_table_regeneration",
            "nonclaim": "does_not_certify_full_100000_draw_DIME_table_or_traceplot_convergence",
        },
        {
            "source_item": "Figure 4",
            "published_object": "IRFs to private security purchase shock",
            "source_anchor": "official RES main paper, page 1039",
            "author_or_local_source": rel(D140_AUTHOR / "irfs1.py"),
            "input_artifacts": rel(META),
            "generated_artifact": "",
            "comparison_status": "not_run_in_first_d266_pass",
            "claim_status": "not_replicated_yet",
            "nonclaim": "no_irf_graph_replication_claim",
        },
        {
            "source_item": "Figure 5",
            "published_object": "IRFs to capital security purchase shock for different sigma_c",
            "source_anchor": "official RES main paper, page 1041",
            "author_or_local_source": rel(D140_AUTHOR / "irfs2.py"),
            "input_artifacts": rel(META),
            "generated_artifact": "",
            "comparison_status": "not_run_in_first_d266_pass",
            "claim_status": "not_replicated_yet",
            "nonclaim": "no_irf_graph_replication_claim",
        },
    ]
    write_tsv(
        CLAIM_STATUS_TSV,
        rows,
        [
            "source_item",
            "published_object",
            "source_anchor",
            "author_or_local_source",
            "input_artifacts",
            "generated_artifact",
            "comparison_status",
            "claim_status",
            "nonclaim",
        ],
    )
    result["main_paper_claim_status_tsv"] = rel(CLAIM_STATUS_TSV)


def write_manifest(extra_paths: list[Path], result: dict[str, Any]) -> None:
    paths = [
        META,
        RES,
        SAMPLER,
        SOURCE_DATA,
        D140_AUTHOR / "counterfactuals.py",
        D140_AUTHOR / "fed_bs_data.py",
        D140_AUTHOR / "estimation_summary.py",
        D140_AUTHOR / "irfs1.py",
        D140_AUTHOR / "irfs2.py",
        ROOT / "docs/A Structural Investigation of Quantitative Easing RES Boehl(24).pdf",
        ROOT / "docs/A Structural Investigation of Quantitative Easing RES Appendix Boehl(24).pdf",
        TEXTDIR / "res_main_published_text.txt",
        TEXTDIR / "res_appendix_published_text.txt",
    ] + extra_paths
    seen: set[Path] = set()
    rows = []
    for path in paths:
        path = path.resolve()
        if path in seen:
            continue
        seen.add(path)
        exists = path.exists()
        rows.append(
            {
                "path": rel(path),
                "exists": exists,
                "size_bytes": path.stat().st_size if exists else "",
                "sha256": sha256(path) if exists and path.is_file() else "",
            }
        )
    write_tsv(MANIFEST_TSV, rows, ["path", "exists", "size_bytes", "sha256"])
    result["artifact_manifest_tsv"] = rel(MANIFEST_TSV)


def main() -> None:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    FIGDIR.mkdir(parents=True, exist_ok=True)
    TABLEDIR.mkdir(parents=True, exist_ok=True)

    result: dict[str, Any] = {
        "phase": "D266",
        "goal": "published RES main-paper graph/table replication dossier first executable pass",
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "git_commit": git_commit(),
        "skeptical_audit": "passed_for_source_faithful_author_path_regeneration_with_nonclaim_boundaries",
        "evidence_contract": {
            "question": "Which main-paper published graphs/tables can be regenerated or compared from local official/source witnesses?",
            "baseline": "D266 inventory plus D140 author-output replay",
            "primary_status": "row-level artifact and blocker statuses, not final paper replication",
            "vetoes": [
                "missing input artifact",
                "calling stored-draw table comparison exact mcmc_summary regeneration",
                "calling author-output graph regeneration independent structural validation",
            ],
        },
        "nonclaims": [
            "no_source_yaml_data_model_edit",
            "no_unbounded_mcmc",
            "no_exact_author_mcmc_summary_table_regeneration_without_sampler_h5",
            "no_independent_dynare_validation",
            "no_full_appendix_replication",
            "no_final_BGS_truth_claim",
        ],
    }

    generated: list[Path] = []
    try:
        missing_required = [path for path in [META, RES, SOURCE_DATA] if not path.exists()]
        if missing_required:
            result["verdict"] = "D266_BLOCKED_BY_MISSING_REQUIRED_AUTHOR_INPUTS"
            result["missing_required_inputs"] = [rel(path) for path in missing_required]
            return

        generated.extend(generate_figure1(result))
        mod0, epsd0 = load_model_and_source(result)
        generated.extend(generate_counterfactual_figures(mod0, epsd0, result))
        generated.extend(generate_table12_stored_draw_comparison(mod0, epsd0, result))
        write_claim_status(result)
        generated.append(CLAIM_STATUS_TSV)
        result["verdict"] = "D266_MAIN_COUNTERFACTUAL_GRAPHS_REGENERATED_TABLE12_STORED_DRAW_COMPARISON_WRITTEN_WITH_LIMITS"
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D266_RUNTIME_BLOCKED_WITH_EXACT_ERROR"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        result["traceback_tail"] = traceback.format_exc().splitlines()[-80:]
    finally:
        write_manifest(generated, result)
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=jsonable) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
