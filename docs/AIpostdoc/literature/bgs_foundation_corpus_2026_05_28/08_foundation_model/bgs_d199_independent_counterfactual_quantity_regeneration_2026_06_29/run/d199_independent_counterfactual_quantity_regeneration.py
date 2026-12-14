#!/usr/bin/env python3
"""D199 independent B16 counterfactual quantity regeneration diagnostic."""

from __future__ import annotations

import argparse
import csv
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
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D149 = FOUNDATION / "bgs_d149_b16_extraction_reproducibility_and_source_faithful_preflight_2026_06_29"
D151 = FOUNDATION / "bgs_d151_b16_ranked_source_faithful_extraction_and_mask_preflight_2026_06_29"
D152 = FOUNDATION / "bgs_d152_b16_official_cumulative_mask_simulation_semantics_2026_06_29"
D140 = FOUNDATION / "bgs_d140_published_counterfactual_target_preflight_2026_06_28"

D149_RUNNER = D149 / "run/d149_b16_extraction_reproducibility_and_source_faithful_preflight.py"
D151_RESULT = D151 / "run/d151_b16_ranked_source_faithful_extraction_and_mask_preflight_result.json"
D151_OUTPUT = D151 / "run/output"
D152_RUNNER = D152 / "run/d152_b16_official_mask_simulation_semantics.py"
D140_RESULT = D140 / "run/counterfactual_preflight_result.json"

PLAN = ROOT / "docs/plans/bgs_d199_independent_counterfactual_quantity_regeneration_plan_2026_06_29.md"
RESULT_JSON = RUN / "d199_independent_counterfactual_quantity_regeneration_result.json"
QUANTITY_TSV = RUN / "d199_independent_quantity_summary.tsv"
DRAW_TSV = RUN / "d199_independent_draw_level_headlines.tsv"
FLAG_TSV = RUN / "d199_obc_flag_veto_ledger.tsv"
COMPARE_TSV = RUN / "d199_d140_comparison.tsv"
PHASE_RESULT = PKG / "d199_phase_result.md"
GAP_LEDGER = PKG / "d199_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d199.md"
NODE_CARD = PKG / "node_cards/d199_node_001_independent_quantity_regeneration.md"

TARGET_VARIABLES = ["y", "c", "i", "excess_return_b", "Pi", "excessreturnkb"]
TARGET_OBSERVABLES = ["Infl", "GZSpread"]
STATE_FACTORS = {
    "y": 1.0,
    "c": 1.0,
    "i": 1.0,
    "excess_return_b": 4.0,
    "Pi": 4.0,
    "excessreturnkb": 4.0,
}
PAPER_HEADLINE = {
    "Infl": -0.89652922667113,
    "i": 7.944702638945252,
    "c": -1.1551950065782763,
}


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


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
        return str(obj)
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
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), check=False, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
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


def scalar_index(value: Any) -> int:
    arr = np.asarray(value)
    if arr.size != 1:
        raise ValueError(f"expected scalar index, got {value}")
    return int(arr.reshape(-1)[0])


def load_epsd(rank: int) -> dict[str, np.ndarray]:
    path = D151_OUTPUT / f"d151_rank{rank}_default_tenkf_npas_epsd.npz"
    z = np.load(path)
    return {key: np.asarray(z[key]) for key in z.files}


def apply_mask(resid: np.ndarray, mask: np.ndarray | None) -> np.ndarray:
    if mask is None:
        return np.asarray(resid, dtype=float).copy()
    return np.where(np.isnan(mask), np.asarray(resid, dtype=float), np.asarray(mask, dtype=float)).reshape(resid.shape)


def package_simulate(mod: Any, epsd: dict[str, np.ndarray], mask: np.ndarray | None) -> tuple[np.ndarray | None, np.ndarray | None, dict[str, Any]]:
    started = time.perf_counter()
    try:
        if mask is None:
            sim, _lk, flags = mod.simulate(epsd, verbose=False, debug=True)
        else:
            sim, _lk, flags = mod.simulate(source=epsd, mask=mask, verbose=False, debug=True)
        sim = np.asarray(sim)
        flags_arr = np.asarray(flags)
        finite_vals = sim[np.isfinite(sim)]
        info = {
            "status": "OK",
            "seconds": round(time.perf_counter() - started, 6),
            "all_finite": bool(np.isfinite(sim).all()),
            "flag_sum": int(flags_arr.sum()) if flags_arr.size else 0,
            "flags_shape": json.dumps(list(flags_arr.shape)),
            "max_abs_finite": finite_float(np.max(np.abs(finite_vals))) if finite_vals.size else "",
            "sim_shape": json.dumps(list(sim.shape)),
        }
        return sim, flags_arr, info
    except Exception as exc:  # noqa: BLE001
        return None, None, {
            "status": f"ERROR:{type(exc).__name__}:{exc}",
            "seconds": round(time.perf_counter() - started, 6),
            "all_finite": "",
            "flag_sum": "",
            "flags_shape": "",
            "max_abs_finite": "",
            "sim_shape": "",
        }


def safe_obs(mod: Any, sim: np.ndarray, pars: np.ndarray) -> tuple[np.ndarray | None, str]:
    try:
        return np.asarray(mod.obs(sim, pars=pars)), "OK"
    except Exception as exc:  # noqa: BLE001
        return None, f"ERROR:{type(exc).__name__}:{exc}"


def summarize_series(series: np.ndarray, date_index: Any) -> dict[str, Any]:
    finite = np.isfinite(series)
    if not finite.any():
        return {
            "mean_max": "nan",
            "mean_max_date": "",
            "mean_min": "nan",
            "mean_min_date": "",
            "mean_start": "nan",
            "mean_end": "nan",
        }
    max_pos = int(np.nanargmax(series))
    min_pos = int(np.nanargmin(series))
    return {
        "mean_max": finite_float(series[max_pos]),
        "mean_max_date": str(date_index[max_pos]) if len(date_index) > max_pos else "",
        "mean_min": finite_float(series[min_pos]),
        "mean_min_date": str(date_index[min_pos]) if len(date_index) > min_pos else "",
        "mean_start": finite_float(series[0]) if len(series) else "nan",
        "mean_end": finite_float(series[-1]) if len(series) else "nan",
    }


def summarize_state_delta(label: str, delta: np.ndarray, mod: Any, date_index: Any, rows: list[dict[str, Any]]) -> None:
    for variable in TARGET_VARIABLES:
        try:
            idx = scalar_index(mod.vix(variable))
            series = STATE_FACTORS[variable] * np.mean(delta, axis=0)[:, idx]
            rows.append({
                "window": "2004Q4_to_end",
                "component": label,
                "target_type": "state",
                "target": variable,
                "scale_factor": STATE_FACTORS[variable],
                **summarize_series(series, date_index),
            })
        except Exception as exc:  # noqa: BLE001
            rows.append({
                "window": "2004Q4_to_end",
                "component": label,
                "target_type": "state",
                "target": variable,
                "scale_factor": STATE_FACTORS[variable],
                "mean_max": "",
                "mean_max_date": "",
                "mean_min": "",
                "mean_min_date": "",
                "mean_start": "",
                "mean_end": "",
                "error": f"{type(exc).__name__}:{exc}",
            })


def summarize_obs_delta(label: str, delta: np.ndarray, mod: Any, date_index: Any, rows: list[dict[str, Any]]) -> None:
    for observable in TARGET_OBSERVABLES:
        try:
            idx = scalar_index(mod.oix(observable))
            series = 4.0 * np.mean(delta, axis=0)[:, idx]
            rows.append({
                "window": "2004Q4_to_end",
                "component": label,
                "target_type": "observable",
                "target": observable,
                "scale_factor": 4.0,
                **summarize_series(series, date_index),
            })
        except Exception as exc:  # noqa: BLE001
            rows.append({
                "window": "2004Q4_to_end",
                "component": label,
                "target_type": "observable",
                "target": observable,
                "scale_factor": 4.0,
                "mean_max": "",
                "mean_max_date": "",
                "mean_min": "",
                "mean_min_date": "",
                "mean_start": "",
                "mean_end": "",
                "error": f"{type(exc).__name__}:{exc}",
            })


def draw_headline_rows(rank: int, sim0: np.ndarray, sim4: np.ndarray, obs0: np.ndarray, obs4: np.ndarray, mod: Any, date_index: Any) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for target, paper_value in PAPER_HEADLINE.items():
        if target == "Infl":
            idx = scalar_index(mod.oix("Infl"))
            series = 4.0 * (obs0[0, :, idx] - obs4[0, :, idx])
            component = "ALL_independent_obs_oim0_minus_oim4"
            target_type = "observable"
        else:
            idx = scalar_index(mod.vix(target))
            series = sim0[0, :, idx] - sim4[0, :, idx]
            component = "ALL_independent_state_sim0_minus_sim4"
            target_type = "state"
        summary = summarize_series(series, date_index)
        rows.append({
            "rank": rank,
            "component": component,
            "target_type": target_type,
            "target": target,
            "paper_author_output_value": paper_value,
            **summary,
        })
    return rows


def write_records(result: dict[str, Any]) -> None:
    NODE_CARD.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# D199 Phase Result: Independent Counterfactual Quantity Regeneration",
        "",
        f"Verdict: `{result.get('verdict')}`",
        "",
        result.get("interpretation", ""),
        "",
        "Evidence:",
        f"- Quantity summary: `{rel(QUANTITY_TSV)}`.",
        f"- Draw-level headline summaries: `{rel(DRAW_TSV)}`.",
        f"- OBC flag veto ledger: `{rel(FLAG_TSV)}`.",
        f"- D140 comparison table: `{rel(COMPARE_TSV)}`.",
        "",
        "Nonclaims:",
        "- no committee readiness",
        "- no final structural counterfactual replication",
        "- no paper-error claim",
        "- no posterior convergence or economic-moment claim",
        "- no full active-CBL/full-54 BGS truth",
        "- no source YAML/data/model edits",
        "",
        "Next nodes:",
        *(f"- {item}" for item in result.get("next_nodes", [])),
        "",
    ]
    PHASE_RESULT.write_text("\n".join(lines), encoding="utf-8")
    GAP_LEDGER.write_text(
        "\n".join([
            "# D199 Gap Ledger Update",
            "",
            "| committee blocker | D199 status | next action |",
            "| --- | --- | --- |",
            "| independent regeneration pipeline | fresh D151/D152-based quantity table produced if verdict is mechanical pass | expand only after flag veto is addressed |",
            "| official effect-size validation | structural claim remains blocked if any OBC flags remain | exact OBC comparator or accepted approximation defense required |",
            "| full-path exact OBC comparator | flag veto ledger localizes active mask/draw flags | continue exact-regime/timing comparator work |",
            "",
        ]),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join([
            "# Senior PI Readout: D199",
            "",
            result.get("interpretation", ""),
            "",
            "The key distinction is mechanical regeneration versus structural validation. D199 can advance the former without closing the latter.",
            "",
        ]),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "\n".join([
            "# D199 Node 001: Independent Quantity Regeneration",
            "",
            f"Verdict: `{result.get('verdict')}`",
            "",
            result.get("interpretation", ""),
            "",
            "Next nodes:",
            *(f"- {item}" for item in result.get("next_nodes", [])),
            "",
        ]),
        encoding="utf-8",
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--draws", type=int, default=4)
    args = parser.parse_args()
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)

    result: dict[str, Any] = {
        "phase": "D199",
        "objective": "independent counterfactual quantity regeneration from D151 paths and D152 official masks",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "runtime": vars(args),
        "non_claims": [
            "no_committee_readiness",
            "no_final_structural_counterfactual_replication",
            "no_paper_error_claim",
            "no_posterior_convergence_or_economic_moment_claim",
            "no_full_active_cbl_or_full54_bgs_truth",
            "no_source_yaml_data_model_edits",
        ],
    }
    try:
        missing = [rel(path) for path in [PLAN, D149_RUNNER, D151_RESULT, D152_RUNNER, D140_RESULT] if not path.exists()]
        if missing:
            result["verdict"] = "D199_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            result["next_nodes"] = ["restore missing D149/D151/D152/D140 inputs"]
            write_records(result)
            return 1

        d149 = load_module(D149_RUNNER, "d199_d149")
        d152 = load_module(D152_RUNNER, "d199_d152")
        _wrapper, mod, _param_names, loaded = d149.setup_wrapper(linear=False)
        state_names = [str(x) for x in getattr(mod, "vv", [])]
        shock_names = [str(x) for x in getattr(mod, "shocks", [])]
        masks = d152.official_masks(mod, shock_names)
        mask_by_name = {name: mask for name, mask, _missing in masks}
        needed_masks = [
            "baseline",
            "official_no_e_r_from_2007q4",
            "official_no_cbl",
            "official_no_cbl_no_qe_b",
            "official_no_cbl_no_qe_b_no_qe_k",
        ]
        if any(name not in mask_by_name for name in needed_masks):
            raise RuntimeError(f"missing official masks: {[name for name in needed_masks if name not in mask_by_name]}")

        sim_by_rank_mask: dict[tuple[int, str], np.ndarray] = {}
        obs_by_rank_mask: dict[tuple[int, str], np.ndarray] = {}
        flag_rows: list[dict[str, Any]] = []
        draw_rows: list[dict[str, Any]] = []
        all_errors: list[str] = []
        for rank in range(args.draws):
            epsd = load_epsd(rank)
            pars = np.asarray(epsd["pars"], dtype=float)
            for mask_name in needed_masks:
                sim, flags, info = package_simulate(mod, epsd, mask_by_name[mask_name])
                row = {
                    "rank": rank,
                    "mask": mask_name,
                    "status": info["status"],
                    "all_finite": info["all_finite"],
                    "flag_sum": info["flag_sum"],
                    "flags_shape": info["flags_shape"],
                    "max_abs_finite": info["max_abs_finite"],
                    "sim_shape": info["sim_shape"],
                    "seconds": info["seconds"],
                    "first_flag_index": "",
                    "obs_status": "",
                    "obs_all_finite": "",
                    "obs_shape": "",
                }
                if flags is not None and np.asarray(flags).size:
                    bad = np.argwhere(np.asarray(flags) != 0)
                    row["first_flag_index"] = json.dumps(bad[0].tolist()) if bad.size else ""
                if sim is None:
                    all_errors.append(f"rank {rank} {mask_name}: {info['status']}")
                else:
                    obs, obs_status = safe_obs(mod, sim, pars)
                    row["obs_status"] = obs_status
                    if obs is None:
                        all_errors.append(f"rank {rank} {mask_name}: {obs_status}")
                    else:
                        row["obs_all_finite"] = bool(np.isfinite(obs).all())
                        row["obs_shape"] = json.dumps(list(obs.shape))
                        if not np.isfinite(obs).all():
                            all_errors.append(f"rank {rank} {mask_name}: nonfinite observables")
                        sim_by_rank_mask[(rank, mask_name)] = sim
                        obs_by_rank_mask[(rank, mask_name)] = obs
                flag_rows.append(row)

            if (rank, "baseline") in sim_by_rank_mask and (rank, "official_no_cbl_no_qe_b_no_qe_k") in sim_by_rank_mask:
                draw_rows.extend(
                    draw_headline_rows(
                        rank,
                        sim_by_rank_mask[(rank, "baseline")],
                        sim_by_rank_mask[(rank, "official_no_cbl_no_qe_b_no_qe_k")],
                        obs_by_rank_mask[(rank, "baseline")],
                        obs_by_rank_mask[(rank, "official_no_cbl_no_qe_b_no_qe_k")],
                        mod,
                        loaded.index,
                    )
                )

        write_tsv(
            FLAG_TSV,
            flag_rows,
            ["rank", "mask", "status", "all_finite", "flag_sum", "flags_shape", "first_flag_index", "max_abs_finite", "sim_shape", "obs_status", "obs_all_finite", "obs_shape", "seconds"],
        )
        write_tsv(
            DRAW_TSV,
            draw_rows,
            ["rank", "component", "target_type", "target", "paper_author_output_value", "mean_max", "mean_max_date", "mean_min", "mean_min_date", "mean_start", "mean_end"],
        )

        # Aggregate only ranks with all needed simulations.
        complete_ranks = [
            rank for rank in range(args.draws)
            if all((rank, name) in sim_by_rank_mask for name in needed_masks)
            and all((rank, name) in obs_by_rank_mask for name in needed_masks)
        ]
        s = loaded.index.slice_indexer("2004Q4", "2020")
        date_index = loaded.index[s]
        quantity_rows: list[dict[str, Any]] = []
        if complete_ranks:
            sim0 = np.concatenate([sim_by_rank_mask[(rank, "baseline")] for rank in complete_ranks], axis=0)[:, s, :]
            sim2 = np.concatenate([sim_by_rank_mask[(rank, "official_no_cbl")] for rank in complete_ranks], axis=0)[:, s, :]
            sim3 = np.concatenate([sim_by_rank_mask[(rank, "official_no_cbl_no_qe_b")] for rank in complete_ranks], axis=0)[:, s, :]
            sim4 = np.concatenate([sim_by_rank_mask[(rank, "official_no_cbl_no_qe_b_no_qe_k")] for rank in complete_ranks], axis=0)[:, s, :]
            obs0 = np.concatenate([obs_by_rank_mask[(rank, "baseline")] for rank in complete_ranks], axis=0)[:, s, :]
            obs2 = np.concatenate([obs_by_rank_mask[(rank, "official_no_cbl")] for rank in complete_ranks], axis=0)[:, s, :]
            obs3 = np.concatenate([obs_by_rank_mask[(rank, "official_no_cbl_no_qe_b")] for rank in complete_ranks], axis=0)[:, s, :]
            obs4 = np.concatenate([obs_by_rank_mask[(rank, "official_no_cbl_no_qe_b_no_qe_k")] for rank in complete_ranks], axis=0)[:, s, :]
            summarize_state_delta("CBL_independent_state_sim0_minus_sim2", sim0 - sim2, mod, date_index, quantity_rows)
            summarize_state_delta("QEB_independent_state_sim2_minus_sim3", sim2 - sim3, mod, date_index, quantity_rows)
            summarize_state_delta("QEK_independent_state_sim3_minus_sim4", sim3 - sim4, mod, date_index, quantity_rows)
            summarize_state_delta("ALL_independent_state_sim0_minus_sim4", sim0 - sim4, mod, date_index, quantity_rows)
            summarize_obs_delta("CBL_independent_obs_oim0_minus_oim2", obs0 - obs2, mod, date_index, quantity_rows)
            summarize_obs_delta("QEB_independent_obs_oim2_minus_oim3", obs2 - obs3, mod, date_index, quantity_rows)
            summarize_obs_delta("QEK_independent_obs_oim3_minus_oim4", obs3 - obs4, mod, date_index, quantity_rows)
            summarize_obs_delta("ALL_independent_obs_oim0_minus_oim4", obs0 - obs4, mod, date_index, quantity_rows)
        write_tsv(
            QUANTITY_TSV,
            quantity_rows,
            ["window", "component", "target_type", "target", "scale_factor", "mean_max", "mean_max_date", "mean_min", "mean_min_date", "mean_start", "mean_end", "error"],
        )

        compare_rows: list[dict[str, Any]] = []
        for target, paper_value in PAPER_HEADLINE.items():
            comp = "ALL_independent_obs_oim0_minus_oim4" if target == "Infl" else "ALL_independent_state_sim0_minus_sim4"
            matches = [row for row in quantity_rows if row.get("target") == target and row.get("component") == comp]
            if matches:
                row = matches[0]
                local_value = row["mean_min"] if target in ("Infl", "c") else row["mean_max"]
                try:
                    diff = float(local_value) - float(paper_value)
                except Exception:
                    diff = math.nan
                compare_rows.append({
                    "target": target,
                    "component": comp,
                    "d140_author_output_value": paper_value,
                    "d199_selected_value": local_value,
                    "d199_selected_date": row["mean_min_date"] if target in ("Infl", "c") else row["mean_max_date"],
                    "difference_d199_minus_d140": finite_float(diff),
                    "comparison_status": "scale_sign_diagnostic_only_flags_veto_structural_claim",
                })
            else:
                compare_rows.append({
                    "target": target,
                    "component": comp,
                    "d140_author_output_value": paper_value,
                    "d199_selected_value": "",
                    "d199_selected_date": "",
                    "difference_d199_minus_d140": "",
                    "comparison_status": "missing_d199_quantity",
                })
        write_tsv(
            COMPARE_TSV,
            compare_rows,
            ["target", "component", "d140_author_output_value", "d199_selected_value", "d199_selected_date", "difference_d199_minus_d140", "comparison_status"],
        )

        flagged_rows = [row for row in flag_rows if row["status"] == "OK" and row["flag_sum"] not in ("", 0)]
        nonfinite_rows = [row for row in flag_rows if row["status"] == "OK" and row["all_finite"] is not True]
        error_rows = [row for row in flag_rows if row["status"] != "OK" or row["obs_status"] not in ("", "OK")]
        if all_errors or error_rows or nonfinite_rows or not complete_ranks:
            verdict = "D199_INDEPENDENT_QUANTITY_REGENERATION_BLOCKED_WITH_EXACT_NEXT_NODES"
            interpretation = (
                "D199 could not produce a complete fresh quantity table for all requested D151 paths. "
                "The flag/error tables identify the next runtime repair node."
            )
            next_nodes = [
                "localize D199 runtime/observable failures from flag ledger",
                "do not compare effect sizes until complete fresh quantity table exists",
            ]
            exit_code = 2
        elif flagged_rows:
            verdict = "D199_INDEPENDENT_QUANTITY_PIPELINE_MECHANICALLY_RUNS_BUT_OBC_FLAGS_VETO_STRUCTURAL_EFFECT_CLAIM"
            interpretation = (
                "D199 produced a fresh D151/D152-based author-headline-style quantity table without using the stored public author result dictionary. "
                "This narrows the independent-regeneration blocker from 'no pipeline' to 'mechanical pipeline exists for a bounded sample'. "
                "However, official-mask simulations still carry OBC transition flags, so D199 does not validate the headline QE/CBL effects as exact structural OBC counterfactuals."
            )
            next_nodes = [
                "continue exact OBC/timing comparator work for the flagged official-mask paths",
                "expand independent quantity regeneration only after the flag veto is resolved or an accepted approximation defense is written",
                "integrate D199 as mechanical regeneration evidence with clear structural nonclaims",
            ]
            exit_code = 0
        else:
            verdict = "D199_INDEPENDENT_QUANTITY_PIPELINE_AND_OBC_FLAG_PREFLIGHT_PASS_WITH_NONCLAIMS"
            interpretation = (
                "D199 produced a fresh D151/D152-based quantity table and no OBC flags appeared in the bounded sample. "
                "This nominates a larger independent regeneration run, still without committee-readiness claims."
            )
            next_nodes = [
                "expand source-faithful independent regeneration sample size",
                "compare against D140 author-output target under a reviewed posterior-sample contract",
            ]
            exit_code = 0

        result.update({
            "verdict": verdict,
            "interpretation": interpretation,
            "loaded_shape": list(getattr(loaded, "shape", [])),
            "requested_draws": args.draws,
            "complete_ranks": complete_ranks,
            "complete_rank_count": len(complete_ranks),
            "tested_mask_rows": len(flag_rows),
            "flagged_mask_rows": len(flagged_rows),
            "nonfinite_mask_rows": len(nonfinite_rows),
            "error_rows": len(error_rows),
            "quantity_rows": len(quantity_rows),
            "quantity_tsv": rel(QUANTITY_TSV),
            "draw_tsv": rel(DRAW_TSV),
            "flag_tsv": rel(FLAG_TSV),
            "compare_tsv": rel(COMPARE_TSV),
            "phase_result": rel(PHASE_RESULT),
            "gap_ledger_update": rel(GAP_LEDGER),
            "senior_pi_readout": rel(SENIOR_READOUT),
            "node_card": rel(NODE_CARD),
            "next_nodes": next_nodes,
        })
        write_records(result)
        return exit_code
    except Exception as exc:  # noqa: BLE001
        result.update({
            "verdict": "D199_BLOCKED_BY_SCRIPT_ERROR",
            "error_type": type(exc).__name__,
            "error": str(exc),
            "traceback_tail": traceback.format_exc().splitlines()[-40:],
            "next_nodes": ["repair D199 script before interpreting independent regeneration evidence"],
        })
        write_records(result)
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
