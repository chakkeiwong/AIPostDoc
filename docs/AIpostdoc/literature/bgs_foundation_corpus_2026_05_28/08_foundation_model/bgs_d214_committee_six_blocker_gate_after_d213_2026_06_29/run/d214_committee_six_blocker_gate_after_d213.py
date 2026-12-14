#!/usr/bin/env python3
"""D214 committee six-blocker gate after D213.

This is a classification and report-repair gate. It does not run posterior,
MCMC, optimizers, or counterfactual simulations.
"""

from __future__ import annotations

import csv
import json
import platform
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
REPORT_DIR = ROOT / "docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29"
REPORT_TEX = REPORT_DIR / "bgs_human_derivation_monograph_d176.tex"
REPORT_TEXT = REPORT_DIR / "bgs_human_derivation_monograph_d176_pdf_text.txt"

D205 = FOUNDATION / "bgs_d205_committee_blocker_and_code_surface_report_integration_2026_06_29/d205_phase_result.md"
D211 = FOUNDATION / "bgs_d211_final_candidate_surface_gate_2026_06_29/d211_phase_result.md"
D212 = FOUNDATION / "bgs_d212_dynare_clean_objective_extraction_repair_2026_06_29/d212_phase_result.md"
D213 = FOUNDATION / "bgs_d213_clean_dynare_selected_point_harness_2026_06_29/d213_phase_result.md"
D213_MATRIX = FOUNDATION / "bgs_d213_clean_dynare_selected_point_harness_2026_06_29/run/d213_clean_dynare_selected_point_matrix.tsv"

MATRIX_TSV = RUN / "d214_committee_six_blocker_matrix.tsv"
TEXT_CHECK_TSV = RUN / "d214_report_text_checks.tsv"
RESULT_JSON = RUN / "d214_committee_six_blocker_gate_after_d213_result.json"
NODE_CARD = NODE_CARDS / "d214_node_001_six_blocker_gate_after_d213.md"


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def main() -> None:
    started = time.time()
    for path in (RUN, NODE_CARDS):
        path.mkdir(parents=True, exist_ok=True)

    result: dict[str, Any] = {
        "phase": "D214",
        "objective": "committee six-blocker gate after D213",
        "git_commit": subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=str(ROOT),
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        ).stdout.strip(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "non_claims": [
            "no_final_bgs_truth",
            "no_committee_ready_publication_grade_replication_report",
            "no_publication_grade_posterior_validity",
            "no_final_candidate_selection",
            "no_exact_structural_obc_effect_size_validation",
            "no_independent_end_to_end_counterfactual_regeneration_closure",
            "no_publication_grade_synthetic_recovery",
        ],
    }

    required = [D205, D211, D212, D213, D213_MATRIX, REPORT_TEX]
    missing = [rel(path) for path in required if not path.exists()]
    if missing:
        result["verdict"] = "D214_BLOCKED_MISSING_INPUTS"
        result["missing_inputs"] = missing
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    d213_text = read_text(D213)
    d213_pass = "D213_CLEAN_DYNARE_SELECTED_POINT_HARNESS_PASS_LIMITED_B16" in d213_text

    matrix_rows = [
        {
            "blocker": "final candidate model and matched code surface",
            "status_after_d213": "open",
            "evidence": "D211 rejects promotion of the limited-B16 bridge to selected final BGS candidate.",
            "d213_effect": "none except cleaner limited-B16 evidence",
            "next_needed": "declare and defend final candidate surface; explain active-liquidity/full-surface inclusion or exclusion; match pydsge and Dynare on that surface",
        },
        {
            "blocker": "publication-grade posterior evidence",
            "status_after_d213": "open",
            "evidence": "D136 gives strong-tau diagnostic support with limits; D211 still records no publication-grade posterior moments/economic interpretation.",
            "d213_effect": "none; selected-point likelihood harness is not posterior exploration",
            "next_needed": "posterior protocol or accepted equivalent for selected candidate with convergence, effective sample, posterior moments, and veto diagnostics",
        },
        {
            "blocker": "full-path exact OBC comparator or accepted approximation standard",
            "status_after_d213": "open",
            "evidence": "D202/D211 keep exact structural lower-bound validation open; official masks remain OBC-flagged in current diagnostics.",
            "d213_effect": "none; synthetic selected-point likelihood replay does not validate OBC regimes",
            "next_needed": "exact pydsge-internal full-path replay, timing-aware Dynare/OccBin comparator, or reviewed approximation standard",
        },
        {
            "blocker": "official QE/CBL structural effect-size validation",
            "status_after_d213": "open",
            "evidence": "Author-output replay reproduces stored headline numbers, but D199-D202 keep structural effect-size validation blocked by OBC flags and approximation boundary.",
            "d213_effect": "none; selected-point synthetic likelihood replay does not validate counterfactual effect sizes",
            "next_needed": "tie headline effects to accepted exact regime path or accepted approximation standard",
        },
        {
            "blocker": "independent end-to-end regeneration pipeline",
            "status_after_d213": "partial",
            "evidence": "D199-D202 provide bounded fresh quantity mechanics but official masked rows remain OBC-flagged; D213 repairs selected-point synthetic Dynare automation only.",
            "d213_effect": "narrows selected-point Dynare automation; does not close end-to-end model/data/posterior/shock/mask counterfactual provenance",
            "next_needed": "fresh route from model, data, posterior objects, shocks, and policy masks to quantities under accepted regime or approximation contract",
        },
        {
            "blocker": "independent synthetic-data or known-truth validation",
            "status_after_d213": "narrowed",
            "evidence": "D213 cleanly replays all twelve D198 limited-B16 selected points with worst objective residual about 4.89347e-05 and worst pydsge-Dynare likelihood residual about 1.09930e-04.",
            "d213_effect": "dirty selected-point Dynare teardown is no longer the blocker for the D198 limited-B16 selected-point matrix",
            "next_needed": "posterior or accepted-equivalent known-truth validation for the selected final candidate, or accepted infeasibility certificate",
        },
    ]

    write_tsv(
        MATRIX_TSV,
        matrix_rows,
        ["blocker", "status_after_d213", "evidence", "d213_effect", "next_needed"],
    )

    tex_text = read_text(REPORT_TEX)
    checks = [
        {
            "check": "six_blockers_present",
            "pattern": "six concrete blocker families",
            "status": "pass" if "six concrete blocker families" in tex_text else "fail",
        },
        {
            "check": "d213_all_twelve_present",
            "pattern": "all twelve selected points",
            "status": "pass" if "all twelve selected points" in tex_text else "fail",
        },
        {
            "check": "stale_one_row_claim_absent",
            "pattern": "not yet promoted into the full accepted-amplitude validation harness",
            "status": "fail" if "not yet promoted into the full accepted-amplitude validation harness" in tex_text else "pass",
        },
        {
            "check": "stale_dirty_automation_as_current_blocker_absent",
            "pattern": "unresolved Dynare automation limitation",
            "status": "fail" if "unresolved Dynare automation limitation" in tex_text else "pass",
        },
        {
            "check": "non_endpoint_present",
            "pattern": "not the committee endpoint",
            "status": "pass" if "not the committee endpoint" in tex_text else "fail",
        },
    ]
    write_tsv(TEXT_CHECK_TSV, checks, ["check", "pattern", "status"])

    stale_failures = [row for row in checks if row["status"] == "fail"]
    result["d213_pass"] = d213_pass
    result["matrix_tsv"] = rel(MATRIX_TSV)
    result["text_check_tsv"] = rel(TEXT_CHECK_TSV)
    result["text_checks"] = checks
    result["blocker_status_counts"] = {
        status: sum(1 for row in matrix_rows if row["status_after_d213"] == status)
        for status in sorted({row["status_after_d213"] for row in matrix_rows})
    }
    result["decision"] = {
        "selected_point_dynare_automation_repaired_for_d198_limited_b16": bool(d213_pass),
        "committee_submission_ready": False,
        "final_candidate_selected": False,
        "next_frontier": "repair_report_stale_d213_language_then_choose posterior_or_final_surface_gate",
    }
    if not d213_pass:
        result["verdict"] = "D214_BLOCKED_D213_NOT_PASS"
    elif stale_failures:
        result["verdict"] = "D214_GATE_IDENTIFIED_STALE_REPORT_LANGUAGE_REPAIR_REQUIRED"
        result["stale_failures"] = stale_failures
    else:
        result["verdict"] = "D214_SIX_BLOCKER_GATE_PASS_AFTER_D213_WITH_LIMITS"
        result["next_frontier"] = "select_next_evidence_bearing_blocker_frontier"

    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    NODE_CARD.write_text(
        "# D214 Node: Six-Blocker Gate After D213\n\n"
        f"Verdict: `{result['verdict']}`.\n\n"
        "D213 repairs selected-point Dynare automation for the D198 limited-B16 synthetic matrix. "
        "It does not select the final BGS candidate, prove posterior validity, or close committee readiness.\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
