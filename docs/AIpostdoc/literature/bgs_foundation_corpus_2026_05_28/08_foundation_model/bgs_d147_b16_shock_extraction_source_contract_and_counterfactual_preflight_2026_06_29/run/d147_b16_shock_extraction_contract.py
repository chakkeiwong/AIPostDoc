#!/usr/bin/env python3
"""D147 B16 shock-extraction source-contract diagnostics."""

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
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
OUTPUT = RUN / "output"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
SRC = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"

D132 = FOUNDATION / "bgs_d132_b16_full_shock_long_replicate_protocol_2026_06_27"
D144 = FOUNDATION / "bgs_d144_b16_extracted_simulation_stability_gate_2026_06_29"
D146 = FOUNDATION / "bgs_d146_b16_extracted_shock_episode_admissibility_repair_2026_06_29"

D132_RUNNER = D132 / "run/d132_b16_thread_limited_long_replicate.py"
D144_NPZ = D144 / "run/output/d144_b16_one_draw_extract_simulate_arrays.npz"
D144_PARAM_TSV = D144 / "run/d144_selected_parameter_vector.tsv"
D146_RESULT = D146 / "run/d146_b16_shock_episode_admissibility_result.json"

PLAN = ROOT / "docs/plans/bgs_d147_b16_shock_extraction_source_contract_and_counterfactual_preflight_plan_2026_06_29.md"
RESULT_JSON = RUN / "d147_b16_shock_extraction_contract_result.json"
SOURCE_WITNESS_TSV = RUN / "d147_source_witnesses.tsv"
SHOCK_UNITS_TSV = RUN / "d147_shock_unit_extremes.tsv"
VARIANT_TSV = RUN / "d147_strict_domain_variant_summary.tsv"
CHANGE_TSV = RUN / "d147_strict_domain_change_summary.tsv"
MASK_TSV = RUN / "d147_tiny_counterfactual_mask_preflight.tsv"
NODE_CARD = PKG / "node_cards/d147_node_001_shock_extraction_contract.md"

PY_SRC = Path("/home/chakwong/miniconda3/envs/bgs-pydsge-py38/lib/python3.8/site-packages")
SOURCE_FILES = {
    "econsieve_npas": PY_SRC / "econsieve/npas.py",
    "grgrlib_optimize": PY_SRC / "grgrlib/optimize.py",
    "pydsge_filtering": PY_SRC / "pydsge/filtering.py",
    "pydsge_tools": PY_SRC / "pydsge/tools.py",
    "author_estimation_current": SRC / "projectlib_estimation_current_pydsge_raw.py",
    "author_counterfactuals": SRC / "projectlib_counterfactuals_raw.py",
    "author_shock_decomposition": SRC / "projectlib_shock_decomposition_raw.py",
}

BOUND_SIGMA = 6.0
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


def source_witness_rows() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for role, path in SOURCE_FILES.items():
        text = path.read_text(encoding="utf-8", errors="replace") if path.exists() else ""
        rows.append(
            {
                "role": role,
                "path": rel(path),
                "exists": path.exists(),
                "bytes": path.stat().st_size if path.exists() else 0,
                "sha256": sha256(path) if path.exists() else "",
                "mentions_bound_sigma": "bound_sigma" in text,
                "mentions_biject": "biject" in text,
                "mentions_mask": "mask" in text or "msk" in text,
                "mentions_e_cbl": "e_cbl" in text,
                "mentions_e_qe_b": "e_qe_b" in text,
                "mentions_e_qe_k": "e_qe_k" in text,
                "mentions_e_r": "e_r" in text,
            }
        )
    return rows


def setup_model() -> tuple[Any, np.ndarray, np.ndarray, np.ndarray, list[str], list[str], list[str], np.ndarray]:
    d132 = load_module(D132_RUNNER, "d147_d132")
    d91 = d132.load_module(d132.D91_RUNNER, "d147_d91")
    d110 = d132.load_module(d132.D110_RUNNER, "d147_d110")
    wrapper, param_names, _loaded, _raw_mode = d132.setup_wrapper(d91, d110)
    mod = wrapper.mod
    mod.name = "d147_b16_shock_contract"
    mod.path = str(OUTPUT)
    mod.debug = True
    if hasattr(mod, "pool") and mod.pool is not None:
        try:
            mod.pool.close()
        except Exception:
            pass
    if hasattr(mod, "pool"):
        delattr(mod, "pool")
    z = np.load(D144_NPZ)
    pars = np.asarray(z["pars"], dtype=float)
    init = np.asarray(z["init"], dtype=float)
    resid = np.asarray(z["resid"], dtype=float)
    state_names = [str(x) for x in getattr(mod, "vv", [])]
    shock_names = [str(x) for x in getattr(mod, "shocks", [])]
    return mod, pars, init, resid, state_names, shock_names, list(param_names), np.asarray(z["raw"], dtype=float)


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


def shock_unit_rows(resid: np.ndarray, shock_names: list[str], raw: np.ndarray, param_names: list[str], mod: Any) -> tuple[list[dict[str, Any]], dict[str, float], np.ndarray]:
    param_map = {name: float(raw[idx]) for idx, name in enumerate(param_names)}
    q_std = np.sqrt(np.diag(np.asarray(mod.filter.Q, dtype=float)))
    rows: list[dict[str, Any]] = []
    sigma_map: dict[str, float] = {}
    for shock_idx, shock in enumerate(shock_names):
        param_name = f"sig_{shock[2:]}" if shock.startswith("e_") else ""
        param_sigma = param_map.get(param_name, math.nan)
        q_sigma = float(q_std[shock_idx]) if shock_idx < len(q_std) else math.nan
        sigma = q_sigma if math.isfinite(q_sigma) and q_sigma > 0 else param_sigma
        sigma_map[shock] = sigma
        series = np.asarray(resid[0, :, shock_idx], dtype=float)
        abs_series = np.abs(series)
        max_t = int(np.nanargmax(abs_series))
        value = float(series[max_t])
        sigma_units = value / sigma if math.isfinite(sigma) and sigma > 0 else math.nan
        npas_coordinate = value / (2.0 * BOUND_SIGMA * sigma) if math.isfinite(sigma) and sigma > 0 else math.nan
        rows.append(
            {
                "shock": shock,
                "shock_index": shock_idx,
                "sigma_parameter": param_name,
                "parameter_sigma": finite_float(param_sigma),
                "filter_q_sigma": finite_float(q_sigma),
                "used_sigma": finite_float(sigma),
                "max_abs_time_index": max_t,
                "max_abs_value": finite_float(value),
                "max_abs_sigma_units": finite_float(sigma_units),
                "npas_coordinate_if_bound_sigma_6": finite_float(npas_coordinate),
                "exceeds_6_sigma": bool(math.isfinite(sigma_units) and abs(sigma_units) > BOUND_SIGMA),
                "exceeds_npas_unit_coordinate": bool(math.isfinite(npas_coordinate) and abs(npas_coordinate) > 1.0),
            }
        )
    return rows, sigma_map, q_std


def clip_by_sigma(resid: np.ndarray, shock_names: list[str], sigma_map: dict[str, float], multiplier: float, shocks_to_clip: set[str] | None = None) -> np.ndarray:
    cand = resid.copy()
    for idx, shock in enumerate(shock_names):
        if shocks_to_clip is not None and shock not in shocks_to_clip:
            continue
        sigma = sigma_map.get(shock, math.nan)
        if math.isfinite(sigma) and sigma > 0:
            bound = multiplier * sigma
            cand[:, :, idx] = np.clip(cand[:, :, idx], -bound, bound)
    return cand


def change_rows(label: str, original: np.ndarray, candidate: np.ndarray, shock_names: list[str], cap: int = 200) -> list[dict[str, Any]]:
    delta = candidate - original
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
    base_row = simulate_manual(mod, init, resid, state_names, f"{base_label}_baseline")
    rows.append({"base_candidate": base_label, "mask": "none", **base_row})
    shock_to_idx = {name: idx for idx, name in enumerate(shock_names)}
    for mask_label, shocks in masks:
        cand = resid.copy()
        missing = [shock for shock in shocks if shock not in shock_to_idx]
        for shock in shocks:
            if shock in shock_to_idx:
                cand[:, TINY_MASK_START:TINY_MASK_STOP, shock_to_idx[shock]] = 0.0
        row = simulate_manual(mod, init, cand, state_names, f"{base_label}_{mask_label}")
        row.update({"base_candidate": base_label, "mask": mask_label, "masked_shocks": ",".join(shocks), "missing_shocks": ",".join(missing)})
        rows.append(row)
    return rows


def write_node_card(result: dict[str, Any]) -> None:
    NODE_CARD.parent.mkdir(parents=True, exist_ok=True)
    NODE_CARD.write_text(
        "\n".join(
            [
                "# D147 Node 001: Shock-Extraction Source Contract",
                "",
                f"Verdict: `{result.get('verdict', 'UNKNOWN')}`",
                "",
                "Main decision:",
                result.get("source_contract_decision", "pending"),
                "",
                "Next nodes:",
                *(f"- {item}" for item in result.get("next_nodes", [])),
                "",
                "Nonclaims:",
                "- no independent counterfactual replication",
                "- no committee readiness",
                "- no source YAML/data/model edit",
                "- no claim that the published paper is wrong",
                "",
            ]
        ),
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D147",
        "objective": "source-contract review of B16 extracted shock admissibility before counterfactual mask trust",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "non_claims": [
            "no_independent_counterfactual_replication",
            "no_final_shock_extraction_policy",
            "no_committee_readiness",
            "no_active_lamb_cbl_repair",
            "no_full_bgs_truth",
            "no_synthetic_correctness",
            "no_source_yaml_data_model_edit",
            "no_paper_error_claim",
        ],
    }
    try:
        missing = [rel(path) for path in [PLAN, D132_RUNNER, D144_NPZ, D144_PARAM_TSV, D146_RESULT] if not path.exists()]
        if missing:
            result["verdict"] = "D147_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            return 1

        witnesses = source_witness_rows()
        write_tsv(
            SOURCE_WITNESS_TSV,
            witnesses,
            [
                "role",
                "path",
                "exists",
                "bytes",
                "sha256",
                "mentions_bound_sigma",
                "mentions_biject",
                "mentions_mask",
                "mentions_e_cbl",
                "mentions_e_qe_b",
                "mentions_e_qe_k",
                "mentions_e_r",
            ],
        )

        mod, pars, init, resid, state_names, shock_names, param_names, raw = setup_model()
        shock_rows, sigma_map, q_std = shock_unit_rows(resid, shock_names, raw, param_names, mod)
        write_tsv(
            SHOCK_UNITS_TSV,
            shock_rows,
            [
                "shock",
                "shock_index",
                "sigma_parameter",
                "parameter_sigma",
                "filter_q_sigma",
                "used_sigma",
                "max_abs_time_index",
                "max_abs_value",
                "max_abs_sigma_units",
                "npas_coordinate_if_bound_sigma_6",
                "exceeds_6_sigma",
                "exceeds_npas_unit_coordinate",
            ],
        )

        variants: list[tuple[str, np.ndarray]] = [
            ("original", resid.copy()),
            ("strict_clip_all_to_6_filter_sigma", clip_by_sigma(resid, shock_names, sigma_map, 6.0)),
            ("strict_clip_financial_triplet_to_6_filter_sigma", clip_by_sigma(resid, shock_names, sigma_map, 6.0, {"e_u", "e_lk", "e_cbl"})),
            ("strict_clip_e_u_to_6_filter_sigma", clip_by_sigma(resid, shock_names, sigma_map, 6.0, {"e_u"})),
            ("diagnostic_clip_e_u_to_3_raw", resid.copy()),
        ]
        shock_to_idx = {shock: idx for idx, shock in enumerate(shock_names)}
        if "e_u" in shock_to_idx:
            variants[-1][1][:, :, shock_to_idx["e_u"]] = np.clip(variants[-1][1][:, :, shock_to_idx["e_u"]], -3.0, 3.0)

        variant_rows: list[dict[str, Any]] = []
        change_table: list[dict[str, Any]] = []
        for label, candidate in variants:
            row = simulate_manual(mod, init, candidate, state_names, label)
            row["changed_entries"] = int((np.abs(candidate - resid) > 1e-12).sum())
            variant_rows.append(row)
            change_table.extend(change_rows(label, resid, candidate, shock_names))
            if row["all_finite"] and row["simulate_flag_sum"] == 0 and label != "original":
                np.savez_compressed(
                    OUTPUT / f"d147_{label}_result_dict.npz",
                    pars=pars,
                    init=init,
                    resid=candidate,
                    flags=np.zeros((pars.shape[0],), dtype=int),
                )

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

        strict_candidates = [row for row in variant_rows if row["variant"].startswith("strict_") and row["all_finite"] and row["simulate_flag_sum"] == 0]
        mask_rows: list[dict[str, Any]] = []
        accepted_candidate = ""
        if strict_candidates:
            accepted_candidate = strict_candidates[0]["variant"]
            accepted_resid = dict(variants)[accepted_candidate]
            mask_rows = tiny_mask_preflight(mod, init, accepted_resid, state_names, shock_names, accepted_candidate)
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

        npas_text = SOURCE_FILES["econsieve_npas"].read_text(encoding="utf-8", errors="replace")
        opt_text = SOURCE_FILES["grgrlib_optimize"].read_text(encoding="utf-8", errors="replace")
        author_cf_text = SOURCE_FILES["author_counterfactuals"].read_text(encoding="utf-8", errors="replace")
        bound_sigma_is_hard_cap = "biject=True" in npas_text or "cmaes(func_cmaes, eps0, 0.1" in npas_text and "biject" in npas_text.split("cmaes(func_cmaes", 1)[1].split(")", 1)[0]
        cmaes_default_unbounded = "biject=False" in opt_text and "Whether or not to employ a bijective mapping" in opt_text
        author_masks_match = all(token in author_cf_text for token in ["msk['e_r']['2007Q4':] = 0", "msk['e_cbl'][:] = 0", "msk['e_qe_b'][:] = 0", "msk['e_qe_k'][:] = 0"])

        extreme_rows = sorted(
            shock_rows,
            key=lambda row: abs(float(row["max_abs_sigma_units"])) if isinstance(row["max_abs_sigma_units"], (float, int)) else -1,
            reverse=True,
        )
        top_extreme = extreme_rows[0] if extreme_rows else {}
        if strict_candidates:
            verdict = "D147_SHOCK_EXTRACTION_CONTRACT_ACCEPTS_NONFINAL_COUNTERFACTUAL_PREFLIGHT_CANDIDATE_WITH_NONCLAIMS"
            decision = (
                "Source inspection indicates author extraction used `bound_sigma=6`, but installed NPAS/CMA-ES does not enforce that as a hard box by default. "
                "A strict 6-filter-sigma residual-domain interpretation is therefore a defensible diagnostic repair candidate, not a final extraction policy."
            )
            next_nodes = [
                "rerun extraction with explicit bounded or bijective optimizer contract instead of post-hoc clipping",
                "run broader source-script-style counterfactual masks only after strict extraction-domain baseline is accepted across more draws",
                "investigate pydsge high-level simulate segfault before final code packaging",
                "integrate D147 shock-contract explanation into the human-readable committee report",
            ]
        else:
            verdict = "D147_SHOCK_EXTRACTION_CONTRACT_BLOCKS_COUNTERFACTUAL_PREFLIGHT_WITH_EXACT_NEXT_NODES"
            decision = (
                "Source inspection does not justify a finite strict-domain candidate under the bounded D147 tests. "
                "The rank-0 extracted draw should not be used for counterfactual masks until re-extraction or OBC/domain repair succeeds."
            )
            next_nodes = [
                "rerun extraction with explicit bounded or bijective optimizer contract",
                "inspect OBC/domain transition at the failing state if bounded extraction still fails",
                "defer counterfactual mask diagnostics",
            ]

        result.update(
            {
                "verdict": verdict,
                "source_contract_decision": decision,
                "source_witness_tsv": rel(SOURCE_WITNESS_TSV),
                "shock_units_tsv": rel(SHOCK_UNITS_TSV),
                "variant_summary_tsv": rel(VARIANT_TSV),
                "change_summary_tsv": rel(CHANGE_TSV),
                "tiny_mask_preflight_tsv": rel(MASK_TSV) if mask_rows else "not_run",
                "accepted_nonfinal_candidate": accepted_candidate or "none",
                "top_shock_extreme": top_extreme,
                "bound_sigma_is_hard_cap_by_source": bool(bound_sigma_is_hard_cap),
                "cmaes_default_unbounded_by_source": bool(cmaes_default_unbounded),
                "author_counterfactual_masks_detected": bool(author_masks_match),
                "strict_candidates_finite_zero_flag": [row["variant"] for row in strict_candidates],
                "next_nodes": next_nodes,
                "node_card": rel(NODE_CARD),
            }
        )
        write_node_card(result)
        return 0 if strict_candidates else 2
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D147_SHOCK_EXTRACTION_CONTRACT_BLOCKED_BY_SCRIPT_ERROR"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        result["next_nodes"] = ["repair D147 diagnostic script before interpreting shock-contract evidence"]
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())

