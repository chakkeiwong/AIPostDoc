#!/usr/bin/env python3
"""D277 active-CBL contract gate.

This is a source/mathematics gate, not a runtime gate.  It decides whether a
candidate active-CBL treatment is sufficiently specified to justify a later
bounded pydsge/Dynare preflight.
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

D131_NUCBL = FOUNDATION / "bgs_d131_active_cbl_full54_continuation_2026_06_27/run/d131_nucbl_algebra_audit.tsv"
D131_NODES = FOUNDATION / "bgs_d131_active_cbl_full54_continuation_2026_06_27/run/d131_cbl_five_object_node_table.tsv"
D118 = FOUNDATION / "bgs_d118_active_lamb_cbl_model_design_decision_package_2026_06_27/source_runtime_evidence_matrix.md"
D244 = FOUNDATION / "bgs_d244_active_cbl_shadow_omission_and_total_coefficient_model_design_2026_06_30/active_cbl_shadow_omission_derivation_note.md"
D246_RESULT = FOUNDATION / "bgs_d246_paper_shadow_omission_bounded_runtime_preflight_2026_06_30/run/d246_runtime_preflight_result.json"

RESULT_JSON = RUN / "d277_active_cbl_contract_gate_result.json"
CONTRACT_TSV = RUN / "d277_active_cbl_contract_matrix.tsv"
BLOCKER_TSV = RUN / "d277_active_cbl_blocker_table.tsv"
PHASE = PKG / "d277_phase_result.md"
READOUT = PKG / "senior_pi_readout_d277.md"
NODE_CARD = NODE / "d277_node_001_active_cbl_contract.md"


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def evidence_summary() -> dict[str, Any]:
    missing = [rel(path) for path in [D131_NUCBL, D131_NODES, D118, D244, D246_RESULT] if not path.exists()]
    nucbl_rows = read_tsv(D131_NUCBL) if D131_NUCBL.exists() else []
    low = next((row for row in nucbl_rows if row.get("case") == "paper_reported_low"), {})
    near_zero = next((row for row in nucbl_rows if row.get("case") == "near_zero_boundary"), {})
    d246 = json.loads(D246_RESULT.read_text(encoding="utf-8")) if D246_RESULT.exists() else {}
    return {
        "missing": missing,
        "paper_reported_low_total_coeff": low.get("implemented_total_cbl_coeff", ""),
        "paper_reported_low_lambda_needed_for_total_zero": low.get("lambda_needed_for_total_zero", ""),
        "near_zero_total_coeff": near_zero.get("implemented_total_cbl_coeff", ""),
        "zero_total_feasible_under_nonnegative_gamma_prior": low.get("zero_total_feasible_under_nonnegative_gamma_prior", ""),
        "d246_verdict": d246.get("verdict", ""),
        "d246_result_path": rel(D246_RESULT),
    }


def contract_rows() -> list[dict[str, str]]:
    return [
        {
            "candidate": "boundary_aware_direct_lambda",
            "source_reading": "paper treats lambda_CBL as direct incentive-relaxation scale; low/boundary estimate is source-plausible",
            "contemporaneous_incentive_effect": "direct lambda_CBL*cbl; NU_CBL nonpropagating or separately excluded",
            "lagged_cashflow": "retained unless a separate no-CBL target is declared",
            "state_process": "retained CBL AR(1) unless target changes",
            "observable": "retained CBL observable unless target changes",
            "nucbl_treatment": "must use paper-shadow omission or prove NU_CBL recursion is compatible with direct-lambda boundary",
            "prior_support": "requires boundary-aware prior/likelihood with mass or support at/near zero; inherited gamma(3,3) alone is not enough",
            "source_equivalence_status": "source-plausible only under paper-shadow omission reading; otherwise model-change",
            "runtime_admissibility": "not_ready",
            "blocker_or_next_condition": "write explicit boundary prior/support and likelihood treatment before runtime",
        },
        {
            "candidate": "total_cbl_incentive_coefficient",
            "source_reading": "YAML implements total coefficient lambda_CBL + NU_CBL; likelihood may see this object",
            "contemporaneous_incentive_effect": "estimate or fix tau_CBL = lambda_CBL + NU_CBL directly",
            "lagged_cashflow": "retained unless separately changed",
            "state_process": "retained active CBL process",
            "observable": "retained active CBL observable",
            "nucbl_treatment": "absorbed into tau_CBL or mapped by inverse transformation",
            "prior_support": "requires new prior on tau_CBL or derived prior from lambda_CBL with Jacobian and support",
            "source_equivalence_status": "model-change unless algebraic inverse and prior mapping are accepted",
            "runtime_admissibility": "not_ready",
            "blocker_or_next_condition": "derive tau_CBL prior/support and relation to paper lambda_CBL before runtime",
        },
        {
            "candidate": "d246_fixed_paper_shadow_fallback",
            "source_reading": "paper-shadow omission with fixed lambda_CBL=0.149 and NU_CBL nonpropagating",
            "contemporaneous_incentive_effect": "fixed direct lambda_CBL*cbl",
            "lagged_cashflow": "retained",
            "state_process": "retained",
            "observable": "retained",
            "nucbl_treatment": "set to zero as nonpropagating shadow",
            "prior_support": "no active lambda prior; lambda fixed",
            "source_equivalence_status": "restricted reconstruction candidate, not active full-BGS",
            "runtime_admissibility": "already_restricted_runtime_passed",
            "blocker_or_next_condition": "may remain restricted fallback; cannot close active full-BGS gate",
        },
        {
            "candidate": "ordinary_yaml_recursive_active_lambda",
            "source_reading": "treat YAML recursion literally with gamma prior on lambda_CBL",
            "contemporaneous_incentive_effect": "lambda_CBL + NU_CBL",
            "lagged_cashflow": "retained",
            "state_process": "retained",
            "observable": "retained",
            "nucbl_treatment": "recursive NU_CBL active",
            "prior_support": "inherited nonnegative gamma prior",
            "source_equivalence_status": "code-witness branch but conflicts with paper-zero interpretation",
            "runtime_admissibility": "rejected",
            "blocker_or_next_condition": "D131 algebra shows nonnegative lambda cannot zero total coefficient; D118/D131 reject ordinary active interior treatment",
        },
    ]


def blocker_rows() -> list[dict[str, str]]:
    return [
        {
            "blocker": "boundary-aware direct lambda prior/support missing",
            "why_it_matters": "Without explicit boundary mass/support, a near-zero likelihood profile is treated as a numerical pathology or ordinary gamma-prior boundary failure.",
            "next_artifact": "derive boundary-aware prior/likelihood contract with nonclaims and transformation/Jacobian if needed",
        },
        {
            "blocker": "total-coefficient equivalence and prior missing",
            "why_it_matters": "A tau_CBL coefficient can be computationally sensible but changes the parameter being estimated unless mapped back to paper lambda_CBL.",
            "next_artifact": "write tau_CBL algebra, inverse mapping if possible, and prior/support/Jacobian contract",
        },
        {
            "blocker": "five-object target still not final active full-BGS",
            "why_it_matters": "D246 handles direct incentive and NU_CBL only under fixed lambda; it does not reactivate a final active prior or posterior surface.",
            "next_artifact": "bounded runtime preflight only after one of the two active contracts above is accepted",
        },
    ]


def main() -> None:
    started = time.time()
    NODE.mkdir(parents=True, exist_ok=True)
    evidence = evidence_summary()
    contracts = contract_rows()
    blockers = blocker_rows()
    write_tsv(
        CONTRACT_TSV,
        contracts,
        [
            "candidate",
            "source_reading",
            "contemporaneous_incentive_effect",
            "lagged_cashflow",
            "state_process",
            "observable",
            "nucbl_treatment",
            "prior_support",
            "source_equivalence_status",
            "runtime_admissibility",
            "blocker_or_next_condition",
        ],
    )
    write_tsv(BLOCKER_TSV, blockers, ["blocker", "why_it_matters", "next_artifact"])
    nominated = [row for row in contracts if row["runtime_admissibility"] == "runtime_nominated"]
    verdict = (
        "D277_BLOCKED_MISSING_EVIDENCE"
        if evidence["missing"]
        else "D277_ACTIVE_CBL_RUNTIME_CONTRACT_NOMINATED"
        if nominated
        else "D277_ACTIVE_CBL_REMAINS_MODEL_DESIGN_BLOCKED"
    )
    result = {
        "phase": "D277",
        "objective": "active-CBL boundary/total-coefficient contract gate",
        "verdict": verdict,
        "python_executable": sys.executable,
        "platform": platform.platform(),
        "wall_seconds": round(time.time() - started, 6),
        "evidence_summary": evidence,
        "contract_matrix": rel(CONTRACT_TSV),
        "blocker_table": rel(BLOCKER_TSV),
        "nominated_runtime_contracts": [row["candidate"] for row in nominated],
        "next_frontier": "D278_BOUNDARY_OR_TOTAL_COEFFICIENT_DERIVATION_CONTRACT" if not nominated else "bounded_runtime_preflight_for_nominated_contract",
        "nonclaims": [
            "no_final_bgs_surface",
            "no_runtime_pass",
            "no_posterior_validity",
            "no_obc_validation",
            "no_paper_error_claim",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    PHASE.write_text(
        "# D277 Phase Result\n\n"
        "Date: 2026-07-01\n\n"
        "## Verdict\n\n"
        f"```text\n{verdict}\n```\n\n"
        "D277 does not nominate an active-CBL runtime branch yet.  The current "
        "evidence supports two scientifically plausible repair directions, but "
        "both are still missing a required prior/support contract before runtime.\n\n"
        "The boundary-aware direct-lambda branch must state how a parameter with "
        "repeated near-zero likelihood support is treated at the boundary.  The "
        "total-coefficient branch must state whether the estimated object is "
        "source-equivalent to paper `lambda_CBL` or a declared model change, and "
        "it must supply a prior/Jacobian/support mapping.\n\n"
        "D246 remains the restricted fallback with a passed runtime bridge.  It "
        "does not close the active full-BGS surface gate because it keeps "
        "`lambda_CBL` fixed and does not restore an active prior/posterior surface.\n\n"
        "## Artifacts\n\n"
        f"- Contract matrix: `{rel(CONTRACT_TSV)}`\n"
        f"- Blocker table: `{rel(BLOCKER_TSV)}`\n"
        f"- Result JSON: `{rel(RESULT_JSON)}`\n",
        encoding="utf-8",
    )
    READOUT.write_text(
        "# Senior-PI Readout: D277 Active-CBL Contract Gate\n\n"
        "D277 kept us honest.  There is no legitimate next step that simply "
        "turns `lambda_CBL` back on and hopes the sampler behaves.  The next "
        "scientific work is a derivation contract: either boundary-aware direct "
        "lambda, or total CBL coefficient with a declared prior/support mapping.\n\n"
        f"Current verdict: `{verdict}`.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D277 Node 001: Active-CBL Contract Gate\n\n"
        "Hypothesis: a source-backed active-CBL runtime contract is currently ready.\n\n"
        f"Verdict: `{verdict}`.\n\n"
        "Result: no runtime nomination yet; derive boundary or total-coefficient "
        "prior/support contract first.\n",
        encoding="utf-8",
    )
    print(f"D277 verdict: {verdict}")
    print(f"Result JSON: {rel(RESULT_JSON)}")


if __name__ == "__main__":
    main()
