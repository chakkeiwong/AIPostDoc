#!/usr/bin/env python3
"""Build the complete BGS visual-decision ledger from the section audit."""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path


MASTER_RULES = [
    ("portfolio_feasible_set", r"two-asset feasible-set|binding-boundary geometry|slack versus binding portfolios|Kuhn--Tucker case"),
    ("residual_decomposition", r"decomposition bar|posterior-kernel difference split|likelihood and prior-accounting differences"),
    ("amplitude_axis", r"amplitude axis|0\.15-scale|full-amplitude|larger scales"),
    ("search_region", r"root-distance|admissible region|parameter/root plane|candidate outside"),
    ("economy_cast", r"running-economy cast|small economy.*household.*firm.*bank"),
    ("saving_timeline", r"two-date goods-flow|saving is a physical transfer"),
    ("multiplier_geometry", r"feasible-budget lines|multiplier is the marginal value"),
    ("state_payoff_tree", r"state tree|good-state/bad-state payoff tree|same mean payoff"),
    ("capital_clock", r"capital clock|stock-flow timeline|installation.*next-period capital|capital payoff clock|installed machine|firm-payoff diagram"),
    ("isoquant_cost", r"isoquant|isocost|cost minimization"),
    ("price_vintages", r"price-vintage|price-reset picture|staggered price|reset-price visual|cohort/vintage diagram"),
    ("wage_vintages", r"wage-vintage|wage-setting counterpart|reset-wage|aggregate wage"),
    ("bank_balance_capacity", r"balance sheet.*capacity bar|bank.*balance-sheet.*capacity|asset composition.*capacity|balance-sheet/capacity"),
    ("holder_worlds", r"parallel ownership|holder-swap comparison|frictionless absorption|scarce-bank-capacity absorption|bank-held versus total-asset"),
    ("circular_flow", r"circular-flow|counterparty"),
    ("quarter_clock", r"quarter clock|inherited, learned, chosen|inherited, decided, learned|Repeat the quarter-clock"),
    ("local_linearization", r"nonlinear curve with its tangent|linear approximation"),
    ("future_regime_paths", r"paired.*regime timelines|tomorrow.*binding|future binding spell|future regime matter"),
    ("qe_causal_chain", r"causal chain|opening.*purchase chain|single-purchase route|one dated perturbation through every receiver|QE-arrow"),
    ("foundation_composition", r"GK.*SW.*OBC|composition map|foundations.*BGS|component map"),
    ("experiment_cards", r"experiment cards|five aligned cards|four non-ordinal cards|six scientific-question cards|calculations.*called one|Three Checks That Must Not Be Confused|Three Lower-Bound Candidate Diagnostics"),
    ("equations_to_posterior", r"structural state transition.*measurement|equations become evidence|likelihood.*posterior"),
    ("equation_roles", r"identity.*constraint.*first-order condition.*market clearing|equation.*scientific jobs"),
    ("unit_transform", r"valid arrows to log deviation|zero-baseline.*log|units-conversion|level-to-GDP-share|transformation map"),
    ("reconstruction_cards", r"reconstruction.*reproduction.*structural.*validation|three verbs|What Exactly Are We Trying to Reconstruct"),
    ("candidate_propagation", r"disputed source row|one-row choice|branch.*downstream|ambiguity propagation|first receiver"),
    ("asset_payoff_clock", r"asset-payoff timeline|purchase price.*rental|date-t/date-t\+1 funding|capital and bond gross-return"),
    ("portfolio_feasible_set", r"two-asset feasible-set|binding-boundary geometry|capacity boundary|Kuhn--Tucker"),
    ("bond_yield_bridge", r"coupon timeline.*constant-yield|holding return and constant yield|price.*reported yield"),
    ("fisher_euler_sign", r"Fisher.*Euler|normal policy versus lower-bound|safe real return.*consumption"),
    ("q_investment_bridge", r"required return.*q.*investment|investment-q-capital|price of an installed machine|Investment-.q. Block"),
    ("three_sign_propagation", r"three-sign|investment.*inflation.*consumption|dated causal chain with two branches|macro carrier.*three headline"),
    ("three_rates", r"notional.*actual.*observed|three rate|two parallel rate tracks|rate track"),
    ("guess_solve_verify", r"guess.*solve.*verify|four-step loop|candidate regime sequence"),
    ("rank_coordinates", r"QL|rank-revealing|coordinate panels|column rotation|singular block"),
    ("substitution_ladder", r"substitution ladder|geometric sum|repeated substitution|initial-state propagation.*accumulated forcing|matrix version has the same two pieces|Represent the Same Spell Efficiently"),
    ("spell_timeline", r"three-zone.*timeline|slack-before.*binding-during|spell needs an exit|exit condition"),
    ("stored_spell_map", r"precomputed duration map|stored map|efficient spell maps"),
    ("hidden_state_filter", r"hidden-state prediction|prior.*prediction.*measurement.*update|Kalman-style|one hidden state"),
    ("equation_family_map", r"equation-family dependency|dependency-and-closure|source-order family map|equation families depend"),
    ("payoff_receiver_map", r"payoffs.*into the bank|receiver map from.*SDF|households and firms supply"),
    ("bank_value_recursion", r"bank-value recursion|full bank.*recursion|future payoffs.*discounting|solution dependency graph"),
    ("qe_balance_swap", r"QE purchase through.*balance|Follow One QE Purchase|three-holder before|before/after ownership calculation|twenty-unit holder swap"),
    ("shock_receivers", r"shock.*receiver|shock moves which primitive|state.role map|C\.86--C\.96 As A State|Process Mechanics Behind C\.86|policy-tool states"),
    ("closure_map", r"post-C\.96|closure map|printed equation list becomes a model|full-system commitments"),
    ("liquidity_loop", r"liquidity.*feedback|five-receiver liquidity|liquidity receiver loop|liquidity shadow value"),
    ("candidate_tree", r"candidate tree|binary tree|eight candidates|finite candidate"),
    ("discount_sign", r"discount.*sign|positive and derived.*sign|product-to-linearization|future bank net worth is discounted"),
    ("entrant_base", r"entrant asset|new bank inherit|entrant funds|capitalization responds"),
    ("shock_normalization", r"shock-normalization|two normalizations|coefficient paths.*capital|investment disturbance|normalization change"),
    ("bond_linearization", r"C\.79|coupon.*linear signs|level-to-linear sign|long bond.*pay|Boundary Four"),
    ("shared_evaluator", r"two software boxes|two-evaluator|same candidate.*likelihood|likelihood/prior residual"),
    ("author_replay", r"stored draws|stored-object|author-output|public-object provenance|replay formula"),
    ("regime_margin", r"mask.*notional-rate.*margin|official mask|inequality violations|finite path contradicts"),
    ("issue_to_qe", r"issue-to-QE|mathematical problems re-enter QE|four-break causal|paper-side half"),
    ("wage_anchor", r"efficient household wage|household real wage|consumption/labor marginal utilities|wage gap"),
    ("measurement_transform", r"structural levels become growth|observed series.*transformation|measurement examples|GDP growth.*inflation.*spread"),
    ("appendix_cards", r"Appendix I--L cards|four parallel cards|appendices I--L.*four|Best.Available.*Appendix I--L"),
    ("software_layers", r"compatibility.*model equations|layered stack|software-layer|four-layer software"),
    ("parameter_transform", r"sampler coordinate|unconstrained.*transform.*Jacobian|derived parameters.*covariance"),
    ("diagnostic_tree", r"student.*diagnostic|access, parsing, finite evaluation|diagnose the failing layer"),
    ("evidence_map", r"non-ordinal evidence|positive results.*vetoes|supported restricted objects|evidence matrix|evidence cards"),
    ("posterior_ridge", r"posterior ridge|ridge small multiples|covariance ellipse|broader target distribution"),
    ("object_taxonomy", r"object taxonomy|printed table.*recreated plot|target-object taxonomy|object-by-evidence matrix"),
    ("break_map", r"four break|capital clock.*bank valuation.*liquidity|Where the Reconstruction Still Breaks|liquidity, interest rates, wages, and observations"),
    ("scientific_route", r"scientific calculation route|declared candidate.*generated/observed data|calculation.*transforms"),
    ("amplitude_axis", r"amplitude axis|0\.15-scale|full-amplitude"),
    ("failure_cards", r"layer-specific failure cards|what changed and what did not|issue-to-repair-location"),
    ("search_region", r"root-distance|admissible region|candidate set.*searched"),
    ("matched_inputs", r"matched initial state|residual sequence|two-input path"),
    ("sampler_spec", r"sampler specification cards|captured sampler"),
    ("evidence_lineage", r"candidate.*lineage|evidence objects attached|prohibited cross-branch|technical evidence history"),
    ("gk_source_ribbon", r"GK section/equation ranges|source-path ribbon|seven-stop"),
    ("asset_journey", r"one-long-asset journey|ownership-.*payoff journey|mechanism before the notation"),
    ("bank_exit_branch", r"exit-versus-continuation|household payout.*franchise"),
    ("bank_cohorts", r"surviving bankers and entrants|cohort-flow"),
    ("household_absorption", r"portfolio-adjustment curvature|household absorption|low versus high.*curvature"),
    ("macro_closure", r"macro closure loop|capital price/investment.*asset clearing"),
    ("factor_payments", r"input-output diagram with factor payments|marginal products"),
    ("source_mapping", r"GK-to-BGS|SW equation numbers.*BGS|source-to-receiver|inherited objects"),
    ("macro_carrier", r"macro carrier|financial wedge through investment.*observations|SW macro|Smets--Wouters Medium-Scale Backbone"),
    ("primitive_problem_cards", r"primitive problems|five-card map|final-good demand"),
    ("household_choice_fan", r"household choice fan|budget constraint to four marginal|choice tree.*Euler"),
    ("habit_timeline", r"habit timeline|surplus consumption|habit-utility"),
    ("investment_adjustment", r"investment-adjustment strip|lagged and expected future investment"),
    ("utilization_valve", r"utilization.*valve|installed stock.*effective services|utilization cost"),
    ("resource_allocation", r"100-unit allocation bar|resource constraint.*absorption"),
    ("derivation_roadmap", r"derivation roadmap|four stages.*intertemporal FOC|term collection"),
    ("policy_measurement", r"policy.*measurement map|model counterfactual objects|policy rule.*observable|policy rule and potential output"),
    ("sw_gk_interface", r"SW-to-GK|interface map.*capital payoff|feedback system"),
    ("piecewise_rules", r"piecewise decision rules|two small state-space panels|regime-specific maps"),
    ("backward_induction", r"backward-induction|backward-solution strip|terminal condition.*current solution"),
    ("duration_multiples", r"spell durations zero|k=0 through k=3|duration changes current valuation"),
    ("nk_regimes", r"New Keynesian|Euler and Phillips.*regime|demand-inflation solution"),
    ("matrix_overlay", r"block-matrix overlay|scalar.*matrix positions"),
    ("occbin_bgs", r"BGS-specific OccBin|baseline.*alternative.*notional-rate extractor|paper calculation to OccBin"),
    ("state_control", r"state-control|state/control block|block-matrix partition|inherited state.*current control"),
    ("obc_failure_tree", r"no spell.*multiple spells|equilibrium selection.*failure cases|candidate \(l,k\)"),
    ("method_to_likelihood", r"method route.*transition evaluation.*filtering|OBC solution.*statistical"),
    ("source_order_ribbon", r"source-order ribbon|C\.1--C\.21 progress|nine-stop"),
    ("household_composition", r"two-household composition|aggregation weights"),
    ("budget_flow", r"budget-flow diagram|sources of funds|uses and sources"),
    ("holdings_response", r"holdings versus expected spread|low/high curvature response curves"),
    ("capacity_surface", r"three-dimensional conceptual surface|capacity against net worth"),
    ("ambiguity_chains", r"issue-to-first-receiver|ambiguities generate economic interpretations"),
    ("coherence_tests", r"coherence tests|test cards tied to discounting"),
    ("stronger_evidence", r"stronger evidence|evidence-to-revision|current-evidence-to-stronger|what would change the verdict"),
    ("same_object_stack", r"same-object comparison|same model.*requires|aligned two-implementation checklist"),
    ("implementation_objects", r"implementation-object|software-object map|MOD File Means Economically|file/object.*mathematical role"),
    ("restricted_surface", r"restricted.*silhouette|included blocks.*fixed|full BGS.*needs"),
    ("yaml_mod", r"YAML.*MOD|translation map.*declarations"),
    ("data_order", r"observable.*data mapping|ordering strip"),
    ("reproduction_walk", r"Dynare reproduction walkthrough|open declared files.*run preprocessing"),
    ("mode_geometry", r"mode.*covariance ellipse|short-chain path|posterior-geometry sketch"),
    ("belief_updates", r"belief updates|before/evidence/after|before/new-result/after"),
    ("question_evidence", r"question-to-evidence|questions.*direct evidence"),
    ("ambiguity_reference", r"Live Ambiguity Map|branch-bearing notation map"),
    ("generated_truth", r"generated.data experiment|generator routes|wrong truth|Synthetic Checks|known.truth evidence|Synthetic-Data And Known-Truth"),
    ("replay_exactness", r"replay.*exact|exact structural OBC|author method and OccBin|Author Method Versus OccBin|agree yet still miss|outcome paths.*inequality margins"),
    ("regime_path", r"max operator to a regime path|notional-rate path crossing|lower.bound qualification"),
    ("max_system", r"generic max-constraint|linear equilibrium system and the max constraint"),
    ("financial_row_ladder", r"financial linear rows|guide to the financial linear rows|row.by.row ladder for C\.69|row.by.row ladder for C\.78|valuation into aggregates|C\.69--C\.85 carry"),
    ("endogenous_qe", r"endogenous QE rule|QE Rule Extension"),
    ("fiscal_clearing", r"fiscal policy.*resource use.*asset clearing|Fiscal Policy, Resource Use|goods and asset clearing"),
    ("candidate_construction", r"Alternative Specifications Are Constructed|candidate construction|candidate specifications"),
    ("notation_harmonization", r"notation harmonization|notation.*delta"),
    ("mcmc_landscape", r"MCMC and mechanics|short-chain trace.*larger.*posterior|one seed.*limited draw"),
    ("missing_link", r"published objects without same-object|missing-link map|absent sampler.*data.*equation"),
    ("source_provenance", r"official source objects|provenance map from official|input lineage"),
    ("first_year_map", r"First-Year Reader Map|six-node mechanism map"),
    ("bad_return_steps", r"Bad-return sign table|six-step downward"),
    ("price_wage_recursions", r"Pricing and wage recursion|pricing.*wage.*black boxes"),
    ("risk_premium_units", r"Risk-Premium Units|deposit wedge.*same units"),
    ("scientific_statement_cards", r"Six Different Scientific Statements|six non-ordinal cards"),
    ("result_consequences", r"What each result would change|result-to-next-question"),
]


DECISION_MASTER_OVERRIDES = {
    "D040": "substitution_ladder",
    "D047": "qe_balance_swap",
    "D051": "price_wage_recursions",
    "D053": "financial_row_ladder",
    "D054": "candidate_tree",
    "D057": "entrant_base",
    "D059": "bond_linearization",
    "D087": "same_object_stack",
    "D095": "appendix_cards",
    "D099": "break_map",
    "D126": "macro_carrier",
    "D136": "policy_measurement",
    "D140": "q_investment_bridge",
    "D169": "experiment_cards",
    "D185": "fiscal_clearing",
    "D188": "financial_row_ladder",
    "D190": "financial_row_ladder",
    "D192": "shock_receivers",
    "D193": "shock_receivers",
    "D195": "endogenous_qe",
    "D197": "candidate_construction",
    "D204": "experiment_cards",
    "D211": "replay_exactness",
    "D219": "implementation_objects",
    "D224": "generated_truth",
    "D229": "appendix_cards",
    "D245": "generated_truth",
    "D254": "regime_margin",
    "D279": "q_investment_bridge",
    "D287": "occbin_bgs",
    "D289": "substitution_ladder",
}


def parse_adds(path: Path) -> list[dict]:
    lines = path.read_text(encoding="utf-8").splitlines()
    headings: dict[int, str] = {}
    rows: list[dict] = []
    i = 0
    while i < len(lines):
        heading = re.match(r"^(#{2,6})\s+(.+)$", lines[i])
        if heading:
            depth = len(heading.group(1))
            headings[depth] = heading.group(2).strip()
            headings = {k: v for k, v in headings.items() if k <= depth}
        if lines[i].startswith("**ADD"):
            start_line = i + 1
            paragraph = [lines[i].strip()]
            i += 1
            while i < len(lines) and lines[i].strip():
                paragraph.append(lines[i].strip())
                i += 1
            text = " ".join(paragraph)
            priority_match = re.match(r"\*\*ADD,\s+(Essential|Useful|Optional)", text)
            priority = priority_match.group(1) if priority_match else "Unclassified"
            question = re.search(r"Reader question:\s*(.*?)(?:\?\s+Form:|\?\s+Main message:|Form:|Main message:)", text)
            message = re.search(r"Main message:\s*(.*?)(?:\s+Placement:|$)", text)
            form = re.search(r"Form:\s*(.*?)(?:\s+Main message:|\s+Placement:|$)", text)
            rows.append({
                "decision_id": f"D{len(rows) + 1:03d}",
                "audit_line": start_line,
                "heading_path": " > ".join(headings[k] for k in sorted(headings)),
                "heading": headings[max(headings)] if headings else "",
                "priority": priority,
                "reader_question": question.group(1).strip() + "?" if question else "",
                "main_message": message.group(1).strip() if message else "",
                "form": form.group(1).strip() if form else "",
                "audit_text": text,
            })
            continue
        i += 1
    return rows


def master_for(row: dict) -> str:
    if row["decision_id"] in DECISION_MASTER_OVERRIDES:
        return DECISION_MASTER_OVERRIDES[row["decision_id"]]
    # Classify from the requested visual and message. Broad chapter titles such
    # as "Where the reconstruction breaks" must not swallow a local amplitude
    # axis, search geometry, or residual decomposition into a chapter overview.
    haystack = " ".join((row["form"], row["main_message"], row["audit_text"]))
    for master, pattern in MASTER_RULES:
        if re.search(pattern, haystack, flags=re.IGNORECASE):
            return master
    slug = re.sub(r"[^a-z0-9]+", "_", row["heading"].lower()).strip("_")
    return "specific_" + slug[:60]


def classify(rows: list[dict]) -> None:
    first_actual: dict[str, str] = {}
    placement = 0
    for index, row in enumerate(rows, 1):
        row["master_visual_id"] = master_for(row)
        text = row["audit_text"]
        chapter_scale = "at chapter scale" in text
        scene_reconciliation = index >= 268
        scene_shared = index >= 274
        retained = "already present" in text.lower()

        chapter_shared = chapter_scale and "should serve as" in text.lower()
        if index == 265:
            # The audit makes this optional only if the superseded D446 section
            # remains public. It is deliberately suppressed in the live report.
            placement += 1  # Reserve P191 so later stable placement IDs do not shift.
            row["disposition"] = "conditional_omission"
            row["placement_id"] = ""
        elif chapter_shared:
            row["disposition"] = "shared_placement"
            row["placement_id"] = ""
        elif (scene_shared and index not in {277, 300}) or index in {272, 273}:
            row["disposition"] = "shared_placement"
            row["placement_id"] = ""
        elif retained:
            row["disposition"] = "retained_existing_visual"
            row["placement_id"] = ""
        elif row["priority"] == "Useful" and re.search(
            r"\b(reuse|repeat|adaptation|adapted)\b", text, re.IGNORECASE
        ):
            row["disposition"] = "cross_reference"
            row["placement_id"] = ""
        else:
            placement += 1
            row["placement_id"] = f"P{placement:03d}"
            reuse = bool(re.search(r"\b(reuse|repeat|adaptation|adapted)\b", text, re.IGNORECASE))
            if row["master_visual_id"] not in first_actual:
                row["disposition"] = "new_master"
                first_actual[row["master_visual_id"]] = row["placement_id"]
            elif reuse or scene_reconciliation:
                row["disposition"] = "adapted_or_exact_reuse"
            else:
                row["disposition"] = "local_variant"
        row["first_use_placement"] = first_actual.get(row["master_visual_id"], "")
        row["source_file"] = "pending_exact_anchor"
        row["insertion_anchor"] = row["heading"]
        row["bridge_prose_required"] = row["disposition"] not in {"shared_placement", "retained_existing_visual"}
        row["implementation_state"] = (
            "omitted_condition_not_met"
            if row["disposition"] == "conditional_omission"
            else "pending"
        )
        row["rendered_inspection"] = "pending"

    # Some audit rows request a useful recurrence before the master receives
    # its first standalone placement. Resolve those rows after the full pass.
    first_by_master = {
        row["master_visual_id"]: row["placement_id"]
        for row in rows
        if row["disposition"] == "new_master" and row["placement_id"]
    }
    for row in rows:
        if not row["first_use_placement"]:
            row["first_use_placement"] = first_by_master.get(row["master_visual_id"], "")


def write_outputs(rows: list[dict], json_path: Path, md_path: Path) -> None:
    json_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps(rows, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")
    dispositions = Counter(row["disposition"] for row in rows)
    masters = {row["master_visual_id"] for row in rows if row["first_use_placement"]}
    placements = [row for row in rows if row["placement_id"]]
    unmatched = sorted(master for master in masters if master.startswith("specific_"))
    lines = [
        "# BGS Visual Decision Ledger",
        "",
        "Generated from the complete section-by-section audit.  A row records an",
        "editorial obligation, not automatically a new diagram.",
        "",
        "## Reconciliation",
        "",
        f"- ADD decisions: {len(rows)}",
        f"- Distinct master concepts with an actual placement: {len(masters)}",
        f"- Rendered placements planned: {len(placements)}",
    ]
    for key, value in sorted(dispositions.items()):
        lines.append(f"- {key.replace('_', ' ').title()}: {value}")
    lines.extend(["", f"- Unclassified one-off master concepts: {len(unmatched)}", "", "## Decisions", ""])
    for row in rows:
        lines.extend([
            f"### {row['decision_id']}: {row['heading_path']}",
            "",
            f"- Audit line: {row['audit_line']}",
            f"- Priority: {row['priority']}",
            f"- Master: `{row['master_visual_id']}`",
            f"- Disposition: `{row['disposition']}`",
            f"- Placement: `{row['placement_id'] or 'shared_or_existing'}`",
            f"- First use: `{row['first_use_placement'] or 'resolved_by_later_or_existing_placement'}`",
            f"- Reader question: {row['reader_question'] or 'Inherited from the parent audit decision.'}",
            f"- Main message: {row['main_message'] or 'Specified by the referenced master visual.'}",
            f"- Source anchor: `{row['source_file']} :: {row['insertion_anchor']}`",
            f"- State: `{row['implementation_state']}`; rendered inspection: `{row['rendered_inspection']}`",
            "",
        ])
    md_path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("audit", type=Path)
    parser.add_argument("--json", required=True, type=Path)
    parser.add_argument("--md", required=True, type=Path)
    args = parser.parse_args()
    rows = parse_adds(args.audit)
    if len(rows) != 306:
        raise SystemExit(f"expected 306 ADD decisions, found {len(rows)}")
    classify(rows)
    write_outputs(rows, args.json, args.md)


if __name__ == "__main__":
    main()
