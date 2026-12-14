#!/usr/bin/env python3
"""Build D391 source-led Appendix L construction contracts.

This script is deliberately contract-only.  It reads the D307 source preflight
tables and the captured benchmark YAML as evidence, then writes the missing
model-authoring contracts needed before a future package-local runtime seed.
"""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
CORPUS = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
D307 = CORPUS / "08_foundation_model/bgs_d307_appendix_l_borrower_model_source_preflight_2026_07_02/run"
D391 = CORPUS / "08_foundation_model/bgs_d391_appendix_l_source_led_model_construction_2026_07_03"
RUN = D391 / "run"
NODE_CARDS = D391 / "node_cards"
YAML = CORPUS / "03_code_and_replication_sources/bgs_rnk_exo.yaml"
DATA = CORPUS / "03_code_and_replication_sources/BGS_est_data.csv"
SOURCE_TEXT = CORPUS / "04_text_extracts/bgs_qe_primary_pdftotext.txt"


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, str]], fieldnames: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, delimiter="\t", fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({key: row.get(key, "") for key in fieldnames})


def source_line_window(start: int, end: int) -> str:
    lines = SOURCE_TEXT.read_text(encoding="utf-8", errors="replace").splitlines()
    window = []
    for idx in range(start - 1, min(end, len(lines))):
        text = re.sub(r"\s+", " ", lines[idx]).strip()
        if text:
            window.append(f"{idx + 1}: {text}")
    return " | ".join(window)


def yaml_contains(pattern: str) -> bool:
    return re.search(pattern, YAML.read_text(encoding="utf-8"), flags=re.MULTILINE) is not None


def main() -> None:
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)

    equation_inventory = read_tsv(D307 / "d307_appendix_l_equation_inventory.tsv")
    source_delta = read_tsv(D307 / "d307_appendix_l_source_to_code_delta.tsv")
    missing_contracts = read_tsv(D307 / "d307_appendix_l_missing_contract_ledger.tsv")
    parameter_map = read_tsv(D307 / "d307_appendix_l_table_l8_parameter_map.tsv")

    yaml_text = YAML.read_text(encoding="utf-8")

    variable_rows = [
        {
            "contract_id": "D391_VAR_001",
            "object": "borrower consumption",
            "candidate_yaml_name": "cm",
            "source_anchor": "Appendix L.1--L.6: Cm,t is borrower consumption",
            "source_status": "source_present",
            "benchmark_yaml_status": "missing" if not yaml_contains(r"\bcm\b") else "present_candidate",
            "construction_role": "new endogenous variable in borrower Euler, budget, labor FOC, and aggregate consumption split",
            "required_equations": "L.1,L.3,L.4,L.5,L.6 plus aggregate consumption identity",
            "runtime_status": "contract_open",
            "blocker_or_next_step": "Need aggregate consumption equation tying patient and borrower consumption to the measured aggregate C.",
        },
        {
            "contract_id": "D391_VAR_002",
            "object": "borrower labor",
            "candidate_yaml_name": "lm",
            "source_anchor": "Appendix L.1,L.3,L.5,L.6: Lm,t is borrower labor",
            "source_status": "source_present",
            "benchmark_yaml_status": "missing" if not yaml_contains(r"\blm\b") else "present_candidate",
            "construction_role": "new endogenous variable in borrower utility, wage equation, and aggregate labor split",
            "required_equations": "L.1,L.3,L.5,L.6 plus aggregate labor identity",
            "runtime_status": "contract_open",
            "blocker_or_next_step": "Need source-consistent split between patient workers and borrower workers in aggregate labor.",
        },
        {
            "contract_id": "D391_VAR_003",
            "object": "borrower private-loan stock",
            "candidate_yaml_name": "bm",
            "source_anchor": "Appendix L.1,L.4,L.6: Bm,t^p appears in household budget, debt disutility, and Euler equation",
            "source_status": "source_present",
            "benchmark_yaml_status": "missing" if not yaml_contains(r"\bbm\b") else "present_candidate",
            "construction_role": "new borrower debt state/control with stationarity wedge",
            "required_equations": "L.1,L.4,L.6 and market clearing with bank private-loan asset",
            "runtime_status": "contract_open",
            "blocker_or_next_step": "Need steady-state borrower debt scale or a source-backed normalization tying household debt to bank private loans.",
        },
        {
            "contract_id": "D391_VAR_004",
            "object": "bank private-loan asset",
            "candidate_yaml_name": "bbp",
            "source_anchor": "Appendix L.7,L.8,L.10,L.11,L.15,L.16: Bb,t^p is bank asset",
            "source_status": "source_present",
            "benchmark_yaml_status": "missing" if not yaml_contains(r"\bbbp\b") else "present_candidate",
            "construction_role": "new bank asset entering balance sheet, net worth, incentive constraint, and leverage",
            "required_equations": "L.7,L.8,L.10,L.11,L.15,L.16 plus private-loan market clearing",
            "runtime_status": "contract_open",
            "blocker_or_next_step": "Need source-backed BBP_Y or borrower-loan share and leverage definition extension.",
        },
        {
            "contract_id": "D391_VAR_005",
            "object": "private-loan price",
            "candidate_yaml_name": "qp",
            "source_anchor": "Private-loan return equation after L.1",
            "source_status": "source_present",
            "benchmark_yaml_status": "missing" if not yaml_contains(r"\bqp\b") else "present_candidate",
            "construction_role": "new price object for long-term private loans",
            "required_equations": "private-loan return definition, L.7,L.8,L.10,L.11,L.15,L.16",
            "runtime_status": "contract_derivable_conditional",
            "blocker_or_next_step": "Steady price follows QP = xi/(RP-kappa_p) if steady RP is fixed by ppremium and benchmark RB.",
        },
        {
            "contract_id": "D391_VAR_006",
            "object": "private-loan return",
            "candidate_yaml_name": "rp",
            "source_anchor": "Private-loan return equation after L.1 and L.21",
            "source_status": "source_present",
            "benchmark_yaml_status": "missing" if not yaml_contains(r"\brp\b") else "present_candidate",
            "construction_role": "new return object for borrower Euler and bank shadow value",
            "required_equations": "private-loan return definition,L.4,L.8,L.21",
            "runtime_status": "contract_derivable_conditional",
            "blocker_or_next_step": "Steady RP can be set to RB + ppremium/100 if ppremium units match Table L prose; this unit convention must be audited.",
        },
        {
            "contract_id": "D391_VAR_007",
            "object": "private-loan bank shadow value",
            "candidate_yaml_name": "nu_p",
            "source_anchor": "Appendix L.11,L.14,L.21",
            "source_status": "source_present",
            "benchmark_yaml_status": "missing" if not yaml_contains(r"\bnu_p\b") else "present_candidate",
            "construction_role": "new bank continuation value coefficient",
            "required_equations": "L.14,L.21",
            "runtime_status": "contract_derivable_conditional",
            "blocker_or_next_step": "Steady NU_P = betabar*OM*(RP-R) by L.21; lambda_p follows L.14 if MU is benchmark-consistent.",
        },
    ]

    equation_rows = []
    for src in equation_inventory:
        eqid = src["source_equation_id"]
        family = src["family"]
        role = src["delta_role"]
        if eqid in {"L.1", "L.3", "L.4", "L.5", "L.6"}:
            yaml_target = "add borrower household block near benchmark consumption/wage equations"
            status = "source_present_linearization_partial" if eqid == "L.6" else "source_present_needs_linearization_or_mapping"
        elif eqid in {"L.7", "L.8", "L.10", "L.11", "L.15", "L.16", "post L.18 value equation"}:
            yaml_target = "replace/extend benchmark bank balance-sheet, net-worth, incentive, and loan-supply rows"
            status = "source_present_needs_steady_share"
        elif eqid in {"L.14", "L.21"}:
            yaml_target = "add private-loan bank FOC/shadow-value row"
            status = "source_present_new_bank_equation"
        elif eqid in {"private-loan return after L.1"}:
            yaml_target = "add long-term private-loan return equation analogous to government bond return"
            status = "source_present_linearizable"
        else:
            yaml_target = "benchmark analog or continuation identity"
            status = "source_present_benchmark_analog"
        hard_blocker = "no" if status.startswith("source_present") else "yes"
        if eqid in {"L.1", "L.5", "L.6", "L.7", "L.8", "L.15", "L.16"}:
            hard_blocker = "yes_until_split_and_steady_shares_close"
        equation_rows.append(
            {
                "contract_id": f"D391_EQ_{len(equation_rows)+1:03d}",
                "source_equation_id": eqid,
                "family": family,
                "source_delta_role": role,
                "yaml_add_or_replace_target": yaml_target,
                "source_to_runtime_status": status,
                "hard_blocker": hard_blocker,
                "notes": src["transcription_status"],
            }
        )

    steady_rows = [
        {
            "contract_id": "D391_SS_001",
            "object": "RP steady private-loan return",
            "formula_or_needed_object": "RP = RB + ppremium/100, conditional on ppremium being measured in percentage points like `mean_spread`",
            "provenance": "Appendix L.2 states ppremium is the steady-state excess return of private loans over government bonds; benchmark YAML uses RB = R + mean_term_spread/100.",
            "status": "derivable_conditional_unit_audit",
            "runtime_implication": "Can seed RP only after confirming ppremium unit convention against table/source values.",
            "next_step": "Compare Table L posterior ppremium = 0.097 to benchmark spread conventions; likely percentage-point units.",
        },
        {
            "contract_id": "D391_SS_002",
            "object": "QP steady private-loan price",
            "formula_or_needed_object": "QP = xi / (RP - kappa_p)",
            "provenance": "Private-loan price/yield relation after L.1 at steady state: RP = (xi + kappa_p QP)/QP.",
            "status": "derivable_if_RP_closed",
            "runtime_implication": "Can seed private-loan price once RP, xi, and kappa_p are fixed.",
            "next_step": "Use xi=0.04 and kappa_p=0.975 from Appendix L.2.",
        },
        {
            "contract_id": "D391_SS_003",
            "object": "NU_P steady private-loan shadow value",
            "formula_or_needed_object": "NU_P = betabar * OM * (RP - R)",
            "provenance": "Appendix L.21 mirrors benchmark YAML NU_K and NU_B definitions.",
            "status": "derivable_if_RP_closed",
            "runtime_implication": "Can add parafunc row once RP is closed.",
            "next_step": "Extend benchmark NU_B/NU_K algebra with private loans.",
        },
        {
            "contract_id": "D391_SS_004",
            "object": "lambda_p private-loan divertibility",
            "formula_or_needed_object": "lambda_p = NU_P * (1 + MU) / MU, using L.14 in steady state",
            "provenance": "Appendix L.14 states nu_p = lambda_p * mu/(1+mu). Benchmark YAML defines MU = NU_K/(LAMB_K-NU_K).",
            "status": "derivable_if_MU_and_NU_P_closed",
            "runtime_implication": "Can derive a lambda_p parafunc; must check it also satisfies authors' stated prior ordering lambda_b < lambda_p < lambda_k.",
            "next_step": "Evaluate order under benchmark means; if order fails, revisit ppremium units or MU inheritance.",
        },
        {
            "contract_id": "D391_SS_005",
            "object": "BBP_Y or borrower private-loan stock share",
            "formula_or_needed_object": "Missing source-backed loan stock/GDP or bank private-loan asset share",
            "provenance": "Appendix L.7--L.16 use QP*BBP and Bm but Appendix L.2 reports only chi, ppremium, xi, and kappa_p.",
            "status": "source_omitted_hard_blocker",
            "runtime_implication": "Cannot close balance sheet, leverage, bank net worth, or aggregate market clearing without a private-loan quantity scale.",
            "next_step": "Search author code or data construction for mortgage/BAA/private-loan stock normalization; otherwise construct a clearly labeled approximation node.",
        },
        {
            "contract_id": "D391_SS_006",
            "object": "aggregate consumption split",
            "formula_or_needed_object": "C = (1-chi)*C_patient + chi*Cm or equivalent steady-state share equation",
            "provenance": "Appendix L says mass chi impatient and 1-chi patient households, but does not print aggregate resource or measurement equations for the split.",
            "status": "source_implied_but_not_runtime_closed",
            "runtime_implication": "Borrower variables cannot be connected to GDP/consumption observables without a precise aggregate identity and steady consumption shares.",
            "next_step": "Use mass-weighted aggregation only as a labeled hypothesis unless author code/source gives exact normalization.",
        },
        {
            "contract_id": "D391_SS_007",
            "object": "aggregate labor split",
            "formula_or_needed_object": "L = (1-chi)*L_patient + chi*Lm or equivalent",
            "provenance": "Appendix L states both worker patient households and impatient households supply labor but omits aggregate labor row.",
            "status": "source_implied_but_not_runtime_closed",
            "runtime_implication": "Wage/labor equations underdetermine patient and borrower labor without aggregation and labor-market normalization.",
            "next_step": "Use mass-weighted aggregation only as a labeled hypothesis unless author code/source gives exact normalization.",
        },
        {
            "contract_id": "D391_SS_008",
            "object": "Theta/Gamma debt-disutility calibration",
            "formula_or_needed_object": "Theta very small; Gamma set to ensure stability of private debt",
            "provenance": "Appendix L.1 text after L.6.",
            "status": "source_qualitative_hard_blocker_for_exact_replication",
            "runtime_implication": "An executable seed can choose a numerical stabilizer only as a local approximation, not exact author replication.",
            "next_step": "Search author code or supplementary calibration; otherwise create explicit stabilizer-node choices before runtime.",
        },
    ]

    observable_rows = [
        {
            "contract_id": "D391_OBS_001",
            "observable": "benchmark `GZSpread`",
            "source_statement": "Benchmark YAML maps GZSpread to mean_spread + excessreturnkb.",
            "benchmark_yaml_status": "present",
            "appendix_l_status": "not explicitly the private-loan observable",
            "runtime_status": "not_sufficient_for_appendix_l_same_object",
            "next_step": "Do not reuse GZSpread as the loan-spread observable without a source row equating it to Moody's BAA/private-loan spread.",
        },
        {
            "contract_id": "D391_OBS_002",
            "observable": "Moody's BAA/private-loan spread",
            "source_statement": "Appendix L.2 states: 'As observable for the loan spread for capital assets, we use Moody's BAA spread in the estimation.'",
            "benchmark_yaml_status": "data column `BAASpread` exists in BGS_est_data.csv, but no distinct BAA/private-loan observable is declared in captured YAML",
            "appendix_l_status": "source_present_measurement_underspecified",
            "runtime_status": "measurement_equation_blocker_for_same_object_posterior",
            "next_step": "Decide whether Appendix L replaces `GZSpread` with `BAASpread`, augments the observable list, or contains a source-text label ambiguity.",
        },
        {
            "contract_id": "D391_OBS_003",
            "observable": "aggregate consumption and labor",
            "source_statement": "Appendix L adds patient/impatient households but does not print observable aggregation equations.",
            "benchmark_yaml_status": "benchmark has Cons and Lab observables using c and l",
            "appendix_l_status": "requires aggregate split contract",
            "runtime_status": "hard_blocker_until_aggregation_closed",
            "next_step": "Close mass-weighted aggregate equations and steady-state weights before a seed can target benchmark observables.",
        },
    ]

    prior_rows = []
    for param in parameter_map:
        name = param["parameter"]
        if name == "chi":
            status = "source_present_prior_but_d307_anchor_false"
            next_step = "Use beta(mean=0.3,var/std field ambiguous in source prose); audit whether pydsge prior parameter expects std or variance."
        elif name == "ppremium":
            status = "source_present_prior_conditional_units"
            next_step = "Use gamma(mean=0.100,std=0.030) only after confirming percentage-point scaling in parafunc."
        elif name in {"xi", "kappa_p"}:
            status = "source_present_calibration"
            next_step = "Add calibrated parameters if D392 is authorized."
        else:
            status = "unknown"
            next_step = "Inspect source."
        prior_rows.append(
            {
                "contract_id": f"D391_PRIOR_{len(prior_rows)+1:03d}",
                "parameter": name,
                "source_distribution_or_type": param["source_distribution_or_type"],
                "source_prior_mean_or_value": param["source_prior_mean_or_value"],
                "source_prior_std": param["source_prior_std"],
                "reported_posterior_mean": param["reported_posterior_mean"],
                "runtime_status": status,
                "test_vector_implication": next_step,
            }
        )

    runtime_rows = [
        {
            "gate_id": "D391_GATE_001",
            "gate": "closed Appendix L variable/state/control set",
            "status": "fail",
            "evidence": "Borrower and private-loan variables are source-present but absent from benchmark YAML; aggregate split and private-loan market-clearing normalizations are not source-closed.",
            "d392_implication": "D392 cannot be exact same-object seed; only a labeled approximation-node seed is possible unless source/code closes the missing rows.",
        },
        {
            "gate_id": "D391_GATE_002",
            "gate": "steady-state/parafunc closure",
            "status": "partial_fail",
            "evidence": "RP, QP, NU_P, and lambda_p are conditionally derivable; BBP_Y/private-loan quantity share, aggregate shares, and Theta/Gamma numeric stabilizer remain source-omitted.",
            "d392_implication": "Package-local runtime remains blocked for exact Appendix L. Next executable node would need explicit approximation choices.",
        },
        {
            "gate_id": "D391_GATE_003",
            "gate": "observable/data closure",
            "status": "fail",
            "evidence": "Appendix L names Moody's BAA spread; captured YAML has only GZSpread measurement. No distinct BAA/private-loan data route is captured.",
            "d392_implication": "Same-object posterior/Table L/Figure L.21 replication is blocked even if a mechanical model seed is drafted.",
        },
        {
            "gate_id": "D391_GATE_004",
            "gate": "prior/test vector closure",
            "status": "partial_fail",
            "evidence": "chi, ppremium, xi, kappa_p are mapped; full test vector depends on private-loan stock, aggregate split, and stabilizer choices.",
            "d392_implication": "No finite probability seed should be treated as author-equivalent until the missing steady-state objects are chosen and labeled.",
        },
        {
            "gate_id": "D391_GATE_005",
            "gate": "D392 runtime authorization",
            "status": "blocked_exact_authorized_approximation_node_only",
            "evidence": "Contracts identify a constructive bridge but leave hard source omissions for exact runtime.",
            "d392_implication": "Create D392 only as source-backed approximation-node design or first search author code/data for BBP_Y, BAA observable, and Theta/Gamma.",
        },
    ]

    result = {
        "verdict": "D391_APPENDIX_L_SOURCE_CONTRACTS_PARTIAL_STEADY_STATE_OR_OBSERVABLE_BLOCKER",
        "source_window": source_line_window(5653, 6034),
        "source_delta_rows": len(source_delta),
        "missing_contract_rows_from_d307": len(missing_contracts),
        "equation_rows": len(equation_rows),
        "variable_rows": len(variable_rows),
        "steady_state_rows": len(steady_rows),
        "observable_rows": len(observable_rows),
        "prior_rows": len(prior_rows),
        "runtime_gate_rows": len(runtime_rows),
        "key_blockers": [
            "private-loan stock/share normalization BBP_Y or equivalent",
            "aggregate patient/borrower consumption and labor split",
        "Moody's BAA/private-loan measurement equation route",
            "Theta/Gamma numeric stabilizer choice",
        ],
        "next_frontier": "D392 should first search/inspect author code and data for the missing Appendix L contracts; if absent, it may draft explicitly labeled approximation nodes, not exact author replication.",
    }

    write_tsv(
        RUN / "d391_appendix_l_variable_contract.tsv",
        variable_rows,
        [
            "contract_id",
            "object",
            "candidate_yaml_name",
            "source_anchor",
            "source_status",
            "benchmark_yaml_status",
            "construction_role",
            "required_equations",
            "runtime_status",
            "blocker_or_next_step",
        ],
    )
    write_tsv(
        RUN / "d391_appendix_l_equation_block_contract.tsv",
        equation_rows,
        [
            "contract_id",
            "source_equation_id",
            "family",
            "source_delta_role",
            "yaml_add_or_replace_target",
            "source_to_runtime_status",
            "hard_blocker",
            "notes",
        ],
    )
    write_tsv(
        RUN / "d391_appendix_l_steady_state_parafunc_contract.tsv",
        steady_rows,
        [
            "contract_id",
            "object",
            "formula_or_needed_object",
            "provenance",
            "status",
            "runtime_implication",
            "next_step",
        ],
    )
    write_tsv(
        RUN / "d391_appendix_l_observable_data_contract.tsv",
        observable_rows,
        [
            "contract_id",
            "observable",
            "source_statement",
            "benchmark_yaml_status",
            "appendix_l_status",
            "runtime_status",
            "next_step",
        ],
    )
    write_tsv(
        RUN / "d391_appendix_l_prior_test_vector_contract.tsv",
        prior_rows,
        [
            "contract_id",
            "parameter",
            "source_distribution_or_type",
            "source_prior_mean_or_value",
            "source_prior_std",
            "reported_posterior_mean",
            "runtime_status",
            "test_vector_implication",
        ],
    )
    write_tsv(
        RUN / "d391_runtime_gate.tsv",
        runtime_rows,
        ["gate_id", "gate", "status", "evidence", "d392_implication"],
    )

    (RUN / "d391_appendix_l_source_led_contracts_result.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )

    phase_result = f"""# D391 Appendix L Source-Led Model Construction Result

Date: 2026-07-03 HKT

Verdict:

```text
{result["verdict"]}
```

## What D391 Closed

D391 converts the D307 no-run Appendix L certificate into a constructive model
contract.  The official Appendix L source supplies a real borrower/private-loan
extension: borrower budget and Euler equations, private-loan pricing, an
expanded bank balance sheet and net-worth law, a private-loan incentive
constraint term, and the new private-loan bank shadow-value equation.

Several steady-state objects are conditionally derivable:

- `RP = RB + ppremium/100`, if `ppremium` follows the benchmark percentage-point
  spread convention;
- `QP = xi / (RP - kappa_p)`;
- `NU_P = betabar * OM * (RP - R)`;
- `lambda_p = NU_P * (1 + MU) / MU`.

These are useful, source-led construction rows for a future seed.

## What Remains Blocking

Exact Appendix L runtime remains blocked because the source/captured-code record
still lacks:

- a private-loan stock or balance-sheet share such as `BBP_Y`;
- source-closed aggregate patient/borrower consumption and labor split equations;
- a measurement-equation route for the Moody's BAA/private-loan spread.  The
  local data file contains `BAASpread`, but the captured YAML still declares
  only the benchmark `GZSpread` spread observable;
- numerical `Theta` and `Gamma` stabilizer choices for borrower debt.

Therefore D391 does not authorize an exact author-equivalent Appendix L
pydsge/Dynare run.

## Next Justified Frontier

The next source-backed step is D392:

1. search/inspect any available author code, data files, notebooks, or
   supplementary records for `BBP_Y`, borrower/private-loan variables, BAA
   spread data, and `Theta`/`Gamma`;
2. if those are absent, create explicit approximation hypothesis nodes for the
   missing contracts before any runtime seed;
3. only after that, draft a package-local Appendix L YAML/Dynare seed with
   nonclaims.

## Nonclaims

D391 does not claim Appendix L posterior replication, Figure L.21 replication,
Table L replication, exact author code recovery, paper error, structural
QE/CBL effect-size validation, or final BGS completion.
"""
    (D391 / "d391_phase_result.md").write_text(phase_result, encoding="utf-8")

    readout = f"""# Senior-PI Readout: D391 Appendix L

Verdict: `{result["verdict"]}`.

D391 made Appendix L more concrete but did not make it executable as an exact
same-object replication.  We can derive the private-loan price/return and
private-loan bank shadow-value algebra conditionally from Appendix L and the
benchmark bank algebra.  The remaining hard blockers are the private-loan stock
scale, aggregate patient/borrower measurement split, Moody's BAA measurement
equation route, and debt-stabilizer calibration.  The local data file contains
`BAASpread`; the missing part is the Appendix L model/observable wiring, not
the raw data column.

Recommended next action: D392 should inspect/search source code and data for
those four missing contracts.  If they cannot be found, the only legitimate
runtime work is an explicitly labeled approximation-node seed, not an exact
Appendix L replication.
"""
    (D391 / "senior_pi_readout_d391.md").write_text(readout, encoding="utf-8")

    node_card = """# D391 Node Card: Appendix L Source-Led Construction

Node: Appendix L borrowing-household/private-loan extension.

Status: partially constructed, exact runtime blocked.

Evidence:

- Official Appendix L equations L.1--L.23.
- D307 equation inventory and missing-contract ledger.
- Captured benchmark `bgs_rnk_exo.yaml`.

Decision:

- Keep the node alive.
- Do not run it as an exact author-equivalent seed.
- Expand D392 toward author-code/data search for missing contracts or explicit
  approximation hypotheses.
"""
    (NODE_CARDS / "d391_node_001_appendix_l_source_led_construction.md").write_text(
        node_card, encoding="utf-8"
    )

    manifest_rows = [
        {"artifact": str(path.relative_to(D391)), "role": role}
        for path, role in [
            (RUN / "d391_appendix_l_variable_contract.tsv", "variable_state_control_contract"),
            (RUN / "d391_appendix_l_equation_block_contract.tsv", "equation_block_contract"),
            (RUN / "d391_appendix_l_steady_state_parafunc_contract.tsv", "steady_state_parafunc_contract"),
            (RUN / "d391_appendix_l_observable_data_contract.tsv", "observable_data_contract"),
            (RUN / "d391_appendix_l_prior_test_vector_contract.tsv", "prior_test_vector_contract"),
            (RUN / "d391_runtime_gate.tsv", "runtime_gate"),
            (RUN / "d391_appendix_l_source_led_contracts_result.json", "machine_result"),
            (D391 / "d391_phase_result.md", "phase_result"),
            (D391 / "senior_pi_readout_d391.md", "senior_pi_readout"),
            (NODE_CARDS / "d391_node_001_appendix_l_source_led_construction.md", "node_card"),
        ]
    ]
    write_tsv(RUN / "d391_artifact_manifest.tsv", manifest_rows, ["artifact", "role"])


if __name__ == "__main__":
    main()
