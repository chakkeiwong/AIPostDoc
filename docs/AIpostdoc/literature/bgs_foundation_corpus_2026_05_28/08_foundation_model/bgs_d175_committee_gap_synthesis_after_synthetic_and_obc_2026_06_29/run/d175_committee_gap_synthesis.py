#!/usr/bin/env python3
"""D175 committee gap synthesis after D171-D174."""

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
BASE = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
    / "08_foundation_model"
)
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"

D170 = BASE / "bgs_d170_committee_submission_blocker_closure_2026_06_29/run/d170_synthetic_known_truth_preflight_result.json"
D172 = BASE / "bgs_d172_synthetic_fixed_measurement_covariance_parity_2026_06_29/run/d172_synthetic_fixed_measurement_covariance_parity_result.json"
D173 = BASE / "bgs_d173_nonzero_shock_synthetic_validation_ladder_2026_06_29/run/d173_nonzero_shock_synthetic_validation_ladder_result.json"
D174 = BASE / "bgs_d174_full_path_obc_exactness_ledger_2026_06_29/run/d174_full_path_obc_exactness_ledger_result.json"
D168_PDF = ROOT / "docs/AIpostdoc/thesis_snapshots/bgs_d168_human_monograph_after_q_vector_timing_audit_2026_06_29/bgs_human_derivation_monograph_d168.pdf"

RESULT_JSON = RUN / "d175_committee_gap_synthesis_result.json"
BLOCKER_TSV = RUN / "d175_six_blocker_status.tsv"
NEXT_TSV = RUN / "d175_next_major_goal_recommendation.tsv"
PHASE_RESULT = PKG / "d175_phase_result.md"
READOUT = PKG / "senior_pi_readout_d175.md"
GAP_LEDGER = PKG / "d175_gap_ledger_update.md"


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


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


def write_text(result: dict[str, Any], rows: list[dict[str, Any]], next_rows: list[dict[str, Any]]) -> None:
    PHASE_RESULT.write_text(
        "# D175 Committee Gap Synthesis After Synthetic And OBC\n\n"
        f"Date: 2026-06-29\n\n"
        f"Verdict: `{result['verdict']}`\n\n"
        "D171-D173 materially narrow the independent synthetic-data blocker: pydsge and Dynare now agree on zero-shock and nonzero-shock synthetic likelihoods under the fixed measurement-covariance contract. Publication-grade synthetic recovery/posterior validation remains open.\n\n"
        "D174 converts the full-path OBC lane into an honest approximation/nonvalidation boundary: official-mask flag events have zero exact candidates, so official effect-size validation is blocked unless a separate exact comparator is built.\n\n"
        f"Six-blocker table: `{rel(BLOCKER_TSV)}`\n\n"
        f"Next recommendation: `{next_rows[0]['recommended_goal']}`.\n",
        encoding="utf-8",
    )
    READOUT.write_text(
        "# Senior PI Readout D175\n\n"
        "Current committee submission state: not ready.\n\n"
        "Main progress: synthetic pydsge-Dynare parity is now strong; OBC exact effect-size validation is honestly blocked and must be presented as a boundary or reopened via a separate exact comparator build.\n\n"
        f"Next major goal: {next_rows[0]['recommended_goal']}.\n\n"
        f"Reason: {next_rows[0]['reason']}.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D175 Gap Ledger Update\n\n"
        "Remaining committee blockers are listed in `run/d175_six_blocker_status.tsv`. The current D168 PDF is not committee-ready because it does not yet integrate D171-D174 results into the human report and several gates remain open.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D175",
        "objective": "committee gap synthesis after synthetic and OBC exactness work",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_committee_submission_readiness",
            "no_final_bgs_truth",
            "no_official_effect_size_validation",
            "no_paper_error_accusation",
        ],
    }
    try:
        missing = [path for path in [D170, D172, D173, D174] if not path.exists()]
        if missing:
            result["verdict"] = "D175_BLOCKED_MISSING_REQUIRED_RESULT_JSON"
            result["missing"] = [rel(path) for path in missing]
            return 1
        d170 = load_json(D170)
        d172 = load_json(D172)
        d173 = load_json(D173)
        d174 = load_json(D174)
        rows = [
            {
                "blocker": "full-path exact OBC comparator",
                "status": "blocked_with_committee_boundary",
                "strongest_evidence": f"D174: {d174['d157_official_zero_exact_candidate_sum']}/{d174['d157_official_flag_events_sum']} official-mask flag events have zero exact candidates",
                "remaining_gap": "No exact official-mask OBC comparator; choose approximation boundary or separate exact comparator build.",
                "next_action": "Integrate boundary into human report unless PI chooses exact-comparator build.",
            },
            {
                "blocker": "official effect-size validation",
                "status": "blocked_downstream_of_obc_exactness",
                "strongest_evidence": "D174 official_effect_size_gate=BLOCKED",
                "remaining_gap": "Cannot validate QE/CBL headline effects as structural exact-OBC effects.",
                "next_action": "No effect-size validation claim; report nonvalidation boundary.",
            },
            {
                "blocker": "final candidate model decision",
                "status": "open",
                "strongest_evidence": "Restricted B16 remains leading current candidate; D172/D173 strengthen implementation consistency.",
                "remaining_gap": "Need explicit restricted-vs-active-liquidity/full-surface decision in report.",
                "next_action": "Write final candidate decision chapter/table after posterior/regeneration status is settled.",
            },
            {
                "blocker": "publication-grade posterior evidence",
                "status": "open",
                "strongest_evidence": "D143/D136 diagnostic chain evidence remains useful but not publication-grade.",
                "remaining_gap": "Need publication-grade posterior/economic-moment or an honest under-budgeted nonclaim.",
                "next_action": "Design/run bounded publication-grade posterior readiness ladder, or state blocker.",
            },
            {
                "blocker": "independent regeneration pipeline",
                "status": "blocked",
                "strongest_evidence": "D144-D152 extraction/simulation lane remains unresolved.",
                "remaining_gap": "Fresh end-to-end model/data/posterior/shock/mask-to-counterfactual pipeline is not available.",
                "next_action": "Resume finite-location/source-domain repair from D144-D152 if committee requires regeneration.",
            },
            {
                "blocker": "independent synthetic-data or known-truth validation",
                "status": "narrowed_but_publication_grade_recovery_open",
                "strongest_evidence": f"D172 zero-shock fixed-R residual={d172['fixed_R_abs_likelihood_residual']}; D173 worst nonzero residual={d173['worst_abs_likelihood_residual']}",
                "remaining_gap": "Synthetic likelihood parity passes; publication-grade recovery/posterior validation remains open.",
                "next_action": "Design recovery/posterior ladder with fixed-R contract if this blocker must be fully closed.",
            },
        ]
        write_tsv(BLOCKER_TSV, rows, ["blocker", "status", "strongest_evidence", "remaining_gap", "next_action"])
        next_rows = [
            {
                "recommended_goal": "D176 committee-report integration of D171-D175 plus explicit blocked-gate chapters",
                "reason": "OBC official effect-size validation is now blocked by exact evidence; synthetic parity is narrowed; the human report must be updated before more committee-readiness claims. If the committee demands more code, the next code lane should be publication-grade posterior/synthetic recovery, not OBC effect-size validation.",
                "not_recommended_now": "official effect-size validation, because D174 blocks it; broad governance artifacts; committee PDF claiming readiness.",
                "allowed_followup_code_goal": "D177 publication-grade synthetic recovery/posterior readiness ladder under fixed-R contract.",
            }
        ]
        write_tsv(NEXT_TSV, next_rows, ["recommended_goal", "reason", "not_recommended_now", "allowed_followup_code_goal"])
        result.update(
            {
                "verdict": "D175_COMMITTEE_GAP_SYNTHESIS_READY_FOR_NEXT_MAJOR_EXECUTION",
                "current_human_pdf": rel(D168_PDF),
                "committee_ready": False,
                "blocker_table": rel(BLOCKER_TSV),
                "next_recommendation": rel(NEXT_TSV),
                "recommended_goal": next_rows[0]["recommended_goal"],
                "remaining_open_or_blocked_count": sum(1 for row in rows if row["status"] != "closed"),
                "artifacts": {
                    "phase_result": rel(PHASE_RESULT),
                    "senior_pi_readout": rel(READOUT),
                    "gap_ledger": rel(GAP_LEDGER),
                },
            }
        )
        write_text(result, rows, next_rows)
        return 0
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D175_BLOCKED_WITH_EXCEPTION"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    raise SystemExit(main())
