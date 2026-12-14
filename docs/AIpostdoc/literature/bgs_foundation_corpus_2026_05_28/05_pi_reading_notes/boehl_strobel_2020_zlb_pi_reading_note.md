# PI Technical Reading Note: Boehl-Strobel 2020 ZLB

Target class: `PI_style_technical_reading_notes_review`

Verdict:

```text
PASS_FOR_MS00C_TECHNICAL_READING
```

## Source Identity

```text
source_id: BOEHL_STROBEL_2020_ZLB
title: US Business Cycle Dynamics at the Zero Lower Bound
authors: Gregor Boehl and Felix Strobel
year: 2020
local_path_or_stable_access_record: 01_primary_foundation_candidates/boehl_strobel_2020_us_business_cycle_zlb.pdf; text extract 04_text_extracts/boehl_strobel_2020_us_business_cycle_zlb_pdftotext.txt
reading_status: technically_read_for_step0_foundation_choice
```

## Required Technical Reading Fields

```text
research_question:
Estimate a medium-scale DSGE model with an endogenously binding ZLB in US data by combining a fast OBC solution, nonlinear filtering, and posterior sampling.

model_primitives:
The model in this note matters primarily as the method lineage for BGS. Lines 439-449 motivate the problem: medium-scale DSGE estimation with binding ZLB creates solution, likelihood, and posterior-sampling challenges. The model is a medium-scale DSGE with a ZLB OBC rather than a QE/banking model.

household_block:
Household details are not the key source contribution for BGS foundation. The note did not use this paper as economic household source; SW2007 and GK2013 cover that.

firm_or_intermediary_block:
No BGS-style financial-intermediary/QE block is central here. Use this paper for OBC estimation methodology, not for the primary economic benchmark.

policy_block:
The constrained policy rate is represented generically by `rt=max{m xt, rbar}` in lines 459-487 and detailed solution appendix lines 2944-2963. The ZLB constraint determines expected spell duration and nonlinear transition behavior.

constraints_and_timing:
Lines 459-487 define a piecewise-linear model respecting the ZLB and a closed-form state-space representation for expected trajectories conditional on spell duration `(l,k)`. Lines 2944-3187 give the detailed method: cast system as `Et x_{t+1}=N x_t+h max{p Et x_{t+1}+m x_t,rbar}`, define unconstrained system, solve conditional on expected spell, then search over transition start `l` and spell length `k` satisfying equilibrium inequalities.

state_variables_and_controls:
Generic vector `x_t` stacks forward-looking variables and lagged states. The OBC machinery uses system matrices, not a paper-specific economic state list. For BGS, this maps to the linearized DSGE state/control vector in the YAML and Appendix C.

shock_processes:
The method accommodates shocks through the model state transition. For BGS relevance, the important point is that ZLB behavior is state dependent; shock draws are propagated through nonlinear transition/filtering rather than treated by a single linear policy rule.

solution_or_inference_method:
Core contribution. Lines 459-487 present the fast closed-form spell-duration method. Lines 488-534 introduce the Ensemble Kalman Filter for Bayesian likelihood inference, with the update equation at lines 505-515. Lines 535-559 describe DE-MCMC posterior sampling with 200 chains and 2500 iterations. Appendix A.1 lines 2944-3187 gives the closed-form OBC spell method. Appendix A.2 lines 3193-3258 gives HMM/EnKF prediction/update and likelihood. Lines 3262-3285 begin smoothing/path adjustment.

main_equations_read:
Solution representation (6)-(8); EnKF update (9); appendix system (18)-(21), conditional solution (22)-(28), no-transition and transition equilibrium inequalities (29)-(31), and EnKF HMM/update equations (32)-(38).

appendix_equations_read_or_not_applicable:
Appendix A.1 and A.2 method equations were inspected in lines 2944-3285. This is appendix-dependent and was read for method classification.

what_the_paper_claims_or_proves:
It claims the closed-form OBC representation is computationally faster than GI2015/Holden-style path simulation and can be combined with EnKF and DE-MCMC to estimate medium-scale DSGE models with ZLB episodes.

what_follows_by_derivation_for_this_project:
BGS's inference method should not be treated as ordinary linear Kalman/SW estimation. A BGS proposal must preserve the distinction between economic foundation derivation and nonlinear OBC/EnKF estimation machinery. The OBC method can be statically aligned to BGS's `constrained: [r]` YAML declaration and notional/actual rate equations, but not executed here.

what_remains_empirical_or_unchecked:
No likelihood, EnKF, smoothing, posterior, or MCMC job was run. Posterior claims and speed claims are read, not independently verified.

mapping_to_project_or_foundation:
Method foundation for BGS estimation, not primary economic foundation. It should appear in the methods literature layer and in the no-run alignment certificate.

code_or_replication_evidence:
BGS readme says the relevant estimation uses `pydsge`, `grgrlib`, and `econsieve`. The estimation script statically calls `DSGE.read`, `prep_estim`, EnKF-related covariance setup, DIME/DE-style ensemble MCMC, extraction, and summary; these calls are not executed.

open_questions_or_blockers:
The method is sophisticated enough that a future reproduction needs a separate controlled plan. In this task, attempting to run it would violate the no pydsge/MCMC/posterior/long likelihood instruction.
```

## Junior-PI Assessment

Boehl-Strobel 2020 is the methods bridge that makes BGS empirically feasible. It should not be allowed to substitute for economic reading of GK/SW, but it is essential for any honest proposal about how BGS estimates through the ZLB.

This note does not certify literature review, foundation prose, thesis progress, Snapshot 08, or empirical validity.
