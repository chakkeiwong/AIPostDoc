#!/usr/bin/env python3
"""D233 Dynare/OccBin comparator feasibility and boundary packet."""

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
PLAN = REPO / "docs/plans/bgs_d233_dynare_occbin_comparator_feasibility_and_boundary_plan_2026_06_30.md"
FOUNDATION = REPO / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"


INPUTS = {
    "d7b_close": FOUNDATION / "bgs_cand_l64a_l68a_eq8a_d7b_obc_zlb_semantics_solver_smoke_plan_2026_06_18/d7b_close_record.md",
    "d8_result": FOUNDATION / "bgs_cand_l64a_l68a_eq8a_d8_tiny_dynare_occbin_solver_smoke_2026_06_18/d8_solver_smoke_result.md",
    "d9_result": FOUNDATION / "bgs_cand_l64a_l68a_eq8a_d9_occbin_shock_sequence_injection_repair_2026_06_18/d9_shock_sequence_repair_result.md",
    "d21_result": FOUNDATION / "bgs_d21_targeted_lambdak_qe_cbl_mechanism_diagnostic_2026_06_18/d21_result.md",
    "d21_mechanism": FOUNDATION / "bgs_d21_targeted_lambdak_qe_cbl_mechanism_diagnostic_2026_06_18/run/mechanism_group_summary.tsv",
    "d174_phase": FOUNDATION / "bgs_d174_full_path_obc_exactness_ledger_2026_06_29/d174_phase_result.md",
    "d174_gate": FOUNDATION / "bgs_d174_full_path_obc_exactness_ledger_2026_06_29/run/d174_full_path_obc_gate_matrix.tsv",
    "d174_next": FOUNDATION / "bgs_d174_full_path_obc_exactness_ledger_2026_06_29/run/d174_next_effect_size_gate_status.tsv",
    "d199_phase": FOUNDATION / "bgs_d199_independent_counterfactual_quantity_regeneration_2026_06_29/d199_phase_result.md",
    "d199_veto": FOUNDATION / "bgs_d199_independent_counterfactual_quantity_regeneration_2026_06_29/run/d199_obc_flag_veto_ledger.tsv",
    "d217_phase": FOUNDATION / "bgs_d217_obc_accepted_approximation_standard_gate_2026_06_29/d217_phase_result.md",
    "d229_packet": FOUNDATION / "bgs_d229_obc_approximation_error_bound_infeasibility_packet_2026_06_30/committee_obc_approximation_error_bound_infeasibility_packet.md",
    "d229_materiality": FOUNDATION / "bgs_d229_obc_approximation_error_bound_infeasibility_packet_2026_06_30/run/d229_obc_materiality_matrix.tsv",
}


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, delimiter="\t", fieldnames=fields)
        writer.writeheader()
        for row in rows:
            writer.writerow({key: row.get(key, "") for key in fields})


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def git_commit() -> str:
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO, text=True).strip()
    except Exception:
        return "UNKNOWN"


def require_inputs() -> list[str]:
    missing = []
    for name, path in INPUTS.items():
        if not path.exists():
            missing.append(f"{name}: {path}")
    if not PLAN.exists():
        missing.append(f"plan: {PLAN}")
    return missing


def main() -> int:
    RUN.mkdir(parents=True, exist_ok=True)
    missing = require_inputs()
    now = datetime.now(timezone.utc).isoformat()
    if missing:
        verdict = "D233_INPUT_EVIDENCE_MISSING_OR_INCONSISTENT"
        result = {"verdict": verdict, "missing": missing, "timestamp_utc": now}
        (RUN / "d233_dynare_occbin_comparator_feasibility_and_boundary_result.json").write_text(
            json.dumps(result, indent=2) + "\n", encoding="utf-8"
        )
        return 2

    d8 = read_text(INPUTS["d8_result"])
    d9 = read_text(INPUTS["d9_result"])
    d21 = read_text(INPUTS["d21_result"])
    d174_gate = read_tsv(INPUTS["d174_gate"])
    d174_next = read_tsv(INPUTS["d174_next"])
    d199_veto = read_tsv(INPUTS["d199_veto"])
    d21_mechanism = read_tsv(INPUTS["d21_mechanism"])
    d229_materiality = read_tsv(INPUTS["d229_materiality"])

    official_mask_rows = [r for r in d199_veto if r.get("mask", "").startswith("official_")]
    flagged_official = [r for r in official_mask_rows if r.get("flag_sum") not in {"", "0", "0.0"}]
    baseline_rows = [r for r in d199_veto if r.get("mask") == "baseline"]
    d21_binding_counts = [int(float(r["binding_counts"])) for r in d21_mechanism if r.get("binding_counts")]
    d174_official_row = next(
        (r for r in d174_gate if r.get("gate") == "official_mask_flag_events_exact_candidate"),
        {},
    )
    d174_full_path_row = next(
        (r for r in d174_gate if r.get("gate") == "flag_events_exact_candidate"),
        {},
    )
    materiality_absent = [
        r for r in d229_materiality if r.get("approximation_bound_status") == "absent"
    ]

    assets = [
        {
            "asset": "D7b semantics audit",
            "existing_capability": "bind/relax inequality and lower-bound unit arithmetic are coherent",
            "evidence": "x_bar = elb_level - conster; bind rn < x_bar; relax rn >= x_bar",
            "committee_use": "method setup witness",
            "why_not_official_comparator": "no solver run, no official mask, no timing-aware path comparison",
        },
        {
            "asset": "D8 Dynare/OccBin solver smoke",
            "existing_capability": "Dynare preprocessor and OccBin solver can run after same-name regime-row repair",
            "evidence": "solver exit 0, generated occbin_difference.m, zero-shock path",
            "committee_use": "runtime feasibility witness",
            "why_not_official_comparator": "no binding regime and no official mask; D8 explicitly records shock injection failure",
        },
        {
            "asset": "D9 shock-sequence injection repair",
            "existing_capability": "isolated Dynare OccBin adapter receives intended e_r shock and binds under artificial shock",
            "evidence": "e_r=-2 produces three clamped observations in the diagnostic path",
            "committee_use": "OccBin interface witness",
            "why_not_official_comparator": "uses artificial diagnostic shock, not the BGS official cumulative masks or extracted historical shocks",
        },
        {
            "asset": "D21 targeted QE/CBL mechanism diagnostic",
            "existing_capability": "64 QE/CBL/lambda-k mechanism-shock Dynare OccBin runs extract successfully",
            "evidence": f"effective 64/64 exits, binding_count max {max(d21_binding_counts) if d21_binding_counts else 'NA'}",
            "committee_use": "mechanism-signature witness",
            "why_not_official_comparator": "all mechanism shocks are nonbinding, so D21 is not a lower-bound policy comparator",
        },
    ]
    write_tsv(
        RUN / "d233_existing_occbin_asset_classification.tsv",
        assets,
        ["asset", "existing_capability", "evidence", "committee_use", "why_not_official_comparator"],
    )

    requirements = [
        {
            "requirement": "same candidate surface as current surface of record",
            "status": "partial",
            "evidence": "D8/D9/D21 use earlier candidate adapters; D174/D199 use later B16 official-mask evidence",
            "committee_implication": "a comparator must be rebuilt or aligned to the current surface before effect-size validation",
        },
        {
            "requirement": "official cumulative-mask or equivalent event payload",
            "status": "fail",
            "evidence": "D8/D9 use diagnostic shocks; D21 uses small mechanism shocks; D199 official masks are pydsge-regenerated and flagged",
            "committee_implication": "existing Dynare OccBin outputs do not compare the official masks",
        },
        {
            "requirement": "timing-aware binding/relaxation path",
            "status": "partial",
            "evidence": "D9 proves timing works under artificial e_r shock; D174/D165/D167 support pydsge q-vector timing for failure evidence",
            "committee_implication": "timing machinery exists as diagnostics, but not as an accepted official-mask comparator",
        },
        {
            "requirement": "accepted exact regime candidate for official masks",
            "status": "fail",
            "evidence": d174_official_row.get("evidence", "official-mask exact-candidate evidence missing"),
            "committee_implication": "the exact-OBC validation blocker remains open",
        },
        {
            "requirement": "headline quantity mapping with harmless-error bound",
            "status": "fail",
            "evidence": f"{len(materiality_absent)}/{len(d229_materiality)} D229 materiality rows have absent approximation bound",
            "committee_implication": "official QE/CBL effect sizes remain approximation-only and cannot be promoted structurally",
        },
    ]
    write_tsv(
        RUN / "d233_comparator_requirement_matrix.tsv",
        requirements,
        ["requirement", "status", "evidence", "committee_implication"],
    )

    bridge = [
        {
            "committee_blocker": "exact OBC comparator or accepted approximation standard",
            "d233_status": "open",
            "reason": "no existing Dynare/OccBin asset applies to the official cumulative masks; D217 and D229 reject approximation promotion",
            "next_object_required": "timing-aware comparator driven by official mask/event payload, or a reviewed quantitative approximation-error standard",
        },
        {
            "committee_blocker": "official QE/CBL structural effect-size validation",
            "d233_status": "open",
            "reason": "D199 regenerates quantities mechanically, but all official masked paths are OBC-flagged and headline dates sit in failure neighborhoods",
            "next_object_required": "headline effects tied to accepted exact regime path or bounded approximation error",
        },
        {
            "committee_blocker": "independent end-to-end regeneration pipeline",
            "d233_status": "partial/open",
            "reason": f"D199 official rows are finite but {len(flagged_official)}/{len(official_mask_rows)} official mask rows are flagged; baseline rows={len(baseline_rows)}",
            "next_object_required": "single reproducible pipeline whose final quantities pass OBC structural validation or carry explicit nonstructural labels",
        },
        {
            "committee_blocker": "independent synthetic-data or known-truth validation",
            "d233_status": "unchanged/open",
            "reason": "D233 is OBC comparator work; D232 already diagnosed synthetic validation as open",
            "next_object_required": "reviewed recovery/convergence protocol or infeasibility/substitute-evidence certificate",
        },
    ]
    write_tsv(
        RUN / "d233_blocker_bridge_matrix.tsv",
        bridge,
        ["committee_blocker", "d233_status", "reason", "next_object_required"],
    )

    verdict = "D233_NO_EXISTING_TIMING_AWARE_COMPARATOR_BOUNDARY_RECORDED"
    if all(r["status"] == "pass" for r in requirements):
        verdict = "D233_EXISTING_DYNARE_OCCBIN_COMPARATOR_FEASIBLE_NEXT_CONSTRUCTION_NODE"

    boundary = f"""# Committee Boundary: Existing Dynare/OccBin Work Is Not Yet An Official-Mask Comparator

Verdict: `{verdict}`

The existing Dynare/OccBin work should be described as useful method evidence,
not as structural validation of the official BGS cumulative-mask
counterfactuals.

D8 and D9 matter because they show that the Dynare OccBin adapter can be made
to run and can bind when it is given a deliberately large monetary-policy
shock. D21 matters because the BGS-specific lambda-k, QE-bond, QE-capital, and
CBL shock channels can be exercised in Dynare/OccBin copies and extracted
successfully. But these diagnostics do not replay the official cumulative
policy masks. D21 is especially important for the boundary: all of its
mechanism shocks are nonbinding, so it is not an exact lower-bound
counterfactual comparator.

The official-mask evidence points in the other direction. D174 reports that
{d174_full_path_row.get('evidence', 'full-path flag events fail exactness')}.
For official masks specifically, D174 reports that
{d174_official_row.get('evidence', 'official-mask flag events fail exactness')}.
D199 then mechanically regenerates the official quantity paths, but
{len(flagged_official)} of {len(official_mask_rows)} official mask rows carry
OBC flags. D229 records that the available materiality rows have no accepted
approximation-error bound for the headline effects.

Therefore the committee report should not say that Dynare has validated the
official QE/CBL counterfactual effects. The accurate statement is narrower:
we have a runnable Dynare/OccBin diagnostic adapter and a separate pydsge
official-mask regeneration pipeline, but we do not yet have a timing-aware
Dynare/OccBin comparator that accepts the official regime path or bounds the
fallback approximation error. Closing this blocker requires either that exact
comparator or a reviewed approximation-error standard tied directly to the
headline dates and quantities.
"""
    (PKG / "committee_no_existing_dynare_occbin_comparator_boundary.md").write_text(boundary, encoding="utf-8")

    phase = f"""# D233 Phase Result: Dynare/OccBin Comparator Feasibility Boundary

Verdict: `{verdict}`

D233 finds no existing Dynare/OccBin artifact that can be promoted to an
official-mask, timing-aware comparator for the BGS QE/CBL counterfactual
effects. The old Dynare/OccBin work remains useful: D8 runs the adapter, D9
demonstrates a binding spell under a deliberately artificial monetary-policy
shock, and D21 runs 64 BGS-specific mechanism-shock diagnostics. But those
assets do not replay the official cumulative masks and D21's mechanism shocks
are all nonbinding.

The official-mask lane remains blocked by the same substantive evidence:
{d174_official_row.get('evidence', 'official-mask flag events have zero exact candidates')}.
D199 provides an independent mechanical quantity pipeline, but {len(flagged_official)}
of {len(official_mask_rows)} official mask rows are OBC-flagged. D229 finds no
accepted approximation-error bound for the headline effects.

Committee-submission implication: the exact-OBC comparator, official
structural effect-size validation, and independent regeneration blockers
remain open. The final report can use the Dynare/OccBin work as method and
interface evidence, but it must not present it as structural validation of the
official BGS counterfactual masks.
"""
    (PKG / "d233_phase_result.md").write_text(phase, encoding="utf-8")

    gap = f"""# D233 Gap Ledger Update

Verdict: `{verdict}`

Open after D233:

1. Exact OBC comparator or accepted approximation standard: no existing
   Dynare/OccBin asset is an official-mask comparator.
2. Official QE/CBL structural effect-size validation: D199 quantities are
   finite but OBC-flagged and D229 records no error bound.
3. Independent regeneration pipeline: mechanically partial, structurally open
   until OBC validation or explicit nonstructural labeling is accepted.
4. Synthetic/known-truth validation: unchanged from D232 and still open.

Next legitimate node: either construct a timing-aware comparator driven by the
official mask/event payload, or write the committee report with a no-comparator
boundary and no structural headline effect-size claim.
"""
    (PKG / "d233_gap_ledger_update.md").write_text(gap, encoding="utf-8")

    senior = f"""# D233 Senior-PI Readout

Bottom line: we do not currently have a Dynare/OccBin comparator that validates
the official BGS counterfactual masks.

What we do have is still useful. D8/D9 prove the Dynare OccBin adapter can run
and bind under a diagnostic shock. D21 proves the QE/CBL mechanism channels
can be exercised in Dynare/OccBin copies. But none of those runs is the
official cumulative-mask counterfactual. The official-mask path is still the
D174/D199/D229 problem: no exact candidate on flagged events, finite regenerated
quantities, and no accepted approximation-error bound.

So the final committee report should say: method diagnostics pass, official
structural effect-size validation does not. The missing object is either a
timing-aware exact comparator for the official masks or a quantitative error
bound for the fallback approximation at the headline dates.
"""
    (PKG / "senior_pi_readout_d233.md").write_text(senior, encoding="utf-8")

    manifest = {
        "phase": "D233",
        "verdict": verdict,
        "timestamp_utc": now,
        "git_commit": git_commit(),
        "plan": str(PLAN.relative_to(REPO)),
        "package": str(PKG.relative_to(REPO)),
        "inputs": {
            name: {"path": str(path.relative_to(REPO)), "sha256": sha256(path)}
            for name, path in INPUTS.items()
        },
        "outputs": [
            "run/d233_existing_occbin_asset_classification.tsv",
            "run/d233_comparator_requirement_matrix.tsv",
            "run/d233_blocker_bridge_matrix.tsv",
            "committee_no_existing_dynare_occbin_comparator_boundary.md",
            "d233_phase_result.md",
            "d233_gap_ledger_update.md",
            "senior_pi_readout_d233.md",
        ],
    }
    (RUN / "d233_run_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    (RUN / "d233_dynare_occbin_comparator_feasibility_and_boundary_result.json").write_text(
        json.dumps(
            {
                "verdict": verdict,
                "official_mask_rows": len(official_mask_rows),
                "flagged_official_mask_rows": len(flagged_official),
                "d21_max_binding_count": max(d21_binding_counts) if d21_binding_counts else None,
                "requirements": requirements,
                "timestamp_utc": now,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
