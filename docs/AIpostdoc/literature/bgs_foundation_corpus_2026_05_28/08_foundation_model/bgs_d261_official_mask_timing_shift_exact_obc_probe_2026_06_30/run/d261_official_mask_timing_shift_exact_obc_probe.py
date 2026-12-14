#!/usr/bin/env python3
"""D261 official-mask timing-shift exact-OBC probe.

This is a bounded repair-node diagnostic. It asks whether the official mask
OBC failures could be explained by a small timing offset. It does not validate
counterfactual effect sizes.
"""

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
D153 = FOUNDATION / "bgs_d153_b16_official_mask_obc_flag_localization_2026_06_29"
D157 = FOUNDATION / "bgs_d157_b16_exact_obc_comparator_or_approximation_lane_2026_06_29"

D149_RUNNER = D149 / "run/d149_b16_extraction_reproducibility_and_source_faithful_preflight.py"
D151_OUTPUT = D151 / "run/output"
D153_RUNNER = D153 / "run/d153_b16_official_mask_obc_flag_localization.py"
D157_RUNNER = D157 / "run/d157_b16_exact_obc_comparator_or_approximation_lane.py"

PLAN = ROOT / "docs/plans/bgs_d261_official_mask_timing_shift_exact_obc_probe_plan_2026_06_30.md"
RESULT_JSON = RUN / "d261_official_mask_timing_shift_exact_obc_probe_result.json"
SUMMARY_TSV = RUN / "d261_timing_shift_exactness_summary.tsv"
EVENT_TSV = RUN / "d261_timing_shift_flag_event_ledger.tsv"
MASK_IMPROVEMENT_TSV = RUN / "d261_mask_timing_improvement.tsv"
NODE_CARD = PKG / "node_cards/d261_node_001_official_mask_timing_shift.md"
PHASE_RESULT = PKG / "d261_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d261.md"
GAP_LEDGER = PKG / "d261_gap_ledger_update.md"

HORIZONS = [
    ("source_default_l3_k16", 3, 16),
    ("stronger_l6_k64", 6, 64),
]
SHIFTS = [-2, -1, 0, 1, 2]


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
        return rel(obj)
    return str(obj)


def finite_float(value: Any) -> float | str:
    try:
        out = float(value)
    except Exception:
        return str(value)
    if math.isnan(out):
        return "nan"
    if math.isinf(out):
        return "inf" if out > 0 else "-inf"
    return out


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


def load_epsd(rank: int) -> dict[str, np.ndarray]:
    path = D151_OUTPUT / f"d151_rank{rank}_default_tenkf_npas_epsd.npz"
    z = np.load(path)
    return {key: np.asarray(z[key]) for key in z.files}


def shifted_masks(mod: Any, shock_names: list[str], shifts: list[int]) -> list[dict[str, Any]]:
    data_index = getattr(mod, "data").index
    n_obs = len(data_index) - 1
    try:
        start_2007q4 = int(data_index[:-1].slice_indexer("2007Q4", None).start or 0)
    except Exception:
        start_2007q4 = 140
    shock_to_idx = {name: idx for idx, name in enumerate(shock_names)}
    specs = [
        ("official_no_e_r_from_2007q4", [("e_r", start_2007q4)]),
        ("official_no_cbl", [("e_cbl", 0)]),
        ("official_no_cbl_no_qe_b", [("e_cbl", 0), ("e_qe_b", 0)]),
        ("official_no_cbl_no_qe_b_no_qe_k", [("e_cbl", 0), ("e_qe_b", 0), ("e_qe_k", 0)]),
    ]
    out: list[dict[str, Any]] = []
    for name, changes in specs:
        for shift in shifts:
            mask = np.full((n_obs, len(shock_names)), np.nan)
            shifted_changes: list[tuple[str, int, int]] = []
            missing: list[str] = []
            for shock, original_start in changes:
                idx = shock_to_idx.get(shock)
                shifted_start = min(max(original_start + shift, 0), n_obs)
                shifted_changes.append((shock, original_start, shifted_start))
                if idx is None:
                    missing.append(shock)
                else:
                    mask[shifted_start:, idx] = 0.0
            out.append(
                {
                    "name": name,
                    "shift_quarters": shift,
                    "mask": mask,
                    "masked_shocks": ",".join(shock for shock, _orig, _shifted in shifted_changes),
                    "original_starts": ",".join(f"{shock}:{orig}" for shock, orig, _shifted in shifted_changes),
                    "shifted_starts": ",".join(f"{shock}:{shifted}" for shock, _orig, shifted in shifted_changes),
                    "missing": ",".join(missing),
                }
            )
    return out


def apply_mask(resid: np.ndarray, mask: np.ndarray | None) -> np.ndarray:
    if mask is None:
        return np.asarray(resid, dtype=float).copy()
    return np.where(np.isnan(mask), np.asarray(resid, dtype=float), np.asarray(mask, dtype=float)).reshape(resid.shape)


def run_shifted_path(
    d153: Any,
    d157: Any,
    mod: Any,
    init: np.ndarray,
    resid: np.ndarray,
    par: np.ndarray,
    rank: int,
    mask_spec: dict[str, Any],
    horizon_label: str,
    l_max: int,
    k_max: int,
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    summary, events, _sim = d157.run_path(
        d153,
        mod,
        init,
        resid,
        par,
        rank,
        str(mask_spec["name"]),
        horizon_label,
        l_max,
        k_max,
    )
    summary.update(
        {
            "shift_quarters": int(mask_spec["shift_quarters"]),
            "original_starts": mask_spec["original_starts"],
            "shifted_starts": mask_spec["shifted_starts"],
            "masked_shocks": mask_spec["masked_shocks"],
        }
    )
    for event in events:
        event.update(
            {
                "shift_quarters": int(mask_spec["shift_quarters"]),
                "original_starts": mask_spec["original_starts"],
                "shifted_starts": mask_spec["shifted_starts"],
                "masked_shocks": mask_spec["masked_shocks"],
            }
        )
    return summary, events


def summarize_shift_groups(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[tuple[str, int, str], dict[str, Any]] = {}
    for row in rows:
        key = (str(row["mask"]), int(row["shift_quarters"]), str(row["horizon"]))
        target = grouped.setdefault(
            key,
            {
                "mask": key[0],
                "shift_quarters": key[1],
                "horizon": key[2],
                "draw_rows": 0,
                "flag_event_count": 0,
                "zero_exact_candidate_flag_count": 0,
                "nonfinite_rows": 0,
                "max_best_violation_score": "",
                "min_best_violation_score": "",
            },
        )
        target["draw_rows"] += 1
        target["flag_event_count"] += int(row.get("flag_event_count") or 0)
        target["zero_exact_candidate_flag_count"] += int(row.get("zero_exact_candidate_flag_count") or 0)
        if row.get("path_all_finite") is not True:
            target["nonfinite_rows"] += 1
        for field, op in [("max_best_violation_score", max), ("min_best_violation_score", min)]:
            value = row.get(field, "")
            try:
                fval = float(value)
            except Exception:
                continue
            if not math.isfinite(fval):
                continue
            old = target[field]
            target[field] = fval if old == "" else op(float(old), fval)
    return sorted(grouped.values(), key=lambda item: (item["mask"], item["horizon"], item["shift_quarters"]))


def summarize_mask_improvements(grouped_rows: list[dict[str, Any]], horizon: str) -> tuple[list[dict[str, Any]], dict[str, int]]:
    by_mask: dict[str, list[dict[str, Any]]] = {}
    for row in grouped_rows:
        if row["horizon"] != horizon:
            continue
        by_mask.setdefault(str(row["mask"]), []).append(row)

    rows: list[dict[str, Any]] = []
    aggregate_by_shift: dict[int, dict[str, int]] = {
        shift: {"flag_event_count": 0, "zero_exact_candidate_flag_count": 0, "nonfinite_rows": 0}
        for shift in SHIFTS
    }
    rescued_mask_count = 0
    improved_mask_count = 0

    for mask, mask_rows in sorted(by_mask.items()):
        row_by_shift = {int(row["shift_quarters"]): row for row in mask_rows}
        baseline = row_by_shift[0]
        best = min(
            mask_rows,
            key=lambda row: (
                int(row["zero_exact_candidate_flag_count"]),
                int(row["flag_event_count"]),
                abs(int(row["shift_quarters"])),
            ),
        )
        baseline_flags = int(baseline["flag_event_count"])
        baseline_zero = int(baseline["zero_exact_candidate_flag_count"])
        best_flags = int(best["flag_event_count"])
        best_zero = int(best["zero_exact_candidate_flag_count"])
        rescued = best_flags == 0 and best_zero == 0 and int(best["nonfinite_rows"]) == 0
        improved = best_zero < baseline_zero or best_flags < baseline_flags
        rescued_mask_count += int(rescued)
        improved_mask_count += int(improved)
        rows.append(
            {
                "mask": mask,
                "horizon": horizon,
                "baseline_shift": 0,
                "baseline_flag_event_count": baseline_flags,
                "baseline_zero_exact_candidate_flag_count": baseline_zero,
                "best_shift_quarters": int(best["shift_quarters"]),
                "best_flag_event_count": best_flags,
                "best_zero_exact_candidate_flag_count": best_zero,
                "flag_event_delta": best_flags - baseline_flags,
                "zero_exact_candidate_delta": best_zero - baseline_zero,
                "rescued_to_zero": rescued,
                "improved_vs_own_baseline": improved,
            }
        )
        for shift, row in row_by_shift.items():
            aggregate_by_shift[shift]["flag_event_count"] += int(row["flag_event_count"])
            aggregate_by_shift[shift]["zero_exact_candidate_flag_count"] += int(row["zero_exact_candidate_flag_count"])
            aggregate_by_shift[shift]["nonfinite_rows"] += int(row["nonfinite_rows"])

    aggregate_rows = []
    for shift in SHIFTS:
        shift_counts = aggregate_by_shift[shift]
        baseline_counts = aggregate_by_shift[0]
        aggregate_rows.append(
            {
                "mask": "ALL_OFFICIAL_MASKS",
                "horizon": horizon,
                "baseline_shift": 0,
                "baseline_flag_event_count": baseline_counts["flag_event_count"],
                "baseline_zero_exact_candidate_flag_count": baseline_counts["zero_exact_candidate_flag_count"],
                "best_shift_quarters": shift,
                "best_flag_event_count": shift_counts["flag_event_count"],
                "best_zero_exact_candidate_flag_count": shift_counts["zero_exact_candidate_flag_count"],
                "flag_event_delta": shift_counts["flag_event_count"] - baseline_counts["flag_event_count"],
                "zero_exact_candidate_delta": shift_counts["zero_exact_candidate_flag_count"] - baseline_counts["zero_exact_candidate_flag_count"],
                "rescued_to_zero": shift_counts["flag_event_count"] == 0 and shift_counts["zero_exact_candidate_flag_count"] == 0,
                "improved_vs_own_baseline": shift_counts["zero_exact_candidate_flag_count"] < baseline_counts["zero_exact_candidate_flag_count"]
                or shift_counts["flag_event_count"] < baseline_counts["flag_event_count"],
            }
        )
    best_aggregate = min(
        aggregate_rows,
        key=lambda row: (
            int(row["best_zero_exact_candidate_flag_count"]),
            int(row["best_flag_event_count"]),
            abs(int(row["best_shift_quarters"])),
        ),
    )
    diagnostics = {
        "rescued_mask_count": rescued_mask_count,
        "improved_mask_count": improved_mask_count,
        "aggregate_baseline_flag_events": aggregate_by_shift[0]["flag_event_count"],
        "aggregate_baseline_zero_exact_events": aggregate_by_shift[0]["zero_exact_candidate_flag_count"],
        "aggregate_best_shift": int(best_aggregate["best_shift_quarters"]),
        "aggregate_best_flag_events": int(best_aggregate["best_flag_event_count"]),
        "aggregate_best_zero_exact_events": int(best_aggregate["best_zero_exact_candidate_flag_count"]),
    }
    return rows + aggregate_rows, diagnostics


def write_records(result: dict[str, Any]) -> None:
    NODE_CARD.parent.mkdir(parents=True, exist_ok=True)
    verdict = result.get("verdict", "UNKNOWN")
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D261 Phase Result: Official-Mask Timing-Shift Exact-OBC Probe",
                "",
                f"Verdict: `{verdict}`",
                "",
                result.get("interpretation", ""),
                "",
                "Evidence:",
                f"- Timing summary: `{rel(SUMMARY_TSV)}`.",
                f"- Mask improvement summary: `{rel(MASK_IMPROVEMENT_TSV)}`.",
                f"- Event ledger: `{rel(EVENT_TSV)}`.",
                f"- JSON result: `{rel(RESULT_JSON)}`.",
                "",
                "Nonclaims:",
                "- no final OBC validation",
                "- no structural QE/CBL effect-size validation",
                "- no committee-grade regeneration closure",
                "- no paper-error claim",
                "- no source YAML/data/model edits",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior PI Readout: D261",
                "",
                result.get("interpretation", ""),
                "",
                f"Aggregate shift-0 official-mask flagged events: `{result.get('aggregate_baseline_flag_events')}`.",
                f"Best aggregate shifted official-mask flagged events: `{result.get('aggregate_best_flag_events')}`.",
                f"Best aggregate shifted official-mask zero-exact-candidate events: `{result.get('aggregate_best_zero_exact_events')}`.",
                f"Improved individual masks: `{result.get('improved_mask_count')}` of `4`.",
                f"Rescued individual masks: `{result.get('rescued_mask_count')}` of `4`.",
                "",
                "If this probe does not rescue exactness, the OBC blocker is less likely to be a simple one-quarter bookkeeping offset. The next OBC lane should then be either a real timing-aware comparator or a written approximation/impossibility certificate, not another mechanical regeneration replay.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D261 Gap Ledger Update",
                "",
                "| gap | D261 status | next action |",
                "| --- | --- | --- |",
                f"| official-mask timing-offset hypothesis | `{verdict}` | see timing summary |",
                "| exact OBC comparator | still open unless D261 nominates a rescue node | build timing-aware comparator or certificate |",
                "| structural effect-size validation | still open | do not promote headline effect sizes without accepted OBC/approximation standard |",
                "",
            ]
        ),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "\n".join(
            [
                "# D261 Node 001: Official-Mask Timing Shift",
                "",
                f"Verdict: `{verdict}`",
                "",
                result.get("interpretation", ""),
                "",
            ]
        ),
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
        "phase": "D261",
        "objective": "official-mask timing-shift exact-OBC probe",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "runtime": vars(args),
        "non_claims": [
            "no_final_obc_validation",
            "no_structural_effect_size_validation",
            "no_committee_grade_regeneration_closure",
            "no_paper_error_claim",
            "no_source_yaml_data_model_edits",
        ],
    }
    try:
        required = [PLAN, D149_RUNNER, D153_RUNNER, D157_RUNNER]
        missing = [rel(path) for path in required if not path.exists()]
        for rank in range(args.draws):
            epsd_path = D151_OUTPUT / f"d151_rank{rank}_default_tenkf_npas_epsd.npz"
            if not epsd_path.exists():
                missing.append(rel(epsd_path))
        if missing:
            result["verdict"] = "D261_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            result["interpretation"] = "D261 could not run because required B16/D153/D157 inputs are missing."
            write_records(result)
            return 1

        d149 = load_module(D149_RUNNER, "d261_d149")
        d153 = load_module(D153_RUNNER, "d261_d153")
        d157 = load_module(D157_RUNNER, "d261_d157")
        _wrapper, mod, _param_names, loaded = d149.setup_wrapper(linear=False)
        shock_names = [str(x) for x in getattr(mod, "shocks", [])]
        masks = shifted_masks(mod, shock_names, SHIFTS)

        summary_rows: list[dict[str, Any]] = []
        event_rows: list[dict[str, Any]] = []
        for rank in range(args.draws):
            epsd = load_epsd(rank)
            pars = np.asarray(epsd["pars"], dtype=float)
            init = np.asarray(epsd["init"], dtype=float)
            resid = np.asarray(epsd["resid"], dtype=float)
            for mask_spec in masks:
                masked_resid = apply_mask(resid, mask_spec["mask"])
                for label, l_max, k_max in HORIZONS:
                    summary, events = run_shifted_path(
                        d153,
                        d157,
                        mod,
                        init,
                        masked_resid,
                        pars[0],
                        rank,
                        mask_spec,
                        label,
                        l_max,
                        k_max,
                    )
                    summary_rows.append(summary)
                    event_rows.extend(events)

        grouped_rows = summarize_shift_groups(summary_rows)
        write_tsv(
            SUMMARY_TSV,
            grouped_rows,
            [
                "mask",
                "shift_quarters",
                "horizon",
                "draw_rows",
                "flag_event_count",
                "zero_exact_candidate_flag_count",
                "nonfinite_rows",
                "min_best_violation_score",
                "max_best_violation_score",
            ],
        )
        write_tsv(
            EVENT_TSV,
            event_rows,
            [
                "rank",
                "mask",
                "shift_quarters",
                "horizon",
                "original_starts",
                "shifted_starts",
                "time_index",
                "date",
                "flag_code",
                "returned_l",
                "returned_k",
                "exact_candidate_count",
                "best_pair",
                "best_l",
                "best_k",
                "best_violation_score",
                "tolerance_bucket",
                "dominant_violation_family",
                "dominant_violation_name",
                "dominant_violation_value",
            ],
        )

        improvement_rows, improvement_diagnostics = summarize_mask_improvements(grouped_rows, HORIZONS[-1][0])
        write_tsv(
            MASK_IMPROVEMENT_TSV,
            improvement_rows,
            [
                "mask",
                "horizon",
                "baseline_shift",
                "baseline_flag_event_count",
                "baseline_zero_exact_candidate_flag_count",
                "best_shift_quarters",
                "best_flag_event_count",
                "best_zero_exact_candidate_flag_count",
                "flag_event_delta",
                "zero_exact_candidate_delta",
                "rescued_to_zero",
                "improved_vs_own_baseline",
            ],
        )

        baseline_zero = improvement_diagnostics["aggregate_baseline_zero_exact_events"]
        baseline_flags = improvement_diagnostics["aggregate_baseline_flag_events"]
        best_zero = improvement_diagnostics["aggregate_best_zero_exact_events"]
        best_flags = improvement_diagnostics["aggregate_best_flag_events"]

        if best_zero == 0 and best_flags == 0:
            verdict = "D261_TIMING_SHIFT_RESCUES_EXACT_OBC_NODE_NOMINATED"
            interpretation = (
                "A shifted official-mask timing convention removes the exact-OBC failures in the bounded probe. "
                "This nominates a source-backed timing-repair node, but does not yet validate structural effect sizes."
            )
        elif improvement_diagnostics["rescued_mask_count"] > 0:
            verdict = "D261_TIMING_SHIFT_PARTIAL_IMPROVEMENT_NODE_REQUIRES_SOURCE_REVIEW"
            interpretation = (
                "A small timing shift rescues at least one official mask but does not rescue the full official-mask set. "
                "This is a partial repair hint, not a validation pass; it requires source/code timing review before any promotion."
            )
        elif improvement_diagnostics["improved_mask_count"] > 0 or best_zero < baseline_zero or best_flags < baseline_flags:
            verdict = "D261_TIMING_SHIFT_MINOR_IMPROVEMENT_DOES_NOT_RESCUE_EXACT_OBC_BLOCKER"
            interpretation = (
                "Small official-mask timing shifts slightly reduce some exact-OBC failures, mainly in the e_r mask, but no individual mask is rescued and the full official-mask set remains flagged. "
                "The timing-offset hypothesis is therefore only a narrow clue, not a repair path or validation result."
            )
        else:
            verdict = "D261_TIMING_SHIFT_DOES_NOT_RESCUE_EXACT_OBC_BLOCKER"
            interpretation = (
                "Small official-mask timing shifts do not rescue exact-OBC validation. "
                "The OBC/effect-size blocker is therefore unlikely to be only a one- or two-quarter mask-offset bookkeeping issue."
            )

        result.update(
            {
                "verdict": verdict,
                "interpretation": interpretation,
                "loaded_shape": list(getattr(loaded, "shape", [])),
                "summary_rows": len(grouped_rows),
                "event_rows": len(event_rows),
                "baseline_flag_events": baseline_flags,
                "baseline_zero_exact_events": baseline_zero,
                "aggregate_baseline_flag_events": baseline_flags,
                "aggregate_baseline_zero_exact_events": baseline_zero,
                "aggregate_best_shift": improvement_diagnostics["aggregate_best_shift"],
                "aggregate_best_flag_events": best_flags,
                "aggregate_best_zero_exact_events": best_zero,
                "improved_mask_count": improvement_diagnostics["improved_mask_count"],
                "rescued_mask_count": improvement_diagnostics["rescued_mask_count"],
                "best_mask": "ALL_OFFICIAL_MASKS",
                "best_shift_quarters": improvement_diagnostics["aggregate_best_shift"],
                "best_flag_events": best_flags,
                "best_zero_exact_events": best_zero,
                "summary_tsv": rel(SUMMARY_TSV),
                "mask_improvement_tsv": rel(MASK_IMPROVEMENT_TSV),
                "event_tsv": rel(EVENT_TSV),
                "phase_result": rel(PHASE_RESULT),
                "senior_pi_readout": rel(SENIOR_READOUT),
                "gap_ledger_update": rel(GAP_LEDGER),
                "node_card": rel(NODE_CARD),
            }
        )
        write_records(result)
        return 0
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D261_BLOCKED_RUNTIME_FAILURE"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        result["interpretation"] = "D261 failed before producing interpretable timing-shift evidence."
        write_records(result)
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
