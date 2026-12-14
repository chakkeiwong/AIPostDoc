# PI Technical Reading Note: Boehl 2021 Efficient OBC Solution

Target class: `PI_style_technical_reading_notes_review`

Verdict:

```text
PASS_FOR_MS00C_TECHNICAL_READING
```

## Source Identity

```text
source_id: BOEHL_2021_OBC
title: Efficient Solution and Computation of Models with Occasionally Binding Constraints
authors: Gregor Boehl
year: 2021
local_path_or_stable_access_record: 01_primary_foundation_candidates/boehl_2021_efficient_solution_obc.pdf; text extract 04_text_extracts/boehl_2021_efficient_solution_obc_pdftotext.txt
reading_status: technically_read_for_step0_foundation_choice
```

## Required Technical Reading Fields

```text
research_question:
Develop a fast closed-form solution method for linear rational-expectations models with OBCs and show that it enables efficient state evaluations in medium-scale and high-dimensional models.

model_primitives:
The source is method-first. Lines 86-95 state the result: closed-form representation conditional on expected constraint duration, avoiding runtime matrix inversions/simulations and enabling more than 150,000 medium-scale state evaluations per second. Lines 129-137 state the method: derive expected trajectories as functions of expected ZLB spell duration and check rational-expectations equilibrium conditions.

household_block:
Not a household-model source for BGS. Household primitives are delegated to SW/GK/BGS.

firm_or_intermediary_block:
Not a firm/intermediary source for BGS. Firm and bank primitives are delegated to SW/GK/BGS.

policy_block:
The policy/OBC object is generic: linearized first-order conditions include max constraints, lines 180-229. In BGS, the mapped constraint is the nominal policy rate/ZLB.

constraints_and_timing:
Lines 180-330 define a linear rational-expectations model with `nc` OBCs and max terms. Lines 331-537 give the closed-form representation, conditional duration solution, transitory equilibrium conditions, and the active equilibrium-selection assumption choosing the lowest `l*` when multiple `(l*,k*)` pairs satisfy conditions.

state_variables_and_controls:
Generic state/control partition: `x_t=(s_{t-1}, c_t)` where states are updated by time-t shocks and controls are forward-looking variables, lines 292-295. For BGS, this maps to the DSGE YAML's state/control system after preprocessing.

shock_processes:
Generic iid exogenous shocks are folded into the augmented system, lines 180-229. BGS's eleven shocks are not derived here.

solution_or_inference_method:
This is the solution source. Lines 339-434 derive the closed-form representation for one constraint; lines 437-537 define solving for spell durations `(l,k)` and the iterative scheme; lines 656-688 benchmark against SW-style medium-scale and HANK models; lines 888-896 conclude the method enables large-scale model estimation with endogenously binding ZLB.

main_equations_read:
Generic OBC system (1)-(10); conditional solution equations (11)-(18); equilibrium propositions/equations (19)-(21); iterative scheme lines 481-537; benchmark design and results lines 656-688 and 742-825.

appendix_equations_read_or_not_applicable:
The main paper method sections were sufficient. No separate appendix was required for Step 0.

what_the_paper_claims_or_proves:
The paper claims the closed-form OBC method is much faster than OccBin while returning the same solution under uniqueness, and is suitable for parameter inference and high-dimensional models. It explicitly notes speed and equilibrium-selection assumptions.

what_follows_by_derivation_for_this_project:
BGS should be treated as using a specific OBC computational architecture, not just "DSGE estimated with Bayesian methods." The derivation-based baseline should establish the economic model separately from this method, then align the ZLB operator and no-run method certificate to Boehl 2021/Boehl-Strobel.

what_remains_empirical_or_unchecked:
Benchmarks are not independently rerun. No pydsge, Numba, OccBin, likelihood, posterior, or MCMC code is executed.

mapping_to_project_or_foundation:
Method/computation foundation for BGS, especially MS00F static/no-run alignment. It is not the primary economic benchmark.

code_or_replication_evidence:
BGS projectlib and YAML are static code witnesses. The BGS readme points to pydsge and large posterior artifacts, but no install/download/run is authorized. The estimation script statically contains posterior/MCMC calls that are forbidden here.

open_questions_or_blockers:
The active equilibrium-selection rule and no-solution handling would need explicit diagnostics in a later executable experiment. This Step 0 memo should flag that as a proposal risk, not bury it.
```

## Junior-PI Assessment

Boehl 2021 is essential for the "how could BGS estimate this?" question. It is not allowed to displace the economic foundation; it controls the no-run alignment and later reproducibility plan.

This note does not certify literature review, foundation prose, thesis progress, Snapshot 08, or empirical validity.
