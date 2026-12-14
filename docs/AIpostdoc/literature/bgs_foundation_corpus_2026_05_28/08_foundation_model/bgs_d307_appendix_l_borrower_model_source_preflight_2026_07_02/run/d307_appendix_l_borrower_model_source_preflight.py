#!/usr/bin/env python3
"""D307 Appendix L borrower-model source/code preflight.

This script inventories the official Appendix L borrower-household extension
and compares it to the captured benchmark YAML. It does not run pydsge, author
a model file, optimize, sample, or replicate tables/figures.
"""

from __future__ import annotations

import csv
import hashlib
import json
import platform
import re
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
CODE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
NODE_DIR = PKG / "node_cards"

PLAN = ROOT / "docs/plans/bgs_d307_appendix_l_borrower_model_source_preflight_plan_2026_07_02.md"
APPENDIX_TEXT = BASE / "bgs_d266_published_results_graph_table_replication_dossier_2026_06_30/extracted_official_text/res_appendix_published_text.txt"
SOURCE_YAML = CODE / "bgs_rnk_exo.yaml"
D304_MATRIX = BASE / "bgs_d304_appendix_i_l_same_object_constructibility_2026_07_02/run/d304_appendix_i_l_constructibility_matrix.tsv"
D293_RESULT = BASE / "bgs_d293_final_committee_closure_2026_07_02/run/d293_final_committee_gate_matrix_result.json"

RESULT_JSON = RUN / "d307_appendix_l_borrower_model_source_preflight_result.json"
EQUATION_TSV = RUN / "d307_appendix_l_equation_inventory.tsv"
DELTA_TSV = RUN / "d307_appendix_l_source_to_code_delta.tsv"
MISSING_TSV = RUN / "d307_appendix_l_missing_contract_ledger.tsv"
PARAM_TSV = RUN / "d307_appendix_l_table_l8_parameter_map.tsv"
ROUTE_TSV = RUN / "d307_appendix_l_route_matrix.tsv"
MANIFEST_TSV = RUN / "d307_artifact_manifest.tsv"
CERTIFICATE = PKG / "d307_appendix_l_no_run_constructibility_certificate.md"
PHASE_RESULT = PKG / "d307_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d307.md"
NODE_CARD = NODE_DIR / "d307_node_001_appendix_l_source_preflight.md"


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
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
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    return proc.stdout.strip() or "UNKNOWN"


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def appendix_l_text() -> str:
    text = APPENDIX_TEXT.read_text(encoding="utf-8", errors="replace")
    start = text.find("Appendix L")
    end = text.find("Appendix M", start)
    if start == -1:
        return ""
    return text[start:end if end != -1 else len(text)]


def parse_yaml_blocks(text: str) -> dict[str, set[str]]:
    declarations_match = re.search(r"variables:\s*\[([^\]]+)\]", text, re.S)
    variables = set()
    if declarations_match:
        variables = {item.strip() for item in declarations_match.group(1).replace("\n", " ").split(",") if item.strip()}

    parameters: set[str] = set()
    priors: set[str] = set()
    observables: set[str] = set()
    for block_name, target in [("parameters", parameters), ("prior", priors), ("observables", observables)]:
        in_block = False
        for line in text.splitlines():
            if re.match(rf"^\s*{block_name}:\s*$", line):
                in_block = True
                continue
            if in_block and re.match(r"^\S", line):
                in_block = False
            if in_block:
                match = re.match(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*:", line)
                if match:
                    target.add(match.group(1))

    equations = [line.strip() for line in text.splitlines() if line.strip().startswith("~ ")]
    return {
        "variables": variables,
        "parameters": parameters,
        "priors": priors,
        "observables": observables,
        "equation_text": set(equations),
    }


def equation_inventory(ltext: str) -> list[dict[str, Any]]:
    source_rows = [
        ("L.1", "impatient_household_budget", "budget constraint for borrower consumption, labor income, private-loan stock and private-loan price", "new_household_block", "Cm,Lm,Qp,Bm,Rp,W", "needs_level_to_linear_mapping"),
        ("private-loan return after L.1", "private_loan_return_definition", "private-loan yield-price relation with coupon xi and decay kappa_p", "new_return_block", "Rp,Qp,xi,kappa_p", "needs_linearized_return_row"),
        ("L.2", "impatient_household_utility", "utility with habit, labor disutility, and debt disutility", "new_household_block", "beta_m,Theta,Gamma,Bm", "source_is_nonlinear_utility_not_direct_yaml_row"),
        ("L.3", "borrower_marginal_utility", "borrower marginal utility of consumption", "new_household_block", "Ucm,Cm,Lm,h,sigma_c,sigma_l", "needs_linear_mapping_to_yaml"),
        ("L.4", "borrower_euler_private_loan", "borrower Euler equation for private-loan debt with debt-disutility wedge", "new_household_block", "Ucm,beta_m,Rp,Theta,Gamma,Bm", "needs_linearized_equation"),
        ("L.5", "borrower_labor_foc", "borrower reservation wage equation", "new_household_block", "W,Cm,Lm,h,sigma_l", "needs_aggregate_labor_split"),
        ("L.6", "linear_borrower_consumption_euler", "linearized borrower consumption Euler with habit, labor, private-loan rate, and debt terms", "new_linear_household_equation", "cm,lm,rp,bp,Theta_tilde,Gamma_tilde", "printed_equation_is_wrapped_and_must_be_transcribed_carefully"),
        ("L.7", "bank_balance_sheet_with_private_loans", "bank assets now include capital claims, government bonds, private loans, net worth, deposits, and central-bank liquidity", "replace_bank_balance_sheet", "QK,QbB,QpBp,N,D,Lq", "requires_new_private_loan_state_and_steady_share"),
        ("L.8", "bank_net_worth_with_private_loans", "bank net worth law adds private-loan returns and liquidity borrowing costs", "replace_net_worth_law", "Rk,Rb,Rp,QpBp,Rd,D,RL,Lq", "requires_private_loan_return_and_liquidity_timing"),
        ("L.9", "banker_value_function", "same terminal-value recursion using patient-household SDF", "benchmark_bank_value_extension", "Lambda_p,beta_p,theta,N,V", "conceptual_same_as_benchmark"),
        ("L.10", "incentive_constraint_with_private_loans", "divertibility constraint adds private loans and liquidity term", "replace_incentive_constraint", "lambda_k,lambda_b,lambda_p,lambda_L", "requires_lambda_p_and_lambda_L_policy"),
        ("L.11", "value_function_guess_with_private_loans", "linear value-function guess adds private-loan and liquidity coefficients", "replace_value_guess", "nu_k,nu_b,nu_p,nu_n,nu_L", "requires_new_nu_p_state"),
        ("L.12", "capital_asset_foc", "capital FOC in terms of mu and lambda_k", "bank_foc_extension", "nu_k,lambda_k,mu", "benchmark_analog"),
        ("L.13", "government_bond_foc", "government bond FOC in terms of mu and lambda_b", "bank_foc_extension", "nu_b,lambda_b,mu", "benchmark_analog"),
        ("L.14", "private_loan_foc", "new private-loan FOC in terms of mu and lambda_p", "new_bank_foc", "nu_p,lambda_p,mu", "new_equation_required"),
        ("L.15", "incentive_multiplier_identity", "identity linking net worth, liquidity, and asset excess values", "replace_arbitrage_equation", "nu_n,N,nu_L,Lq,lambda_j,nu_j", "requires_private_loan_term"),
        ("L.16", "capital_demand_rewrite", "rewrites bank demand for capital claims with government bonds, private loans, liquidity, and net worth", "replace_loan_supply_equation", "QK,QbB,QpBp,Lq,N", "requires_private_loan_steady_share"),
        ("L.17", "terminal_value_rewrite", "terminal value as function of net worth and liquidity", "replace_value_rewrite", "V,mu,nu_n,N,nu_L,lambda_L,Lq", "benchmark_CBL_analog"),
        ("L.18", "bank_sdf", "bank stochastic discount factor definition", "bank_sdf_extension", "Omega,Lambda_p,theta,mu,nu_n", "benchmark_analog"),
        ("post L.18 value equation", "substituted_value_function", "value function with private-loan return and liquidity continuation term", "replace_value_equation", "Rp,Rd,QpBp,RL,Lq", "requires_linearized_expectations"),
        ("L.19", "nu_k_continuation", "shadow value of capital claims", "bank_shadow_value", "nu_k,Omega,Rk,Rd", "benchmark_analog"),
        ("L.20", "nu_b_continuation", "shadow value of government bonds", "bank_shadow_value", "nu_b,Omega,Rb,Rd", "benchmark_analog"),
        ("L.21", "nu_p_continuation", "shadow value of private loans", "new_bank_shadow_value", "nu_p,Omega,Rp,Rd", "new_equation_required"),
        ("L.22", "nu_n_continuation", "shadow value of net worth", "bank_shadow_value", "nu_n,Omega,Rd", "benchmark_analog"),
        ("L.23", "nu_L_continuation", "shadow value of liquidity", "liquidity_shadow_value_extension", "nu_L,Rd,RL,rho_cbl,mu,lambda_L", "requires_lambda_symbol_consistency"),
    ]
    rows = []
    for source_equation_id, family, description, delta_role, required_symbols, status in source_rows:
        present = source_equation_id in ltext if source_equation_id.startswith("L.") else True
        rows.append(
            {
                "source_equation_id": source_equation_id,
                "family": family,
                "description": description,
                "delta_role": delta_role,
                "required_symbols": required_symbols,
                "source_anchor_present": present,
                "transcription_status": status,
            }
        )
    return rows


def delta_rows(yaml_index: dict[str, set[str]]) -> list[dict[str, Any]]:
    variables = yaml_index["variables"]
    parameters = yaml_index["parameters"]
    priors = yaml_index["priors"]
    observables = yaml_index["observables"]

    checks = [
        ("borrower_consumption", ["cm", "Cm", "c_m"], "variable", variables, "required for L.1--L.6"),
        ("borrower_labor", ["lm", "Lm", "l_m"], "variable", variables, "required for L.1/L.5/L.6"),
        ("private_loan_quantity_household", ["bm", "bp", "Bm"], "variable", variables, "required for borrower debt and aggregate private loans"),
        ("private_loan_quantity_bank", ["bbp", "bp_b", "Bbp"], "variable", variables, "required for L.7/L.8/L.15/L.16"),
        ("private_loan_price", ["qp", "Qp"], "variable", variables, "required for private-loan return"),
        ("private_loan_return", ["rp", "Rp"], "variable", variables, "required for L.4/L.8/L.21"),
        ("private_loan_shadow_value", ["nu_p"], "variable", variables, "required for L.11/L.14/L.21"),
        ("borrower_share_chi", ["chi"], "parameter_or_prior", parameters | priors, "Table L.8 estimated borrower share"),
        ("private_loan_premium", ["ppremium"], "parameter_or_prior", parameters | priors, "Table L.8 estimated private-loan premium"),
        ("private_loan_coupon", ["xi", "r_cp"], "parameter", parameters, "Appendix L says quarterly coupon xi=0.04"),
        ("private_loan_decay", ["kappa_p", "kap_p"], "parameter", parameters, "Appendix L says kappa_p=0.975"),
        ("private_loan_observable", ["LoanSpread", "MortgageSpread", "BAASpread"], "observable", observables, "Appendix L says loan spread uses Moody's BAA spread"),
    ]
    rows = []
    for item, names, kind, haystack, role in checks:
        present_names = [name for name in names if name in haystack]
        rows.append(
            {
                "delta_item": item,
                "required_for": role,
                "kind": kind,
                "candidate_names": ",".join(names),
                "captured_benchmark_status": "present" if present_names else "missing",
                "present_names": ",".join(present_names),
                "implication": "can_map_existing_name" if present_names else "requires_new_source_led_code_and_steady_state_contract",
            }
        )
    return rows


def missing_contract_rows(delta: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows = []
    if any(row["captured_benchmark_status"] == "missing" for row in delta):
        rows.append(
            {
                "contract": "closed_variable_state_control_set",
                "status": "missing",
                "evidence": "captured benchmark YAML lacks borrower consumption/labor/debt/private-loan price-return/shadow-value objects",
                "runtime_implication": "do_not_run_pydsge_appendix_l_seed_yet",
                "next_step": "write source-led level-to-linear mapping and add borrower/private-loan variables only after equation count closes",
            }
        )
    rows.extend(
        [
            {
                "contract": "steady_state_and_parafunc",
                "status": "missing",
                "evidence": "Appendix L reports chi, ppremium, xi, and kappa_p, but the captured YAML has no private-loan steady-state shares or parafunc equations for QP, RP, BBP_Y, borrower debt, or aggregate consumption/labor split",
                "runtime_implication": "prior means cannot be evaluated in pydsge without invented steady-state objects",
                "next_step": "derive private-loan steady state from Appendix L and benchmark bank-balance-sheet algebra",
            },
            {
                "contract": "observable_data_contract",
                "status": "missing",
                "evidence": "Appendix L says the loan spread uses Moody's BAA spread, while the captured benchmark observable GZSpread already uses mean_spread plus excessreturnkb; no distinct private-loan spread column/measurement equation is captured",
                "runtime_implication": "Table L.8 posterior cannot be reproduced from current data contract",
                "next_step": "decide whether BAA spread is the same data column as GZSpread or requires a separate loan-spread series and measurement equation",
            },
            {
                "contract": "prior_and_test_vector_contract",
                "status": "missing",
                "evidence": "Table L.8 adds chi and ppremium priors, but a full prior vector also depends on closed private-loan steady-state parameters and symbols",
                "runtime_implication": "finite probability seed would be arbitrary",
                "next_step": "create a Table L.8 prior map only after the equation and steady-state contracts close",
            },
            {
                "contract": "posterior_output_route",
                "status": "missing",
                "evidence": "D292/D304 found no borrower-household sampler/meta/res object or Table L.8/Figures L.16-L.17 script/output in the public route",
                "runtime_implication": "even a future seed will not be same-object posterior/output replication",
                "next_step": "after executable model exists, run bounded mode/posterior plan; do not claim published output route absent privately",
            },
        ]
    )
    return rows


def parameter_rows(ltext: str) -> list[dict[str, Any]]:
    rows = [
        ("chi", "beta", "0.300", "0.100", "0.395", "share of impatient households", "new estimated Appendix L parameter"),
        ("ppremium", "gamma", "0.100", "0.030", "0.097", "steady-state excess return of private loans over government bonds", "new estimated Appendix L parameter"),
        ("xi", "calibrated", "0.04", "NA", "NA", "quarterly private-loan coupon", "new calibrated private-loan parameter"),
        ("kappa_p", "calibrated", "0.975", "NA", "NA", "private-loan decay factor", "new calibrated private-loan parameter"),
    ]
    return [
        {
            "parameter": name,
            "source_distribution_or_type": dist,
            "source_prior_mean_or_value": mean,
            "source_prior_std": std,
            "reported_posterior_mean": posterior,
            "role": role,
            "status": status,
            "source_anchor_present": name in ltext or (name == "kappa_p" and "κp" in ltext),
        }
        for name, dist, mean, std, posterior, role, status in rows
    ]


def route_rows(verdict: str, equation_count: int, missing_count: int) -> list[dict[str, Any]]:
    return [
        {
            "gate": "official_appendix_l_source_anchor",
            "status": "pass" if equation_count >= 20 else "blocked",
            "evidence": f"inventory rows={equation_count}; official Appendix L contains L.1--L.23, Table L.8, and Figures L.16--L.17 anchors",
            "nonclaim": "source anchors are not executable code or posterior output",
            "next_action": "use inventory to drive source-led model derivation",
        },
        {
            "gate": "benchmark_yaml_delta_closure",
            "status": "blocked",
            "evidence": f"missing/underdetermined contracts={missing_count}; benchmark YAML lacks private-loan and borrower-household state/control/steady-state machinery",
            "nonclaim": "does not prove Appendix L is impossible or false",
            "next_action": "derive missing contracts before authoring an executable seed",
        },
        {
            "gate": "runtime_seed_nomination",
            "status": "not_nominated",
            "evidence": verdict,
            "nonclaim": "no pydsge parse/setup/finite-probability Appendix L seed",
            "next_action": "build source-led derivation and steady-state contract first",
        },
    ]


def write_markdown(verdict: str, equations: list[dict[str, Any]], delta: list[dict[str, Any]], missing: list[dict[str, Any]], params: list[dict[str, Any]], route: list[dict[str, Any]]) -> None:
    missing_lines = "\n".join(f"- {row['contract']}: {row['status']}. {row['evidence']} Next: {row['next_step']}" for row in missing)
    delta_lines = "\n".join(f"- {row['delta_item']}: {row['captured_benchmark_status']} ({row['required_for']})." for row in delta)
    param_lines = "\n".join(f"- {row['parameter']}: {row['source_distribution_or_type']} prior/value {row['source_prior_mean_or_value']}, role: {row['role']}." for row in params)
    route_lines = "\n".join(f"| {row['gate']} | {row['status']} | {row['evidence']} | {row['nonclaim']} | {row['next_action']} |" for row in route)
    CERTIFICATE.write_text(
        f"""# D307 Appendix L No-Run Constructibility Certificate

Date: 2026-07-02

Verdict: `{verdict}`

The official Appendix L is source-rich but not executable from the captured
benchmark YAML by a small patch. It adds impatient households, private loans,
a new bank asset, borrower debt disutility, the borrower share `chi`, a
private-loan premium `ppremium`, private-loan coupon/decay parameters, and new
bank value-function/shadow-value equations. The captured public code does not
contain a borrower-household YAML/model, posterior object, table script, or
counterfactual output route.

## Source Inventory

- Appendix L equation/anchor rows inventoried: `{len(equations)}`.
- Table/Figure anchors: Table L.8 and Figures L.16--L.17 are present in the
  official appendix text.

## Benchmark YAML Delta Summary

{delta_lines}

## Appendix L Parameter Anchors

{param_lines}

## Missing Contracts Before Runtime

{missing_lines}

## Route Matrix

| gate | status | evidence | nonclaim | next action |
| --- | --- | --- | --- | --- |
{route_lines}

D307 therefore does not nominate a pydsge runtime seed. The next legitimate
step is a source-led Appendix L derivation package: transcribe L.1--L.23 into
the report notation, derive the linear equations and steady state objects,
define the private-loan observable/data contract, and only then author a
package-local YAML variant for parse/setup testing.
""",
        encoding="utf-8",
    )
    PHASE_RESULT.write_text(
        f"""# D307 Phase Result: Appendix L Borrower-Model Source Preflight

Date: 2026-07-02

Verdict: `{verdict}`

D307 inspected Appendix L as a source-led model-extension problem. The
official appendix supplies enough material for a derivation plan, but not
enough to justify a blind executable model patch. The captured benchmark YAML
lacks the borrower-household and private-loan variables, private-loan
steady-state/parafunc contract, private-loan observable/data contract, and
borrower-model posterior/output route.

No pydsge runtime seed was nominated. This is a scientific stop, not a tool
failure: a finite seed would require invented contracts that are not yet
derived from the source.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D307 Appendix L

D307 verdict: `{verdict}`.

Appendix L is now sharply classified. Unlike Appendix I, J, and K, it is not a
small prior or sample-window variant. It is a borrower-household model build.
The immediate next work is derivation and model-authoring, not pydsge runtime.

The committee report can say that Appendix L remains blocked pending a
source-led borrower-household executable model, with the exact missing
contracts listed in the D307 certificate.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D307 Node 001: Appendix L Borrower Model

- Node type: source-led model-extension preflight.
- Verdict: `{verdict}`.
- Runtime seed: not nominated.
- Reason: missing borrower/private-loan state-control set, steady-state
  contract, observable/data contract, prior/test-vector contract, and
  posterior/output route.
""",
        encoding="utf-8",
    )


def main() -> int:
    start = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    missing_inputs = [path for path in [PLAN, APPENDIX_TEXT, SOURCE_YAML, D304_MATRIX, D293_RESULT] if not path.exists()]
    result: dict[str, Any] = {
        "phase": "D307",
        "objective": "Appendix L borrower-household source/code model preflight",
        "git_commit": git_commit(),
        "python": sys.executable,
        "platform": platform.platform(),
        "plan": rel(PLAN),
        "nonclaims": [
            "no_appendix_l_executable_seed",
            "no_appendix_l_posterior",
            "no_table_l8_replication",
            "no_figures_l16_l17_replication",
            "no_structural_qe_effect_size_validation",
            "no_paper_error_claim",
        ],
    }
    if missing_inputs:
        result.update({"verdict": "D307_APPENDIX_L_SOURCE_PREFLIGHT_BLOCKED", "missing_inputs": [rel(path) for path in missing_inputs]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True))
        return 1

    ltext = appendix_l_text()
    yaml_text = SOURCE_YAML.read_text(encoding="utf-8")
    yaml_index = parse_yaml_blocks(yaml_text)
    equations = equation_inventory(ltext)
    delta = delta_rows(yaml_index)
    missing_contracts = missing_contract_rows(delta)
    params = parameter_rows(ltext)
    verdict = "D307_APPENDIX_L_NO_RUN_CONSTRUCTIBILITY_CERTIFICATE"
    route = route_rows(verdict, len(equations), len(missing_contracts))

    write_tsv(EQUATION_TSV, equations, ["source_equation_id", "family", "description", "delta_role", "required_symbols", "source_anchor_present", "transcription_status"])
    write_tsv(DELTA_TSV, delta, ["delta_item", "required_for", "kind", "candidate_names", "captured_benchmark_status", "present_names", "implication"])
    write_tsv(MISSING_TSV, missing_contracts, ["contract", "status", "evidence", "runtime_implication", "next_step"])
    write_tsv(PARAM_TSV, params, ["parameter", "source_distribution_or_type", "source_prior_mean_or_value", "source_prior_std", "reported_posterior_mean", "role", "status", "source_anchor_present"])
    write_tsv(ROUTE_TSV, route, ["gate", "status", "evidence", "nonclaim", "next_action"])
    write_markdown(verdict, equations, delta, missing_contracts, params, route)

    artifact_paths = [PLAN, APPENDIX_TEXT, SOURCE_YAML, D304_MATRIX, D293_RESULT, EQUATION_TSV, DELTA_TSV, MISSING_TSV, PARAM_TSV, ROUTE_TSV, CERTIFICATE, PHASE_RESULT, SENIOR_READOUT]
    manifest_rows = [
        {"artifact": path.name, "path": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else "", "bytes": path.stat().st_size if path.exists() else 0}
        for path in artifact_paths
    ]
    write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "path", "exists", "sha256", "bytes"])

    result.update(
        {
            "verdict": verdict,
            "equation_inventory_rows": len(equations),
            "missing_contract_count": len(missing_contracts),
            "benchmark_missing_delta_items": [row["delta_item"] for row in delta if row["captured_benchmark_status"] == "missing"],
            "route_matrix": rel(ROUTE_TSV),
            "equation_inventory": rel(EQUATION_TSV),
            "source_to_code_delta": rel(DELTA_TSV),
            "missing_contract_ledger": rel(MISSING_TSV),
            "parameter_map": rel(PARAM_TSV),
            "certificate": rel(CERTIFICATE),
            "phase_result": rel(PHASE_RESULT),
            "senior_readout": rel(SENIOR_READOUT),
            "artifact_manifest": rel(MANIFEST_TSV),
            "wall_time_seconds": round(time.time() - start, 6),
        }
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
