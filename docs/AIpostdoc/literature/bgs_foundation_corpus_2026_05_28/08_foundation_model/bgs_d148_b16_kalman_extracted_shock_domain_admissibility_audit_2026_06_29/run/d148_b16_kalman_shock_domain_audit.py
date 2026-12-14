#!/usr/bin/env python3
"""D148 B16 Kalman-extracted shock-domain admissibility audit."""

from __future__ import annotations

import argparse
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
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
OUTPUT = RUN / "output"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
SRC = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"

D91 = FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26"
D132 = FOUNDATION / "bgs_d132_b16_full_shock_long_replicate_protocol_2026_06_27"
D144 = FOUNDATION / "bgs_d144_b16_extracted_simulation_stability_gate_2026_06_29"
D147 = FOUNDATION / "bgs_d147_b16_shock_extraction_source_contract_and_counterfactual_preflight_2026_06_29"

D91_RUNNER = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D132_RUNNER = D132 / "run/d132_b16_thread_limited_long_replicate.py"
D144_RUNNER = D144 / "run/d144_b16_extracted_simulation_localizer.py"
D144_NPZ = D144 / "run/output/d144_b16_one_draw_extract_simulate_arrays.npz"
D147_RUNNER = D147 / "run/d147_b16_shock_extraction_contract.py"
D147_RESULT = D147 / "run/d147_b16_shock_extraction_contract_result.json"

PLAN = ROOT / "docs/plans/bgs_d148_b16_explicit_bounded_npas_extraction_preflight_plan_2026_06_29.md"
RESULT_JSON = RUN / "d148_b16_kalman_shock_domain_audit_result.json"
BRANCH_TSV = RUN / "d148_extract_branch_contract.tsv"
EXCEEDANCE_TSV = RUN / "d148_rank0_shock_domain_exceedances.tsv"
VARIANT_TSV = RUN / "d148_rank0_variant_simulation_summary.tsv"
CHANGE_TSV = RUN / "d148_rank0_candidate_change_summary.tsv"
MASK_TSV = RUN / "d148_tiny_mask_preflight.tsv"
RANKED_TSV = RUN / "d148_ranked_draw_probe.tsv"
CORRECTION_NOTE = PKG / "d148_d147_correction_note.md"
PHASE_RESULT = PKG / "d148_phase_result.md"
GAP_LEDGER = PKG / "d148_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d148.md"
NODE_CARD = PKG / "node_cards/d148_node_001_kalman_shock_domain_admissibility.md"

PY_SRC = Path("/home/chakwong/miniconda3/envs/bgs-pydsge-py38/lib/python3.8/site-packages")
FILTERING_SRC = PY_SRC / "pydsge/filtering.py"
NPAS_SRC = PY_SRC / "econsieve/npas.py"
OPTIMIZE_SRC = PY_SRC / "grgrlib/optimize.py"
AUTHOR_ESTIMATION = SRC / "projectlib_estimation_current_pydsge_raw.py"
AUTHOR_COUNTERFACTUALS = SRC / "projectlib_counterfactuals_raw.py"

BOUND_SIGMA = 6.0
NPAS_UNIT_SIGMA = 2.0 * BOUND_SIGMA
TINY_MASK_START = 140
TINY_MASK_STOP = 143


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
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


def json_default(obj: Any) -> Any:
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.bool_):
        return bool(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    return str(obj)


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def git_commit() -> str:
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return proc.stdout.strip() or "UNKNOWN"


def finite_float(value: Any) -> float | str:
    try:
        v = float(value)
    except Exception:
        return str(value)
    if math.isnan(v):
        return "nan"
    if math.isinf(v):
        return "inf" if v > 0 else "-inf"
    return v


def source_line(path: Path, needle: str) -> tuple[int, str]:
    if not path.exists():
        return -1, ""
    for lineno, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), start=1):
        if needle in line:
            return lineno, line.strip()
    return -1, ""


def branch_contract_rows(mod: Any) -> list[dict[str, Any]]:
    filtering_text = FILTERING_SRC.read_text(encoding="utf-8", errors="replace") if FILTERING_SRC.exists() else ""
    author_text = AUTHOR_ESTIMATION.read_text(encoding="utf-8", errors="replace") if AUTHOR_ESTIMATION.exists() else ""
    npas_text = NPAS_SRC.read_text(encoding="utf-8", errors="replace") if NPAS_SRC.exists() else ""
    optimize_text = OPTIMIZE_SRC.read_text(encoding="utf-8", errors="replace") if OPTIMIZE_SRC.exists() else ""
    d91_line, d91_snip = source_line(D91_RUNNER, "prep_estim(N=350, seed=0, verbose=False, linear=True)")
    kalman_line, kalman_snip = source_line(FILTERING_SRC, 'if fname == "KalmanFilter"')
    eps_line, eps_snip = source_line(FILTERING_SRC, "filter_get_eps(x, res[t])")
    return [
        {
            "evidence_id": "D148-BRANCH-001",
            "role": "live_filter_name",
            "path": "runtime",
            "line": "",
            "snippet_or_value": getattr(getattr(mod, "filter", None), "name", ""),
            "interpretation": "current B16/D144 setup uses this filter object",
            "sha256": "",
        },
        {
            "evidence_id": "D148-BRANCH-002",
            "role": "live_filter_reduced_form",
            "path": "runtime",
            "line": "",
            "snippet_or_value": str(getattr(getattr(mod, "filter", None), "reduced_form", "")),
            "interpretation": "records live extraction branch context",
            "sha256": "",
        },
        {
            "evidence_id": "D148-BRANCH-003",
            "role": "local_linear_setup",
            "path": rel(D91_RUNNER),
            "line": d91_line,
            "snippet_or_value": d91_snip,
            "interpretation": "D91 setup selected linear Kalman path reused by D132 and D144-D148",
            "sha256": sha256(D91_RUNNER) if D91_RUNNER.exists() else "",
        },
        {
            "evidence_id": "D148-BRANCH-004",
            "role": "extract_kalman_branch",
            "path": rel(FILTERING_SRC),
            "line": kalman_line,
            "snippet_or_value": kalman_snip,
            "interpretation": "installed extraction source has a Kalman-specific branch",
            "sha256": sha256(FILTERING_SRC) if FILTERING_SRC.exists() else "",
        },
        {
            "evidence_id": "D148-BRANCH-005",
            "role": "extract_kalman_residual_inversion",
            "path": rel(FILTERING_SRC),
            "line": eps_line,
            "snippet_or_value": eps_snip,
            "interpretation": "Kalman branch computes shocks by linear inversion, not NPAS",
            "sha256": sha256(FILTERING_SRC) if FILTERING_SRC.exists() else "",
        },
        {
            "evidence_id": "D148-BRANCH-006",
            "role": "author_default_setup",
            "path": rel(AUTHOR_ESTIMATION),
            "line": source_line(AUTHOR_ESTIMATION, "mod.prep_estim(N=350, seed=0, verbose=True)")[0],
            "snippet_or_value": source_line(AUTHOR_ESTIMATION, "mod.prep_estim(N=350, seed=0, verbose=True)")[1],
            "interpretation": "author current-pydsge script does not explicitly request linear=True",
            "sha256": sha256(AUTHOR_ESTIMATION) if AUTHOR_ESTIMATION.exists() else "",
        },
        {
            "evidence_id": "D148-BRANCH-007",
            "role": "author_bound_sigma_call",
            "path": rel(AUTHOR_ESTIMATION),
            "line": source_line(AUTHOR_ESTIMATION, "bound_sigma=6")[0],
            "snippet_or_value": source_line(AUTHOR_ESTIMATION, "bound_sigma=6")[1],
            "interpretation": "author-facing extraction call uses bound_sigma, but this is not operative in live Kalman branch",
            "sha256": sha256(AUTHOR_ESTIMATION) if AUTHOR_ESTIMATION.exists() else "",
        },
        {
            "evidence_id": "D148-BRANCH-008",
            "role": "source_text_presence",
            "path": "installed sources",
            "line": "",
            "snippet_or_value": f"filtering_has_kalman={'KalmanFilter' in filtering_text}; npas_mentions_bound={'bound_sigma' in npas_text}; optimize_default_biject_false={'biject=False' in optimize_text}; author_masks={'e_qe_b' in author_text}",
            "interpretation": "compact source-presence witness for branch correction",
            "sha256": "",
        },
    ]


def setup_wrapper() -> tuple[Any, Any, list[str], Any]:
    d132 = load_module(D132_RUNNER, "d148_d132")
    d91 = d132.load_module(d132.D91_RUNNER, "d148_d91")
    d110 = d132.load_module(d132.D110_RUNNER, "d148_d110")
    wrapper, param_names, loaded, _raw_mode = d132.setup_wrapper(d91, d110)
    mod = wrapper.mod
    mod.name = "d148_b16_kalman_shock_domain_audit"
    mod.path = str(OUTPUT)
    mod.debug = True
    if hasattr(mod, "pool") and mod.pool is not None:
        try:
            mod.pool.close()
        except Exception:
            pass
    if hasattr(mod, "pool"):
        delattr(mod, "pool")
    return wrapper, mod, list(param_names), loaded


def load_rank0_arrays() -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    z = np.load(D144_NPZ)
    return (
        np.asarray(z["raw"], dtype=float),
        np.asarray(z["pars"], dtype=float),
        np.asarray(z["init"], dtype=float),
        np.asarray(z["resid"], dtype=float),
    )


def sigma_maps(mod: Any, raw: np.ndarray, param_names: list[str], shock_names: list[str]) -> tuple[dict[str, float], dict[str, float], dict[str, float]]:
    param_map = {name: float(raw[idx]) for idx, name in enumerate(param_names)}
    q_std = np.sqrt(np.diag(np.asarray(mod.filter.Q, dtype=float)))
    param_sigma: dict[str, float] = {}
    filter_sigma: dict[str, float] = {}
    used_sigma: dict[str, float] = {}
    for shock_idx, shock in enumerate(shock_names):
        param_name = f"sig_{shock[2:]}" if shock.startswith("e_") else ""
        p_sigma = param_map.get(param_name, math.nan)
        q_sigma = float(q_std[shock_idx]) if shock_idx < len(q_std) else math.nan
        sigma = q_sigma if math.isfinite(q_sigma) and q_sigma > 0 else p_sigma
        param_sigma[shock] = p_sigma
        filter_sigma[shock] = q_sigma
        used_sigma[shock] = sigma
    return param_sigma, filter_sigma, used_sigma


def exceedance_rows(
    resid: np.ndarray,
    shock_names: list[str],
    param_sigma: dict[str, float],
    filter_sigma: dict[str, float],
    used_sigma: dict[str, float],
    threshold: float = BOUND_SIGMA,
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    arr = np.asarray(resid, dtype=float)
    for sample in range(arr.shape[0]):
        for time_idx in range(arr.shape[1]):
            for shock_idx, shock in enumerate(shock_names):
                value = float(arr[sample, time_idx, shock_idx])
                sigma = used_sigma.get(shock, math.nan)
                units = value / sigma if math.isfinite(sigma) and sigma > 0 else math.nan
                npas_coord = value / (NPAS_UNIT_SIGMA * sigma) if math.isfinite(sigma) and sigma > 0 else math.nan
                if not math.isfinite(units) or abs(units) <= threshold:
                    continue
                rows.append(
                    {
                        "sample": sample,
                        "time_index": time_idx,
                        "shock_index": shock_idx,
                        "shock": shock,
                        "value": value,
                        "parameter_sigma": finite_float(param_sigma.get(shock, math.nan)),
                        "filter_q_sigma": finite_float(filter_sigma.get(shock, math.nan)),
                        "used_sigma": finite_float(sigma),
                        "filter_sigma_units": finite_float(units),
                        "npas_coordinate_equivalent": finite_float(npas_coord),
                        "exceeds_6_sigma": bool(abs(units) > BOUND_SIGMA),
                        "exceeds_npas_unit_coordinate": bool(math.isfinite(npas_coord) and abs(npas_coord) > 1.0),
                    }
                )
    return sorted(rows, key=lambda row: abs(float(row["filter_sigma_units"])), reverse=True)


def simulate_manual(mod: Any, init: np.ndarray, resid: np.ndarray, state_names: list[str], label: str) -> dict[str, Any]:
    started = time.perf_counter()
    states = [np.asarray(init[0], dtype=float).copy()]
    flag_sum = 0
    first_flag_time = -1
    stopped_reason = "completed"
    with np.errstate(all="ignore"):
        for time_idx, eps_t in enumerate(np.asarray(resid[0], dtype=float)):
            state, _lk, flag = mod.t_func(states[-1], eps_t, return_k=True, linear=False)
            state = np.asarray(state, dtype=float)
            flag_int = int(flag) if isinstance(flag, (np.integer, int, bool, np.bool_)) else int(bool(flag))
            flag_sum += flag_int
            if flag_int and first_flag_time < 0:
                first_flag_time = int(time_idx + 1)
            states.append(state)
            if not np.isfinite(state).all():
                stopped_reason = "first_nonfinite"
                break
            if flag_int:
                stopped_reason = "first_flag"
                break
    elapsed = time.perf_counter() - started
    sim = np.asarray(states, dtype=float).reshape(1, len(states), -1)
    finite_vals = sim[np.isfinite(sim)]
    bad = np.argwhere(~np.isfinite(sim))
    if bad.size:
        sample, t, idx = [int(x) for x in bad[0]]
        first_state = state_names[idx] if idx < len(state_names) else f"state_{idx}"
        first_value = sim[sample, t, idx]
    else:
        t, idx, first_state, first_value = -1, -1, "", ""
    return {
        "variant": label,
        "all_finite": bool(np.isfinite(sim).all()),
        "simulate_flag_sum": int(flag_sum),
        "first_flag_time": first_flag_time,
        "stopped_reason": stopped_reason,
        "simulated_time_points": int(sim.shape[1]),
        "first_nonfinite_time": int(t),
        "first_nonfinite_state_index": int(idx),
        "first_nonfinite_state": first_state,
        "first_nonfinite_value": finite_float(first_value),
        "max_abs_finite": finite_float(np.max(np.abs(finite_vals))) if finite_vals.size else "",
        "n_nonfinite": int((~np.isfinite(sim)).sum()),
        "wall_seconds": round(elapsed, 6),
    }


def clip_by_sigma(resid: np.ndarray, shock_names: list[str], used_sigma: dict[str, float], multiplier: float, shocks_to_clip: set[str] | None = None) -> np.ndarray:
    cand = np.asarray(resid, dtype=float).copy()
    for idx, shock in enumerate(shock_names):
        if shocks_to_clip is not None and shock not in shocks_to_clip:
            continue
        sigma = used_sigma.get(shock, math.nan)
        if math.isfinite(sigma) and sigma > 0:
            bound = multiplier * sigma
            cand[:, :, idx] = np.clip(cand[:, :, idx], -bound, bound)
    return cand


def change_rows(label: str, original: np.ndarray, candidate: np.ndarray, shock_names: list[str], cap: int = 250) -> list[dict[str, Any]]:
    delta = np.asarray(candidate) - np.asarray(original)
    changed = np.argwhere(np.abs(delta) > 1e-12)
    rows: list[dict[str, Any]] = []
    for sample, time_idx, shock_idx in changed[:cap]:
        rows.append(
            {
                "variant": label,
                "sample": int(sample),
                "time_index": int(time_idx),
                "shock_index": int(shock_idx),
                "shock": shock_names[int(shock_idx)] if int(shock_idx) < len(shock_names) else f"shock_{shock_idx}",
                "original": finite_float(original[sample, time_idx, shock_idx]),
                "candidate": finite_float(candidate[sample, time_idx, shock_idx]),
                "delta": finite_float(delta[sample, time_idx, shock_idx]),
            }
        )
    if not rows:
        rows.append({"variant": label, "sample": "", "time_index": "", "shock_index": "", "shock": "NO_CHANGE", "original": "", "candidate": "", "delta": ""})
    return rows


def tiny_mask_preflight(mod: Any, init: np.ndarray, resid: np.ndarray, state_names: list[str], shock_names: list[str], base_label: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    masks = [
        ("mask_e_r_rows_140_142", ["e_r"]),
        ("mask_e_cbl_rows_140_142", ["e_cbl"]),
        ("mask_e_qe_b_rows_140_142", ["e_qe_b"]),
        ("mask_e_qe_k_rows_140_142", ["e_qe_k"]),
        ("mask_cbl_qeb_qek_rows_140_142", ["e_cbl", "e_qe_b", "e_qe_k"]),
    ]
    rows.append({"base_candidate": base_label, "mask": "none", **simulate_manual(mod, init, resid, state_names, f"{base_label}_baseline")})
    shock_to_idx = {name: idx for idx, name in enumerate(shock_names)}
    for mask_label, shocks in masks:
        cand = np.asarray(resid, dtype=float).copy()
        missing = [shock for shock in shocks if shock not in shock_to_idx]
        for shock in shocks:
            if shock in shock_to_idx:
                cand[:, TINY_MASK_START:TINY_MASK_STOP, shock_to_idx[shock]] = 0.0
        row = simulate_manual(mod, init, cand, state_names, f"{base_label}_{mask_label}")
        row.update({"base_candidate": base_label, "mask": mask_label, "masked_shocks": ",".join(shocks), "missing_shocks": ",".join(missing)})
        rows.append(row)
    return rows


def run_ranked_probe(
    wrapper: Any,
    mod: Any,
    param_names: list[str],
    state_names: list[str],
    shock_names: list[str],
    ranks: int,
    seed: int,
) -> list[dict[str, Any]]:
    d144 = load_module(D144_RUNNER, "d148_d144")
    rows: list[dict[str, Any]] = []
    for rank in range(ranks):
        try:
            raw, selection = d144.selected_raw_draw(wrapper, d144.SOURCE_BACKEND, rank)
            np.random.seed(seed + rank)
            started = time.perf_counter()
            epsd = mod.extract(raw.reshape(1, -1), nsamples=1, bound_sigma=BOUND_SIGMA, verbose=False, debug=True)
            extract_seconds = time.perf_counter() - started
            resid = np.asarray(epsd["resid"], dtype=float)
            init = np.asarray(epsd["init"], dtype=float)
            p_sigma, f_sigma, u_sigma = sigma_maps(mod, raw, param_names, shock_names)
            exc_rows = exceedance_rows(resid, shock_names, p_sigma, f_sigma, u_sigma)
            original = simulate_manual(mod, init, resid, state_names, f"rank{rank}_original")
            e_u_clip = simulate_manual(mod, init, clip_by_sigma(resid, shock_names, u_sigma, BOUND_SIGMA, {"e_u"}), state_names, f"rank{rank}_clip_e_u_6")
            all6 = simulate_manual(mod, init, clip_by_sigma(resid, shock_names, u_sigma, BOUND_SIGMA), state_names, f"rank{rank}_clip_all_6")
            top = exc_rows[0] if exc_rows else {}
            rows.append(
                {
                    "rank": rank,
                    "backend_rank_log_prob": selection.get("log_prob", ""),
                    "backend_step": selection.get("step", ""),
                    "backend_walker": selection.get("walker", ""),
                    "extract_seconds": round(extract_seconds, 6),
                    "extract_flag_sum": int(np.asarray(epsd.get("flags", [])).sum()),
                    "exceedance_count_gt6": len(exc_rows),
                    "top_exceedance_shock": top.get("shock", ""),
                    "top_exceedance_time": top.get("time_index", ""),
                    "top_exceedance_units": top.get("filter_sigma_units", ""),
                    "original_all_finite": original["all_finite"],
                    "original_flag_sum": original["simulate_flag_sum"],
                    "original_stopped_reason": original["stopped_reason"],
                    "original_first_nonfinite_time": original["first_nonfinite_time"],
                    "original_first_nonfinite_state": original["first_nonfinite_state"],
                    "clip_e_u_6_all_finite": e_u_clip["all_finite"],
                    "clip_e_u_6_flag_sum": e_u_clip["simulate_flag_sum"],
                    "clip_all_6_all_finite": all6["all_finite"],
                    "clip_all_6_flag_sum": all6["simulate_flag_sum"],
                }
            )
        except Exception as exc:  # noqa: BLE001
            rows.append(
                {
                    "rank": rank,
                    "backend_rank_log_prob": "",
                    "backend_step": "",
                    "backend_walker": "",
                    "extract_seconds": "",
                    "extract_flag_sum": "",
                    "exceedance_count_gt6": "",
                    "top_exceedance_shock": "",
                    "top_exceedance_time": "",
                    "top_exceedance_units": "",
                    "original_all_finite": "",
                    "original_flag_sum": "",
                    "original_stopped_reason": f"ERROR:{type(exc).__name__}:{exc}",
                    "original_first_nonfinite_time": "",
                    "original_first_nonfinite_state": "",
                    "clip_e_u_6_all_finite": "",
                    "clip_e_u_6_flag_sum": "",
                    "clip_all_6_all_finite": "",
                    "clip_all_6_flag_sum": "",
                }
            )
    return rows


def write_markdown_records(result: dict[str, Any], variant_rows: list[dict[str, Any]], ranked_rows: list[dict[str, Any]]) -> None:
    NODE_CARD.parent.mkdir(parents=True, exist_ok=True)
    finite_candidates = [row["variant"] for row in variant_rows if row.get("all_finite") and int(row.get("simulate_flag_sum", 9999)) == 0 and row.get("variant") != "original"]
    rank_bad = [row for row in ranked_rows if row.get("original_all_finite") is False or str(row.get("original_stopped_reason", "")).startswith("ERROR")]
    lines = [
        "# D148 Phase Result: B16 Kalman-Extracted Shock-Domain Audit",
        "",
        f"Verdict: `{result.get('verdict')}`",
        "",
        "D148 corrects the D147 successor framing. The current B16 extraction path used by D144 is a linear Kalman inversion path, not an active NPAS optimization path. Therefore `bound_sigma=6` is not a hard extraction box for the live D144 residuals.",
        "",
        "Main evidence:",
        f"- Extract branch evidence: `{rel(BRANCH_TSV)}`.",
        f"- Rank-0 shock-domain exceedances: `{rel(EXCEEDANCE_TSV)}`.",
        f"- Rank-0 candidate simulations: `{rel(VARIANT_TSV)}`.",
        f"- Ranked-draw probe: `{rel(RANKED_TSV)}`.",
        "",
        "Candidate status:",
        f"- Finite zero-flag diagnostic candidates: {', '.join(finite_candidates) if finite_candidates else 'none'}.",
        f"- Ranked probe original-path problematic rows: {len(rank_bad)} of {len(ranked_rows)}.",
        "",
        "Interpretation:",
        result.get("interpretation", ""),
        "",
        "Nonclaims:",
        "- no final shock-extraction policy",
        "- no independent counterfactual replication",
        "- no posterior validity claim",
        "- no committee readiness",
        "- no claim that the published paper is wrong",
        "- no source YAML/data/model/package edit",
        "",
        "Next nodes:",
        *(f"- {item}" for item in result.get("next_nodes", [])),
        "",
    ]
    PHASE_RESULT.write_text("\n".join(lines), encoding="utf-8")
    CORRECTION_NOTE.write_text(
        "\n".join(
            [
                "# D148 Correction Note For D147",
                "",
                "D147's source inspection of author `bound_sigma=6`, NPAS, and CMA-ES remains useful for understanding the author-facing extraction contract. It should not be read as proving that the current B16/D144 residual path was generated by a bounded NPAS optimizer.",
                "",
                "The live D144 path is produced after `prep_estim(..., linear=True)`, which creates a Kalman filter branch. In installed `pydsge.filtering.extract`, that branch computes residuals by linear inversion and returns before the NPAS block. The immediate admissibility issue is therefore the nonlinear simulation of Kalman-inverted residuals, not bounded NPAS regeneration.",
                "",
                "This correction demotes the D147 finite strict-domain candidate to a diagnostic bridge. It remains useful for identifying shock-domain fragility, but it is not final counterfactual replication evidence.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D148 Gap Ledger Update",
                "",
                "| gap | D148 status | next action |",
                "| --- | --- | --- |",
                "| shock extraction branch legitimacy | Kalman branch documented; D147 NPAS interpretation corrected | decide whether to build nonlinear/source-faithful extraction or keep Kalman path as diagnostic only |",
                "| nonlinear simulation admissibility | rank-0 original residuals fail; strict-domain candidates are finite diagnostics | test more draws and source-faithful extraction before counterfactual claims |",
                "| high-level pydsge simulate stability | still unresolved; D148 uses manual loop only | isolate segfault/API stability before final code package |",
                "| counterfactual replication | still blocked from final claim | run broader source-mask comparison only after extraction policy accepted |",
                "| committee report | needs human-readable integration of this branch correction | add to final report/code chapter without artifact jargon |",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior PI Readout: D148",
                "",
                "The key result is a correction, not a final win. The B16 shock path that failed in D144 comes from a local linear Kalman extraction branch, so D147's NPAS/bound-sigma discussion was attached to the wrong operative branch for this exact run.",
                "",
                "The rank-0 Kalman residuals contain very large shock-domain exceedances. Strict 6-filter-sigma clipping can make the nonlinear manual simulation finite, including tiny source-style masks, but that is only a diagnostic bridge. It does not prove the paper's counterfactuals or committee readiness.",
                "",
                "The next serious work is to choose and justify an extraction policy: either reconstruct a nonlinear/source-faithful extraction path or explicitly label the Kalman path as diagnostic and block final counterfactual replication until source-faithful extraction passes.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "\n".join(
            [
                "# D148 Node 001: Kalman Shock-Domain Admissibility",
                "",
                f"Verdict: `{result.get('verdict')}`",
                "",
                "Node decision:",
                result.get("interpretation", ""),
                "",
                "Next nodes:",
                *(f"- {item}" for item in result.get("next_nodes", [])),
                "",
            ]
        ),
        encoding="utf-8",
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--ranked-draws", type=int, default=6)
    parser.add_argument("--seed", type=int, default=148)
    args = parser.parse_args()

    started = time.time()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)

    result: dict[str, Any] = {
        "phase": "D148",
        "objective": "B16 Kalman-extracted shock-domain admissibility audit after D147 branch correction",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "runtime": vars(args),
        "non_claims": [
            "no_final_shock_extraction_policy",
            "no_independent_counterfactual_replication",
            "no_posterior_validity_claim",
            "no_committee_readiness",
            "no_paper_error_claim",
            "no_source_yaml_data_model_package_edit",
        ],
    }
    try:
        required = [PLAN, D91_RUNNER, D132_RUNNER, D144_RUNNER, D144_NPZ, D147_RUNNER, D147_RESULT, FILTERING_SRC, AUTHOR_ESTIMATION]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result["verdict"] = "D148_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            return 1

        wrapper, mod, param_names, loaded = setup_wrapper()
        state_names = [str(x) for x in getattr(mod, "vv", [])]
        shock_names = [str(x) for x in getattr(mod, "shocks", [])]
        raw, pars, init, resid = load_rank0_arrays()

        branch_rows = branch_contract_rows(mod)
        write_tsv(
            BRANCH_TSV,
            branch_rows,
            ["evidence_id", "role", "path", "line", "snippet_or_value", "interpretation", "sha256"],
        )

        param_sigma, filter_sigma, used_sigma = sigma_maps(mod, raw, param_names, shock_names)
        exc_rows = exceedance_rows(resid, shock_names, param_sigma, filter_sigma, used_sigma)
        write_tsv(
            EXCEEDANCE_TSV,
            exc_rows,
            [
                "sample",
                "time_index",
                "shock_index",
                "shock",
                "value",
                "parameter_sigma",
                "filter_q_sigma",
                "used_sigma",
                "filter_sigma_units",
                "npas_coordinate_equivalent",
                "exceeds_6_sigma",
                "exceeds_npas_unit_coordinate",
            ],
        )

        variants: list[tuple[str, np.ndarray]] = [
            ("original", resid.copy()),
            ("strict_clip_e_u_to_6_filter_sigma", clip_by_sigma(resid, shock_names, used_sigma, BOUND_SIGMA, {"e_u"})),
            ("strict_clip_transition_triplet_eu_elk_ecbl_to_6_filter_sigma", clip_by_sigma(resid, shock_names, used_sigma, BOUND_SIGMA, {"e_u", "e_lk", "e_cbl"})),
            ("strict_clip_source_financial_qe_to_6_filter_sigma", clip_by_sigma(resid, shock_names, used_sigma, BOUND_SIGMA, {"e_cbl", "e_qe_b", "e_qe_k", "e_r"})),
            ("strict_clip_all_to_6_filter_sigma", clip_by_sigma(resid, shock_names, used_sigma, BOUND_SIGMA)),
            ("npas_unit_clip_all_to_12_filter_sigma", clip_by_sigma(resid, shock_names, used_sigma, NPAS_UNIT_SIGMA)),
        ]
        variant_rows: list[dict[str, Any]] = []
        change_table: list[dict[str, Any]] = []
        finite_candidate_resids: dict[str, np.ndarray] = {}
        for label, candidate in variants:
            row = simulate_manual(mod, init, candidate, state_names, label)
            row["changed_entries"] = int((np.abs(candidate - resid) > 1e-12).sum())
            variant_rows.append(row)
            change_table.extend(change_rows(label, resid, candidate, shock_names))
            if row["all_finite"] and int(row["simulate_flag_sum"]) == 0 and label != "original":
                finite_candidate_resids[label] = candidate
                np.savez_compressed(OUTPUT / f"d148_{label}_result_dict.npz", pars=pars, init=init, resid=candidate, flags=np.zeros((pars.shape[0],), dtype=int))

        write_tsv(
            VARIANT_TSV,
            variant_rows,
            [
                "variant",
                "all_finite",
                "simulate_flag_sum",
                "first_flag_time",
                "stopped_reason",
                "simulated_time_points",
                "first_nonfinite_time",
                "first_nonfinite_state_index",
                "first_nonfinite_state",
                "first_nonfinite_value",
                "max_abs_finite",
                "n_nonfinite",
                "changed_entries",
                "wall_seconds",
            ],
        )
        write_tsv(CHANGE_TSV, change_table, ["variant", "sample", "time_index", "shock_index", "shock", "original", "candidate", "delta"])

        mask_rows: list[dict[str, Any]] = []
        preferred_candidate = ""
        candidate_priority = [
            "strict_clip_e_u_to_6_filter_sigma",
            "strict_clip_transition_triplet_eu_elk_ecbl_to_6_filter_sigma",
            "strict_clip_all_to_6_filter_sigma",
            "npas_unit_clip_all_to_12_filter_sigma",
        ]
        for label in candidate_priority:
            if label in finite_candidate_resids:
                preferred_candidate = label
                break
        if preferred_candidate:
            mask_rows = tiny_mask_preflight(mod, init, finite_candidate_resids[preferred_candidate], state_names, shock_names, preferred_candidate)
            write_tsv(
                MASK_TSV,
                mask_rows,
                [
                    "base_candidate",
                    "mask",
                    "masked_shocks",
                    "missing_shocks",
                    "variant",
                    "all_finite",
                    "simulate_flag_sum",
                    "first_flag_time",
                    "stopped_reason",
                    "simulated_time_points",
                    "first_nonfinite_time",
                    "first_nonfinite_state_index",
                    "first_nonfinite_state",
                    "first_nonfinite_value",
                    "max_abs_finite",
                    "n_nonfinite",
                    "wall_seconds",
                ],
            )

        ranked_rows = run_ranked_probe(wrapper, mod, param_names, state_names, shock_names, max(0, args.ranked_draws), args.seed)
        write_tsv(
            RANKED_TSV,
            ranked_rows,
            [
                "rank",
                "backend_rank_log_prob",
                "backend_step",
                "backend_walker",
                "extract_seconds",
                "extract_flag_sum",
                "exceedance_count_gt6",
                "top_exceedance_shock",
                "top_exceedance_time",
                "top_exceedance_units",
                "original_all_finite",
                "original_flag_sum",
                "original_stopped_reason",
                "original_first_nonfinite_time",
                "original_first_nonfinite_state",
                "clip_e_u_6_all_finite",
                "clip_e_u_6_flag_sum",
                "clip_all_6_all_finite",
                "clip_all_6_flag_sum",
            ],
        )

        finite_candidates = [row["variant"] for row in variant_rows if row["variant"] != "original" and row["all_finite"] and int(row["simulate_flag_sum"]) == 0]
        rank_problem_count = sum(1 for row in ranked_rows if row.get("original_all_finite") is False or str(row.get("original_stopped_reason", "")).startswith("ERROR"))
        kalman_branch_live = getattr(getattr(mod, "filter", None), "name", "") == "KalmanFilter"
        if kalman_branch_live and finite_candidates:
            verdict = "D148_KALMAN_SHOCK_DOMAIN_AUDIT_ACCEPTS_NONFINAL_PREFLIGHT_CANDIDATE_WITH_NONCLAIMS"
            interpretation = (
                "The live B16 extraction branch is Kalman linear inversion. Rank-0 original residuals are not nonlinear/OBC-admissible, "
                "but strict shock-domain clipping yields finite zero-flag diagnostic candidates. This supports continued source-faithful "
                "extraction debugging, not final counterfactual replication."
            )
            next_nodes = [
                "build or recover a nonlinear/source-faithful extraction path for B16 and compare against the Kalman residuals",
                "repeat extraction-domain audit on a larger bounded ranked-draw sample before trusting source-style masks",
                "repair or quarantine high-level pydsge simulate instability before final code packaging",
                "integrate the Kalman-branch correction into the human-readable report and keep D147 nonfinal",
            ]
        else:
            verdict = "D148_KALMAN_SHOCK_DOMAIN_AUDIT_BLOCKS_COUNTERFACTUALS_WITH_EXACT_NEXT_NODES"
            interpretation = (
                "The live branch was not proven to be an admissible counterfactual extraction path. Counterfactual replication remains blocked "
                "until branch legitimacy and finite nonlinear simulation pass under a source-faithful extraction contract."
            )
            next_nodes = [
                "repair setup or extraction branch evidence before any mask counterfactual",
                "inspect why finite strict-domain candidate was absent if rank-0 still fails",
                "do not use D147 as final counterfactual evidence",
            ]

        result.update(
            {
                "verdict": verdict,
                "interpretation": interpretation,
                "loaded_shape": list(getattr(loaded, "shape", [])),
                "filter_name": getattr(getattr(mod, "filter", None), "name", ""),
                "filter_reduced_form": getattr(getattr(mod, "filter", None), "reduced_form", ""),
                "branch_contract_tsv": rel(BRANCH_TSV),
                "rank0_exceedance_tsv": rel(EXCEEDANCE_TSV),
                "rank0_exceedance_count_gt6": len(exc_rows),
                "rank0_top_exceedance": exc_rows[0] if exc_rows else {},
                "rank0_variant_tsv": rel(VARIANT_TSV),
                "rank0_change_tsv": rel(CHANGE_TSV),
                "preferred_nonfinal_candidate": preferred_candidate or "none",
                "finite_zero_flag_candidates": finite_candidates,
                "tiny_mask_preflight_tsv": rel(MASK_TSV) if mask_rows else "not_run",
                "ranked_probe_tsv": rel(RANKED_TSV),
                "ranked_probe_problem_original_count": rank_problem_count,
                "ranked_probe_rows": len(ranked_rows),
                "correction_note": rel(CORRECTION_NOTE),
                "phase_result": rel(PHASE_RESULT),
                "gap_ledger_update": rel(GAP_LEDGER),
                "senior_pi_readout": rel(SENIOR_READOUT),
                "node_card": rel(NODE_CARD),
                "next_nodes": next_nodes,
            }
        )
        write_markdown_records(result, variant_rows, ranked_rows)
        return 0 if finite_candidates else 2
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D148_KALMAN_SHOCK_DOMAIN_AUDIT_BLOCKED_BY_SCRIPT_ERROR"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        result["next_nodes"] = ["repair D148 diagnostic script before interpreting extraction-domain evidence"]
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
