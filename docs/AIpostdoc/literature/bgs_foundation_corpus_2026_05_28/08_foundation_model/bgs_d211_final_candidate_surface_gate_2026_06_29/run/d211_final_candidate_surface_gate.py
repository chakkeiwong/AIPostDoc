#!/usr/bin/env python3
"""D211 final candidate surface promotion gate."""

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
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"

D202 = BASE / "bgs_d202_committee_obc_approximation_boundary_decision_2026_06_29"
D204 = BASE / "bgs_d204_committee_code_surface_and_artifact_map_2026_06_29"
D207 = BASE / "bgs_d207_accepted_amplitude_synthetic_validation_closure_gate_2026_06_29"
D208 = BASE / "bgs_d208_dynare_teardown_returncode_localizer_2026_06_29"
D210 = BASE / "bgs_d210_existing_evidence_against_d209_protocol_2026_06_29"

D202_RESULT = D202 / "run/d202_committee_obc_approximation_boundary_decision_result.json"
D204_MEMO = D204 / "committee_code_surface_and_artifact_map.md"
D204_RESULT = D204 / "run/d204_committee_code_surface_and_artifact_map_result.json"
D207_RESULT = D207 / "run/d207_accepted_amplitude_synthetic_validation_closure_gate_result.json"
D208_RESULT = D208 / "run/d208_dynare_teardown_returncode_localizer_result.json"
D210_RESULT = D210 / "run/d210_existing_evidence_against_d209_protocol_result.json"

RESULT_JSON = RUN / "d211_final_candidate_surface_gate_result.json"
MATRIX_TSV = RUN / "d211_final_candidate_promotion_matrix.tsv"
PHASE_RESULT = PKG / "d211_phase_result.md"
GAP_LEDGER = PKG / "d211_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d211.md"
NODE_CARD = PKG / "node_cards/d211_node_001_final_candidate_surface_gate.md"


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
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    return proc.stdout.strip() or "UNKNOWN"


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def add_row(rows: list[dict[str, Any]], blocker: str, status: str, evidence: str, promotion_effect: str, next_needed: str) -> None:
    rows.append(
        {
            "blocker": blocker,
            "status": status,
            "evidence": evidence,
            "promotion_effect": promotion_effect,
            "next_needed": next_needed,
        }
    )


def status_counts(rows: list[dict[str, Any]]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for row in rows:
        counts[row["status"]] = counts.get(row["status"], 0) + 1
    return counts


def write_markdown(result: dict[str, Any], rows: list[dict[str, Any]]) -> None:
    NODE_CARD.parent.mkdir(parents=True, exist_ok=True)
    row_lines = [
        "| blocker | status | evidence | next needed |",
        "| --- | --- | --- | --- |",
    ]
    for row in rows:
        row_lines.append(f"| {row['blocker']} | {row['status']} | {row['evidence']} | {row['next_needed']} |")
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D211 Phase Result: Final Candidate Surface Gate",
                "",
                f"Verdict: `{result['verdict']}`",
                "",
                result["interpretation"],
                "",
                "Promotion matrix:",
                "",
                *row_lines,
                "",
                "Nonclaims: no final BGS truth, no posterior validity, no committee readiness, no paper-error claim.",
                "",
                f"Matrix: `{rel(MATRIX_TSV)}`.",
                f"Result JSON: `{rel(RESULT_JSON)}`.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D211 Gap Ledger Update",
                "",
                f"Decision: `{result['decision']}`.",
                "",
                "The current limited B16 bridge is not promotable to selected final BGS",
                "candidate for committee submission. It remains the current best executable",
                "bridge and a useful target for bounded validation work.",
                "",
                "Next evidence needed:",
                "",
                "- decide whether committee path is limited-B16 bridge report or full final-BGS candidate;",
                "- if final-BGS candidate, close posterior, OBC/effect-size, synthetic, and pipeline gates;",
                "- if limited-B16 bridge report, make the nonclaim explicit and avoid final-model language.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior PI Readout D211",
                "",
                result["interpretation"],
                "",
            ]
        ),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "\n".join(
            [
                "# D211 Node 001: Final Candidate Surface Gate",
                "",
                "Hypothesis: the current limited B16 bridge can be promoted to final BGS candidate.",
                "",
                f"Verdict: `{result['verdict']}`.",
                "",
                f"Evidence: `{rel(RESULT_JSON)}` and `{rel(MATRIX_TSV)}`.",
                "",
            ]
        ),
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D211",
        "objective": "final candidate surface promotion gate",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_final_bgs_truth",
            "no_posterior_mcmc_validity",
            "no_committee_submission_readiness",
            "no_paper_error_claim",
        ],
    }
    required = [D202_RESULT, D204_MEMO, D204_RESULT, D207_RESULT, D208_RESULT, D210_RESULT]
    missing = [rel(path) for path in required if not path.exists()]
    rows: list[dict[str, Any]] = []
    if missing:
        result.update(
            {
                "verdict": "D211_BLOCKED_MISSING_GATE_INPUTS",
                "decision": "missing_gate_inputs",
                "missing_inputs": missing,
                "interpretation": "D211 cannot run because required committee-gate artifacts are missing.",
                "elapsed_seconds": time.time() - started,
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        write_markdown(result, rows)
        return 1

    d202 = load_json(D202_RESULT)
    d204 = load_json(D204_RESULT)
    d207 = load_json(D207_RESULT)
    d208 = load_json(D208_RESULT)
    d210 = load_json(D210_RESULT)
    memo = D204_MEMO.read_text(encoding="utf-8", errors="replace")

    current_memo_nonfinal = "not the final BGS model" in memo
    add_row(
        rows,
        "final candidate model/code surface",
        "FAIL" if current_memo_nonfinal else "PASS",
        "D204 says limited B16 surface is real but not final BGS model.",
        "vetoes final-candidate promotion",
        "select/certify final candidate or relabel output as limited-B16 bridge report",
    )
    add_row(
        rows,
        "posterior evidence",
        "FAIL",
        "D204/D134/D135 record no posterior convergence or posterior economic interpretation.",
        "vetoes publication-grade final model",
        "run accepted posterior/equivalent validation or state infeasibility",
    )
    add_row(
        rows,
        "OBC comparator/effect-size structural validation",
        "FAIL",
        f"D202 decision={d202.get('committee_decision', 'unknown')}; exact structural validation remains approximation-only/open.",
        "vetoes final counterfactual/effect-size claim",
        "close exact OBC comparator or accepted approximation standard",
    )
    add_row(
        rows,
        "independent synthetic validation",
        "FAIL",
        f"D207 closed={d207.get('closed')}; D210 deterministic_preflight_pass={d210.get('deterministic_preflight_pass')}, posterior validation still open.",
        "supports limited bridge preflight only",
        "execute posterior/accepted-equivalent validation on selected candidate",
    )
    add_row(
        rows,
        "independent pipeline automation",
        "PARTIAL",
        f"D208 decision={d208.get('decision')}; selected objective extractable but dirty teardown persists.",
        "prevents clean automation claim",
        "clean-exit repair or documented runtime-limitation certificate",
    )
    add_row(
        rows,
        "current best limited bridge",
        "PASS",
        f"D204 code map exists; D210 deterministic limited-B16 preflight passes; D204 committee decision={d204.get('committee_decision', 'unknown')}.",
        "supports limited bridge report, not final BGS promotion",
        "keep nonclaims explicit",
    )

    promotable = all(row["status"] == "PASS" for row in rows if row["blocker"] != "current best limited bridge")
    verdict = (
        "D211_CURRENT_SURFACE_PROMOTABLE_TO_FINAL_CANDIDATE"
        if promotable
        else "D211_CURRENT_SURFACE_NOT_PROMOTABLE_LIMITED_B16_BRIDGE_ONLY"
    )
    decision = "promote_current_surface_to_final_candidate" if promotable else "retain_limited_b16_bridge_do_not_promote"
    interpretation = (
        "D211 rejects promotion of the current limited B16 bridge to selected final BGS "
        "candidate. The current surface is real and useful: D204 maps code artifacts and "
        "D210 passes a deterministic accepted-amplitude limited-B16 preflight. But final "
        "candidate promotion is vetoed by the nonfinal code-surface label, absent posterior "
        "validation, open OBC/effect-size structural validation, open synthetic posterior/"
        "equivalent validation, and dirty Dynare automation. The right next work is either "
        "a limited-B16 bridge report with explicit nonclaims or targeted closure of those "
        "remaining gates."
        if not promotable
        else "D211 finds the current surface promotable to final candidate."
    )
    result.update(
        {
            "verdict": verdict,
            "decision": decision,
            "promotable": promotable,
            "status_counts": status_counts(rows),
            "d204_committee_decision": d204.get("committee_decision"),
            "d207_closed": d207.get("closed"),
            "d208_decision": d208.get("decision"),
            "d210_deterministic_preflight_pass": d210.get("deterministic_preflight_pass"),
            "interpretation": interpretation,
            "artifacts": {
                "matrix": rel(MATRIX_TSV),
                "phase_result": rel(PHASE_RESULT),
                "gap_ledger": rel(GAP_LEDGER),
                "senior_readout": rel(SENIOR_READOUT),
            },
            "elapsed_seconds": time.time() - started,
        }
    )
    write_tsv(MATRIX_TSV, rows, ["blocker", "status", "evidence", "promotion_effect", "next_needed"])
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    write_markdown(result, rows)
    return 0 if promotable else 2


if __name__ == "__main__":
    raise SystemExit(main())
