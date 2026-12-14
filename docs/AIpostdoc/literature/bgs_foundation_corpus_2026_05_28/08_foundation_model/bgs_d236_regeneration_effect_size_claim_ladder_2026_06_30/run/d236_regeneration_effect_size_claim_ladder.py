#!/usr/bin/env python3
"""D236 regeneration/effect-size claim ladder from saved evidence."""

from __future__ import annotations

import csv
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path


REPO = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
PLAN = REPO / "docs/plans/bgs_d236_regeneration_effect_size_claim_ladder_plan_2026_06_30.md"
FOUNDATION = REPO / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

INPUTS = {
    "d199_phase": FOUNDATION / "bgs_d199_independent_counterfactual_quantity_regeneration_2026_06_29/d199_phase_result.md",
    "d199_summary": FOUNDATION / "bgs_d199_independent_counterfactual_quantity_regeneration_2026_06_29/run/d199_independent_quantity_summary.tsv",
    "d199_comparison": FOUNDATION / "bgs_d199_independent_counterfactual_quantity_regeneration_2026_06_29/run/d199_d140_comparison.tsv",
    "d199_veto": FOUNDATION / "bgs_d199_independent_counterfactual_quantity_regeneration_2026_06_29/run/d199_obc_flag_veto_ledger.tsv",
    "d200_overlap": FOUNDATION / "bgs_d200_d199_effect_extrema_obc_veto_overlap_2026_06_29/run/d200_effect_extrema_obc_overlap_summary.tsv",
    "d201_neighborhood": FOUNDATION / "bgs_d201_d199_headline_extrema_neighborhood_localizer_2026_06_29/run/d201_headline_extrema_neighborhood_summary.tsv",
    "d217_phase": FOUNDATION / "bgs_d217_obc_accepted_approximation_standard_gate_2026_06_29/d217_phase_result.md",
    "d229_materiality": FOUNDATION / "bgs_d229_obc_approximation_error_bound_infeasibility_packet_2026_06_30/run/d229_obc_materiality_matrix.tsv",
    "d233_phase": FOUNDATION / "bgs_d233_dynare_occbin_comparator_feasibility_and_boundary_2026_06_30/d233_phase_result.md",
}


def rel(path: Path) -> str:
    return str(path.relative_to(REPO))


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, delimiter="\t", fieldnames=fields)
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fields})


def git_commit() -> str:
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO, text=True).strip()
    except Exception:
        return "UNKNOWN"


def main() -> int:
    RUN.mkdir(parents=True, exist_ok=True)
    now = datetime.now(timezone.utc).isoformat()
    missing = [f"{name}: {path}" for name, path in INPUTS.items() if not path.exists()]
    if not PLAN.exists():
        missing.append(f"plan: {PLAN}")
    if missing:
        verdict = "D236_INPUT_EVIDENCE_MISSING_OR_INCONSISTENT"
        (RUN / "d236_regeneration_effect_size_claim_ladder_result.json").write_text(
            json.dumps({"verdict": verdict, "missing": missing, "timestamp_utc": now}, indent=2) + "\n",
            encoding="utf-8",
        )
        return 2

    comparison = read_tsv(INPUTS["d199_comparison"])
    veto = read_tsv(INPUTS["d199_veto"])
    overlap = read_tsv(INPUTS["d200_overlap"])
    neighborhood = read_tsv(INPUTS["d201_neighborhood"])
    materiality = read_tsv(INPUTS["d229_materiality"])

    official_rows = [r for r in veto if r.get("mask", "").startswith("official_")]
    flagged_official = [r for r in official_rows if r.get("flag_sum") not in {"", "0", "0.0"}]
    d201_aggregate = next((r for r in neighborhood if r.get("source_kind") == "aggregate_selected"), {})
    d201_draw = next((r for r in neighborhood if r.get("source_kind") == "draw_level_selected"), {})
    missing_bounds = [r for r in materiality if r.get("approximation_bound_status") == "absent"]

    ladder = [
        {
            "claim_rung": "stored author-output replay",
            "status": "pass_with_limits",
            "evidence": "public stored output path reproduces the reported headline table in prior report sections",
            "allowed_claim": "the public author-output object can reproduce the headline numbers",
            "forbidden_claim": "independent structural regeneration or paper-error verdict",
        },
        {
            "claim_rung": "independent mechanical quantity regeneration",
            "status": "pass_mechanical_only",
            "evidence": f"D199 computes fresh headline-style quantities; {len(flagged_official)}/{len(official_rows)} official mask rows are OBC-flagged",
            "allowed_claim": "fresh finite quantities can be computed from extracted B16 paths and official masks",
            "forbidden_claim": "these quantities are validated structural QE/CBL effects",
        },
        {
            "claim_rung": "same headline value replication from fresh pipeline",
            "status": "fail_or_not_target",
            "evidence": "; ".join(
                f"{r.get('target')}: D199 {r.get('d199_selected_value')} at {r.get('d199_selected_date')} vs stored {r.get('d140_author_output_value')}"
                for r in comparison
            ),
            "allowed_claim": "fresh pipeline is a diagnostic and scale/sign comparison",
            "forbidden_claim": "fresh pipeline reproduces the stored headline values exactly",
        },
        {
            "claim_rung": "exact OBC validation for official masks",
            "status": "fail_open",
            "evidence": "D174/D233: official-mask flag events have zero exact candidates; no existing Dynare/OccBin official-mask comparator",
            "allowed_claim": "official masks remain exact-validation blocked under current evidence",
            "forbidden_claim": "official masks are accepted exact structural lower-bound paths",
        },
        {
            "claim_rung": "accepted approximation standard",
            "status": "rejected_current_evidence",
            "evidence": f"D229 missing bounds {len(missing_bounds)}/{len(materiality)}; D201 within-one-quarter aggregate {d201_aggregate.get('within_one_quarter_share')}, draw-level {d201_draw.get('within_one_quarter_share')}",
            "allowed_claim": "no accepted harmless-error bound exists for headline dates",
            "forbidden_claim": "OBC flags are harmless metadata",
        },
        {
            "claim_rung": "structural QE/CBL effect-size validation",
            "status": "open_blocked",
            "evidence": "requires exact OBC validation or accepted approximation standard; neither exists",
            "allowed_claim": "effect sizes are approximation-only/nonvalidated in current reconstruction",
            "forbidden_claim": "independently validated structural QE/CBL effects",
        },
        {
            "claim_rung": "committee-grade end-to-end counterfactual regeneration",
            "status": "open",
            "evidence": "requires fresh route plus accepted structural validation and preserved input mapping",
            "allowed_claim": "mechanical route is partially available and useful for inspection",
            "forbidden_claim": "committee-ready regeneration is complete",
        },
    ]
    write_tsv(
        RUN / "d236_counterfactual_claim_ladder.tsv",
        ladder,
        ["claim_rung", "status", "evidence", "allowed_claim", "forbidden_claim"],
    )

    comparison_plain = []
    for row in comparison:
        comparison_plain.append(
            {
                "target": row.get("target"),
                "stored_author_output_value": row.get("d140_author_output_value"),
                "fresh_pipeline_selected_value": row.get("d199_selected_value"),
                "fresh_pipeline_selected_date": row.get("d199_selected_date"),
                "difference": row.get("difference_d199_minus_d140"),
                "interpretation": "diagnostic only because OBC flags veto structural claim",
            }
        )
    write_tsv(
        RUN / "d236_stored_vs_fresh_headline_diagnostic.tsv",
        comparison_plain,
        ["target", "stored_author_output_value", "fresh_pipeline_selected_value", "fresh_pipeline_selected_date", "difference", "interpretation"],
    )

    blocker = [
        {
            "blocker": "independent regeneration",
            "status_after_d236": "mechanical partial/open",
            "reason": f"D199 computes fresh quantities, but {len(flagged_official)}/{len(official_rows)} official mask rows are flagged and fresh headline values differ from stored values",
            "next_needed": "single preserved pipeline tied to accepted OBC regime or approximation contract",
        },
        {
            "blocker": "official structural effect-size validation",
            "status_after_d236": "open",
            "reason": "headline dates sit on or near OBC no-exact-candidate neighborhoods and no error bound exists",
            "next_needed": "exact comparator or numerical approximation-error bound at headline dates",
        },
        {
            "blocker": "exact OBC comparator",
            "status_after_d236": "open",
            "reason": "D233 finds no existing Dynare/OccBin official-mask comparator",
            "next_needed": "build timing-aware official-mask comparator or keep approximation-only boundary",
        },
    ]
    write_tsv(RUN / "d236_regeneration_blocker_update.tsv", blocker, ["blocker", "status_after_d236", "reason", "next_needed"])

    verdict = "D236_REGENERATION_EFFECT_SIZE_CLAIM_LADDER_RECORDED"
    memo = f"""# Regeneration And Effect-Size Claim Ladder

Verdict: `{verdict}`

The counterfactual evidence has three different layers that must not be
confused.

First, the public author-output object can reproduce the reported headline
numbers. That is a stored-output replay claim.

Second, D199 can compute fresh headline-style quantities from extracted B16
paths and the official masks without reading the stored public result
dictionary. That is an independent mechanical regeneration claim. It is real
progress, but it is not structural validation: {len(flagged_official)} of
{len(official_rows)} official mask rows are OBC-flagged.

Third, structural QE/CBL effect-size validation would require either an exact
lower-bound comparator for the official masks or an accepted approximation
standard. The current evidence has neither. D201 places the selected headline
dates on or within one quarter of the OBC failure neighborhood, and D229 finds
no accepted approximation-error bound.

Therefore the report should say: stored output replay passes; mechanical fresh
regeneration exists with flags; structural effect-size validation remains
open. It should not say that the QE/CBL effects have been independently
validated as structural effects.
"""
    (PKG / "committee_regeneration_effect_size_claim_ladder.md").write_text(memo, encoding="utf-8")

    phase = f"""# D236 Phase Result: Regeneration And Effect-Size Claim Ladder

Verdict: `{verdict}`

D236 records the counterfactual claim ladder. Author-output replay is
supported as stored-output reproduction. Independent D199 regeneration is
supported only as mechanical finite quantity generation: {len(flagged_official)}
of {len(official_rows)} official mask rows are OBC-flagged. Same-headline
fresh replication is not established, and the fresh values differ materially
from stored headline values. Exact OBC validation and accepted approximation
standard remain open/failed under D217/D229/D233 evidence.

Committee-submission implication: independent regeneration and official
structural effect-size validation remain blockers. The final report should use
three claim classes: stored-output replay, mechanical fresh regeneration with
OBC flags, and unvalidated structural effect sizes.
"""
    (PKG / "d236_phase_result.md").write_text(phase, encoding="utf-8")

    result = {
        "verdict": verdict,
        "timestamp_utc": now,
        "git_commit": git_commit(),
        "official_mask_rows": len(official_rows),
        "flagged_official_mask_rows": len(flagged_official),
        "aggregate_within_one_quarter_share": d201_aggregate.get("within_one_quarter_share"),
        "draw_level_within_one_quarter_share": d201_draw.get("within_one_quarter_share"),
        "missing_approximation_bound_rows": len(missing_bounds),
        "outputs": [
            rel(RUN / "d236_counterfactual_claim_ladder.tsv"),
            rel(RUN / "d236_stored_vs_fresh_headline_diagnostic.tsv"),
            rel(RUN / "d236_regeneration_blocker_update.tsv"),
            rel(PKG / "committee_regeneration_effect_size_claim_ladder.md"),
            rel(PKG / "d236_phase_result.md"),
        ],
    }
    (RUN / "d236_regeneration_effect_size_claim_ladder_result.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    manifest = {
        "phase": "D236",
        "verdict": verdict,
        "timestamp_utc": now,
        "git_commit": git_commit(),
        "plan": rel(PLAN),
        "inputs": {name: {"path": rel(path), "sha256": sha256(path)} for name, path in INPUTS.items()},
        "outputs": result["outputs"],
    }
    (RUN / "d236_run_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
