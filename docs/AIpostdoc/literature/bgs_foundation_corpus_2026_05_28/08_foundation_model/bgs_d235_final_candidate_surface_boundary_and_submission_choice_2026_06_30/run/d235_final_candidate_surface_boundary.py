#!/usr/bin/env python3
"""D235 final candidate surface boundary synthesis."""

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
PLAN = REPO / "docs/plans/bgs_d235_final_candidate_surface_boundary_and_submission_choice_plan_2026_06_30.md"
FOUNDATION = REPO / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

INPUTS = {
    "d118_decision": FOUNDATION / "bgs_d118_active_lamb_cbl_model_design_decision_package_2026_06_27/active_lamb_cbl_model_design_decision_package.md",
    "d120_cbl_map": FOUNDATION / "bgs_d120_active_lambcbl_boundary_observation_state_derivation_2026_06_27/cbl_five_object_derivation_map.md",
    "d131_audit": FOUNDATION / "bgs_d131_active_cbl_full54_continuation_2026_06_27/run/d131_source_code_continuation_audit_result.json",
    "d215_phase": FOUNDATION / "bgs_d215_final_candidate_surface_decision_gate_2026_06_29/d215_phase_result.md",
    "d219_memo": FOUNDATION / "bgs_d219_surface_of_record_defense_and_next_validation_target_gate_2026_06_29/surface_of_record_decision_memo.md",
    "d221_phase": FOUNDATION / "bgs_d221_limited_b16_posterior_interpretation_packet_2026_06_29/d221_phase_result.md",
    "d222_defense": FOUNDATION / "bgs_d222_append_only_equivalence_defense_for_limited_b16_posterior_2026_06_29/append_only_equivalence_defense.md",
    "d233_phase": FOUNDATION / "bgs_d233_dynare_occbin_comparator_feasibility_and_boundary_2026_06_30/d233_phase_result.md",
    "d234_phase": FOUNDATION / "bgs_d234_committee_reproducibility_surface_and_final_report_patch_2026_06_30/d234_phase_result.md",
}


def rel(path: Path) -> str:
    return str(path.relative_to(REPO))


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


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
        verdict = "D235_INPUT_EVIDENCE_MISSING_OR_INCONSISTENT"
        (RUN / "d235_final_candidate_surface_boundary_result.json").write_text(
            json.dumps({"verdict": verdict, "missing": missing, "timestamp_utc": now}, indent=2) + "\n",
            encoding="utf-8",
        )
        return 2

    surfaces = [
        {
            "surface": "limited B16 bridge",
            "current_role": "surface of record for bounded validation",
            "final_bgs_status": "not final BGS model",
            "positive_evidence": "pydsge-Dynare same-surface likelihood residual about 0.0535; limited posterior interpretation accepted; reproducibility surface recorded",
            "blocking_boundary": "active-CBL/full-54 not restored; OBC/effect-size/regeneration/synthetic blockers remain open",
            "legitimate_submission_use": "limited-surface-only report if explicitly labeled and if remaining OBC/synthetic/regeneration nonclaims are accepted",
        },
        {
            "surface": "ordinary active lamb_cbl/full-54 restoration",
            "current_role": "blocked restoration target",
            "final_bgs_status": "not promotable",
            "positive_evidence": "source role of liquidity effect identified",
            "blocking_boundary": "ordinary active lamb_cbl behaves as boundary/weak-identification object; five CBL objects unresolved",
            "legitimate_submission_use": "requires boundary-aware prior/likelihood or joint CBL contract before runtime promotion",
        },
        {
            "surface": "no-CBL observable robustness branch",
            "current_role": "robustness comparison",
            "final_bgs_status": "not main Section 5 replacement",
            "positive_evidence": "source-plausible robustness target and package-local setup exists",
            "blocking_boundary": "changes empirical target by removing CBL observable/state contract",
            "legitimate_submission_use": "appendix/robustness only unless the scientific target is explicitly changed",
        },
        {
            "surface": "joint lamb_cbl/NU_CBL reparameterization",
            "current_role": "model-change hypothesis",
            "final_bgs_status": "not ready",
            "positive_evidence": "D120 identifies total coefficient algebra as relevant",
            "blocking_boundary": "requires algebraic equivalence or explicit model-change derivation and prior/support contract",
            "legitimate_submission_use": "future model-design node, not current committee model",
        },
    ]
    write_tsv(
        RUN / "d235_surface_submission_matrix.tsv",
        surfaces,
        ["surface", "current_role", "final_bgs_status", "positive_evidence", "blocking_boundary", "legitimate_submission_use"],
    )

    cbl = [
        {
            "object": "contemporaneous bank-incentive liquidity effect",
            "status": "source role clear, active restoration unresolved",
            "reason": "source role is lambda_CBL Lq, but code operates through lamb_cbl + NU_CBL",
        },
        {
            "object": "lagged old-bank CBL cashflow",
            "status": "separate channel",
            "reason": "net-worth row contains lagged CBL cashflow/funding-cost term not governed only by lamb_cbl",
        },
        {
            "object": "CBL AR(1) state process",
            "status": "observation/state issue remains",
            "reason": "cbl process can remain active even when bank-effect rows are zeroed",
        },
        {
            "object": "CBL observable/measurement equation",
            "status": "empirical target issue",
            "reason": "removing CBL observable makes a robustness target, not the same main Section 5 model",
        },
        {
            "object": "NU_CBL shadow-value recursion and prior/support contract",
            "status": "derivation needed",
            "reason": "lamb_cbl=0 does not automatically imply zero total incentive effect when NU_CBL formula remains active",
        },
    ]
    write_tsv(RUN / "d235_active_cbl_five_object_obstacle_summary.tsv", cbl, ["object", "status", "reason"])

    choices = [
        {
            "submission_path": "limited-surface-only committee report",
            "allowed_claim": "limited B16 is a reproducible restricted bridge with posterior interpretation and selected-point pydsge-Dynare parity",
            "still_forbidden": "final BGS truth, active-CBL/full-54 truth, exact official-mask structural counterfactuals, publication-grade known-truth validation",
            "extra_condition": "the title, abstract, executive summary, and verdict must say limited-surface-only and keep the six blockers visible",
        },
        {
            "submission_path": "final BGS model report",
            "allowed_claim": "not currently available",
            "still_forbidden": "submitting limited B16 as final BGS",
            "extra_condition": "requires source-backed active-CBL/full-54 surface decision plus posterior, OBC/effect-size, regeneration, and synthetic gates",
        },
    ]
    write_tsv(
        RUN / "d235_submission_choice_contract.tsv",
        choices,
        ["submission_path", "allowed_claim", "still_forbidden", "extra_condition"],
    )

    verdict = "D235_FINAL_SURFACE_BOUNDARY_RECORDED_LIMITED_SUBMISSION_CHOICE_REQUIRED"
    memo = f"""# Final Candidate Surface Boundary And Submission Choice

Verdict: `{verdict}`

The project has a surface of record, but not a final BGS model. The surface of
record is limited B16: it is the strongest executable pydsge--Dynare bridge,
has preserved same-surface likelihood evidence, has a limited posterior
interpretation, and now has a reproducibility surface. That makes it the right
target for bounded validation work.

It does not make limited B16 the final BGS model. The active-liquidity and
full-54 restoration problem is a real model-design boundary, not a missing
runtime command. In the source/code evidence, central-bank liquidity affects
the bank incentive constraint through both `lamb_cbl` and `NU_CBL`; a zero
`lamb_cbl` value does not automatically remove the total incentive effect; the
lagged old-bank CBL cashflow, the CBL AR(1) state, the CBL observable, and the
`NU_CBL` recursion each need a declared treatment. No current active-CBL/full-54
surface has passed that contract.

Therefore there are two legitimate committee paths. A limited-surface-only
report can be written if it says exactly that: limited B16 is a restricted
reconstruction and validation surface, not the final BGS model. A final-BGS
report cannot be submitted yet, because it would require a source-backed
active-CBL/full-54 candidate plus posterior, OBC/effect-size, regeneration, and
synthetic validation gates.
"""
    (PKG / "committee_final_candidate_surface_boundary.md").write_text(memo, encoding="utf-8")

    phase = f"""# D235 Phase Result: Final Candidate Surface Boundary

Verdict: `{verdict}`

D235 records the current final-surface decision in committee language. Limited
B16 is selected as the surface of record for bounded validation, but it is not
promoted to final BGS model. Ordinary active `lamb_cbl`/full-54 restoration
remains blocked by the five-object CBL contract; the no-CBL branch remains a
robustness target; and the joint `lamb_cbl`/`NU_CBL` idea remains a model-change
hypothesis.

Committee-submission implication: the next report can only be a
limited-surface-only committee report unless the project first resolves the
active-CBL/full-54 model-design boundary and then reruns the downstream
posterior, OBC/effect-size, regeneration, and synthetic gates for the selected
surface.
"""
    (PKG / "d235_phase_result.md").write_text(phase, encoding="utf-8")

    result = {
        "verdict": verdict,
        "timestamp_utc": now,
        "git_commit": git_commit(),
        "surface_of_record": "limited B16 bridge",
        "final_bgs_model_available": False,
        "legitimate_paths": ["limited-surface-only report", "continue full BGS restoration before final report"],
        "outputs": [
            rel(RUN / "d235_surface_submission_matrix.tsv"),
            rel(RUN / "d235_active_cbl_five_object_obstacle_summary.tsv"),
            rel(RUN / "d235_submission_choice_contract.tsv"),
            rel(PKG / "committee_final_candidate_surface_boundary.md"),
            rel(PKG / "d235_phase_result.md"),
        ],
    }
    (RUN / "d235_final_candidate_surface_boundary_result.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    manifest = {
        "phase": "D235",
        "verdict": verdict,
        "timestamp_utc": now,
        "git_commit": git_commit(),
        "plan": rel(PLAN),
        "inputs": {name: {"path": rel(path), "sha256": sha256(path)} for name, path in INPUTS.items()},
        "outputs": result["outputs"],
    }
    (RUN / "d235_run_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
