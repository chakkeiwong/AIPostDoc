#!/usr/bin/env python3
"""D203 committee decision packet for synthetic validation boundary."""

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
RUN = Path(__file__).resolve().parent
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D182 = FOUNDATION / "bgs_d182_synthetic_amplitude_feasibility_ladder_2026_06_29"
D193 = FOUNDATION / "bgs_d193_corrected_synthetic_dynare_replay_2026_06_29"
D195 = FOUNDATION / "bgs_d195_longer_corrected_synthetic_recovery_and_dynare_replay_2026_06_29"
D196 = FOUNDATION / "bgs_d196_measurement_error_consistent_corrected_synthetic_recovery_2026_06_29"
D198 = FOUNDATION / "bgs_d198_scale_consistent_synthetic_truth_repair_2026_06_29"

PLAN = ROOT / "docs/plans/bgs_d203_committee_synthetic_validation_boundary_decision_plan_2026_06_29.md"
RESULT_JSON = RUN / "d203_committee_synthetic_validation_boundary_decision_result.json"
DECISION_MATRIX = RUN / "d203_synthetic_validation_boundary_decision_matrix.tsv"
PHASE_RESULT = PKG / "d203_phase_result.md"
GAP_LEDGER = PKG / "d203_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d203.md"
DECISION_MEMO = PKG / "committee_synthetic_validation_boundary_decision.md"
NODE_CARD = PKG / "node_cards/d203_node_001_synthetic_validation_boundary.md"

D182_RESULT = D182 / "run/d182_synthetic_amplitude_feasibility_ladder_result.json"
D182_ATTEMPTS = D182 / "run/d182_amplitude_attempts.tsv"
D193_RESULT = D193 / "run/d193_corrected_synthetic_dynare_replay_result.json"
D195_RESULT = D195 / "run/d195_longer_corrected_synthetic_recovery_and_dynare_replay_result.json"
D196_RESULT = D196 / "run/d196_measurement_error_consistent_corrected_synthetic_recovery_result.json"
D198_RESULT = D198 / "run/d198_scale_consistent_synthetic_truth_repair_result.json"


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), check=False, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return proc.stdout.strip() or "UNKNOWN"


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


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


def write_records(result: dict[str, Any], matrix_rows: list[dict[str, Any]]) -> None:
    NODE_CARD.parent.mkdir(parents=True, exist_ok=True)
    memo_lines = [
        "# Committee Synthetic Validation Boundary Decision",
        "",
        f"Decision: `{result['committee_decision']}`",
        "",
        "The current report may say that pydsge and Dynare evaluate the same synthetic likelihood objects to numerical tolerance on the tested zero-shock, bounded nonzero-shock, corrected, longer, and measurement-error-consistent low-amplitude paths.",
        "",
        "The current report may say that D198 repaired the declared-truth shock scale for the low-amplitude samples, and that the scale-consistent truth beats the previous full-sigma truth and prior recovery points on the tested samples.",
        "",
        "The current report must not say that the selected BGS candidate has passed publication-grade known-truth recovery. The accepted synthetic paths are low-amplitude stability paths, full-amplitude and 0.2-or-larger paths failed the current simulator ladder, and no reviewed accepted-amplitude protocol has been adopted.",
        "",
        "Decision matrix:",
        "",
        "| evidence | status | implication |",
        "| --- | --- | --- |",
        *(f"| {row['evidence']} | {row['status']} | {row['implication']} |" for row in matrix_rows),
        "",
        "Allowed committee wording:",
        "",
        "- The pydsge-Dynare synthetic likelihood bridge passes on the tested same-object synthetic paths.",
        "- The D196-D197 recovery pressure is reclassified as a declared-DGP scale mismatch after D198.",
        "- The low-amplitude scale-consistent known-truth diagnostic no longer fails on the previous recovery points.",
        "- The synthetic-data blocker remains open pending a reviewed full-amplitude or accepted-amplitude validation protocol.",
        "",
        "Forbidden committee wording:",
        "",
        "- The selected BGS candidate has passed publication-grade synthetic recovery.",
        "- The low-amplitude 0.15-scale paths certify the full-amplitude B16 DGP.",
        "- pydsge-Dynare likelihood parity alone proves posterior validity.",
        "- The committee-submission report is ready because D198 repaired the scale contract.",
        "",
    ]
    DECISION_MEMO.write_text("\n".join(memo_lines), encoding="utf-8")

    phase_lines = [
        "# D203 Phase Result: Committee Synthetic Validation Boundary Decision",
        "",
        f"Verdict: `{result.get('verdict')}`",
        "",
        result.get("interpretation", ""),
        "",
        f"Decision memo: `{rel(DECISION_MEMO)}`.",
        f"Decision matrix: `{rel(DECISION_MATRIX)}`.",
        "",
        "Nonclaims:",
        "- no publication-grade synthetic recovery",
        "- no posterior/MCMC validity",
        "- no committee readiness",
        "- no final BGS truth",
        "- no source YAML/data/model edits",
        "",
        "Next nodes:",
        *(f"- {item}" for item in result.get("next_nodes", [])),
        "",
    ]
    PHASE_RESULT.write_text("\n".join(phase_lines), encoding="utf-8")
    GAP_LEDGER.write_text(
        "\n".join([
            "# D203 Gap Ledger Update",
            "",
            "| committee blocker | D203 status | next action |",
            "| --- | --- | --- |",
            "| independent synthetic-data or known-truth validation | narrowed but open; low-amplitude same-object pydsge-Dynare bridge passes, D198 scale repair passes | define reviewed full-amplitude or accepted-amplitude validation protocol |",
            "| pydsge-Dynare synthetic consistency | passed on tested paths | report as code-bridge evidence, not posterior validity |",
            "| shock-scale semantics | repaired for low-amplitude samples | document scale contract in committee report |",
            "",
        ]),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("\n".join(["# Senior PI Readout: D203", "", result.get("interpretation", ""), ""]), encoding="utf-8")
    NODE_CARD.write_text("\n".join(["# D203 Node 001: Synthetic Validation Boundary", "", f"Verdict: `{result.get('verdict')}`", "", result.get("interpretation", ""), ""]), encoding="utf-8")


def main() -> int:
    started = time.time()
    result: dict[str, Any] = {
        "phase": "D203",
        "objective": "committee decision on independent synthetic-data/known-truth validation boundary for pydsge and Dynare",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "non_claims": [
            "no_publication_grade_synthetic_recovery",
            "no_posterior_mcmc_validity",
            "no_committee_readiness",
            "no_final_bgs_truth",
            "no_source_yaml_data_model_edits",
        ],
    }
    try:
        inputs = [PLAN, D182_RESULT, D182_ATTEMPTS, D193_RESULT, D195_RESULT, D196_RESULT, D198_RESULT]
        missing = [rel(path) for path in inputs if not path.exists()]
        if missing:
            result.update({
                "verdict": "D203_SYNTHETIC_BOUNDARY_DECISION_BLOCKED_WITH_EXACT_NEXT_NODES",
                "missing_inputs": missing,
                "next_nodes": ["restore missing D182/D193/D195/D196/D198 evidence before decision"],
            })
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            write_records(result, [])
            return 1

        attempts = read_tsv(D182_ATTEMPTS)
        d193 = load_json(D193_RESULT)
        d195 = load_json(D195_RESULT)
        d196 = load_json(D196_RESULT)
        d198 = load_json(D198_RESULT)

        full_or_ge_02_rejects = [
            row for row in attempts
            if float(row["scale"]) >= 0.2 and not row["status"].startswith("ACCEPT")
        ]
        scale_015_accepts = [
            row for row in attempts
            if abs(float(row["scale"]) - 0.15) < 1e-12 and row["status"].startswith("ACCEPT")
        ]
        parity_passes = all(bool(item.get("parity_pass")) for item in [d193, d195, d196, d198])
        worst_residual = max(
            float(d193.get("worst_abs_likelihood_residual", 0.0)),
            float(d195.get("worst_abs_likelihood_residual", 0.0)),
            float(d196.get("worst_abs_likelihood_residual", 0.0)),
            float(d198.get("worst_abs_likelihood_residual", 0.0)),
        )
        scale_truth_gain = float(d198.get("mean_scale_truth_minus_full_truth_lprob_per_obs", 0.0))
        d196_local_beats = int(d198.get("d196_local_beats_scale_truth_count", -1))
        d197_endpoint_beats = int(d198.get("d197_endpoint_beats_scale_truth_count", -1))

        matrix_rows = [
            {
                "evidence": "Amplitude feasibility ladder",
                "status": f"{len(full_or_ge_02_rejects)} scale>=0.2 attempts rejected; {len(scale_015_accepts)} scale=0.15 attempts accepted",
                "implication": "accepted synthetic evidence is low-amplitude, not full-amplitude B16 validation",
            },
            {
                "evidence": "Corrected synthetic Dynare replay",
                "status": f"D193 parity_pass={d193.get('parity_pass')} worst residual={float(d193.get('worst_abs_likelihood_residual', 0.0)):.3g}",
                "implication": "same-object pydsge-Dynare likelihood bridge passes on corrected low-amplitude samples",
            },
            {
                "evidence": "Longer corrected samples",
                "status": f"D195 mean per-observation gap={float(d195.get('mean_pydsge_best_minus_truth_lprob_per_obs', 0.0)):.6g}; parity_pass={d195.get('parity_pass')}",
                "implication": "pre-D198 recovery pressure persisted before scale-contract repair and was cross-implementation",
            },
            {
                "evidence": "Measurement-error-consistent samples",
                "status": f"D196 mean per-observation gap={float(d196.get('mean_pydsge_best_minus_truth_lprob_per_obs', 0.0)):.6g}; parity_pass={d196.get('parity_pass')}",
                "implication": "fixed-R measurement consistency improves but does not by itself close recovery before scale repair",
            },
            {
                "evidence": "Scale-consistent declared truth",
                "status": f"D198 scale-consistent truth gain={scale_truth_gain:.6g} per observation; D196 local beats={d196_local_beats}; D197 endpoint beats={d197_endpoint_beats}",
                "implication": "previous recovery pressure is reclassified as declared-DGP scale mismatch for the tested low-amplitude samples",
            },
            {
                "evidence": "Cross-implementation residual bound",
                "status": f"worst selected pydsge-Dynare likelihood residual across D193/D195/D196/D198={worst_residual:.3g}",
                "implication": "supports code bridge on tested synthetic paths, not posterior validity or full-amplitude recovery",
            },
        ]
        write_tsv(DECISION_MATRIX, matrix_rows, ["evidence", "status", "implication"])

        boundary_pass = (
            len(scale_015_accepts) >= 3
            and len(full_or_ge_02_rejects) > 0
            and parity_passes
            and d196_local_beats == 0
            and d197_endpoint_beats == 0
            and scale_truth_gain > 0
        )
        if boundary_pass:
            verdict = "D203_SYNTHETIC_LOW_AMPLITUDE_CODE_BRIDGE_PASS_BUT_COMMITTEE_VALIDATION_OPEN"
            committee_decision = "low_amplitude_same_object_synthetic_bridge_passes_full_validation_open"
            interpretation = (
                "D203 accepts a narrowed synthetic-validation boundary. pydsge and Dynare agree on the tested same-object synthetic likelihoods, "
                "and D198 repairs the low-amplitude declared-truth scale so the previous D196-D197 recovery pressure no longer defeats the scale-consistent truth. "
                "However, the accepted synthetic paths are scale-0.15 stability paths; scale 0.2 and larger attempts fail in the current simulator ladder. "
                "Therefore the independent synthetic-data blocker remains open for committee submission until a reviewed full-amplitude or accepted-amplitude validation protocol is adopted."
            )
            next_nodes = [
                "integrate D203 as the committee-facing synthetic validation boundary",
                "define a reviewed full-amplitude or accepted-amplitude known-truth protocol before claiming synthetic validation closure",
                "do not treat pydsge-Dynare synthetic likelihood parity as posterior validity",
            ]
            exit_code = 0
        else:
            verdict = "D203_SYNTHETIC_BOUNDARY_DECISION_BLOCKED_WITH_EXACT_NEXT_NODES"
            committee_decision = "synthetic_boundary_decision_blocked_evidence_inconsistent"
            interpretation = "D203 could not form a clean synthetic-validation boundary from the current evidence; inspect the decision matrix."
            next_nodes = ["repair inconsistent synthetic evidence inputs"]
            exit_code = 1

        result.update({
            "verdict": verdict,
            "committee_decision": committee_decision,
            "interpretation": interpretation,
            "scale_ge_02_rejected_attempts": len(full_or_ge_02_rejects),
            "scale_015_accepted_attempts": len(scale_015_accepts),
            "parity_passes_all_loaded": parity_passes,
            "worst_loaded_likelihood_residual": worst_residual,
            "scale_truth_gain_per_obs": scale_truth_gain,
            "d196_local_beats_scale_truth_count": d196_local_beats,
            "d197_endpoint_beats_scale_truth_count": d197_endpoint_beats,
            "decision_matrix": rel(DECISION_MATRIX),
            "decision_memo": rel(DECISION_MEMO),
            "phase_result": rel(PHASE_RESULT),
            "gap_ledger_update": rel(GAP_LEDGER),
            "senior_pi_readout": rel(SENIOR_READOUT),
            "node_card": rel(NODE_CARD),
            "next_nodes": next_nodes,
        })
        write_records(result, matrix_rows)
        return exit_code
    except Exception as exc:  # noqa: BLE001
        result.update({
            "verdict": "D203_SYNTHETIC_BOUNDARY_DECISION_BLOCKED_WITH_EXACT_NEXT_NODES",
            "error_type": type(exc).__name__,
            "error": str(exc),
            "next_nodes": ["repair D203 script before interpreting synthetic boundary"],
        })
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_records(result, [])
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
