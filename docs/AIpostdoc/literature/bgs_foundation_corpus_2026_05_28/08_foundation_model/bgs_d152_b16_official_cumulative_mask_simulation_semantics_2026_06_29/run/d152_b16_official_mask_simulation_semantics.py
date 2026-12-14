#!/usr/bin/env python3
"""D152 B16 official cumulative mask simulation semantics audit."""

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
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
OUTPUT = RUN / "output"
WORKERS = RUN / "worker_results"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D149 = FOUNDATION / "bgs_d149_b16_extraction_reproducibility_and_source_faithful_preflight_2026_06_29"
D151 = FOUNDATION / "bgs_d151_b16_ranked_source_faithful_extraction_and_mask_preflight_2026_06_29"

D149_RUNNER = D149 / "run/d149_b16_extraction_reproducibility_and_source_faithful_preflight.py"
D151_RESULT = D151 / "run/d151_b16_ranked_source_faithful_extraction_and_mask_preflight_result.json"
D151_OUTPUT = D151 / "run/output"

PLAN = ROOT / "docs/plans/bgs_d152_b16_official_cumulative_mask_simulation_semantics_plan_2026_06_29.md"
RESULT_JSON = RUN / "d152_b16_official_mask_simulation_semantics_result.json"
SEMANTICS_TSV = RUN / "d152_official_mask_semantics.tsv"
PLOT_VAR_TSV = RUN / "d152_plot_variable_availability.tsv"
PHASE_RESULT = PKG / "d152_phase_result.md"
GAP_LEDGER = PKG / "d152_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d152.md"
NODE_CARD = PKG / "node_cards/d152_node_001_official_mask_simulation_semantics.md"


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


def load_epsd(rank: int) -> dict[str, np.ndarray]:
    path = D151_OUTPUT / f"d151_rank{rank}_default_tenkf_npas_epsd.npz"
    z = np.load(path)
    return {key: np.asarray(z[key]) for key in z.files}


def official_masks(mod: Any, shock_names: list[str]) -> list[tuple[str, np.ndarray | None, str]]:
    # None means no mask/baseline.
    out: list[tuple[str, np.ndarray | None, str]] = [("baseline", None, "none")]
    data_index = getattr(mod, "data").index
    try:
        start_2007q4 = int(data_index[:-1].slice_indexer("2007Q4", None).start or 0)
    except Exception:
        start_2007q4 = 140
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


def apply_mask(resid: np.ndarray, mask: np.ndarray | None) -> np.ndarray:
    if mask is None:
        return np.asarray(resid, dtype=float).copy()
    return np.where(np.isnan(mask), np.asarray(resid, dtype=float), np.asarray(mask, dtype=float)).reshape(resid.shape)


def manual_continue(mod: Any, init: np.ndarray, resid: np.ndarray, state_names: list[str], par: np.ndarray) -> dict[str, Any]:
    set_ok, set_message = d149_mod.simulate_manual.__globals__["set_par_for_transition"](mod, par)
    states = [np.asarray(init[0], dtype=float).copy()]
    flag_sum = 0
    first_flag_time = -1
    first_nonfinite_time = -1
    first_nonfinite_state = ""
    with np.errstate(all="ignore"):
        for time_idx, eps_t in enumerate(np.asarray(resid[0], dtype=float)):
            state, _lk, flag = mod.t_func(states[-1], eps_t, return_k=True, linear=False)
            state = np.asarray(state, dtype=float)
            flag_int = int(flag) if isinstance(flag, (np.integer, int, bool, np.bool_)) else int(bool(flag))
            flag_sum += flag_int
            if flag_int and first_flag_time < 0:
                first_flag_time = int(time_idx + 1)
            states.append(state)
            if first_nonfinite_time < 0 and not np.isfinite(state).all():
                bad = np.argwhere(~np.isfinite(state))
                idx = int(bad[0][0]) if bad.size else -1
                first_nonfinite_time = int(time_idx + 1)
                first_nonfinite_state = state_names[idx] if 0 <= idx < len(state_names) else f"state_{idx}"
    sim = np.asarray(states, dtype=float).reshape(1, len(states), -1)
    finite_vals = sim[np.isfinite(sim)]
    return {
        "manual_continue_set_par_ok": set_ok,
        "manual_continue_set_par_message": set_message,
        "manual_continue_all_finite": bool(np.isfinite(sim).all()),
        "manual_continue_flag_sum": int(flag_sum),
        "manual_continue_first_flag_time": first_flag_time,
        "manual_continue_first_nonfinite_time": first_nonfinite_time,
        "manual_continue_first_nonfinite_state": first_nonfinite_state,
        "manual_continue_max_abs_finite": finite_float(np.max(np.abs(finite_vals))) if finite_vals.size else "",
    }


def plot_var_rows(mod: Any, sim: np.ndarray | None, rank: int, mask_name: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    variables = ["y", "c", "i", "excess_return_b", "Pi", "excessreturnkb"]
    if sim is None:
        for var in variables:
            rows.append({"rank": rank, "mask": mask_name, "variable": var, "available": False, "finite": False, "max_abs": "", "reason": "no_package_sim"})
        return rows
    for var in variables:
        try:
            idx = mod.vix(var)
            series = np.asarray(sim)[..., idx]
            finite = bool(np.isfinite(series).all())
            max_abs = finite_float(np.max(np.abs(series[np.isfinite(series)]))) if np.isfinite(series).any() else ""
            rows.append({"rank": rank, "mask": mask_name, "variable": var, "available": True, "finite": finite, "max_abs": max_abs, "reason": ""})
        except Exception as exc:  # noqa: BLE001
            rows.append({"rank": rank, "mask": mask_name, "variable": var, "available": False, "finite": False, "max_abs": "", "reason": f"{type(exc).__name__}:{exc}"})
    return rows


def package_simulate(mod: Any, epsd: dict[str, np.ndarray], mask: np.ndarray | None) -> tuple[dict[str, Any], np.ndarray | None]:
    started = time.perf_counter()
    try:
        if mask is None:
            sim, lk, flags = mod.simulate(epsd, verbose=False, debug=True)
        else:
            sim, lk, flags = mod.simulate(source=epsd, mask=mask, verbose=False, debug=True)
        sim = np.asarray(sim)
        flags_arr = np.asarray(flags)
        finite_vals = sim[np.isfinite(sim)]
        return (
            {
                "package_status": "OK",
                "package_seconds": round(time.perf_counter() - started, 6),
                "package_sim_all_finite": bool(np.isfinite(sim).all()),
                "package_flag_sum": int(flags_arr.sum()) if flags_arr.size else 0,
                "package_flags_shape": json.dumps(list(flags_arr.shape)),
                "package_max_abs_finite": finite_float(np.max(np.abs(finite_vals))) if finite_vals.size else "",
                "package_sim_shape": json.dumps(list(sim.shape)),
            },
            sim,
        )
    except Exception as exc:  # noqa: BLE001
        return (
            {
                "package_status": f"ERROR:{type(exc).__name__}:{exc}",
                "package_seconds": round(time.perf_counter() - started, 6),
                "package_sim_all_finite": "",
                "package_flag_sum": "",
                "package_flags_shape": "",
                "package_max_abs_finite": "",
                "package_sim_shape": "",
            },
            None,
        )


def write_records(result: dict[str, Any]) -> None:
    NODE_CARD.parent.mkdir(parents=True, exist_ok=True)
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D152 Phase Result: Official Cumulative Mask Simulation Semantics",
                "",
                f"Verdict: `{result.get('verdict')}`",
                "",
                result.get("interpretation", ""),
                "",
                "Evidence:",
                f"- Simulation semantics table: `{rel(SEMANTICS_TSV)}`.",
                f"- Plot-variable availability: `{rel(PLOT_VAR_TSV)}`.",
                "",
                "Nonclaims:",
                "- no final counterfactual replication",
                "- no economic effect-size interpretation",
                "- no posterior validity claim",
                "- no committee readiness",
                "- no paper-error claim",
                "",
                "Next nodes:",
                *(f"- {item}" for item in result.get("next_nodes", [])),
                "",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D152 Gap Ledger Update",
                "",
                "| gap | D152 status | next action |",
                "| --- | --- | --- |",
                "| official cumulative mask runtime | see semantics table | decide whether flags block scientific claims or require OBC repair |",
                "| author-style package simulate | audited separately from strict manual stop | use package status for runtime, flags for scientific veto |",
                "| counterfactual report | not ready if flags remain | explain flagged paths before effect-size claims |",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior PI Readout: D152",
                "",
                result.get("interpretation", ""),
                "",
            ]
        ),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "\n".join(
            [
                "# D152 Node 001: Official Mask Simulation Semantics",
                "",
                f"Verdict: `{result.get('verdict')}`",
                "",
                result.get("interpretation", ""),
                "",
                "Next nodes:",
                *(f"- {item}" for item in result.get("next_nodes", [])),
                "",
            ]
        ),
        encoding="utf-8",
    )


d149_mod: Any


def main() -> int:
    global d149_mod
    parser = argparse.ArgumentParser()
    parser.add_argument("--draws", type=int, default=4)
    args = parser.parse_args()
    started = time.time()
    for path in (OUTPUT, WORKERS):
        path.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)

    result: dict[str, Any] = {
        "phase": "D152",
        "objective": "official cumulative mask simulation semantics audit",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "runtime": vars(args),
        "non_claims": [
            "no_final_counterfactual_replication",
            "no_economic_effect_size_interpretation",
            "no_posterior_validity_claim",
            "no_committee_readiness",
            "no_paper_error_claim",
        ],
    }
    try:
        missing = [rel(path) for path in [PLAN, D149_RUNNER, D151_RESULT] if not path.exists()]
        if missing:
            result["verdict"] = "D152_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            return 1
        d149_mod = load_module(D149_RUNNER, "d152_d149")
        _wrapper, mod, _param_names, loaded = d149_mod.setup_wrapper(linear=False)
        state_names = [str(x) for x in getattr(mod, "vv", [])]
        shock_names = [str(x) for x in getattr(mod, "shocks", [])]
        masks = official_masks(mod, shock_names)

        semantics_rows: list[dict[str, Any]] = []
        plot_rows: list[dict[str, Any]] = []
        for rank in range(args.draws):
            epsd = load_epsd(rank)
            pars = np.asarray(epsd["pars"], dtype=float)
            init = np.asarray(epsd["init"], dtype=float)
            resid = np.asarray(epsd["resid"], dtype=float)
            for mask_name, mask, missing_shocks in masks:
                masked_resid = apply_mask(resid, mask)
                strict = d149_mod.simulate_manual(mod, init, masked_resid, state_names, f"rank{rank}_{mask_name}_strict", par=pars[0])
                cont = manual_continue(mod, init, masked_resid, state_names, pars[0])
                pkg, sim = package_simulate(mod, epsd, mask)
                row = {
                    "rank": rank,
                    "mask": mask_name,
                    "missing_shocks": missing_shocks,
                    "mask_non_nan_entries": int(np.isfinite(mask).sum()) if mask is not None else 0,
                    "strict_all_finite": strict["all_finite"],
                    "strict_flag_sum_before_stop": strict["simulate_flag_sum"],
                    "strict_first_flag_time": strict["first_flag_time"],
                    "strict_stopped_reason": strict["stopped_reason"],
                    "strict_simulated_time_points": strict["simulated_time_points"],
                    **cont,
                    **pkg,
                }
                semantics_rows.append(row)
                plot_rows.extend(plot_var_rows(mod, sim, rank, mask_name))
                write_tsv(
                    SEMANTICS_TSV,
                    semantics_rows,
                    [
                        "rank",
                        "mask",
                        "missing_shocks",
                        "mask_non_nan_entries",
                        "strict_all_finite",
                        "strict_flag_sum_before_stop",
                        "strict_first_flag_time",
                        "strict_stopped_reason",
                        "strict_simulated_time_points",
                        "manual_continue_set_par_ok",
                        "manual_continue_set_par_message",
                        "manual_continue_all_finite",
                        "manual_continue_flag_sum",
                        "manual_continue_first_flag_time",
                        "manual_continue_first_nonfinite_time",
                        "manual_continue_first_nonfinite_state",
                        "manual_continue_max_abs_finite",
                        "package_status",
                        "package_seconds",
                        "package_sim_all_finite",
                        "package_flag_sum",
                        "package_flags_shape",
                        "package_max_abs_finite",
                        "package_sim_shape",
                    ],
                )
                write_tsv(PLOT_VAR_TSV, plot_rows, ["rank", "mask", "variable", "available", "finite", "max_abs", "reason"])

        package_errors = [row for row in semantics_rows if row["package_status"] != "OK"]
        package_nonfinite = [row for row in semantics_rows if row["package_status"] == "OK" and row["package_sim_all_finite"] is not True]
        package_flags = [row for row in semantics_rows if row["package_status"] == "OK" and int(row["package_flag_sum"]) != 0]
        if not package_errors and not package_nonfinite and package_flags:
            verdict = "D152_OFFICIAL_MASKS_RUNTIME_PASS_BUT_OBC_FLAGS_BLOCK_FINAL_COUNTERFACTUAL_CLAIMS"
            interpretation = (
                "D152 shows the official cumulative mask sequence is mechanically runnable under package simulate for the tested D151 source-faithful paths, "
                "but OBC transition flags remain. Runtime feasibility is improved; final scientific counterfactual claims remain blocked by flagged paths."
            )
            next_nodes = [
                "localize OBC flag families in official cumulative masks",
                "compare whether author paper ignored flags or used different environment/tolerances",
                "do not report counterfactual effect sizes as final until flagged paths are resolved or explicitly defended",
            ]
        elif not package_errors and not package_nonfinite and not package_flags:
            verdict = "D152_OFFICIAL_MASKS_RUNTIME_AND_OBC_FLAG_PREFLIGHT_PASS_WITH_NONCLAIMS"
            interpretation = (
                "D152 package simulate and OBC flag checks passed for official cumulative masks in the bounded sample. "
                "This nominates a larger source-faithful counterfactual run, still without final economic claims."
            )
            next_nodes = [
                "expand source-faithful counterfactual sample size",
                "compute preliminary paper-target summaries with nonclaims",
                "integrate code paths into the report chapter",
            ]
        else:
            verdict = "D152_OFFICIAL_MASK_SIMULATION_SEMANTICS_BLOCKED_WITH_EXACT_NEXT_NODES"
            interpretation = (
                "D152 found package runtime errors or nonfinite package outputs for official cumulative masks. "
                "The failed rows define the next simulation-semantics repair node."
            )
            next_nodes = [
                "localize package simulate errors/nonfinite rows from D152 table",
                "compare manual continue-through versus package simulate for failed rows",
                "do not proceed to effect-size summaries",
            ]
        result.update(
            {
                "verdict": verdict,
                "interpretation": interpretation,
                "loaded_shape": list(getattr(loaded, "shape", [])),
                "tested_rows": len(semantics_rows),
                "package_error_count": len(package_errors),
                "package_nonfinite_count": len(package_nonfinite),
                "package_flagged_count": len(package_flags),
                "semantics_tsv": rel(SEMANTICS_TSV),
                "plot_variable_tsv": rel(PLOT_VAR_TSV),
                "phase_result": rel(PHASE_RESULT),
                "gap_ledger_update": rel(GAP_LEDGER),
                "senior_pi_readout": rel(SENIOR_READOUT),
                "node_card": rel(NODE_CARD),
                "next_nodes": next_nodes,
            }
        )
        write_records(result)
        return 0 if verdict != "D152_OFFICIAL_MASK_SIMULATION_SEMANTICS_BLOCKED_WITH_EXACT_NEXT_NODES" else 2
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D152_BLOCKED_BY_SCRIPT_ERROR"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        result["next_nodes"] = ["repair D152 script before interpreting mask simulation semantics"]
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
