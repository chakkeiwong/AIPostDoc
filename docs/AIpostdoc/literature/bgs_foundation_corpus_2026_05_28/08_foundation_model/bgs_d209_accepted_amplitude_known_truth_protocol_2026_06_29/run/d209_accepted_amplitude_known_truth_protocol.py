#!/usr/bin/env python3
"""D209 accepted-amplitude known-truth protocol completeness audit."""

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

D207 = BASE / "bgs_d207_accepted_amplitude_synthetic_validation_closure_gate_2026_06_29"
D208 = BASE / "bgs_d208_dynare_teardown_returncode_localizer_2026_06_29"

D207_MATRIX = D207 / "run/d207_synthetic_validation_closure_matrix.tsv"
D207_RESULT = D207 / "run/d207_accepted_amplitude_synthetic_validation_closure_gate_result.json"
D208_RESULT = D208 / "run/d208_dynare_teardown_returncode_localizer_result.json"

PROTOCOL = PKG / "accepted_amplitude_known_truth_protocol.md"
MATRIX_TSV = RUN / "d209_protocol_completeness_matrix.tsv"
RESULT_JSON = RUN / "d209_accepted_amplitude_known_truth_protocol_result.json"
PHASE_RESULT = PKG / "d209_phase_result.md"
GAP_LEDGER = PKG / "d209_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d209.md"
NODE_CARD = PKG / "node_cards/d209_node_001_known_truth_protocol.md"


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


def add_row(
    rows: list[dict[str, Any]],
    item_id: str,
    requirement: str,
    status: str,
    protocol_statement: str,
    execution_implication: str,
) -> None:
    rows.append(
        {
            "item_id": item_id,
            "requirement": requirement,
            "status": status,
            "protocol_statement": protocol_statement,
            "execution_implication": execution_implication,
        }
    )


def status_counts(rows: list[dict[str, Any]]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for row in rows:
        counts[row["status"]] = counts.get(row["status"], 0) + 1
    return counts


def write_protocol(rows: list[dict[str, Any]], result: dict[str, Any]) -> None:
    protocol_lines = [
        "# Accepted-Amplitude Known-Truth Validation Protocol",
        "",
        "Decision: `protocol_ready_for_bounded_runtime_preflight_not_validation_closure`",
        "",
        "Purpose: define how a later accepted-amplitude synthetic validation run",
        "would be judged. This protocol does not itself validate the BGS model.",
        "",
        "Candidate scope:",
        "",
        "- The current executable surface is the limited B16 package-local bridge.",
        "- The protocol can be executed on that surface as a bridge validation.",
        "- It cannot certify the final BGS model until the final candidate surface is selected.",
        "",
        "Data-generating process:",
        "",
        "- Generate synthetic observations from the selected candidate equations and observation map.",
        "- Use accepted shock amplitude `0.15` unless a later amplitude-feasibility ladder accepts a higher scale.",
        "- Draw structural shocks with standard deviation `0.15` times the corresponding source shock standard deviation.",
        "- Use the explicit shock-to-parameter map, for example `e_i -> sig_i`, `e_r -> sig_r`, and `e_z -> sig_z`.",
        "- Add measurement-error draws from the same fixed measurement covariance used by both likelihood evaluators.",
        "",
        "Truth vector:",
        "",
        "- The truth vector must be scale-consistent: shock standard deviations in the declared truth equal the shock scale used to generate residuals.",
        "- Non-shock structural parameters use the selected candidate's declared parameter vector.",
        "",
        "Sample ladder:",
        "",
        "- Minimum diagnostic ladder: three seeds at the accepted amplitude and at least the existing 372/372/744 observation pattern.",
        "- Promotion ladder: add more seeds and at least one longer sample before any publication-grade claim.",
        "- Full-amplitude claims are forbidden unless a later simulator route accepts a full-amplitude ladder.",
        "",
        "Target objects:",
        "",
        "- Required primary targets are the scale-consistent truth vector and economically grouped objects: policy response, active shock standard deviations, inflation/trend means, and selected state-space likelihood values.",
        "- Optional secondary targets are posterior intervals and economic impulse/counterfactual summaries, only after the mechanics and recovery rows pass.",
        "",
        "Pass/fail standard for a bounded runtime preflight:",
        "",
        "- pydsge must evaluate the scale-consistent truth and all declared comparison points finitely.",
        "- Dynare must reproduce selected likelihood objects within `1e-3` log-likelihood units, or a dirty-teardown limitation must be explicitly isolated as in D208.",
        "- A deterministic recovery preflight passes only if declared local/profile comparison points do not beat the scale-consistent truth on all tested seeds.",
        "- A posterior/equivalent validation pass requires a separate plan with posterior or accepted-equivalent diagnostics; this protocol alone cannot supply that pass.",
        "",
        "Veto diagnostics:",
        "",
        "- wrong or implicit shock-to-parameter map;",
        "- full-sigma truth used for low-amplitude generated shocks;",
        "- measurement covariance rebuilt from synthetic data rather than fixed across implementations;",
        "- pydsge-Dynare likelihood residual above tolerance without explanation;",
        "- Dynare dirty teardown treated as clean automation;",
        "- posterior or recovery claim made without declared tolerances and seeds;",
        "- final-candidate claim made while the candidate remains limited B16.",
        "",
        "Artifact contract:",
        "",
        "- local input files, synthetic data files, generated mode/truth vectors, pydsge logs, Dynare logs, comparison TSV, result JSON, and report-ready interpretation must all be preserved.",
        "- The report must state exactly which candidate surface was tested and which claims remain nonclaims.",
        "",
        "Completeness matrix:",
        "",
        "| requirement | status | execution implication |",
        "| --- | --- | --- |",
    ]
    for row in rows:
        protocol_lines.append(
            f"| {row['requirement']} | {row['status']} | {row['execution_implication']} |"
        )
    protocol_lines.extend(
        [
            "",
            "Nonclaims:",
            "",
            "- no posterior/MCMC validity;",
            "- no final BGS truth;",
            "- no committee submission readiness;",
            "- no publication-grade synthetic recovery;",
            "- no full-amplitude B16 DGP certification.",
            "",
        ]
    )
    PROTOCOL.write_text("\n".join(protocol_lines), encoding="utf-8")


def write_markdown(result: dict[str, Any], rows: list[dict[str, Any]]) -> None:
    NODE_CARD.parent.mkdir(parents=True, exist_ok=True)
    row_lines = [
        "| requirement | status | statement |",
        "| --- | --- | --- |",
    ]
    for row in rows:
        row_lines.append(f"| {row['requirement']} | {row['status']} | {row['protocol_statement']} |")
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D209 Phase Result: Accepted-Amplitude Known-Truth Protocol",
                "",
                f"Verdict: `{result['verdict']}`",
                "",
                result["interpretation"],
                "",
                "Protocol completeness matrix:",
                "",
                *row_lines,
                "",
                "Nonclaims: no posterior validity, no final BGS truth, no committee readiness, no publication-grade synthetic recovery.",
                "",
                f"Protocol memo: `{rel(PROTOCOL)}`.",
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
                "# D209 Gap Ledger Update",
                "",
                f"Decision: `{result['decision']}`.",
                "",
                "D209 upgrades the D207 recovery-criterion row from `PARTIAL` to",
                "`PROTOCOL_READY_FOR_RUNTIME_PREFLIGHT` for the limited B16 bridge.",
                "It does not close the posterior/equivalent validation row.",
                "",
                "Remaining synthetic blocker rows:",
                "",
                "- selected final candidate: still open;",
                "- Dynare clean automation: still partial after D208;",
                "- posterior or accepted-equivalent known-truth validation: still fail;",
                "- committee submission readiness: still false.",
                "",
                "Next evidence needed: create a separate bounded runtime-validation plan",
                "that executes this protocol on the selected candidate surface, or write a",
                "defensible infeasibility certificate.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior PI Readout D209",
                "",
                result["interpretation"],
                "",
                "Plain-English status: we now have a real rulebook for the accepted-amplitude",
                "known-truth run. We still have not run the posterior/equivalent validation,",
                "and the current executable surface is still limited B16 rather than final BGS.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "\n".join(
            [
                "# D209 Node 001: Accepted-Amplitude Known-Truth Protocol",
                "",
                "Hypothesis: the D207 recovery-criterion row can be made protocol-ready",
                "without running posterior/MCMC.",
                "",
                f"Verdict: `{result['verdict']}`.",
                "",
                f"Evidence: `{rel(PROTOCOL)}`, `{rel(MATRIX_TSV)}`, and `{rel(RESULT_JSON)}`.",
                "",
            ]
        ),
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D209",
        "objective": "accepted-amplitude known-truth protocol completeness",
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
    required = [D207_MATRIX, D207_RESULT, D208_RESULT]
    missing = [rel(path) for path in required if not path.exists()]
    rows: list[dict[str, Any]] = []
    if missing:
        result.update(
            {
                "verdict": "D209_BLOCKED_MISSING_PROTOCOL_INPUTS",
                "decision": "missing_protocol_inputs",
                "missing_inputs": missing,
                "interpretation": "D209 cannot define the protocol because required D207/D208 inputs are missing.",
                "elapsed_seconds": time.time() - started,
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        write_markdown(result, rows)
        return 1

    d207 = load_json(D207_RESULT)
    d208 = load_json(D208_RESULT)
    matrix = read_tsv(D207_MATRIX)
    d207_status = {row["closure_condition"]: row["status"] for row in matrix}

    add_row(rows, "D209-P01", "candidate scope", "PARTIAL", "Current executable scope is limited B16; final-candidate caveat is mandatory.", "Can guide limited-bridge validation, not final BGS validation.")
    add_row(rows, "D209-P02", "accepted amplitude and DGP", "PASS", f"Use scale {d207.get('highest_accepted_scale')} accepted-amplitude DGP.", "Runtime preflight should use scale 0.15 unless a higher scale is later accepted.")
    add_row(rows, "D209-P03", "shock-to-parameter map", "PASS", "Explicitly require map such as e_i -> sig_i, e_r -> sig_r, e_z -> sig_z.", "Prevents recurrence of the D191-D192 generator bug.")
    add_row(rows, "D209-P04", "fixed measurement covariance", "PASS", "Use fixed measurement covariance in both pydsge and Dynare.", "Prevents recurrence of the D171 covariance-object mismatch.")
    add_row(rows, "D209-P05", "scale-consistent truth vector", "PASS", "Declare shock standard deviations at the same scale used in generated residuals.", "Prevents recurrence of the D198 full-sigma truth mismatch.")
    add_row(rows, "D209-P06", "sample ladder", "PASS", "Require at least three seeds and the 372/372/744 observation pattern for preflight.", "Makes finite-sample claims reproducible and comparable.")
    add_row(rows, "D209-P07", "target objects and tolerances", "PASS", "Primary targets are truth vector, grouped policy/shock/mean parameters, and likelihood objects; selected likelihood residual tolerance is 1e-3.", "Turns recovery from vague language into testable rows.")
    add_row(rows, "D209-P08", "cross-software requirement", "PARTIAL" if d208.get("clean_exit_variant_count", 0) == 0 else "PASS", "pydsge-Dynare selected likelihood parity is required; D208 dirty teardown must be reported.", "Dynare supports selected likelihood checks but cannot yet close clean automation.")
    add_row(rows, "D209-P09", "posterior or equivalent validation rule", "PARTIAL", "A separate runtime plan must choose posterior diagnostics or an accepted deterministic equivalent.", "D209 can define the need but cannot execute it.")
    add_row(rows, "D209-P10", "nonclaim boundary", "PASS", "Protocol readiness is not validation closure or committee readiness.", "Avoids overclaiming.")

    complete_for_preflight = all(row["status"] in {"PASS", "PARTIAL"} for row in rows)
    fail_rows = [row for row in rows if row["status"] == "FAIL"]
    pass_count = len([row for row in rows if row["status"] == "PASS"])
    partial_count = len([row for row in rows if row["status"] == "PARTIAL"])
    verdict = (
        "D209_PROTOCOL_READY_FOR_BOUNDED_RUNTIME_PREFLIGHT_NOT_VALIDATION_CLOSURE"
        if complete_for_preflight and not fail_rows
        else "D209_PROTOCOL_INCOMPLETE"
    )
    decision = (
        "recovery_criterion_protocol_ready_for_limited_b16_preflight"
        if verdict.startswith("D209_PROTOCOL_READY")
        else "recovery_criterion_protocol_still_incomplete"
    )
    interpretation = (
        "D209 defines a usable accepted-amplitude known-truth protocol for a later bounded "
        "runtime preflight on the limited B16 bridge. It upgrades the recovery-criterion "
        "row from vague to protocol-ready, but it does not close validation: the candidate "
        "surface is still nonfinal, Dynare clean automation is still partial after D208, "
        "and no posterior or accepted equivalent known-truth validation has been run."
        if verdict.startswith("D209_PROTOCOL_READY")
        else "D209 did not define a complete enough accepted-amplitude known-truth protocol."
    )

    result.update(
        {
            "verdict": verdict,
            "decision": decision,
            "complete_for_preflight": complete_for_preflight,
            "status_counts": status_counts(rows),
            "pass_count": pass_count,
            "partial_count": partial_count,
            "fail_count": len(fail_rows),
            "d207_open_conditions": d207.get("open_conditions", []),
            "d208_decision": d208.get("decision"),
            "interpretation": interpretation,
            "artifacts": {
                "protocol": rel(PROTOCOL),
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
        ["item_id", "requirement", "status", "protocol_statement", "execution_implication"],
    )
    write_protocol(rows, result)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    write_markdown(result, rows)
    return 0 if verdict.startswith("D209_PROTOCOL_READY") else 2


if __name__ == "__main__":
    raise SystemExit(main())
