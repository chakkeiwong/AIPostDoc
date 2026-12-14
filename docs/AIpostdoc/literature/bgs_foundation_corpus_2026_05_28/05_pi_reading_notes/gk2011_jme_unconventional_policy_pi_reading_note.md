# PI Technical Reading Note: GK2011 JME Unconventional Monetary Policy

Target class: `PI_style_technical_reading_notes_review`

Verdict:

```text
PASS_FOR_MS00C_TECHNICAL_READING
```

## Source Identity

```text
source_id: GK2011_JME_UNCONVENTIONAL_POLICY
title: A Model of Unconventional Monetary Policy
authors: Mark Gertler and Peter Karadi
year: 2011
local_path_or_stable_access_record: 01_primary_foundation_candidates/gertler_karadi_2011_jme_unconventional_monetary_policy.pdf; text extract 04_text_extracts/gertler_karadi_2011_jme_unconventional_monetary_policy_pdftotext.txt
reading_status: technically_read_for_step0_foundation_choice
```

## Required Technical Reading Fields

```text
research_question:
Develop a quantitative monetary DSGE model with financial intermediaries and endogenous balance-sheet constraints to evaluate unconventional central bank credit intermediation in a financial crisis, with and without a binding ZLB.

model_primitives:
Lines 147-160 state the baseline: a CEE/SW monetary DSGE core with financial intermediaries, agency constraints, capital-quality shock, nonfinancial goods producers, capital producers, retailers, and conventional/unconventional monetary policy.

household_block:
Lines 163-233 define households with workers and bankers, perfect consumption insurance, habit utility (1), budget constraint (2), marginal utility/labor FOC (3), and consumption-saving Euler (4). Households save via intermediary deposits and possibly government debt; deposits and government debt are perfect-substitute one-period real bonds in equilibrium.

firm_or_intermediary_block:
Lines 234-428 give the financial intermediary block: balance sheet (5), net worth laws (6)-(7), discounted terminal-wealth objective (8), moral-hazard diversion constraint (9), linear value-function form (10)-(11), binding leverage relation (12)-(13), net worth law (14), aggregate private asset demand (15), aggregate net worth split (16)-(18). Lines 488-688 provide production, capital producers, retailers, and Calvo price setting; lines 694-750 cover resource constraints and government policy.

policy_block:
Lines 429-487 define credit policy: the central bank intermediates a fraction of assets by issuing government debt/reserves and lending to nonfinancial firms; it is less efficient at making loans but not balance-sheet constrained. Equations (19)-(20) and the public/private leverage relation show how central bank intermediation expands total funding when private intermediary net worth constrains private intermediation. Lines 716-739 define the Taylor rule, Fisher relation, and credit-policy rule responding to spreads.

constraints_and_timing:
The key constraint is the intermediary incentive constraint `Vjt >= lambda Qt Sjt`, equation (9), which binds under reasonable local parameter values, lines 369-374. The crisis mechanism uses a capital-quality shock that damages intermediary net worth and tightens credit. The ZLB is handled in simulation at lines 1527-1722, not as a general solution/inference framework.

state_variables_and_controls:
Consumption, labor, deposits/bonds, banker net worth, private asset claims, capital price, leverage, capital quality, output, capital utilization, investment, inflation, policy rate, credit-policy fraction, spread, government intermediation.

shock_processes:
Capital-quality shock is the main crisis driver. Monetary policy shock appears in the Taylor rule. Credit policy responds endogenously to spreads in the crisis experiment. The paper does not have the BGS full eleven-shock empirical system.

solution_or_inference_method:
Quantitative DSGE simulation/calibration analysis. The paper evaluates crisis experiments and ZLB cases but is not the BGS nonlinear Bayesian inference method source. No code run.

main_equations_read:
Household (1)-(4); intermediary balance sheet and net worth (5)-(7); objective/incentive/value/leverage (8)-(15); aggregate net worth (16)-(18); credit policy (19)-(20); production/firm/capital/retail equations (21)-(33); resource/government/Taylor/credit-policy equations (34)-(39); ZLB impact discussion lines 1527-1722.

appendix_equations_read_or_not_applicable:
The main text supplies the relevant model equations for Step 0. No separate appendix is required for this note. ZLB experiment text was inspected.

what_the_paper_claims_or_proves:
GK2011 claims central bank credit intermediation can offset private intermediation disruption because the central bank is not balance-sheet constrained, especially when private intermediary constraints tighten; benefits can be enhanced at the ZLB.

what_follows_by_derivation_for_this_project:
GK2011 is the cleanest origin for the bank moral-hazard/leverage channel. The derivation path for BGS should reproduce the household Euler, bank balance sheet, incentive constraint, leverage relation, net worth law, and credit-policy effect before extending to GK2013 long-bond/private-asset LSAPs and SW frictions.

what_remains_empirical_or_unchecked:
Calibration and quantitative crisis magnitudes are not replicated. The exact local solution implementation is not inspected.

mapping_to_project_or_foundation:
Important lineage source, but weaker as BGS's primary foundation than GK2013 because it lacks the two-asset LSAP comparison between private securities and long-term government bonds that BGS uses.

code_or_replication_evidence:
No GK2011 code downloaded. BGS YAML contains corresponding bank net-worth, incentive, spread, and central bank/liquidity mechanisms; static alignment later should use GK2011 as lineage and GK2013/BGS as closer targets.

open_questions_or_blockers:
The earlier `GK2011_NBER_W15275` local artifact is a wrong-paper misfetch and must not be counted. This note uses only the corrected `GK2011_JME_UNCONVENTIONAL_POLICY` source.
```

## Junior-PI Assessment

GK2011 is the mechanism ancestor. A sensible proposal should use it to explain why bank net worth and the incentive constraint matter, then use GK2013 as the closer BGS benchmark for QE across private assets and government bonds.

This note does not certify literature review, foundation prose, thesis progress, Snapshot 08, or empirical validity.
