#!/usr/bin/env python3
"""Classify D157 official-mask exact-OBC failures by violation family."""

from __future__ import annotations

import csv
import json
import math
import platform
import subprocess
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
D157 = FOUNDATION / "bgs_d157_b16_exact_obc_comparator_or_approximation_lane_2026_06_29"

PLAN = ROOT / "docs/plans/bgs_d160_official_mask_obc_failure_classifier_plan_2026_06_29.md"
D157_SUMMARY = D157 / "run/d157_horizon_exactness_summary.tsv"
D157_EVENTS = D157 / "run/d157_flag_event_tolerance_ledger.tsv"
D157_DELTAS = D157 / "run/d157_source_vs_stronger_horizon_path_delta.tsv"

RESULT_JSON = RUN / "d160_official_mask_obc_failure_classifier_result.json"
FAMILY_TSV = RUN / "d160_violation_family_summary.tsv"
MASK_HORIZON_TSV = RUN / "d160_mask_horizon_summary.tsv"
DATE_TSV = RUN / "d160_flagged_date_summary.tsv"
NEXT_NODE_MD = PKG / "d160_next_comparator_node.md"
PHASE_RESULT = PKG / "d160_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d160.md"
GAP_LEDGER = PKG / "d160_gap_ledger_update.md"

OFFICIAL_PREFIX = "official_"
SOURCE_HORIZON = "source_default_l3_k16"
STRONG_HORIZON = "stronger_l6_k64"


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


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


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def as_float(value: Any) -> float | None:
    try:
        out = float(value)
    except Exception:
        return None
    if not math.isfinite(out):
        return None
    return out


def max_numeric(rows: list[dict[str, str]], field: str) -> float | None:
    best: float | None = None
    for row in rows:
        value = as_float(row.get(field, ""))
        if value is not None:
            best = value if best is None else max(best, value)
    return best


def mean(values: list[float]) -> float | str:
    if not values:
        return ""
    return sum(values) / len(values)


def classify_next_node(
    family_counts: Counter[str],
    strong_flagged_rows: int,
    max_plot_delta: float | None,
    official_exact_candidates: int,
) -> tuple[str, str]:
    if strong_flagged_rows == 0 and (max_plot_delta is None or max_plot_delta <= 0.10):
        return (
            "exact_validation_reopen_node",
            "Strong horizon removed official flags and path deltas are not material. Reopen exact-validation gate.",
        )
    if official_exact_candidates > 0:
        return (
            "regime_selection_or_tolerance_node",
            "Some exact candidates exist in the ledger. Inspect why pydsge selected fallback despite available candidates.",
        )
    dominant = family_counts.most_common(1)[0][0] if family_counts else "none"
    if "binding condition" in dominant:
        return (
            "binding_inequality_comparator_node",
            "Dominant failures are binding-condition violations. Build a comparator around the notional-rate/lower-bound inequality and policy-mask timing.",
        )
    if "exit condition" in dominant:
        return (
            "exit_spell_comparator_node",
            "Dominant failures are exit-condition violations. Build a comparator around terminal spell length, forward horizon, and post-spell relaxation.",
        )
    if "relaxation condition" in dominant:
        return (
            "relaxation_condition_comparator_node",
            "Dominant failures are relaxation-condition violations. Inspect the unconstrained-rate recovery condition and post-mask shock/state timing.",
        )
    if "entry condition" in dominant:
        return (
            "entry_timing_comparator_node",
            "Dominant failures are entry-condition violations. Inspect timing of lower-bound entry and shock masks.",
        )
    return (
        "mixed_failure_comparator_node",
        "Failures are mixed. Build an event-level comparator before trying new horizons.",
    )


def main() -> int:
    started = time.time()
    result: dict[str, Any] = {
        "phase": "D160",
        "objective": "official-mask OBC failure classification",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "non_claims": [
            "no_exact_obc_validation_claim",
            "no_paper_error_accusation",
            "no_source_yaml_data_model_package_edits",
            "no_unbounded_mcmc",
            "no_final_committee_ready_report",
        ],
    }

    missing = [path for path in [PLAN, D157_SUMMARY, D157_EVENTS, D157_DELTAS] if not path.exists()]
    if missing:
        result.update(
            {
                "verdict": "D160_BLOCKED_MISSING_D157_INPUTS",
                "missing": [rel(path) for path in missing],
                "run_seconds": round(time.time() - started, 3),
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return 1

    summary_rows = read_tsv(D157_SUMMARY)
    event_rows = read_tsv(D157_EVENTS)
    delta_rows = read_tsv(D157_DELTAS)
    official_summary = [row for row in summary_rows if row.get("mask", "").startswith(OFFICIAL_PREFIX)]
    official_events = [row for row in event_rows if row.get("mask", "").startswith(OFFICIAL_PREFIX)]

    family_counts: Counter[str] = Counter()
    family_scores: defaultdict[str, list[float]] = defaultdict(list)
    mask_horizon: dict[tuple[str, str], dict[str, Any]] = {}
    date_counts: Counter[tuple[str, str]] = Counter()
    date_families: defaultdict[tuple[str, str], Counter[str]] = defaultdict(Counter)
    exact_candidate_total = 0

    for row in official_events:
        family = row.get("dominant_violation_name") or "unknown"
        family_counts[family] += 1
        score = as_float(row.get("best_violation_score", ""))
        if score is not None:
            family_scores[family].append(score)
        exact_candidate_total += int(row.get("exact_candidate_count") or 0)
        key = (row.get("date", ""), row.get("horizon", ""))
        date_counts[key] += 1
        date_families[key][family] += 1

    for row in official_summary:
        key = (row.get("mask", ""), row.get("horizon", ""))
        mask_horizon[key] = {
            "mask": key[0],
            "horizon": key[1],
            "draw_rows": int(mask_horizon.get(key, {}).get("draw_rows", 0)) + 1,
            "flag_events": int(mask_horizon.get(key, {}).get("flag_events", 0)) + int(row.get("flag_event_count") or 0),
            "flag1_events": int(mask_horizon.get(key, {}).get("flag1_events", 0)) + int(row.get("flag1_count") or 0),
            "flag2_events": int(mask_horizon.get(key, {}).get("flag2_events", 0)) + int(row.get("flag2_count") or 0),
            "zero_exact_candidate_events": int(mask_horizon.get(key, {}).get("zero_exact_candidate_events", 0))
            + int(row.get("zero_exact_candidate_flag_count") or 0),
            "max_best_violation_score": max(
                [
                    value
                    for value in [
                        as_float(mask_horizon.get(key, {}).get("max_best_violation_score", "")),
                        as_float(row.get("max_best_violation_score", "")),
                    ]
                    if value is not None
                ],
                default="",
            ),
        }

    family_summary_rows = []
    for family, count in family_counts.most_common():
        scores = family_scores.get(family, [])
        family_summary_rows.append(
            {
                "dominant_violation_name": family,
                "event_count": count,
                "share_of_official_events": count / len(official_events) if official_events else "",
                "mean_best_violation_score": mean(scores),
                "max_best_violation_score": max(scores) if scores else "",
            }
        )

    mask_horizon_rows = list(mask_horizon.values())
    mask_horizon_rows.sort(key=lambda row: (row["mask"], row["horizon"]))

    date_rows = []
    for (date, horizon), count in sorted(date_counts.items()):
        dominant_family, dominant_count = date_families[(date, horizon)].most_common(1)[0]
        date_rows.append(
            {
                "date": date,
                "horizon": horizon,
                "official_flag_event_count": count,
                "dominant_violation_name": dominant_family,
                "dominant_violation_count": dominant_count,
            }
        )

    max_plot_delta = max_numeric(
        [row for row in delta_rows if row.get("mask", "").startswith(OFFICIAL_PREFIX) and row.get("variable") not in {"ALL_STATES", "ALL"}],
        "max_abs_delta",
    )
    max_all_state_delta = max_numeric(
        [row for row in delta_rows if row.get("mask", "").startswith(OFFICIAL_PREFIX) and row.get("variable") == "ALL_STATES"],
        "max_abs_delta",
    )
    strong_flagged_rows = sum(
        int(row.get("flag_event_count") or 0)
        for row in official_summary
        if row.get("horizon") == STRONG_HORIZON
    )
    source_flagged_rows = sum(
        int(row.get("flag_event_count") or 0)
        for row in official_summary
        if row.get("horizon") == SOURCE_HORIZON
    )
    next_node_id, next_node_reason = classify_next_node(
        family_counts,
        strong_flagged_rows,
        max_plot_delta,
        exact_candidate_total,
    )

    write_tsv(
        FAMILY_TSV,
        family_summary_rows,
        [
            "dominant_violation_name",
            "event_count",
            "share_of_official_events",
            "mean_best_violation_score",
            "max_best_violation_score",
        ],
    )
    write_tsv(
        MASK_HORIZON_TSV,
        mask_horizon_rows,
        [
            "mask",
            "horizon",
            "draw_rows",
            "flag_events",
            "flag1_events",
            "flag2_events",
            "zero_exact_candidate_events",
            "max_best_violation_score",
        ],
    )
    write_tsv(
        DATE_TSV,
        date_rows,
        [
            "date",
            "horizon",
            "official_flag_event_count",
            "dominant_violation_name",
            "dominant_violation_count",
        ],
    )

    result.update(
        {
            "verdict": "D160_OFFICIAL_MASK_OBC_FAILURE_CLASSIFIED_NEXT_COMPARATOR_NODE_DECLARED",
            "official_event_count": len(official_events),
            "source_horizon_official_flag_events": source_flagged_rows,
            "strong_horizon_official_flag_events": strong_flagged_rows,
            "dominant_violation_family": family_counts.most_common(1)[0][0] if family_counts else "",
            "dominant_violation_count": family_counts.most_common(1)[0][1] if family_counts else 0,
            "official_exact_candidate_total_in_flag_events": exact_candidate_total,
            "max_source_vs_stronger_official_plot_delta": max_plot_delta,
            "max_source_vs_stronger_official_all_state_delta": max_all_state_delta,
            "next_node_id": next_node_id,
            "next_node_reason": next_node_reason,
            "family_summary": rel(FAMILY_TSV),
            "mask_horizon_summary": rel(MASK_HORIZON_TSV),
            "date_summary": rel(DATE_TSV),
            "run_seconds": round(time.time() - started, 3),
        }
    )

    NEXT_NODE_MD.write_text(
        "\n".join(
            [
                "# D160 Next Comparator Node",
                "",
                f"Node: `{next_node_id}`",
                "",
                next_node_reason,
                "",
                "Why this follows from D160:",
                "",
                f"- Official flag events classified: `{len(official_events)}`.",
                f"- Source-default official flag events: `{source_flagged_rows}`.",
                f"- Strong-horizon official flag events: `{strong_flagged_rows}`.",
                f"- Dominant violation family: `{result['dominant_violation_family']}`.",
                f"- Max official plotted-variable source-vs-stronger delta: `{max_plot_delta}`.",
                "",
                "Nonclaim:",
                "",
                "This node does not validate the official masks. It only chooses the next source-backed comparator design.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D160 Phase Result",
                "",
                f"Verdict: `{result['verdict']}`",
                "",
                "D160 classified the D157 official-mask exact-OBC failures rather than rerunning a blind larger-horizon search.",
                "",
                "Main results:",
                f"- official flag events classified: `{len(official_events)}`",
                f"- source-default official flag events: `{source_flagged_rows}`",
                f"- strong-horizon official flag events: `{strong_flagged_rows}`",
                f"- dominant violation family: `{result['dominant_violation_family']}`",
                f"- max official plotted-variable source-vs-stronger delta: `{max_plot_delta}`",
                f"- next comparator node: `{next_node_id}`",
                "",
                "Artifacts:",
                f"- `{rel(FAMILY_TSV)}`",
                f"- `{rel(MASK_HORIZON_TSV)}`",
                f"- `{rel(DATE_TSV)}`",
                f"- `{rel(NEXT_NODE_MD)}`",
                "",
                "Nonclaims:",
                "- no exact-OBC validation claim",
                "- no paper-error accusation",
                "- no final committee-ready report",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior PI Readout: D160",
                "",
                "Bottom line:",
                "",
                "The remaining exact-OBC blocker is not solved, but it is now better classified. The next technical target should be a comparator or repair node aimed at the dominant inequality family rather than an undirected larger-horizon search.",
                "",
                "Key evidence:",
                "",
                f"- Official flag events classified: `{len(official_events)}`.",
                f"- Strong-horizon official flag events remain: `{strong_flagged_rows}`.",
                f"- Dominant violation family: `{result['dominant_violation_family']}`.",
                f"- Max source-vs-stronger official plotted-variable delta: `{max_plot_delta}`.",
                "",
                "Next node:",
                "",
                f"`{next_node_id}`",
                "",
                next_node_reason,
                "",
                "Interpretation:",
                "",
                "This supports the D159 wording. The author-output path remains reproducible as a runtime object, but the official cumulative-mask effect sizes remain approximation outputs until the next comparator node passes.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D160 Gap Ledger Update",
                "",
                "| gap | D160 status | next action |",
                "| --- | --- | --- |",
                f"| exact-OBC validation for official masks | still open; `{strong_flagged_rows}` strong-horizon official flag events remain | pursue `{next_node_id}` |",
                f"| blind larger-horizon search | demoted | classify/repair dominant inequality family first |",
                f"| material path-delta concern | still open; max official plotted-variable delta `{max_plot_delta}` | do not treat stronger horizon as validation |",
                "| committee-readable report | narrowed by D159 but still open | integrate future comparator evidence only if it passes exact gates |",
                "",
            ]
        ),
        encoding="utf-8",
    )

    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
