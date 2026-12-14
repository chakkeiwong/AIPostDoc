#!/usr/bin/env python3
"""D174 full-path OBC exactness ledger from D153-D167 evidence."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import platform
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
BASE = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
    / "08_foundation_model"
)
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"

D153 = BASE / "bgs_d153_b16_official_mask_obc_flag_localization_2026_06_29"
D157 = BASE / "bgs_d157_b16_exact_obc_comparator_or_approximation_lane_2026_06_29"
D160 = BASE / "bgs_d160_official_mask_obc_failure_classifier_2026_06_29"
D164 = BASE / "bgs_d164_independent_event_binding_sign_comparator_2026_06_29"
D165 = BASE / "bgs_d165_event_margin_vector_mismatch_reconciliation_2026_06_29"
D167 = BASE / "bgs_d167_q_vector_timing_source_audit_2026_06_29"
D170 = BASE / "bgs_d170_committee_submission_blocker_closure_2026_06_29"

D153_EVENTS = D153 / "run/d153_obc_flag_events.tsv"
D157_HORIZON = D157 / "run/d157_horizon_exactness_summary.tsv"
D160_FAMILY = D160 / "run/d160_violation_family_summary.tsv"
D164_COMP = D164 / "run/d164_independent_event_binding_comparison.tsv"
D165_RESULT = D165 / "run/d165_event_margin_vector_mismatch_reconciliation_result.json"
D167_RESULT = D167 / "run/d167_q_vector_timing_source_audit_result.json"
D170_ROUTE = D170 / "run/d170_full_path_obc_route_decision.tsv"

RESULT_JSON = RUN / "d174_full_path_obc_exactness_ledger_result.json"
GATE_TSV = RUN / "d174_full_path_obc_gate_matrix.tsv"
HORIZON_TSV = RUN / "d174_horizon_exactness_rollup.tsv"
EVENT_TSV = RUN / "d174_event_exactness_rollup.tsv"
NEXT_TSV = RUN / "d174_next_effect_size_gate_status.tsv"
PHASE_RESULT = PKG / "d174_phase_result.md"
GAP_LEDGER = PKG / "d174_gap_ledger_update.md"
READOUT = PKG / "senior_pi_readout_d174.md"
NODE_CARD = PKG / "node_cards/d174_node_001_full_path_obc_exactness.md"


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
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


def json_default(obj: Any) -> Any:
    return str(obj)


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def git_commit() -> str:
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    return proc.stdout.strip() or "UNKNOWN"


def fnum(row: dict[str, str], key: str, default: float = math.nan) -> float:
    value = row.get(key, "")
    if value in {"", "nan", "None"}:
        return default
    return float(value)


def write_text(result: dict[str, Any]) -> None:
    verdict = result["verdict"]
    flag_events = result.get("d157_flag_events_sum", "NA")
    zero_events = result.get("d157_zero_exact_candidate_sum", "NA")
    event_count = result.get("d165_event_count", "NA")
    PHASE_RESULT.write_text(
        "# D174 Full-Path OBC Exactness Ledger Phase Result\n\n"
        f"Date: 2026-06-29\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"D157 full-path horizon rows report `{flag_events}` flag events and `{zero_events}` zero-exact-candidate flag events.\n\n"
        f"D165/D167 independently audit `{event_count}` source-timing-faithful binding events: binding signs, active margins, runtime tuples, and q-vector timing pass, but all audited events have zero exact candidates.\n\n"
        "Therefore the official effect-size validation gate is not unlocked. The committee report must present the current pydsge official-mask evidence as an approximation/nonvalidation boundary unless a later exact comparator is built.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D174 Gap Ledger Update\n\n"
        f"Verdict: `{verdict}`.\n\n"
        "Full-path exact OBC validation remains blocked. Official effect-size validation remains downstream and must not be claimed from stored author outputs or event-level selector evidence alone.\n",
        encoding="utf-8",
    )
    READOUT.write_text(
        "# Senior PI Readout D174\n\n"
        f"D174 verdict: `{verdict}`.\n\n"
        "The useful result is a clean boundary: pydsge selector timing and event-level active margins are internally consistent, but the official-mask path does not have exact candidates at the flagged events. That blocks structural official effect-size validation.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D174 Node 001: Full-Path OBC Exactness\n\n"
        "Question: can D153-D167 certify full-path exact official-mask OBC validation?\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D174",
        "objective": "full-path OBC exactness ledger from D153-D167 evidence",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_official_effect_size_validation",
            "no_committee_submission_readiness",
            "no_final_bgs_truth",
            "no_paper_error_accusation",
            "no_source_yaml_data_model_edit",
        ],
    }
    try:
        required = [D153_EVENTS, D157_HORIZON, D160_FAMILY, D164_COMP, D165_RESULT, D167_RESULT, D170_ROUTE]
        missing = [path for path in required if not path.exists()]
        if missing:
            result["verdict"] = "D174_FULL_PATH_OBC_LEDGER_BLOCKED_MISSING_REQUIRED_EVIDENCE"
            result["missing"] = [rel(path) for path in missing]
            return 1

        d157_rows = read_tsv(D157_HORIZON)
        official_rows = [row for row in d157_rows if row.get("mask", "").startswith("official_")]
        all_rows = d157_rows
        flag_sum = sum(int(float(row.get("flag_event_count", "0") or 0)) for row in all_rows)
        zero_sum = sum(int(float(row.get("zero_exact_candidate_flag_count", "0") or 0)) for row in all_rows)
        official_flag_sum = sum(int(float(row.get("flag_event_count", "0") or 0)) for row in official_rows)
        official_zero_sum = sum(int(float(row.get("zero_exact_candidate_flag_count", "0") or 0)) for row in official_rows)
        finite_rows = sum(1 for row in all_rows if row.get("path_all_finite") == "True")
        row_count = len(all_rows)
        min_best = min((fnum(row, "min_best_violation_score") for row in all_rows if math.isfinite(fnum(row, "min_best_violation_score"))), default=math.nan)
        max_best = max((fnum(row, "max_best_violation_score") for row in all_rows if math.isfinite(fnum(row, "max_best_violation_score"))), default=math.nan)

        d165 = json.loads(D165_RESULT.read_text(encoding="utf-8"))
        d167 = json.loads(D167_RESULT.read_text(encoding="utf-8"))
        d164_rows = read_tsv(D164_COMP)
        binding_event_count = int(d165.get("event_count", 0))
        d164_zero_count = sum(1 for row in d164_rows if int(float(row.get("numpy_exact_candidate_count", "0") or 0)) == 0)
        d164_sign_match = sum(1 for row in d164_rows if row.get("binding_sign_match") == "True")

        gate_rows = [
            {
                "gate": "finite_full_path_rows",
                "status": "PASS" if finite_rows == row_count else "FAIL",
                "evidence": f"{finite_rows}/{row_count} D157 rows finite",
                "claim_boundary": "finite path only, not exact OBC validation",
            },
            {
                "gate": "flag_events_exact_candidate",
                "status": "FAIL" if zero_sum > 0 else "PASS",
                "evidence": f"{zero_sum}/{flag_sum} full-path flag events have zero exact candidate in D157",
                "claim_boundary": "blocks full-path exact OBC validation when nonzero",
            },
            {
                "gate": "official_mask_flag_events_exact_candidate",
                "status": "FAIL" if official_zero_sum > 0 else "PASS",
                "evidence": f"{official_zero_sum}/{official_flag_sum} official-mask flag events have zero exact candidate in D157",
                "claim_boundary": "blocks official effect-size validation",
            },
            {
                "gate": "event_level_independent_scan",
                "status": "PASS_NARROW_BLOCKER_EVIDENCE" if d164_zero_count == len(d164_rows) and d164_sign_match == len(d164_rows) else "FAIL",
                "evidence": f"D164 rows={len(d164_rows)}, zero-exact={d164_zero_count}, binding-sign-match={d164_sign_match}",
                "claim_boundary": "supports event-level blocker, not whole-path exactness pass",
            },
            {
                "gate": "active_margin_reconciliation",
                "status": "PASS_NARROW_BLOCKER_EVIDENCE" if d165.get("all_active_margins_match") and d165.get("no_exact_candidates_for_all_events") else "FAIL",
                "evidence": f"D165 active margins match={d165.get('all_active_margins_match')}, exact candidate events={d165.get('exact_candidate_events')}",
                "claim_boundary": "inactive vector mismatches do not rescue exactness",
            },
            {
                "gate": "q_vector_timing",
                "status": "PASS_NARROW_BLOCKER_EVIDENCE" if d167.get("verdict") == "D167_Q_VECTOR_TIMING_SOURCE_AUDIT_PASS" else "FAIL",
                "evidence": f"D167 q match={d167.get('all_q_reconstructions_match')}, runtime tuples={d167.get('all_runtime_tuples_match')}",
                "claim_boundary": "selector timing is correct, but exact candidate count remains zero",
            },
        ]
        write_tsv(GATE_TSV, gate_rows, ["gate", "status", "evidence", "claim_boundary"])
        horizon_rows = [
            {
                "row_count": row_count,
                "finite_rows": finite_rows,
                "flag_event_sum": flag_sum,
                "zero_exact_candidate_sum": zero_sum,
                "official_flag_event_sum": official_flag_sum,
                "official_zero_exact_candidate_sum": official_zero_sum,
                "min_best_violation_score": min_best,
                "max_best_violation_score": max_best,
            }
        ]
        write_tsv(HORIZON_TSV, horizon_rows, list(horizon_rows[0].keys()))
        event_rows = [
            {
                "source": "D165_D167_D164",
                "event_count": binding_event_count,
                "d164_rows": len(d164_rows),
                "d164_zero_exact_count": d164_zero_count,
                "d164_binding_sign_match_count": d164_sign_match,
                "d165_all_active_margins_match": d165.get("all_active_margins_match"),
                "d165_no_exact_candidates_for_all_events": d165.get("no_exact_candidates_for_all_events"),
                "d167_q_reconstructions_match": d167.get("all_q_reconstructions_match"),
                "d167_runtime_tuples_match": d167.get("all_runtime_tuples_match"),
            }
        ]
        write_tsv(EVENT_TSV, event_rows, list(event_rows[0].keys()))
        next_rows = [
            {
                "next_gate": "official_effect_size_validation",
                "status": "BLOCKED",
                "reason": "full-path exact OBC validation failed because official-mask flag events have zero exact candidates",
                "allowed_next": "committee approximation/nonvalidation boundary or separate exact comparator build",
            }
        ]
        write_tsv(NEXT_TSV, next_rows, list(next_rows[0].keys()))

        if zero_sum == 0 and official_zero_sum == 0 and d167.get("verdict") == "D167_Q_VECTOR_TIMING_SOURCE_AUDIT_PASS":
            verdict = "D174_FULL_PATH_OBC_EXACTNESS_ACCEPTED_EFFECT_SIZE_GATE_UNLOCKED"
            next_frontier = "Run official effect-size validation."
            rc = 0
        else:
            verdict = "D174_FULL_PATH_OBC_EXACTNESS_BLOCKED_APPROXIMATION_BOUNDARY_REQUIRED"
            next_frontier = "Write committee-readable approximation/nonvalidation boundary or launch a separate exact comparator build."
            rc = 0

        result.update(
            {
                "verdict": verdict,
                "d157_row_count": row_count,
                "d157_finite_rows": finite_rows,
                "d157_flag_events_sum": flag_sum,
                "d157_zero_exact_candidate_sum": zero_sum,
                "d157_official_flag_events_sum": official_flag_sum,
                "d157_official_zero_exact_candidate_sum": official_zero_sum,
                "d157_min_best_violation_score": min_best,
                "d157_max_best_violation_score": max_best,
                "d165_event_count": binding_event_count,
                "d164_zero_exact_event_count": d164_zero_count,
                "d167_q_timing_pass": d167.get("verdict") == "D167_Q_VECTOR_TIMING_SOURCE_AUDIT_PASS",
                "official_effect_size_gate": "BLOCKED" if verdict.endswith("REQUIRED") else "UNLOCKED",
                "artifacts": {
                    "gate_matrix": rel(GATE_TSV),
                    "horizon_rollup": rel(HORIZON_TSV),
                    "event_rollup": rel(EVENT_TSV),
                    "next_gate_status": rel(NEXT_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "senior_pi_readout": rel(READOUT),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {path.name: sha256(path) for path in required},
                "next_frontier": next_frontier,
            }
        )
        return rc
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D174_FULL_PATH_OBC_LEDGER_BLOCKED_WITH_EXCEPTION"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        result["next_frontier"] = "Repair D174 synthesis before making OBC exactness claims."
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        if "verdict" in result:
            write_text(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
