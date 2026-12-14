#!/usr/bin/env python3
"""D294 OBC reopening sensitivity and no-go aggregator.

This script reads existing OBC evidence. It does not run pydsge, Dynare,
posterior sampling, optimizers, or new counterfactual simulations.
"""

from __future__ import annotations

import csv
import hashlib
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
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

PLAN = ROOT / "docs/plans/bgs_d294_obc_reopening_sensitivity_no_go_plan_2026_07_02.md"

D199 = BASE / "bgs_d199_independent_counterfactual_quantity_regeneration_2026_06_29"
D201 = BASE / "bgs_d201_d199_headline_extrema_neighborhood_localizer_2026_06_29"
D217 = BASE / "bgs_d217_obc_accepted_approximation_standard_gate_2026_06_29"
D229 = BASE / "bgs_d229_obc_approximation_error_bound_infeasibility_packet_2026_06_30"
D261 = BASE / "bgs_d261_official_mask_timing_shift_exact_obc_probe_2026_06_30"
D286 = BASE / "bgs_d286_active_lambda_fresh_extraction_obc_gate_2026_07_01"
D290 = BASE / "bgs_d290_post_d286_obc_boundary_certificate_2026_07_02"

D199_COMPARE = D199 / "run/d199_d140_comparison.tsv"
D199_QUANTITY = D199 / "run/d199_independent_quantity_summary.tsv"
D201_SUMMARY = D201 / "run/d201_headline_extrema_neighborhood_summary.tsv"
D217_RESULT = D217 / "d217_phase_result.md"
D229_MATERIALITY = D229 / "run/d229_obc_materiality_matrix.tsv"
D229_MISSING = D229 / "run/d229_missing_approximation_bound_rows.tsv"
D261_RESULT = D261 / "run/d261_official_mask_timing_shift_exact_obc_probe_result.json"
D261_IMPROVEMENT = D261 / "run/d261_mask_timing_improvement.tsv"
D286_RESULT = D286 / "run/d286_active_lambda_fresh_extraction_obc_gate_result.json"
D286_SUMMARY = D286 / "run/d286_fresh_extraction_obc_summary.tsv"
D286_EVENTS = D286 / "run/d286_fresh_extraction_obc_events.tsv"
D286_DELTA = D286 / "run/d286_fresh_extraction_source_vs_stronger_path_delta.tsv"
D290_MATRIX = D290 / "run/d290_obc_boundary_decision_matrix.tsv"
D290_REOPEN = D290 / "run/d290_obc_reopening_conditions.tsv"

RESULT_JSON = RUN / "d294_obc_reopening_sensitivity_no_go_result.json"
GATE_TSV = RUN / "d294_obc_reopening_gate_matrix.tsv"
MASK_TSV = RUN / "d294_mask_failure_summary.tsv"
FAMILY_TSV = RUN / "d294_violation_family_summary.tsv"
APPROX_TSV = RUN / "d294_approximation_ratio_probe.tsv"
MANIFEST_TSV = RUN / "d294_artifact_manifest.tsv"
CERTIFICATE = PKG / "committee_obc_reopening_no_go_certificate_d294.md"
PHASE_RESULT = PKG / "d294_phase_result.md"
GAP_LEDGER = PKG / "d294_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d294.md"

APPROX_RATIO_THRESHOLD = 0.05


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


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def fnum(value: Any) -> float:
    try:
        out = float(value)
    except Exception:
        return math.nan
    return out if math.isfinite(out) else math.nan


def required_inputs() -> list[Path]:
    return [
        PLAN,
        D199_COMPARE,
        D199_QUANTITY,
        D201_SUMMARY,
        D217_RESULT,
        D229_MATERIALITY,
        D229_MISSING,
        D261_RESULT,
        D261_IMPROVEMENT,
        D286_RESULT,
        D286_SUMMARY,
        D286_EVENTS,
        D286_DELTA,
        D290_MATRIX,
        D290_REOPEN,
    ]


def official_strong_rows(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    return [
        row
        for row in rows
        if row.get("mask") != "baseline" and row.get("horizon") == "stronger_l6_k64"
    ]


def build_mask_summary(d286_summary: list[dict[str, str]], d261_improvement: list[dict[str, str]]) -> list[dict[str, Any]]:
    timing_by_mask = {row["mask"]: row for row in d261_improvement if row.get("mask") and row.get("mask") != "ALL_OFFICIAL_MASKS"}
    rows: list[dict[str, Any]] = []
    for row in official_strong_rows(d286_summary):
        timing = timing_by_mask.get(row["mask"], {})
        flag_count = int(fnum(row.get("flag_event_count")))
        zero_count = int(fnum(row.get("zero_exact_candidate_flag_count")))
        max_score = fnum(row.get("max_best_violation_score"))
        rows.append(
            {
                "mask": row["mask"],
                "d286_flag_events_stronger": flag_count,
                "d286_zero_exact_events_stronger": zero_count,
                "d286_max_best_violation_score": max_score,
                "d261_best_shift_quarters": timing.get("best_shift_quarters", ""),
                "d261_best_zero_exact_events": timing.get("best_zero_exact_candidate_flag_count", ""),
                "d261_rescued_to_zero": timing.get("rescued_to_zero", ""),
                "gate_status": "blocked" if zero_count else "candidate_reopened",
            }
        )
    return rows


def build_family_summary(d286_events: list[dict[str, str]]) -> list[dict[str, Any]]:
    counter: Counter[tuple[str, str, str, str]] = Counter()
    max_score: dict[tuple[str, str, str, str], float] = defaultdict(lambda: -math.inf)
    first_dates: dict[tuple[str, str, str, str], str] = {}
    for row in d286_events:
        if row.get("mask") == "baseline" or row.get("horizon") != "stronger_l6_k64":
            continue
        key = (
            row.get("mask", ""),
            row.get("dominant_violation_family", ""),
            row.get("dominant_violation_name", ""),
            row.get("tolerance_bucket", ""),
        )
        counter[key] += 1
        score = fnum(row.get("best_violation_score"))
        if math.isfinite(score):
            max_score[key] = max(max_score[key], score)
        first_dates.setdefault(key, row.get("date", ""))
    rows = []
    for key, count in sorted(counter.items(), key=lambda item: (-item[1], item[0])):
        rows.append(
            {
                "mask": key[0],
                "dominant_violation_family": key[1],
                "dominant_violation_name": key[2],
                "tolerance_bucket": key[3],
                "event_count": count,
                "first_date": first_dates.get(key, ""),
                "max_best_violation_score": max_score[key] if max_score[key] > -math.inf else "",
            }
        )
    return rows


def build_approx_rows(compare_rows: list[dict[str, str]], delta_rows: list[dict[str, str]]) -> list[dict[str, Any]]:
    delta_by_var: dict[str, float] = {}
    variable_map = {"Infl": "Pi", "c": "c", "i": "i"}
    for row in delta_rows:
        variable = row.get("variable", "")
        value = fnum(row.get("max_abs_delta"))
        if math.isfinite(value):
            delta_by_var[variable] = max(delta_by_var.get(variable, 0.0), abs(value))
    rows: list[dict[str, Any]] = []
    for row in compare_rows:
        target = row.get("target", "")
        denom = abs(fnum(row.get("d140_author_output_value")))
        diff = abs(fnum(row.get("difference_d199_minus_d140")))
        compare_ratio = diff / denom if denom > 0 and math.isfinite(diff) else math.nan
        path_delta = delta_by_var.get(variable_map.get(target, ""), math.nan)
        stress_ratio = path_delta / denom if denom > 0 and math.isfinite(path_delta) else math.nan
        rows.append(
            {
                "target": target,
                "author_output_abs_denom": denom,
                "mechanical_vs_author_abs_difference": diff,
                "mechanical_vs_author_ratio": compare_ratio,
                "source_vs_stronger_path_delta_proxy": path_delta,
                "path_delta_to_author_ratio": stress_ratio,
                "is_required_approximation_error_bound": False,
                "passes_d294_5pct_rule": False,
                "reason": "available ratios are diagnostic proxies, not exact-vs-approximation errors; they also do not pass uniformly",
            }
        )
    return rows


def build_gate_rows(
    d286_result: dict[str, Any],
    d261_result: dict[str, Any],
    d229_materiality: list[dict[str, str]],
    d229_missing: list[dict[str, str]],
    mask_rows: list[dict[str, Any]],
    approx_rows: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    exact_zero = int(d286_result.get("official_zero_exact_events_at_strongest", -1))
    flagged = int(d286_result.get("official_masked_rows_flagged_at_strongest", -1))
    timing_zero = int(d261_result.get("aggregate_best_zero_exact_events", -1))
    rescued_masks = int(d261_result.get("rescued_mask_count", -1))
    missing_rows = [row.get("missing_row", "") for row in d229_missing]
    materiality_absent = [row for row in d229_materiality if row.get("approximation_bound_status") == "absent"]
    proxy_ratios = [fnum(row.get("mechanical_vs_author_ratio")) for row in approx_rows]
    proxy_path_ratios = [fnum(row.get("path_delta_to_author_ratio")) for row in approx_rows]
    max_proxy_ratio = max([x for x in proxy_ratios if math.isfinite(x)] or [math.nan])
    max_path_ratio = max([x for x in proxy_path_ratios if math.isfinite(x)] or [math.nan])

    return [
        {
            "route": "R1 pydsge-internal exact replay on active-lambda surface",
            "status": "blocked",
            "evidence": f"D286 strongest official rows flagged {flagged}; zero-exact events {exact_zero}",
            "pass_condition": "zero official-mask no-exact-candidate events on selected surface",
            "next_action": "requires exact replay with zero official events or source-backed corrected mask object",
        },
        {
            "route": "R2 simple timing-shift rescue",
            "status": "blocked",
            "evidence": f"D261 best aggregate zero-exact events {timing_zero}; rescued masks {rescued_masks} of 4",
            "pass_condition": "all official masks rescued to zero exact failures under source-backed timing shift",
            "next_action": "simple +/-2 quarter shift is exhausted; need real timing-aware comparator",
        },
        {
            "route": "R3 stronger horizon/search sensitivity",
            "status": "blocked",
            "evidence": "; ".join(
                f"{row['mask']} zero-exact {row['d286_zero_exact_events_stronger']} max-score {row['d286_max_best_violation_score']}"
                for row in mask_rows
            ),
            "pass_condition": "stronger horizon/search removes exactness failures or makes violations numerically negligible",
            "next_action": "existing stronger search reinforces, not removes, the blocker",
        },
        {
            "route": "R4 quantitative approximation-error bound",
            "status": "blocked",
            "evidence": f"missing rows {missing_rows}; materiality rows with absent bound {len(materiality_absent)}; max diagnostic mechanical/author ratio {max_proxy_ratio}; max path-delta/author ratio {max_path_ratio}",
            "pass_condition": f"same-object exact-vs-approximation error ratio <= {APPROX_RATIO_THRESHOLD}",
            "next_action": "build exact comparator or explicit approximation-error object; diagnostic ratios cannot substitute",
        },
        {
            "route": "R5 source-backed corrected official mask object",
            "status": "not_available",
            "evidence": "D290 reopening condition R4 remains not available; D292 public freshness did not reveal variant official objects",
            "pass_condition": "source/code correction identifies a different official object and reruns exactness/effects",
            "next_action": "obtain corrected official object or build source-backed alternative with explicit nonidentity label",
        },
        {
            "route": "R6 independent timing-aware Dynare/OccBin comparator",
            "status": "not_available",
            "evidence": "D290 reopening condition R2 remains not available",
            "pass_condition": "independent comparator implements official masks and headline quantities with accepted exactness checks",
            "next_action": "larger future work item; cannot be inferred from current pydsge fallback flags alone",
        },
    ]


def markdown_table(rows: list[dict[str, Any]], fields: list[str]) -> str:
    header = "| " + " | ".join(fields) + " |"
    sep = "| " + " | ".join("---" for _ in fields) + " |"
    body = []
    for row in rows:
        body.append("| " + " | ".join(str(row.get(field, "")).replace("\n", " ") for field in fields) + " |")
    return "\n".join([header, sep, *body])


def write_markdown(result: dict[str, Any], gates: list[dict[str, Any]], mask_rows: list[dict[str, Any]], family_rows: list[dict[str, Any]], approx_rows: list[dict[str, Any]]) -> None:
    verdict = result["verdict"]
    strongest = result["strongest_local_conclusion"]
    gate_table = markdown_table(gates, ["route", "status", "evidence", "next_action"])
    mask_table = markdown_table(mask_rows, ["mask", "d286_zero_exact_events_stronger", "d286_max_best_violation_score", "d261_best_zero_exact_events", "d261_rescued_to_zero"])
    approx_table = markdown_table(approx_rows, ["target", "mechanical_vs_author_ratio", "path_delta_to_author_ratio", "is_required_approximation_error_bound", "passes_d294_5pct_rule"])
    top_families = family_rows[:8]
    family_table = markdown_table(top_families, ["mask", "dominant_violation_name", "tolerance_bucket", "event_count", "first_date", "max_best_violation_score"])

    CERTIFICATE.write_text(
        f"""# D294 Committee OBC Reopening No-Go Certificate

Date: 2026-07-02

Verdict: `{verdict}`

{strongest}

This is a claim-boundary certificate, not a paper-error verdict. It says the
current local evidence cannot promote the official-mask QE/CBL counterfactuals
to exact structural OBC effect-size evidence or to an accepted approximation
standard.

## Reopening Route Matrix

{gate_table}

## Official-Mask Failure Summary

{mask_table}

## Dominant Violation Families

{family_table}

## Approximation-Bound Probe

D294 predeclared a five-percent same-object approximation-error rule. The
available ratios below are not the required exact-vs-approximation error
objects; they are diagnostic proxies from mechanical-versus-author-output
differences and source-versus-stronger path sensitivity. They therefore cannot
promote an approximation. Their magnitudes also do not support a harmless-error
story.

{approx_table}

## Committee Interpretation

The simple local rescue routes are exhausted under current evidence. A future
promotion would require one of three genuinely new objects: an accepted exact
official-mask replay, a timing-aware independent comparator, or a same-object
quantitative approximation-error bound. Finite paths and stored-output replay
remain useful runtime evidence, but they remain outside structural effect-size
validation.
""",
        encoding="utf-8",
    )

    PHASE_RESULT.write_text(
        f"""# D294 Phase Result: OBC Reopening Sensitivity And No-Go

Verdict: `{verdict}`

{strongest}

Artifacts:
- Gate matrix: `{rel(GATE_TSV)}`.
- Mask failure summary: `{rel(MASK_TSV)}`.
- Violation-family summary: `{rel(FAMILY_TSV)}`.
- Approximation probe: `{rel(APPROX_TSV)}`.
- Committee certificate: `{rel(CERTIFICATE)}`.

Nonclaims: no paper-error claim, no final BGS truth, no structural QE/CBL
validation, and no accepted OBC approximation.
""",
        encoding="utf-8",
    )

    GAP_LEDGER.write_text(
        f"""# D294 Gap Ledger Update

| gap | D294 status | next action |
| --- | --- | --- |
| exact OBC or accepted approximation | `{verdict}` | build accepted exact replay, independent timing-aware comparator, or same-object error bound |
| structural QE/CBL effect-size validation | blocked by OBC no-go | do not promote stored-output/runtime replay to structural effect-size evidence |
| committee report OBC wording | needs D294 integration if not already present | add no-go certificate language to final report |
""",
        encoding="utf-8",
    )

    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D294

{strongest}

The OBC blocker is now harder, not softer. D261 rules out a simple timing-shift
rescue, D286 rules out stale-surface rescue under the active-lambda surface,
and D294 finds no existing same-object approximation-error bound. The next
scientifically meaningful move is a real independent timing-aware comparator
or a source-backed corrected mask object.
""",
        encoding="utf-8",
    )


def main() -> int:
    start = time.time()
    missing = [rel(path) for path in required_inputs() if not path.exists()]
    if missing:
        result = {
            "verdict": "D294_OBC_REOPENING_RUNTIME_BLOCKED",
            "missing_inputs": missing,
            "wall_time_seconds": time.time() - start,
        }
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True))
        return 1

    d286_result = read_json(D286_RESULT)
    d261_result = read_json(D261_RESULT)
    d286_summary = read_tsv(D286_SUMMARY)
    d286_events = read_tsv(D286_EVENTS)
    d286_delta = read_tsv(D286_DELTA)
    d199_compare = read_tsv(D199_COMPARE)
    d229_materiality = read_tsv(D229_MATERIALITY)
    d229_missing = read_tsv(D229_MISSING)
    d261_improvement = read_tsv(D261_IMPROVEMENT)

    mask_rows = build_mask_summary(d286_summary, d261_improvement)
    family_rows = build_family_summary(d286_events)
    approx_rows = build_approx_rows(d199_compare, d286_delta)
    gate_rows = build_gate_rows(d286_result, d261_result, d229_materiality, d229_missing, mask_rows, approx_rows)

    exact_reopened = all(row["status"] != "blocked" for row in gate_rows if row["route"].startswith("R1"))
    approximation_reopened = all(row["passes_d294_5pct_rule"] is True for row in approx_rows) and not d229_missing
    verdict = (
        "D294_OBC_GATE_REOPENED_BY_EXISTING_SOURCE_BACKED_EVIDENCE"
        if exact_reopened or approximation_reopened
        else "D294_OBC_GATE_REMAINS_BLOCKED_WITH_STRONGER_NO_GO"
    )
    strongest = (
        "D294 finds no legitimate local reopening route. The active-lambda fresh extraction still has official-mask no-exact-candidate events, the simple timing-shift rescue does not rescue any mask, stronger horizon/search evidence keeps material violations, and the existing artifacts do not contain a same-object quantitative approximation-error bound."
        if verdict.endswith("STRONGER_NO_GO")
        else "D294 found a local reopening route; downstream effect-size validation must now rerun on that accepted route."
    )

    write_tsv(GATE_TSV, gate_rows, ["route", "status", "evidence", "pass_condition", "next_action"])
    write_tsv(MASK_TSV, mask_rows, ["mask", "d286_flag_events_stronger", "d286_zero_exact_events_stronger", "d286_max_best_violation_score", "d261_best_shift_quarters", "d261_best_zero_exact_events", "d261_rescued_to_zero", "gate_status"])
    write_tsv(FAMILY_TSV, family_rows, ["mask", "dominant_violation_family", "dominant_violation_name", "tolerance_bucket", "event_count", "first_date", "max_best_violation_score"])
    write_tsv(APPROX_TSV, approx_rows, ["target", "author_output_abs_denom", "mechanical_vs_author_abs_difference", "mechanical_vs_author_ratio", "source_vs_stronger_path_delta_proxy", "path_delta_to_author_ratio", "is_required_approximation_error_bound", "passes_d294_5pct_rule", "reason"])

    result = {
        "verdict": verdict,
        "strongest_local_conclusion": strongest,
        "git_commit": git_commit(),
        "python": sys.executable,
        "platform": platform.platform(),
        "wall_time_seconds": time.time() - start,
        "plan": rel(PLAN),
        "d286_official_zero_exact_events_at_strongest": d286_result.get("official_zero_exact_events_at_strongest"),
        "d286_official_masked_rows_flagged_at_strongest": d286_result.get("official_masked_rows_flagged_at_strongest"),
        "d261_best_zero_exact_events": d261_result.get("aggregate_best_zero_exact_events"),
        "d261_rescued_mask_count": d261_result.get("rescued_mask_count"),
        "approximation_ratio_threshold": APPROX_RATIO_THRESHOLD,
        "approximation_bound_available": False,
        "artifacts": {
            "gate_matrix": rel(GATE_TSV),
            "mask_failure_summary": rel(MASK_TSV),
            "violation_family_summary": rel(FAMILY_TSV),
            "approximation_ratio_probe": rel(APPROX_TSV),
            "committee_certificate": rel(CERTIFICATE),
            "phase_result": rel(PHASE_RESULT),
            "gap_ledger": rel(GAP_LEDGER),
            "senior_readout": rel(SENIOR_READOUT),
        },
        "nonclaims": [
            "no_paper_error_claim",
            "no_final_bgs_truth",
            "no_structural_qe_cbl_effect_size_validation",
            "no_accepted_obc_approximation",
        ],
    }
    write_markdown(result, gate_rows, mask_rows, family_rows, approx_rows)

    manifest_rows = []
    for artifact, path_str in result["artifacts"].items():
        path = ROOT / path_str
        manifest_rows.append({"artifact": artifact, "path": path_str, "sha256": sha256(path)})
    write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "path", "sha256"])
    result["artifacts"]["manifest"] = rel(MANIFEST_TSV)

    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
