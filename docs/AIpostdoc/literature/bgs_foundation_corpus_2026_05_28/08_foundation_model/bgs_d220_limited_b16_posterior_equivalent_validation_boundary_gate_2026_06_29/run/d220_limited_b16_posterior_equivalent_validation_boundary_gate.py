#!/usr/bin/env python3
"""D220 limited-B16 posterior/equivalent validation boundary gate."""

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

PLAN = ROOT / "docs/plans/bgs_d220_limited_b16_posterior_equivalent_validation_boundary_gate_plan_2026_06_29.md"
D126_LEDGER = FOUNDATION / "bgs_d126_current_best_restricted_posterior_and_code_doc_consolidation_2026_06_27/current_blocker_ledger_d126.md"
D135_REPORT = FOUNDATION / "bgs_d135_post_d134_final_code_doc_gate_audit_2026_06_28/d135_final_code_doc_gate_audit_report.md"
D136_RESULT = FOUNDATION / "bgs_d136_b16_strong_tau_continuation_2026_06_28/run/d136_b16_strong_tau_continuation_result.json"
D136_REPS = FOUNDATION / "bgs_d136_b16_strong_tau_continuation_2026_06_28/run/d136_b16_combined_replicate_summary.tsv"
D136_PARAMS = FOUNDATION / "bgs_d136_b16_strong_tau_continuation_2026_06_28/run/d136_b16_combined_parameter_summary.tsv"
D136_WATCHED = FOUNDATION / "bgs_d136_b16_strong_tau_continuation_2026_06_28/run/d136_b16_watched_spread_summary.tsv"
D218_RESULT = FOUNDATION / "bgs_d218_independent_synthetic_known_truth_cross_implementation_gate_2026_06_29/run/d218_independent_synthetic_known_truth_cross_implementation_gate_result.json"
D219_RESULT = FOUNDATION / "bgs_d219_surface_of_record_defense_and_next_validation_target_gate_2026_06_29/run/d219_surface_of_record_defense_and_next_validation_target_gate_result.json"

RESULT_JSON = RUN / "d220_limited_b16_posterior_equivalent_validation_boundary_gate_result.json"
MATRIX_TSV = RUN / "d220_posterior_equivalent_validation_matrix.tsv"
BLOCKER_TSV = RUN / "d220_committee_blocker_update.tsv"
BOUNDARY_MEMO = PKG / "posterior_equivalent_validation_boundary_memo.md"
PHASE_RESULT = PKG / "d220_phase_result.md"
GAP_LEDGER = PKG / "d220_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d220.md"
NODE_CARD = NODE_DIR / "d220_node_001_posterior_equivalent_boundary.md"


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


def load_json(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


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


def fnum(value: Any, default: float = math.nan) -> float:
    try:
        return float(value)
    except Exception:
        return default


def summarize() -> dict[str, Any]:
    d136 = load_json(D136_RESULT)
    d218 = load_json(D218_RESULT)
    d219 = load_json(D219_RESULT)
    reps = read_tsv(D136_REPS)
    params = read_tsv(D136_PARAMS)
    watched = read_tsv(D136_WATCHED)
    decision = d136.get("decision", {})
    nonclaims = set(d136.get("non_claims", []))
    return {
        "surface_of_record": d219.get("selected_surface_of_record"),
        "final_candidate_selected": bool(d219.get("final_candidate_selected")),
        "d218_synthetic_blocker_closed": bool(d218.get("committee_synthetic_blocker_closed")),
        "d136_b16_strong_tau_diagnostic_support": bool(decision.get("b16_strong_tau_diagnostic_support")),
        "d136_seed_count": int(decision.get("seed_count", 0) or 0),
        "d136_acceptance_ok": bool(decision.get("acceptance_ok")),
        "d136_finite_moving": bool(decision.get("finite_moving")),
        "d136_tau_strong": bool(decision.get("tau_strong")),
        "d136_logprob_neighborhood_ok": bool(decision.get("logprob_neighborhood_ok")),
        "d136_watched_spread_ok": bool(decision.get("watched_spread_ok")),
        "d136_best_log_prob_spread": fnum(decision.get("best_log_prob_spread")),
        "d136_worst_watched_median_spread_over_pooled_sd": fnum(decision.get("worst_watched_median_spread_over_pooled_sd")),
        "d136_replicate_rows": len(reps),
        "d136_parameter_rows": len(params),
        "d136_watched_rows": len(watched),
        "d136_min_steps_over_50tau_min": min((fnum(row.get("min_nsteps_over_50tau")) for row in reps), default=math.nan),
        "d136_acceptance_min": min((fnum(row.get("acceptance_fraction")) for row in reps), default=math.nan),
        "d136_acceptance_max": max((fnum(row.get("acceptance_fraction")) for row in reps), default=math.nan),
        "d136_nonclaims_include_no_posterior_moments": "no_posterior_moments_or_economic_interpretation" in nonclaims,
        "d126_restricted_posterior_closed_for_lane": "restricted posterior protocol | blocked by insufficient posterior diagnostics | closed" in D126_LEDGER.read_text(encoding="utf-8") if D126_LEDGER.exists() else False,
        "d135_limited_endpoint_pass": "limited endpoint pass | `True`" in D135_REPORT.read_text(encoding="utf-8") if D135_REPORT.exists() else False,
    }


def matrix_rows(summary: dict[str, Any]) -> list[dict[str, Any]]:
    sampler_pass = (
        summary["d136_b16_strong_tau_diagnostic_support"]
        and summary["d136_seed_count"] >= 2
        and summary["d136_finite_moving"]
        and summary["d136_acceptance_ok"]
        and summary["d136_tau_strong"]
        and summary["d136_logprob_neighborhood_ok"]
        and summary["d136_watched_spread_ok"]
    )
    posterior_summaries_present = summary["d136_parameter_rows"] >= 45 and summary["d136_watched_rows"] > 0
    economic_interpretation_present = False
    independent_fresh_campaign = False
    return [
        {
            "row_id": "D220-R01",
            "criterion": "named validation surface",
            "status": "PASS" if summary["surface_of_record"] == "limited B16 bridge" else "FAIL",
            "evidence": f"surface_of_record={summary['surface_of_record']}",
            "committee_meaning": "posterior evidence is surface-bound, not free-floating",
            "next_needed": "select surface of record" if summary["surface_of_record"] != "limited B16 bridge" else "none",
        },
        {
            "row_id": "D220-R02",
            "criterion": "sampler diagnostic floor",
            "status": "PASS" if sampler_pass else "FAIL",
            "evidence": (
                f"seed_count={summary['d136_seed_count']}; finite_moving={summary['d136_finite_moving']}; "
                f"acceptance={summary['d136_acceptance_min']:.4g}-{summary['d136_acceptance_max']:.4g}; "
                f"min steps/(50 tau)={summary['d136_min_steps_over_50tau_min']:.4g}"
            ),
            "committee_meaning": "D136 gives strong posterior-diagnostic support for limited B16",
            "next_needed": "repair/extend chains" if not sampler_pass else "none",
        },
        {
            "row_id": "D220-R03",
            "criterion": "posterior parameter summaries present",
            "status": "PASS" if posterior_summaries_present else "FAIL",
            "evidence": f"parameter rows={summary['d136_parameter_rows']}; watched rows={summary['d136_watched_rows']}",
            "committee_meaning": "raw chains have been reduced to reader-facing parameter summaries",
            "next_needed": "write posterior summary tables" if not posterior_summaries_present else "none",
        },
        {
            "row_id": "D220-R04",
            "criterion": "cross-replicate stability",
            "status": "PASS" if summary["d136_watched_spread_ok"] else "FAIL",
            "evidence": f"best log-prob spread={summary['d136_best_log_prob_spread']:.4g}; worst watched spread/sd={summary['d136_worst_watched_median_spread_over_pooled_sd']:.4g}",
            "committee_meaning": "watched medians agree across the two D136 combined seeds",
            "next_needed": "run additional replicate or diagnose spread" if not summary["d136_watched_spread_ok"] else "none",
        },
        {
            "row_id": "D220-R05",
            "criterion": "posterior moments and economic interpretation",
            "status": "FAIL" if not economic_interpretation_present else "PASS",
            "evidence": "D136 explicitly records no posterior moment or economic interpretation claim.",
            "committee_meaning": "publication-grade posterior evidence requires interpreted posterior objects, not only sampler diagnostics",
            "next_needed": "write surface-bound posterior moment/economic-quantity chapter or accepted-equivalent validation certificate",
        },
        {
            "row_id": "D220-R06",
            "criterion": "independent fresh posterior campaign or accepted append-only qualification",
            "status": "PARTIAL" if not independent_fresh_campaign else "PASS",
            "evidence": "D136 uses append-only continuation of two D132 B16 chains; this is accepted diagnostic support with limits, not a fresh independent campaign.",
            "committee_meaning": "append-only evidence must be qualified unless the committee accepts it as equivalent",
            "next_needed": "either run fresh bounded replicates or write an explicit append-only equivalence defense",
        },
        {
            "row_id": "D220-R07",
            "criterion": "nonclaim boundary",
            "status": "PASS" if summary["d136_nonclaims_include_no_posterior_moments"] else "FAIL",
            "evidence": f"no posterior moment/economic interpretation nonclaim={summary['d136_nonclaims_include_no_posterior_moments']}",
            "committee_meaning": "prevents limited-B16 posterior diagnostics from becoming final BGS truth claims",
            "next_needed": "restore nonclaims" if not summary["d136_nonclaims_include_no_posterior_moments"] else "none",
        },
    ]


def blocker_rows(matrix: list[dict[str, Any]]) -> list[dict[str, Any]]:
    posterior_closed = all(row["status"] == "PASS" for row in matrix)
    open_rows = [row for row in matrix if row["status"] != "PASS"]
    next_needed = "; ".join(row["next_needed"] for row in open_rows if row["next_needed"] != "none")
    return [
        {
            "committee_blocker": "publication-grade posterior evidence",
            "status_after_d220": "closed_for_limited_b16_surface" if posterior_closed else "open",
            "d220_effect": (
                "posterior/equivalent validation accepted for limited-B16 surface of record"
                if posterior_closed
                else "D136 strong sampler diagnostics are accepted as diagnostic support, but posterior/equivalent validation remains open"
            ),
            "next_needed": "none" if posterior_closed else next_needed,
        },
        {
            "committee_blocker": "final candidate model and matched code surface",
            "status_after_d220": "open_surface_of_record_only",
            "d220_effect": "posterior boundary is limited to D219 surface of record and cannot promote final BGS truth",
            "next_needed": "final-surface defense or source-backed model-surface repair",
        },
        {
            "committee_blocker": "independent synthetic-data or known-truth validation",
            "status_after_d220": "open",
            "d220_effect": "posterior boundary does not replace the D218 synthetic known-truth validation rows",
            "next_needed": "surface-bound end-to-end validation pipeline and posterior/equivalent known-truth validation",
        },
    ]


def write_records(result: dict[str, Any], matrix: list[dict[str, Any]], blockers: list[dict[str, Any]]) -> None:
    matrix_table = ["| criterion | status | evidence | next needed |", "| --- | --- | --- | --- |"]
    for row in matrix:
        matrix_table.append(f"| {row['criterion']} | {row['status']} | {row['evidence']} | {row['next_needed']} |")
    blocker_table = ["| blocker | status after D220 | next needed |", "| --- | --- | --- |"]
    for row in blockers:
        blocker_table.append(f"| {row['committee_blocker']} | {row['status_after_d220']} | {row['next_needed']} |")

    BOUNDARY_MEMO.write_text(
        "\n".join(
            [
                "# Posterior/Equivalent Validation Boundary Memo",
                "",
                "Decision: D136 is strong posterior-diagnostic support for the limited-B16 surface of record, but it is not yet publication-grade posterior/equivalent validation.",
                "",
                "The missing pieces are not generic debugging. They are specific: surface-bound posterior moments and economic quantities, plus either an explicit defense that append-only D132/D136 evidence is acceptable as equivalent validation or a fresh bounded replicate plan.",
                "",
                "Validation matrix:",
                "",
                *matrix_table,
                "",
            ]
        ),
        encoding="utf-8",
    )
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D220 Phase Result: Limited-B16 Posterior/Equivalent Validation Boundary Gate",
                "",
                f"Verdict: `{result['verdict']}`",
                "",
                result["interpretation"],
                "",
                "Validation matrix:",
                "",
                *matrix_table,
                "",
                "Committee blocker update:",
                "",
                *blocker_table,
                "",
                "Nonclaims: no final BGS truth, no full-54/active-CBL posterior claim, no shock extraction, no counterfactual readiness, and no publication-grade committee readiness.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text("\n".join(["# D220 Gap Ledger Update", "", *blocker_table, ""]), encoding="utf-8")
    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior PI Readout D220",
                "",
                result["interpretation"],
                "",
                "Plain-English status: the chains are no longer the obvious weak link for limited B16. D136 has strong diagnostic support. What is missing for a committee posterior claim is an interpreted posterior/economic-quantity package, plus a decision about whether append-only chains are acceptable or whether fresh bounded replicates are required.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D220 Node 001: Posterior/Equivalent Boundary\n\n"
        f"Verdict: `{result['verdict']}`.\n\n"
        "Hypothesis: existing D136 strong tau evidence might close the posterior blocker for the limited-B16 surface of record.\n\n"
        "Result: narrowed, not closed. Strong sampler diagnostics pass, but posterior/economic interpretation and append-only equivalence rows remain open.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in (RUN, NODE_DIR):
        path.mkdir(parents=True, exist_ok=True)
    required = [PLAN, D126_LEDGER, D135_REPORT, D136_RESULT, D136_REPS, D136_PARAMS, D136_WATCHED, D218_RESULT, D219_RESULT]
    missing = [rel(path) for path in required if not path.exists()]
    result: dict[str, Any] = {
        "phase": "D220",
        "objective": "limited-B16 posterior/equivalent validation boundary gate",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "plan": rel(PLAN),
        "nonclaims": [
            "no_final_bgs_truth",
            "no_full54_active_cbl_posterior_claim",
            "no_shock_extraction",
            "no_counterfactual_readiness",
            "no_publication_grade_committee_readiness",
        ],
    }
    if missing:
        result.update(
            {
                "verdict": "D220_BLOCKED_MISSING_REQUIRED_EVIDENCE",
                "missing_inputs": missing,
                "interpretation": "D220 cannot classify posterior/equivalent validation because required evidence artifacts are missing.",
                "elapsed_seconds": round(time.time() - started, 6),
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return 1

    summary = summarize()
    matrix = matrix_rows(summary)
    blockers = blocker_rows(matrix)
    posterior_closed = all(row["status"] == "PASS" for row in matrix)
    verdict = (
        "D220_LIMITED_B16_POSTERIOR_EQUIVALENT_VALIDATION_ACCEPTED"
        if posterior_closed
        else "D220_LIMITED_B16_POSTERIOR_DIAGNOSTIC_SUPPORT_ACCEPTED_VALIDATION_OPEN"
    )
    result.update(
        {
            "verdict": verdict,
            "posterior_equivalent_validation_closed": posterior_closed,
            "summary": summary,
            "matrix_status_counts": {
                status: sum(1 for row in matrix if row["status"] == status)
                for status in sorted({row["status"] for row in matrix})
            },
            "interpretation": (
                "D220 accepts D136 as strong posterior-diagnostic support for the limited-B16 surface of record, but does not close the publication-grade posterior/equivalent validation blocker. "
                "The sampler side is no longer the obvious missing row: two combined B16 seeds are finite and moving, acceptance is about 0.184-0.186, the predeclared strong tau gate passes, and watched cross-replicate spreads are small. "
                "The remaining gap is committee-facing posterior validation: D136 explicitly made no posterior moment or economic interpretation claim, and the evidence is append-only continuation of two D132 chains unless an explicit equivalence defense is accepted."
            )
            if not posterior_closed
            else "D220 accepts the existing posterior/equivalent validation package for the limited-B16 surface of record.",
            "artifacts": {
                "matrix": rel(MATRIX_TSV),
                "blocker_update": rel(BLOCKER_TSV),
                "boundary_memo": rel(BOUNDARY_MEMO),
                "phase_result": rel(PHASE_RESULT),
                "gap_ledger": rel(GAP_LEDGER),
                "senior_readout": rel(SENIOR_READOUT),
            },
            "elapsed_seconds": round(time.time() - started, 6),
        }
    )
    write_tsv(
        MATRIX_TSV,
        matrix,
        ["row_id", "criterion", "status", "evidence", "committee_meaning", "next_needed"],
    )
    write_tsv(
        BLOCKER_TSV,
        blockers,
        ["committee_blocker", "status_after_d220", "d220_effect", "next_needed"],
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    write_records(result, matrix, blockers)
    return 0 if posterior_closed else 2


if __name__ == "__main__":
    raise SystemExit(main())
