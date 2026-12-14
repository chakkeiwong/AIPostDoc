#!/usr/bin/env python3
"""D223 limited-B16 known-truth validation after posterior gate."""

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
RUN = PKG / "run"
NODE_DIR = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

PLAN = ROOT / "docs/plans/bgs_d223_limited_b16_known_truth_validation_after_posterior_gate_plan_2026_06_29.md"
D198 = FOUNDATION / "bgs_d198_scale_consistent_synthetic_truth_repair_2026_06_29/run/d198_scale_consistent_synthetic_truth_repair_result.json"
D213 = FOUNDATION / "bgs_d213_clean_dynare_selected_point_harness_2026_06_29/run/d213_clean_dynare_selected_point_harness_result.json"
D218 = FOUNDATION / "bgs_d218_independent_synthetic_known_truth_cross_implementation_gate_2026_06_29/run/d218_independent_synthetic_known_truth_cross_implementation_gate_result.json"
D219 = FOUNDATION / "bgs_d219_surface_of_record_defense_and_next_validation_target_gate_2026_06_29/run/d219_surface_of_record_defense_and_next_validation_target_gate_result.json"
D221 = FOUNDATION / "bgs_d221_limited_b16_posterior_interpretation_packet_2026_06_29/run/d221_limited_b16_posterior_interpretation_packet_result.json"
D222 = FOUNDATION / "bgs_d222_append_only_equivalence_defense_for_limited_b16_posterior_2026_06_29/run/d222_append_only_equivalence_defense_for_limited_b16_posterior_result.json"

RESULT_JSON = RUN / "d223_limited_b16_known_truth_validation_after_posterior_gate_result.json"
MATRIX_TSV = RUN / "d223_known_truth_validation_closure_matrix.tsv"
MEMO = PKG / "known_truth_validation_after_posterior_gate.md"
PHASE_RESULT = PKG / "d223_phase_result.md"
GAP_LEDGER = PKG / "d223_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d223.md"
NODE_CARD = NODE_DIR / "d223_node_001_posterior_not_known_truth_transfer.md"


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


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def matrix_rows(summary: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        {
            "row_id": "D223-R01",
            "closure_condition": "limited-B16 surface of record",
            "status": "PASS" if summary["surface_ok"] else "FAIL",
            "evidence": f"surface={summary['surface']}",
            "next_needed": "select validation surface" if not summary["surface_ok"] else "none",
        },
        {
            "row_id": "D223-R02",
            "closure_condition": "accepted-amplitude DGP and scale-consistent truth",
            "status": "PASS" if summary["d198_truth_pass"] else "FAIL",
            "evidence": f"D198 parity={summary['d198_parity']}; D196 beats={summary['d198_d196_beats']}; D197 beats={summary['d198_d197_beats']}",
            "next_needed": "repair accepted-amplitude truth semantics" if not summary["d198_truth_pass"] else "none",
        },
        {
            "row_id": "D223-R03",
            "closure_condition": "clean pydsge-Dynare selected-point replay",
            "status": "PASS" if summary["d213_clean_pass"] else "FAIL",
            "evidence": f"D213 rows={summary['d213_rows']}; worst residual={summary['d213_worst_residual']}",
            "next_needed": "repair Dynare selected-point replay" if not summary["d213_clean_pass"] else "none",
        },
        {
            "row_id": "D223-R04",
            "closure_condition": "empirical limited-B16 posterior interpretation",
            "status": "PASS" if summary["d221_d222_posterior_pass"] else "FAIL",
            "evidence": f"D221 interpretation={summary['d221_pass']}; D222 append-only={summary['d222_pass']}",
            "next_needed": "complete posterior interpretation/equivalence for empirical limited B16" if not summary["d221_d222_posterior_pass"] else "none",
        },
        {
            "row_id": "D223-R05",
            "closure_condition": "target-class transfer from empirical posterior to synthetic known truth",
            "status": "FAIL",
            "evidence": "D222 accepts append-only equivalence for empirical limited-B16 posterior interpretation only; it does not run posterior/equivalent validation on generated data.",
            "next_needed": "run or certify a generated-data posterior/equivalent validation target",
        },
        {
            "row_id": "D223-R06",
            "closure_condition": "single end-to-end validation pipeline",
            "status": "PARTIAL",
            "evidence": "D198/D213 preserve samples and selected-point replays, but no single accepted command goes from DGP to pydsge/Dynare recovery/posterior validation outputs.",
            "next_needed": "build single package-local limited-B16 accepted-amplitude validation pipeline",
        },
        {
            "row_id": "D223-R07",
            "closure_condition": "known-truth posterior or accepted-equivalent validation",
            "status": "FAIL",
            "evidence": "No generated-data posterior/equivalent validation has been run after D221/D222.",
            "next_needed": "bounded generated-data posterior/equivalent validation or accepted infeasibility certificate",
        },
        {
            "row_id": "D223-R08",
            "closure_condition": "final BGS candidate scope",
            "status": "FAIL",
            "evidence": "Limited B16 is still surface of record, not selected final BGS model.",
            "next_needed": "final candidate decision or explicit limited-surface-only report boundary",
        },
    ]


def markdown_table(rows: list[dict[str, Any]]) -> list[str]:
    fields = ["closure_condition", "status", "evidence", "next_needed"]
    table = ["| condition | status | evidence | next needed |", "| --- | --- | --- | --- |"]
    for row in rows:
        table.append("| " + " | ".join(str(row[field]) for field in fields) + " |")
    return table


def write_records(result: dict[str, Any], rows: list[dict[str, Any]]) -> None:
    table = markdown_table(rows)
    MEMO.write_text(
        "\n".join(
            [
                "# Known-Truth Validation After Posterior Gate",
                "",
                f"Decision: `{result['verdict']}`",
                "",
                result["interpretation"],
                "",
                "The important target-class distinction is this: D221/D222 make the empirical limited-B16 posterior interpretable, but they do not estimate the model on generated data and test recovery of a known synthetic object. Therefore they cannot close the synthetic known-truth blocker by transfer.",
                "",
                "Closure matrix:",
                "",
                *table,
                "",
            ]
        ),
        encoding="utf-8",
    )
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D223 Phase Result: Limited-B16 Known-Truth Validation After Posterior Gate",
                "",
                f"Verdict: `{result['verdict']}`",
                "",
                result["interpretation"],
                "",
                "Closure matrix:",
                "",
                *table,
                "",
                "Committee blocker update:",
                "",
                "| blocker | status after D223 | next needed |",
                "| --- | --- | --- |",
                "| independent synthetic-data or known-truth validation | narrowed, still open | generated-data posterior/equivalent validation or accepted infeasibility certificate; single end-to-end pipeline |",
                "| publication-grade posterior evidence | closed only for limited-B16 empirical interpretation | final-candidate scope decision remains |",
                "| final candidate model and matched code surface | open | final surface decision or limited-surface-only report boundary |",
                "",
                "Nonclaims: no final BGS truth, no full-amplitude validation, no synthetic posterior recovery claim, no committee-readiness claim.",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D223 Gap Ledger Update",
                "",
                "| gap | status after D223 | evidence | next frontier |",
                "| --- | --- | --- | --- |",
                "| limited-B16 accepted-amplitude deterministic known-truth preflight | accepted | D198/D213/D218 | use as input to generated-data posterior/equivalent validation |",
                "| transfer empirical posterior to synthetic known truth | rejected | D221/D222 target empirical real-data posterior, not generated-data recovery | do not transfer target classes |",
                "| independent synthetic-data/known-truth validation | open | no generated-data posterior/equivalent validation and no single end-to-end pipeline | D224 bounded generated-data posterior/equivalent protocol or infeasibility certificate |",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior-PI Readout D223",
                "",
                "D223 prevents an overclaim. The D221/D222 posterior result is real, but it is an empirical limited-B16 posterior interpretation result. It does not automatically become synthetic known-truth validation.",
                "",
                "The synthetic blocker is narrowed: accepted-amplitude truth semantics and clean selected-point pydsge-Dynare replay are strong. It remains open because the generated-data posterior/equivalent validation object and single end-to-end validation pipeline are absent.",
                "",
                "Recommended next move: D224 should either build a bounded generated-data posterior/equivalent validation protocol for limited B16, or write an accepted infeasibility certificate if the runtime cost or simulator instability makes that scientifically impossible.",
            ]
        ),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "\n".join(
            [
                "# D223 Node 001: Posterior Evidence Does Not Transfer To Known Truth",
                "",
                "Hypothesis: D221/D222 might close D218's posterior/equivalent known-truth row.",
                "",
                "Decision: rejected as target-class transfer. Empirical posterior interpretation is not generated-data known-truth posterior recovery.",
                "",
                "Next node: bounded generated-data posterior/equivalent validation protocol or accepted infeasibility certificate.",
            ]
        ),
        encoding="utf-8",
    )


def main() -> int:
    start = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)

    d198 = load_json(D198)
    d213 = load_json(D213)
    d218 = load_json(D218)
    d219 = load_json(D219)
    d221 = load_json(D221)
    d222 = load_json(D222)
    summary = {
        "surface": d219.get("selected_surface_of_record"),
        "surface_ok": d219.get("selected_surface_of_record") == "limited B16 bridge",
        "d198_parity": d198.get("parity_pass"),
        "d198_d196_beats": d198.get("d196_local_beats_scale_truth_count"),
        "d198_d197_beats": d198.get("d197_endpoint_beats_scale_truth_count"),
        "d198_truth_pass": bool(d198.get("parity_pass")) and d198.get("d196_local_beats_scale_truth_count") == 0 and d198.get("d197_endpoint_beats_scale_truth_count") == 0,
        "d213_clean_pass": bool(
            d213.get("all_rows_ok")
            or d213.get("summary", {}).get("all_rows_ok")
            or d213.get("verdict") == "D213_CLEAN_DYNARE_SELECTED_POINT_HARNESS_PASS_LIMITED_B16"
            or (d213.get("pass_count") == d213.get("row_count") and d213.get("row_count", 0) > 0)
        ),
        "d213_rows": d213.get("row_count") or d213.get("summary", {}).get("row_count") or d218.get("summary", {}).get("d213_row_count"),
        "d213_worst_residual": d213.get("worst_abs_likelihood_residual") or d218.get("summary", {}).get("d213_worst_abs_likelihood_residual"),
        "d221_pass": d221.get("posterior_interpretation_packet_pass"),
        "d222_pass": d222.get("append_only_equivalence_accepted"),
        "d221_d222_posterior_pass": bool(d221.get("posterior_interpretation_packet_pass")) and bool(d222.get("append_only_equivalence_accepted")),
    }
    rows = matrix_rows(summary)
    write_tsv(MATRIX_TSV, rows, ["row_id", "closure_condition", "status", "evidence", "next_needed"])
    closure = all(row["status"] == "PASS" for row in rows)
    result: dict[str, Any] = {
        "phase": "D223",
        "objective": "limited-B16 known-truth validation after posterior gate",
        "verdict": "D223_SYNTHETIC_KNOWN_TRUTH_NARROWED_TARGET_CLASS_TRANSFER_REJECTED",
        "synthetic_known_truth_closed": closure,
        "summary": summary,
        "status_counts": {status: sum(1 for row in rows if row["status"] == status) for status in sorted({row["status"] for row in rows})},
        "interpretation": "D223 keeps the independent synthetic-data/known-truth blocker open while narrowing it. The limited-B16 deterministic known-truth preflight and clean selected-point pydsge-Dynare replay pass, and D221/D222 now accept empirical limited-B16 posterior interpretation. But those are different target classes: empirical posterior interpretation cannot be transferred into generated-data known-truth posterior recovery without a generated-data posterior/equivalent validation object.",
        "next_needed": "D224 bounded generated-data posterior/equivalent validation protocol or accepted infeasibility certificate",
        "nonclaims": [
            "no_final_bgs_truth",
            "no_full_amplitude_validation",
            "no_synthetic_posterior_recovery_claim",
            "no_committee_readiness_claim",
        ],
        "artifacts": {
            "matrix": rel(MATRIX_TSV),
            "memo": rel(MEMO),
            "phase_result": rel(PHASE_RESULT),
            "gap_ledger": rel(GAP_LEDGER),
            "senior_readout": rel(SENIOR_READOUT),
        },
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version,
        "platform": platform.platform(),
        "elapsed_seconds": round(time.time() - start, 6),
    }
    write_records(result, rows)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 0 if not closure else 1


if __name__ == "__main__":
    raise SystemExit(main())
