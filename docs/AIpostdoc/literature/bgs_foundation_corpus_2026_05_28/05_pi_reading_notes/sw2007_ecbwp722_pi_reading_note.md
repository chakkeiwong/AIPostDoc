# PI Technical Reading Note: SW2007 ECB WP 722

Target class: `PI_style_technical_reading_notes_review`

Verdict:

```text
PASS_FOR_MS00C_TECHNICAL_READING
```

## Source Identity

```text
source_id: SW2007_ECBWP722
title: Shocks and Frictions in US Business Cycles: A Bayesian DSGE Approach
authors: Frank Smets and Rafael Wouters
year: 2007
local_path_or_stable_access_record: 01_primary_foundation_candidates/smets_wouters_2007_ecbwp722.pdf; text extract 04_text_extracts/smets_wouters_2007_ecbwp722_pdftotext.txt
reading_status: technically_read_for_step0_foundation_choice
```

## Required Technical Reading Fields

```text
research_question:
Build and estimate a medium-scale New Keynesian DSGE model with empirically important real/nominal frictions and seven structural shocks for US business-cycle dynamics.

model_primitives:
The model overview at lines 309-343 states the core primitives: CEE/SW medium-scale DSGE; households with external habit, differentiated labor and wage monopoly power; capital accumulation with adjustment costs; variable capital utilization; differentiated goods; Calvo price and wage setting with indexation; Kimball aggregators; balanced-growth detrending; seven shocks matched to seven observables.

household_block:
Appendix lines 5136-5381 give the household decision problem: choose consumption, hours, bonds, investment, capital utilization, and capital subject to budget and capital accumulation. The budget includes a bond premium wedge and capital utilization costs; FOCs include marginal utility, labor, bond Euler, investment, capital, utilization, and Tobin's Q.

firm_or_intermediary_block:
No financial intermediary block in the baseline SW paper. Final goods producers use a Kimball aggregator, lines 4801-4872. Intermediate goods producers use Cobb-Douglas technology and cost-minimization, lines 4874-4990. Price setters solve a Calvo/Kimball problem, lines 4991-5134. Labor unions and packers generate the wage Phillips curve, lines 5383-5655.

policy_block:
The linearized Taylor rule is equation (14), lines 654-681, with interest-rate smoothing and responses to inflation, output gap, and output-gap growth. Appendix government policies are at lines 5657-5747. The original SW2007 model does not impose a ZLB or QE; BGS adds those features.

constraints_and_timing:
The model is log-linearized around a steady-state balanced growth path, lines 340-343. Capital installed today becomes effective with a one-quarter lag, lines 481-487. The model uses a flexible-price-and-wage natural-output concept to define the output gap, lines 673-706 and Appendix lines 5751-5756.

state_variables_and_controls:
Equations (1)-(14), lines 344-687, determine output, consumption, investment, q, capital services, capital, utilization, rental rate, price markup, inflation, wage markup, real wage, labor, and policy rate. Appendix decision variables include consumption, bonds, investment, utilization, capital, wages, and prices.

shock_processes:
Seven disturbances are listed at lines 682-687: TFP, investment-specific technology, risk premium, exogenous spending, price markup, wage markup, and monetary policy. The text gives processes for spending lines 369-373, risk premium lines 418-420, investment lines 448-450, productivity lines 465-472, price markup lines 570-575, wage markup lines 650-653, and monetary policy lines 679-681.

solution_or_inference_method:
SW uses a linear rational-expectations system estimated with Bayesian methods. Lines 693-751 give observables and measurement equations, posterior mode maximization, and Metropolis-Hastings posterior simulation. For this Step 0 task, this is read as model/inference context only; no estimation is run.

main_equations_read:
Linearized model equations (1)-(14), lines 344-687; measurement equation (15), lines 712-747; appendix decision problems and equilibrium conditions, lines 4797-5775, especially household FOCs and price/wage-setting problems.

appendix_equations_read_or_not_applicable:
Appendix sections 1.1-1.7 were inspected in text extract lines 4797-5775. The extract notes a full steady-state/linearization appendix was available upon request, lines 359-360; it is not in the local PDF and remains unavailable in this corpus.

what_the_paper_claims_or_proves:
SW claims the medium-scale DSGE with many frictions and seven shocks can fit US macro dynamics using Bayesian estimation and can identify the roles of shocks and frictions. It provides the canonical empirical macro backbone for many later policy models.

what_follows_by_derivation_for_this_project:
For BGS foundation work, SW supplies the nonfinancial and nominal-rigidity block: resource constraint, habit Euler, investment/q, production, utilization, price Phillips curve, wage Phillips curve, Taylor rule, and observables. BGS Appendix C explicitly states that, except for a few asset-return/portfolio equations, its nonfinancial linearized block is identical to SW.

what_remains_empirical_or_unchecked:
Posterior estimates, marginal likelihoods, and shock decompositions are not being replicated. The unavailable full derivation appendix is a limitation if we later require source-grounded derivations of every SW coefficient.

mapping_to_project_or_foundation:
SW is necessary but insufficient as primary foundation. It gives the macro chassis BGS uses, but it lacks banks, QE, long-bond/private-asset purchases, and ZLB/OBC estimation. It should be a backbone source paired with GK2013.

code_or_replication_evidence:
No SW-specific code was downloaded in this Step 0 corpus. The BGS YAML statically shows SW-like equations for marginal cost, utilization, investment, consumption Euler, price/wage Phillips curves, capital accumulation, flexible-price block, shocks, and observables.

open_questions_or_blockers:
The full SW derivation appendix is not locally available. If the final foundation requires coefficient-level derivations beyond the displayed paper equations, obtain an accepted source or record a derivation gap.
```

## Junior-PI Assessment

SW2007 is the right macro backbone but the wrong sole primary benchmark for BGS. A BGS review that starts and ends with SW would miss the financial-intermediary/QE mechanism that actually makes the BGS paper distinctive.

This note does not certify literature review, foundation prose, thesis progress, Snapshot 08, or empirical validity.
