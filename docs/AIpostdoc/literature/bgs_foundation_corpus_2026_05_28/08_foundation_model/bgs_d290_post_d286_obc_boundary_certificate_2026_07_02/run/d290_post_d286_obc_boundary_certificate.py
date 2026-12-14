#!/usr/bin/env python3
"""Post-D286 OBC boundary certificate.

This script does not run new extraction or counterfactual simulations. It
aggregates prior OBC boundary evidence and the D286 fresh active-lambda OBC
gate into a current committee decision matrix.
"""

from __future__ import annotations

import csv
import hashlib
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

D217_RESULT = FOUNDATION / "bgs_d217_obc_accepted_approximation_standard_gate_2026_06_29/run/d217_obc_accepted_approximation_standard_gate_result.json"
D217_MATRIX = FOUNDATION / "bgs_d217_obc_accepted_approximation_standard_gate_2026_06_29/run/d217_approximation_standard_decision_matrix.tsv"
D229_RESULT = FOUNDATION / "bgs_d229_obc_approximation_error_bound_infeasibility_packet_2026_06_30/run/d229_obc_approximation_error_bound_infeasibility_packet_result.json"
D263_CERT = FOUNDATION / "bgs_d263_obc_approximation_nonacceptance_certificate_2026_06_30/committee_obc_approximation_nonacceptance_certificate.md"
D286_RESULT = FOUNDATION / "bgs_d286_active_lambda_fresh_extraction_obc_gate_2026_07_01/run/d286_active_lambda_fresh_extraction_obc_gate_result.json"
D286_SUMMARY = FOUNDATION / "bgs_d286_active_lambda_fresh_extraction_obc_gate_2026_07_01/run/d286_fresh_extraction_obc_summary.tsv"
D286_EVENTS = FOUNDATION / "bgs_d286_active_lambda_fresh_extraction_obc_gate_2026_07_01/run/d286_fresh_extraction_obc_events.tsv"

PLAN = ROOT / "docs/plans/bgs_d290_post_d286_obc_boundary_certificate_plan_2026_07_02.md"
RESULT_JSON = RUN / "d290_post_d286_obc_boundary_certificate_result.json"
DECISION_TSV = RUN / "d290_obc_boundary_decision_matrix.tsv"
REOPENING_TSV = RUN / "d290_obc_reopening_conditions.tsv"
MANIFEST_TSV = RUN / "d290_artifact_manifest.tsv"
CERT_MD = PKG / "committee_obc_boundary_certificate_post_d286.md"
PHASE_RESULT = PKG / "d290_phase_result.md"
GAP_LEDGER = PKG / "d290_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d290.md"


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


def read_json(path: Path) -> dict[str, Any]:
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


def required_inputs() -> list[Path]:
    return [D217_RESULT, D217_MATRIX, D229_RESULT, D263_CERT, D286_RESULT, D286_SUMMARY, D286_EVENTS, PLAN]


def summarize() -> dict[str, Any]:
    missing = [rel(path) for path in required_inputs() if not path.exists()]
    if missing:
        return {"missing_inputs": missing}

    d217 = read_json(D217_RESULT)
    d229 = read_json(D229_RESULT)
    d286 = read_json(D286_RESULT)
    d286_summary = read_tsv(D286_SUMMARY)
    d286_events = read_tsv(D286_EVENTS)

    official_summary = [row for row in d286_summary if row.get("mask", "").startswith("official_")]
    strongest_official = [row for row in official_summary if row.get("horizon") == "stronger_l6_k64"]
    source_official = [row for row in official_summary if row.get("horizon") == "source_default_l3_k16"]

    def int_sum(rows: list[dict[str, str]], key: str) -> int:
        total = 0
        for row in rows:
            try:
                total += int(float(row.get(key, 0)))
            except ValueError:
                pass
        return total

    material_events = [
        row for row in d286_events
        if row.get("tolerance_bucket") == "material_gt_0p25"
        and row.get("mask", "").startswith("official_")
    ]

    return {
        "missing_inputs": [],
        "d217_verdict": d217.get("verdict"),
        "d229_verdict": d229.get("verdict"),
        "d263_certificate_sha256": sha256(D263_CERT),
        "d286_verdict": d286.get("verdict"),
        "d286_point_count": d286.get("point_count"),
        "d286_extraction_pass_count": d286.get("extraction_pass_count"),
        "d286_official_masked_rows_flagged_at_strongest": d286.get("official_masked_rows_flagged_at_strongest"),
        "d286_official_zero_exact_events_at_strongest": d286.get("official_zero_exact_events_at_strongest"),
        "d286_max_source_vs_stronger_plot_variable_delta": d286.get("max_source_vs_stronger_plot_variable_delta"),
        "d286_official_source_default_rows": len(source_official),
        "d286_official_source_default_flag_events": int_sum(source_official, "flag_event_count"),
        "d286_official_source_default_zero_exact_events": int_sum(source_official, "zero_exact_candidate_flag_count"),
        "d286_official_stronger_rows": len(strongest_official),
        "d286_official_stronger_flag_events": int_sum(strongest_official, "flag_event_count"),
        "d286_official_stronger_zero_exact_events": int_sum(strongest_official, "zero_exact_candidate_flag_count"),
        "d286_official_material_events": len(material_events),
        "d229_all_official_masked_paths_flagged": d229.get("all_official_masked_paths_flagged"),
        "d229_masked_flagged_rows": d229.get("masked_flagged_rows"),
        "d229_masked_rows": d229.get("masked_rows"),
        "d229_aggregate_selected_within_one_quarter_share": d229.get("aggregate_selected_within_one_quarter_share"),
        "d229_draw_level_selected_within_one_quarter_share": d229.get("draw_level_selected_within_one_quarter_share"),
    }


def decision_rows(summary: dict[str, Any]) -> list[dict[str, Any]]:
    exact_gate_pass = summary["d286_official_zero_exact_events_at_strongest"] == 0
    approximation_gate_pass = False
    rows = [
        {
            "gate": "exact official-mask OBC path after fresh active-lambda extraction",
            "status": "pass" if exact_gate_pass else "fail",
            "evidence": (
                f"D286 verdict {summary['d286_verdict']}; official stronger-horizon "
                f"zero-exact events {summary['d286_official_zero_exact_events_at_strongest']}; "
                f"flagged rows {summary['d286_official_masked_rows_flagged_at_strongest']}"
            ),
            "committee_conclusion": "exact gate accepted" if exact_gate_pass else "exact OBC gate remains blocked",
        },
        {
            "gate": "accepted approximation-error bound for headline effects",
            "status": "fail",
            "evidence": (
                f"D229 verdict {summary['d229_verdict']}; D217 verdict {summary['d217_verdict']}; "
                "no accepted quantitative bound maps fallback error into headline effects"
            ),
            "committee_conclusion": "accepted approximation standard remains blocked",
        },
        {
            "gate": "fresh active-lambda caveat removed",
            "status": "pass",
            "evidence": (
                f"D286 ran {summary['d286_point_count']} selected points with "
                f"{summary['d286_extraction_pass_count']} extraction pass and still blocked exact OBC"
            ),
            "committee_conclusion": "the old caveat is removed; the remaining blocker is substantive, not merely stale extraction",
        },
        {
            "gate": "headline effect-size materiality harmlessness",
            "status": "fail",
            "evidence": (
                f"D229 selected headline dates within one quarter shares: aggregate "
                f"{summary['d229_aggregate_selected_within_one_quarter_share']}, draw-level "
                f"{summary['d229_draw_level_selected_within_one_quarter_share']}; "
                f"D286 material official events {summary['d286_official_material_events']}"
            ),
            "committee_conclusion": "flags cannot be treated as harmless metadata",
        },
        {
            "gate": "stored-output/runtime counterfactual replay",
            "status": "pass",
            "evidence": "D263 preserves the narrower author-output/runtime lane",
            "committee_conclusion": "stored-output replay remains useful but cannot be promoted to structural OBC effect-size validation",
        },
    ]
    rows.append(
        {
            "gate": "post-D286 OBC boundary",
            "status": "pass" if exact_gate_pass or approximation_gate_pass else "fail",
            "evidence": "No exact gate or accepted approximation gate passes after D286.",
            "committee_conclusion": "keep OBC blocker active with reopening conditions",
        }
    )
    return rows


def reopening_rows() -> list[dict[str, Any]]:
    return [
        {
            "condition_id": "R1",
            "condition": "accepted pydsge-internal exact replay",
            "required_evidence": "official masks rerun with zero no-exact-candidate official events and finite accepted paths on the selected surface",
            "current_status": "not met after D286",
        },
        {
            "condition_id": "R2",
            "condition": "timing-aware Dynare/OccBin or equivalent comparator",
            "required_evidence": "independent comparator implements official masks, maps headline quantities, and passes exactness checks",
            "current_status": "not available",
        },
        {
            "condition_id": "R3",
            "condition": "quantitative approximation-error bound",
            "required_evidence": "bound shows fallback-path error is small relative to QE/CBL headline effects at selected dates",
            "current_status": "not available after D229/D263/D286",
        },
        {
            "condition_id": "R4",
            "condition": "source-backed corrected official mask object",
            "required_evidence": "paper/code correction identifies a different official object, followed by exactness and effect-size rerun",
            "current_status": "not available",
        },
    ]


def write_markdown(summary: dict[str, Any], decisions: list[dict[str, Any]], reopenings: list[dict[str, Any]], verdict: str) -> None:
    cert = f"""# Committee OBC Boundary Certificate After D286

Date: 2026-07-02

## Certificate Verdict

```text
{verdict}
```

D290 updates the earlier D263 OBC nonacceptance certificate with the D286 fresh
active-lambda extraction evidence. The certificate still rejects promotion of
the official-mask QE/CBL counterfactuals to exact structural OBC effect-size
evidence or accepted approximation evidence.

This is a claim-boundary certificate, not a paper-error verdict.

## Current Evidence

- D217 accepted-approximation gate: `{summary['d217_verdict']}`.
- D229 approximation-error-bound packet: `{summary['d229_verdict']}`.
- D286 fresh active-lambda OBC gate: `{summary['d286_verdict']}`.
- D286 selected points: `{summary['d286_point_count']}`.
- D286 extraction passes: `{summary['d286_extraction_pass_count']}`.
- D286 strongest-horizon official flagged rows: `{summary['d286_official_masked_rows_flagged_at_strongest']}`.
- D286 strongest-horizon official zero-exact events: `{summary['d286_official_zero_exact_events_at_strongest']}`.
- D286 maximum source-versus-stronger plotted-path delta: `{summary['d286_max_source_vs_stronger_plot_variable_delta']}`.
- D229 official masked flagged rows: `{summary['d229_masked_flagged_rows']}/{summary['d229_masked_rows']}`.
- D229 headline-neighborhood shares: aggregate `{summary['d229_aggregate_selected_within_one_quarter_share']}`, draw-level `{summary['d229_draw_level_selected_within_one_quarter_share']}`.

## Interpretation

The fresh active-lambda extraction route removes the old stale-extraction
caveat, but it does not rescue the official masks. The selected active-lambda
surface still has positive zero-exact event counts under the official masks,
and the prior approximation-standard evidence still lacks a quantitative error
bound. Therefore finite author-output replay and finite mechanical
counterfactual paths remain useful runtime evidence, but they cannot be
promoted to structural lower-bound effect-size validation.

## Reopening Conditions

1. An accepted pydsge-internal exact replay of the official masks with zero
   no-exact-candidate official events.
2. A timing-aware Dynare/OccBin or equivalent comparator for the official
   masks and headline quantities.
3. A quantitative approximation-error bound for the headline QE/CBL effects.
4. A source-backed corrected official mask object followed by exactness and
   effect-size reruns.

Absent one of these, the final report should keep the official-mask
counterfactuals in a stored-output/runtime or approximation-only lane.
"""
    CERT_MD.write_text(cert, encoding="utf-8")

    phase = f"""# D290 Phase Result: Post-D286 OBC Boundary Certificate

Date: 2026-07-02

Verdict: `{verdict}`

D290 aggregates D217, D229, D263, and D286. It runs no new extraction,
counterfactual simulation, or posterior sampling.

The post-D286 OBC gate remains blocked because D286 fresh active-lambda
extraction still reports `{summary['d286_official_zero_exact_events_at_strongest']}`
strongest-horizon official zero-exact events, and no accepted approximation
error bound exists.
"""
    PHASE_RESULT.write_text(phase, encoding="utf-8")

    ledger = f"""# D290 Gap Ledger Update

| gap | D290 status | next action |
| --- | --- | --- |
| exact OBC official-mask validation | blocked after D286 | build accepted exact comparator or corrected object |
| accepted approximation-error standard | blocked after D229/D263/D286 | supply quantitative error bound for headline effects |
| structural QE/CBL effect-size validation | blocked | keep stored-output/runtime lane separate from structural validation |

Verdict: `{verdict}`.
"""
    GAP_LEDGER.write_text(ledger, encoding="utf-8")

    readout = f"""# Senior-PI Readout: D290

D290 says the OBC blocker is now a real scientific boundary, not just an
unfinished debugging branch. D286 removed the main fresh-extraction caveat by
running the active-lambda selected surface directly, but the official masks
still do not pass exact OBC validation.

The report can still use the author-output counterfactuals as stored-output
or runtime evidence. It cannot call the QE/CBL effect sizes independently
validated structural lower-bound effects unless one of the reopening
conditions is met: accepted exact replay, timing-aware independent comparator,
quantitative approximation-error bound, or source-backed corrected official
mask object.
"""
    SENIOR_READOUT.write_text(readout, encoding="utf-8")


def main() -> int:
    start = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    summary = summarize()
    if summary.get("missing_inputs"):
        result = {
            "verdict": "D290_POST_D286_OBC_BOUNDARY_CERTIFICATE_BLOCKED_BY_MISSING_EVIDENCE",
            "missing_inputs": summary["missing_inputs"],
            "wall_time_seconds": time.time() - start,
        }
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True))
        return 1

    decisions = decision_rows(summary)
    reopenings = reopening_rows()
    verdict = "D290_POST_D286_OBC_BOUNDARY_CERTIFICATE_REJECTS_GATE"
    if decisions[-1]["status"] == "pass":
        verdict = "D290_POST_D286_OBC_BOUNDARY_CERTIFICATE_ACCEPTS_GATE"

    write_tsv(DECISION_TSV, decisions, ["gate", "status", "evidence", "committee_conclusion"])
    write_tsv(REOPENING_TSV, reopenings, ["condition_id", "condition", "required_evidence", "current_status"])
    write_markdown(summary, decisions, reopenings, verdict)

    manifest_rows = []
    for artifact, path in [
        ("decision_matrix", DECISION_TSV),
        ("reopening_conditions", REOPENING_TSV),
        ("certificate", CERT_MD),
        ("phase_result", PHASE_RESULT),
        ("gap_ledger", GAP_LEDGER),
        ("senior_readout", SENIOR_READOUT),
    ]:
        manifest_rows.append({"artifact": artifact, "path": rel(path), "sha256": sha256(path)})
    write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "path", "sha256"])

    result = {
        "verdict": verdict,
        "git_commit": git_commit(),
        "python": sys.executable,
        "platform": platform.platform(),
        "wall_time_seconds": time.time() - start,
        "plan": rel(PLAN),
        "summary": summary,
        "artifacts": {row["artifact"]: row["path"] for row in manifest_rows},
        "nonclaims": [
            "no_new_runtime_evidence",
            "no_paper_error_claim",
            "no_final_bgs_truth",
            "no_structural_effect_size_validation",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
