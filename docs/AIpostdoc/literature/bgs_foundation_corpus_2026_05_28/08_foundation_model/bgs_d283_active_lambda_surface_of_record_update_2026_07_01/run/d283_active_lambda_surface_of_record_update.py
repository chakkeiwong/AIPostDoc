#!/usr/bin/env python3
"""D283 surface-of-record update after D279-D282 active-lambda evidence."""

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
NODE_DIR = PKG / "node_cards"

PLAN = ROOT / "docs/plans/bgs_d283_active_lambda_surface_of_record_update_plan_2026_07_01.md"
D279_RESULT = BASE / "bgs_d279_paper_shadow_active_lambda_runtime_preflight_2026_07_01/run/d279_paper_shadow_active_lambda_result.json"
D280_RESULT = BASE / "bgs_d280_active_lambda_clean_dynare_objective_extraction_2026_07_01/run/d280_active_lambda_clean_dynare_objective_result.json"
D281_RESULT = BASE / "bgs_d281_active_lambda_posterior_mechanics_preflight_2026_07_01/run/d281_active_lambda_posterior_mechanics_result.json"
D282_RESULT = BASE / "bgs_d282_active_lambda_two_replicate_posterior_diagnostic_2026_07_01/run/d282_active_lambda_two_replicate_posterior_result.json"
D276_MATRIX = BASE / "bgs_d276_final_scientific_surface_and_blocker_closure_2026_07_01/run/d276_candidate_surface_matrix.tsv"
D276_BLOCKERS = BASE / "bgs_d276_final_scientific_surface_and_blocker_closure_2026_07_01/run/d276_final_scientific_blocker_table.tsv"
D263_CERT = BASE / "bgs_d263_obc_approximation_nonacceptance_certificate_2026_06_30/committee_obc_approximation_nonacceptance_certificate.md"
D274_RESULT = BASE / "bgs_d274_appendix_i_l_robustness_source_route_audit_2026_07_01/d274_phase_result.md"

RESULT_JSON = RUN / "d283_active_lambda_surface_of_record_result.json"
MATRIX_TSV = RUN / "d283_candidate_surface_matrix.tsv"
BLOCKERS_TSV = RUN / "d283_final_scientific_blocker_table.tsv"
PHASE_RESULT = PKG / "d283_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d283.md"
NODE_CARD = NODE_DIR / "d283_node_001_active_lambda_surface_of_record.md"


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), check=False, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    return proc.stdout.strip() or "UNKNOWN"


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D283",
        "objective": "active-lambda surface-of-record update after D282",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "platform": platform.platform(),
        "nonclaims": [
            "no_publication_grade_convergence",
            "no_final_bgs_truth",
            "no_exact_obc_validation",
            "no_appendix_i_l_same_object_replication",
            "no_structural_effect_size_validation",
            "no_paper_error_claim",
        ],
    }
    required = [PLAN, D279_RESULT, D280_RESULT, D281_RESULT, D282_RESULT, D276_MATRIX, D276_BLOCKERS, D263_CERT, D274_RESULT]
    missing = [rel(path) for path in required if not path.exists()]
    if missing:
        result.update({"verdict": "D283_ACTIVE_LAMBDA_SURFACE_OF_RECORD_BLOCKED", "missing": missing, "verdict_explanation": "Required evidence artifacts are missing.", "next_frontier": "restore D279-D282 or D263/D274/D276 evidence"})
    else:
        d279 = load_json(D279_RESULT)
        d280 = load_json(D280_RESULT)
        d281 = load_json(D281_RESULT)
        d282 = load_json(D282_RESULT)
        d280_resid = d280.get("comparison", {}).get("likelihood_residual", d280.get("residuals", {}).get("likelihood_residual"))
        d282_decision = d282.get("decision", {})
        pass_gate = (
            d279.get("verdict") == "D279_PAPER_SHADOW_ACTIVE_LAMBDA_PREFLIGHT_BLOCKED_IMPLEMENTATION"
            and d280.get("verdict") == "D280_ACTIVE_LAMBDA_CLEAN_DYNARE_OBJECTIVE_PASS"
            and d281.get("verdict") == "D281_ACTIVE_LAMBDA_POSTERIOR_MECHANICS_PASS_WITH_LIMITS"
            and d282.get("verdict") == "D282_ACTIVE_LAMBDA_TWO_REPLICATE_POSTERIOR_SUPPORT_WITH_LIMITS"
            and bool(d282_decision.get("pass_gate"))
        )
        matrix_rows = [
            {
                "surface": "D279-D282 active-lambda paper-shadow surface",
                "source_semantics": "paper-shadow CBL reading with NU_CBL=0, direct lambda_CBL*cbl incentive row, and source gamma prior restored for lambda_CBL",
                "pydsge_code": "runnable package-local D279/D281/D282 active-lambda pydsge surface",
                "dynare_code": f"D280 clean lower-level Dynare likelihood bridge passes; residual {d280_resid}",
                "posterior_or_sampler": "D281 finite moving smoke; D282 two independent 192-step replicates pass movement, spread, and lambda boundary gates",
                "obc_status": "blocked for structural official-mask effect-size claims by D263 exact-OBC/accepted-approximation nonacceptance",
                "appendix_status": "Appendix I-L same-object robustness remains route-blocked by D274 pending variant artifacts",
                "promotion_decision": "surface_of_record_for_next_replication_gates_not_final_bgs",
                "veto_or_limit": "short diagnostic posterior only; exact OBC and appendix robustness blockers remain; no final truth claim",
                "reopening_condition": "attack exact OBC/accepted approximation and, if needed, run stronger posterior/convergence and same-object appendix variant evidence",
            },
            {
                "surface": "D246 fixed-low paper-shadow omission candidate",
                "source_semantics": "older restricted paper-shadow candidate with lambda_CBL fixed at 0.149",
                "pydsge_code": "runnable D246 package-local YAML",
                "dynare_code": "D246 one-point Dynare bridge, likelihood residual about 0.05044",
                "posterior_or_sampler": "D258 two-replicate bounded posterior diagnostic passed for restricted fixed-low lane",
                "obc_status": "same D263 OBC blocker",
                "appendix_status": "same D274 route blocker",
                "promotion_decision": "superseded_as_surface_of_record_by_active_lambda_diagnostic_lane",
                "veto_or_limit": "fixed lambda_CBL; useful comparator but less source-faithful than active source-prior lane after D282",
                "reopening_condition": "retain as restricted comparator or fallback if active-lambda stronger diagnostics later fail",
            },
            {
                "surface": "limited B16 / D139A restricted bridge",
                "source_semantics": "restricted runtime bridge lane with active-CBL/full-BGS nonclaims",
                "pydsge_code": "runnable restricted pydsge surface",
                "dynare_code": "D139A same-surface bridge reconciled by D275",
                "posterior_or_sampler": "author sampler/table evidence exists for baseline outputs, not selected active-lambda surface proof",
                "obc_status": "same D263 OBC blocker",
                "appendix_status": "same D274 route blocker",
                "promotion_decision": "not_current_surface_of_record_for_final_scientific_replication",
                "veto_or_limit": "restricted bridge and legacy surface-of-record only",
                "reopening_condition": "use as implementation comparator, not final active-lambda surface",
            },
            {
                "surface": "ordinary full-54 active-CBL restoration",
                "source_semantics": "unrepaired ordinary five-object active-CBL/full-54 interpretation",
                "pydsge_code": "not promotable under D118/D120/D131",
                "dynare_code": "not matched for a final ordinary full-54 surface",
                "posterior_or_sampler": "superseded for now by source-backed paper-shadow active-lambda lane",
                "obc_status": "not reached",
                "appendix_status": "not reached",
                "promotion_decision": "blocked_not_surface_of_record",
                "veto_or_limit": "five-object full-54 semantics remain unresolved",
                "reopening_condition": "new source-backed five-object repair with pydsge/Dynare bridge and posterior diagnostics",
            },
        ]
        blocker_rows = [
            {
                "gate": "final candidate surface",
                "status": "narrowed_surface_of_record_not_final",
                "evidence": "D279-D282 active-lambda paper-shadow surface now passes bridge and two-replicate diagnostic gates",
                "reopening_condition": "complete remaining exact OBC/accepted approximation and stronger final-report evidence before final truth claim",
                "nonclaim": "surface-of-record is not final BGS truth",
            },
            {
                "gate": "matched pydsge/Dynare selected-surface code",
                "status": "partially_passed_one_point_bridge",
                "evidence": "D280 clean Dynare objective extraction matches pydsge likelihood on active-lambda surface within inherited tolerance",
                "reopening_condition": "if final report requires stronger code equivalence, run multi-point or selected posterior-point same-surface pydsge/Dynare checks",
                "nonclaim": "one-point bridge is not full global code identity",
            },
            {
                "gate": "posterior/convergence for selected surface",
                "status": "diagnostic_pass_with_limits",
                "evidence": "D282 two 192-step active-lambda replicates pass finite movement, acceptance, best-log-prob spread, watched spread, and lambda boundary gates",
                "reopening_condition": "run stronger posterior/convergence protocol only if posterior moments/economic effects will be claimed",
                "nonclaim": "D282 is not publication-grade convergence",
            },
            {
                "gate": "exact OBC or accepted approximation for official masks",
                "status": "blocked",
                "evidence": "D263 rejects exact-OBC and accepted-approximation promotion under current evidence",
                "reopening_condition": "accepted pydsge exact replay, independent OccBin/Dynare comparator, quantitative approximation bound, or source-backed corrected mask object",
                "nonclaim": "no structural QE/CBL effect-size validation",
            },
            {
                "gate": "Appendix I-L same-object robustness",
                "status": "route_blocked",
                "evidence": "D274 finds baseline public author package lacks I-L variant/posterior artifacts",
                "reopening_condition": "obtain or reconstruct same-object endogenous-QE, sample-window, and borrowing-household variants",
                "nonclaim": "do not substitute baseline sampler outputs for I-L",
            },
            {
                "gate": "final scientific verdict",
                "status": "blocked",
                "evidence": "active-lambda surface improved; exact OBC/accepted approximation and Appendix I-L remain open",
                "reopening_condition": "close hard gates or narrow target with explicit nonclaims",
                "nonclaim": "no final BGS replication claim and no paper-error accusation",
            },
        ]
        write_tsv(MATRIX_TSV, matrix_rows, list(matrix_rows[0].keys()))
        write_tsv(BLOCKERS_TSV, blocker_rows, list(blocker_rows[0].keys()))
        if pass_gate:
            verdict = "D283_ACTIVE_LAMBDA_SURFACE_OF_RECORD_ACCEPTED_WITH_FINAL_BLOCKERS"
            explanation = (
                "D279-D282 update the stale D276 surface ledger: the active-lambda paper-shadow surface is now the live surface-of-record for next replication gates. "
                "It remains blocked from final scientific replication by exact-OBC/accepted-approximation and Appendix I-L same-object gates."
            )
            next_frontier = "D284_EXACT_OBC_OR_ACCEPTED_APPROXIMATION_REOPENING_ATTACK"
        else:
            verdict = "D283_ACTIVE_LAMBDA_SURFACE_OF_RECORD_BLOCKED"
            explanation = "D279-D282 evidence did not jointly satisfy the surface-of-record update gate."
            next_frontier = "repair active-lambda evidence chain before surface promotion"
        result.update({
            "verdict": verdict,
            "verdict_explanation": explanation,
            "evidence": {
                "d279_verdict": d279.get("verdict"),
                "d280_verdict": d280.get("verdict"),
                "d281_verdict": d281.get("verdict"),
                "d282_verdict": d282.get("verdict"),
                "d280_likelihood_residual": d280_resid,
                "d282_decision": d282_decision,
            },
            "artifacts": {
                "matrix_tsv": rel(MATRIX_TSV),
                "blockers_tsv": rel(BLOCKERS_TSV),
                "phase_result": rel(PHASE_RESULT),
                "senior_readout": rel(SENIOR_READOUT),
            },
            "next_frontier": next_frontier,
        })

    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    PHASE_RESULT.write_text(
        "# D283 Active-Lambda Surface-Of-Record Update Phase Result\n\n"
        "Date: 2026-07-01\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "D283 updates the candidate-surface ledger after D282. It does not close exact OBC validation, Appendix I--L same-object robustness, publication-grade convergence, structural effect-size validation, final BGS truth, or paper-error claims.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "# Senior-PI Readout D283\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"{explanation}\n\n"
        f"Next frontier: `{result.get('next_frontier', 'UNKNOWN')}`.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D283 Node 001: Active-Lambda Surface-Of-Record Update\n\n"
        f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )
    result["elapsed_seconds"] = round(time.time() - started, 6)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result.get("verdict") == "D283_ACTIVE_LAMBDA_SURFACE_OF_RECORD_ACCEPTED_WITH_FINAL_BLOCKERS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
