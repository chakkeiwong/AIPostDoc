#!/usr/bin/env python3
"""Design bounded Appendix L approximation nodes for D394."""

from __future__ import annotations

import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
CORPUS = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
D393 = CORPUS / "08_foundation_model/bgs_d393_appendix_l_approximation_node_design_2026_07_03"
RUN = D393 / "run"
NODE_CARDS = D393 / "node_cards"


def write_tsv(path: Path, rows: list[dict[str, str]], fieldnames: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, delimiter="\t", fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({key: row.get(key, "") for key in fieldnames})


def main() -> None:
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)

    dimensions = [
        {
            "dimension_id": "D393_DIM_001",
            "open_contract": "private-loan stock/balance-sheet share",
            "source_anchor": "Appendix L.7--L.16 add QP*BBP to bank balance sheet, net worth, incentive constraint, and capital-demand rewrite.",
            "approximation_choices": "zero/comparator; small_share_10pct_bank_assets; medium_share_25pct_bank_assets",
            "rationale": "Use fractions of existing bank asset scale because no source BBP_Y is captured; 25 percent matches existing benchmark BB_Y=B_Y*0.25 only as a scale anchor, not a source claim.",
            "veto": "Do not call any BBP_Y choice author-equivalent.",
        },
        {
            "dimension_id": "D393_DIM_002",
            "open_contract": "aggregate patient/borrower consumption and labor split",
            "source_anchor": "Appendix L states mass chi impatient and 1-chi patient households; Appendix L does not print aggregate equations.",
            "approximation_choices": "mass_weighted_equal_steady_consumption_labor; borrower_consumption_weighted_by_loan_payment_wedge_deferred",
            "rationale": "Mass-weighted aggregation is the minimal direct interpretation of household masses.",
            "veto": "Do not add richer HANK-style heterogeneity without source support.",
        },
        {
            "dimension_id": "D393_DIM_003",
            "open_contract": "BAA/private-loan measurement equation",
            "source_anchor": "Appendix L.2 says Moody's BAA spread is used as the loan-spread observable; local CSV contains BAASpread.",
            "approximation_choices": "replace_GZSpread_with_BAASpread; augment_with_BAASpread_and_keep_GZSpread; benchmark_GZ_only_comparator",
            "rationale": "These are the two minimal ways to respect the Appendix L statement while preserving a benchmark comparator.",
            "veto": "Do not treat BAASpread raw-column presence as posterior replication.",
        },
        {
            "dimension_id": "D393_DIM_004",
            "open_contract": "Theta/Gamma borrower-debt stabilizer",
            "source_anchor": "Appendix L.1 says Theta is very small and Gamma prevents explosive debt.",
            "approximation_choices": "theta_debt_1e-6_gamma_1; theta_debt_1e-4_gamma_1; theta_debt_1e-6_gamma_2",
            "rationale": "Small positive Theta implements the source qualitative instruction; Gamma variants test linear-stability sensitivity.",
            "veto": "No stabilizer node can be called exact without source numerical values.",
        },
    ]

    nodes = [
        {
            "node_id": "D393_NODE_000",
            "name": "baseline_no_borrower_comparator",
            "private_loan_stock": "none",
            "aggregation": "benchmark representative household",
            "measurement": "benchmark_GZSpread",
            "stabilizer": "not_applicable",
            "purpose": "Comparator only; proves D394 has not broken the known captured baseline.",
            "claim_boundary": "No Appendix L claim.",
            "d394_priority": "required_first",
        },
        {
            "node_id": "D393_NODE_001",
            "name": "minimal_borrower_baa_replace_small_stock",
            "private_loan_stock": "BBP_Y = 0.10*(KB_Y + QB*BB_Y)/QP",
            "aggregation": "C=(1-chi)*C_patient+chi*Cm; L=(1-chi)*L_patient+chi*Lm with equal steady per-type levels",
            "measurement": "replace GZSpread observable with BAASpread mapped to private-loan spread rp-rb or rp-rd candidate",
            "stabilizer": "Theta=1e-6, Gamma=1",
            "purpose": "Smallest live Appendix L approximation respecting BAA column and borrower mass.",
            "claim_boundary": "Approximation node, not author-equivalent.",
            "d394_priority": "first_appendix_l_seed",
        },
        {
            "node_id": "D393_NODE_002",
            "name": "minimal_borrower_baa_augment_small_stock",
            "private_loan_stock": "BBP_Y = 0.10*(KB_Y + QB*BB_Y)/QP",
            "aggregation": "mass-weighted equal steady per-type levels",
            "measurement": "keep GZSpread and add BAASpread as separate private-loan spread observable",
            "stabilizer": "Theta=1e-6, Gamma=1",
            "purpose": "Tests whether Appendix L likely augments rather than replaces spread information.",
            "claim_boundary": "Approximation node; likelihood dimension differs from benchmark.",
            "d394_priority": "second_if_node001_parses",
        },
        {
            "node_id": "D393_NODE_003",
            "name": "medium_stock_baa_replace_sensitivity",
            "private_loan_stock": "BBP_Y = 0.25*(KB_Y + QB*BB_Y)/QP",
            "aggregation": "mass-weighted equal steady per-type levels",
            "measurement": "replace GZSpread with BAASpread",
            "stabilizer": "Theta=1e-6, Gamma=1",
            "purpose": "Scale sensitivity around a bank-balance-sheet stock anchor.",
            "claim_boundary": "Sensitivity approximation only.",
            "d394_priority": "after_small_stock_mechanics",
        },
        {
            "node_id": "D393_NODE_004",
            "name": "stabilizer_sensitivity_small_stock",
            "private_loan_stock": "BBP_Y = 0.10*(KB_Y + QB*BB_Y)/QP",
            "aggregation": "mass-weighted equal steady per-type levels",
            "measurement": "replace GZSpread with BAASpread",
            "stabilizer": "Theta=1e-4, Gamma=1 and Theta=1e-6, Gamma=2 as subnodes",
            "purpose": "Check whether borrower-debt stabilization, not economics, drives mechanics.",
            "claim_boundary": "Numerical robustness diagnostic only.",
            "d394_priority": "after_node001_failure_or_success",
        },
    ]

    preflight = [
        {
            "check_id": "D393_CHECK_001",
            "check": "baseline parse/setup comparator",
            "pass_condition": "D394 can parse/setup the unmodified captured baseline copy before Appendix L rows are added.",
            "veto_if_fail": "Stop; do not attribute failures to Appendix L.",
        },
        {
            "check_id": "D393_CHECK_002",
            "check": "equation count and variable count closure",
            "pass_condition": "Each node has the same number of endogenous equations and variables after pydsge/Dynare parsing.",
            "veto_if_fail": "Repair source-led row mapping before likelihood diagnostics.",
        },
        {
            "check_id": "D393_CHECK_003",
            "check": "steady-state/parafunc finite evaluation",
            "pass_condition": "RP, QP, NU_P, lambda_p, BBP_Y, aggregate shares, and stabilizer parameters evaluate finite at a declared test vector.",
            "veto_if_fail": "Do not run optimizer or sampler.",
        },
        {
            "check_id": "D393_CHECK_004",
            "check": "lambda ordering sanity",
            "pass_condition": "lambda_b < lambda_p < lambda_k or a written economic explanation of why the node violates the source's stated ordering.",
            "veto_if_fail": "Do not treat node as source-respecting.",
        },
        {
            "check_id": "D393_CHECK_005",
            "check": "BAA measurement dimensionality",
            "pass_condition": "Replace and augment measurement nodes each state observable list, data columns, and measurement-error treatment.",
            "veto_if_fail": "Do not compare likelihood values across different observable sets as if they were same-object.",
        },
        {
            "check_id": "D393_CHECK_006",
            "check": "bounded mechanics only before posterior",
            "pass_condition": "D394 may run parse/setup/loglike/mechanics diagnostics only; no unbounded posterior/MCMC.",
            "veto_if_fail": "Stop and write blocker.",
        },
    ]

    risk_rows = [
        {
            "risk_id": "D393_RISK_001",
            "risk": "private-loan stock scale dominates results",
            "diagnostic": "small vs medium stock sensitivity before any posterior claim",
            "nonclaim": "No structural QE effect-size validation from stock-scale nodes.",
        },
        {
            "risk_id": "D393_RISK_002",
            "risk": "measurement replacement changes the likelihood object",
            "diagnostic": "separate replace and augment nodes with explicit observable-set records",
            "nonclaim": "No direct comparison to published posterior unless same-object route is found.",
        },
        {
            "risk_id": "D393_RISK_003",
            "risk": "Theta/Gamma stabilizer artificially creates determinacy",
            "diagnostic": "stabilizer sensitivity subnodes and finite/PD gates",
            "nonclaim": "No author calibration claim.",
        },
        {
            "risk_id": "D393_RISK_004",
            "risk": "mass-weighted aggregation is too simple",
            "diagnostic": "document residual and observable mismatch; compare to baseline no-borrower mechanics",
            "nonclaim": "No exact borrower-household aggregation claim.",
        },
    ]

    result = {
        "verdict": "D393_APPENDIX_L_APPROXIMATION_NODES_READY_FOR_PACKAGE_LOCAL_SEED_AUTHORING",
        "node_count": len(nodes),
        "dimension_count": len(dimensions),
        "d394_first_node": "D393_NODE_001",
        "exact_appendix_l_authorized": False,
        "d394_scope": "package-local seed authoring and bounded parse/setup/loglike/mechanics diagnostics only",
    }

    write_tsv(RUN / "d393_approximation_dimensions.tsv", dimensions, ["dimension_id", "open_contract", "source_anchor", "approximation_choices", "rationale", "veto"])
    write_tsv(RUN / "d393_candidate_node_matrix.tsv", nodes, ["node_id", "name", "private_loan_stock", "aggregation", "measurement", "stabilizer", "purpose", "claim_boundary", "d394_priority"])
    write_tsv(RUN / "d393_d394_preflight_checklist.tsv", preflight, ["check_id", "check", "pass_condition", "veto_if_fail"])
    write_tsv(RUN / "d393_risk_ledger.tsv", risk_rows, ["risk_id", "risk", "diagnostic", "nonclaim"])
    (RUN / "d393_approximation_node_design_result.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    phase = """# D393 Appendix L Approximation-Node Design Result

Date: 2026-07-03 HKT

Verdict:

```text
D393_APPENDIX_L_APPROXIMATION_NODES_READY_FOR_PACKAGE_LOCAL_SEED_AUTHORING
```

## What D393 Authorizes

D393 authorizes D394 to draft package-local Appendix L approximation seeds and
run bounded parse/setup/loglike/mechanics diagnostics. It does not authorize
posterior sampling or exact Appendix L replication claims.

The first Appendix L node should be
`minimal_borrower_baa_replace_small_stock`: a small private-loan stock share,
mass-weighted borrower/patient aggregation, `BAASpread` replacing the benchmark
`GZSpread` spread observable, and a very small debt-stabilizer wedge.

## Why This Is Legitimate

The nodes are honest approximations after D392 failed to find exact author code
or data contracts. They preserve the official Appendix L anchors while making
the missing choices visible: stock scale, aggregation, measurement, and
stabilization.

## Nonclaims

D393 does not claim author equivalence, posterior replication, Table L/Figure
L.21 replication, paper error, or final BGS completion.
"""
    (D393 / "d393_phase_result.md").write_text(phase, encoding="utf-8")

    readout = """# Senior-PI Readout: D393 Appendix L Node Design

Verdict: `D393_APPENDIX_L_APPROXIMATION_NODES_READY_FOR_PACKAGE_LOCAL_SEED_AUTHORING`.

We now have a bounded Appendix L candidate family for D394. The first candidate
is a small-stock borrower/private-loan model with mass-weighted aggregation and
`BAASpread` replacing benchmark `GZSpread`. It is explicitly an approximation,
not recovered author code.

Next: D394 can author package-local seed copies and run parse/setup/loglike
mechanics diagnostics, with baseline comparator first.
"""
    (D393 / "senior_pi_readout_d393.md").write_text(readout, encoding="utf-8")

    for row in nodes:
        (NODE_CARDS / f"{row['node_id'].lower()}_{row['name']}.md").write_text(
            f"""# {row['node_id']}: {row['name']}

Private-loan stock: {row['private_loan_stock']}

Aggregation: {row['aggregation']}

Measurement: {row['measurement']}

Stabilizer: {row['stabilizer']}

Purpose: {row['purpose']}

Claim boundary: {row['claim_boundary']}
""",
            encoding="utf-8",
        )

    manifest = [
        {"artifact": "run/d393_approximation_dimensions.tsv", "role": "dimension_table"},
        {"artifact": "run/d393_candidate_node_matrix.tsv", "role": "candidate_node_matrix"},
        {"artifact": "run/d393_d394_preflight_checklist.tsv", "role": "d394_preflight_checklist"},
        {"artifact": "run/d393_risk_ledger.tsv", "role": "risk_ledger"},
        {"artifact": "run/d393_approximation_node_design_result.json", "role": "machine_result"},
        {"artifact": "d393_phase_result.md", "role": "phase_result"},
        {"artifact": "senior_pi_readout_d393.md", "role": "senior_pi_readout"},
    ]
    write_tsv(RUN / "d393_artifact_manifest.tsv", manifest, ["artifact", "role"])


if __name__ == "__main__":
    main()
