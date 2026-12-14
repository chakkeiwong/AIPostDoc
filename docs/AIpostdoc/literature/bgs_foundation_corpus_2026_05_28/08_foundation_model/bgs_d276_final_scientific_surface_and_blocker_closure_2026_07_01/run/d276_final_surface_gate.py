#!/usr/bin/env python3
"""D276 final scientific BGS surface gate.

This script is a bounded evidence synthesizer.  It does not run pydsge or
Dynare and does not edit source model files.  It applies explicit promotion
criteria to current candidate surfaces and records why the final scientific
replication is selected or blocked.
"""

from __future__ import annotations

import csv
import json
import platform
import sys
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
NODE = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

RESULT_JSON = RUN / "d276_final_surface_gate_result.json"
SURFACE_TSV = RUN / "d276_candidate_surface_matrix.tsv"
BLOCKER_TSV = RUN / "d276_final_scientific_blocker_table.tsv"
READOUT = PKG / "senior_pi_readout_d276.md"
PHASE = PKG / "d276_phase_result.md"
NODE_CARD = NODE / "d276_node_001_final_surface_gate.md"


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace") if path.exists() else ""


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def exists_rel(*parts: str) -> tuple[bool, str]:
    path = FOUNDATION.joinpath(*parts)
    return path.exists(), rel(path)


def evidence_status() -> dict[str, Any]:
    paths = {
        "d118": FOUNDATION / "bgs_d118_active_lamb_cbl_model_design_decision_package_2026_06_27/active_lamb_cbl_model_design_decision_package.md",
        "d120": FOUNDATION / "bgs_d120_active_lambcbl_boundary_observation_state_derivation_2026_06_27/cbl_five_object_derivation_map.md",
        "d131": FOUNDATION / "bgs_d131_active_cbl_full54_continuation_2026_06_27/run/d131_source_code_continuation_audit_result.json",
        "d215_matrix": FOUNDATION / "bgs_d215_final_candidate_surface_decision_gate_2026_06_29/run/d215_candidate_surface_decision_matrix.tsv",
        "d219": FOUNDATION / "bgs_d219_surface_of_record_defense_and_next_validation_target_gate_2026_06_29/surface_of_record_decision_memo.md",
        "d246_result": FOUNDATION / "bgs_d246_paper_shadow_omission_bounded_runtime_preflight_2026_06_30/run/d246_runtime_preflight_result.json",
        "d246_phase": FOUNDATION / "bgs_d246_paper_shadow_omission_bounded_runtime_preflight_2026_06_30/d246_phase_result.md",
        "d260": FOUNDATION / "bgs_d260_restricted_d246_committee_candidate_scope_pass_2026_06_30/d260_phase_result.md",
        "d263": FOUNDATION / "bgs_d263_obc_approximation_nonacceptance_certificate_2026_06_30/committee_obc_approximation_nonacceptance_certificate.md",
        "d270": FOUNDATION / "bgs_d270_final_scientific_replication_8h_goal_2026_07_01/d270_phase_result.md",
        "d274": FOUNDATION / "bgs_d274_appendix_i_l_robustness_source_route_audit_2026_07_01/d274_phase_result.md",
        "d275": FOUNDATION / "bgs_d275_d139a_evidence_hygiene_reconciliation_2026_07_01/d275_phase_result.md",
    }
    status = {key: {"exists": path.exists(), "path": rel(path)} for key, path in paths.items()}
    missing = [key for key, row in status.items() if not row["exists"]]
    return {"paths": status, "missing": missing}


def candidate_rows() -> list[dict[str, str]]:
    return [
        {
            "surface": "limited B16 bridge / D139A raw-mode bridge",
            "source_semantics": "restricted runtime lane with active-CBL/full-54 nonclaims",
            "pydsge_code": "runnable restricted pydsge surface",
            "dynare_code": "D139A same-surface bridge reconciled by D275",
            "posterior_or_sampler": "author sampler/table evidence exists for baseline outputs; not selected-surface posterior proof",
            "obc_status": "fails final structural OBC/effect-size gate because D263 rejects exact/accepted approximation",
            "appendix_status": "I-L route-blocked by D274 for variant/posterior objects",
            "promotion_decision": "not_final_scientific_surface",
            "veto_or_limit": "restricted bridge; not active full-BGS; OBC and final-surface gates open",
            "reopening_condition": "PI/scientific decision to make restricted bridge the target plus OBC/claim-boundary acceptance; otherwise not final BGS",
        },
        {
            "surface": "D246 paper-shadow omission candidate",
            "source_semantics": "source-plausible paper-shadow interpretation: omit NU_CBL propagation, keep direct lamb_cbl coefficient fixed at 0.149",
            "pydsge_code": "runnable D246 package-local YAML",
            "dynare_code": "D246 one-point Dynare bridge, likelihood residual about 0.05044",
            "posterior_or_sampler": "D258 bounded posterior diagnostic only; D260 says restricted committee candidate, not final",
            "obc_status": "D263 OBC nonacceptance still applies to structural counterfactual claims",
            "appendix_status": "I-L same-object variants not supplied; D274 route-blocked",
            "promotion_decision": "restricted_candidate_only_not_final_scientific_surface",
            "veto_or_limit": "fixed lamb_cbl; active prior not restored; not full-BGS; OBC gate open",
            "reopening_condition": "publication-grade posterior/synthetic evidence on D246 plus explicit target change and OBC accepted approximation or exact comparator",
        },
        {
            "surface": "ordinary active lamb_cbl / full-54 restoration",
            "source_semantics": "paper wants economically meaningful lambda_CBL but five-object implementation is unresolved",
            "pydsge_code": "not promotable; active interior treatment rejected by D118/D120/D131",
            "dynare_code": "not matched for a final active full-54 surface",
            "posterior_or_sampler": "boundary/weak-identification evidence, no final posterior",
            "obc_status": "not reached because surface gate fails",
            "appendix_status": "not reached",
            "promotion_decision": "blocked_not_final_scientific_surface",
            "veto_or_limit": "ordinary active lamb_cbl is not a regular interior parameter under current evidence",
            "reopening_condition": "boundary-aware prior/likelihood or algebraic model-change contract, then package-local pydsge/Dynare runtime and posterior validation",
        },
        {
            "surface": "D131 no-CBL observable robustness branch",
            "source_semantics": "Appendix-J-style robustness target, not main Section 5",
            "pydsge_code": "mechanically runnable robustness setup",
            "dynare_code": "not final main-surface matched code",
            "posterior_or_sampler": "robustness-only evidence",
            "obc_status": "not main structural counterfactual validation",
            "appendix_status": "Appendix J route still needs same-object artifacts for paper replication",
            "promotion_decision": "robustness_only_not_final_scientific_surface",
            "veto_or_limit": "changes empirical target by removing CBL observable/state",
            "reopening_condition": "explicit target change to robustness-only report; cannot be final BGS Section 5 replacement without new scientific decision",
        },
        {
            "surface": "joint lamb_cbl / NU_CBL total-coefficient reparameterization",
            "source_semantics": "model-change hypothesis; equivalence and prior contract unwritten",
            "pydsge_code": "no accepted runtime",
            "dynare_code": "no accepted runtime",
            "posterior_or_sampler": "none",
            "obc_status": "not reached",
            "appendix_status": "not reached",
            "promotion_decision": "model_change_not_ready",
            "veto_or_limit": "requires algebraic equivalence or explicit model-change statement and prior mapping",
            "reopening_condition": "derive total-coefficient mapping and prior/support contract, then run bounded code bridge",
        },
    ]


def blocker_rows() -> list[dict[str, str]]:
    return [
        {
            "gate": "final candidate surface",
            "status": "blocked",
            "evidence": "D215 found no final surface promotable; D260 promotes D246 only as restricted committee candidate",
            "reopening_condition": "select a final target explicitly or repair active-CBL/full-54 with source-backed semantics and matched code",
            "nonclaim": "do not call D246 or limited B16 final full-BGS",
        },
        {
            "gate": "matched pydsge/Dynare final-surface code",
            "status": "blocked_for_final_surface",
            "evidence": "D275 reconciles D139A restricted bridge; D246 has one-point bridge; neither is final full-BGS matched code",
            "reopening_condition": "run same-surface pydsge/Dynare gate for the selected final surface",
            "nonclaim": "restricted bridge agreement does not generalize to unselected final surface",
        },
        {
            "gate": "exact OBC or accepted approximation for official masks",
            "status": "blocked",
            "evidence": "D263 rejects exact-OBC and accepted-approximation promotion; D261 timing shifts do not rescue exactness",
            "reopening_condition": "accepted pydsge exact replay, independent OccBin/Dynare comparator, quantitative approximation bound, or source-backed corrected mask object",
            "nonclaim": "no structural QE/CBL effect-size validation",
        },
        {
            "gate": "Appendix I-L same-object robustness",
            "status": "route_blocked",
            "evidence": "D274 finds public author code/output route supplies baseline exogenous-QE code only; I-L need variant/posterior artifacts",
            "reopening_condition": "obtain endogenous-QE, pre-crisis/no-QE, extended-sample, and borrowing-household variant artifacts or reproduce them source-faithfully",
            "nonclaim": "do not substitute baseline sampler outputs for I-L",
        },
        {
            "gate": "final scientific verdict",
            "status": "blocked",
            "evidence": "sampler tables and several figures are replicated/bounded, but surface and OBC vetoes remain",
            "reopening_condition": "all hard gates above pass or final target is narrowed with explicit nonclaims",
            "nonclaim": "no final BGS replication claim and no paper-error accusation",
        },
    ]


def main() -> None:
    started = time.time()
    NODE.mkdir(parents=True, exist_ok=True)
    status = evidence_status()
    surfaces = candidate_rows()
    blockers = blocker_rows()
    write_tsv(
        SURFACE_TSV,
        surfaces,
        [
            "surface",
            "source_semantics",
            "pydsge_code",
            "dynare_code",
            "posterior_or_sampler",
            "obc_status",
            "appendix_status",
            "promotion_decision",
            "veto_or_limit",
            "reopening_condition",
        ],
    )
    write_tsv(BLOCKER_TSV, blockers, ["gate", "status", "evidence", "reopening_condition", "nonclaim"])
    promotable = [row for row in surfaces if row["promotion_decision"] == "promote_final_scientific_surface"]
    if status["missing"]:
        verdict = "D276_BLOCKED_MISSING_EVIDENCE_ARTIFACTS"
    elif promotable:
        verdict = "D276_FINAL_SCIENTIFIC_SURFACE_SELECTED"
    else:
        verdict = "D276_FINAL_SCIENTIFIC_REPLICATION_BLOCKED_BY_SURFACE_AND_OBC_GATES"
    result = {
        "phase": "D276",
        "objective": "final scientific surface and blocker closure",
        "verdict": verdict,
        "python_executable": sys.executable,
        "platform": platform.platform(),
        "wall_seconds": round(time.time() - started, 6),
        "evidence_status": status,
        "candidate_surface_matrix": rel(SURFACE_TSV),
        "blocker_table": rel(BLOCKER_TSV),
        "promotable_surface_count": len(promotable),
        "selected_surface": promotable[0]["surface"] if promotable else None,
        "nonclaims": [
            "no_final_bgs_replication",
            "no_paper_error_claim",
            "no_structural_qe_cbl_effect_size_validation",
            "no_appendix_i_l_same_object_replication",
            "restricted_bridges_are_supporting_evidence_only",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    PHASE.write_text(
        "# D276 Phase Result\n\n"
        "Date: 2026-07-01\n\n"
        "## Verdict\n\n"
        f"```text\n{verdict}\n```\n\n"
        "No current surface can be promoted to final scientific BGS replication. "
        "D139A is reconciled as a restricted same-surface bridge and D246 is a "
        "runnable restricted paper-shadow candidate, but neither closes the "
        "active-CBL/full-BGS surface gate or the OBC structural effect-size gate.\n\n"
        "## Key Evidence\n\n"
        "- D118/D120/D131 block ordinary active `lamb_cbl` as a regular interior full-BGS parameter.\n"
        "- D246 passes a bounded pydsge/Dynare one-point bridge for the paper-shadow candidate, with fixed `lamb_cbl=0.149`.\n"
        "- D260 limits D246 to restricted committee-candidate scope.\n"
        "- D263 rejects exact-OBC/accepted-approximation promotion for official-mask structural effect-size claims.\n"
        "- D274 route-blocks Appendix I--L same-object robustness replication pending variant artifacts.\n"
        "- D275 restores D139A as supporting restricted same-surface bridge evidence.\n\n"
        "## Artifacts\n\n"
        f"- Candidate surface matrix: `{rel(SURFACE_TSV)}`\n"
        f"- Final blocker table: `{rel(BLOCKER_TSV)}`\n"
        f"- Result JSON: `{rel(RESULT_JSON)}`\n\n"
        "## Next Frontier\n\n"
        "The project should now either narrow the final scientific target to a restricted "
        "D246-style reconstruction with explicit nonclaims, or reopen a source-backed "
        "active-CBL/full-54 repair lane plus exact-OBC/accepted-approximation lane. "
        "Without one of those moves, the final scientific replication remains blocked.\n",
        encoding="utf-8",
    )
    READOUT.write_text(
        "# Senior-PI Readout: D276 Final Scientific Surface Gate\n\n"
        "The final scientific BGS replication is not complete.  The evidence is now "
        "cleaner, not magically stronger: D139A has been repaired as a restricted "
        "same-surface bridge, and D246 is the best restricted paper-shadow candidate. "
        "But the final surface and OBC gates still veto a full replication claim.\n\n"
        "The defensible statement is that we have a strong restricted reconstruction "
        "and exact author-sampler table evidence for several published objects, while "
        "the full active-CBL/OBC structural counterfactual interpretation remains "
        "blocked under current evidence.\n\n"
        f"See `{rel(BLOCKER_TSV)}` for the exact remaining blockers and reopening conditions.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D276 Node 001: Final Scientific Surface Gate\n\n"
        "Hypothesis: current BGS evidence contains a promotable final scientific surface.\n\n"
        f"Verdict: `{verdict}`.\n\n"
        "Result: rejected. Current evidence supports restricted bridges and restricted "
        "candidate reporting, but not final full-BGS replication.\n",
        encoding="utf-8",
    )
    print(f"D276 verdict: {verdict}")
    print(f"Result JSON: {rel(RESULT_JSON)}")


if __name__ == "__main__":
    main()
