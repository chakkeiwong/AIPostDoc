#!/usr/bin/env python3
"""D272 bounded Appendix F historical-decomposition reconstruction.

This script follows the captured author route as closely as possible:

    posterior parameters -> mod.extract(...) -> reconstructed rdict
    -> mod.nhd(...) -> sort_nhd(...) -> historical-decomposition figures

It is bounded and package-local. It does not rerun estimation or MCMC and it
does not claim exact Appendix F identity.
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
OUT = PKG / "output"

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

META = D270 / "output/bgs_final0_meta.npz"
SAMPLER = D270 / "output/bgs_final0_sampler.h5"

RESULT_JSON = RUN / "d272_appendix_historical_decomposition_reconstruction_result.json"
STATUS_TSV = RUN / "d272_historical_decomposition_status.tsv"
MANIFEST_TSV = RUN / "d272_manifest.tsv"
RDSTATUS_TSV = RUN / "d272_rdict_shapes.tsv"
RDICT = OUT / "d272_bounded_reconstructed_rdict.npz"

TUNE = 500
BOUNDED_DRAWS = 12
SMOKE_DRAWS = 1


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


def selected_sampler_draws(n: int = BOUNDED_DRAWS) -> tuple[np.ndarray, dict[str, Any]]:
    with h5py.File(SAMPLER, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"])
        log_prob = np.asarray(handle["mcmc/log_prob"])
    last_chain = chain[-TUNE:]
    last_lp = log_prob[-TUNE:]
    flat = last_chain.reshape(-1, last_chain.shape[-1])
    flat_lp = last_lp.reshape(-1)
    order = np.argsort(flat_lp)[::-1]
    # Use spaced high-probability draws rather than only the same local point.
    top = order[: max(n * 20, n)]
    spaced = np.linspace(0, len(top) - 1, n, dtype=int)
    idx = top[spaced]
    info = {
        "chain_shape": "x".join(str(v) for v in chain.shape),
        "log_prob_shape": "x".join(str(v) for v in log_prob.shape),
        "tune_window": TUNE,
        "selected_draws": int(n),
        "max_log_prob_selected": float(np.max(flat_lp[idx])),
        "min_log_prob_selected": float(np.min(flat_lp[idx])),
    }
    return flat[idx], info


def rdict_shape_rows(rdict: dict[str, Any]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for key, value in rdict.items():
        arr = np.asarray(value, dtype=object if key == "flags" else None)
        rows.append(
            {
                "key": key,
                "shape": "x".join(str(v) for v in np.shape(value)),
                "dtype": str(getattr(value, "dtype", type(value))),
            }
        )
    return rows


def flag_summary(flags: Any) -> dict[str, Any]:
    arr = np.asarray(flags, dtype=object)
    flat = arr.reshape(-1)
    counts: dict[str, int] = {}
    for item in flat:
        key = str(item)
        counts[key] = counts.get(key, 0) + 1
    return {
        "flag_unique_count": len(counts),
        "flag_counts": counts,
    }


def generate_hd_figures(mod: Any, rdict: dict[str, Any]) -> list[dict[str, Any]]:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from grgrlib import figurator, pplot
    from pydsge import sort_nhd

    v0 = ["y", "c", "i", "Pi", "w", "rn", "excessreturnkb", "cap"]
    v1 = ["y", "c", "i", "Pi", "w", "r", "excessreturnkb", "cap"]
    labels = [
        "Output",
        "Consumption",
        "Investment",
        "Inflation",
        "Wages",
        "(Notational) Interest rate",
        "Credit spread",
        "Capital utilization",
    ]
    shocks = [
        "$\\epsilon_z$",
        "$\\epsilon_u$",
        "$\\epsilon_g$",
        "$\\epsilon_i$",
        "$\\epsilon_r$",
        "$\\epsilon_p$",
        "$\\epsilon_w$",
        "$\\epsilon_{lk}$",
        "$\\epsilon_{QEB}$",
        "$\\epsilon_{QEK}$",
        "$\\epsilon_{CBL}$",
    ]
    fac = np.array((1, 1, 1, 4, 1, 4, 4, 1))
    hdfull, means = mod.nhd(rdict)
    hd = [h[v0] for h in hdfull]
    hmin, hmax = sort_nhd(hd)
    hmax = tuple(fac * h for h in hmax)
    hmin = tuple(fac * h for h in hmin)

    plt.rc("text", usetex=False)
    plt.rc("legend", fontsize=9)

    rows: list[dict[str, Any]] = []
    for figure_id, contribution, style_note in [
        ("F.4_candidate_positive", hmax, "positive_contribution_stack"),
        ("F.5_candidate_negative", hmin, "negative_contribution_stack"),
    ]:
        figs, axs = figurator(4, 1, 2, figsize=(11, 9))
        pplot(contribution, mod.data.index, labels=labels, alpha=0.45, ax=axs, legend=shocks)
        pplot(fac * means[v0], mod.data.index, labels=labels, ax=axs, styles="--")
        pplot(fac * means[v1], mod.data.index, labels=labels, ax=axs, styles="-")
        axs[2].legend(loc=3, fontsize=7)
        axs[5].legend(loc=3, fontsize=7)
        for fig in figs:
            fig.tight_layout()
        pdf = FIGDIR / f"d272_{figure_id}.pdf"
        png = FIGDIR / f"d272_{figure_id}.png"
        figs[0].savefig(pdf)
        figs[0].savefig(png, dpi=170)
        rendered = render_pdf_to_png(pdf, FIGDIR / f"d272_{figure_id}_pdf_render")
        plt.close(figs[0])
        rows.append(
            {
                "object_id": figure_id,
                "runtime_status": "generated",
                "style_note": style_note,
                "generated_pdf": rel(pdf),
                "generated_png": rel(png),
                "pdf_render": rel(rendered) if rendered else "",
                "claim_status": "bounded_sampler_backed_candidate_historical_decomposition",
                "nonclaim": "not_exact_appendix_F_identity_not_full_2000_draw_rdict_not_independent_dynare_validation",
            }
        )

    np.savez_compressed(
        RUN / "d272_historical_decomposition_arrays.npz",
        means=means.to_numpy(),
        variables=np.array(v0),
        data_index=np.array([str(x) for x in mod.data.index]),
    )
    return rows


def main() -> int:
    start = time.time()
    FIGDIR.mkdir(parents=True, exist_ok=True)
    TABLEDIR.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    try:
        mod = load_model()
        draws, draw_info = selected_sampler_draws()

        smoke_start = time.time()
        smoke = mod.extract(
            draws[:SMOKE_DRAWS],
            nsamples=1,
            bound_sigma=6,
            nattemps=1,
            seed=272,
            verbose=True,
            l_max=None,
            k_max=None,
        )
        smoke_seconds = time.time() - smoke_start

        extract_start = time.time()
        rdict = mod.extract(
            draws,
            nsamples=1,
            bound_sigma=6,
            nattemps=1,
            seed=273,
            verbose=True,
            l_max=None,
            k_max=None,
        )
        extract_seconds = time.time() - extract_start

        mod.path = str(OUT)
        mod.name = "d272_bounded_reconstructed"
        mod.save_rdict(rdict, path=str(RDICT), verbose=True)

        shape_rows = rdict_shape_rows(rdict)
        write_tsv(RDSTATUS_TSV, shape_rows, ["key", "shape", "dtype"])
        status_rows = generate_hd_figures(mod, rdict)
        write_tsv(
            STATUS_TSV,
            status_rows,
            ["object_id", "runtime_status", "style_note", "generated_pdf", "generated_png", "pdf_render", "claim_status", "nonclaim"],
        )

        manifest_rows = [
            {"key": "git_commit", "value": git_commit()},
            {"key": "python", "value": sys.executable},
            {"key": "platform", "value": platform.platform()},
            {"key": "sampler", "value": rel(SAMPLER)},
            {"key": "sampler_sha256", "value": sha256(SAMPLER)},
            {"key": "meta", "value": rel(META)},
            {"key": "author_estimation", "value": rel(D140_AUTHOR / "estimation.py")},
            {"key": "author_shock_decomposition", "value": rel(D140_AUTHOR / "shock_decomposition.py")},
            {"key": "bounded_draws", "value": BOUNDED_DRAWS},
            {"key": "smoke_seconds", "value": f"{smoke_seconds:.3f}"},
            {"key": "extract_seconds", "value": f"{extract_seconds:.3f}"},
        ]
        write_tsv(MANIFEST_TSV, manifest_rows, ["key", "value"])

        result = {
            "status": "PASS_D272_BOUNDED_HISTORICAL_DECOMPOSITION_DIAGNOSTIC",
            "wall_time_seconds": time.time() - start,
            "draw_info": draw_info,
            "smoke_seconds": smoke_seconds,
            "extract_seconds": extract_seconds,
            "smoke_shapes": {k: list(np.shape(v)) for k, v in smoke.items()},
            "rdict": rel(RDICT),
            "rdict_shapes": rel(RDSTATUS_TSV),
            "status_tsv": rel(STATUS_TSV),
            "manifest": rel(MANIFEST_TSV),
            "flag_summary": flag_summary(rdict.get("flags")),
            "generated_count": len(status_rows),
            "nonclaims": [
                "Bounded reconstruction uses 12 selected posterior draws, not the original 2000-draw saved rdict.",
                "Generated figures are candidate Appendix F diagnostics, not exact printed figure identity.",
                "D272 does not close OBC exactness, final full-BGS surface selection, or independent Dynare validation.",
            ],
        }
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0
    except Exception as exc:  # noqa: BLE001
        result = {
            "status": "BLOCKED_D272_HISTORICAL_DECOMPOSITION_EXCEPTION",
            "error_type": type(exc).__name__,
            "error": str(exc),
            "traceback_tail": traceback.format_exc().splitlines()[-40:],
            "wall_time_seconds": time.time() - start,
            "nonclaims": [
                "No Appendix F reproduction is claimed from a failed extraction/decomposition route.",
                "The blocker is source/execution evidence only, not a paper-error verdict.",
            ],
        }
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

