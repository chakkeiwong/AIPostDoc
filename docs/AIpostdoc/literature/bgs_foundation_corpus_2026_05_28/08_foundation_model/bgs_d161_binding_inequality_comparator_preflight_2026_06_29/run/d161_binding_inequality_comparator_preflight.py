#!/usr/bin/env python3
"""Preflight the binding-inequality comparator node after D160."""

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
SRC = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"

D157 = FOUNDATION / "bgs_d157_b16_exact_obc_comparator_or_approximation_lane_2026_06_29"
D160 = FOUNDATION / "bgs_d160_official_mask_obc_failure_classifier_2026_06_29"

PLAN = ROOT / "docs/plans/bgs_d161_binding_inequality_comparator_preflight_plan_2026_06_29.md"
D157_EVENTS = D157 / "run/d157_flag_event_tolerance_ledger.tsv"
D157_DELTAS = D157 / "run/d157_source_vs_stronger_horizon_path_delta.tsv"
D160_RESULT = D160 / "run/d160_official_mask_obc_failure_classifier_result.json"
AUTHOR_COUNTERFACTUALS = SRC / "projectlib_counterfactuals_raw.py"
PYDSGE_ENGINE = Path("/home/chakwong/miniconda3/envs/bgs-pydsge-py38/lib/python3.8/site-packages/pydsge/engine.py")

RESULT_JSON = RUN / "d161_binding_inequality_comparator_preflight_result.json"
BINDING_EVENTS_TSV = RUN / "d161_binding_dominant_event_summary.tsv"
MASK_DATE_TSV = RUN / "d161_binding_mask_date_summary.tsv"
SOURCE_WITNESS_MD = PKG / "d161_source_witnesses.md"
COMPARATOR_DESIGN_MD = PKG / "d161_binding_comparator_design.md"
PHASE_RESULT = PKG / "d161_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d161.md"
GAP_LEDGER = PKG / "d161_gap_ledger_update.md"

BINDING_NAME = "binding condition at the candidate spell"
OFFICIAL_PREFIX = "official_"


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


def line_hits(path: Path, needles: list[str]) -> dict[str, list[int]]:
    text = path.read_text(encoding="utf-8", errors="replace").splitlines() if path.exists() else []
    out: dict[str, list[int]] = {}
    for needle in needles:
        out[needle] = [idx for idx, line in enumerate(text, start=1) if needle in line]
    return out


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


def mask_semantics(mask: str) -> str:
    if mask == "official_no_e_r_from_2007q4":
        return "turn off monetary-policy shock e_r from 2007Q4 onward"
    if mask == "official_no_cbl":
        return "turn off central-bank liquidity shock e_cbl for the full sample"
    if mask == "official_no_cbl_no_qe_b":
        return "turn off e_cbl and government-bond purchase shock e_qe_b"
    if mask == "official_no_cbl_no_qe_b_no_qe_k":
        return "turn off e_cbl, e_qe_b, and capital-purchase shock e_qe_k"
    return "unknown"


def main() -> int:
    started = time.time()
    result: dict[str, Any] = {
        "phase": "D161",
        "objective": "binding-inequality comparator preflight",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "non_claims": [
            "no_exact_obc_validation_claim",
            "no_independent_dynare_occbin_comparator_yet",
            "no_paper_error_accusation",
            "no_source_yaml_data_model_package_edits",
            "no_unbounded_mcmc",
            "no_final_committee_ready_report",
        ],
    }
    required = [PLAN, D157_EVENTS, D157_DELTAS, D160_RESULT, AUTHOR_COUNTERFACTUALS, PYDSGE_ENGINE]
    missing = [path for path in required if not path.exists()]
    if missing:
        result.update(
            {
                "verdict": "D161_BLOCKED_MISSING_INPUTS",
                "missing": [rel(path) for path in missing],
                "run_seconds": round(time.time() - started, 3),
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return 1

    events = read_tsv(D157_EVENTS)
    deltas = read_tsv(D157_DELTAS)
    d160 = json.loads(D160_RESULT.read_text(encoding="utf-8"))
    official = [row for row in events if row.get("mask", "").startswith(OFFICIAL_PREFIX)]
    binding = [row for row in official if row.get("dominant_violation_name") == BINDING_NAME]

    binding_event_rows: list[dict[str, Any]] = []
    for row in binding:
        binding_margin = as_float(row.get("best_margin_f4_binding_condition", ""))
        score = as_float(row.get("best_violation_score", ""))
        binding_event_rows.append(
            {
                "rank": row.get("rank", ""),
                "mask": row.get("mask", ""),
                "mask_semantics": mask_semantics(row.get("mask", "")),
                "horizon": row.get("horizon", ""),
                "date": row.get("date", ""),
                "returned_l": row.get("returned_l", ""),
                "returned_k": row.get("returned_k", ""),
                "best_pair": row.get("best_pair", ""),
                "best_l": row.get("best_l", ""),
                "best_k": row.get("best_k", ""),
                "best_violation_score": score if score is not None else "",
                "best_binding_margin_f4": binding_margin if binding_margin is not None else "",
                "margin_interpretation": "negative_binding_margin_means_candidate_spell_not_binding_enough"
                if binding_margin is not None and binding_margin < 0
                else "nonnegative_or_missing",
                "dominant_violation_value": row.get("dominant_violation_value", ""),
            }
        )

    mask_date: dict[tuple[str, str], dict[str, Any]] = {}
    scores_by_key: defaultdict[tuple[str, str], list[float]] = defaultdict(list)
    horizons_by_key: defaultdict[tuple[str, str], Counter[str]] = defaultdict(Counter)
    for row in binding_event_rows:
        key = (str(row["mask"]), str(row["date"]))
        if key not in mask_date:
            mask_date[key] = {
                "mask": key[0],
                "mask_semantics": mask_semantics(key[0]),
                "date": key[1],
                "binding_event_count": 0,
                "horizons": "",
                "mean_best_violation_score": "",
                "max_best_violation_score": "",
                "min_best_binding_margin_f4": "",
            }
        mask_date[key]["binding_event_count"] += 1
        score = as_float(row.get("best_violation_score", ""))
        if score is not None:
            scores_by_key[key].append(score)
        margin = as_float(row.get("best_binding_margin_f4", ""))
        old_margin = as_float(mask_date[key].get("min_best_binding_margin_f4", ""))
        if margin is not None and (old_margin is None or margin < old_margin):
            mask_date[key]["min_best_binding_margin_f4"] = margin
        horizons_by_key[key][str(row["horizon"])] += 1

    mask_date_rows = []
    for key, row in mask_date.items():
        scores = scores_by_key[key]
        row["horizons"] = ",".join(f"{name}:{count}" for name, count in sorted(horizons_by_key[key].items()))
        row["mean_best_violation_score"] = mean(scores)
        row["max_best_violation_score"] = max(scores) if scores else ""
        mask_date_rows.append(row)
    mask_date_rows.sort(key=lambda row: (-int(row["binding_event_count"]), row["mask"], row["date"]))

    write_tsv(
        BINDING_EVENTS_TSV,
        binding_event_rows,
        [
            "rank",
            "mask",
            "mask_semantics",
            "horizon",
            "date",
            "returned_l",
            "returned_k",
            "best_pair",
            "best_l",
            "best_k",
            "best_violation_score",
            "best_binding_margin_f4",
            "margin_interpretation",
            "dominant_violation_value",
        ],
    )
    write_tsv(
        MASK_DATE_TSV,
        mask_date_rows,
        [
            "mask",
            "mask_semantics",
            "date",
            "binding_event_count",
            "horizons",
            "mean_best_violation_score",
            "max_best_violation_score",
            "min_best_binding_margin_f4",
        ],
    )

    engine_hits = line_hits(
        PYDSGE_ENGINE,
        [
            "if check_cnst(bmat, bterm, 4, l, k, q) - x_bar < 0:",
            "flag = 1",
            "return 999, 999",
        ],
    )
    author_hits = line_hits(
        AUTHOR_COUNTERFACTUALS,
        [
            "msk['e_r']['2007Q4':] = 0",
            "msk['e_cbl'][:] = 0",
            "msk['e_qe_b'][:] = 0",
            "msk['e_qe_k'][:] = 0",
            "sim0, (l0,k0), _ = mod0.simulate",
        ],
    )

    max_plot_delta = max_numeric(
        [row for row in deltas if row.get("mask", "").startswith(OFFICIAL_PREFIX) and row.get("variable") not in {"ALL_STATES", "ALL"}],
        "max_abs_delta",
    )
    mask_counts = Counter(row["mask"] for row in binding_event_rows)
    date_counts = Counter(row["date"] for row in binding_event_rows)
    top_mask = mask_counts.most_common(1)[0] if mask_counts else ("", 0)
    top_date = date_counts.most_common(1)[0] if date_counts else ("", 0)

    next_design = (
        "Build an event-level binding-inequality comparator before writing a full Dynare counterfactual. "
        "The comparator should compute, for the same pre-state and masked shock vector, the notional-rate/lower-bound "
        "binding inequality used by pydsge family 4 and compare it against the author-mask timing. "
        "Only after this event-level comparator agrees should a full OccBin/Dynare counterfactual path be attempted."
    )

    SOURCE_WITNESS_MD.write_text(
        "\n".join(
            [
                "# D161 Source Witnesses",
                "",
                "## pydsge OBC Selector",
                "",
                f"Source: `{PYDSGE_ENGINE}`",
                "",
                "Relevant line hits:",
                *(f"- `{needle}`: lines {lines}" for needle, lines in engine_hits.items()),
                "",
                "Interpretation:",
                "",
                "pydsge accepts an `(l,k)` candidate only if the family-4 binding condition margin is nonnegative. If no candidate is accepted, `bruite_wrapper` returns `999,999`; the caller sets `flag = 1` and enters the approximation fallback.",
                "",
                "## Author Counterfactual Masks",
                "",
                f"Source: `{rel(AUTHOR_COUNTERFACTUALS)}`",
                "",
                "Relevant line hits:",
                *(f"- `{needle}`: lines {lines}" for needle, lines in author_hits.items()),
                "",
                "Interpretation:",
                "",
                "The author code applies cumulative masks by switching off `e_r` from 2007Q4 and then switching off `e_cbl`, `e_qe_b`, and `e_qe_k` over the stored residual-shock path.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    COMPARATOR_DESIGN_MD.write_text(
        "\n".join(
            [
                "# D161 Binding-Inequality Comparator Design",
                "",
                "D160 showed that the dominant official-mask failure family is the binding condition at the candidate spell. D161 ties that family to the source-code condition and author mask timing.",
                "",
                "## What Must Be Compared",
                "",
                "For each flagged event, a valid comparator must use the same pre-state, same masked shock vector, same lower-bound threshold `x_bar`, and same candidate spell convention. It must then evaluate the family-4 inequality:",
                "",
                "```text",
                "check_cnst(bmat, bterm, 4, l, k, q) - x_bar >= 0",
                "```",
                "",
                "If this inequality is negative for every candidate `(l,k)`, pydsge correctly reports no exact regime under its own convention. If an independent comparator evaluates a different inequality or a different timing convention, the comparison is not like-for-like.",
                "",
                "## What D161 Shows",
                "",
                f"- Binding-dominant official events: `{len(binding_event_rows)}`.",
                f"- Most affected mask: `{top_mask[0]}` with `{top_mask[1]}` binding-dominant events.",
                f"- Most affected date: `{top_date[0]}` with `{top_date[1]}` binding-dominant events.",
                f"- Max official source-vs-stronger plotted-variable delta from D157: `{max_plot_delta}`.",
                "",
                "## Next Node",
                "",
                next_design,
                "",
                "Nonclaim: this is not exact-OBC validation. It is the preflight specification for the comparator needed to reopen that gate.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    result.update(
        {
            "verdict": "D161_BINDING_INEQUALITY_COMPARATOR_PREFLIGHT_COMPLETE",
            "official_event_count_from_d157": len(official),
            "binding_dominant_official_event_count": len(binding_event_rows),
            "binding_share_of_official_events": len(binding_event_rows) / len(official) if official else "",
            "d160_dominant_violation_family": d160.get("dominant_violation_family"),
            "top_binding_mask": top_mask[0],
            "top_binding_mask_event_count": top_mask[1],
            "top_binding_date": top_date[0],
            "top_binding_date_event_count": top_date[1],
            "max_source_vs_stronger_official_plot_delta": max_plot_delta,
            "source_witnesses": rel(SOURCE_WITNESS_MD),
            "binding_event_summary": rel(BINDING_EVENTS_TSV),
            "mask_date_summary": rel(MASK_DATE_TSV),
            "comparator_design": rel(COMPARATOR_DESIGN_MD),
            "next_node": "event_level_binding_inequality_comparator",
            "next_node_reason": next_design,
            "run_seconds": round(time.time() - started, 3),
        }
    )

    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D161 Phase Result",
                "",
                f"Verdict: `{result['verdict']}`",
                "",
                "D161 preflighted the binding-inequality comparator node. It did not validate the official masks.",
                "",
                "Main results:",
                f"- official events from D157: `{len(official)}`",
                f"- binding-dominant official events: `{len(binding_event_rows)}`",
                f"- binding share: `{result['binding_share_of_official_events']}`",
                f"- top binding mask: `{top_mask[0]}` with `{top_mask[1]}` events",
                f"- top binding date: `{top_date[0]}` with `{top_date[1]}` events",
                f"- max official source-vs-stronger plotted-variable delta: `{max_plot_delta}`",
                "",
                "Next node:",
                "",
                "`event_level_binding_inequality_comparator`",
                "",
                "Nonclaims:",
                "- no exact-OBC validation claim",
                "- no independent Dynare/OccBin comparator yet",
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
                "# Senior PI Readout: D161",
                "",
                "Bottom line:",
                "",
                "The next comparator should be event-level first, not a full Dynare counterfactual immediately. The dominant official-mask failure is the pydsge family-4 binding inequality, so a comparator must first evaluate the same lower-bound binding inequality on the same pre-state and masked shock vectors.",
                "",
                "Evidence:",
                f"- Binding-dominant official events: `{len(binding_event_rows)}` out of `{len(official)}` D157 official events.",
                f"- Most affected mask: `{top_mask[0]}`.",
                f"- Most affected date: `{top_date[0]}`.",
                f"- D157 max official plotted-variable delta remains `{max_plot_delta}`.",
                "",
                "Next work:",
                "",
                "Build `event_level_binding_inequality_comparator`: for the flagged D157 events, export the pre-state, masked shock vector, candidate `(l,k)`, `x_bar`, and family-4 margin, then compare the same inequality against any Dynare/OccBin or independent event-level implementation.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D161 Gap Ledger Update",
                "",
                "| gap | D161 status | next action |",
                "| --- | --- | --- |",
                f"| exact-OBC validation for official masks | still open; binding-dominant events `{len(binding_event_rows)}` | build event-level binding-inequality comparator |",
                "| full Dynare/OccBin counterfactual comparator | not yet justified as first move | compare event-level inequality before full path |",
                f"| material path-delta concern | still open; max plotted delta `{max_plot_delta}` | keep approximation-only claim boundary |",
                "| committee-ready final report | still open | update only after comparator/posterior/code gates advance |",
                "",
            ]
        ),
        encoding="utf-8",
    )

    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
