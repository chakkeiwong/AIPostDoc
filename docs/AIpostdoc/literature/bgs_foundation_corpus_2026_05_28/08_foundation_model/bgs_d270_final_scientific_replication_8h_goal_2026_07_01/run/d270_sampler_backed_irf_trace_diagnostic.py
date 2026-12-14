#!/usr/bin/env python3
"""Sampler-backed Figure 4/5 and trace diagnostics for D270.

This does not rerun MCMC. It reads the captured author sampler backend and uses
the same last-tune window that pydsge.mcmc_summary() uses.
"""

from __future__ import annotations

import csv
import hashlib
import json
import os
import platform
import shutil
import subprocess
import sys
import time
import traceback
import types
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

META = OUT / "bgs_final0_meta.npz"
RES = OUT / "bgs_final0_res.npz"
SAMPLER = OUT / "bgs_final0_sampler.h5"

RESULT_JSON = RUN / "d270_sampler_backed_irf_trace_diagnostic_result.json"
TRACE_TSV = RUN / "d270_sampler_trace_diagnostics.tsv"
FIG45_TSV = RUN / "d270_sampler_backed_figure45_status.tsv"
MANIFEST_TSV = RUN / "d270_sampler_backed_irf_trace_manifest.tsv"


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


def install_grgrlib_core_compat() -> None:
    import grgrlib
    from grgrlib.generic import map2arr, timeprint

    core = types.ModuleType("grgrlib.core")
    core.map2arr = map2arr
    core.timeprint = timeprint
    sys.modules.setdefault("grgrlib.core", core)
    setattr(grgrlib, "core", core)


def render_pdf_to_png(pdf: Path, prefix: Path) -> Path | None:
    if shutil.which("pdftoppm") is None:
        return None
    proc = subprocess.run(
        ["pdftoppm", "-png", "-singlefile", "-r", "180", str(pdf), str(prefix)],
        check=False,
        cwd=str(ROOT),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if proc.returncode != 0:
        return None
    png = prefix.with_suffix(".png")
    return png if png.exists() else None


def load_model() -> Any:
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)
    install_grgrlib_core_compat()
    from pydsge import DSGE

    mod0 = DSGE.load(META, force_parse=False)
    mod0.path = str(OUT)
    mod0.name = "bgs_final0"
    mod0.load_estim(l_max=None, k_max=None)
    return mod0


def sampler_arrays() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    with h5py.File(SAMPLER, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"])
        log_prob = np.asarray(handle["mcmc/log_prob"])
        accepted = np.asarray(handle["mcmc/accepted"])
    return chain, log_prob, accepted


def bounded_posterior_draws(chain: np.ndarray, tune: int, n: int, seed: int) -> np.ndarray:
    posterior = chain[-tune:].reshape(-1, chain.shape[-1])
    if n >= posterior.shape[0]:
        return posterior
    rng = np.random.default_rng(seed)
    idx = rng.choice(posterior.shape[0], size=n, replace=False)
    return posterior[np.sort(idx)]


def trace_diagnostics(mod0: Any, chain: np.ndarray, log_prob: np.ndarray, accepted: np.ndarray, tune: int) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    post = chain[-tune:]
    flat = post.reshape(-1, post.shape[-1])
    names = [str(x) for x in mod0.fdict["prior_names"]]
    split = max(1, tune // 2)
    first = chain[-tune:-tune + split].reshape(-1, chain.shape[-1])
    second = chain[-split:].reshape(-1, chain.shape[-1])
    for idx, name in enumerate(names):
        p05, p50, p95 = np.quantile(flat[:, idx], [0.05, 0.5, 0.95])
        rows.append(
            {
                "parameter": name,
                "overall_mean": float(np.mean(flat[:, idx])),
                "overall_sd": float(np.std(flat[:, idx])),
                "p05": float(p05),
                "median": float(p50),
                "p95": float(p95),
                "first_half_mean": float(np.mean(first[:, idx])),
                "second_half_mean": float(np.mean(second[:, idx])),
                "split_mean_diff_in_sd": float(abs(np.mean(first[:, idx]) - np.mean(second[:, idx])) / (np.std(flat[:, idx]) + 1e-12)),
            }
        )
    rows.append(
        {
            "parameter": "__sampler__",
            "overall_mean": "",
            "overall_sd": "",
            "p05": "",
            "median": "",
            "p95": "",
            "first_half_mean": "",
            "second_half_mean": "",
            "split_mean_diff_in_sd": "",
            "chain_shape": "x".join(str(v) for v in chain.shape),
            "log_prob_shape": "x".join(str(v) for v in log_prob.shape),
            "accepted_shape": "x".join(str(v) for v in accepted.shape),
            "mean_acceptance_fraction": float(np.mean(accepted[-tune:] / chain.shape[0])),
            "max_log_prob_last_tune": float(np.max(log_prob[-tune:])),
        }
    )
    return rows


def generate_figure4(mod0: Any, chain: np.ndarray, tune: int) -> tuple[dict[str, Any], list[Path]]:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from grgrlib import figurator, pplot

    row: dict[str, Any] = {
        "source_item": "Figure 4",
        "author_script": "author_code_witnesses/irfs1.py",
        "sampler_draw_source": rel(SAMPLER),
    }
    outputs: list[Path] = []
    try:
        mod0.prior["rootk1"][-2:] = [0.9, 0.05]
        mod0.prior["rootb1"][-2:] = [0.9, 0.05]
        mod0.prior["rootk2"][-2:] = [0.9, 0.05]
        mod0.prior["rootb2"][-2:] = [0.9, 0.05]
        mod0.prior["rho_cbl"][-2:] = [0.75, 0.05]
        pars_prior = mod0.get_par("prior", nsamples=200, verbose=True)
        pars_post = bounded_posterior_draws(chain, tune=tune, n=400, seed=27004)

        def pfunc(par: np.ndarray) -> np.ndarray:
            r1 = mod0.get_par("rootk1", par)
            r2 = mod0.get_par("rootk2", par)
            smax = (np.log(np.log(r2) / np.log(r1))) / np.log(r1 / r2)
            xmax = (r1**smax - r2**smax) / (r1 - r2)
            sig = mod0.data["CB_Loans"].max() / xmax
            return mod0.irfs(("e_qe_k", sig, 0), par, T=40, linear=True)[0].to_numpy()

        ir_prior = np.asarray([pfunc(p) for p in pars_prior])
        ir_post = np.asarray([pfunc(p) for p in pars_post])
        variables = ["y", "c", "w", "i", "Pi", "excessreturnkb", "lev", "n", "kb"]
        labels = ["Output", "Consumption", "wages", "Investment", "Inflation", "Credit spread", "Bank leverage", "Net worth of banks", "Capital held by banks"]
        factors = np.array((1, 1, 1, 1, 4, 4, 1, 1, 1))
        vi = mod0.vix(variables)

        plt.rc("text", usetex=False)
        plt.rc("legend", fontsize=12)
        plt.rcParams["axes.prop_cycle"] = plt.cycler("color", plt.get_cmap("hot")(np.linspace(0.0, 0.5, 2)))
        figs, axs = figurator(3, 3, 1, figsize=(10, 8))
        pplot(factors * ir_prior[..., vi], labels=labels, sigma=0.05, alpha=0.2, ax=axs, colors="C0", legend="prior")
        pplot(factors * ir_post[..., vi], labels=labels, sigma=0.05, ax=axs, styles="--", colors="C1", legend="posterior")
        axs[6].legend()
        figs[0].tight_layout()
        pdf = FIGDIR / "figure4_sampler_backed_irfs_prior_qek.pdf"
        png = FIGDIR / "figure4_sampler_backed_irfs_prior_qek.png"
        npz = RUN / "figure4_sampler_backed_irf_arrays.npz"
        figs[0].savefig(pdf)
        figs[0].savefig(png, dpi=180)
        rendered = render_pdf_to_png(pdf, FIGDIR / "figure4_sampler_backed_irfs_prior_qek_pdf_render")
        plt.close(figs[0])
        np.savez_compressed(npz, ir_prior=ir_prior, ir_posterior=ir_post, variables=np.array(variables))
        outputs = [pdf, png, npz] + ([rendered] if rendered is not None else [])
        row.update(
            {
                "runtime_status": "generated",
                "n_prior": len(pars_prior),
                "n_posterior": len(pars_post),
                "generated_pdf": rel(pdf),
                "generated_png": rel(png),
                "claim_status": "sampler_backed_bounded_author_style_irf_diagnostic",
                "nonclaim": "bounded_draw_count_not_exact_full_2000_draw_published_visual_identity_not_independent_dynare_validation",
            }
        )
    except Exception as exc:  # noqa: BLE001
        row.update({"runtime_status": "blocked", "error_type": type(exc).__name__, "error_tail": " | ".join(traceback.format_exc().splitlines()[-10:])})
    return row, outputs


def generate_figure5(mod0: Any, chain: np.ndarray, tune: int) -> tuple[dict[str, Any], list[Path]]:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from grgrlib import figurator, pplot

    row: dict[str, Any] = {
        "source_item": "Figure 5",
        "author_script": "author_code_witnesses/irfs2.py",
        "sampler_draw_source": rel(SAMPLER),
    }
    outputs: list[Path] = []
    try:
        pars_post = bounded_posterior_draws(chain, tune=tune, n=400, seed=27005)

        def get_irfs(pars: np.ndarray) -> Any:
            r1 = mod0.get_par("rootk1", pars) + 1e-5
            r2 = mod0.get_par("rootk2", pars)
            smax = (np.log(np.log(r2) / np.log(r1))) / np.log(r1 / r2)
            xmax = (r1**smax - r2**smax) / (r1 - r2)
            sig = mod0.data["CB_Loans"].max() / xmax
            return mod0.irfs(("e_qe_k", sig), pars)[0]

        ir_post = np.asarray([get_irfs(p).to_numpy() for p in pars_post])
        pars1 = np.mean(chain[-tune:].reshape(-1, chain.shape[-1]), axis=0)
        pars1 = mod0.set_par("sig_c", 1.5, pars1)
        ir_alt = get_irfs(pars1)
        variables = ["Pi", "c", "l"]
        labels = ["Inflation", "Consumption", "Labor hours"]
        factors = np.array((4, 1, 1))

        plt.rc("text", usetex=False)
        plt.rc("legend", fontsize=12)
        plt.rcParams["axes.prop_cycle"] = plt.cycler("color", plt.get_cmap("hot")(np.linspace(0.0, 0.5, 2)))
        figs, axs = figurator(1, 3, 1, figsize=(12, 4))
        pplot(factors * ir_post[..., mod0.vix(variables)], ax=axs, colors="C0", legend="posterior", alpha=0.2)
        pplot(factors * ir_alt[variables], labels=labels, ax=axs, colors="C1", legend="prior $\\sigma_c$", styles="--")
        axs[-1].legend(framealpha=0.8)
        figs[0].tight_layout()
        pdf = FIGDIR / "figure5_sampler_backed_sigma_c_irf.pdf"
        png = FIGDIR / "figure5_sampler_backed_sigma_c_irf.png"
        npz = RUN / "figure5_sampler_backed_irf_arrays.npz"
        figs[0].savefig(pdf)
        figs[0].savefig(png, dpi=180)
        rendered = render_pdf_to_png(pdf, FIGDIR / "figure5_sampler_backed_sigma_c_irf_pdf_render")
        plt.close(figs[0])
        np.savez_compressed(npz, ir_posterior=ir_post, ir_alt=np.asarray(ir_alt[variables]), variables=np.array(variables))
        outputs = [pdf, png, npz] + ([rendered] if rendered is not None else [])
        row.update(
            {
                "runtime_status": "generated",
                "n_prior": "",
                "n_posterior": len(pars_post),
                "generated_pdf": rel(pdf),
                "generated_png": rel(png),
                "claim_status": "sampler_backed_bounded_author_style_irf_diagnostic",
                "nonclaim": "bounded_draw_count_not_exact_full_1000_draw_published_visual_identity_not_independent_dynare_validation",
            }
        )
    except Exception as exc:  # noqa: BLE001
        row.update({"runtime_status": "blocked", "error_type": type(exc).__name__, "error_tail": " | ".join(traceback.format_exc().splitlines()[-10:])})
    return row, outputs


def write_manifest(paths: list[Path]) -> None:
    rows = []
    for path in [META, RES, SAMPLER, RESULT_JSON, TRACE_TSV, FIG45_TSV] + paths:
        if not path:
            continue
        rows.append(
            {
                "path": rel(path),
                "exists": path.exists(),
                "size_bytes": path.stat().st_size if path.exists() else "",
                "sha256": sha256(path) if path.exists() and path.is_file() else "",
            }
        )
    write_tsv(MANIFEST_TSV, rows, ["path", "exists", "size_bytes", "sha256"])


def main() -> None:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    FIGDIR.mkdir(parents=True, exist_ok=True)
    TABLEDIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "git_commit": git_commit(),
        "python": sys.version,
        "platform": platform.platform(),
        "sampler": rel(SAMPLER),
        "sampler_sha256": sha256(SAMPLER) if SAMPLER.exists() else "",
        "question": "Can captured author sampler produce bounded sampler-backed Figure 4/5 and trace diagnostics?",
    }
    outputs: list[Path] = []
    try:
        mod0 = load_model()
        tune = int(mod0.get_tune)
        chain, log_prob, accepted = sampler_arrays()
        result["chain_shape"] = list(chain.shape)
        result["log_prob_shape"] = list(log_prob.shape)
        result["accepted_shape"] = list(accepted.shape)
        result["tune"] = tune
        trace_rows = trace_diagnostics(mod0, chain, log_prob, accepted, tune)
        write_tsv(
            TRACE_TSV,
            trace_rows,
            [
                "parameter",
                "overall_mean",
                "overall_sd",
                "p05",
                "median",
                "p95",
                "first_half_mean",
                "second_half_mean",
                "split_mean_diff_in_sd",
                "chain_shape",
                "log_prob_shape",
                "accepted_shape",
                "mean_acceptance_fraction",
                "max_log_prob_last_tune",
            ],
        )
        row4, out4 = generate_figure4(mod0, chain, tune)
        row5, out5 = generate_figure5(mod0, chain, tune)
        fig_rows = [row4, row5]
        outputs.extend(out4)
        outputs.extend(out5)
        write_tsv(
            FIG45_TSV,
            fig_rows,
            [
                "source_item",
                "author_script",
                "sampler_draw_source",
                "runtime_status",
                "n_prior",
                "n_posterior",
                "generated_pdf",
                "generated_png",
                "claim_status",
                "nonclaim",
                "error_type",
                "error_tail",
            ],
        )
        result["trace_diagnostics_tsv"] = rel(TRACE_TSV)
        result["figure45_status_tsv"] = rel(FIG45_TSV)
        result["figure4_status"] = row4.get("runtime_status")
        result["figure5_status"] = row5.get("runtime_status")
        result["overall"] = "PASS_SAMPLER_BACKED_BOUNDED_FIG45_AND_TRACE_DIAGNOSTIC" if row4.get("runtime_status") == "generated" and row5.get("runtime_status") == "generated" else "PARTIAL_OR_BLOCKED_SAMPLER_BACKED_FIG45_DIAGNOSTIC"
    except Exception as exc:  # noqa: BLE001
        result["overall"] = "BLOCKED_TOP_LEVEL_EXCEPTION"
        result["exception_type"] = type(exc).__name__
        result["traceback_tail"] = traceback.format_exc().splitlines()[-20:]
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, default=str), encoding="utf-8")
        write_manifest(outputs)
        print(json.dumps(result, indent=2, default=str))


if __name__ == "__main__":
    main()
