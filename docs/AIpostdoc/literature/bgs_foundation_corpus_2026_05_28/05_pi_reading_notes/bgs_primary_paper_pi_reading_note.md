# PI Technical Reading Note: BGS Primary Paper

Target class: `PI_style_technical_reading_notes_review`

Verdict:

```text
PASS_FOR_MS00C_TECHNICAL_READING
```

## Source Identity

```text
source_id: BGS_PRIMARY_PAPER
title: A Structural Investigation of Quantitative Easing
authors: Gregor Boehl, Gavin Goy, Felix Strobel
year: 2022 draft date in local extract
local_path_or_stable_access_record: 00_seed_papers/bgs_qe_primary.pdf; text extract 04_text_extracts/bgs_qe_primary_pdftotext.txt
reading_status: technically_read_for_step0_foundation_choice
```

## Required Technical Reading Fields

```text
research_question:
Estimate a large-scale macro-finance DSGE model with a binding ZLB and Fed balance-sheet data to separate QE transmission through financial constraints, investment, marginal costs, inflation, and consumption.

model_primitives:
The model is a quarterly medium-scale DSGE that explicitly combines SW2007 and GK2013. BGS states this at extract lines 208-233 and repeats in Appendix C at lines 2235-2240. Agents are households, banks, intermediate goods producers, capital goods producers, retailers, labor unions, fiscal authority, and monetary authority. The key primitives are habit formation, investment adjustment costs, variable utilization, Calvo price and wage rigidities with indexation, long-term government bonds, capital assets, bank moral hazard, central bank liquidity injections, private-asset purchases, government-bond purchases, and an occasionally binding ZLB.

household_block:
Appendix C.1 lines 2241-2327 gives the household structure. A household has worker and banker members, perfect consumption insurance, utility (C.1), budget constraint (C.2), Euler equation (C.3), labor supply condition (C.4), and no-arbitrage/portfolio-cost conditions for capital and government-bond holdings (C.5)-(C.6). Households can save in deposits, government bonds, and capital assets; direct holdings above threshold levels face quadratic portfolio adjustment costs.

firm_or_intermediary_block:
Firms are described at lines 2329-2335 and in the linearized nonfinancial block at lines 3033-3152. The nonfinancial equations are SW-like: investment Euler, capital accumulation, marginal cost, production, price Phillips curve, and wage Phillips curve. Banks are the central BGS novelty. Lines 2671-2853 define the balance sheet (C.22), banker value (C.23), old and new banker net worth (C.24)-(C.26), incentive compatibility constraint (C.27), value-function guess (C.28), FOCs (C.29)-(C.31), capital-claim demand relation (C.32), reduced value function (C.33), banker SDF (C.34), and shadow-value equations (C.35)-(C.38). The incentive constraint is assumed binding in the neighborhood of the steady state and throughout experiments, per lines 2848-2849.

policy_block:
Lines 2854-2924 define the policy block. Conventional policy is a Taylor-type notional/shadow rate rule with smoothing, inflation, output-gap, output-gap-growth, and credit-spread responses (C.39), constrained by the ZLB max operator (C.40). Liquidity injections follow an AR(1) (C.41). Private-capital and government-bond QE processes follow AR(2) laws (C.42)-(C.43). Lines 3820-3862 inspect the endogenous-QE extension following Sims-Wu: QE rules activate only at the ZLB and nest benchmark exogenous QE when feedback coefficients are zero.

constraints_and_timing:
Stock variables use end-of-period notation in Appendix C.1 lines 2271-2278. Bank assets are chosen at the end of t using deposits, net worth, and liquidity injections; risky asset returns are realized after shocks at the beginning of t, per lines 2725-2727. The central ZLB is `Rnt = max(Rbar, Rts)` in levels and `rtn = max{0,rts}` in linearized notation. The bank incentive constraint binds locally and is treated as binding throughout experiments.

state_variables_and_controls:
Core macro controls/states include consumption, labor, investment, capital, utilization, Tobin's q, output, wages, inflation, marginal cost, output gap, nominal/notional rates, deposit/real rates, capital and bond returns, bank net worth, banker SDF, shadow values, holdings of household/bank/central-bank capital and bonds, liquidity injections, and eleven exogenous processes. The linearized equilibrium at lines 2973-3317 lists small-letter variables and shock processes.

shock_processes:
Lines 3282-3317 list eleven processes: risk-premium/deposit wedge, TFP, government spending, monetary policy/forward-guidance shock, investment shock, price markup, wage markup, capital-divertibility shock, private QE shock, government-bond QE shock, and central-bank-liquidity shock. QE and liquidity are policy shocks in the benchmark; Appendix I considers endogenous QE feedback.

solution_or_inference_method:
BGS uses nonlinear Bayesian methods that account for the ZLB. The abstract and introduction lines 13-21 and 46-50 state the nonlinear Bayesian likelihood/ZLB objective. The method lineage is Boehl-Strobel 2020 and Boehl 2021: closed-form OBC transition/spell search, EnKF likelihood, smoothing/path adjustment, and DE-MCMC posterior sampling. This note records those methods but does not run them.

main_equations_read:
C.1-C.6 household utility, budget, Euler, labor, asset no-arbitrage; C.22-C.38 bank balance sheet, net worth, incentive, shadow values, banker SDF; C.39-C.43 policy and exogenous QE/liquidity processes; C.52-C.83 linearized equilibrium block; C.84-C.96 observable/QE scaling and exogenous processes; I.1-I.2 endogenous QE extension.

appendix_equations_read_or_not_applicable:
Appendix C was read as the main model source: lines 2235-3335. Appendix I endogenous QE rules were inspected at lines 3820-3862. Parameter/posterior tables were not exhaustively read because MS00C is foundation-choice reading, not empirical replication.

what_the_paper_claims_or_proves:
BGS claims QE can lower inflation because easing financial constraints raises investment and production capacity, lowering marginal costs enough to dominate demand-side inflationary effects. It also claims nonlinear Bayesian estimation can use ZLB-period data and Fed balance sheet observables.

what_follows_by_derivation_for_this_project:
The immediate derivable benchmark should not be BGS itself. A junior PI should first reconstruct the GK2013/SW baseline blocks that BGS combines: household Euler/no-arbitrage; bank incentive and leverage block; QE market-clearing/asset-purchase equations; SW-style nominal/real friction block; and ZLB policy operator. BGS provides a mapping target and code witness, not the first foundation source.

what_remains_empirical_or_unchecked:
Posterior estimates, counterfactuals, shock decompositions, and claim magnitudes remain unchecked. The BGS code was statically inspected later for alignment but not executed. The exact empirical support for the disinflationary QE channel is not certified by this reading note.

mapping_to_project_or_foundation:
BGS is the target lane and extension map. The foundation should choose a canonical paper that already contains the bank/QE mechanism, with SW as macro backbone and Boehl/OBC papers as solution/inference method layer.

code_or_replication_evidence:
The local corpus includes `03_code_and_replication_sources/bgs_rnk_exo.yaml`, BGS estimation script, readme, data witness, and projectlib access records. Static inspection shows the YAML contains BGS-equivalent macro, bank, ZLB, QE, observable, and calibration blocks. No code was run.

open_questions_or_blockers:
The BGS primary paper is too composite to serve as the first benchmark foundation. The posterior and MCMC artifacts are outside this task. Sims-Wu exact source closure remains deferred unless endogenous QE becomes a core proposal pillar. BGG1999 remains source-quality blocked.
```

## Junior-PI Assessment

BGS is a serious target paper, but treating it as the foundation would recreate the earlier failure: it would start from a large local artifact rather than derive the canonical mechanism. The useful reading result is sharper: BGS tells us that the first benchmark must explain a GK-style banking/QE mechanism embedded in an SW-style macro environment and solved with an OBC/ZLB method.

This note does not certify literature review, foundation prose, thesis progress, Snapshot 08, or empirical validity.
