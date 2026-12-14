#!/usr/bin/env python3
"""D206 accepted-amplitude synthetic validation protocol decision."""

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

D182_ATTEMPTS = D182 / "run/d182_amplitude_attempts.tsv"
D182_SUMMARY = D182 / "run/d182_scale_acceptance_summary.tsv"
D198_CLASS = D198 / "run/d198_scale_consistent_classification.tsv"
D198_DYNARE = D198 / "run/d198_dynare_selected_point_replay.tsv"
D203_DECISION = D203 / "committee_synthetic_validation_boundary_decision.md"

RESULT_JSON = RUN / "d206_accepted_amplitude_synthetic_validation_protocol_result.json"
MATRIX_TSV = RUN / "d206_accepted_amplitude_protocol_matrix.tsv"
PROTOCOL_MEMO = PKG / "accepted_amplitude_synthetic_validation_protocol.md"
PHASE_RESULT = PKG / "d206_phase_result.md"
GAP_LEDGER = PKG / "d206_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d206.md"
NODE_CARD = PKG / "node_cards/d206_node_001_accepted_amplitude_protocol.md"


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


def json_default(obj: Any) -> Any:
    return str(obj)


def fmt_float(value: float) -> str:
    return f"{value:.12g}"


def write_text(result: dict[str, Any], rows: list[dict[str, Any]]) -> None:
    NODE_CARD.parent.mkdir(parents=True, exist_ok=True)
    decision = result["decision"]
    PROTOCOL_MEMO.write_text(
        "\n".join([
            "# Accepted-Amplitude Synthetic Validation Protocol",
            "",
            f"Decision: `{decision}`",
            "",
            "The current evidence nominates scale `0.15` as the only tested synthetic amplitude that is finite and no-flag under the package-local simulator route. Scale `0.2` and all larger tested scales fail before producing usable synthetic JSON in D182.",
            "",
            "D198 changes the interpretation of the low-amplitude evidence. The earlier D196-D197 recovery pressure was not a failure of the scale-consistent low-amplitude truth. Once the declared truth uses the same `0.15` shock scale as the generated residuals, the scale-consistent truth dominates the previous full-sigma truth and the D196/D197 recovery points on all tested samples. Dynare selected-point replay agrees with pydsge to tight likelihood tolerance.",
            "",
            "D206 therefore nominates an accepted-amplitude validation lane, but it does not close the synthetic committee blocker. The lane is only a protocol frontier. To close the blocker, the selected final candidate still needs a declared data-generating process, shock-scale semantics, measurement covariance, truth vector, recovery criterion, cross-software replay, and either posterior/equivalent validation or an accepted infeasibility certificate.",
            "",
            "Decision matrix:",
            "",
            "| item | status | implication |",
            "| --- | --- | --- |",
            *(f"| {row['item']} | {row['status']} | {row['implication']} |" for row in rows),
            "",
            "Allowed committee wording:",
            "",
            "- Scale `0.15` is the current highest accepted amplitude under the tested package-local simulator route.",
            "- The D198 scale-consistent truth repair supports the low-amplitude code bridge.",
            "- The accepted-amplitude lane is a justified next validation frontier.",
            "",
            "Forbidden committee wording:",
            "",
            "- Scale `0.15` certifies the full-amplitude B16 DGP.",
            "- The selected BGS candidate has passed publication-grade synthetic recovery.",
            "- Low-amplitude pydsge-Dynare parity proves posterior validity.",
            "- The committee synthetic blocker is closed.",
            "",
        ]),
        encoding="utf-8",
    )
    PHASE_RESULT.write_text(
        "\n".join([
            "# D206 Phase Result: Accepted-Amplitude Synthetic Validation Protocol",
            "",
            f"Verdict: `{result['verdict']}`",
            "",
            result["interpretation"],
            "",
            f"Protocol memo: `{rel(PROTOCOL_MEMO)}`.",
            f"Decision matrix: `{rel(MATRIX_TSV)}`.",
            "",
            "Nonclaims:",
            "- no publication-grade synthetic recovery",
            "- no posterior/MCMC validity",
            "- no committee readiness",
            "- no final BGS truth",
            "- no full-amplitude B16 DGP certification",
            "",
        ]),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "\n".join([
            "# D206 Gap Ledger Update",
            "",
            "| committee blocker | D206 status | next evidence needed |",
            "| --- | --- | --- |",
            "| independent synthetic-data or known-truth validation | accepted-amplitude lane nominated, blocker still open | run a reviewed accepted-amplitude validation protocol for the selected final candidate in both pydsge and Dynare, or write an accepted infeasibility certificate |",
            "| full-amplitude synthetic validation | blocked under current D182 simulator route | source/runtime repair or defended reason why accepted-amplitude validation is the right claim class |",
            "",
        ]),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(["# Senior PI Readout D206", "", result["interpretation"], ""]),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "\n".join([
            "# D206 Node 001: Accepted-Amplitude Synthetic Validation Protocol",
            "",
            "Hypothesis: if full-amplitude synthetic generation is not feasible under the current package-local simulator route, the committee synthetic blocker can still be advanced through a reviewed accepted-amplitude validation protocol.",
            "",
            f"Verdict: `{result['verdict']}`.",
            "",
            f"Evidence: `{rel(RESULT_JSON)}`.",
            "",
        ]),
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D206",
        "objective": "accepted-amplitude synthetic validation protocol decision",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_publication_grade_synthetic_recovery",
            "no_posterior_mcmc_validity",
            "no_committee_readiness",
            "no_final_bgs_truth",
            "no_full_amplitude_b16_dgp_certification",
        ],
    }
    try:
        inputs = [D182_ATTEMPTS, D182_SUMMARY, D198_CLASS, D198_DYNARE, D203_DECISION]
        missing = [rel(path) for path in inputs if not path.exists()]
        if missing:
            result.update({
                "verdict": "D206_BLOCKED_MISSING_SYNTHETIC_EVIDENCE",
                "decision": "missing_evidence_no_protocol_decision",
                "missing_inputs": missing,
                "interpretation": "D206 cannot make a protocol decision because required D182/D198/D203 evidence is missing.",
            })
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            write_text(result, [])
            return 1

        attempts = read_tsv(D182_ATTEMPTS)
        summary = read_tsv(D182_SUMMARY)
        classification = read_tsv(D198_CLASS)
        dynare = read_tsv(D198_DYNARE)

        accepted_scales = sorted({float(row["scale"]) for row in attempts if row["status"].startswith("ACCEPT")})
        rejected_ge_02 = [row for row in attempts if float(row["scale"]) >= 0.2 and not row["status"].startswith("ACCEPT")]
        accepted_015 = [row for row in attempts if abs(float(row["scale"]) - 0.15) < 1e-12 and row["status"].startswith("ACCEPT")]
        highest_accepted = max(accepted_scales) if accepted_scales else None

        scale_truth_rows = classification
        scale_truth_gain_values = [float(row["scale_truth_minus_full_truth_lprob_per_obs"]) for row in scale_truth_rows]
        d196_beats = [row for row in scale_truth_rows if row["d196_local_beats_scale_truth"] == "True"]
        d197_beats = [row for row in scale_truth_rows if row["d197_endpoint_beats_scale_truth"] == "True"]
        min_gain = min(scale_truth_gain_values) if scale_truth_gain_values else float("nan")
        mean_gain = sum(scale_truth_gain_values) / len(scale_truth_gain_values) if scale_truth_gain_values else float("nan")
        worst_residual = max(abs(float(row["abs_likelihood_residual"])) for row in dynare) if dynare else float("nan")
        dynare_rows = len(dynare)
        dynare_ok = dynare_rows > 0 and worst_residual < 1e-3

        rows = [
            {
                "item": "highest accepted amplitude",
                "status": "none" if highest_accepted is None else fmt_float(highest_accepted),
                "implication": "candidate accepted-amplitude lane exists only if the highest accepted amplitude is explicit",
            },
            {
                "item": "scale 0.15 accepted seeds",
                "status": f"{len(accepted_015)}/3 accepted finite no-flag",
                "implication": "scale 0.15 is reproducible across the tested D182 seeds",
            },
            {
                "item": "scale >=0.2 rejected attempts",
                "status": f"{len(rejected_ge_02)} rejected",
                "implication": "full-amplitude and larger-than-0.15 validation remain unavailable under this simulator route",
            },
            {
                "item": "scale-consistent truth dominance",
                "status": f"min gain={fmt_float(min_gain)} per observation; mean gain={fmt_float(mean_gain)} per observation; D196 beats={len(d196_beats)}; D197 beats={len(d197_beats)}",
                "implication": "D198 supports the low-amplitude truth contract against the previous recovery points",
            },
            {
                "item": "pydsge-Dynare selected-point parity",
                "status": f"{dynare_rows} selected replays; worst residual={fmt_float(worst_residual)}",
                "implication": "same-object cross-software likelihood parity supports a code bridge, not posterior validation",
            },
            {
                "item": "D203 boundary",
                "status": "full validation open",
                "implication": "D206 can nominate a protocol lane but cannot close the committee blocker",
            },
        ]
        write_tsv(MATRIX_TSV, rows, ["item", "status", "implication"])

        nominates_lane = (
            highest_accepted is not None
            and abs(highest_accepted - 0.15) < 1e-12
            and len(accepted_015) == 3
            and len(rejected_ge_02) >= 15
            and min_gain > 0
            and not d196_beats
            and not d197_beats
            and dynare_ok
        )
        if nominates_lane:
            verdict = "D206_ACCEPTED_AMPLITUDE_PROTOCOL_NOMINATED_BUT_SYNTHETIC_BLOCKER_OPEN"
            decision = "scale_0p15_accepted_amplitude_lane_nominated_not_validation_closure"
            interpretation = (
                "D206 nominates scale 0.15 as the current accepted-amplitude synthetic-validation lane. "
                "This is justified by D182's 3/3 finite no-flag scale-0.15 paths, rejection of all 15 scale-0.2-or-larger attempts, "
                "D198's scale-consistent truth dominance over the previous recovery points, and tight pydsge-Dynare selected-point likelihood parity. "
                "The committee synthetic blocker remains open: the lane still needs a reviewed accepted-amplitude validation protocol for the selected final candidate, with declared DGP, shock scale, measurement covariance, recovery criterion, cross-software replay, and nonclaims."
            )
        else:
            verdict = "D206_ACCEPTED_AMPLITUDE_PROTOCOL_NOT_NOMINATED"
            decision = "no_accepted_amplitude_lane_from_current_evidence"
            interpretation = (
                "D206 does not nominate an accepted-amplitude lane because one or more required diagnostics failed. "
                "The synthetic blocker remains open pending source/runtime repair or a new validated protocol."
            )

        result.update({
            "verdict": verdict,
            "decision": decision,
            "interpretation": interpretation,
            "highest_accepted_scale": highest_accepted,
            "accepted_scale_count": len(accepted_scales),
            "accepted_0p15_count": len(accepted_015),
            "rejected_ge_0p2_count": len(rejected_ge_02),
            "scale_truth_min_gain_per_obs": min_gain,
            "scale_truth_mean_gain_per_obs": mean_gain,
            "d196_local_beats_scale_truth_count": len(d196_beats),
            "d197_endpoint_beats_scale_truth_count": len(d197_beats),
            "dynare_selected_replay_rows": dynare_rows,
            "worst_abs_likelihood_residual": worst_residual,
            "artifacts": {
                "matrix": rel(MATRIX_TSV),
                "protocol_memo": rel(PROTOCOL_MEMO),
                "phase_result": rel(PHASE_RESULT),
                "gap_ledger": rel(GAP_LEDGER),
            },
            "elapsed_seconds": time.time() - started,
        })
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_text(result, rows)
        return 0 if nominates_lane else 1
    except Exception as exc:
        result.update({
            "verdict": "D206_RUNTIME_ERROR",
            "decision": "runtime_error_no_protocol_decision",
            "error": repr(exc),
            "elapsed_seconds": time.time() - started,
        })
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_text(result, [])
        raise


if __name__ == "__main__":
    raise SystemExit(main())

