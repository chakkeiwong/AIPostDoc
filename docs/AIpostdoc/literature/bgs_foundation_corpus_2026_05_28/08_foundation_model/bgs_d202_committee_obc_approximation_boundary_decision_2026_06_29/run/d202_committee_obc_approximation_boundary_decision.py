#!/usr/bin/env python3
"""D202 committee decision packet for OBC approximation boundary."""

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

D154 = FOUNDATION / "bgs_d154_b16_obc_approximation_flag_source_method_defense_2026_06_29"
D157 = FOUNDATION / "bgs_d157_b16_exact_obc_comparator_or_approximation_lane_2026_06_29"
D174 = FOUNDATION / "bgs_d174_full_path_obc_exactness_ledger_2026_06_29"
D199 = FOUNDATION / "bgs_d199_independent_counterfactual_quantity_regeneration_2026_06_29"
D201 = FOUNDATION / "bgs_d201_d199_headline_extrema_neighborhood_localizer_2026_06_29"

PLAN = ROOT / "docs/plans/bgs_d202_committee_obc_approximation_boundary_decision_plan_2026_06_29.md"
RESULT_JSON = RUN / "d202_committee_obc_approximation_boundary_decision_result.json"
DECISION_MATRIX = RUN / "d202_obc_approximation_boundary_decision_matrix.tsv"
PHASE_RESULT = PKG / "d202_phase_result.md"
GAP_LEDGER = PKG / "d202_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d202.md"
DECISION_MEMO = PKG / "committee_obc_approximation_boundary_decision.md"
NODE_CARD = PKG / "node_cards/d202_node_001_obc_approximation_boundary.md"

D154_AUDIT = D154 / "source_method_audit.md"
D157_RESULT = D157 / "run/d157_exact_obc_comparator_or_approximation_lane_result.json"
D157_APPROX = D157 / "approximation_only_report_lane_for_committee.md"
D174_RESULT = D174 / "run/d174_full_path_obc_exactness_ledger_result.json"
D199_RESULT = D199 / "run/d199_independent_counterfactual_quantity_regeneration_result.json"
D201_RESULT = D201 / "run/d201_d199_headline_extrema_neighborhood_localizer_result.json"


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
    decision = result["committee_decision"]
    memo_lines = [
        "# Committee OBC Approximation Boundary Decision",
        "",
        f"Decision: `{decision}`",
        "",
        "The current report may say that the public author-output path reproduces the headline LSAP counterfactual numbers as stored author-output/runtime objects.",
        "",
        "The current report may also say that a bounded independent regeneration route now produces fresh finite headline-style quantities from extracted B16 paths and official masks.",
        "",
        "The current report must not say that the headline QE/CBL effect sizes have been independently validated as exact structural OBC effects. The decisive reason is not a missing script. The decisive reason is the lower-bound regime evidence: no accepted exact comparator has been found, official-mask flag events have zero exact candidate spells, forced/stronger-regime diagnostics materially change paths, and the fresh headline dates are concentrated on the OBC failure neighborhood.",
        "",
        "Decision matrix:",
        "",
        "| evidence | status | implication |",
        "| --- | --- | --- |",
        *(f"| {row['evidence']} | {row['status']} | {row['implication']} |" for row in matrix_rows),
        "",
        "Allowed committee wording:",
        "",
        "- The author stored-output replay reproduces the published headline counterfactual magnitudes.",
        "- A bounded fresh regeneration pipeline exists and mechanically returns finite quantities.",
        "- The current structural interpretation of those quantities is blocked by lower-bound regime validation.",
        "- The report can present an approximation/runtime reproduction lane, not exact structural effect-size replication.",
        "",
        "Forbidden committee wording:",
        "",
        "- The official QE/CBL effect sizes have been independently validated as exact structural OBC effects.",
        "- The D199 regenerated quantities prove the paper is wrong.",
        "- Finite flagged paths are harmless without a reviewed approximation standard.",
        "- The committee-submission report is ready because the table can be replayed.",
        "",
    ]
    DECISION_MEMO.write_text("\n".join(memo_lines), encoding="utf-8")

    phase_lines = [
        "# D202 Phase Result: Committee OBC Approximation Boundary Decision",
        "",
        f"Verdict: `{result.get('verdict')}`",
        "",
        result.get("interpretation", ""),
        "",
        f"Decision memo: `{rel(DECISION_MEMO)}`.",
        f"Decision matrix: `{rel(DECISION_MATRIX)}`.",
        "",
        "Nonclaims:",
        "- no final structural counterfactual replication",
        "- no committee readiness",
        "- no paper-error claim",
        "- no posterior claim",
        "- no source YAML/data/model edits",
        "",
        "Next nodes:",
        *(f"- {item}" for item in result.get("next_nodes", [])),
        "",
    ]
    PHASE_RESULT.write_text("\n".join(phase_lines), encoding="utf-8")
    GAP_LEDGER.write_text(
        "\n".join([
            "# D202 Gap Ledger Update",
            "",
            "| committee blocker | D202 status | next action |",
            "| --- | --- | --- |",
            "| full-path exact OBC comparator | not closed; approximation boundary accepted for current report | build exact comparator only if structural effect-size validation remains required |",
            "| official effect-size validation | not promoted; author-output/runtime reproduction only | report nonvalidation boundary plainly |",
            "| independent regeneration pipeline | mechanical route exists but remains structurally vetoed | do not expand quantity sample as publication evidence until OBC gate changes |",
            "",
        ]),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join([
            "# Senior PI Readout: D202",
            "",
            result.get("interpretation", ""),
            "",
        ]),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "\n".join([
            "# D202 Node 001: OBC Approximation Boundary",
            "",
            f"Verdict: `{result.get('verdict')}`",
            "",
            result.get("interpretation", ""),
            "",
        ]),
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    result: dict[str, Any] = {
        "phase": "D202",
        "objective": "committee decision on whether flagged official-mask counterfactual paths can be promoted as structural effect-size evidence",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "non_claims": [
            "no_final_structural_counterfactual_replication",
            "no_committee_readiness",
            "no_paper_error_claim",
            "no_posterior_claim",
            "no_source_yaml_data_model_edits",
        ],
    }
    try:
        inputs = [PLAN, D154_AUDIT, D157_RESULT, D157_APPROX, D174_RESULT, D199_RESULT, D201_RESULT]
        missing = [rel(path) for path in inputs if not path.exists()]
        if missing:
            result.update({
                "verdict": "D202_APPROXIMATION_BOUNDARY_DECISION_BLOCKED_WITH_EXACT_NEXT_NODES",
                "missing_inputs": missing,
                "next_nodes": ["restore missing D154/D157/D174/D199/D201 evidence before decision"],
            })
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            write_records(result, [])
            return 1

        d157 = load_json(D157_RESULT)
        d174 = load_json(D174_RESULT)
        d199 = load_json(D199_RESULT)
        d201 = load_json(D201_RESULT)

        exact_comparator_found = bool(d157.get("accepted_bgs_dynare_occbin_comparator_found"))
        official_zero_exact = int(d174.get("d157_official_zero_exact_candidate_sum", 0))
        official_flags = int(d174.get("d157_official_flag_events_sum", 0))
        masked_rows_flagged = int(d157.get("official_masked_rows_flagged_at_strongest", 0))
        forced_delta = float(d157.get("d155_max_forced_regime_all_state_delta", 0.0))
        fresh_flagged_rows = int(d199.get("flagged_mask_rows", 0))
        fresh_quantity_rows = int(d199.get("quantity_rows", 0))
        headline_direct = int(d201.get("direct_d160_flagged_rows", 0))
        headline_rows = int(d201.get("headline_rows", 0))
        headline_within_one = int(d201.get("within_one_quarter_rows", 0))

        matrix_rows = [
            {
                "evidence": "Author-output replay",
                "status": "headline table reproduced as stored public author-output object",
                "implication": "supports runtime/output reproduction only, not exact structural validation",
            },
            {
                "evidence": "pydsge flag semantics and method literature",
                "status": "flag 1 means no exact OBC candidate found and approximation fallback used",
                "implication": "finite arrays cannot be promoted without a separate approximation standard",
            },
            {
                "evidence": "Exact comparator search",
                "status": f"accepted BGS Dynare/OccBin comparator found = {exact_comparator_found}",
                "implication": "promotion blocked unless comparator or equivalent standard is later built",
            },
            {
                "evidence": "Official-mask exactness ledger",
                "status": f"{official_zero_exact}/{official_flags} official-mask flag events have zero exact candidates",
                "implication": "exact structural effect-size validation is vetoed",
            },
            {
                "evidence": "Forced/stronger regime sensitivity",
                "status": f"{masked_rows_flagged} official masked rows flagged at strongest tested horizon; max forced-regime all-state delta {forced_delta:g}",
                "implication": "approximation is not shown harmless",
            },
            {
                "evidence": "Fresh independent regeneration",
                "status": f"{fresh_quantity_rows} fresh quantity rows generated but {fresh_flagged_rows} official masked rows flagged",
                "implication": "mechanical pipeline exists but remains structurally non-promoted",
            },
            {
                "evidence": "Headline-date localization",
                "status": f"{headline_direct}/{headline_rows} selected headline dates directly flagged and {headline_within_one}/{headline_rows} within one quarter",
                "implication": "fresh headline quantities sit on the OBC failure neighborhood",
            },
        ]
        write_tsv(DECISION_MATRIX, matrix_rows, ["evidence", "status", "implication"])

        promotion_vetoed = (
            not exact_comparator_found
            and official_zero_exact > 0
            and forced_delta > 0
            and fresh_flagged_rows > 0
            and headline_within_one == headline_rows
        )
        if promotion_vetoed:
            verdict = "D202_APPROXIMATION_ONLY_COUNTERFACTUAL_BOUNDARY_ACCEPTED_FOR_COMMITTEE_DRAFT"
            committee_decision = "author_output_and_runtime_approximation_only_no_structural_effect_size_promotion"
            interpretation = (
                "D202 accepts the approximation-only boundary for the current committee draft. "
                "The stored author-output path reproduces the headline table and a bounded fresh regeneration route exists, "
                "but exact structural QE/CBL effect-size validation is vetoed by the lower-bound evidence: no accepted comparator, "
                f"{official_zero_exact} official zero-exact-candidate flag events, material forced-regime path changes, "
                "and regenerated headline dates concentrated on the OBC failure neighborhood."
            )
            next_nodes = [
                "integrate D202 as the committee-facing OBC counterfactual decision",
                "do not expand D199 quantity sample as publication evidence until OBC gate changes",
                "if structural effect sizes remain required, build a separate exact comparator or reviewed approximation standard",
            ]
        else:
            verdict = "D202_APPROXIMATION_BOUNDARY_DECISION_BLOCKED_WITH_EXACT_NEXT_NODES"
            committee_decision = "decision_blocked_evidence_inconsistent"
            interpretation = (
                "D202 did not find a clean approximation-boundary decision because at least one veto premise was missing. "
                "Inspect the decision matrix before changing the committee report."
            )
            next_nodes = ["inspect D202 decision matrix and repair inconsistent evidence inputs"]

        result.update({
            "verdict": verdict,
            "committee_decision": committee_decision,
            "interpretation": interpretation,
            "exact_comparator_found": exact_comparator_found,
            "official_zero_exact_candidate_events": official_zero_exact,
            "official_flag_events": official_flags,
            "official_masked_rows_flagged_at_strongest": masked_rows_flagged,
            "forced_regime_max_all_state_delta": forced_delta,
            "fresh_quantity_rows": fresh_quantity_rows,
            "fresh_flagged_mask_rows": fresh_flagged_rows,
            "headline_rows": headline_rows,
            "headline_direct_flagged_rows": headline_direct,
            "headline_within_one_quarter_rows": headline_within_one,
            "decision_matrix": rel(DECISION_MATRIX),
            "decision_memo": rel(DECISION_MEMO),
            "phase_result": rel(PHASE_RESULT),
            "gap_ledger_update": rel(GAP_LEDGER),
            "senior_pi_readout": rel(SENIOR_READOUT),
            "node_card": rel(NODE_CARD),
            "next_nodes": next_nodes,
        })
        write_records(result, matrix_rows)
        return 0 if promotion_vetoed else 1
    except Exception as exc:  # noqa: BLE001
        result.update({
            "verdict": "D202_APPROXIMATION_BOUNDARY_DECISION_BLOCKED_WITH_EXACT_NEXT_NODES",
            "error_type": type(exc).__name__,
            "error": str(exc),
            "next_nodes": ["repair D202 script before interpreting approximation-boundary decision"],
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
