#!/usr/bin/env python3
"""D217 OBC accepted-approximation standard gate."""

from __future__ import annotations

import csv
import json
import math
import platform
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
NODE_DIR = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D157_ASSETS = FOUNDATION / "bgs_d157_b16_exact_obc_comparator_or_approximation_lane_2026_06_29/run/d157_comparator_asset_status.tsv"
D157_HORIZON = FOUNDATION / "bgs_d157_b16_exact_obc_comparator_or_approximation_lane_2026_06_29/run/d157_horizon_exactness_summary.tsv"
D157_FLAGS = FOUNDATION / "bgs_d157_b16_exact_obc_comparator_or_approximation_lane_2026_06_29/run/d157_flag_event_tolerance_ledger.tsv"
D157_PATH_DELTAS = FOUNDATION / "bgs_d157_b16_exact_obc_comparator_or_approximation_lane_2026_06_29/run/d157_source_vs_stronger_horizon_path_delta.tsv"
D165_RECON = FOUNDATION / "bgs_d165_event_margin_vector_mismatch_reconciliation_2026_06_29/run/d165_event_level_reconciliation_summary.tsv"
D165_SELF = FOUNDATION / "bgs_d165_event_margin_vector_mismatch_reconciliation_2026_06_29/run/d165_event_margin_vector_mismatch_reconciliation_selfcheck.json"
D167_SELF = FOUNDATION / "bgs_d167_q_vector_timing_source_audit_2026_06_29/run/d167_q_vector_timing_source_audit_selfcheck.json"
D199_FLAGS = FOUNDATION / "bgs_d199_independent_counterfactual_quantity_regeneration_2026_06_29/run/d199_obc_flag_veto_ledger.tsv"
D199_QUANTITY = FOUNDATION / "bgs_d199_independent_counterfactual_quantity_regeneration_2026_06_29/run/d199_independent_quantity_summary.tsv"
D201_LOCALIZER = FOUNDATION / "bgs_d201_d199_headline_extrema_neighborhood_localizer_2026_06_29/run/d201_headline_extrema_neighborhood_localizer.tsv"
D202_MATRIX = FOUNDATION / "bgs_d202_committee_obc_approximation_boundary_decision_2026_06_29/run/d202_obc_approximation_boundary_decision_matrix.tsv"
D216_BLOCKERS = FOUNDATION / "bgs_d216_committee_submission_six_blocker_closure_push_2026_06_29/run/d216_committee_six_blocker_status.tsv"

PLAN = ROOT / "docs/plans/bgs_d217_obc_accepted_approximation_standard_gate_plan_2026_06_29.md"
RESULT_JSON = RUN / "d217_obc_accepted_approximation_standard_gate_result.json"
DECISION_TSV = RUN / "d217_approximation_standard_decision_matrix.tsv"
BLOCKER_TSV = RUN / "d217_committee_blocker_update.tsv"
PHASE_RESULT = PKG / "d217_phase_result.md"
GAP_LEDGER = PKG / "d217_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d217.md"
NODE_CARD = NODE_DIR / "d217_node_001_obc_approximation_standard_gate.md"


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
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
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def as_float(value: Any) -> float:
    try:
        return float(value)
    except Exception:
        return math.nan


def truthy(value: str) -> bool:
    return str(value).strip().lower() == "true"


def summarize() -> dict[str, Any]:
    assets = read_tsv(D157_ASSETS)
    accepted_comparator_statuses = {
        "ACCEPTED_BGS_DYNARE_OCCBIN_COUNTERFACTUAL_COMPARATOR",
        "ACCEPTED_EXACT_BGS_DYNARE_OCCBIN_COUNTERFACTUAL_COMPARATOR",
    }
    exact_comparators = [
        row for row in assets
        if row.get("status") in accepted_comparator_statuses
    ]

    d157_flags = read_tsv(D157_FLAGS)
    exact_candidate_counts = [as_float(row.get("exact_candidate_count")) for row in d157_flags]
    zero_exact_events = sum(1 for value in exact_candidate_counts if value == 0)
    max_violation = max((as_float(row.get("best_violation_score")) for row in d157_flags), default=math.nan)

    path_deltas = read_tsv(D157_PATH_DELTAS)
    max_path_delta = max((abs(as_float(row.get("max_abs_delta"))) for row in path_deltas), default=math.nan)
    if math.isnan(max_path_delta):
        max_path_delta = max((abs(as_float(row.get("max_forced_regime_all_state_delta"))) for row in path_deltas), default=math.nan)

    d165_rows = read_tsv(D165_RECON)
    d165_self = json.loads(D165_SELF.read_text(encoding="utf-8")) if D165_SELF.exists() else {}
    accepted_event_claim = bool(d165_self.get("accepted_narrow_event_level_claim"))
    no_exact_rows = sum(1 for row in d165_rows if as_float(row.get("exact_candidate_count")) == 0)

    d167 = json.loads(D167_SELF.read_text(encoding="utf-8")) if D167_SELF.exists() else {}
    q_timing_pass = bool(d167.get("selfcheck_pass") or d167.get("self_check_pass"))

    d199_flags = read_tsv(D199_FLAGS)
    official = [row for row in d199_flags if row.get("mask") != "baseline"]
    official_flagged = [row for row in official if as_float(row.get("flag_sum")) > 0]
    quantity_rows = read_tsv(D199_QUANTITY)

    d201 = read_tsv(D201_LOCALIZER)
    direct_flagged = [row for row in d201 if truthy(row.get("direct_d160_flagged", ""))]
    within_one = [row for row in d201 if truthy(row.get("within_one_quarter_of_flagged", ""))]
    direct_no_exact = [row for row in d201 if truthy(row.get("direct_d165_no_exact", ""))]

    d202 = read_tsv(D202_MATRIX)

    return {
        "accepted_exact_comparator_count": len(exact_comparators),
        "d157_flag_rows": len(d157_flags),
        "d157_zero_exact_rows": zero_exact_events,
        "d157_max_best_violation_score": max_violation,
        "d157_max_path_delta": max_path_delta,
        "d165_rows": len(d165_rows),
        "d165_no_exact_rows": no_exact_rows,
        "d165_accepted_event_claim": accepted_event_claim,
        "d167_q_timing_pass": q_timing_pass,
        "d199_official_rows": len(official),
        "d199_official_flagged_rows": len(official_flagged),
        "d199_quantity_rows": len(quantity_rows),
        "d201_headline_rows": len(d201),
        "d201_direct_flagged_rows": len(direct_flagged),
        "d201_direct_no_exact_rows": len(direct_no_exact),
        "d201_within_one_quarter_rows": len(within_one),
        "d202_rows": len(d202),
    }


def decision_rows(summary: dict[str, Any]) -> list[dict[str, Any]]:
    rows = [
        {
            "criterion": "accepted exact comparator exists",
            "status": "fail" if summary["accepted_exact_comparator_count"] == 0 else "pass",
            "evidence": f"accepted exact comparator count = {summary['accepted_exact_comparator_count']}",
            "committee_implication": "without an accepted exact comparator, structural validation must rely on a separate approximation standard",
        },
        {
            "criterion": "source method treats flags as harmless metadata",
            "status": "fail",
            "evidence": "D154/D157 source-method evidence treats flag 1 as no exact OBC candidate found with approximation fallback",
            "committee_implication": "flags are veto evidence unless an explicit approximation standard bounds their effect",
        },
        {
            "criterion": "event-level no-exact-candidate evidence is absent or immaterial",
            "status": "fail",
            "evidence": (
                f"D157 zero-exact rows = {summary['d157_zero_exact_rows']}/{summary['d157_flag_rows']}; "
                f"D165 accepted event-level no-exact claim = {summary['d165_accepted_event_claim']}"
            ),
            "committee_implication": "event-level evidence supports the veto, not approximation acceptance",
        },
        {
            "criterion": "headline extrema avoid OBC failure neighborhood",
            "status": "fail",
            "evidence": (
                f"D201 direct flagged headline rows = {summary['d201_direct_flagged_rows']}/{summary['d201_headline_rows']}; "
                f"within one quarter = {summary['d201_within_one_quarter_rows']}/{summary['d201_headline_rows']}"
            ),
            "committee_implication": "headline effect sizes are materially located on the OBC problem neighborhood",
        },
        {
            "criterion": "independent mechanical quantity pipeline exists",
            "status": "pass" if summary["d199_quantity_rows"] > 0 else "fail",
            "evidence": (
                f"D199 quantity rows = {summary['d199_quantity_rows']}; "
                f"official flagged rows = {summary['d199_official_flagged_rows']}/{summary['d199_official_rows']}"
            ),
            "committee_implication": "mechanical regeneration is real but not structural validation",
        },
        {
            "criterion": "quantitative approximation-error bound exists for headline effects",
            "status": "fail",
            "evidence": "no accepted bound maps pydsge approximation fallback error into headline QE/CBL effect-size uncertainty",
            "committee_implication": "approximation-only outputs cannot be promoted to structural effect-size validation",
        },
    ]
    return rows


def blocker_rows(approx_pass: bool) -> list[dict[str, Any]]:
    return [
        {
            "committee_blocker": "full-path exact OBC comparator or accepted approximation standard",
            "status_after_d217": "pass" if approx_pass else "open",
            "d217_effect": "approximation standard accepted" if approx_pass else "accepted approximation standard rejected; exact comparator still absent",
            "next_needed": "none for OBC standard" if approx_pass else "build timing-aware exact comparator or a quantitative approximation-error standard reviewed against D157-D201 evidence",
        },
        {
            "committee_blocker": "official QE/CBL structural effect-size validation",
            "status_after_d217": "pass" if approx_pass else "open",
            "d217_effect": "structural effect-size interpretation allowed under accepted standard" if approx_pass else "fresh quantities remain mechanical/approximation-only evidence",
            "next_needed": "none for effect-size standard" if approx_pass else "tie headline effects to exact regime path or accepted approximation-error bound",
        },
        {
            "committee_blocker": "independent end-to-end regeneration pipeline",
            "status_after_d217": "partial",
            "d217_effect": "OBC standard still blocks final quantity promotion" if not approx_pass else "OBC standard no longer blocks, but final surface/posterior provenance remains needed",
            "next_needed": "single final-surface pipeline through posterior/shocks/masks to accepted quantities",
        },
    ]


def write_records(result: dict[str, Any], decisions: list[dict[str, Any]], blockers: list[dict[str, Any]]) -> None:
    dec_table = ["| criterion | status | committee implication |", "| --- | --- | --- |"]
    for row in decisions:
        dec_table.append(f"| {row['criterion']} | {row['status']} | {row['committee_implication']} |")
    block_table = ["| blocker | status after D217 | next needed |", "| --- | --- | --- |"]
    for row in blockers:
        block_table.append(f"| {row['committee_blocker']} | {row['status_after_d217']} | {row['next_needed']} |")

    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D217 Phase Result: OBC Accepted Approximation Standard Gate",
                "",
                f"Verdict: `{result['verdict']}`",
                "",
                result["interpretation"],
                "",
                "Approximation-standard decision:",
                "",
                *dec_table,
                "",
                "Committee blocker update:",
                "",
                *block_table,
                "",
                "Nonclaims: no final structural counterfactual replication, no paper-error claim, no final BGS truth, no posterior claim, and no source YAML/data/model edits.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "\n".join(["# D217 Gap Ledger Update", "", *block_table, ""]),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior PI Readout D217",
                "",
                result["interpretation"],
                "",
                "The current evidence supports an approximation-only report lane. It does not support promoting the official QE/CBL effect sizes as structurally validated committee evidence.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D217 Node 001: OBC Approximation Standard Gate\n\n"
        f"Verdict: `{result['verdict']}`.\n\n"
        "Hypothesis: existing no-exact-candidate and headline-localization evidence might still be enough for a reviewed approximation standard.\n\n"
        "Result: rejected under the current standard because no quantitative approximation-error bound or accepted exact comparator exists.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in (RUN, NODE_DIR):
        path.mkdir(parents=True, exist_ok=True)
    required = [
        PLAN,
        D157_ASSETS,
        D157_FLAGS,
        D165_RECON,
        D165_SELF,
        D167_SELF,
        D199_FLAGS,
        D199_QUANTITY,
        D201_LOCALIZER,
        D202_MATRIX,
        D216_BLOCKERS,
    ]
    missing = [rel(path) for path in required if not path.exists()]
    result: dict[str, Any] = {
        "phase": "D217",
        "objective": "OBC accepted approximation standard gate",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "plan": rel(PLAN),
        "nonclaims": [
            "no_final_structural_counterfactual_replication",
            "no_paper_error_claim",
            "no_final_bgs_truth",
            "no_posterior_claim",
            "no_source_yaml_data_model_edits",
        ],
    }
    if missing:
        result.update(
            {
                "verdict": "D217_BLOCKED_MISSING_REQUIRED_EVIDENCE",
                "missing_inputs": missing,
                "interpretation": "D217 cannot run because required OBC evidence artifacts are missing.",
                "elapsed_seconds": round(time.time() - started, 6),
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return 1

    summary = summarize()
    decisions = decision_rows(summary)
    approx_pass = all(row["status"] == "pass" for row in decisions)
    blockers = blocker_rows(approx_pass)
    verdict = (
        "D217_ACCEPTED_APPROXIMATION_STANDARD_PASS"
        if approx_pass
        else "D217_ACCEPTED_APPROXIMATION_STANDARD_REJECTED_EFFECT_SIZE_BLOCKERS_OPEN"
    )
    result.update(
        {
            "verdict": verdict,
            "approximation_standard_accepted": approx_pass,
            "summary": summary,
            "decision_fail_count": sum(1 for row in decisions if row["status"] != "pass"),
            "interpretation": (
                "D217 rejects promotion of the current official-mask approximation outputs to an accepted structural approximation standard. "
                "The mechanical counterfactual pipeline exists, but the decisive evidence points the other way: there is no accepted exact comparator, "
                "the source method exposes the relevant flags as no-exact-candidate fallback events, D165 accepts the event-level no-exact-candidate claim, "
                "D201 localizes all headline selected dates to direct or one-quarter-near OBC failure neighborhoods, and no quantitative approximation-error bound "
                "exists for the headline QE/CBL effect sizes."
            )
            if not approx_pass
            else "D217 accepts the approximation standard for the current official-mask counterfactual lane.",
            "artifacts": {
                "decision_matrix": rel(DECISION_TSV),
                "blocker_update": rel(BLOCKER_TSV),
                "phase_result": rel(PHASE_RESULT),
                "gap_ledger": rel(GAP_LEDGER),
                "senior_readout": rel(SENIOR_READOUT),
            },
            "elapsed_seconds": round(time.time() - started, 6),
        }
    )
    write_tsv(
        DECISION_TSV,
        decisions,
        ["criterion", "status", "evidence", "committee_implication"],
    )
    write_tsv(
        BLOCKER_TSV,
        blockers,
        ["committee_blocker", "status_after_d217", "d217_effect", "next_needed"],
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    write_records(result, decisions, blockers)
    return 0 if approx_pass else 2


if __name__ == "__main__":
    raise SystemExit(main())
