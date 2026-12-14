#!/usr/bin/env python3
"""D444 pass 7: Appendix I scale and K/L counterfactual proxy probes.

This pass expands three live D444 nodes without pretending exact replication:

* I5: compare Appendix I `sig_qe_k` source-interval and best-outside values
  against the author IRF scaling convention, where the shock is chosen so the
  QE process peaks at the empirical maximum.
* K3/L3: attempt candidate-object shock extraction and author-style cumulative
  no-QE masks. If extraction succeeds, save candidate proxy counterfactuals. If
  it fails, record the exact state contract that blocks same-style replication.

The outputs are candidate mechanics/proxy artifacts only, not posterior
replication, published figure replication, or paper-error evidence.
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


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
OUT = PKG / "local_outputs"
NODE_DIR = PKG / "node_cards"
HEARTBEAT = PKG / "d444_heartbeat_ledger.md"

D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D404_SCRIPT = BASE / "bgs_d404_appendix_l_source_preferred_mode_readiness_2026_07_04/run/d404_appendix_l_source_preferred_mode_readiness.py"
D370_DRAWS = BASE / "bgs_d370_appendix_k_block_sampler_preflight_2026_07_03/local_outputs/appendix_k_d370_block_sampler_draws.npz"
D415_CANDIDATE = BASE / "bgs_d415_appendix_l_boundary_plateau_classifier_2026_07_04/local_outputs/d415_appendix_l_candidate.json"
D419_YAML_DIR = BASE / "bgs_d419_appendix_l_contract_sensitivity_followup_2026_07_04/local_inputs"
D419_DATA = D419_YAML_DIR / "BGS_est_data_d419.csv"
D433_CANDIDATE = BASE / "bgs_d433_appendix_i_qe_anchor_directed_refinement_2026_07_05/local_outputs/appendix_i_qe_anchor_d433_candidate.json"
D434_CANDIDATE = BASE / "bgs_d434_appendix_i_sigqek_source_boundary_2026_07_05/local_outputs/appendix_i_sigqek_d434_candidate.json"

RESULT_JSON = RUN / "d444_pass7_i_k_l_scale_counterfactual_result.json"
I_SCALE_TSV = RUN / "d444_pass7_appendix_i_scale_probe.tsv"
COUNTERFACTUAL_TSV = RUN / "d444_pass7_k_l_counterfactual_proxy.tsv"
PLOT_VARIABLE_TSV = RUN / "d444_pass7_k_l_counterfactual_plot_variables.tsv"
NODE_STATUS_TSV = RUN / "d444_pass7_node_status.tsv"
MANIFEST_TSV = RUN / "d444_pass7_artifact_manifest.tsv"
NODE_CARD = NODE_DIR / "d444_node_pass7_i_k_l_scale_counterfactual.md"
LANE_DIR = RUN / "d444_pass7_lane_results"

PLOT_VARIABLES = ["y", "c", "i", "excess_return_b", "Pi", "excessreturnkb", "lev", "qe_all"]
I_SIG_VALUES = [
    ("source_interval_edge", 0.162),
    ("d433_current", 0.15936270591999993),
    ("pass6_best_outside", 0.26),
]
I_SHOCKS = ["e_qe_k", "e_qe_b"]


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
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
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


def seed_for(d309: Any, seed_name: str) -> dict[str, Any]:
    for seed in d309.SEEDS:
        if seed["seed"] == seed_name:
            return seed
    raise KeyError(seed_name)


def safe_vix(mod: Any, var: str) -> int | None:
    try:
        return int(mod.vix(var))
    except Exception:
        return None


def safe_data_peak(mod: Any, observable: str) -> float:
    try:
        vals = np.asarray(mod.data[observable], dtype=float)
        finite = vals[np.isfinite(vals)]
        return float(np.max(np.abs(finite))) if finite.size else math.nan
    except Exception:
        return math.nan


def disable_pool(mod: Any) -> None:
    """Force pydsge's mapper to use local map for fragile extraction probes."""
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


def ar2_peak_denominator(r1: float, r2: float, horizon: int = 80) -> tuple[float, int, str]:
    """Replicate the author IRF script's peak-normalization idea robustly."""
    try:
        if r1 > 0 and r2 > 0 and r1 != r2 and r1 != 1 and r2 != 1:
            smax = math.log(math.log(r2) / math.log(r1)) / math.log(r1 / r2)
            xmax = (r1**smax - r2**smax) / (r1 - r2)
            if math.isfinite(xmax) and abs(xmax) > 1e-12:
                return float(abs(xmax)), int(round(smax)), "author_continuous_formula"
    except Exception:
        pass
    seq = []
    for t in range(horizon):
        if abs(r1 - r2) > 1e-12:
            seq.append((r1**t - r2**t) / (r1 - r2))
        else:
            seq.append(t * (r1 ** max(t - 1, 0)))
    arr = np.asarray(seq, dtype=float)
    idx = int(np.nanargmax(np.abs(arr))) if arr.size else 0
    denom = float(abs(arr[idx])) if arr.size else math.nan
    return denom, idx, "discrete_fallback"


def appendix_i_scale_probe() -> list[dict[str, Any]]:
    d309 = load_module(D309_SCRIPT, "d444_p7_d309_i")
    d309.RUN = RUN
    mod, loaded = d309.setup_model(seed_for(d309, "appendix_i_endogenous_qe_source_seed"))
    disable_pool(mod)
    names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
    cand_names, base_vec = load_candidate(D433_CANDIDATE)
    if names != cand_names:
        raise RuntimeError("Appendix I candidate name order mismatch")
    rows: list[dict[str, Any]] = []
    root_pairs = {
        "e_qe_k": ("rootk1", "rootk2", "CB_Loans"),
        "e_qe_b": ("rootb1", "rootb2", "CB_Bonds_10Y"),
    }
    for tag, sig_value in I_SIG_VALUES:
        vec = base_vec.copy()
        if "sig_qe_k" in names:
            vec[names.index("sig_qe_k")] = sig_value
        comp = d309.evaluate_components(mod, vec)
        for shock in I_SHOCKS:
            root1_name, root2_name, obs_name = root_pairs[shock]
            r1 = float(vec[names.index(root1_name)]) if root1_name in names else math.nan
            r2 = float(vec[names.index(root2_name)]) if root2_name in names else math.nan
            denom, peak_period, denom_method = ar2_peak_denominator(r1, r2)
            data_peak = safe_data_peak(mod, obs_name)
            author_scaled_shock = data_peak / denom if math.isfinite(data_peak) and math.isfinite(denom) and denom > 0 else math.nan
            raw_sig_shock = sig_value if shock == "e_qe_k" else float(vec[names.index("sig_qe_b")]) if "sig_qe_b" in names else math.nan
            for scale_tag, shock_size in [("raw_sigma_shock", raw_sig_shock), ("author_peak_scaled_shock", author_scaled_shock)]:
                try:
                    irf = mod.irfs((shock, float(shock_size), 0), vec, T=40, linear=True, verbose=False)[0]
                    arr = np.asarray(irf.to_numpy(), dtype=float)
                    columns = [str(col) for col in getattr(irf, "columns", [])]
                    qidx = safe_vix(mod, "eps_qe_k_GDP" if shock == "e_qe_k" else "eps_qe_b_GDP")
                    yidx = safe_vix(mod, "y")
                    peak_qe = finite_float(np.nanmax(np.abs(arr[:, qidx]))) if qidx is not None and qidx < arr.shape[1] else ""
                    peak_y = finite_float(np.nanmax(np.abs(arr[:, yidx]))) if yidx is not None and yidx < arr.shape[1] else ""
                    array_path = RUN / f"d444_pass7_i_{tag}_{shock}_{scale_tag}.npz"
                    np.savez_compressed(
                        array_path,
                        irf=arr,
                        columns=np.asarray(columns, dtype=object),
                        parameter_tag=np.asarray([tag], dtype=object),
                        shock=np.asarray([shock], dtype=object),
                        scale_tag=np.asarray([scale_tag], dtype=object),
                    )
                    status = "appendix_i_scale_irf_generated" if np.isfinite(arr).all() else "appendix_i_scale_irf_nonfinite"
                    error = ""
                except Exception as exc:  # noqa: BLE001
                    array_path = Path("")
                    peak_qe = ""
                    peak_y = ""
                    status = "appendix_i_scale_irf_blocked"
                    error = f"{type(exc).__name__}: {exc}"
                rows.append(
                    {
                        "parameter_tag": tag,
                        "sig_qe_k": sig_value,
                        "shock": shock,
                        "scale_tag": scale_tag,
                        "shock_size": shock_size,
                        "data_peak_observable": obs_name,
                        "data_peak": data_peak,
                        "root1": r1,
                        "root2": r2,
                        "peak_denominator": denom,
                        "peak_period": peak_period,
                        "denominator_method": denom_method,
                        "lprob": comp.get("lprob"),
                        "llike": comp.get("llike"),
                        "lprior": comp.get("lprior"),
                        "status": status,
                        "peak_qe_process": peak_qe,
                        "peak_y": peak_y,
                        "array_path": rel(array_path) if str(array_path) else "",
                        "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else "",
                        "error": error,
                        "nonclaim": "Appendix I scale/IRF mechanics only; not posterior or Figure I.9-I.10 replication",
                    }
                )
    return rows


def load_k_candidate() -> tuple[list[str], np.ndarray]:
    data = np.load(D370_DRAWS, allow_pickle=True)
    names = [str(x) for x in data["parameter_names"]]
    draws = np.asarray(data["draws"], dtype=float)
    vec = np.median(draws.reshape(-1, draws.shape[-1]), axis=0)
    return names, vec


def load_l_candidate() -> tuple[list[str], np.ndarray]:
    return load_candidate(D415_CANDIDATE)


def setup_k() -> tuple[Any, np.ndarray, str]:
    d309 = load_module(D309_SCRIPT, "d444_p7_d309_k")
    d309.RUN = RUN
    mod, _loaded = d309.setup_model(seed_for(d309, "appendix_k_extended_1983q1_2019q4"))
    disable_pool(mod)
    names, vec = load_k_candidate()
    prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
    if prior_names != names:
        raise RuntimeError(f"K name mismatch: prior={len(prior_names)} candidate={len(names)}")
    return mod, vec, "appendix_k_d370_median_mechanics_vector"


def setup_l(variant: str = "scale_0050") -> tuple[Any, np.ndarray, str]:
    d404 = load_module(D404_SCRIPT, f"d444_p7_d404_l_{variant}")
    yaml_path = D419_YAML_DIR / f"d419_{variant}.yaml"
    mod, _loaded, _obs_cov = d404.setup_model(yaml_path, D419_DATA)
    disable_pool(mod)
    names, vec = load_l_candidate()
    prior_names = [str(x) for x in getattr(mod, "prior_names", [])]
    if prior_names and prior_names != names:
        raise RuntimeError(f"L name mismatch: prior={len(prior_names)} candidate={len(names)}")
    return mod, vec, f"appendix_l_{variant}_d415_candidate"


def official_masks(mod: Any, shock_names: list[str]) -> list[tuple[str, np.ndarray | None, str]]:
    out: list[tuple[str, np.ndarray | None, str]] = [("baseline", None, "none")]
    data_index = getattr(mod, "data").index
    try:
        start_2007q4 = int(data_index[:-1].slice_indexer("2007Q4", None).start or 0)
    except Exception:
        start_2007q4 = min(140, len(data_index[:-1]))
    shock_to_idx = {name: idx for idx, name in enumerate(shock_names)}

    def make_mask(changes: list[tuple[str, int]]) -> tuple[np.ndarray, str]:
        mask = np.full((len(data_index) - 1, len(shock_names)), np.nan)
        missing = []
        for shock, start in changes:
            idx = shock_to_idx.get(shock)
            if idx is None:
                missing.append(shock)
            else:
                mask[start:, idx] = 0.0
        return mask, ",".join(missing)

    m1, miss1 = make_mask([("e_r", start_2007q4)])
    out.append(("official_no_e_r_from_2007q4", m1, miss1))
    m2, miss2 = make_mask([("e_cbl", 0)])
    out.append(("official_no_cbl", m2, miss2))
    m3, miss3 = make_mask([("e_cbl", 0), ("e_qe_b", 0)])
    out.append(("official_no_cbl_no_qe_b", m3, miss3))
    m4, miss4 = make_mask([("e_cbl", 0), ("e_qe_b", 0), ("e_qe_k", 0)])
    out.append(("official_no_cbl_no_qe_b_no_qe_k", m4, miss4))
    return out


def plot_var_rows(mod: Any, sim: np.ndarray | None, lane: str, object_name: str, mask_name: str, array_path: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for var in PLOT_VARIABLES:
        try:
            if sim is None:
                raise RuntimeError("no simulation")
            idx = int(mod.vix(var))
            series = np.asarray(sim)[..., idx]
            finite = bool(np.isfinite(series).all())
            finite_vals = series[np.isfinite(series)]
            rows.append(
                {
                    "lane": lane,
                    "object": object_name,
                    "mask": mask_name,
                    "variable": var,
                    "available": True,
                    "finite": finite,
                    "mean": finite_float(np.mean(finite_vals)) if finite_vals.size else "",
                    "min": finite_float(np.min(finite_vals)) if finite_vals.size else "",
                    "max": finite_float(np.max(finite_vals)) if finite_vals.size else "",
                    "array_path": array_path,
                    "reason": "",
                    "nonclaim": "candidate proxy plot variable only",
                }
            )
        except Exception as exc:  # noqa: BLE001
            rows.append(
                {
                    "lane": lane,
                    "object": object_name,
                    "mask": mask_name,
                    "variable": var,
                    "available": False,
                    "finite": False,
                    "mean": "",
                    "min": "",
                    "max": "",
                    "array_path": array_path,
                    "reason": f"{type(exc).__name__}: {exc}",
                    "nonclaim": "candidate proxy plot variable only",
                }
            )
    return rows


def extraction_and_counterfactual_probe(lane: str) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    started = time.time()
    rows: list[dict[str, Any]] = []
    var_rows: list[dict[str, Any]] = []
    try:
        if lane == "K":
            mod, vec, object_name = setup_k()
        elif lane == "L":
            mod, vec, object_name = setup_l("scale_0050")
        else:
            raise KeyError(lane)
        shock_names = [str(x) for x in getattr(mod, "shocks", [])]
        try:
            extract_started = time.time()
            epsd = mod.extract(sample=vec, nsamples=1, seed=4447, verbose=False, debug=True, accept_failure=True)
            disable_pool(mod)
            extract_status = "extract_ok"
            extract_error = ""
            extract_seconds = time.time() - extract_started
        except Exception as exc:  # noqa: BLE001
            epsd = None
            extract_status = "extract_error"
            extract_error = f"{type(exc).__name__}: {exc} | {' | '.join(traceback.format_exc().splitlines()[-8:])}"
            extract_seconds = time.time() - extract_started
        if epsd is None or any(value is None for value in (epsd.values() if isinstance(epsd, dict) else [])):
            rows.append(
                {
                    "lane": lane,
                    "object": object_name,
                    "mask": "",
                    "status": "candidate_extract_blocked",
                    "extract_status": extract_status,
                    "extract_seconds": round(extract_seconds, 6),
                    "simulate_status": "",
                    "sim_shape": "",
                    "flags_sum": "",
                    "finite": "",
                    "array_path": "",
                    "shock_names": ",".join(shock_names),
                    "error": extract_error or "extract returned None",
                    "seconds": round(time.time() - started, 6),
                    "nonclaim": "candidate extraction blocker; no counterfactual proxy",
                }
            )
            return rows, var_rows
        for mask_name, mask, missing in official_masks(mod, shock_names):
            try:
                sim_started = time.time()
                if mask is None:
                    sim, lk, flags = mod.simulate(epsd, verbose=False, debug=True)
                else:
                    sim, lk, flags = mod.simulate(source=epsd, mask=mask, verbose=False, debug=True)
                arr = np.asarray(sim, dtype=float)
                flags_arr = np.asarray(flags)
                finite = bool(np.isfinite(arr).all())
                array_path = RUN / f"d444_pass7_{lane}_{object_name}_{mask_name}.npz"
                np.savez_compressed(
                    array_path,
                    sim=arr,
                    flags=flags_arr,
                    shock_names=np.asarray(shock_names, dtype=object),
                    mask_name=np.asarray([mask_name], dtype=object),
                    object_name=np.asarray([object_name], dtype=object),
                    lane=np.asarray([lane], dtype=object),
                )
                simulate_status = "simulate_ok"
                error = ""
                sim_seconds = time.time() - sim_started
                arr_path_str = rel(array_path)
            except Exception as exc:  # noqa: BLE001
                arr = None
                flags_arr = np.asarray([])
                finite = ""
                arr_path_str = ""
                simulate_status = "simulate_error"
                error = f"{type(exc).__name__}: {exc} | {' | '.join(traceback.format_exc().splitlines()[-8:])}"
                sim_seconds = time.time() - sim_started
            rows.append(
                {
                    "lane": lane,
                    "object": object_name,
                    "mask": mask_name,
                    "status": "candidate_counterfactual_proxy_generated" if simulate_status == "simulate_ok" and finite else "candidate_counterfactual_proxy_blocked",
                    "extract_status": extract_status,
                    "extract_seconds": round(extract_seconds, 6),
                    "simulate_status": simulate_status,
                    "simulate_seconds": round(sim_seconds, 6),
                    "sim_shape": "x".join(str(x) for x in np.asarray(arr).shape) if arr is not None else "",
                    "flags_sum": int(flags_arr.sum()) if flags_arr.size else 0 if simulate_status == "simulate_ok" else "",
                    "finite": finite,
                    "array_path": arr_path_str,
                    "shock_names": ",".join(shock_names),
                    "missing_mask_shocks": missing,
                    "error": error,
                    "seconds": round(time.time() - started, 6),
                    "nonclaim": "candidate proxy from reconstructed parameters and extracted shocks; not author same-object counterfactual or published figure replication",
                }
            )
            var_rows.extend(plot_var_rows(mod, arr, lane, object_name, mask_name, arr_path_str))
    except Exception as exc:  # noqa: BLE001
        rows.append(
            {
                "lane": lane,
                "object": "",
                "mask": "",
                "status": "candidate_counterfactual_setup_blocked",
                "extract_status": "",
                "extract_seconds": "",
                "simulate_status": "",
                "simulate_seconds": "",
                "sim_shape": "",
                "flags_sum": "",
                "finite": "",
                "array_path": "",
                "shock_names": "",
                "missing_mask_shocks": "",
                "error": f"{type(exc).__name__}: {exc} | {' | '.join(traceback.format_exc().splitlines()[-8:])}",
                "seconds": round(time.time() - started, 6),
                "nonclaim": "setup blocker; no counterfactual proxy",
            }
        )
    return rows, var_rows


def make_node_status(i_rows: list[dict[str, Any]], cf_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    i_generated = [row for row in i_rows if row["status"] == "appendix_i_scale_irf_generated"]
    k_generated = [row for row in cf_rows if row["lane"] == "K" and row["status"] == "candidate_counterfactual_proxy_generated"]
    l_generated = [row for row in cf_rows if row["lane"] == "L" and row["status"] == "candidate_counterfactual_proxy_generated"]
    k_blocked = [row for row in cf_rows if row["lane"] == "K" and "blocked" in row["status"]]
    l_blocked = [row for row in cf_rows if row["lane"] == "L" and "blocked" in row["status"]]
    rows = [
        {
            "node": "I5_sig_qe_k_shock_unit_and_irf_scale",
            "lane": "I",
            "status": "candidate_output" if i_generated else "still_live_after_pass7",
            "evidence": rel(I_SCALE_TSV),
            "next_action": "Use author peak-scaled IRF convention to separate shock-standard-deviation posterior tension from Figure-style amplitude; do not call Table I.3 wrong without posterior-output route.",
            "nonclaim": "not Appendix I posterior or Figure I.9-I.10 replication",
        },
        {
            "node": "K3_ridge_irf_counterfactual_protocol",
            "lane": "K",
            "status": "candidate_output" if k_generated else "still_live_after_pass7",
            "evidence": rel(COUNTERFACTUAL_TSV),
            "next_action": f"{len(k_generated)} K candidate proxy counterfactual masks generated; {len(k_blocked)} blocked rows remain for extraction/simulation repair.",
            "nonclaim": "not Figure K.13 same-object replication",
        },
        {
            "node": "L3_borrower_counterfactual_template_adaptation",
            "lane": "L",
            "status": "candidate_output" if l_generated else "still_live_after_pass7",
            "evidence": rel(COUNTERFACTUAL_TSV),
            "next_action": f"{len(l_generated)} L candidate proxy counterfactual masks generated; {len(l_blocked)} blocked rows remain for extraction/simulation repair.",
            "nonclaim": "not Figures L.16-L.17 same-object replication",
        },
    ]
    return rows


def lane_result_json(lane: str) -> Path:
    return LANE_DIR / f"{lane.lower()}_result.json"


def lane_worker(lane: str) -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    LANE_DIR.mkdir(parents=True, exist_ok=True)
    if lane == "I":
        i_rows = appendix_i_scale_probe()
        payload = {
            "lane": lane,
            "status": "lane_ok",
            "elapsed_seconds": round(time.time() - started, 6),
            "i_rows": i_rows,
            "cf_rows": [],
            "var_rows": [],
            "nonclaim": "Appendix I scale worker only; not posterior or figure replication",
        }
    elif lane in {"K", "L"}:
        cf_rows, var_rows = extraction_and_counterfactual_probe(lane)
        payload = {
            "lane": lane,
            "status": "lane_ok",
            "elapsed_seconds": round(time.time() - started, 6),
            "i_rows": [],
            "cf_rows": cf_rows,
            "var_rows": var_rows,
            "nonclaim": f"Appendix {lane} candidate proxy worker only; not same-object figure replication",
        }
    else:
        payload = {
            "lane": lane,
            "status": "lane_error",
            "elapsed_seconds": round(time.time() - started, 6),
            "error": f"unknown lane {lane}",
            "i_rows": [],
            "cf_rows": [],
            "var_rows": [],
        }
    lane_result_json(lane).write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps({"lane": lane, "status": payload["status"], "elapsed_seconds": payload["elapsed_seconds"]}, sort_keys=True))
    return 0 if payload["status"] == "lane_ok" else 2


def run_lane_subprocess(lane: str) -> dict[str, Any]:
    started = time.time()
    env = os.environ.copy()
    env.setdefault("MPLCONFIGDIR", f"/tmp/d444_p7_{lane.lower()}_mpl")
    env.setdefault("NUMBA_CACHE_DIR", f"/tmp/d444_p7_{lane.lower()}_numba")
    Path(env["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(env["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)
    proc = subprocess.run(
        [sys.executable, str(Path(__file__)), "--lane-worker", lane],
        cwd=str(ROOT),
        env=env,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    result_path = lane_result_json(lane)
    payload: dict[str, Any]
    if result_path.exists():
        payload = json.loads(result_path.read_text(encoding="utf-8"))
    else:
        payload = {"lane": lane, "status": "lane_crashed_without_result", "i_rows": [], "cf_rows": [], "var_rows": []}
    payload["returncode"] = proc.returncode
    payload["subprocess_seconds"] = round(time.time() - started, 6)
    payload["stdout_tail"] = "\n".join(proc.stdout.splitlines()[-20:])
    payload["stderr_tail"] = "\n".join(proc.stderr.splitlines()[-40:])
    if proc.returncode != 0 and payload.get("status") == "lane_ok":
        payload["status"] = "lane_nonzero_after_result"
    if proc.returncode in {139, -11}:
        payload["status"] = "lane_segfault"
        if lane == "K":
            payload["cf_rows"] = [
                {
                    "lane": "K",
                    "object": "appendix_k_d370_median_mechanics_vector",
                    "mask": "",
                    "status": "candidate_counterfactual_extract_segfault",
                    "extract_status": f"process_exit_{proc.returncode}",
                    "extract_seconds": "",
                    "simulate_status": "",
                    "simulate_seconds": "",
                    "sim_shape": "",
                    "flags_sum": "",
                    "finite": "",
                    "array_path": "",
                    "shock_names": "",
                    "missing_mask_shocks": "",
                    "error": payload.get("stderr_tail", ""),
                    "seconds": payload["subprocess_seconds"],
                    "nonclaim": "segfault blocker in candidate extraction process; not scientific no-go until isolated further",
                }
            ]
        elif lane == "L":
            payload["cf_rows"] = [
                {
                    "lane": "L",
                    "object": "appendix_l_scale_0050_d415_candidate",
                    "mask": "",
                    "status": "candidate_counterfactual_extract_segfault",
                    "extract_status": f"process_exit_{proc.returncode}",
                    "extract_seconds": "",
                    "simulate_status": "",
                    "simulate_seconds": "",
                    "sim_shape": "",
                    "flags_sum": "",
                    "finite": "",
                    "array_path": "",
                    "shock_names": "",
                    "missing_mask_shocks": "",
                    "error": payload.get("stderr_tail", ""),
                    "seconds": payload["subprocess_seconds"],
                    "nonclaim": "segfault blocker in candidate extraction process; not scientific no-go until isolated further",
                }
            ]
    return payload


def marker_path(lane: str, stage: str) -> Path:
    return LANE_DIR / f"{lane.lower()}_{stage}.marker"


def write_marker(lane: str, stage: str, extra: dict[str, Any] | None = None) -> None:
    LANE_DIR.mkdir(parents=True, exist_ok=True)
    payload = {"lane": lane, "stage": stage, "time": time.time(), **(extra or {})}
    marker_path(lane, stage).write_text(json.dumps(payload, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


def microprobe_k() -> int:
    write_marker("K", "start")
    d309 = load_module(D309_SCRIPT, "d444_p7_micro_k_d309")
    d309.RUN = RUN
    write_marker("K", "d309_loaded")
    seed = seed_for(d309, "appendix_k_extended_1983q1_2019q4")
    d309.install_pydsge_shims()
    write_marker("K", "shims_installed")
    from pydsge import DSGE

    mod = DSGE.read(str(seed["yaml"]))
    write_marker("K", "yaml_read", {"yaml": rel(seed["yaml"])})
    data = d309.read_bgs_data(seed["data"])
    write_marker("K", "data_read", {"rows": int(data.shape[0])})
    zlb = float(mod.get_par("elb_level"))
    data = data.copy()
    data["FFR"] = np.maximum(data["FFR"], zlb)
    loaded = mod.load_data(data, start=seed["start"], end=seed["end"])
    write_marker("K", "data_loaded", {"rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else ""})
    mod.prep_estim(N=350, seed=0, verbose=False, linear=True, ncores=0)
    write_marker("K", "prep_estim_done", {"ndim": int(getattr(mod, "ndim", -1))})
    obs_cov = mod.create_obs_cov(1e-1)
    mod.filter.R = obs_cov
    disable_pool(mod)
    write_marker("K", "obs_cov_done")
    names, vec = load_k_candidate()
    write_marker("K", "candidate_loaded", {"n": len(names)})
    comp = d309.evaluate_components(mod, vec)
    write_marker("K", "components_done", comp)
    payload = {"lane": "K", "status": "microprobe_ok", "component": comp}
    lane_result_json("K_micro").write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps(payload, sort_keys=True, default=json_default))
    return 0


def microprobe_l() -> int:
    write_marker("L", "start")
    d404 = load_module(D404_SCRIPT, "d444_p7_micro_l_d404")
    write_marker("L", "d404_loaded")
    yaml_path = D419_YAML_DIR / "d419_scale_0050.yaml"
    d404.install_pydsge_shims()
    write_marker("L", "shims_installed")
    from pydsge import DSGE

    mod = DSGE.read(str(yaml_path))
    write_marker("L", "yaml_read", {"yaml": rel(yaml_path)})
    data = d404.read_bgs_data(D419_DATA)
    write_marker("L", "data_read", {"rows": int(data.shape[0])})
    zlb = float(mod.get_par("elb_level"))
    data = data.copy()
    data["FFR"] = np.maximum(data["FFR"], zlb)
    loaded = mod.load_data(data, start="1998Q1")
    write_marker("L", "data_loaded", {"rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else ""})
    mod.prep_estim(N=350, seed=0, verbose=False, linear=True, ncores=0)
    write_marker("L", "prep_estim_done", {"ndim": int(getattr(mod, "ndim", -1))})
    obs_cov = mod.create_obs_cov(1e-1)
    mod.filter.R = obs_cov
    disable_pool(mod)
    write_marker("L", "obs_cov_done")
    names, vec = load_l_candidate()
    write_marker("L", "candidate_loaded", {"n": len(names)})
    comp = d404.evaluate_components(mod, vec)
    write_marker("L", "components_done", comp)
    payload = {"lane": "L", "status": "microprobe_ok", "component": comp}
    lane_result_json("L_micro").write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps(payload, sort_keys=True, default=json_default))
    return 0


def extraction_microprobe(lane: str) -> int:
    write_marker(lane, "extract_probe_start")
    if lane == "K":
        mod, vec, object_name = setup_k()
    elif lane == "L":
        mod, vec, object_name = setup_l("scale_0050")
    else:
        raise KeyError(lane)
    disable_pool(mod)
    write_marker(lane, "extract_probe_setup_done", {"object": object_name, "n_shocks": len(getattr(mod, "shocks", []))})
    comp = {"lprob": "", "all_finite": ""}
    try:
        # One kernel evaluation warms the linear system and records whether the
        # candidate is at least finite before extraction.
        if lane == "K":
            d309 = load_module(D309_SCRIPT, "d444_p7_extract_k_d309")
            comp = d309.evaluate_components(mod, vec)
        else:
            d404 = load_module(D404_SCRIPT, "d444_p7_extract_l_d404")
            comp = d404.evaluate_components(mod, vec)
    except Exception as exc:  # noqa: BLE001
        comp = {"error": f"{type(exc).__name__}: {exc}", "all_finite": False}
    write_marker(lane, "extract_probe_component_done", comp)
    extract_started = time.time()
    epsd = mod.extract(sample=vec, nsamples=1, seed=44470, verbose=False, debug=True, accept_failure=True)
    disable_pool(mod)
    resid = epsd.get("resid") if isinstance(epsd, dict) else None
    resid_shape = list(np.asarray(resid).shape) if resid is not None else []
    write_marker(lane, "extract_probe_extract_done", {"seconds": round(time.time() - extract_started, 6), "resid_shape": resid_shape})
    payload = {
        "lane": lane,
        "status": "extract_probe_ok",
        "object": object_name,
        "component": comp,
        "resid_shape": resid_shape,
        "shocks": [str(x) for x in getattr(mod, "shocks", [])],
    }
    lane_result_json(f"{lane}_extract_micro").write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps(payload, sort_keys=True, default=json_default))
    return 0


def simulate_microprobe(lane: str) -> int:
    write_marker(lane, "simulate_probe_start")
    if lane == "K":
        mod, vec, object_name = setup_k()
    elif lane == "L":
        mod, vec, object_name = setup_l("scale_0050")
    else:
        raise KeyError(lane)
    disable_pool(mod)
    write_marker(lane, "simulate_probe_setup_done", {"object": object_name})
    epsd = mod.extract(sample=vec, nsamples=1, seed=44471, verbose=False, debug=True, accept_failure=True)
    disable_pool(mod)
    write_marker(lane, "simulate_probe_extract_done", {"resid_shape": list(np.asarray(epsd.get("resid")).shape)})
    rows: list[dict[str, Any]] = []
    shock_names = [str(x) for x in getattr(mod, "shocks", [])]
    for mask_name, mask, missing in official_masks(mod, shock_names):
        for linear in [True, False]:
            stage = f"simulate_{mask_name}_{'linear' if linear else 'nonlinear'}"
            write_marker(lane, f"{stage}_start", {"missing": missing})
            started = time.time()
            try:
                if mask is None:
                    sim, lk, flags = mod.simulate(epsd, verbose=False, debug=True, linear=linear)
                else:
                    sim, lk, flags = mod.simulate(source=epsd, mask=mask, verbose=False, debug=True, linear=linear)
                arr = np.asarray(sim, dtype=float)
                flags_arr = np.asarray(flags)
                finite = bool(np.isfinite(arr).all())
                array_path = RUN / f"d444_pass7_simprobe_{lane}_{object_name}_{mask_name}_{'linear' if linear else 'nonlinear'}.npz"
                np.savez_compressed(
                    array_path,
                    sim=arr,
                    flags=flags_arr,
                    shock_names=np.asarray(shock_names, dtype=object),
                    mask_name=np.asarray([mask_name], dtype=object),
                    lane=np.asarray([lane], dtype=object),
                    linear=np.asarray([linear], dtype=object),
                )
                row = {
                    "lane": lane,
                    "object": object_name,
                    "mask": mask_name,
                    "linear": linear,
                    "status": "simulate_probe_ok" if finite else "simulate_probe_nonfinite",
                    "seconds": round(time.time() - started, 6),
                    "sim_shape": "x".join(str(x) for x in arr.shape),
                    "flags_sum": int(flags_arr.sum()) if flags_arr.size else 0,
                    "finite": finite,
                    "array_path": rel(array_path),
                    "missing_mask_shocks": missing,
                    "error": "",
                    "nonclaim": "simulation microprobe only; not figure replication",
                }
                write_marker(lane, f"{stage}_done", row)
            except Exception as exc:  # noqa: BLE001
                row = {
                    "lane": lane,
                    "object": object_name,
                    "mask": mask_name,
                    "linear": linear,
                    "status": "simulate_probe_python_error",
                    "seconds": round(time.time() - started, 6),
                    "sim_shape": "",
                    "flags_sum": "",
                    "finite": "",
                    "array_path": "",
                    "missing_mask_shocks": missing,
                    "error": f"{type(exc).__name__}: {exc} | {' | '.join(traceback.format_exc().splitlines()[-8:])}",
                    "nonclaim": "simulation microprobe only; not figure replication",
                }
                write_marker(lane, f"{stage}_python_error", row)
            rows.append(row)
    payload = {
        "lane": lane,
        "status": "simulate_probe_complete",
        "object": object_name,
        "rows": rows,
        "status_counts": {status: sum(1 for row in rows if row["status"] == status) for status in sorted({row["status"] for row in rows})},
    }
    lane_result_json(f"{lane}_simulate_micro").write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps({"lane": lane, "status": payload["status"], "status_counts": payload["status_counts"]}, sort_keys=True, default=json_default))
    return 0


def write_node_card(result: dict[str, Any], status_rows: list[dict[str, Any]]) -> None:
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    NODE_CARD.write_text(
        "\n".join(
            [
                "# D444 Pass 7 Node Card: I/K/L Scale And Counterfactual Proxies",
                "",
                f"Verdict: `{result['verdict']}`",
                "",
                "This pass expands live Appendix I, K, and L nodes after D444 pass 6.",
                "Appendix I is treated as a shock-unit/posterior-output tension, not as a paper-error claim.",
                "Appendix K and L counterfactual outputs, when generated, are candidate proxies from reconstructed",
                "objects and candidate extracted shocks, not author same-object posterior outputs.",
                "",
                "Status rows:",
                *(
                    f"- `{row['node']}`: `{row['status']}`; next: {row['next_action']}"
                    for row in status_rows
                ),
                "",
                "Evidence:",
                f"- `{rel(I_SCALE_TSV)}`",
                f"- `{rel(COUNTERFACTUAL_TSV)}`",
                f"- `{rel(PLOT_VARIABLE_TSV)}`",
                "",
                "Nonclaims:",
                "- no exact Appendix I, K, or L same-object replication",
                "- no posterior convergence claim",
                "- no published figure replication",
                "- no paper-error claim",
                "- no D444 goal completion claim",
                "",
            ]
        ),
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", "/tmp/d444_p7_mpl")
    os.environ.setdefault("NUMBA_CACHE_DIR", "/tmp/d444_p7_numba")
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)

    if len(sys.argv) == 3 and sys.argv[1] == "--lane-worker":
        return lane_worker(sys.argv[2])
    if len(sys.argv) == 3 and sys.argv[1] == "--microprobe":
        if sys.argv[2] == "K":
            return microprobe_k()
        if sys.argv[2] == "L":
            return microprobe_l()
        raise SystemExit(f"unknown microprobe lane {sys.argv[2]}")
    if len(sys.argv) == 3 and sys.argv[1] == "--extract-microprobe":
        return extraction_microprobe(sys.argv[2])
    if len(sys.argv) == 3 and sys.argv[1] == "--simulate-microprobe":
        return simulate_microprobe(sys.argv[2])

    lane_payloads = [run_lane_subprocess(lane) for lane in ["I", "K", "L"]]
    i_rows = []
    cf_rows: list[dict[str, Any]] = []
    var_rows: list[dict[str, Any]] = []
    for payload in lane_payloads:
        i_rows.extend(payload.get("i_rows", []))
        cf_rows.extend(payload.get("cf_rows", []))
        var_rows.extend(payload.get("var_rows", []))
    status_rows = make_node_status(i_rows, cf_rows)

    write_tsv(
        I_SCALE_TSV,
        i_rows,
        [
            "parameter_tag",
            "sig_qe_k",
            "shock",
            "scale_tag",
            "shock_size",
            "data_peak_observable",
            "data_peak",
            "root1",
            "root2",
            "peak_denominator",
            "peak_period",
            "denominator_method",
            "lprob",
            "llike",
            "lprior",
            "status",
            "peak_qe_process",
            "peak_y",
            "array_path",
            "loaded_rows",
            "error",
            "nonclaim",
        ],
    )
    write_tsv(
        COUNTERFACTUAL_TSV,
        cf_rows,
        [
            "lane",
            "object",
            "mask",
            "status",
            "extract_status",
            "extract_seconds",
            "simulate_status",
            "simulate_seconds",
            "sim_shape",
            "flags_sum",
            "finite",
            "array_path",
            "shock_names",
            "missing_mask_shocks",
            "error",
            "seconds",
            "nonclaim",
        ],
    )
    write_tsv(
        PLOT_VARIABLE_TSV,
        var_rows,
        ["lane", "object", "mask", "variable", "available", "finite", "mean", "min", "max", "array_path", "reason", "nonclaim"],
    )
    write_tsv(NODE_STATUS_TSV, status_rows, ["node", "lane", "status", "evidence", "next_action", "nonclaim"])

    result = {
        "verdict": "D444_PASS7_I_K_L_SCALE_COUNTERFACTUAL_PROBE",
        "git_commit": git_commit(),
        "python": sys.executable,
        "platform": platform.platform(),
        "elapsed_seconds": round(time.time() - started, 6),
        "i_scale_rows": len(i_rows),
        "counterfactual_rows": len(cf_rows),
        "plot_variable_rows": len(var_rows),
        "counterfactual_status_counts": {status: sum(1 for row in cf_rows if row["status"] == status) for status in sorted({row["status"] for row in cf_rows})},
        "lane_payloads": lane_payloads,
        "node_status": status_rows,
        "nonclaims": [
            "not_exact_appendix_i_k_l_replication",
            "not_posterior_convergence",
            "not_published_figure_replication",
            "not_paper_error",
            "not_goal_complete",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    write_node_card(result, status_rows)

    manifest_paths = [
        Path(__file__),
        RESULT_JSON,
        I_SCALE_TSV,
        COUNTERFACTUAL_TSV,
        PLOT_VARIABLE_TSV,
        NODE_STATUS_TSV,
        NODE_CARD,
        D309_SCRIPT,
        D404_SCRIPT,
        D370_DRAWS,
        D415_CANDIDATE,
        D433_CANDIDATE,
        D434_CANDIDATE,
        *[lane_result_json(lane) for lane in ["I", "K", "L"]],
    ]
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

## 2026-07-06 Pass 7

- Ran Appendix I shock-unit / author peak-scaling probe and K/L candidate counterfactual extraction probe.
- Counterfactual status counts: `{result['counterfactual_status_counts']}`.
- Node status: `{[(row['node'], row['status']) for row in status_rows]}`.
- Evidence: `{rel(I_SCALE_TSV)}`, `{rel(COUNTERFACTUAL_TSV)}`, and `{rel(PLOT_VARIABLE_TSV)}`.
- Goal status: still active; this is candidate proxy evidence, not Appendix I/K/L same-object replication.
"""
        )
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
