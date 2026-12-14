#!/usr/bin/env python3
"""D273 smoke probe for Appendix G.6 expected-duration reconstruction.

This script is deliberately small. It checks whether the D272 reconstructed
rdict contains a state object that can feed pydsge's source-backed OBC duration
machinery (`k_map`). It does not claim Appendix G.6 replication.
"""

from __future__ import annotations

import json
import os
import sys
import time
import traceback
import types
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent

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
RDICT = D272 / "output/d272_bounded_reconstructed_rdict.npz"
RESULT = RUN / "d273_g6_expected_duration_smoke_result.json"


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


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


def ndarray_shapes(npz) -> dict[str, dict[str, object]]:
    rows: dict[str, dict[str, object]] = {}
    for key in npz.files:
        arr = npz[key]
        rows[key] = {
            "shape": list(arr.shape),
            "dtype": str(arr.dtype),
        }
    return rows


def candidate_state_arrays(npz, mod) -> list[dict[str, object]]:
    dimx = int(mod.dimx)
    dimq = int(mod.dimq)
    neps = int(mod.neps)
    target_q = dimq - neps
    candidates: list[dict[str, object]] = []
    for key in npz.files:
        arr = np.asarray(npz[key])
        if arr.ndim < 2:
            continue
        last = arr.shape[-1]
        status = []
        if last == dimx:
            status.append("last_dim_matches_dimx")
        if last == dimq:
            status.append("last_dim_matches_dimq")
        if last == target_q:
            status.append("last_dim_matches_dimq_minus_neps")
        if status:
            candidates.append(
                {
                    "key": key,
                    "shape": list(arr.shape),
                    "status": status,
                    "sample_tail_finite": bool(np.all(np.isfinite(arr.reshape(-1, last)[0]))),
                }
            )
    return candidates


def smoke_k_map(npz, mod, candidates: list[dict[str, object]]) -> dict[str, object]:
    target_q = int(mod.dimq)
    attempts: list[dict[str, object]] = []
    for cand in candidates:
        arr = np.asarray(npz[cand["key"]])
        flat = arr.reshape(-1, arr.shape[-1])
        state = flat[0]
        if state.shape[0] == int(mod.dimx):
            state = state[-target_q:]
        elif state.shape[0] != target_q:
            attempts.append(
                {
                    "candidate_key": cand["key"],
                    "candidate_last_dim": int(state.shape[0]),
                    "status": "skip_wrong_dimension_for_k_map",
                }
            )
            continue
        try:
            ls, ks = mod.k_map(state, verbose=False)
            return {
                "status": "PASS_D273_K_MAP_SMOKE",
                "candidate_key": cand["key"],
                "candidate_shape": cand["shape"],
                "input_state_dim": int(state.shape[0]),
                "l_surface_shape": list(np.shape(ls)),
                "k_surface_shape": list(np.shape(ks)),
                "l_surface_min_max": [float(np.nanmin(ls)), float(np.nanmax(ls))],
                "k_surface_min_max": [float(np.nanmin(ks)), float(np.nanmax(ks))],
                "attempts": attempts,
            }
        except Exception as exc:  # noqa: BLE001
            attempts.append(
                {
                    "candidate_key": cand["key"],
                    "candidate_shape": cand["shape"],
                    "input_state_dim": int(state.shape[0]),
                    "status": "candidate_k_map_exception",
                    "error_type": type(exc).__name__,
                    "error": str(exc),
                }
            )
    return {
        "status": "BLOCKED_D273_NO_STATE_DIMENSION_MATCH_FOR_K_MAP",
        "target_q_dim": target_q,
        "attempts": attempts,
    }


def main() -> int:
    start = time.time()
    try:
        mod = load_model()
        with np.load(RDICT, allow_pickle=True) as npz:
            shapes = ndarray_shapes(npz)
            candidates = candidate_state_arrays(npz, mod)
            smoke = smoke_k_map(npz, mod, candidates)

        result = {
            "status": smoke["status"],
            "meta": rel(META),
            "rdict": rel(RDICT),
            "model_dimensions": {
                "dimx": int(mod.dimx),
                "dimp": int(mod.dimp),
                "dimq": int(mod.dimq),
                "neps": int(mod.neps),
                "state_for_k_map_dim": int(mod.dimq - mod.neps),
                "lks": [int(x) for x in np.asarray(mod.lks).ravel()],
            },
            "rdict_shapes": shapes,
            "candidate_state_arrays": candidates,
            "k_map_smoke": smoke,
            "wall_time_seconds": time.time() - start,
            "nonclaims": [
                "This is a state-shape and k_map smoke only.",
                "No Appendix G.6 replication is claimed from the smoke alone.",
            ],
        }
        RESULT.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0 if smoke["status"].startswith("PASS") else 1
    except Exception as exc:  # noqa: BLE001
        result = {
            "status": "BLOCKED_D273_EXCEPTION",
            "error_type": type(exc).__name__,
            "error": str(exc),
            "traceback_tail": traceback.format_exc().splitlines()[-60:],
            "wall_time_seconds": time.time() - start,
        }
        RESULT.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
