#!/usr/bin/env python3
"""D288 full-draw sampler-backed Figure 4--5 evidence.

This script does not run MCMC. It reads the captured author sampler backend
from D270 and reproduces the author Figure 4--5 IRF formulas at the draw
counts stated in the published RES main paper.
"""

from __future__ import annotations

import argparse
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
FIGDIR = PKG / "generated_figures"

D140 = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28"
D270 = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d270_final_scientific_replication_8h_goal_2026_07_01"

META = D270 / "output/bgs_final0_meta.npz"
RES = D270 / "output/bgs_final0_res.npz"
SAMPLER = D270 / "output/bgs_final0_sampler.h5"
AUTHOR_IRFS1 = D140 / "author_code_witnesses/irfs1.py"
AUTHOR_IRFS2 = D140 / "author_code_witnesses/irfs2.py"
OFFICIAL_TEXT = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d264_official_res_pdf_source_integrity_and_runtime_report_patch_2026_06_30/run/official_res_main_boehl24_text.txt"
PLAN = ROOT / "docs/plans/bgs_d288_full_draw_figure45_sampler_evidence_plan_2026_07_01.md"

RESULT_JSON = RUN / "d288_full_draw_figure45_result.json"
STATUS_TSV = RUN / "d288_figure45_full_draw_status.tsv"
MANIFEST_TSV = RUN / "d288_artifact_manifest.tsv"


def rel(path: Path | None) -> str:
    if path is None:
        return ""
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
    if isinstance(obj, Path):
        return rel(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, np.generic):
        return obj.item()
    return str(obj)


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
    proc = subprocess.run(["pdftoppm", "-png", "-singlefile", "-r", "180", str(pdf), str(prefix)], check=False, cwd=str(ROOT), stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    png = prefix.with_suffix(".png")
    return png if proc.returncode == 0 and png.exists() else None


def load_model() -> Any:
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)
    install_grgrlib_core_compat()
    from pydsge import DSGE

    mod0 = DSGE.load(META, force_parse=False)
    mod0.path = str(D270 / "output")
    mod0.name = "bgs_final0"
    mod0.load_estim(l_max=None, k_max=None)
    return mod0


def sampler_arrays() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    with h5py.File(SAMPLER, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"])
        log_prob = np.asarray(handle["mcmc/log_prob"])
        accepted = np.asarray(handle["mcmc/accepted"])
    return chain, log_prob, accepted


def posterior_draws(chain: np.ndarray, tune: int, n: int, seed: int) -> np.ndarray:
    posterior = chain[-tune:].reshape(-1, chain.shape[-1])
    if n >= posterior.shape[0]:
        return posterior
    rng = np.random.default_rng(seed)
    idx = rng.choice(posterior.shape[0], size=n, replace=False)
    return posterior[np.sort(idx)]


def array_summary(arr: np.ndarray) -> dict[str, Any]:
    finite = np.isfinite(arr)
    out: dict[str, Any] = {
        "shape": "x".join(str(v) for v in arr.shape),
        "finite_fraction": float(finite.mean()) if arr.size else "",
        "min": "",
        "max": "",
    }
    vals = arr[finite]
    if vals.size:
        out["min"] = float(np.min(vals))
        out["max"] = float(np.max(vals))
    return out


def generate_figure4(mod0: Any, chain: np.ndarray, tune: int, n_prior: int, n_posterior: int, seed: int) -> tuple[dict[str, Any], list[Path]]:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from grgrlib import figurator, pplot

    started = time.time()
    row: dict[str, Any] = {
        "source_item": "Figure 4",
        "official_source_anchor": "RES main paper Figure 4 caption, page 1039; 2000 prior and 2000 posterior draws",
        "author_script": rel(AUTHOR_IRFS1),
        "target_prior_draws": n_prior,
        "target_posterior_draws": n_posterior,
    }
    outputs: list[Path] = []
    try:
        mod0.prior["rootk1"][-2:] = [0.9, 0.05]
        mod0.prior["rootb1"][-2:] = [0.9, 0.05]
        mod0.prior["rootk2"][-2:] = [0.9, 0.05]
        mod0.prior["rootb2"][-2:] = [0.9, 0.05]
        mod0.prior["rho_cbl"][-2:] = [0.75, 0.05]
        pars_prior = mod0.get_par("prior", nsamples=n_prior, verbose=True)
        pars_post = posterior_draws(chain, tune=tune, n=n_posterior, seed=seed)

        def pfunc(par: np.ndarray) -> np.ndarray:
            r1 = mod0.get_par("rootk1", par)
            r2 = mod0.get_par("rootk2", par)
            smax = (np.log(np.log(r2) / np.log(r1))) / np.log(r1 / r2)
            xmax = (r1**smax - r2**smax) / (r1 - r2)
            sig = mod0.data["CB_Loans"].max() / xmax
            return mod0.irfs(("e_qe_k", sig, 0), par, T=40, linear=True)[0].to_numpy()

        ir_prior = np.asarray([pfunc(p) for p in pars_prior])
        prior_npz = RUN / "figure4_full_draw_prior_irfs_checkpoint.npz"
        np.savez_compressed(prior_npz, ir_prior=ir_prior)
        outputs.append(prior_npz)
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
        pdf = FIGDIR / "figure4_full_draw_sampler_irfs_prior_qek.pdf"
        png = FIGDIR / "figure4_full_draw_sampler_irfs_prior_qek.png"
        npz = RUN / "figure4_full_draw_sampler_irf_arrays.npz"
        figs[0].savefig(pdf)
        figs[0].savefig(png, dpi=180)
        rendered = render_pdf_to_png(pdf, FIGDIR / "figure4_full_draw_sampler_irfs_prior_qek_pdf_render")
        plt.close(figs[0])
        np.savez_compressed(npz, ir_prior=ir_prior, ir_posterior=ir_post, variables=np.array(variables), posterior_draws=pars_post)
        outputs.extend([pdf, png, npz])
        if rendered is not None:
            outputs.append(rendered)
        prior_summary = array_summary(ir_prior)
        post_summary = array_summary(ir_post)
        row.update(
            {
                "runtime_status": "generated",
                "actual_prior_draws": len(pars_prior),
                "actual_posterior_draws": len(pars_post),
                "runtime_seconds": round(time.time() - started, 3),
                "generated_pdf": rel(pdf),
                "generated_png": rel(png),
                "generated_npz": rel(npz),
                "prior_array_shape": prior_summary["shape"],
                "posterior_array_shape": post_summary["shape"],
                "prior_finite_fraction": prior_summary["finite_fraction"],
                "posterior_finite_fraction": post_summary["finite_fraction"],
                "claim_status": "full_draw_count_author_style_sampler_irf_evidence",
                "nonclaim": "not_pixel_identity_not_coordinate_overlay_not_independent_dynare_validation_not_OBC_validation",
                "error_type": "",
                "error_tail": "",
            }
        )
    except Exception as exc:  # noqa: BLE001
        row.update(
            {
                "runtime_status": "blocked",
                "actual_prior_draws": "",
                "actual_posterior_draws": "",
                "runtime_seconds": round(time.time() - started, 3),
                "generated_pdf": "",
                "generated_png": "",
                "generated_npz": "",
                "prior_array_shape": "",
                "posterior_array_shape": "",
                "prior_finite_fraction": "",
                "posterior_finite_fraction": "",
                "claim_status": "runtime_blocker_no_full_draw_figure4_claim",
                "nonclaim": "no_Figure_4_full_draw_claim",
                "error_type": type(exc).__name__,
                "error_tail": " | ".join(traceback.format_exc().splitlines()[-12:]),
            }
        )
    return row, outputs


def generate_figure5(mod0: Any, chain: np.ndarray, tune: int, n_posterior: int, seed: int) -> tuple[dict[str, Any], list[Path]]:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from grgrlib import figurator, pplot

    started = time.time()
    row: dict[str, Any] = {
        "source_item": "Figure 5",
        "official_source_anchor": "RES main paper Figure 5 caption, page 1041; 2000 posterior draws",
        "author_script": rel(AUTHOR_IRFS2),
        "target_prior_draws": "",
        "target_posterior_draws": n_posterior,
    }
    outputs: list[Path] = []
    try:
        pars_post = posterior_draws(chain, tune=tune, n=n_posterior, seed=seed)

        def get_irfs(pars: np.ndarray) -> Any:
            r1 = mod0.get_par("rootk1", pars) + 1e-5
            r2 = mod0.get_par("rootk2", pars)
            smax = (np.log(np.log(r2) / np.log(r1))) / np.log(r1 / r2)
            xmax = (r1**smax - r2**smax) / (r1 - r2)
            sig = mod0.data["CB_Loans"].max() / xmax
            return mod0.irfs(("e_qe_k", sig), pars)[0]

        ir_post = np.asarray([get_irfs(p).to_numpy() for p in pars_post])
        pars_alt = np.mean(chain[-tune:].reshape(-1, chain.shape[-1]), axis=0)
        pars_alt = mod0.set_par("sig_c", 1.5, pars_alt)
        ir_alt = get_irfs(pars_alt)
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
        pdf = FIGDIR / "figure5_full_draw_sampler_sigma_c_irf.pdf"
        png = FIGDIR / "figure5_full_draw_sampler_sigma_c_irf.png"
        npz = RUN / "figure5_full_draw_sampler_irf_arrays.npz"
        figs[0].savefig(pdf)
        figs[0].savefig(png, dpi=180)
        rendered = render_pdf_to_png(pdf, FIGDIR / "figure5_full_draw_sampler_sigma_c_irf_pdf_render")
        plt.close(figs[0])
        np.savez_compressed(npz, ir_posterior=ir_post, ir_alt=np.asarray(ir_alt[variables]), variables=np.array(variables), posterior_draws=pars_post)
        outputs.extend([pdf, png, npz])
        if rendered is not None:
            outputs.append(rendered)
        post_summary = array_summary(ir_post)
        row.update(
            {
                "runtime_status": "generated",
                "actual_prior_draws": "",
                "actual_posterior_draws": len(pars_post),
                "runtime_seconds": round(time.time() - started, 3),
                "generated_pdf": rel(pdf),
                "generated_png": rel(png),
                "generated_npz": rel(npz),
                "prior_array_shape": "",
                "posterior_array_shape": post_summary["shape"],
                "prior_finite_fraction": "",
                "posterior_finite_fraction": post_summary["finite_fraction"],
                "claim_status": "full_draw_count_author_style_sampler_irf_evidence",
                "nonclaim": "not_pixel_identity_not_coordinate_overlay_not_independent_dynare_validation_not_OBC_validation",
                "error_type": "",
                "error_tail": "",
            }
        )
    except Exception as exc:  # noqa: BLE001
        row.update(
            {
                "runtime_status": "blocked",
                "actual_prior_draws": "",
                "actual_posterior_draws": "",
                "runtime_seconds": round(time.time() - started, 3),
                "generated_pdf": "",
                "generated_png": "",
                "generated_npz": "",
                "prior_array_shape": "",
                "posterior_array_shape": "",
                "prior_finite_fraction": "",
                "posterior_finite_fraction": "",
                "claim_status": "runtime_blocker_no_full_draw_figure5_claim",
                "nonclaim": "no_Figure_5_full_draw_claim",
                "error_type": type(exc).__name__,
                "error_tail": " | ".join(traceback.format_exc().splitlines()[-12:]),
            }
        )
    return row, outputs


def write_manifest(outputs: list[Path], result: dict[str, Any]) -> None:
    paths = [PLAN, META, RES, SAMPLER, AUTHOR_IRFS1, AUTHOR_IRFS2, OFFICIAL_TEXT, STATUS_TSV, RESULT_JSON, *outputs]
    rows = []
    seen: set[Path] = set()
    for path in paths:
        path = path.resolve()
        if path in seen:
            continue
        seen.add(path)
        rows.append(
            {
                "path": rel(path),
                "exists": path.exists(),
                "size_bytes": path.stat().st_size if path.exists() else "",
                "sha256": sha256(path) if path.exists() and path.is_file() else "",
            }
        )
    write_tsv(MANIFEST_TSV, rows, ["path", "exists", "size_bytes", "sha256"])
    result["manifest_tsv"] = rel(MANIFEST_TSV)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--n-fig4-prior", type=int, default=2000)
    parser.add_argument("--n-fig4-posterior", type=int, default=2000)
    parser.add_argument("--n-fig5-posterior", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=28801)
    parser.add_argument("--skip-figure4", action="store_true")
    parser.add_argument("--skip-figure5", action="store_true")
    args = parser.parse_args()

    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    FIGDIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D288",
        "objective": "full draw-count sampler-backed Figure 4--5 evidence",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "sampler": rel(SAMPLER),
        "sampler_sha256": sha256(SAMPLER) if SAMPLER.exists() else "",
        "runtime_args": vars(args),
        "nonclaims": [
            "no_new_MCMC",
            "no_pixel_identity",
            "no_coordinate_overlay",
            "no_independent_dynare_irf_validation",
            "no_exact_OBC_validation",
            "no_final_BGS_truth",
        ],
    }
    outputs: list[Path] = []
    rows: list[dict[str, Any]] = []
    try:
        required = [PLAN, META, SAMPLER, AUTHOR_IRFS1, AUTHOR_IRFS2, OFFICIAL_TEXT]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result["verdict"] = "D288_FULL_DRAW_FIGURE45_RUNTIME_BLOCKED"
            result["missing_inputs"] = missing
        else:
            mod0 = load_model()
            chain, log_prob, accepted = sampler_arrays()
            tune = int(mod0.get_tune)
            result.update(
                {
                    "chain_shape": list(chain.shape),
                    "log_prob_shape": list(log_prob.shape),
                    "accepted_shape": list(accepted.shape),
                    "tune": tune,
                    "posterior_pool_available_draws": int(tune * chain.shape[1]),
                    "mean_acceptance_fraction_last_tune": float(np.mean(accepted / chain.shape[0])),
                    "max_log_prob_last_tune": float(np.max(log_prob[-tune:])),
                }
            )
            if not args.skip_figure4:
                row4, out4 = generate_figure4(mod0, chain, tune, args.n_fig4_prior, args.n_fig4_posterior, args.seed)
                rows.append(row4)
                outputs.extend(out4)
                write_tsv(STATUS_TSV, rows, STATUS_FIELDS)
            if not args.skip_figure5:
                row5, out5 = generate_figure5(mod0, chain, tune, args.n_fig5_posterior, args.seed + 1)
                rows.append(row5)
                outputs.extend(out5)
                write_tsv(STATUS_TSV, rows, STATUS_FIELDS)
            generated = [row for row in rows if row.get("runtime_status") == "generated"]
            if len(generated) == len(rows) and rows:
                result["verdict"] = "D288_FULL_DRAW_FIGURE45_SAMPLER_EVIDENCE_PASS"
            elif generated:
                result["verdict"] = "D288_FULL_DRAW_FIGURE45_PARTIAL_WITH_PRECISE_BLOCKER"
            else:
                result["verdict"] = "D288_FULL_DRAW_FIGURE45_RUNTIME_BLOCKED"
        result["status_tsv"] = rel(STATUS_TSV)
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D288_FULL_DRAW_FIGURE45_RUNTIME_BLOCKED"
        result["exception_type"] = type(exc).__name__
        result["traceback_tail"] = traceback.format_exc().splitlines()[-20:]
    finally:
        result["run_seconds"] = round(time.time() - started, 3)
        if rows:
            write_tsv(STATUS_TSV, rows, STATUS_FIELDS)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_manifest(outputs, result)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0 if result.get("verdict") != "D288_FULL_DRAW_FIGURE45_RUNTIME_BLOCKED" else 1


STATUS_FIELDS = [
    "source_item",
    "official_source_anchor",
    "author_script",
    "target_prior_draws",
    "target_posterior_draws",
    "runtime_status",
    "actual_prior_draws",
    "actual_posterior_draws",
    "runtime_seconds",
    "generated_pdf",
    "generated_png",
    "generated_npz",
    "prior_array_shape",
    "posterior_array_shape",
    "prior_finite_fraction",
    "posterior_finite_fraction",
    "claim_status",
    "nonclaim",
    "error_type",
    "error_tail",
]


if __name__ == "__main__":
    raise SystemExit(main())
