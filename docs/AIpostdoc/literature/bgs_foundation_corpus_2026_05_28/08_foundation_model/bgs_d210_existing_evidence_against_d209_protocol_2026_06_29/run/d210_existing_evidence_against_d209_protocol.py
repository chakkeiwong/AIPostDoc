#!/usr/bin/env python3
"""D210 classify existing evidence against the D209 protocol."""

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

D198 = BASE / "bgs_d198_scale_consistent_synthetic_truth_repair_2026_06_29"
D207 = BASE / "bgs_d207_accepted_amplitude_synthetic_validation_closure_gate_2026_06_29"
D208 = BASE / "bgs_d208_dynare_teardown_returncode_localizer_2026_06_29"
D209 = BASE / "bgs_d209_accepted_amplitude_known_truth_protocol_2026_06_29"

D198_CLASS = D198 / "run/d198_scale_consistent_classification.tsv"
D198_DYNARE = D198 / "run/d198_dynare_selected_point_replay.tsv"
D207_RESULT = D207 / "run/d207_accepted_amplitude_synthetic_validation_closure_gate_result.json"
D208_RESULT = D208 / "run/d208_dynare_teardown_returncode_localizer_result.json"
D209_RESULT = D209 / "run/d209_accepted_amplitude_known_truth_protocol_result.json"
D209_PROTOCOL = D209 / "accepted_amplitude_known_truth_protocol.md"

RESULT_JSON = RUN / "d210_existing_evidence_against_d209_protocol_result.json"
MATRIX_TSV = RUN / "d210_protocol_row_classification.tsv"
PHASE_RESULT = PKG / "d210_phase_result.md"
GAP_LEDGER = PKG / "d210_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d210.md"
NODE_CARD = PKG / "node_cards/d210_node_001_existing_evidence_protocol_gate.md"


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


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def add_row(rows: list[dict[str, Any]], row_id: str, protocol_row: str, status: str, evidence: str, next_needed: str, nonclaim: str) -> None:
    rows.append(
        {
            "row_id": row_id,
            "protocol_row": protocol_row,
            "status": status,
            "evidence": evidence,
            "next_needed": next_needed,
            "nonclaim": nonclaim,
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
        "| protocol row | status | evidence | next needed |",
        "| --- | --- | --- | --- |",
    ]
    for row in rows:
        row_lines.append(f"| {row['protocol_row']} | {row['status']} | {row['evidence']} | {row['next_needed']} |")
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D210 Phase Result: Existing Evidence Against D209 Protocol",
                "",
                f"Verdict: `{result['verdict']}`",
                "",
                result["interpretation"],
                "",
                "Protocol-row classification:",
                "",
                *row_lines,
                "",
                "Nonclaims: no posterior validity, no final BGS truth, no committee readiness, no publication-grade synthetic recovery.",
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
                "# D210 Gap Ledger Update",
                "",
                f"Decision: `{result['decision']}`.",
                "",
                "Existing evidence passes a deterministic limited-B16 accepted-amplitude",
                "preflight under the D209 rulebook, but it does not close committee",
                "validation.",
                "",
                "Remaining blockers:",
                "",
                "- final candidate surface selection/certification;",
                "- clean Dynare automation or documented runtime-limitation certificate;",
                "- posterior or accepted-equivalent validation execution;",
                "- committee-ready final report synthesis after those gates.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior PI Readout D210",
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
                "# D210 Node 001: Existing Evidence Against D209 Protocol",
                "",
                "Hypothesis: existing D198/D208 evidence is enough for a deterministic",
                "accepted-amplitude limited-B16 preflight under D209.",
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
        "phase": "D210",
        "objective": "existing evidence against D209 protocol",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_posterior_mcmc_validity",
            "no_final_bgs_truth",
            "no_committee_submission_readiness",
            "no_publication_grade_synthetic_recovery",
            "no_full_amplitude_b16_dgp_certification",
        ],
    }
    required = [D198_CLASS, D198_DYNARE, D207_RESULT, D208_RESULT, D209_RESULT, D209_PROTOCOL]
    missing = [rel(path) for path in required if not path.exists()]
    rows: list[dict[str, Any]] = []
    if missing:
        result.update(
            {
                "verdict": "D210_BLOCKED_MISSING_INPUTS",
                "decision": "missing_protocol_evidence",
                "missing_inputs": missing,
                "interpretation": "D210 cannot classify existing evidence because required D198/D207/D208/D209 artifacts are missing.",
                "elapsed_seconds": time.time() - started,
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        write_markdown(result, rows)
        return 1

    classification = read_tsv(D198_CLASS)
    dynare = read_tsv(D198_DYNARE)
    d207 = load_json(D207_RESULT)
    d208 = load_json(D208_RESULT)
    d209 = load_json(D209_RESULT)

    scale_truth_gains = [float(row["scale_truth_minus_full_truth_lprob_per_obs"]) for row in classification]
    d196_beats = [row for row in classification if row["d196_local_beats_scale_truth"] == "True"]
    d197_beats = [row for row in classification if row["d197_endpoint_beats_scale_truth"] == "True"]
    worst_residual = max(abs(float(row["abs_likelihood_residual"])) for row in dynare)
    dynare_rows = len(dynare)
    dirty_teardown = d208.get("clean_exit_variant_count", 0) == 0
    deterministic_preflight_pass = (
        len(scale_truth_gains) == 3
        and min(scale_truth_gains) > 0
        and not d196_beats
        and not d197_beats
        and worst_residual <= 1e-3
    )

    add_row(rows, "D210-R01", "candidate scope", "PARTIAL", "D207/D209 state current executable surface is limited B16.", "select/certify final BGS candidate before final validation", "limited-B16 preflight is not final-BGS validation")
    add_row(rows, "D210-R02", "accepted amplitude and truth semantics", "PASS", f"scale 0.15 accepted; min scale-truth gain per obs={min(scale_truth_gains):.12g}", "none for limited-B16 accepted-amplitude preflight", "not full-amplitude validation")
    add_row(rows, "D210-R03", "deterministic recovery preflight", "PASS" if deterministic_preflight_pass else "FAIL", f"D196 beats={len(d196_beats)}; D197 beats={len(d197_beats)} across {len(classification)} samples", "if fail, run new local/profile comparison under D209; if pass, proceed to posterior/equivalent plan", "deterministic preflight is not posterior validation")
    add_row(rows, "D210-R04", "pydsge-Dynare selected likelihood parity", "PASS" if worst_residual <= 1e-3 else "FAIL", f"{dynare_rows} selected replays; worst residual={worst_residual:.12g}", "repair likelihood object mismatch if residual exceeds tolerance", "selected-point parity is not independent pipeline closure")
    add_row(rows, "D210-R05", "Dynare automation cleanliness", "PARTIAL" if dirty_teardown else "PASS", "D208 found objective extractable but dirty teardown unrepaired.", "clean-exit repair or documented runtime-limitation certificate", "dirty teardown cannot be treated as clean automation")
    add_row(rows, "D210-R06", "posterior or accepted-equivalent validation", "FAIL", "No posterior/equivalent validation has been run under D209.", "create and execute separate bounded runtime validation plan or infeasibility certificate", "synthetic committee blocker remains open")

    verdict = (
        "D210_EXISTING_EVIDENCE_PASSES_DETERMINISTIC_LIMITED_B16_PREFLIGHT_BUT_VALIDATION_OPEN"
        if deterministic_preflight_pass and worst_residual <= 1e-3
        else "D210_EXISTING_EVIDENCE_FAILS_D209_DETERMINISTIC_PREFLIGHT"
    )
    decision = (
        "deterministic_limited_b16_preflight_passed_existing_evidence_posterior_validation_open"
        if verdict.startswith("D210_EXISTING_EVIDENCE_PASSES")
        else "new_d209_deterministic_runtime_needed"
    )
    interpretation = (
        "D210 shows that existing corrected D198 evidence passes the D209 deterministic "
        "limited-B16 accepted-amplitude preflight: the scale-consistent truth dominates "
        "the declared D196/D197 comparison points on all three samples, and pydsge-Dynare "
        "selected likelihood residuals are below the 1e-3 tolerance. This is useful but "
        "narrow. It is not posterior validation, not final-BGS validation, and not clean "
        "independent automation because D208's Dynare teardown issue remains."
        if verdict.startswith("D210_EXISTING_EVIDENCE_PASSES")
        else "D210 finds that existing D198/D208 evidence does not satisfy the D209 deterministic preflight."
    )
    result.update(
        {
            "verdict": verdict,
            "decision": decision,
            "deterministic_preflight_pass": deterministic_preflight_pass,
            "scale_truth_min_gain_per_obs": min(scale_truth_gains),
            "scale_truth_mean_gain_per_obs": sum(scale_truth_gains) / len(scale_truth_gains),
            "d196_local_beats_scale_truth_count": len(d196_beats),
            "d197_endpoint_beats_scale_truth_count": len(d197_beats),
            "dynare_selected_replay_rows": dynare_rows,
            "worst_abs_likelihood_residual": worst_residual,
            "dynare_dirty_teardown_unrepaired": dirty_teardown,
            "d207_closed": d207.get("closed"),
            "d209_complete_for_preflight": d209.get("complete_for_preflight"),
            "status_counts": status_counts(rows),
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
    write_tsv(MATRIX_TSV, rows, ["row_id", "protocol_row", "status", "evidence", "next_needed", "nonclaim"])
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    write_markdown(result, rows)
    return 0 if verdict.startswith("D210_EXISTING_EVIDENCE_PASSES") else 2


if __name__ == "__main__":
    raise SystemExit(main())
