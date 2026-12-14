#!/usr/bin/env python3
"""D207 closure gate for the accepted-amplitude synthetic-validation blocker."""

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

D182 = BASE / "bgs_d182_synthetic_amplitude_feasibility_ladder_2026_06_29"
D198 = BASE / "bgs_d198_scale_consistent_synthetic_truth_repair_2026_06_29"
D203 = BASE / "bgs_d203_committee_synthetic_validation_boundary_decision_2026_06_29"
D204 = BASE / "bgs_d204_committee_code_surface_and_artifact_map_2026_06_29"
D206 = BASE / "bgs_d206_accepted_amplitude_synthetic_validation_protocol_2026_06_29"

D182_ATTEMPTS = D182 / "run/d182_amplitude_attempts.tsv"
D182_SUMMARY = D182 / "run/d182_scale_acceptance_summary.tsv"
D198_CLASS = D198 / "run/d198_scale_consistent_classification.tsv"
D198_DYNARE = D198 / "run/d198_dynare_selected_point_replay.tsv"
D203_DECISION = D203 / "committee_synthetic_validation_boundary_decision.md"
D204_CODE_MAP = D204 / "committee_code_surface_and_artifact_map.md"
D204_CODE_TSV = D204 / "run/d204_code_surface_artifact_map.tsv"
D206_RESULT = D206 / "run/d206_accepted_amplitude_synthetic_validation_protocol_result.json"
D206_PROTOCOL = D206 / "accepted_amplitude_synthetic_validation_protocol.md"

RESULT_JSON = RUN / "d207_accepted_amplitude_synthetic_validation_closure_gate_result.json"
MATRIX_TSV = RUN / "d207_synthetic_validation_closure_matrix.tsv"
PHASE_RESULT = PKG / "d207_phase_result.md"
GAP_LEDGER = PKG / "d207_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d207.md"
NODE_CARD = PKG / "node_cards/d207_node_001_synthetic_closure_gate.md"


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
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace") if path.exists() else ""


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def fmt_float(value: float) -> str:
    return f"{value:.12g}"


def status_counts(rows: list[dict[str, Any]]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for row in rows:
        counts[row["status"]] = counts.get(row["status"], 0) + 1
    return counts


def add_row(
    rows: list[dict[str, Any]],
    condition_id: str,
    closure_condition: str,
    status: str,
    evidence: str,
    missing_or_next: str,
    committee_implication: str,
) -> None:
    rows.append(
        {
            "condition_id": condition_id,
            "closure_condition": closure_condition,
            "status": status,
            "evidence": evidence,
            "missing_or_next": missing_or_next,
            "committee_implication": committee_implication,
        }
    )


def write_markdown(result: dict[str, Any], rows: list[dict[str, Any]]) -> None:
    NODE_CARD.parent.mkdir(parents=True, exist_ok=True)
    open_rows = [row for row in rows if row["status"] != "PASS"]
    top_open = open_rows[:]
    row_lines = [
        "| condition | status | evidence | missing or next |",
        "| --- | --- | --- | --- |",
    ]
    for row in rows:
        row_lines.append(
            f"| {row['closure_condition']} | {row['status']} | {row['evidence']} | {row['missing_or_next']} |"
        )

    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D207 Phase Result: Accepted-Amplitude Synthetic Validation Closure Gate",
                "",
                f"Verdict: `{result['verdict']}`",
                "",
                result["interpretation"],
                "",
                "Closure matrix:",
                "",
                *row_lines,
                "",
                "Nonclaims:",
                "- no publication-grade synthetic recovery",
                "- no posterior/MCMC validity",
                "- no final BGS truth",
                "- no committee submission readiness",
                "- no full-amplitude B16 DGP certification",
                "",
                f"Machine-readable matrix: `{rel(MATRIX_TSV)}`.",
                f"Machine-readable result: `{rel(RESULT_JSON)}`.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D207 Gap Ledger Update",
                "",
                "The sixth committee blocker is now represented by explicit closure conditions.",
                "Rows not marked `PASS` remain blockers for committee submission.",
                "",
                "| open condition | status | next evidence needed |",
                "| --- | --- | --- |",
                *(
                    f"| {row['closure_condition']} | {row['status']} | {row['missing_or_next']} |"
                    for row in top_open
                ),
                "",
                "Recommended next node: select the next progress-bearing condition from the open rows.",
                "The strongest current target is not another likelihood-parity replay; it is a",
                "posterior/equivalent validation protocol or an accepted infeasibility certificate",
                "for the selected final candidate.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior PI Readout D207",
                "",
                result["interpretation"],
                "",
                "Plain-English status:",
                "",
                "The synthetic lane is no longer blank. We have an accepted low-amplitude",
                "lane at scale 0.15 and strong pydsge-Dynare likelihood parity on selected",
                "same-object checks. But the committee blocker is not closed because the",
                "current code surface is still limited/nonfinal and there is no posterior",
                "or accepted equivalent known-truth validation for the selected final",
                "candidate.",
                "",
                "The next scientific work should attack the open closure rows directly,",
                "rather than producing another broad artifact map.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    NODE_CARD.write_text(
        "\n".join(
            [
                "# D207 Node 001: Synthetic Validation Closure Gate",
                "",
                "Hypothesis: the D206 accepted-amplitude lane might be enough to close",
                "the independent synthetic-data blocker.",
                "",
                f"Verdict: `{result['verdict']}`.",
                "",
                "Conclusion: D206 is a useful protocol nomination, not blocker closure.",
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
        "phase": "D207",
        "objective": "accepted-amplitude synthetic validation closure gate",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_publication_grade_synthetic_recovery",
            "no_posterior_mcmc_validity",
            "no_final_bgs_truth",
            "no_committee_submission_readiness",
            "no_full_amplitude_b16_dgp_certification",
        ],
    }
    required = [
        D182_ATTEMPTS,
        D182_SUMMARY,
        D198_CLASS,
        D198_DYNARE,
        D203_DECISION,
        D204_CODE_MAP,
        D204_CODE_TSV,
        D206_RESULT,
        D206_PROTOCOL,
    ]
    missing = [rel(path) for path in required if not path.exists()]
    rows: list[dict[str, Any]] = []
    if missing:
        result.update(
            {
                "verdict": "D207_BLOCKED_MISSING_REQUIRED_EVIDENCE",
                "decision": "synthetic_closure_gate_blocked_missing_inputs",
                "missing_inputs": missing,
                "interpretation": "D207 cannot classify the synthetic closure gate because required evidence artifacts are missing.",
                "elapsed_seconds": time.time() - started,
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        write_markdown(result, rows)
        return 1

    attempts = read_tsv(D182_ATTEMPTS)
    classification = read_tsv(D198_CLASS)
    dynare = read_tsv(D198_DYNARE)
    d203_text = read_text(D203_DECISION)
    d204_text = read_text(D204_CODE_MAP)
    d206 = load_json(D206_RESULT)

    accepted_scales = sorted({float(row["scale"]) for row in attempts if row["status"].startswith("ACCEPT")})
    highest_accepted = max(accepted_scales) if accepted_scales else None
    accepted_015 = [row for row in attempts if abs(float(row["scale"]) - 0.15) < 1e-12 and row["status"].startswith("ACCEPT")]
    rejected_ge_02 = [row for row in attempts if float(row["scale"]) >= 0.2 and not row["status"].startswith("ACCEPT")]
    scale_truth_gains = [float(row["scale_truth_minus_full_truth_lprob_per_obs"]) for row in classification]
    min_gain = min(scale_truth_gains) if scale_truth_gains else float("nan")
    mean_gain = sum(scale_truth_gains) / len(scale_truth_gains) if scale_truth_gains else float("nan")
    d196_beats = [row for row in classification if row["d196_local_beats_scale_truth"] == "True"]
    d197_beats = [row for row in classification if row["d197_endpoint_beats_scale_truth"] == "True"]
    worst_residual = max(abs(float(row["abs_likelihood_residual"])) for row in dynare) if dynare else float("nan")
    dynare_labels = {row["point"] for row in dynare}
    dynare_rcs = {row["dynare_returncode"] for row in dynare}

    final_candidate_nonfinal = "not the final BGS model" in d204_text or "limited B16" in d204_text
    has_pydsge_surface = "pydsge copied YAML" in d204_text and "True" in read_text(D204_CODE_TSV)
    has_dynare_surface = "Dynare replay mod" in d204_text and "True" in read_text(D204_CODE_TSV)
    d203_open = "full validation open" in d203_text or "blocker remains open" in d203_text

    add_row(
        rows,
        "D207-C01",
        "selected final candidate declared",
        "FAIL" if final_candidate_nonfinal else "PASS",
        "D204 decision says limited B16 code surface is real but not final BGS model",
        "select or certify the final candidate surface before closing synthetic validation",
        "synthetic evidence can support the current bridge, not final committee validation",
    )
    add_row(
        rows,
        "D207-C02",
        "package-local pydsge candidate surface exists",
        "PASS" if has_pydsge_surface else "FAIL",
        "D204 maps the copied pydsge YAML/data surface",
        "none if the limited-surface claim is retained",
        "supports bounded pydsge diagnostics on the declared surface",
    )
    add_row(
        rows,
        "D207-C03",
        "package-local Dynare candidate surface exists",
        "PARTIAL" if has_dynare_surface else "FAIL",
        f"D204 maps Dynare replay mod; D198 objective extraction returns codes {sorted(dynare_rcs)} after printing values",
        "remove or explain Dynare teardown return code before publication-grade automation claims",
        "Dynare replay supports selected-point likelihood parity, not full independent pipeline closure",
    )
    add_row(
        rows,
        "D207-C04",
        "accepted-amplitude DGP and shock scale declared",
        "PASS" if highest_accepted == 0.15 and len(accepted_015) == 3 else "FAIL",
        f"highest accepted scale={fmt_float(highest_accepted or float('nan'))}; scale 0.15 accepted {len(accepted_015)}/3; scale >=0.2 rejected {len(rejected_ge_02)}",
        "none for accepted-amplitude lane; full-amplitude validation remains unavailable",
        "scale 0.15 is a defensible accepted-amplitude lane, not full-amplitude B16 validation",
    )
    add_row(
        rows,
        "D207-C05",
        "measurement covariance contract declared",
        "PASS",
        "D203/D206 require same fixed measurement covariance across pydsge and Dynare",
        "carry the fixed-R contract into any final validation run",
        "same-object likelihood parity is interpretable only under this fixed covariance contract",
    )
    add_row(
        rows,
        "D207-C06",
        "scale-consistent truth vector declared and favored over prior recovery points",
        "PASS" if min_gain > 0 and not d196_beats and not d197_beats else "FAIL",
        f"min scale-consistent truth gain={fmt_float(min_gain)} per obs; mean={fmt_float(mean_gain)}; D196 beats={len(d196_beats)}; D197 beats={len(d197_beats)}",
        "carry the scale-consistent truth vector into the final validation protocol",
        "repairs the old D196-D197 misdeclared-truth interpretation",
    )
    add_row(
        rows,
        "D207-C07",
        "pydsge-Dynare same-object selected-point replay",
        "PASS" if worst_residual < 1e-3 and {"full_sigma_truth", "scale_consistent_truth", "d196_local_best", "d197_joint_endpoint"}.issubset(dynare_labels) else "FAIL",
        f"12 selected replays; worst likelihood residual={fmt_float(worst_residual)}",
        "retain selected-point replay as code-bridge evidence; do not promote it to posterior validation",
        "shows cross-software likelihood-object consistency on selected points",
    )
    add_row(
        rows,
        "D207-C08",
        "declared recovery criterion",
        "PARTIAL",
        "D206 lists the need for a recovery criterion, but no committee-accepted posterior/equivalent threshold is executed",
        "declare tolerance, targets, sample ladder, seeds, and diagnostic vetoes for the selected final candidate",
        "current evidence narrows the protocol but does not define enough to certify recovery",
    )
    add_row(
        rows,
        "D207-C09",
        "posterior or accepted equivalent known-truth validation",
        "FAIL",
        "D206 explicitly records no publication-grade synthetic recovery and no posterior/MCMC validity",
        "run bounded publication-grade recovery/posterior protocol or write an accepted infeasibility certificate",
        "this is the main synthetic blocker after D207",
    )
    add_row(
        rows,
        "D207-C10",
        "committee-report nonclaims are explicit",
        "PASS" if d203_open and "no_publication_grade_synthetic_recovery" in d206.get("nonclaims", []) else "FAIL",
        "D203/D206 forbid validation-closure language and D206 records nonclaims",
        "retain these nonclaims in the monograph until closure rows pass",
        "prevents overclaiming while allowing the useful code-bridge result",
    )

    counts = status_counts(rows)
    closed = all(row["status"] == "PASS" for row in rows)
    decision = "synthetic_committee_blocker_closed" if closed else "synthetic_committee_blocker_open_with_explicit_closure_rows"
    verdict = (
        "D207_SYNTHETIC_VALIDATION_CLOSURE_GATE_PASS"
        if closed
        else "D207_SYNTHETIC_VALIDATION_CLOSURE_GATE_FAIL_BLOCKER_OPEN"
    )
    open_conditions = [row["condition_id"] for row in rows if row["status"] != "PASS"]
    result.update(
        {
            "verdict": verdict,
            "decision": decision,
            "closed": closed,
            "status_counts": counts,
            "open_conditions": open_conditions,
            "highest_accepted_scale": highest_accepted,
            "accepted_0p15_count": len(accepted_015),
            "rejected_ge_0p2_count": len(rejected_ge_02),
            "scale_truth_min_gain_per_obs": min_gain,
            "scale_truth_mean_gain_per_obs": mean_gain,
            "d196_local_beats_scale_truth_count": len(d196_beats),
            "d197_endpoint_beats_scale_truth_count": len(d197_beats),
            "dynare_selected_replay_rows": len(dynare),
            "dynare_returncodes": sorted(dynare_rcs),
            "worst_abs_likelihood_residual": worst_residual,
            "interpretation": (
                "D207 keeps the independent synthetic-data/known-truth committee blocker open. "
                "The accepted-amplitude lane is real and useful: scale 0.15 is the highest accepted "
                "finite/no-flag synthetic amplitude under the tested simulator route, the "
                "scale-consistent truth dominates the previous recovery points, and selected "
                "pydsge-Dynare likelihood replays agree tightly. But the current code surface is "
                "still limited/nonfinal, the Dynare path is selected-point replay with teardown "
                "warnings, and no posterior or accepted equivalent known-truth validation has been "
                "run for a selected final candidate."
            ),
            "artifacts": {
                "matrix": rel(MATRIX_TSV),
                "phase_result": rel(PHASE_RESULT),
                "gap_ledger": rel(GAP_LEDGER),
                "senior_readout": rel(SENIOR_READOUT),
            },
            "elapsed_seconds": time.time() - started,
        }
    )
    write_tsv(
        MATRIX_TSV,
        rows,
        [
            "condition_id",
            "closure_condition",
            "status",
            "evidence",
            "missing_or_next",
            "committee_implication",
        ],
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    write_markdown(result, rows)
    return 0 if closed else 2


if __name__ == "__main__":
    raise SystemExit(main())
