#!/usr/bin/env python3
"""D155 official-mask forced closest-regime approximation diagnostic."""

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
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
D149 = FOUNDATION / "bgs_d149_b16_extraction_reproducibility_and_source_faithful_preflight_2026_06_29"
D151 = FOUNDATION / "bgs_d151_b16_ranked_source_faithful_extraction_and_mask_preflight_2026_06_29"
D152 = FOUNDATION / "bgs_d152_b16_official_cumulative_mask_simulation_semantics_2026_06_29"
D153 = FOUNDATION / "bgs_d153_b16_official_mask_obc_flag_localization_2026_06_29"

D149_RUNNER = D149 / "run/d149_b16_extraction_reproducibility_and_source_faithful_preflight.py"
D152_RUNNER = D152 / "run/d152_b16_official_mask_simulation_semantics.py"
D151_OUTPUT = D151 / "run/output"
D153_EVENTS = D153 / "run/d153_obc_flag_events.tsv"

PLAN = ROOT / "docs/plans/bgs_d155_b16_official_mask_exact_regime_approximation_diagnostic_plan_2026_06_29.md"
RESULT_JSON = RUN / "d155_b16_official_mask_exact_regime_approximation_diagnostic_result.json"
SUMMARY_TSV = RUN / "d155_forced_closest_regime_path_summary.tsv"
VARIABLE_TSV = RUN / "d155_forced_closest_regime_variable_deltas.tsv"
EVENT_TSV = RUN / "d155_flag_event_violation_summary.tsv"
PHASE_RESULT = PKG / "d155_phase_result.md"
GAP_LEDGER = PKG / "d155_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d155.md"
NODE_CARD = PKG / "node_cards/d155_node_001_forced_closest_regime_materiality.md"

PLOT_VARIABLES = ["y", "c", "i", "excess_return_b", "Pi", "excessreturnkb"]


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


def load_epsd(rank: int) -> dict[str, np.ndarray]:
    path = D151_OUTPUT / f"d151_rank{rank}_default_tenkf_npas_epsd.npz"
    z = np.load(path)
    return {key: np.asarray(z[key]) for key in z.files}


def read_events() -> dict[tuple[int, str, int], dict[str, Any]]:
    out: dict[tuple[int, str, int], dict[str, Any]] = {}
    with D153_EVENTS.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            if row.get("horizon") != "source_default_l3_k16":
                continue
            best_pair = row.get("best_pair", "")
            if not best_pair or "," not in best_pair:
                continue
            l_str, k_str = best_pair.split(",", 1)
            key = (int(row["rank"]), row["mask"], int(row["time_index"]))
            out[key] = {
                "best_l": int(l_str),
                "best_k": int(k_str),
                "best_violation_score": float(row["best_violation_score"]),
                "date": row["date"],
                "flag_code": int(row["flag_code"]),
                "returned_l": int(row["returned_l"]),
                "returned_k": int(row["returned_k"]),
            }
    return out


def run_path(
    mod: Any,
    init: np.ndarray,
    resid: np.ndarray,
    par: np.ndarray,
    forced_by_time: dict[int, tuple[int, int]],
) -> tuple[np.ndarray, list[int], list[int], list[int]]:
    set_ok, set_message = d149_mod.simulate_manual.__globals__["set_par_for_transition"](mod, par)
    if not set_ok:
        raise RuntimeError(f"set_par failed: {set_message}")
    states = [np.asarray(init[0], dtype=float).copy()]
    flags: list[int] = []
    ls: list[int] = []
    ks: list[int] = []
    with np.errstate(all="ignore"):
        for time_idx, eps_t in enumerate(np.asarray(resid[0], dtype=float), start=1):
            set_k = forced_by_time.get(time_idx)
            state, (l_val, k_val), flag = mod.t_func(states[-1], eps_t, return_k=True, linear=False, set_k=set_k)
            states.append(np.asarray(state, dtype=float))
            flags.append(int(flag) if isinstance(flag, (int, np.integer, bool, np.bool_)) else int(bool(flag)))
            ls.append(int(l_val))
            ks.append(int(k_val))
    return np.asarray(states, dtype=float).reshape(1, len(states), -1), flags, ls, ks


def variable_delta_rows(mod: Any, rank: int, mask_name: str, base: np.ndarray, forced: np.ndarray) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for var in PLOT_VARIABLES:
        try:
            idx = mod.vix(var)
            delta = np.asarray(forced)[..., idx] - np.asarray(base)[..., idx]
            finite = bool(np.isfinite(delta).all())
            abs_delta = np.abs(delta[np.isfinite(delta)])
            rows.append(
                {
                    "rank": rank,
                    "mask": mask_name,
                    "variable": var,
                    "available": True,
                    "finite_delta": finite,
                    "max_abs_delta": finite_float(np.max(abs_delta)) if abs_delta.size else "",
                    "rms_delta": finite_float(math.sqrt(float(np.mean(abs_delta**2)))) if abs_delta.size else "",
                    "mean_abs_delta": finite_float(np.mean(abs_delta)) if abs_delta.size else "",
                }
            )
        except Exception as exc:  # noqa: BLE001
            rows.append(
                {
                    "rank": rank,
                    "mask": mask_name,
                    "variable": var,
                    "available": False,
                    "finite_delta": False,
                    "max_abs_delta": "",
                    "rms_delta": "",
                    "mean_abs_delta": "",
                    "reason": f"{type(exc).__name__}:{exc}",
                }
            )
    return rows


def write_records(result: dict[str, Any]) -> None:
    NODE_CARD.parent.mkdir(parents=True, exist_ok=True)
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D155 Phase Result: Forced Closest-Regime Approximation Diagnostic",
                "",
                f"Verdict: `{result.get('verdict')}`",
                "",
                result.get("interpretation", ""),
                "",
                "Evidence:",
                f"- Path summary: `{rel(SUMMARY_TSV)}`.",
                f"- Variable deltas: `{rel(VARIABLE_TSV)}`.",
                f"- Event violation summary: `{rel(EVENT_TSV)}`.",
                "",
                "Nonclaims:",
                "- no exact OBC validation",
                "- no final counterfactual replication",
                "- no economic effect-size interpretation",
                "- no paper-error claim",
                "- no source/package/model/data edits",
                "",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D155 Gap Ledger Update",
                "",
                "| gap | D155 status | next action |",
                "| --- | --- | --- |",
                f"| official cumulative mask approximation materiality | `{result.get('verdict')}` | see D155 tables |",
                "| final effect-size claim | still blocked unless exact validation is later provided | write report with approximation/nonclaim boundary |",
                "| exact OBC counterfactual validation | not achieved by forced closest-regime diagnostic | needs comparator or method-level repair |",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior PI Readout: D155",
                "",
                result.get("interpretation", ""),
                "",
                "This diagnostic can only support an approximation label. It does not turn pydsge flag `1` paths into exact OBC solutions.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "\n".join(
            [
                "# D155 Node 001: Forced Closest-Regime Materiality",
                "",
                f"Verdict: `{result.get('verdict')}`",
                "",
                result.get("interpretation", ""),
                "",
            ]
        ),
        encoding="utf-8",
    )


d149_mod: Any
d152_mod: Any


def main() -> int:
    global d149_mod, d152_mod
    parser = argparse.ArgumentParser()
    parser.add_argument("--draws", type=int, default=4)
    args = parser.parse_args()
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D155",
        "objective": "forced closest-regime approximation materiality diagnostic",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "runtime": vars(args),
    }
    try:
        missing = [rel(path) for path in [PLAN, D149_RUNNER, D152_RUNNER, D153_EVENTS] if not path.exists()]
        if missing:
            result["verdict"] = "D155_EXACT_REGIME_APPROXIMATION_DIAGNOSTIC_BLOCKED_WITH_NEXT_NODES"
            result["missing_inputs"] = missing
            result["interpretation"] = "D155 is blocked because required D149/D152/D153 inputs are missing."
            write_records(result)
            return 1
        d149_mod = load_module(D149_RUNNER, "d155_d149")
        d152_mod = load_module(D152_RUNNER, "d155_d152")
        _wrapper, mod, _param_names, loaded = d149_mod.setup_wrapper(linear=False)
        shock_names = [str(x) for x in getattr(mod, "shocks", [])]
        masks = d152_mod.official_masks(mod, shock_names)
        event_map = read_events()
        summary_rows: list[dict[str, Any]] = []
        variable_rows: list[dict[str, Any]] = []
        event_rows: list[dict[str, Any]] = []
        for rank in range(args.draws):
            epsd = load_epsd(rank)
            pars = np.asarray(epsd["pars"], dtype=float)
            init = np.asarray(epsd["init"], dtype=float)
            resid = np.asarray(epsd["resid"], dtype=float)
            for mask_name, mask, _missing in masks:
                masked_resid = d152_mod.apply_mask(resid, mask)
                forced_by_time: dict[int, tuple[int, int]] = {}
                scores: list[float] = []
                for (event_rank, event_mask, time_idx), event in event_map.items():
                    if event_rank == rank and event_mask == mask_name:
                        forced_by_time[time_idx] = (int(event["best_l"]), int(event["best_k"]))
                        scores.append(float(event["best_violation_score"]))
                        event_rows.append(
                            {
                                "rank": rank,
                                "mask": mask_name,
                                "time_index": time_idx,
                                "date": event["date"],
                                "best_l": event["best_l"],
                                "best_k": event["best_k"],
                                "returned_l": event["returned_l"],
                                "returned_k": event["returned_k"],
                                "best_violation_score": event["best_violation_score"],
                            }
                        )
                endogenous, end_flags, end_ls, end_ks = run_path(mod, init, masked_resid, pars[0], {})
                forced, forced_flags, forced_ls, forced_ks = run_path(mod, init, masked_resid, pars[0], forced_by_time)
                delta = forced - endogenous
                finite_delta = bool(np.isfinite(delta).all())
                abs_delta = np.abs(delta[np.isfinite(delta)])
                summary_rows.append(
                    {
                        "rank": rank,
                        "mask": mask_name,
                        "forced_event_count": len(forced_by_time),
                        "endogenous_all_finite": bool(np.isfinite(endogenous).all()),
                        "forced_all_finite": bool(np.isfinite(forced).all()),
                        "endogenous_flag_sum": int(sum(end_flags)),
                        "forced_flag_sum": int(sum(forced_flags)),
                        "forced_flag_sum_at_forced_periods": int(sum(forced_flags[t - 1] for t in forced_by_time)),
                        "max_abs_delta_all_states": finite_float(np.max(abs_delta)) if abs_delta.size else "",
                        "rms_delta_all_states": finite_float(math.sqrt(float(np.mean(abs_delta**2)))) if abs_delta.size else "",
                        "max_best_violation_score": finite_float(max(scores)) if scores else "",
                        "mean_best_violation_score": finite_float(sum(scores) / len(scores)) if scores else "",
                        "small_miss_count_le_0p05": sum(1 for score in scores if score <= 0.05),
                        "small_miss_count_le_0p10": sum(1 for score in scores if score <= 0.10),
                        "material_miss_count_gt_0p25": sum(1 for score in scores if score > 0.25),
                        "finite_delta": finite_delta,
                    }
                )
                variable_rows.extend(variable_delta_rows(mod, rank, mask_name, endogenous, forced))
                write_tsv(
                    SUMMARY_TSV,
                    summary_rows,
                    [
                        "rank",
                        "mask",
                        "forced_event_count",
                        "endogenous_all_finite",
                        "forced_all_finite",
                        "endogenous_flag_sum",
                        "forced_flag_sum",
                        "forced_flag_sum_at_forced_periods",
                        "max_abs_delta_all_states",
                        "rms_delta_all_states",
                        "max_best_violation_score",
                        "mean_best_violation_score",
                        "small_miss_count_le_0p05",
                        "small_miss_count_le_0p10",
                        "material_miss_count_gt_0p25",
                        "finite_delta",
                    ],
                )
                write_tsv(
                    VARIABLE_TSV,
                    variable_rows,
                    ["rank", "mask", "variable", "available", "finite_delta", "max_abs_delta", "rms_delta", "mean_abs_delta", "reason"],
                )
                write_tsv(
                    EVENT_TSV,
                    event_rows,
                    ["rank", "mask", "time_index", "date", "best_l", "best_k", "returned_l", "returned_k", "best_violation_score"],
                )

        official_rows = [row for row in summary_rows if row["mask"] != "baseline"]
        nonfinite_forced = [row for row in official_rows if row["forced_all_finite"] is not True]
        material_rows = [row for row in official_rows if row["material_miss_count_gt_0p25"]]
        max_plot_delta = 0.0
        for row in variable_rows:
            if row.get("available") is True and row.get("mask") != "baseline":
                try:
                    max_plot_delta = max(max_plot_delta, float(row.get("max_abs_delta") or 0.0))
                except Exception:
                    pass
        if nonfinite_forced or material_rows or max_plot_delta > 0.10:
            verdict = "D155_APPROXIMATION_MATERIALITY_BLOCKS_COUNTERFACTUAL_EFFECT_SIZE_CLAIMS"
            interpretation = (
                "D155 found that forcing the closest regime at pydsge-flagged official-mask periods does not provide exact validation and leaves material approximation concerns. "
                "The current evidence supports only author-code runtime reproduction, not final counterfactual effect-size claims."
            )
        else:
            verdict = "D155_FORCED_CLOSEST_REGIME_PATHS_SUPPORT_NARROW_APPROXIMATION_LABEL_ONLY"
            interpretation = (
                "D155 found finite forced-closest-regime paths with small plotted-variable differences. "
                "This supports only a narrow approximation-reproduction label, not exact OBC validation."
            )
        result.update(
            {
                "verdict": verdict,
                "interpretation": interpretation,
                "loaded_shape": list(getattr(loaded, "shape", [])),
                "summary_rows": len(summary_rows),
                "official_nonfinite_forced_rows": len(nonfinite_forced),
                "official_material_violation_rows": len(material_rows),
                "max_official_plot_variable_delta": finite_float(max_plot_delta),
                "summary_tsv": rel(SUMMARY_TSV),
                "variable_tsv": rel(VARIABLE_TSV),
                "event_tsv": rel(EVENT_TSV),
                "phase_result": rel(PHASE_RESULT),
                "gap_ledger_update": rel(GAP_LEDGER),
                "senior_pi_readout": rel(SENIOR_READOUT),
                "node_card": rel(NODE_CARD),
            }
        )
        write_records(result)
        return 0
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D155_EXACT_REGIME_APPROXIMATION_DIAGNOSTIC_BLOCKED_WITH_NEXT_NODES"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        result["interpretation"] = "D155 runner failed before producing interpretable approximation-materiality evidence."
        write_records(result)
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
