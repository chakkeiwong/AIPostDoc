# PI Technical Reading Note: GK2013 IJCB QE 1 vs. 2 vs. 3

Target class: `PI_style_technical_reading_notes_review`

Verdict:

```text
PASS_FOR_MS00C_TECHNICAL_READING
```

## Source Identity

```text
source_id: GK2013_IJCB_QE123
title: QE 1 vs. 2 vs. 3...: A Framework for Analyzing Large-Scale Asset Purchases as a Monetary Policy Tool
authors: Mark Gertler and Peter Karadi
year: 2013
local_path_or_stable_access_record: 01_primary_foundation_candidates/gertler_karadi_2013_qe_1_2_3.pdf; text extract 04_text_extracts/gertler_karadi_2013_qe_1_2_3_pdftotext.txt
reading_status: technically_read_for_step0_foundation_choice
```

## Required Technical Reading Fields

```text
research_question:
Explain LSAP/QE as central bank intermediation in a New Keynesian model with banking limits to arbitrage, private securities, long-term government bonds, and a ZLB-relevant policy environment.

model_primitives:
Lines 297-326 define the framework as a New Keynesian model with banks transferring funds to firms and the government, agency frictions limiting bank funding, central bank asset purchases of private securities and long-term bonds, habit formation, and investment adjustment costs. The paper abstracts from some SW medium-scale frictions for parsimony.

household_block:
Lines 343-439 define identical households with workers and bankers, perfect consumption insurance, habit utility (1), budget constraint (2), labor supply FOC (3), and saving Euler (4). Deposits and short government debt are one-period riskless real bonds.

firm_or_intermediary_block:
The bank block is central. Lines 441-739 define bank assets, returns on private securities (5) and long-term bonds (6), balance sheet (7), net worth law (8), banker objective (9), diversion incentive constraint (10), augmented discount factor (11), excess-return conditions (12)-(13), portfolio/leverage restriction (14)-(15), marginal value of net worth (16), aggregate constraint (17), and aggregate net worth law (18). Production and firm blocks appear at lines 1179-1493: intermediate goods technology (29), labor demand (30), returns/profits (31)-(32), capital producers (33)-(34), Calvo retailers (35)-(37), government budget (38), Taylor/Fisher equations (39)-(40), LSAP processes (41), resource constraint (42), and market clearing (43)-(44).

policy_block:
Lines 773-917 define central bank asset purchases. The central bank buys private loans and/or long-term government bonds, finances them with short-term riskless debt/reserves, is not balance-sheet constrained, and faces asset-specific efficiency costs. Equations (19)-(22) show the central bank balance sheet, asset-market/bank-constraint effects, and relative excess-return relation. Lines 1421-1471 define government policy, Taylor/Fisher equations, and crisis LSAP fractions for private securities and long-term government bonds.

constraints_and_timing:
Banks hold long-term assets and fund with short-term liabilities. The agency constraint requires banker continuation value to exceed divertible assets, equation (10). When it binds, bank asset demand is limited by net worth, equation (17). Household direct security holding with transaction costs is introduced at lines 921-1050 and creates incomplete arbitrage outside banks. The ZLB is a policy environment motivating LSAPs, but the paper's central equations are not primarily an OBC solution paper.

state_variables_and_controls:
Household consumption, labor, deposits; banker net worth, deposits, private securities, long-term bonds, leverage/portfolio constraint, shadow multiplier, excess returns; capital stock, investment, q, bond price, inflation, policy rate, asset-purchase shares, government budget, output and labor.

shock_processes:
The main financial shock lineage is a capital-quality/asset-return shock in the production block, lines 1237-1241, and crisis LSAP processes. The paper uses crisis experiments rather than the SW seven-shock empirical system. BGS later adds many SW/BGS shocks and QE/liquidity processes.

solution_or_inference_method:
The paper is a quantitative DSGE model used for crisis/LSAP simulations. It is not the OBC/inference-method source for BGS. It supplies economic structure and comparative QE mechanics; BGS supplies Bayesian nonlinear estimation and OBC treatment from Boehl/Boehl-Strobel.

main_equations_read:
Household (1)-(4); private-security return (5); long-bond return (6); bank balance sheet/net worth/objective/incentive (7)-(10); augmented SDF and excess-return conditions (11)-(13); portfolio/leverage restriction (14)-(17); net worth evolution (18); central bank balance sheet and total security constraint (19)-(22); direct household holdings (23)-(25); production, q, Calvo, government, Taylor/Fisher, LSAP, resource, and market clearing (29)-(45).

appendix_equations_read_or_not_applicable:
The primary model equations are in the main text sections inspected. No separate appendix was required for the Step 0 foundation choice.

what_the_paper_claims_or_proves:
GK2013 claims LSAPs work when private intermediation is balance-sheet constrained; private-security purchases have stronger effects than government-bond purchases because bank arbitrage limits differ by asset; LSAP effects depend heavily on ZLB conditions; and central bank intermediation need not be more efficient than private intermediation to matter.

what_follows_by_derivation_for_this_project:
GK2013 gives the canonical derivation target for BGS's distinctive mechanism: bank incentive constraint -> leverage/portfolio restriction -> positive excess returns -> QE balance-sheet intervention -> asset-price and excess-return effects -> investment/output/inflation consequences once embedded in SW nominal frictions. It is therefore the strongest primary benchmark candidate.

what_remains_empirical_or_unchecked:
The exact numerical crisis simulations and calibration tables were not replicated. The paper's simpler macro environment omits some SW frictions that BGS restores.

mapping_to_project_or_foundation:
Primary foundation candidate. BGS explicitly says it combines SW and GK and Appendix C.3 builds on GK2013. GK2013 is closer than GK2011 because it models both private securities and long-term government bonds as LSAP targets, matching the BGS government-bond/private-asset split.

code_or_replication_evidence:
No GK2013 code was downloaded. BGS YAML statically contains a GK2013-like bank block, long-bond return, bank holdings of government bonds and capital claims, QE market-clearing equations, and QE rules.

open_questions_or_blockers:
If the benchmark model is GK2013, the derivation should state where BGS deviates: SW frictions, richer shocks, ZLB/OBC solution, Fed balance sheet observables, liquidity injections, and empirical estimation. Direct code for GK2013 is absent; use BGS YAML as target alignment, not as GK code.
```

## Junior-PI Assessment

GK2013 is the strongest primary benchmark because it is the nearest canonical paper for the economic mechanism BGS wants: LSAPs operate through bank balance-sheet constraints and asset-specific arbitrage limits. SW is the chassis; GK2013 is the spine.

This note does not certify literature review, foundation prose, thesis progress, Snapshot 08, or empirical validity.
