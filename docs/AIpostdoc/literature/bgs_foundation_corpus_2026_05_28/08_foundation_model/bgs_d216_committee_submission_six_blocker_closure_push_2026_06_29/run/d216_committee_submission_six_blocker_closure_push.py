#!/usr/bin/env python3
"""D216 committee-submission six-blocker closure push.

This controller performs bounded reruns of the current executable evidence and
then classifies the six committee-submission blockers. It is deliberately
conservative: a rerun pass can support a blocker row, but cannot close a gate
whose scientific condition is absent.
"""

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
LOGS = RUN / "logs"
NODE_DIR = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
REPORT_DIR = ROOT / "docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29"
REPORT_TEX = REPORT_DIR / "bgs_human_derivation_monograph_d176.tex"
REPORT_TEXT = REPORT_DIR / "bgs_human_derivation_monograph_d176_pdf_text.txt"

D139A = FOUNDATION / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28"
D139A_SCRIPT = D139A / "run/d139a_same_surface_replication_gate.py"
D139A_OBJECTIVE = D139A / "run/objective_accounting.tsv"

D199 = FOUNDATION / "bgs_d199_independent_counterfactual_quantity_regeneration_2026_06_29"
D199_SCRIPT = D199 / "run/d199_independent_counterfactual_quantity_regeneration.py"
D199_FLAG = D199 / "run/d199_obc_flag_veto_ledger.tsv"
D199_QUANTITY = D199 / "run/d199_independent_quantity_summary.tsv"

D213 = FOUNDATION / "bgs_d213_clean_dynare_selected_point_harness_2026_06_29"
D213_SCRIPT = D213 / "run/d213_clean_dynare_selected_point_harness.py"
D213_MATRIX = D213 / "run/d213_clean_dynare_selected_point_matrix.tsv"

D202_MATRIX = FOUNDATION / "bgs_d202_committee_obc_approximation_boundary_decision_2026_06_29/run/d202_obc_approximation_boundary_decision_matrix.tsv"
D214_MATRIX = FOUNDATION / "bgs_d214_committee_six_blocker_gate_after_d213_2026_06_29/run/d214_committee_six_blocker_matrix.tsv"
D215_MATRIX = FOUNDATION / "bgs_d215_final_candidate_surface_decision_gate_2026_06_29/run/d215_candidate_surface_decision_matrix.tsv"

PLAN = ROOT / "docs/plans/bgs_d216_committee_submission_six_blocker_closure_push_plan_2026_06_29.md"
RESULT_JSON = RUN / "d216_committee_submission_six_blocker_closure_push_result.json"
BLOCKER_TSV = RUN / "d216_committee_six_blocker_status.tsv"
RUNTIME_TSV = RUN / "d216_runtime_rerun_status.tsv"
TEXT_CHECK_TSV = RUN / "d216_report_text_checks.tsv"
PHASE_RESULT = PKG / "d216_phase_result.md"
GAP_LEDGER = PKG / "d216_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d216.md"
NODE_CARD = NODE_DIR / "d216_node_001_six_blocker_committee_push.md"
BGS_PY38 = Path("/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python")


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


def run_logged(name: str, cmd: list[str], cwd: Path, timeout_seconds: int) -> dict[str, Any]:
    LOGS.mkdir(parents=True, exist_ok=True)
    stdout_path = LOGS / f"{name}_stdout.log"
    stderr_path = LOGS / f"{name}_stderr.log"
    started = time.time()
    if not cmd[0]:
        return {
            "check": name,
            "command": "",
            "cwd": rel(cwd),
            "returncode": "",
            "seconds": 0.0,
            "status": "skipped",
            "stdout_log": "",
            "stderr_log": "",
            "interpretation": "not requested",
        }
    try:
        proc = subprocess.run(
            cmd,
            cwd=str(cwd),
            timeout=timeout_seconds,
            check=False,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        stdout_path.write_text(proc.stdout, encoding="utf-8")
        stderr_path.write_text(proc.stderr, encoding="utf-8")
        return {
            "check": name,
            "command": " ".join(cmd),
            "cwd": rel(cwd),
            "returncode": proc.returncode,
            "seconds": round(time.time() - started, 3),
            "status": "returncode_0" if proc.returncode == 0 else "nonzero_returncode",
            "stdout_log": rel(stdout_path),
            "stderr_log": rel(stderr_path),
            "interpretation": "bounded rerun completed" if proc.returncode == 0 else "bounded rerun returned nonzero",
        }
    except subprocess.TimeoutExpired as exc:
        stdout = exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        stderr = exc.stderr.decode() if isinstance(exc.stderr, bytes) else (exc.stderr or "")
        stdout_path.write_text(stdout, encoding="utf-8")
        stderr_path.write_text(stderr + "\nTIMEOUT_EXPIRED\n", encoding="utf-8")
        return {
            "check": name,
            "command": " ".join(cmd),
            "cwd": rel(cwd),
            "returncode": 124,
            "seconds": round(time.time() - started, 3),
            "status": "timeout",
            "stdout_log": rel(stdout_path),
            "stderr_log": rel(stderr_path),
            "interpretation": "bounded rerun timed out; this is runtime evidence, not a scientific veto by itself",
        }


def summarize_d139a() -> dict[str, Any]:
    rows = read_tsv(D139A_OBJECTIVE)
    row = next((item for item in rows if item.get("label") == "d139a_m"), {})
    residual = as_float(row.get("pydsge_llike_minus_dynare_implied_llike"))
    classification = row.get("classification", "")
    return {
        "likelihood_residual": residual,
        "classification": classification,
        "pass": bool(row) and abs(residual) < 0.1 and "SAME_SURFACE" in classification,
    }


def summarize_d199() -> dict[str, Any]:
    rows = read_tsv(D199_FLAG)
    official_rows = [row for row in rows if row.get("mask", "") != "baseline"]
    flag_rows = [row for row in official_rows if as_float(row.get("flag_sum")) > 0]
    quantity_rows = read_tsv(D199_QUANTITY)
    return {
        "flag_rows": len(flag_rows),
        "official_rows": len(official_rows),
        "quantity_rows": len(quantity_rows),
        "mechanical_pipeline_exists": len(quantity_rows) > 0,
        "all_official_mask_rows_flagged": len(official_rows) > 0 and len(flag_rows) == len(official_rows),
    }


def summarize_d213() -> dict[str, Any]:
    rows = read_tsv(D213_MATRIX)
    passes = [row for row in rows if row.get("classification") == "clean_replay_pass"]
    worst_obj = max((abs(as_float(row.get("objective_minus_d198"))) for row in rows), default=math.nan)
    worst_like = max((abs(as_float(row.get("direct_minus_pydsge_likelihood"))) for row in rows), default=math.nan)
    return {
        "row_count": len(rows),
        "pass_count": len(passes),
        "worst_objective_residual": worst_obj,
        "worst_likelihood_residual": worst_like,
        "pass": len(rows) == 12 and len(passes) == 12 and worst_like <= 1e-3,
    }


def summarize_d215() -> dict[str, Any]:
    rows = read_tsv(D215_MATRIX)
    promotable = [row for row in rows if row.get("promotion_decision", "").startswith("promote")]
    limited = next((row for row in rows if row.get("surface") == "limited B16 bridge"), {})
    return {
        "surface_count": len(rows),
        "promotable_count": len(promotable),
        "limited_decision": limited.get("promotion_decision", ""),
        "selected_final_candidate_exists": len(promotable) > 0,
    }


def text_checks() -> list[dict[str, Any]]:
    text = ""
    if REPORT_TEXT.exists():
        text = REPORT_TEXT.read_text(encoding="utf-8", errors="replace")
    normalized = " ".join(
        text.replace("\x1c", "fi").replace("\x1b", "ff").replace("\x1d", "fl").split()
    )
    checks = [
        ("six_blockers_present", "six concrete blocker", True),
        ("synthetic_blocker_present", "independent synthetic-data or known-truth", True),
        ("d215_no_current_surface_present", "no current surface is promotable", True),
        ("plain_not_selected_final_candidate_present", "not the selected final BGS candidate", True),
        ("stale_dirty_automation_absent", "unresolved Dynare automation limitation", False),
        ("stale_one_row_absent", "not yet promoted into the full accepted-amplitude validation harness", False),
    ]
    rows: list[dict[str, Any]] = []
    for name, pattern, should_exist in checks:
        found = pattern in normalized
        rows.append({
            "check": name,
            "pattern": pattern,
            "should_exist": should_exist,
            "found": found,
            "status": "pass" if found == should_exist else "fail",
        })
    return rows


def blocker_rows(d139a: dict[str, Any], d199: dict[str, Any], d213: dict[str, Any], d215: dict[str, Any]) -> list[dict[str, Any]]:
    final_candidate_closed = d215["selected_final_candidate_exists"]
    rows = [
        {
            "blocker": "final candidate model and matched code surface",
            "status_after_d216": "open",
            "direct_evidence": (
                f"D215 considered {d215['surface_count']} surfaces and found "
                f"{d215['promotable_count']} promotable final candidates. The limited B16 row is "
                f"`{d215['limited_decision']}`. D139A same-surface likelihood residual is "
                f"{d139a['likelihood_residual']:.6g}."
            ),
            "why_not_closed": "The best executable surface remains a limited bridge, not a selected final BGS candidate.",
            "next_source_backed_node": "final-surface defense or model-change package resolving active-liquidity/full-surface inclusion before posterior validation",
        },
        {
            "blocker": "publication-grade posterior evidence",
            "status_after_d216": "open",
            "direct_evidence": "No D216 posterior/MCMC run was authorized or executed; existing evidence is diagnostic/bridge evidence only.",
            "why_not_closed": "Selected-point likelihood parity and deterministic preflight are not posterior convergence, posterior moments, or economic interpretation.",
            "next_source_backed_node": "posterior or accepted-equivalent validation protocol after final surface selection",
        },
        {
            "blocker": "full-path exact OBC comparator or accepted approximation standard",
            "status_after_d216": "open",
            "direct_evidence": (
                f"D199 rerun/evidence has {d199['flag_rows']} flagged official-mask rows out of "
                f"{d199['official_rows']} official rows; D202 kept approximation-only boundary."
            ),
            "why_not_closed": "Official policy-mask paths remain OBC-flagged and no exact comparator or reviewed approximation standard has been accepted.",
            "next_source_backed_node": "exact pydsge full-path replay, timing-aware Dynare/OccBin comparator, or written approximation standard reviewed against flagged events",
        },
        {
            "blocker": "official QE/CBL structural effect-size validation",
            "status_after_d216": "open",
            "direct_evidence": (
                f"Mechanical quantity regeneration exists={d199['mechanical_pipeline_exists']} with "
                f"{d199['quantity_rows']} quantity rows, but official-mask rows remain flagged."
            ),
            "why_not_closed": "Fresh quantities are not structural effect-size validation while the regime path is approximation-only or flagged.",
            "next_source_backed_node": "tie headline effect-size rows to accepted exact regime path or accepted approximation standard",
        },
        {
            "blocker": "independent end-to-end regeneration pipeline",
            "status_after_d216": "partial",
            "direct_evidence": (
                f"D199 mechanical regeneration produced {d199['quantity_rows']} quantity rows; "
                f"D213 cleanly replayed {d213['pass_count']}/{d213['row_count']} synthetic selected points."
            ),
            "why_not_closed": "The pipeline is not yet end-to-end from final model, data, posterior objects, shocks, and masks to structurally accepted quantities.",
            "next_source_backed_node": "single command or documented pipeline from final selected surface through posterior/shocks/masks to accepted quantities",
        },
        {
            "blocker": "independent synthetic-data or known-truth validation",
            "status_after_d216": "narrowed, still open",
            "direct_evidence": (
                f"D213 selected-point clean Dynare pass={d213['pass']} with worst likelihood residual "
                f"{d213['worst_likelihood_residual']:.6g}; D198/D213 support limited-B16 accepted-amplitude selected-point parity."
            ),
            "why_not_closed": (
                "The evidence applies to a limited B16 bridge and selected points, while the selected final candidate and posterior or accepted-equivalent known-truth validation remain absent."
            ),
            "next_source_backed_node": "known-truth posterior/equivalent validation on the selected final candidate, or an accepted infeasibility certificate with substitute evidence",
        },
    ]
    if final_candidate_closed:
        rows[0]["status_after_d216"] = "pass"
    return rows


def write_records(result: dict[str, Any], blockers: list[dict[str, Any]]) -> None:
    open_rows = [row for row in blockers if row["status_after_d216"] != "pass"]
    table = [
        "| blocker | status after D216 | next source-backed node |",
        "| --- | --- | --- |",
    ]
    for row in blockers:
        table.append(f"| {row['blocker']} | {row['status_after_d216']} | {row['next_source_backed_node']} |")

    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D216 Phase Result: Committee Submission Six-Blocker Closure Push",
                "",
                f"Verdict: `{result['verdict']}`",
                "",
                result["interpretation"],
                "",
                "Six-blocker status:",
                "",
                *table,
                "",
                "Nonclaims: no final BGS truth, no committee-ready publication-grade replication report, no posterior convergence claim, no exact structural counterfactual claim, no paper-error claim, and no source YAML/data/model edits.",
                "",
                f"Blocker matrix: `{rel(BLOCKER_TSV)}`.",
                f"Runtime rerun status: `{rel(RUNTIME_TSV)}`.",
                f"Report text checks: `{rel(TEXT_CHECK_TSV)}`.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D216 Gap Ledger Update",
                "",
                "Committee-submission status: not ready unless all rows below pass.",
                "",
                *table,
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior PI Readout D216",
                "",
                result["interpretation"],
                "",
                "The most important remaining fact is that the current limited B16 bridge is not the selected final BGS candidate. The independent synthetic/known-truth blocker has been added as a hard committee blocker and remains narrowed, not closed.",
                "",
                f"Open or partial rows: {len(open_rows)}/6.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "\n".join(
            [
                "# D216 Node 001: Six-Blocker Committee Push",
                "",
                f"Verdict: `{result['verdict']}`.",
                "",
                "Hypothesis: the latest clean Dynare and final-surface evidence might be enough to move the committee report to final submission.",
                "",
                "Result: rejected. The evidence supports a stronger limited-B16 bridge report, but not final committee submission.",
                "",
            ]
        ),
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in (RUN, LOGS, NODE_DIR):
        path.mkdir(parents=True, exist_ok=True)

    result: dict[str, Any] = {
        "phase": "D216",
        "objective": "committee-submission six-blocker closure push",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "plan": rel(PLAN),
        "nonclaims": [
            "no_final_bgs_truth_unless_six_gates_pass",
            "no_paper_error_claim",
            "no_unbounded_posterior_mcmc",
            "no_source_yaml_data_model_edits",
        ],
    }

    missing = [rel(path) for path in [PLAN, D139A_SCRIPT, D199_SCRIPT, D213_SCRIPT, D202_MATRIX, D214_MATRIX, D215_MATRIX, REPORT_TEX] if not path.exists()]
    if not BGS_PY38.exists():
        missing.append(str(BGS_PY38))
    runtime_rows: list[dict[str, Any]] = []
    if missing:
        result.update({
            "verdict": "D216_BLOCKED_MISSING_REQUIRED_INPUTS",
            "missing_inputs": missing,
            "interpretation": "D216 could not start because required evidence or report inputs are missing.",
            "elapsed_seconds": round(time.time() - started, 3),
        })
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        write_records(result, [])
        return 1

    runtime_rows.append(run_logged("d139a_same_surface_rerun", [sys.executable, str(D139A_SCRIPT)], ROOT, 900))
    runtime_rows.append(run_logged("d213_clean_selected_point_rerun", [sys.executable, str(D213_SCRIPT)], ROOT, 2400))
    runtime_rows.append(run_logged("d199_independent_quantity_rerun_draw4", [str(BGS_PY38), str(D199_SCRIPT), "--draws", "4"], ROOT, 1800))

    d139a = summarize_d139a()
    d199 = summarize_d199()
    d213 = summarize_d213()
    d215 = summarize_d215()
    blockers = blocker_rows(d139a, d199, d213, d215)
    text_rows = text_checks()

    open_or_partial = [row for row in blockers if row["status_after_d216"] != "pass"]
    all_gates_pass = not open_or_partial
    result.update({
        "verdict": "D216_COMMITTEE_SUBMISSION_BLOCKED_WITH_EXACT_SIX_BLOCKER_LEDGER"
        if not all_gates_pass else "D216_COMMITTEE_SUBMISSION_GATE_PASS",
        "committee_submission_ready": all_gates_pass,
        "open_or_partial_blockers": len(open_or_partial),
        "d139a_summary": d139a,
        "d199_summary": d199,
        "d213_summary": d213,
        "d215_summary": d215,
        "runtime_status_counts": {
            "returncode_0": sum(1 for row in runtime_rows if row["status"] == "returncode_0"),
            "nonzero_returncode": sum(1 for row in runtime_rows if row["status"] == "nonzero_returncode"),
            "timeout": sum(1 for row in runtime_rows if row["status"] == "timeout"),
        },
        "report_text_checks_pass": all(row["status"] == "pass" for row in text_rows),
        "interpretation": (
            "D216 reran the bounded executable evidence and reclassified the six committee blockers. "
            "The limited-B16 bridge evidence is stronger and reproducible in the tested lanes, but the "
            "committee submission gate remains blocked: no current surface is selected as the final BGS "
            "candidate, posterior/equivalent validation is absent, OBC/effect-size validation remains "
            "approximation-boundary limited, the end-to-end regeneration chain is only partial, and the "
            "independent synthetic/known-truth blocker is narrowed rather than closed."
        ),
        "elapsed_seconds": round(time.time() - started, 3),
    })

    write_tsv(
        RUNTIME_TSV,
        runtime_rows,
        ["check", "command", "cwd", "returncode", "seconds", "status", "stdout_log", "stderr_log", "interpretation"],
    )
    write_tsv(
        BLOCKER_TSV,
        blockers,
        ["blocker", "status_after_d216", "direct_evidence", "why_not_closed", "next_source_backed_node"],
    )
    write_tsv(
        TEXT_CHECK_TSV,
        text_rows,
        ["check", "pattern", "should_exist", "found", "status"],
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    write_records(result, blockers)
    return 0 if all_gates_pass else 2


if __name__ == "__main__":
    raise SystemExit(main())
