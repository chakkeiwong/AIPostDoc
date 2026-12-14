#!/usr/bin/env python3
"""D229 OBC approximation-error bound infeasibility packet."""

from __future__ import annotations

import csv
import hashlib
import json
import platform
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
NODE_DIR = PKG / "node_cards"

D199 = BASE / "bgs_d199_independent_counterfactual_quantity_regeneration_2026_06_29"
D200 = BASE / "bgs_d200_d199_effect_extrema_obc_veto_overlap_2026_06_29"
D201 = BASE / "bgs_d201_d199_headline_extrema_neighborhood_localizer_2026_06_29"
D202 = BASE / "bgs_d202_committee_obc_approximation_boundary_decision_2026_06_29"
D217 = BASE / "bgs_d217_obc_accepted_approximation_standard_gate_2026_06_29"

D199_QTY = D199 / "run/d199_independent_quantity_summary.tsv"
D199_FLAGS = D199 / "run/d199_obc_flag_veto_ledger.tsv"
D200_SUMMARY = D200 / "run/d200_effect_extrema_obc_overlap_summary.tsv"
D201_SUMMARY = D201 / "run/d201_headline_extrema_neighborhood_summary.tsv"
D202_DECISION = D202 / "committee_obc_approximation_boundary_decision.md"
D217_RESULT = D217 / "run/d217_obc_accepted_approximation_standard_gate_result.json"
D217_PHASE = D217 / "d217_phase_result.md"

RESULT_JSON = RUN / "d229_obc_approximation_error_bound_infeasibility_packet_result.json"
MATERIALITY_TSV = RUN / "d229_obc_materiality_matrix.tsv"
MISSING_BOUND_TSV = RUN / "d229_missing_approximation_bound_rows.tsv"
PHASE_RESULT = PKG / "d229_phase_result.md"
GAP_LEDGER = PKG / "d229_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d229.md"
NODE_CARD = NODE_DIR / "d229_node_001_obc_approximation_error_bound.md"
COMMITTEE_PACKET = PKG / "committee_obc_approximation_error_bound_infeasibility_packet.md"


def rel(path: Path) -> str:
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


def as_float(value: str) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return float("nan")


def selected_quantity_rows(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    targets = {"Infl", "c", "i"}
    keep = []
    for row in rows:
        target = row.get("target", "")
        component = row.get("component", "")
        if target in targets and ("ALL_independent" in component or "obs_oim0_minus_oim4" in component):
            keep.append(row)
    return keep


def main() -> int:
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D229",
        "objective": "OBC approximation-error bound infeasibility packet",
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_final_structural_counterfactual_replication",
            "no_paper_error_claim",
            "no_final_bgs_truth",
            "no_posterior_claim",
            "no_source_yaml_data_model_edit",
            "no_new_runtime_evidence",
        ],
    }
    required = [D199_QTY, D199_FLAGS, D200_SUMMARY, D201_SUMMARY, D202_DECISION, D217_RESULT, D217_PHASE]
    missing = [path for path in required if not path.exists()]
    if missing:
        result.update(
            {
                "verdict": "D229_INPUT_EVIDENCE_MISSING_OR_INCONSISTENT",
                "missing": [rel(path) for path in missing],
                "verdict_explanation": "Required saved OBC/counterfactual evidence is missing.",
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return 1

    qty = read_tsv(D199_QTY)
    flags = read_tsv(D199_FLAGS)
    d200 = read_tsv(D200_SUMMARY)
    d201 = read_tsv(D201_SUMMARY)
    d217 = load_json(D217_RESULT)

    masked_flags = [row for row in flags if row.get("mask") != "baseline"]
    masked_rows = len(masked_flags)
    flagged_rows = sum(1 for row in masked_flags if as_float(row.get("flag_sum", "0")) > 0)
    flagged_share = flagged_rows / masked_rows if masked_rows else float("nan")

    direct_overlap_targets = {
        row["target"]: {
            "draw_extrema_rows": row.get("draw_extrema_rows", ""),
            "d165_no_exact_candidate_overlap_share": row.get("d165_no_exact_candidate_overlap_share", ""),
            "d160_flagged_overlap_share": row.get("d160_flagged_overlap_share", ""),
            "selected_dates": row.get("selected_dates", ""),
        }
        for row in d200
        if row.get("target")
    }
    neighborhood_rows = {
        row["source_kind"]: row
        for row in d201
        if row.get("source_kind")
    }

    selected_quantities = selected_quantity_rows(qty)
    materiality_rows: list[dict[str, Any]] = []
    for target, d200_row in sorted(direct_overlap_targets.items()):
        materiality_rows.append(
            {
                "target": target,
                "masked_path_flag_share": flagged_share,
                "direct_no_exact_overlap_share": d200_row["d165_no_exact_candidate_overlap_share"],
                "direct_flag_overlap_share": d200_row["d160_flagged_overlap_share"],
                "selected_dates": d200_row["selected_dates"],
                "approximation_bound_status": "absent",
                "committee_implication": "headline extrema sit on OBC failure evidence; no harmless-error bound exists",
            }
        )

    for row in neighborhood_rows.values():
        materiality_rows.append(
            {
                "target": row["source_kind"],
                "masked_path_flag_share": flagged_share,
                "direct_no_exact_overlap_share": row.get("direct_d165_no_exact_rows", ""),
                "direct_flag_overlap_share": row.get("direct_d160_flagged_share", ""),
                "selected_dates": row.get("nonoverlap_dates", ""),
                "approximation_bound_status": "absent",
                "committee_implication": f"within-one-quarter share {row.get('within_one_quarter_share')} prevents a clean separation from OBC failure neighborhood",
            }
        )

    missing_bound_rows = [
        {
            "missing_row": "accepted_exact_obc_comparator",
            "why_needed": "separates true lower-bound regime path from fallback approximate path",
            "current_status": "absent",
        },
        {
            "missing_row": "quantitative_error_bound_for_headline_effects",
            "why_needed": "shows flagged-path approximation error is small relative to reported QE/CBL effects",
            "current_status": "absent",
        },
        {
            "missing_row": "date_local_error_bound_at_headline_extrema",
            "why_needed": "headline extrema are on or near no-exact-candidate dates",
            "current_status": "absent",
        },
        {
            "missing_row": "cross_solver_exact_or_accepted_comparator",
            "why_needed": "prevents pydsge fallback flags from being treated as an oracle",
            "current_status": "absent",
        },
    ]

    d217_verdict = d217.get("verdict", "")
    all_masked_flagged = masked_rows > 0 and flagged_rows == masked_rows
    agg_one_q_share = as_float(neighborhood_rows.get("aggregate_selected", {}).get("within_one_quarter_share", "nan"))
    draw_one_q_share = as_float(neighborhood_rows.get("draw_level_selected", {}).get("within_one_quarter_share", "nan"))
    d217_rejects = "REJECTED" in d217_verdict
    bound_present = False
    fail_bound = all_masked_flagged and agg_one_q_share == 1.0 and draw_one_q_share == 1.0 and d217_rejects and not bound_present

    if fail_bound:
        verdict = "D229_APPROXIMATION_ERROR_BOUND_ABSENT_BLOCKERS_REMAIN_OPEN"
        explanation = (
            "Existing OBC/counterfactual artifacts do not contain a defensible approximation-error bound. "
            "All official masked D199 paths are flagged, D200-D201 place headline extrema on or within one quarter of OBC no-exact-candidate neighborhoods, and D217 rejects approximation-standard promotion."
        )
        exit_code = 0
    else:
        verdict = "D229_INPUT_EVIDENCE_MISSING_OR_INCONSISTENT"
        explanation = "Saved OBC evidence does not match the expected D229 materiality pattern; inspect inputs before using this packet."
        exit_code = 1

    write_tsv(
        MATERIALITY_TSV,
        materiality_rows,
        [
            "target",
            "masked_path_flag_share",
            "direct_no_exact_overlap_share",
            "direct_flag_overlap_share",
            "selected_dates",
            "approximation_bound_status",
            "committee_implication",
        ],
    )
    write_tsv(MISSING_BOUND_TSV, missing_bound_rows, ["missing_row", "why_needed", "current_status"])

    qty_lines = []
    for row in selected_quantities[:8]:
        qty_lines.append(
            f"- `{row.get('component')}` target `{row.get('target')}`: mean max `{row.get('mean_max')}` at `{row.get('mean_max_date')}`, mean min `{row.get('mean_min')}` at `{row.get('mean_min_date')}`."
        )

    COMMITTEE_PACKET.write_text(
        "# Committee OBC Approximation-Error Bound Infeasibility Packet\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "The point is not that the regenerated quantities are useless. The point is that they are not yet structurally interpretable as headline QE/CBL effect sizes. The current evidence places the headline dates on the lower-bound failure neighborhood and supplies no numerical bound showing that the fallback approximation error is harmless.\n\n"
        "## Quantitative Materiality\n\n"
        f"- Official masked D199 paths flagged: `{flagged_rows}/{masked_rows}`.\n"
        f"- Aggregate selected headline dates within one quarter of the failure neighborhood: `{neighborhood_rows.get('aggregate_selected', {}).get('within_one_quarter_rows')}/{neighborhood_rows.get('aggregate_selected', {}).get('rows')}`.\n"
        f"- Draw-level selected headline dates within one quarter of the failure neighborhood: `{neighborhood_rows.get('draw_level_selected', {}).get('within_one_quarter_rows')}/{neighborhood_rows.get('draw_level_selected', {}).get('rows')}`.\n"
        f"- D217 verdict: `{d217_verdict}`.\n\n"
        "## Regenerated Quantity Context\n\n"
        + "\n".join(qty_lines)
        + "\n\n## Missing Rows For Future Acceptance\n\n"
        + "\n".join(f"- `{row['missing_row']}`: {row['why_needed']}." for row in missing_bound_rows)
        + "\n",
        encoding="utf-8",
    )

    PHASE_RESULT.write_text(
        "# D229 Phase Result: OBC Approximation-Error Bound Infeasibility Packet\n\n"
        f"Verdict: `{verdict}`\n\n{explanation}\n\n"
        "D229 runs no new simulations and makes no final structural counterfactual claim.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D229 Gap Ledger Update\n\n"
        "Full-path exact OBC comparator, official QE/CBL structural effect-size validation, and independent end-to-end regeneration remain open.\n\n"
        f"D229 verdict: `{verdict}`.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "# Senior PI Readout D229\n\n"
        f"D229 verdict: `{verdict}`.\n\n{explanation}\n\n"
        "Next meaningful node: build an exact/timing-aware OBC comparator or a genuine quantitative error-bound protocol; do not repeat mechanics-only regeneration.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D229 Node 001: OBC Approximation-Error Bound\n\n"
        "Hypothesis: existing D199-D217 artifacts contain enough quantitative materiality evidence to accept or reject an approximation-error bound.\n\n"
        f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )

    result.update(
        {
            "verdict": verdict,
            "verdict_explanation": explanation,
            "all_official_masked_paths_flagged": all_masked_flagged,
            "masked_flagged_rows": flagged_rows,
            "masked_rows": masked_rows,
            "aggregate_selected_within_one_quarter_share": agg_one_q_share,
            "draw_level_selected_within_one_quarter_share": draw_one_q_share,
            "d217_verdict": d217_verdict,
            "artifacts": {
                "committee_packet": rel(COMMITTEE_PACKET),
                "materiality_matrix": rel(MATERIALITY_TSV),
                "missing_bound_rows": rel(MISSING_BOUND_TSV),
                "phase_result": rel(PHASE_RESULT),
                "gap_ledger": rel(GAP_LEDGER),
                "senior_readout": rel(SENIOR_READOUT),
                "node_card": rel(NODE_CARD),
            },
            "hashes": {
                "d199_quantity_sha256": sha256(D199_QTY),
                "d199_flags_sha256": sha256(D199_FLAGS),
                "d200_summary_sha256": sha256(D200_SUMMARY),
                "d201_summary_sha256": sha256(D201_SUMMARY),
                "d217_result_sha256": sha256(D217_RESULT),
            },
        }
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
