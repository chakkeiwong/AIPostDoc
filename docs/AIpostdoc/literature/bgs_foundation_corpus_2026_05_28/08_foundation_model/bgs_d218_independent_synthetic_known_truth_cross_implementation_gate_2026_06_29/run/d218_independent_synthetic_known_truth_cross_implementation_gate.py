#!/usr/bin/env python3
"""D218 independent synthetic/known-truth cross-implementation gate."""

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

D198_RESULT = FOUNDATION / "bgs_d198_scale_consistent_synthetic_truth_repair_2026_06_29/run/d198_scale_consistent_synthetic_truth_repair_result.json"
D210_RESULT = FOUNDATION / "bgs_d210_existing_evidence_against_d209_protocol_2026_06_29/run/d210_existing_evidence_against_d209_protocol_result.json"
D210_ROWS = FOUNDATION / "bgs_d210_existing_evidence_against_d209_protocol_2026_06_29/run/d210_protocol_row_classification.tsv"
D213_RESULT = FOUNDATION / "bgs_d213_clean_dynare_selected_point_harness_2026_06_29/run/d213_clean_dynare_selected_point_harness_result.json"
D213_MATRIX = FOUNDATION / "bgs_d213_clean_dynare_selected_point_harness_2026_06_29/run/d213_clean_dynare_selected_point_matrix.tsv"
D215_RESULT = FOUNDATION / "bgs_d215_final_candidate_surface_decision_gate_2026_06_29/run/d215_final_candidate_surface_decision_gate_result.json"
D216_BLOCKERS = FOUNDATION / "bgs_d216_committee_submission_six_blocker_closure_push_2026_06_29/run/d216_committee_six_blocker_status.tsv"
PLAN = ROOT / "docs/plans/bgs_d218_independent_synthetic_known_truth_cross_implementation_gate_plan_2026_06_29.md"

RESULT_JSON = RUN / "d218_independent_synthetic_known_truth_cross_implementation_gate_result.json"
EVIDENCE_TSV = RUN / "d218_synthetic_known_truth_evidence_matrix.tsv"
BLOCKER_TSV = RUN / "d218_committee_blocker_update.tsv"
PHASE_RESULT = PKG / "d218_phase_result.md"
GAP_LEDGER = PKG / "d218_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d218.md"
NODE_CARD = NODE_DIR / "d218_node_001_synthetic_known_truth_cross_implementation_gate.md"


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
    d198 = load_json(D198_RESULT)
    d210 = load_json(D210_RESULT)
    d213 = load_json(D213_RESULT)
    d215 = load_json(D215_RESULT)
    d213_rows = read_tsv(D213_MATRIX)
    d210_rows = read_tsv(D210_ROWS)
    d216_rows = read_tsv(D216_BLOCKERS)

    selected_final = bool(d215.get("decision", {}).get("selected_final_candidate_exists"))
    d213_return_ok = d213.get("verdict") == "D213_CLEAN_DYNARE_SELECTED_POINT_HARNESS_PASS_LIMITED_B16"
    d213_all_rows_ok = bool(d213_rows) and all(
        row.get("returncode") == "0"
        and fnum(row.get("info0")) == 0
        and row.get("classification") == "clean_replay_pass"
        for row in d213_rows
    )
    d213_worst_resid = max(
        (abs(fnum(row.get("abs_direct_minus_pydsge_likelihood"))) for row in d213_rows),
        default=math.nan,
    )
    d210_status = {row.get("protocol_row", ""): row.get("status", "") for row in d210_rows}
    synthetic_blocker = next(
        (row for row in d216_rows if row.get("blocker") == "independent synthetic-data or known-truth validation"),
        {},
    )

    return {
        "d198_verdict": d198.get("verdict", ""),
        "d198_sample_count": d198.get("sample_count", 0),
        "d198_parity_pass": bool(d198.get("parity_pass")),
        "d198_worst_abs_likelihood_residual": fnum(d198.get("worst_abs_likelihood_residual")),
        "d198_d196_local_beats_scale_truth_count": d198.get("d196_local_beats_scale_truth_count"),
        "d198_d197_endpoint_beats_scale_truth_count": d198.get("d197_endpoint_beats_scale_truth_count"),
        "d210_verdict": d210.get("verdict", ""),
        "d210_deterministic_preflight_pass": bool(d210.get("deterministic_preflight_pass")),
        "d210_status_counts": d210.get("status_counts", {}),
        "d210_posterior_row_status": d210_status.get("posterior or accepted-equivalent validation", ""),
        "d210_candidate_scope_status": d210_status.get("candidate scope", ""),
        "d213_verdict": d213.get("verdict", ""),
        "d213_row_count": len(d213_rows),
        "d213_return_ok": d213_return_ok,
        "d213_all_rows_ok": d213_all_rows_ok,
        "d213_worst_abs_likelihood_residual": d213_worst_resid,
        "d213_pass_count": d213.get("pass_count", 0),
        "selected_final_candidate_exists": selected_final,
        "d215_verdict": d215.get("verdict", ""),
        "d216_synthetic_blocker_status": synthetic_blocker.get("status_after_d216", ""),
        "d216_synthetic_blocker_reason": synthetic_blocker.get("why_not_closed", ""),
    }


def evidence_rows(summary: dict[str, Any]) -> list[dict[str, Any]]:
    dynare_clean = (
        summary["d213_return_ok"]
        and summary["d213_all_rows_ok"]
        and summary["d213_row_count"] == 12
        and summary["d213_worst_abs_likelihood_residual"] <= 1e-3
    )
    deterministic_preflight = (
        summary["d198_parity_pass"]
        and summary["d210_deterministic_preflight_pass"]
        and summary["d198_d196_local_beats_scale_truth_count"] == 0
        and summary["d198_d197_endpoint_beats_scale_truth_count"] == 0
    )
    posterior_equivalent = summary["d210_posterior_row_status"] == "PASS"
    selected_final = summary["selected_final_candidate_exists"]

    return [
        {
            "gate_row": "selected final candidate surface",
            "status": "PASS" if selected_final else "FAIL",
            "evidence": f"D215 verdict={summary['d215_verdict']}; selected_final_candidate_exists={selected_final}",
            "committee_meaning": "required before synthetic validation can certify final BGS code",
            "next_needed": "select and defend final BGS candidate surface" if not selected_final else "none",
        },
        {
            "gate_row": "accepted-amplitude DGP and scale-consistent truth",
            "status": "PASS" if summary["d198_sample_count"] >= 3 and summary["d198_parity_pass"] else "FAIL",
            "evidence": (
                f"D198 samples={summary['d198_sample_count']}; parity_pass={summary['d198_parity_pass']}; "
                f"worst residual={summary['d198_worst_abs_likelihood_residual']:.6g}"
            ),
            "committee_meaning": "low-amplitude bridge has a declared DGP/truth contract",
            "next_needed": "repair DGP/truth contract" if not summary["d198_parity_pass"] else "none for limited-B16 accepted-amplitude lane",
        },
        {
            "gate_row": "pydsge deterministic recovery preflight",
            "status": "PASS" if deterministic_preflight else "FAIL",
            "evidence": (
                f"D210 deterministic_preflight_pass={summary['d210_deterministic_preflight_pass']}; "
                f"D196 beats={summary['d198_d196_local_beats_scale_truth_count']}; "
                f"D197 beats={summary['d198_d197_endpoint_beats_scale_truth_count']}"
            ),
            "committee_meaning": "scale-consistent truth beats declared local/profile comparison points on tested seeds",
            "next_needed": "rerun recovery/profile ladder under D209" if not deterministic_preflight else "none for deterministic preflight",
        },
        {
            "gate_row": "clean Dynare selected-point replay",
            "status": "PASS" if dynare_clean else "FAIL",
            "evidence": (
                f"D213 rows={summary['d213_row_count']}; all_rows_ok={summary['d213_all_rows_ok']}; "
                f"worst pydsge-Dynare residual={summary['d213_worst_abs_likelihood_residual']:.6g}"
            ),
            "committee_meaning": "the old dirty-teardown limitation is retired for selected-point likelihood replay",
            "next_needed": "repair clean Dynare harness or document limitation" if not dynare_clean else "none for selected-point replay",
        },
        {
            "gate_row": "independent end-to-end synthetic regeneration",
            "status": "PARTIAL",
            "evidence": "D198/D213 cover selected points and preserved synthetic samples; no single final-surface end-to-end regeneration-to-validation command is accepted.",
            "committee_meaning": "strong code-bridge evidence, not an independent final validation pipeline",
            "next_needed": "single final-surface pipeline from DGP through pydsge and Dynare likelihood/recovery outputs",
        },
        {
            "gate_row": "posterior or accepted-equivalent known-truth validation",
            "status": "PASS" if posterior_equivalent else "FAIL",
            "evidence": f"D210 posterior/equivalent row status={summary['d210_posterior_row_status'] or 'missing'}",
            "committee_meaning": "required to close the synthetic/known-truth blocker",
            "next_needed": "execute bounded posterior/equivalent known-truth validation protocol or write accepted infeasibility certificate",
        },
    ]


def blocker_rows(evidence: list[dict[str, Any]]) -> list[dict[str, Any]]:
    all_pass = all(row["status"] == "PASS" for row in evidence)
    failed = [row for row in evidence if row["status"] != "PASS"]
    next_needed = "; ".join(row["next_needed"] for row in failed if row["next_needed"] != "none")
    return [
        {
            "committee_blocker": "independent synthetic-data or known-truth validation",
            "status_after_d218": "closed" if all_pass else "open",
            "d218_effect": (
                "closed by cross-implementation selected-final-candidate posterior/equivalent validation"
                if all_pass
                else "narrowed: clean Dynare selected-point evidence now passes, but final-candidate and posterior/equivalent rows remain open"
            ),
            "next_needed": "none" if all_pass else next_needed,
        },
        {
            "committee_blocker": "independent end-to-end regeneration pipeline",
            "status_after_d218": "partial",
            "d218_effect": "D218 preserves selected-point synthetic bridge evidence but does not create a single final-surface pipeline",
            "next_needed": "build single final-surface command or documented pipeline after final candidate selection",
        },
        {
            "committee_blocker": "publication-grade posterior evidence",
            "status_after_d218": "open",
            "d218_effect": "D218 confirms posterior/equivalent known-truth validation is still absent",
            "next_needed": "posterior or accepted-equivalent validation after final surface decision",
        },
    ]


def write_records(result: dict[str, Any], evidence: list[dict[str, Any]], blockers: list[dict[str, Any]]) -> None:
    ev_table = ["| row | status | evidence | next needed |", "| --- | --- | --- | --- |"]
    for row in evidence:
        ev_table.append(f"| {row['gate_row']} | {row['status']} | {row['evidence']} | {row['next_needed']} |")
    bl_table = ["| blocker | status after D218 | next needed |", "| --- | --- | --- |"]
    for row in blockers:
        bl_table.append(f"| {row['committee_blocker']} | {row['status_after_d218']} | {row['next_needed']} |")

    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D218 Phase Result: Independent Synthetic Known-Truth Cross-Implementation Gate",
                "",
                f"Verdict: `{result['verdict']}`",
                "",
                result["interpretation"],
                "",
                "Evidence matrix:",
                "",
                *ev_table,
                "",
                "Committee blocker update:",
                "",
                *bl_table,
                "",
                "Nonclaims: no final BGS truth, no committee-readiness claim, no publication-grade posterior claim, no source YAML/data/model edits, and no full-amplitude validation claim.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "\n".join(["# D218 Gap Ledger Update", "", *bl_table, ""]),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior PI Readout D218",
                "",
                result["interpretation"],
                "",
                "Plain-English status: pydsge and Dynare now agree cleanly on the limited-B16 selected synthetic likelihood points, so the old Dynare dirty-teardown concern should not be used against those selected-point checks. The blocker still does not close because the tested surface is not the selected final BGS candidate and no posterior or accepted-equivalent known-truth validation has passed.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D218 Node 001: Synthetic Known-Truth Cross-Implementation Gate\n\n"
        f"Verdict: `{result['verdict']}`.\n\n"
        "Hypothesis: D213's clean Dynare selected-point harness might close the independent synthetic/known-truth blocker.\n\n"
        "Result: it retires the selected-point Dynare cleanliness limitation, but the final-candidate and posterior/equivalent validation rows remain open.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in (RUN, NODE_DIR):
        path.mkdir(parents=True, exist_ok=True)

    required = [PLAN, D198_RESULT, D210_RESULT, D210_ROWS, D213_RESULT, D213_MATRIX, D215_RESULT, D216_BLOCKERS]
    missing = [rel(path) for path in required if not path.exists()]
    result: dict[str, Any] = {
        "phase": "D218",
        "objective": "independent synthetic/known-truth cross-implementation gate",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "plan": rel(PLAN),
        "nonclaims": [
            "no_final_bgs_truth",
            "no_committee_readiness_claim",
            "no_publication_grade_posterior_claim",
            "no_source_yaml_data_model_edits",
            "no_full_amplitude_validation_claim",
        ],
    }
    if missing:
        result.update(
            {
                "verdict": "D218_BLOCKED_MISSING_REQUIRED_EVIDENCE",
                "missing_inputs": missing,
                "interpretation": "D218 cannot classify the synthetic known-truth blocker because required evidence artifacts are missing.",
                "elapsed_seconds": round(time.time() - started, 6),
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return 1

    summary = summarize()
    evidence = evidence_rows(summary)
    blockers = blocker_rows(evidence)
    all_pass = all(row["status"] == "PASS" for row in evidence)
    verdict = (
        "D218_SYNTHETIC_KNOWN_TRUTH_BLOCKER_CLOSED"
        if all_pass
        else "D218_SYNTHETIC_KNOWN_TRUTH_BLOCKER_NARROWED_NOT_CLOSED"
    )
    result.update(
        {
            "verdict": verdict,
            "committee_synthetic_blocker_closed": all_pass,
            "summary": summary,
            "evidence_status_counts": {
                status: sum(1 for row in evidence if row["status"] == status)
                for status in sorted({row["status"] for row in evidence})
            },
            "interpretation": (
                "D218 narrows but does not close the independent synthetic-data/known-truth committee blocker. "
                "The important positive change is that D213 now provides a clean Dynare selected-point replay: all twelve selected synthetic likelihood points return code 0, have Dynare info0=0, and keep the pydsge-Dynare likelihood residual below 1e-3. "
                "Together with D198/D210, this supports a limited-B16 accepted-amplitude code bridge. "
                "It still cannot certify committee validation because D215 says no final BGS candidate surface is selected, the evidence is selected-point rather than end-to-end final-surface regeneration, and posterior or accepted-equivalent known-truth validation remains absent."
            )
            if not all_pass
            else "D218 closes the synthetic known-truth blocker under the declared cross-implementation gate.",
            "artifacts": {
                "evidence_matrix": rel(EVIDENCE_TSV),
                "blocker_update": rel(BLOCKER_TSV),
                "phase_result": rel(PHASE_RESULT),
                "gap_ledger": rel(GAP_LEDGER),
                "senior_readout": rel(SENIOR_READOUT),
            },
            "elapsed_seconds": round(time.time() - started, 6),
        }
    )

    write_tsv(
        EVIDENCE_TSV,
        evidence,
        ["gate_row", "status", "evidence", "committee_meaning", "next_needed"],
    )
    write_tsv(
        BLOCKER_TSV,
        blockers,
        ["committee_blocker", "status_after_d218", "d218_effect", "next_needed"],
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    write_records(result, evidence, blockers)
    return 0 if all_pass else 2


if __name__ == "__main__":
    raise SystemExit(main())
