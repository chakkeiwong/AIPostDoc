#!/usr/bin/env python3
"""D444 pass 11: Appendix I no-QE counterfactual and decomposition probe.

This pass closes the dangling Appendix I node left after pass 10.  It tests
whether the recoverable Appendix I candidate object can support the two
published Figure I.9--I.10 routes:

* Figure I.9: set QE shocks and QE-rule coefficients to zero.
* Figure I.10: decompose endogenous asset purchases into QE shocks, the
  Taylor-rule shock, and all other structural shocks.

The outputs are candidate mechanics artifacts only.  They are not posterior
draw means, published Appendix I figure replication, or paper-error evidence.
"""

from __future__ import annotations

import csv
import hashlib
import importlib.util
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

import numpy as np

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
OUT = PKG / "local_outputs"
FIG = PKG / "generated_figures"
NODE_DIR = PKG / "node_cards"
HEARTBEAT = PKG / "d444_heartbeat_ledger.md"

D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D433_CANDIDATE = BASE / "bgs_d433_appendix_i_qe_anchor_directed_refinement_2026_07_05/local_outputs/appendix_i_qe_anchor_d433_candidate.json"
D434_CANDIDATE = BASE / "bgs_d434_appendix_i_sigqek_source_boundary_2026_07_05/local_outputs/appendix_i_sigqek_d434_candidate.json"
APPENDIX_TEXT = BASE / "bgs_d441_appendix_i_l_reopened_route_and_certificate_closure_2026_07_05/run/res_appendix_boehl24_pdftotext_d441.txt"

RESULT_JSON = RUN / "d444_pass11_appendix_i_result.json"
COUNTERFACTUAL_STATUS_TSV = RUN / "d444_pass11_appendix_i_counterfactual_status.tsv"
COUNTERFACTUAL_EFFECTS_TSV = RUN / "d444_pass11_appendix_i_counterfactual_effects.tsv"
DECOMPOSITION_STATUS_TSV = RUN / "d444_pass11_appendix_i_decomposition_status.tsv"
DECOMPOSITION_EFFECTS_TSV = RUN / "d444_pass11_appendix_i_decomposition_effects.tsv"
NODE_STATUS_TSV = RUN / "d444_pass11_node_status.tsv"
MANIFEST_TSV = RUN / "d444_pass11_artifact_manifest.tsv"
NODE_CARD = NODE_DIR / "d444_node_i6_appendix_i_counterfactual_decomposition.md"
COUNTERFACTUAL_FIG = FIG / "d444_appendix_i_pass11_counterfactual_effects.png"
DECOMPOSITION_FIG = FIG / "d444_appendix_i_pass11_decomposition_groups.png"

APPENDIX_I_SEED = "appendix_i_endogenous_qe_source_seed"
PLOT_VARIABLES = [
    "y",
    "c",
    "i",
    "Pi",
    "excess_return_b",
    "eps_qe_b_GDP",
    "eps_qe_k_GDP",
    "cbl",
    "qe_all",
]
FACTOR = {
    "y": 1.0,
    "c": 1.0,
    "i": 1.0,
    "Pi": 4.0,
    "excess_return_b": 4.0,
    "eps_qe_b_GDP": 1.0,
    "eps_qe_k_GDP": 1.0,
    "cbl": 1.0,
    "qe_all": 1.0,
}
DECOMP_VARIABLES = ["eps_qe_b_GDP", "eps_qe_k_GDP", "qe_all"]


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
    with path.open("w", encoding="utf-8", newline="", errors="replace") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def json_default(obj: Any) -> Any:
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.bool_):
        return bool(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, Path):
        return rel(obj)
    return str(obj)


def git_commit() -> str:
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    return proc.stdout.strip() or "UNKNOWN"


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def load_candidate(path: Path) -> tuple[list[str], np.ndarray]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    return [str(x) for x in payload["parameter_names"]], np.asarray(payload["candidate_vector"], dtype=float)


def seed_for(d309: Any) -> dict[str, Any]:
    for seed in d309.SEEDS:
        if seed["seed"] == APPENDIX_I_SEED:
            return seed
    raise KeyError(APPENDIX_I_SEED)


def disable_pool(mod: Any) -> None:
    try:
        pool = getattr(mod, "pool", None)
        if pool is not None:
            try:
                pool.close()
            except Exception:
                pass
    except Exception:
        pass
    try:
        if hasattr(mod, "pool"):
            delattr(mod, "pool")
    except Exception:
        pass
    try:
        mod.debug = True
    except Exception:
        pass


def finite_float(value: Any) -> float | str:
    try:
        out = float(value)
    except Exception:
        return ""
    return out if math.isfinite(out) else ""


def var_index(mod: Any, var: str) -> int:
    idx = mod.vix(var)
    if isinstance(idx, (list, tuple, np.ndarray)):
        if len(idx) != 1:
            raise ValueError(f"expected one index for {var}, got {idx}")
        return int(idx[0])
    return int(idx)


def summarize_series(series: np.ndarray) -> dict[str, Any]:
    finite = series[np.isfinite(series)]
    if finite.size == 0:
        return {"finite": False, "mean": "", "min": "", "max": "", "last": "", "sum": "", "max_abs": ""}
    return {
        "finite": bool(np.isfinite(series).all()),
        "mean": finite_float(np.mean(finite)),
        "min": finite_float(np.min(finite)),
        "max": finite_float(np.max(finite)),
        "last": finite_float(finite[-1]),
        "sum": finite_float(np.sum(finite)),
        "max_abs": finite_float(np.max(np.abs(finite))),
    }


def window_slice(mod: Any, name: str) -> slice:
    if name == "full_loaded_sample":
        return slice(None)
    if name == "figure_window_2004q4_forward":
        try:
            start = mod.data.index.slice_indexer("2004Q4", None).start
            return slice(start, None)
        except Exception:
            return slice(None)
    raise KeyError(name)


def zero_params(names: list[str], vec: np.ndarray, params: list[str]) -> tuple[np.ndarray, list[str], list[str]]:
    out = vec.copy()
    changed: list[str] = []
    missing: list[str] = []
    for name in params:
        if name in names:
            out[names.index(name)] = 0.0
            changed.append(name)
        else:
            missing.append(name)
    return out, changed, missing


def make_mask(mod: Any, shocks_to_zero: list[str]) -> tuple[Any, list[str]]:
    mask = mod.mask
    missing: list[str] = []
    for shock in shocks_to_zero:
        if shock in list(mask.columns):
            mask.loc[:, shock] = 0.0
        else:
            missing.append(shock)
    return mask, missing


def candidate_vectors(names: list[str]) -> list[dict[str, Any]]:
    d433_names, d433 = load_candidate(D433_CANDIDATE)
    d434_names, d434 = load_candidate(D434_CANDIDATE)
    if names != d433_names:
        raise RuntimeError("D433 candidate name order mismatch")
    if names != d434_names:
        raise RuntimeError("D434 candidate name order mismatch")
    outside = d433.copy()
    outside[names.index("sig_qe_k")] = 0.26
    return [
        {
            "candidate": "d433_current",
            "source": rel(D433_CANDIDATE),
            "vector": d433,
            "surface_note": "D433 source-root-projected candidate",
        },
        {
            "candidate": "source_interval_edge",
            "source": rel(D434_CANDIDATE),
            "vector": d434,
            "surface_note": "D434 candidate at printed Table I.3 upper interval edge for sig_qe_k",
        },
        {
            "candidate": "pass6_best_outside_sigqek_0260",
            "source": rel(RUN / "d444_pass6_appendix_i_sigqek_extended_profile.tsv"),
            "vector": outside,
            "surface_note": "D444 pass-6 best outside printed interval with sig_qe_k set to 0.26",
        },
    ]


def counterfactual_specs(names: list[str], vec: np.ndarray) -> list[dict[str, Any]]:
    no_rule_vec, changed, missing = zero_params(names, vec, ["phi_qeb", "phi_qek"])
    return [
        {
            "mask_id": "baseline",
            "mask_role": "baseline extracted-shock replay",
            "shocks_to_zero": [],
            "pars": vec,
            "zeroed_params": [],
            "missing_zeroed_params": [],
            "literal_target": False,
        },
        {
            "mask_id": "qe_shocks_only",
            "mask_role": "asset-purchase QE shocks zeroed; rule coefficients left at candidate values",
            "shocks_to_zero": ["e_qe_b", "e_qe_k"],
            "pars": vec,
            "zeroed_params": [],
            "missing_zeroed_params": [],
            "literal_target": False,
        },
        {
            "mask_id": "figure_i9_literal_no_qe_shocks_and_rules",
            "mask_role": "literal Figure I.9 target: asset-purchase QE shocks and QE-rule coefficients set to zero",
            "shocks_to_zero": ["e_qe_b", "e_qe_k"],
            "pars": no_rule_vec,
            "zeroed_params": changed,
            "missing_zeroed_params": missing,
            "literal_target": True,
        },
        {
            "mask_id": "broad_no_qe_plus_cbl_sensitivity",
            "mask_role": "broader sensitivity: asset-purchase QE shocks, CBL shock, and QE-rule coefficients set to zero",
            "shocks_to_zero": ["e_cbl", "e_qe_b", "e_qe_k"],
            "pars": no_rule_vec,
            "zeroed_params": changed,
            "missing_zeroed_params": missing,
            "literal_target": False,
        },
    ]


def save_sim_array(path: Path, sim: np.ndarray, flags: np.ndarray, candidate: str, mask_id: str, shocks_to_zero: list[str], zeroed_params: list[str]) -> None:
    np.savez_compressed(
        path,
        sim=sim,
        flags=flags,
        candidate=np.asarray([candidate], dtype=object),
        mask_id=np.asarray([mask_id], dtype=object),
        shocks_to_zero=np.asarray(shocks_to_zero, dtype=object),
        zeroed_params=np.asarray(zeroed_params, dtype=object),
    )


def effect_rows_for(
    mod: Any,
    candidate: str,
    mask_id: str,
    baseline: np.ndarray,
    counterfactual: np.ndarray,
    array_path: Path,
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    base = np.asarray(baseline, dtype=float)
    cf = np.asarray(counterfactual, dtype=float)
    delta = base - cf
    for window in ["full_loaded_sample", "figure_window_2004q4_forward"]:
        sl = window_slice(mod, window)
        for var in PLOT_VARIABLES:
            try:
                idx = var_index(mod, var)
                series = FACTOR.get(var, 1.0) * np.asarray(delta[..., idx], dtype=float).reshape(-1)[sl]
                stats = summarize_series(series)
                rows.append(
                    {
                        "candidate": candidate,
                        "mask_id": mask_id,
                        "window": window,
                        "variable": var,
                        "effect_definition": "baseline_minus_masked_counterfactual",
                        "available": True,
                        "finite": stats["finite"],
                        "mean_effect": stats["mean"],
                        "min_effect": stats["min"],
                        "max_effect": stats["max"],
                        "last_effect": stats["last"],
                        "cumulative_effect": stats["sum"],
                        "max_abs_effect": stats["max_abs"],
                        "array_path": rel(array_path),
                        "reason": "",
                        "nonclaim": "candidate one-draw extracted-shock counterfactual effect only; not Figure I.9 posterior-draw replication",
                    }
                )
            except Exception as exc:  # noqa: BLE001
                rows.append(
                    {
                        "candidate": candidate,
                        "mask_id": mask_id,
                        "window": window,
                        "variable": var,
                        "effect_definition": "baseline_minus_masked_counterfactual",
                        "available": False,
                        "finite": False,
                        "mean_effect": "",
                        "min_effect": "",
                        "max_effect": "",
                        "last_effect": "",
                        "cumulative_effect": "",
                        "max_abs_effect": "",
                        "array_path": rel(array_path),
                        "reason": f"{type(exc).__name__}: {exc}",
                        "nonclaim": "candidate one-draw extracted-shock counterfactual effect only; not Figure I.9 posterior-draw replication",
                    }
                )
    return rows


def decomposition_group(shock: str) -> str:
    if shock in {"e_qe_b", "e_qe_k"}:
        return "QE shocks"
    if shock == "e_r":
        return "Taylor-rule shock"
    return "All other structural shocks"


def decomposition_rows_for(mod: Any, candidate: str, hd: list[Any], means: Any, array_path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    shocks = [str(x) for x in getattr(mod, "shocks", [])]
    groups = sorted({decomposition_group(shock) for shock in shocks})
    for var in DECOMP_VARIABLES:
        for group in groups:
            try:
                parts = [
                    np.asarray(hd[idx][var], dtype=float)
                    for idx, shock in enumerate(shocks)
                    if decomposition_group(shock) == group and var in hd[idx].columns
                ]
                if not parts:
                    raise KeyError(f"no decomposition parts for {group}/{var}")
                series = np.sum(np.vstack(parts), axis=0)
                stats = summarize_series(series)
                rows.append(
                    {
                        "candidate": candidate,
                        "asset_purchase_variable": var,
                        "shock_group": group,
                        "available": True,
                        "finite": stats["finite"],
                        "mean_contribution": stats["mean"],
                        "min_contribution": stats["min"],
                        "max_contribution": stats["max"],
                        "last_contribution": stats["last"],
                        "cumulative_contribution": stats["sum"],
                        "max_abs_contribution": stats["max_abs"],
                        "array_path": rel(array_path),
                        "reason": "",
                        "nonclaim": "candidate one-draw historical decomposition group only; not Figure I.10 2000-draw posterior mean",
                    }
                )
            except Exception as exc:  # noqa: BLE001
                rows.append(
                    {
                        "candidate": candidate,
                        "asset_purchase_variable": var,
                        "shock_group": group,
                        "available": False,
                        "finite": False,
                        "mean_contribution": "",
                        "min_contribution": "",
                        "max_contribution": "",
                        "last_contribution": "",
                        "cumulative_contribution": "",
                        "max_abs_contribution": "",
                        "array_path": rel(array_path),
                        "reason": f"{type(exc).__name__}: {exc}",
                        "nonclaim": "candidate one-draw historical decomposition group only; not Figure I.10 2000-draw posterior mean",
                    }
                )
    return rows


def run_candidate(mod: Any, d309: Any, names: list[str], candidate_row: dict[str, Any]) -> dict[str, Any]:
    started = time.time()
    candidate = str(candidate_row["candidate"])
    vec = np.asarray(candidate_row["vector"], dtype=float)
    comp = d309.evaluate_components(mod, vec)
    sig_qe_k = vec[names.index("sig_qe_k")] if "sig_qe_k" in names else math.nan
    phi_qeb = vec[names.index("phi_qeb")] if "phi_qeb" in names else math.nan
    phi_qek = vec[names.index("phi_qek")] if "phi_qek" in names else math.nan

    extract_started = time.time()
    try:
        epsd = mod.extract(sample=vec, nsamples=1, seed=44411, verbose=False, debug=True, accept_failure=True)
        disable_pool(mod)
        resid = epsd.get("resid") if isinstance(epsd, dict) else None
        resid_shape = "x".join(str(x) for x in np.asarray(resid).shape) if resid is not None else ""
        extract_status = "extract_ok"
        extract_error = ""
    except Exception as exc:  # noqa: BLE001
        epsd = None
        resid_shape = ""
        extract_status = "extract_error"
        extract_error = f"{type(exc).__name__}: {exc} | {' | '.join(traceback.format_exc().splitlines()[-8:])}"
    extract_seconds = time.time() - extract_started

    status_rows: list[dict[str, Any]] = []
    effect_rows: list[dict[str, Any]] = []
    sims: dict[str, np.ndarray] = {}
    if epsd is None or not isinstance(epsd, dict) or any(value is None for value in epsd.values()):
        status_rows.append(
            {
                "candidate": candidate,
                "candidate_source": candidate_row["source"],
                "surface_note": candidate_row["surface_note"],
                "sig_qe_k": sig_qe_k,
                "phi_qeb": phi_qeb,
                "phi_qek": phi_qek,
                "lprob": comp.get("lprob"),
                "extract_status": extract_status,
                "extract_seconds": round(extract_seconds, 6),
                "resid_shape": resid_shape,
                "mask_id": "",
                "mask_role": "",
                "literal_target": "",
                "zeroed_shocks": "",
                "zeroed_params": "",
                "missing_zeroed_params": "",
                "missing_mask_shocks": "",
                "simulate_status": "",
                "simulate_seconds": "",
                "sim_shape": "",
                "flags_sum": "",
                "finite": "",
                "array_path": "",
                "error": extract_error or "extract returned None",
                "nonclaim": "candidate extraction blocker; no Figure I.9 counterfactual route",
            }
        )
        return {
            "status_rows": status_rows,
            "effect_rows": effect_rows,
            "decomp_status_rows": [],
            "decomp_effect_rows": [],
            "elapsed_seconds": round(time.time() - started, 6),
        }

    for spec in counterfactual_specs(names, vec):
        sim_started = time.time()
        mask_id = str(spec["mask_id"])
        try:
            sim_pars = np.asarray(spec["pars"], dtype=float).reshape(1, -1)
            if spec["shocks_to_zero"]:
                mask, missing_mask_shocks = make_mask(mod, spec["shocks_to_zero"])
                sim, _lk, flags = mod.simulate(
                    source=epsd,
                    mask=mask,
                    pars=sim_pars,
                    verbose=False,
                    debug=True,
                    linear=False,
                )
            else:
                missing_mask_shocks = []
                sim, _lk, flags = mod.simulate(
                    source=epsd,
                    pars=sim_pars,
                    verbose=False,
                    debug=True,
                    linear=False,
                )
            arr = np.asarray(sim, dtype=float)
            flags_arr = np.asarray(flags)
            finite = bool(np.isfinite(arr).all())
            array_path = RUN / f"d444_pass11_i_{candidate}_{mask_id}.npz"
            save_sim_array(array_path, arr, flags_arr, candidate, mask_id, spec["shocks_to_zero"], spec["zeroed_params"])
            sims[mask_id] = arr
            simulate_status = "simulate_ok" if finite else "simulate_nonfinite"
            sim_error = ""
            sim_shape = "x".join(str(x) for x in arr.shape)
            flags_sum = int(flags_arr.sum()) if flags_arr.size else 0
            array_path_str = rel(array_path)
        except Exception as exc:  # noqa: BLE001
            arr = np.asarray([])
            finite = ""
            missing_mask_shocks = []
            array_path = Path("")
            simulate_status = "simulate_error"
            sim_error = f"{type(exc).__name__}: {exc} | {' | '.join(traceback.format_exc().splitlines()[-8:])}"
            sim_shape = ""
            flags_sum = ""
            array_path_str = ""
        status_rows.append(
            {
                "candidate": candidate,
                "candidate_source": candidate_row["source"],
                "surface_note": candidate_row["surface_note"],
                "sig_qe_k": sig_qe_k,
                "phi_qeb": phi_qeb,
                "phi_qek": phi_qek,
                "lprob": comp.get("lprob"),
                "extract_status": extract_status,
                "extract_seconds": round(extract_seconds, 6),
                "resid_shape": resid_shape,
                "mask_id": mask_id,
                "mask_role": spec["mask_role"],
                "literal_target": spec["literal_target"],
                "zeroed_shocks": ",".join(spec["shocks_to_zero"]),
                "zeroed_params": ",".join(spec["zeroed_params"]),
                "missing_zeroed_params": ",".join(spec["missing_zeroed_params"]),
                "missing_mask_shocks": ",".join(missing_mask_shocks),
                "simulate_status": simulate_status,
                "simulate_seconds": round(time.time() - sim_started, 6),
                "sim_shape": sim_shape,
                "flags_sum": flags_sum,
                "finite": finite,
                "array_path": array_path_str,
                "error": sim_error,
                "nonclaim": "candidate one-draw extracted-shock counterfactual; not Figure I.9 posterior-draw replication",
            }
        )
    baseline = sims.get("baseline")
    if baseline is not None:
        for row in status_rows:
            if row.get("mask_id") in {"", "baseline"} or not row.get("array_path"):
                continue
            mask_id = str(row["mask_id"])
            if mask_id in sims:
                effect_rows.extend(effect_rows_for(mod, candidate, mask_id, baseline, sims[mask_id], Path(str(row["array_path"]))))

    decomp_status_rows: list[dict[str, Any]] = []
    decomp_effect_rows: list[dict[str, Any]] = []
    decomp_started = time.time()
    decomp_attempt_errors: list[str] = []
    decomp_method = ""
    try:
        try:
            hd, means = mod.nhd(epsd, linear=False)
            decomp_status = "nhd_nonlinear_ok"
            decomp_method = "nonlinear"
        except Exception as exc:  # noqa: BLE001
            decomp_attempt_errors.append(f"nonlinear {type(exc).__name__}: {exc}")
            hd, means = mod.nhd(epsd, linear=True)
            decomp_status = "nhd_nonlinear_error_linear_proxy_ok"
            decomp_method = "linear_proxy"
        array_path = RUN / f"d444_pass11_i_{candidate}_nhd_decomposition.npz"
        shock_names = [str(x) for x in getattr(mod, "shocks", [])]
        arrays = {}
        for idx, frame in enumerate(hd):
            for var in DECOMP_VARIABLES:
                if var in frame.columns:
                    arrays[f"hd_{idx}_{shock_names[idx]}_{var}"] = np.asarray(frame[var], dtype=float)
        for var in DECOMP_VARIABLES:
            if var in means.columns:
                arrays[f"means_{var}"] = np.asarray(means[var], dtype=float)
        np.savez_compressed(
            array_path,
            shock_names=np.asarray(shock_names, dtype=object),
            candidate=np.asarray([candidate], dtype=object),
            **arrays,
        )
        decomp_effect_rows.extend(decomposition_rows_for(mod, candidate, hd, means, array_path))
        decomp_error = ""
        decomp_finite = bool(all(row.get("finite") in {True, "True"} for row in decomp_effect_rows if row.get("available") in {True, "True"}))
        decomp_array_path = rel(array_path)
    except Exception as exc:  # noqa: BLE001
        shock_names = [str(x) for x in getattr(mod, "shocks", [])]
        decomp_status = "nhd_error"
        decomp_error = "; ".join(decomp_attempt_errors + [f"{type(exc).__name__}: {exc}"]) + f" | {' | '.join(traceback.format_exc().splitlines()[-8:])}"
        decomp_finite = ""
        decomp_array_path = ""
    decomp_status_rows.append(
        {
            "candidate": candidate,
            "candidate_source": candidate_row["source"],
            "surface_note": candidate_row["surface_note"],
            "sig_qe_k": sig_qe_k,
            "lprob": comp.get("lprob"),
            "extract_status": extract_status,
            "resid_shape": resid_shape,
            "nhd_status": decomp_status,
            "nhd_method": decomp_method,
            "nhd_seconds": round(time.time() - decomp_started, 6),
            "n_shocks": len(shock_names),
            "shock_groups": "QE shocks;Taylor-rule shock;All other structural shocks",
            "variables": ",".join(DECOMP_VARIABLES),
            "finite": decomp_finite,
            "array_path": decomp_array_path,
            "error": decomp_error,
            "nonclaim": "candidate one-draw historical decomposition; not Figure I.10 posterior mean over 2000 simulations",
        }
    )
    return {
        "status_rows": status_rows,
        "effect_rows": effect_rows,
        "decomp_status_rows": decomp_status_rows,
        "decomp_effect_rows": decomp_effect_rows,
        "elapsed_seconds": round(time.time() - started, 6),
    }


def make_counterfactual_figure(effect_rows: list[dict[str, Any]]) -> bool:
    rows = [
        row
        for row in effect_rows
        if row.get("window") == "figure_window_2004q4_forward"
        and row.get("mask_id") == "figure_i9_literal_no_qe_shocks_and_rules"
        and row.get("variable") in {"y", "c", "i", "Pi", "eps_qe_b_GDP", "eps_qe_k_GDP"}
        and row.get("available") in {True, "True"}
    ]
    if not rows:
        return False
    candidates = []
    for row in rows:
        cand = str(row["candidate"])
        if cand not in candidates:
            candidates.append(cand)
    variables = ["y", "c", "i", "Pi", "eps_qe_b_GDP", "eps_qe_k_GDP"]
    fig, axes = plt.subplots(len(candidates), 1, figsize=(8.8, max(3.4, 2.2 * len(candidates))), squeeze=False)
    for ax, cand in zip(axes.flat, candidates):
        vals = []
        for var in variables:
            match = next((row for row in rows if row["candidate"] == cand and row["variable"] == var), None)
            vals.append(float(match["max_abs_effect"]) if match and match.get("max_abs_effect") != "" else np.nan)
        ax.bar(variables, vals, color="#4f8f79")
        ax.set_title(cand.replace("_", " "))
        ax.set_ylabel("max abs effect")
        ax.tick_params(axis="x", rotation=25)
    fig.suptitle("Appendix I candidate Figure I.9 literal no-QE effects")
    fig.text(
        0.01,
        0.01,
        "One extracted-shock candidate path per surface; not the published 1978/2000 posterior-draw Figure I.9 object.",
        fontsize=8,
    )
    FIG.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(COUNTERFACTUAL_FIG, dpi=180)
    plt.close()
    return True


def make_decomposition_figure(decomp_rows: list[dict[str, Any]]) -> bool:
    rows = [
        row
        for row in decomp_rows
        if row.get("asset_purchase_variable") in {"eps_qe_b_GDP", "eps_qe_k_GDP"}
        and row.get("available") in {True, "True"}
    ]
    if not rows:
        return False
    candidates = []
    for row in rows:
        cand = str(row["candidate"])
        if cand not in candidates:
            candidates.append(cand)
    groups = ["QE shocks", "Taylor-rule shock", "All other structural shocks"]
    variables = ["eps_qe_b_GDP", "eps_qe_k_GDP"]
    fig, axes = plt.subplots(len(candidates), len(variables), figsize=(10.0, max(3.6, 2.4 * len(candidates))), squeeze=False)
    for r, cand in enumerate(candidates):
        for c, var in enumerate(variables):
            ax = axes[r, c]
            vals = []
            for group in groups:
                match = next(
                    (
                        row
                        for row in rows
                        if row["candidate"] == cand and row["asset_purchase_variable"] == var and row["shock_group"] == group
                    ),
                    None,
                )
                vals.append(float(match["max_abs_contribution"]) if match and match.get("max_abs_contribution") != "" else np.nan)
            ax.bar(groups, vals, color=["#b47b33", "#7c6ea8", "#4f8f79"])
            ax.set_title(f"{cand.replace('_', ' ')}: {var}")
            ax.set_ylabel("max abs contribution")
            ax.tick_params(axis="x", rotation=20)
    fig.suptitle("Appendix I candidate Figure I.10 decomposition groups")
    fig.text(
        0.01,
        0.01,
        "One extracted-shock candidate decomposition per surface; not the published 2000-draw Figure I.10 posterior mean.",
        fontsize=8,
    )
    FIG.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(DECOMPOSITION_FIG, dpi=180)
    plt.close()
    return True


def source_anchor_excerpt() -> str:
    try:
        text = APPENDIX_TEXT.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return "source excerpt unavailable"
    lines = text.splitlines()
    out = []
    for idx, line in enumerate(lines):
        if "Figure I.9: Counterfactual simulations" in line:
            out.extend(lines[idx : min(idx + 8, len(lines))])
        if "Figure I.10: Historical decomposition" in line:
            out.extend(lines[idx : min(idx + 8, len(lines))])
    return " / ".join(part.strip() for part in out if part.strip())[:1200]


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    FIG.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", "/tmp/d444_p11_mpl")
    os.environ.setdefault("NUMBA_CACHE_DIR", "/tmp/d444_p11_numba")
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)

    d309 = load_module(D309_SCRIPT, "d444_p11_d309")
    d309.RUN = RUN
    mod, loaded = d309.setup_model(seed_for(d309))
    disable_pool(mod)
    names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())

    all_status_rows: list[dict[str, Any]] = []
    all_effect_rows: list[dict[str, Any]] = []
    all_decomp_status_rows: list[dict[str, Any]] = []
    all_decomp_effect_rows: list[dict[str, Any]] = []
    candidate_payloads: list[dict[str, Any]] = []
    for candidate_row in candidate_vectors(names):
        payload = run_candidate(mod, d309, names, candidate_row)
        all_status_rows.extend(payload["status_rows"])
        all_effect_rows.extend(payload["effect_rows"])
        all_decomp_status_rows.extend(payload["decomp_status_rows"])
        all_decomp_effect_rows.extend(payload["decomp_effect_rows"])
        candidate_payloads.append(
            {
                "candidate": candidate_row["candidate"],
                "elapsed_seconds": payload["elapsed_seconds"],
                "counterfactual_rows": len(payload["status_rows"]),
                "effect_rows": len(payload["effect_rows"]),
                "decomposition_rows": len(payload["decomp_effect_rows"]),
            }
        )

    cf_fields = [
        "candidate",
        "candidate_source",
        "surface_note",
        "sig_qe_k",
        "phi_qeb",
        "phi_qek",
        "lprob",
        "extract_status",
        "extract_seconds",
        "resid_shape",
        "mask_id",
        "mask_role",
        "literal_target",
        "zeroed_shocks",
        "zeroed_params",
        "missing_zeroed_params",
        "missing_mask_shocks",
        "simulate_status",
        "simulate_seconds",
        "sim_shape",
        "flags_sum",
        "finite",
        "array_path",
        "error",
        "nonclaim",
    ]
    effect_fields = [
        "candidate",
        "mask_id",
        "window",
        "variable",
        "effect_definition",
        "available",
        "finite",
        "mean_effect",
        "min_effect",
        "max_effect",
        "last_effect",
        "cumulative_effect",
        "max_abs_effect",
        "array_path",
        "reason",
        "nonclaim",
    ]
    decomp_status_fields = [
        "candidate",
        "candidate_source",
        "surface_note",
        "sig_qe_k",
        "lprob",
        "extract_status",
        "resid_shape",
        "nhd_status",
        "nhd_method",
        "nhd_seconds",
        "n_shocks",
        "shock_groups",
        "variables",
        "finite",
        "array_path",
        "error",
        "nonclaim",
    ]
    decomp_effect_fields = [
        "candidate",
        "asset_purchase_variable",
        "shock_group",
        "available",
        "finite",
        "mean_contribution",
        "min_contribution",
        "max_contribution",
        "last_contribution",
        "cumulative_contribution",
        "max_abs_contribution",
        "array_path",
        "reason",
        "nonclaim",
    ]
    write_tsv(COUNTERFACTUAL_STATUS_TSV, all_status_rows, cf_fields)
    write_tsv(COUNTERFACTUAL_EFFECTS_TSV, all_effect_rows, effect_fields)
    write_tsv(DECOMPOSITION_STATUS_TSV, all_decomp_status_rows, decomp_status_fields)
    write_tsv(DECOMPOSITION_EFFECTS_TSV, all_decomp_effect_rows, decomp_effect_fields)

    literal_ok = [
        row
        for row in all_status_rows
        if row.get("mask_id") == "figure_i9_literal_no_qe_shocks_and_rules"
        and row.get("simulate_status") == "simulate_ok"
        and row.get("finite") is True
    ]
    decomp_ok = [
        row
        for row in all_decomp_status_rows
        if str(row.get("nhd_status", "")).endswith("_ok")
    ]
    decomp_nonlinear_ok = [
        row
        for row in all_decomp_status_rows
        if row.get("nhd_status") == "nhd_nonlinear_ok"
    ]
    cf_fig_ok = make_counterfactual_figure(all_effect_rows)
    decomp_fig_ok = make_decomposition_figure(all_decomp_effect_rows)

    if literal_ok and decomp_nonlinear_ok:
        node_status = "candidate_output"
        next_action = "Appendix I I6 now has bounded candidate Figure I.9-style no-QE paths and nonlinear Figure I.10-style decomposition groups; integrate as candidate evidence with posterior-draw nonclaims."
    elif literal_ok and decomp_ok:
        node_status = "candidate_output"
        next_action = "Appendix I I6 now has bounded candidate Figure I.9-style no-QE paths and linear-proxy Figure I.10-style decomposition groups; preserve the nonlinear decomposition blocker explicitly."
    elif literal_ok or decomp_ok:
        node_status = "candidate_output"
        next_action = "Appendix I I6 is partially recoverable; report the candidate route and preserve the exact missing counterfactual/decomposition contract."
    else:
        node_status = "concrete_no_go"
        next_action = "Appendix I I6 remains blocked because neither literal no-QE simulation nor nhd decomposition can run from the recoverable candidate extracted-shock object."

    node_rows = [
        {
            "node": "I6_appendix_i_no_qe_counterfactual_and_decomposition_route",
            "lane": "I",
            "status": node_status,
            "evidence": f"{rel(COUNTERFACTUAL_STATUS_TSV)}; {rel(DECOMPOSITION_STATUS_TSV)}",
            "next_action": next_action,
            "nonclaim": "not Appendix I posterior-draw Figure I.9/I.10 replication, not paper-error proof, not overall BGS completion",
        }
    ]
    write_tsv(NODE_STATUS_TSV, node_rows, ["node", "lane", "status", "evidence", "next_action", "nonclaim"])

    result = {
        "verdict": "D444_PASS11_APPENDIX_I_COUNTERFACTUAL_DECOMPOSITION_PROBE",
        "node_status": node_status,
        "git_commit": git_commit(),
        "python": sys.executable,
        "platform": platform.platform(),
        "elapsed_seconds": round(time.time() - started, 6),
        "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else "",
        "source_anchor_excerpt": source_anchor_excerpt(),
        "candidate_payloads": candidate_payloads,
        "literal_no_qe_candidate_count": len(literal_ok),
        "decomposition_candidate_count": len(decomp_ok),
        "counterfactual_figure": rel(COUNTERFACTUAL_FIG) if cf_fig_ok else "",
        "decomposition_figure": rel(DECOMPOSITION_FIG) if decomp_fig_ok else "",
        "node_status_rows": node_rows,
        "nonclaims": [
            "not_exact_appendix_i_replication",
            "not_posterior_draw_mean",
            "not_1978_of_2000_simulation_figure_i9",
            "not_2000_draw_figure_i10",
            "not_paper_error",
            "not_goal_complete",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")

    NODE_CARD.write_text(
        "\n".join(
            [
                "# D444 Node I6: Appendix I Counterfactual And Decomposition Route",
                "",
                f"Verdict: `{node_status}`",
                "",
                "Figure I.9 source target: all QE shocks and the QE-rule coefficients are set to zero.",
                "Figure I.10 source target: endogenous asset purchases are decomposed into QE shocks,",
                "the Taylor-rule shock, and all other structural shocks.",
                "",
                f"Counterfactual status table: `{rel(COUNTERFACTUAL_STATUS_TSV)}`",
                f"Counterfactual effects table: `{rel(COUNTERFACTUAL_EFFECTS_TSV)}`",
                f"Decomposition status table: `{rel(DECOMPOSITION_STATUS_TSV)}`",
                f"Decomposition effects table: `{rel(DECOMPOSITION_EFFECTS_TSV)}`",
                f"Counterfactual figure: `{rel(COUNTERFACTUAL_FIG) if cf_fig_ok else 'not generated'}`",
                f"Decomposition figure: `{rel(DECOMPOSITION_FIG) if decomp_fig_ok else 'not generated'}`",
                "",
                f"Interpretation: {next_action}",
                "",
                "Nonclaims:",
                "- no exact Appendix I Figure I.9 or Figure I.10 replication",
                "- no posterior-draw mean or credible set",
                "- no paper-error accusation",
                "- no overall BGS completion claim",
                "",
            ]
        ),
        encoding="utf-8",
    )

    manifest_paths = [
        Path(__file__),
        RESULT_JSON,
        COUNTERFACTUAL_STATUS_TSV,
        COUNTERFACTUAL_EFFECTS_TSV,
        DECOMPOSITION_STATUS_TSV,
        DECOMPOSITION_EFFECTS_TSV,
        NODE_STATUS_TSV,
        NODE_CARD,
        COUNTERFACTUAL_FIG,
        DECOMPOSITION_FIG,
        D309_SCRIPT,
        D433_CANDIDATE,
        D434_CANDIDATE,
        APPENDIX_TEXT,
    ]
    manifest_paths.extend(Path(str(row["array_path"])) for row in all_status_rows if row.get("array_path"))
    manifest_paths.extend(Path(str(row["array_path"])) for row in all_decomp_status_rows if row.get("array_path"))
    write_tsv(
        MANIFEST_TSV,
        [
            {"artifact": rel(path), "sha256": sha256(path), "bytes": path.stat().st_size}
            for path in manifest_paths
            if path.exists() and path.is_file()
        ],
        ["artifact", "sha256", "bytes"],
    )
    with HEARTBEAT.open("a", encoding="utf-8") as handle:
        handle.write(
            f"""

## 2026-07-06 Pass 11

- Ran Appendix I no-QE counterfactual and endogenous-purchase decomposition probe.
- Node I6 status: `{node_status}`.
- Literal Figure I.9-style finite candidate count: `{len(literal_ok)}`.
- Figure I.10-style decomposition candidate count: `{len(decomp_ok)}`.
- Evidence: `{rel(COUNTERFACTUAL_STATUS_TSV)}`, `{rel(COUNTERFACTUAL_EFFECTS_TSV)}`,
  `{rel(DECOMPOSITION_STATUS_TSV)}`, and `{rel(DECOMPOSITION_EFFECTS_TSV)}`.
- Goal status: still active until frontier/report/PDF/no-overclaim audit are refreshed.
"""
        )
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
