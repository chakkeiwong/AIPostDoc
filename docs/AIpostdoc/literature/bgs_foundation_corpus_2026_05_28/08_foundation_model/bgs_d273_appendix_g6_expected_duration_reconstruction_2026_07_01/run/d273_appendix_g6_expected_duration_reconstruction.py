#!/usr/bin/env python3
"""D273 bounded Appendix G.6 expected-duration reconstruction.

The official Appendix G.6 object is model-implied expected ZLB durations and
selected cross-sectional distributions. This script builds a bounded candidate
from the captured author model and the D272 reconstructed extraction object.

It deliberately reports both timing conventions that can be justified from
pydsge internals:

1. `state_k`: direct `find_lk` on each reconstructed q-state.
2. `transition_k`: the `(l,k)` returned while replaying smoothed residuals.

The output is a candidate diagnostic only. It uses 12 reconstructed posterior
draws, not the official 2,000 posterior simulations noted below Figure G.6.
"""

from __future__ import annotations

import csv
import hashlib
import json
import os
import platform
import sys
import time
import traceback
import types
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
FIGDIR = PKG / "generated_figures"
OUT = PKG / "output"

D270 = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/"
    / "bgs_d270_final_scientific_replication_8h_goal_2026_07_01"
)
D272 = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/"
    / "bgs_d272_appendix_historical_decomposition_reconstruction_2026_07_01"
)

META = D270 / "output/bgs_final0_meta.npz"
SAMPLER = D270 / "output/bgs_final0_sampler.h5"
RDICT = D272 / "output/d272_bounded_reconstructed_rdict.npz"

RESULT_JSON = RUN / "d273_appendix_g6_expected_duration_reconstruction_result.json"
STATUS_TSV = RUN / "d273_g6_expected_duration_status.tsv"
DATE_SUMMARY_TSV = RUN / "d273_g6_selected_date_distribution_summary.tsv"
MANIFEST_TSV = RUN / "d273_manifest.tsv"
ARRAYS = RUN / "d273_g6_expected_duration_arrays.npz"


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


def load_model():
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


def find_lk_for_full_state(mod, full_state: np.ndarray) -> tuple[int, int, int]:
    from pydsge.engine import find_lk

    q_state = np.asarray(full_state)[-int(mod.dimq) :]
    pmat, qmat, pterm, qterm, bmat, bterm = mod.precalc_mat
    omg, lam, x_bar = mod.sys
    l, k, flag = find_lk(bmat, bterm, x_bar, q_state)
    return int(l), int(k), int(flag)


def replay_durations(mod, pars: np.ndarray, init: np.ndarray, resid: np.ndarray) -> dict[str, np.ndarray]:
    nsamples = pars.shape[0]
    nobs = resid.shape[1] + 1

    state_l = np.full((nsamples, nobs), np.nan)
    state_k = np.full((nsamples, nobs), np.nan)
    state_flag = np.full((nsamples, nobs), np.nan)
    transition_l = np.full((nsamples, nobs), np.nan)
    transition_k = np.full((nsamples, nobs), np.nan)
    transition_flag = np.full((nsamples, nobs), np.nan)

    for i in range(nsamples):
        mod.set_par(pars[i])
        state = init[i].copy()
        l0, k0, f0 = find_lk_for_full_state(mod, state)
        state_l[i, 0], state_k[i, 0], state_flag[i, 0] = l0, k0, f0
        transition_l[i, 0], transition_k[i, 0], transition_flag[i, 0] = l0, k0, f0

        for t, eps in enumerate(resid[i]):
            state, (lt, kt), ft = mod.t_func(state, eps, return_k=True)
            transition_l[i, t + 1] = int(lt)
            transition_k[i, t + 1] = int(kt)
            transition_flag[i, t + 1] = int(ft)
            ls, ks, fs = find_lk_for_full_state(mod, state)
            state_l[i, t + 1], state_k[i, t + 1], state_flag[i, t + 1] = ls, ks, fs

    return {
        "state_l": state_l,
        "state_k": state_k,
        "state_flag": state_flag,
        "transition_l": transition_l,
        "transition_k": transition_k,
        "transition_flag": transition_flag,
    }


def index_strings(index) -> list[str]:
    return [str(x) for x in index]


def selected_date_indices(date_strings: list[str]) -> list[tuple[str, int]]:
    wanted = [
        ("2009Q1", ("2009", "Q1")),
        ("2011Q1", ("2011", "Q1")),
        ("2012Q1", ("2012", "Q1")),
        ("2013Q1", ("2013", "Q1")),
    ]
    selected: list[tuple[str, int]] = []
    for label, (year, quarter) in wanted:
        best = None
        for j, item in enumerate(date_strings):
            qstyle = item.upper().replace(" ", "")
            if year in qstyle and (quarter in qstyle or "-03" in qstyle or "Q1" in qstyle):
                best = j
                break
        if best is None:
            # Fall back to the first observation in the requested calendar year.
            for j, item in enumerate(date_strings):
                if year in item:
                    best = j
                    break
        if best is not None:
            selected.append((label, best))
    return selected


def plot_g6_candidate(date_strings: list[str], state_k: np.ndarray, transition_k: np.ndarray) -> Path:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    x = np.arange(len(date_strings))
    mean_state = np.nanmean(state_k, axis=0)
    lo_state, hi_state = np.nanpercentile(state_k, [10, 90], axis=0)
    mean_transition = np.nanmean(transition_k, axis=0)
    selected = selected_date_indices(date_strings)

    fig = plt.figure(figsize=(11, 8.5))
    gs = fig.add_gridspec(3, 4, height_ratios=[1.2, 0.05, 1.0])
    ax = fig.add_subplot(gs[0, :])
    ax.plot(x, mean_state, label="state-duration mean", color="#1f77b4", lw=2)
    ax.fill_between(x, lo_state, hi_state, color="#1f77b4", alpha=0.18, label="state-duration 10-90 pct.")
    ax.plot(x, mean_transition, label="transition-duration mean", color="#d62728", lw=1.5, ls="--")
    ax.axhline(0, color="black", lw=0.6)
    ax.set_ylabel("quarters")
    ax.set_title("Candidate Appendix G.6: bounded model-implied expected ZLB durations")
    tick_idx = np.linspace(0, len(date_strings) - 1, 8, dtype=int)
    ax.set_xticks(tick_idx)
    ax.set_xticklabels([date_strings[i] for i in tick_idx], rotation=30, ha="right")
    ax.legend(loc="upper right", fontsize=8)

    bins = np.arange(0, 19) - 0.5
    for n, (label, idx) in enumerate(selected[:4]):
        hx = fig.add_subplot(gs[2, n])
        vals = state_k[:, idx]
        hx.hist(vals[np.isfinite(vals)], bins=bins, color="#4c78a8", alpha=0.75, edgecolor="white")
        hx.set_title(f"{label}\n{date_strings[idx]}", fontsize=9)
        hx.set_xlabel("quarters")
        if n == 0:
            hx.set_ylabel("draw count")
        hx.set_xlim(-0.5, 17.5)

    fig.tight_layout()
    out = FIGDIR / "d273_G.6_candidate_expected_zlb_durations.png"
    fig.savefig(out, dpi=170)
    fig.savefig(FIGDIR / "d273_G.6_candidate_expected_zlb_durations.pdf")
    plt.close(fig)
    return out


def selected_date_summary(date_strings: list[str], state_k: np.ndarray, transition_k: np.ndarray) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for label, idx in selected_date_indices(date_strings):
        vals = state_k[:, idx]
        tvals = transition_k[:, idx]
        rows.append(
            {
                "label": label,
                "date_index": idx,
                "date": date_strings[idx],
                "draws": int(np.isfinite(vals).sum()),
                "state_k_mean": float(np.nanmean(vals)),
                "state_k_median": float(np.nanmedian(vals)),
                "state_k_min": float(np.nanmin(vals)),
                "state_k_max": float(np.nanmax(vals)),
                "transition_k_mean": float(np.nanmean(tvals)),
                "transition_k_median": float(np.nanmedian(tvals)),
            }
        )
    return rows


def main() -> int:
    start = time.time()
    FIGDIR.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    try:
        mod = load_model()
        with np.load(RDICT, allow_pickle=True) as npz:
            pars = np.asarray(npz["pars"])
            init = np.asarray(npz["init"])
            resid = np.asarray(npz["resid"])

        durations = replay_durations(mod, pars, init, resid)
        date_strings = index_strings(mod.data.index)
        fig = plot_g6_candidate(date_strings, durations["state_k"], durations["transition_k"])

        np.savez_compressed(
            ARRAYS,
            dates=np.array(date_strings),
            **durations,
        )

        status_rows = [
            {
                "object_id": "G.6_candidate",
                "runtime_status": "generated",
                "draws": int(pars.shape[0]),
                "official_draw_note": "official Appendix G.6 note says means over 2000 posterior simulations",
                "candidate_figure": rel(fig),
                "arrays": rel(ARRAYS),
                "claim_status": "bounded_sampler_backed_candidate_expected_duration",
                "nonclaim": "not_exact_appendix_G6_identity_not_full_2000_draw_simulation_not_independent_dynare_validation",
            }
        ]
        write_tsv(
            STATUS_TSV,
            status_rows,
            ["object_id", "runtime_status", "draws", "official_draw_note", "candidate_figure", "arrays", "claim_status", "nonclaim"],
        )

        summary_rows = selected_date_summary(date_strings, durations["state_k"], durations["transition_k"])
        write_tsv(
            DATE_SUMMARY_TSV,
            summary_rows,
            [
                "label",
                "date_index",
                "date",
                "draws",
                "state_k_mean",
                "state_k_median",
                "state_k_min",
                "state_k_max",
                "transition_k_mean",
                "transition_k_median",
            ],
        )

        manifest_rows = [
            {"key": "python", "value": sys.executable},
            {"key": "platform", "value": platform.platform()},
            {"key": "meta", "value": rel(META)},
            {"key": "sampler", "value": rel(SAMPLER)},
            {"key": "sampler_sha256", "value": sha256(SAMPLER)},
            {"key": "rdict", "value": rel(RDICT)},
            {"key": "draws", "value": int(pars.shape[0])},
            {"key": "data_points", "value": len(date_strings)},
            {"key": "lks", "value": ",".join(str(int(x)) for x in np.asarray(mod.lks).ravel())},
        ]
        write_tsv(MANIFEST_TSV, manifest_rows, ["key", "value"])

        result = {
            "status": "PASS_D273_BOUNDED_G6_EXPECTED_DURATION_DIAGNOSTIC",
            "draws": int(pars.shape[0]),
            "data_points": len(date_strings),
            "figure": rel(fig),
            "arrays": rel(ARRAYS),
            "status_tsv": rel(STATUS_TSV),
            "selected_date_summary": rel(DATE_SUMMARY_TSV),
            "state_flag_counts": {str(k): int(v) for k, v in zip(*np.unique(durations["state_flag"], return_counts=True))},
            "transition_flag_counts": {str(k): int(v) for k, v in zip(*np.unique(durations["transition_flag"], return_counts=True))},
            "state_k_mean_min_max": [
                float(np.nanmin(np.nanmean(durations["state_k"], axis=0))),
                float(np.nanmax(np.nanmean(durations["state_k"], axis=0))),
            ],
            "transition_k_mean_min_max": [
                float(np.nanmin(np.nanmean(durations["transition_k"], axis=0))),
                float(np.nanmax(np.nanmean(durations["transition_k"], axis=0))),
            ],
            "wall_time_seconds": time.time() - start,
            "nonclaims": [
                "Bounded G.6 candidate uses 12 D272 reconstructed draws, not the official 2000 posterior simulations.",
                "The state-duration and transition-duration timing conventions are both reported because Appendix G.6 does not expose the plotting code.",
                "D273 does not close exact OBC validation, final full-BGS surface selection, or independent Dynare validation.",
            ],
        }
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0
    except Exception as exc:  # noqa: BLE001
        result = {
            "status": "BLOCKED_D273_G6_EXPECTED_DURATION_EXCEPTION",
            "error_type": type(exc).__name__,
            "error": str(exc),
            "traceback_tail": traceback.format_exc().splitlines()[-60:],
            "wall_time_seconds": time.time() - start,
            "nonclaims": [
                "No Appendix G.6 reproduction is claimed from a failed duration route.",
                "The blocker is source/execution evidence only, not a paper-error verdict.",
            ],
        }
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
