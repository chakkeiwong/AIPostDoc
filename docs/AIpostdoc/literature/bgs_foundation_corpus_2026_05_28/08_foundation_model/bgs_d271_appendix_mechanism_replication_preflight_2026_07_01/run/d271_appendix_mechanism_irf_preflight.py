#!/usr/bin/env python3
"""D271 appendix mechanism IRF preflight and bounded diagnostics.

This script works on package-local copies only. It does not rerun estimation or
MCMC. It uses the D270 captured sampler backend to create bounded author-style
IRF diagnostics for appendix mechanism objects whose shock mapping is
source-backed and executable.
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
FIGDIR = PKG / "generated_figures"
TABLEDIR = PKG / "generated_tables"

D270 = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/"
    / "bgs_d270_final_scientific_replication_8h_goal_2026_07_01"
)
D140_AUTHOR = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/"
    / "bgs_d140_published_counterfactual_target_preflight_2026_06_28/author_code_witnesses"
)
APPENDIX_TEXT = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/"
    / "bgs_d266_published_results_graph_table_replication_dossier_2026_06_30/"
    / "extracted_official_text/res_appendix_published_text.txt"
)

META = D270 / "output/bgs_final0_meta.npz"
SAMPLER = D270 / "output/bgs_final0_sampler.h5"

RESULT_JSON = RUN / "d271_appendix_mechanism_irf_preflight_result.json"
OBJECT_MAP = TABLEDIR / "d271_appendix_mechanism_object_map.tsv"
IRF_STATUS = RUN / "d271_appendix_irf_generation_status.tsv"
MANIFEST = RUN / "d271_manifest.tsv"

POSTERIOR_DRAWS = 160
PRIOR_DRAWS = 80
TUNE = 500
HORIZON = 40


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
        ["pdftoppm", "-png", "-singlefile", "-r", "170", str(pdf), str(prefix)],
        cwd=str(ROOT),
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    png = prefix.with_suffix(".png")
    return png if proc.returncode == 0 and png.exists() else None


def load_model() -> Any:
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)
    install_grgrlib_core_compat()
    from pydsge import DSGE

    mod = DSGE.load(META, force_parse=False)
    mod.path = str(D270 / "output")
    mod.name = "bgs_final0"
    mod.load_estim(l_max=None, k_max=None)
    return mod


def posterior_draws(n: int = POSTERIOR_DRAWS, seed: int = 271) -> np.ndarray:
    with h5py.File(SAMPLER, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"])
    flat = chain[-TUNE:].reshape(-1, chain.shape[-1])
    rng = np.random.default_rng(seed)
    idx = rng.choice(flat.shape[0], size=min(n, flat.shape[0]), replace=False)
    return flat[np.sort(idx)]


def ar2_peak(root1: float, root2: float) -> float:
    r1 = float(root1)
    r2 = float(root2)
    if abs(r1 - r2) < 1e-8:
        return float("nan")
    smax = (np.log(np.log(r2) / np.log(r1))) / np.log(r1 / r2)
    return float((r1**smax - r2**smax) / (r1 - r2))


def shock_scale(mod: Any, par: np.ndarray, object_id: str) -> tuple[float, str]:
    if object_id in {"E.1"}:
        return float(mod.data["CBL"].max()), "peak_of_CBL_observable_level_candidate"
    if object_id in {"E.2", "H.8"}:
        r1 = mod.get_par("rootb1", par)
        r2 = mod.get_par("rootb2", par)
        peak = ar2_peak(r1, r2)
        return float(mod.data["CB_Bonds_10Y"].max() / peak), "appendix_M_AR2_peak_match_CB_Bonds_10Y"
    if object_id in {"E.4_main", "H.7"}:
        r1 = mod.get_par("rootk1", par)
        r2 = mod.get_par("rootk2", par)
        peak = ar2_peak(r1, r2)
        return float(mod.data["CB_Loans"].max() / peak), "appendix_M_AR2_peak_match_CB_Loans"
    if object_id == "E.3":
        return -0.25 / 4.0, "candidate_quarterly_25bp_annualized_monetary_policy_shock"
    raise KeyError(object_id)


def object_rows() -> list[dict[str, Any]]:
    return [
        {
            "object_id": "E.1",
            "official_object": "Figure E.1",
            "source_caption": "IRFs to central bank liquidity provision shock",
            "shock": "e_cbl",
            "scaling": "peak of CBL observable candidate; appendix text says shock strength matches empirical peak",
            "author_code_witness": "author code has finite e_cbl IRF support but no dedicated E.1 script captured",
            "decision": "candidate_executable_with_unverified_mapping",
            "nonclaim": "not exact published figure identity; CBL scaling requires source review",
        },
        {
            "object_id": "E.2",
            "official_object": "Figure E.2",
            "source_caption": "IRFs to government bond purchases",
            "shock": "e_qe_b",
            "scaling": "Appendix M AR(2) peak formula using rootb1/rootb2 and CB_Bonds_10Y peak",
            "author_code_witness": "author code has QEK script; QEB route is source-analogous but no dedicated E.2 script captured",
            "decision": "candidate_executable_with_unverified_mapping",
            "nonclaim": "not exact published figure identity; QEB script not captured",
        },
        {
            "object_id": "E.3",
            "official_object": "Figure E.3",
            "source_caption": "IRFs to accommodative monetary policy shock",
            "shock": "e_r",
            "scaling": "candidate 25bp annualized shock mapped to quarterly units",
            "author_code_witness": "finite e_r IRF support; no dedicated E.3 script captured",
            "decision": "candidate_executable_with_unverified_mapping",
            "nonclaim": "shock sign/scale remains a candidate until official coordinate comparison",
        },
        {
            "object_id": "H.7",
            "official_object": "Figure H.7",
            "source_caption": "conventional policy shock versus capital-security purchases",
            "shock": "e_qe_k_vs_e_r",
            "scaling": "QE shock chosen so peak output equals monetary-policy output peak; Appendix M for QEK",
            "author_code_witness": "derivable from IRF machinery; no dedicated H.7 script captured",
            "decision": "candidate_executable_with_unverified_mapping",
            "nonclaim": "not exact published figure identity; matching-output scaling implemented as local candidate",
        },
        {
            "object_id": "H.8",
            "official_object": "Figure H.8",
            "source_caption": "conventional policy shock versus government-bond purchases",
            "shock": "e_qe_b_vs_e_r",
            "scaling": "QE shock chosen so peak output equals monetary-policy output peak; Appendix M for QEB",
            "author_code_witness": "derivable from IRF machinery; no dedicated H.8 script captured",
            "decision": "candidate_executable_with_unverified_mapping",
            "nonclaim": "not exact published figure identity; matching-output scaling implemented as local candidate",
        },
        {
            "object_id": "F.4-F.5",
            "official_object": "Figures F.4--F.5",
            "source_caption": "historical shock decompositions",
            "shock": "smoothed shock decomposition",
            "scaling": "requires saved result dictionary/smoothed-state object",
            "author_code_witness": "shock_decomposition.py captured, but no rdict object captured in D140/D270 output",
            "decision": "source_blocked_missing_saved_rdict",
            "nonclaim": "not regenerated; would require state/shock extraction and OBC-aware interpretation",
        },
        {
            "object_id": "G.6",
            "official_object": "Figure G.6",
            "source_caption": "model-implied expected ZLB durations",
            "shock": "expected lower-bound duration object",
            "scaling": "requires duration calculation/stored states",
            "author_code_witness": "no dedicated G.6 script or stored duration object captured",
            "decision": "source_blocked_missing_duration_code_or_object",
            "nonclaim": "not regenerated; tied to open OBC boundary",
        },
        {
            "object_id": "M",
            "official_object": "Appendix M",
            "source_caption": "AR(2) peak-response calculation",
            "shock": "AR(2) QE process",
            "scaling": "analytic formula implemented for QEB/QEK shock scaling",
            "author_code_witness": "irfs1.py implements same formula for QEK",
            "decision": "formula_implemented_for_scaling_diagnostic",
            "nonclaim": "formula implementation supports scaling diagnostics, not full figure identity",
        },
    ]


def generate_simple_irf_figure(mod: Any, pars: np.ndarray, object_id: str, shock: str, title: str, variables: list[str], labels: list[str], factors: np.ndarray) -> dict[str, Any]:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from grgrlib import figurator, pplot

    irfs = []
    scales = []
    for par in pars:
        scale, scale_note = shock_scale(mod, par, object_id)
        out = mod.irfs((shock, scale, 0), par, T=HORIZON, linear=True)[0].to_numpy()
        irfs.append(out)
        scales.append(scale)
    arr = np.asarray(irfs)
    vi = mod.vix(variables)
    plt.rc("text", usetex=False)
    plt.rc("legend", fontsize=10)
    cols = 3 if len(variables) >= 6 else len(variables)
    rows = int(np.ceil(len(variables) / cols))
    figs, axs = figurator(cols, rows, 1, figsize=(10, max(3.5, 2.4 * rows)))
    pplot(factors * arr[..., vi], labels=labels, sigma=0.05, ax=axs, colors="C0", legend="posterior")
    figs[0].suptitle(title, fontsize=11)
    figs[0].tight_layout()
    pdf = FIGDIR / f"d271_{object_id.replace('.', '').replace('-', '_')}_bounded_sampler_irf.pdf"
    png = FIGDIR / f"d271_{object_id.replace('.', '').replace('-', '_')}_bounded_sampler_irf.png"
    npz = RUN / f"d271_{object_id.replace('.', '').replace('-', '_')}_irf_arrays.npz"
    figs[0].savefig(pdf)
    figs[0].savefig(png, dpi=170)
    rendered = render_pdf_to_png(pdf, FIGDIR / f"d271_{object_id.replace('.', '').replace('-', '_')}_bounded_sampler_irf_pdf_render")
    plt.close(figs[0])
    np.savez_compressed(npz, irfs=arr, variables=np.array(variables), scales=np.asarray(scales))
    return {
        "object_id": object_id,
        "shock": shock,
        "runtime_status": "generated",
        "n_posterior": int(len(pars)),
        "scale_min": float(np.nanmin(scales)),
        "scale_median": float(np.nanmedian(scales)),
        "scale_max": float(np.nanmax(scales)),
        "scale_note": scale_note,
        "generated_pdf": rel(pdf),
        "generated_png": rel(png),
        "generated_npz": rel(npz),
        "pdf_render": rel(rendered) if rendered else "",
        "claim_status": "bounded_sampler_backed_author_style_candidate_irf",
        "nonclaim": "not_exact_published_figure_identity_not_independent_dynare_validation",
    }


def generate_h_comparison(mod: Any, pars: np.ndarray, object_id: str, qe_shock: str, title: str) -> dict[str, Any]:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from grgrlib import figurator, pplot

    variables = ["y", "c", "i", "Pi", "excessreturnkb", "lev"]
    labels = ["Output", "Consumption", "Investment", "Inflation", "Credit spread", "Bank leverage"]
    factors = np.array([1, 1, 1, 4, 4, 1])
    ir_m = []
    ir_qe = []
    qe_scales = []
    m_scales = []
    for par in pars:
        m_scale, _ = shock_scale(mod, par, "E.3")
        m = mod.irfs(("e_r", m_scale, 0), par, T=HORIZON, linear=True)[0].to_numpy()
        y_peak = np.nanmax(np.abs(m[:, mod.vix(["y"])[0]]))
        base_obj = "E.4_main" if qe_shock == "e_qe_k" else "E.2"
        qe_base_scale, _ = shock_scale(mod, par, base_obj)
        q0 = mod.irfs((qe_shock, qe_base_scale, 0), par, T=HORIZON, linear=True)[0].to_numpy()
        q_peak = np.nanmax(np.abs(q0[:, mod.vix(["y"])[0]]))
        factor = 0.0 if q_peak == 0 or not np.isfinite(q_peak) else y_peak / q_peak
        q = q0 * factor
        ir_m.append(m)
        ir_qe.append(q)
        qe_scales.append(qe_base_scale * factor)
        m_scales.append(m_scale)
    arr_m = np.asarray(ir_m)
    arr_q = np.asarray(ir_qe)
    vi = mod.vix(variables)
    plt.rc("text", usetex=False)
    plt.rc("legend", fontsize=10)
    figs, axs = figurator(3, 2, 1, figsize=(10, 5.8))
    pplot(factors * arr_m[..., vi], labels=labels, sigma=0.05, ax=axs, colors="C3", legend="monetary")
    pplot(factors * arr_q[..., vi], labels=labels, sigma=0.05, ax=axs, colors="C0", styles="--", legend="QE")
    axs[0].legend()
    figs[0].suptitle(title, fontsize=11)
    figs[0].tight_layout()
    pdf = FIGDIR / f"d271_{object_id.replace('.', '')}_bounded_sampler_comparison.pdf"
    png = FIGDIR / f"d271_{object_id.replace('.', '')}_bounded_sampler_comparison.png"
    npz = RUN / f"d271_{object_id.replace('.', '')}_comparison_arrays.npz"
    figs[0].savefig(pdf)
    figs[0].savefig(png, dpi=170)
    rendered = render_pdf_to_png(pdf, FIGDIR / f"d271_{object_id.replace('.', '')}_bounded_sampler_comparison_pdf_render")
    plt.close(figs[0])
    np.savez_compressed(npz, monetary=arr_m, qe=arr_q, variables=np.array(variables), qe_scales=np.asarray(qe_scales), monetary_scales=np.asarray(m_scales))
    return {
        "object_id": object_id,
        "shock": f"{qe_shock}_vs_e_r",
        "runtime_status": "generated",
        "n_posterior": int(len(pars)),
        "scale_min": float(np.nanmin(qe_scales)),
        "scale_median": float(np.nanmedian(qe_scales)),
        "scale_max": float(np.nanmax(qe_scales)),
        "scale_note": "local_candidate_scale_matching_peak_output_response_to_25bp_monetary_shock",
        "generated_pdf": rel(pdf),
        "generated_png": rel(png),
        "generated_npz": rel(npz),
        "pdf_render": rel(rendered) if rendered else "",
        "claim_status": "bounded_sampler_backed_local_candidate_irf_comparison",
        "nonclaim": "not_exact_published_figure_identity_scaling_candidate_not_independent_dynare_validation",
    }


def main() -> int:
    start = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)
    FIGDIR.mkdir(parents=True, exist_ok=True)
    TABLEDIR.mkdir(parents=True, exist_ok=True)
    try:
        rows = object_rows()
        write_tsv(
            OBJECT_MAP,
            rows,
            ["object_id", "official_object", "source_caption", "shock", "scaling", "author_code_witness", "decision", "nonclaim"],
        )
        mod = load_model()
        pars = posterior_draws()
        variables9 = ["y", "c", "w", "i", "Pi", "excessreturnkb", "lev", "n", "kb"]
        labels9 = ["Output", "Consumption", "Wages", "Investment", "Inflation", "Credit spread", "Bank leverage", "Net worth", "Capital held by banks"]
        factors9 = np.array([1, 1, 1, 1, 4, 4, 1, 1, 1])
        status_rows = []
        for object_id, shock, title in [
            ("E.1", "e_cbl", "Appendix E.1 candidate: central bank liquidity provision shock"),
            ("E.2", "e_qe_b", "Appendix E.2 candidate: government bond purchase shock"),
            ("E.3", "e_r", "Appendix E.3 candidate: accommodative monetary policy shock"),
        ]:
            status_rows.append(generate_simple_irf_figure(mod, pars, object_id, shock, title, variables9, labels9, factors9))
        status_rows.append(generate_h_comparison(mod, pars, "H.7", "e_qe_k", "Appendix H.7 candidate: monetary policy versus capital-security purchases"))
        status_rows.append(generate_h_comparison(mod, pars, "H.8", "e_qe_b", "Appendix H.8 candidate: monetary policy versus government-bond purchases"))
        write_tsv(
            IRF_STATUS,
            status_rows,
            ["object_id", "shock", "runtime_status", "n_posterior", "scale_min", "scale_median", "scale_max", "scale_note", "generated_pdf", "generated_png", "generated_npz", "pdf_render", "claim_status", "nonclaim"],
        )
        manifest_rows = [
            {"key": "git_commit", "value": git_commit()},
            {"key": "python", "value": sys.executable},
            {"key": "platform", "value": platform.platform()},
            {"key": "sampler", "value": rel(SAMPLER)},
            {"key": "sampler_sha256", "value": sha256(SAMPLER)},
            {"key": "meta", "value": rel(META)},
            {"key": "appendix_text", "value": rel(APPENDIX_TEXT)},
            {"key": "author_irfs1", "value": rel(D140_AUTHOR / "irfs1.py")},
            {"key": "author_irfs2", "value": rel(D140_AUTHOR / "irfs2.py")},
            {"key": "author_shock_decomposition", "value": rel(D140_AUTHOR / "shock_decomposition.py")},
            {"key": "posterior_draws", "value": POSTERIOR_DRAWS},
        ]
        write_tsv(MANIFEST, manifest_rows, ["key", "value"])
        result = {
            "status": "PASS_D271_APPENDIX_MECHANISM_PREFLIGHT_AND_BOUNDED_IRF_DIAGNOSTICS",
            "wall_time_seconds": time.time() - start,
            "object_map": rel(OBJECT_MAP),
            "irf_status": rel(IRF_STATUS),
            "manifest": rel(MANIFEST),
            "generated_count": len(status_rows),
            "blocked_objects": [r["object_id"] for r in rows if str(r["decision"]).startswith("source_blocked")],
            "nonclaims": [
                "Generated E/H figures are bounded sampler-backed candidate diagnostics, not exact published figure identity.",
                "F.4-F.5 remain blocked by missing saved rdict/smoothed-state object.",
                "G.6 remains blocked by missing expected-duration code/object and the open OBC boundary.",
                "D271 does not select final full-BGS or validate OBC effect sizes.",
            ],
        }
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0
    except Exception as exc:  # noqa: BLE001
        result = {
            "status": "BLOCKED_D271_APPENDIX_MECHANISM_EXCEPTION",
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
