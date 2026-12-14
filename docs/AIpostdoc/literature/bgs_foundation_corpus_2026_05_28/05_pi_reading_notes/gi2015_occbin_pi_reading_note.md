# PI Technical Reading Note: Guerrieri-Iacoviello 2015 OccBin

Target class: `PI_style_technical_reading_notes_review`

Verdict:

```text
PASS_FOR_MS00C_TECHNICAL_READING
```

## Source Identity

```text
source_id: GI2015_OCCBIN
title: OccBin: A Toolkit for Solving Dynamic Models With Occasionally Binding Constraints Easily
authors: Luca Guerrieri and Matteo Iacoviello
year: 2015
local_path_or_stable_access_record: 01_primary_foundation_candidates/guerrieri_iacoviello_2015_occbin.pdf; text extract 04_text_extracts/guerrieri_iacoviello_2015_occbin_pdftotext.txt
reading_status: technically_read_for_step0_foundation_choice
```

## Required Technical Reading Fields

```text
research_question:
Provide a practical piecewise-linear method and software toolkit for solving dynamic models with occasionally binding constraints, including ZLB New Keynesian models.

model_primitives:
The method treats a model with an OBC as two regimes around a common linearization point: reference regime M1 and alternative regime M2. Lines 107-119 define the two-regime setup and the requirements that the reference regime have a BK solution and that the model returns to the reference regime in finite time under no future shocks.

household_block:
For the method paper generally, household primitives are model-specific. For the NK ZLB example, lines 1124-1150 define representative household choices over consumption, labor, and government bonds, discount-factor shock, and budget constraint.

firm_or_intermediary_block:
No bank/intermediary block in the core method. The NK example includes monopolistically competitive intermediate firms with Calvo pricing, final goods aggregation, price dispersion, and auxiliary pricing equations, lines 1151-1249 and 1457-1468.

policy_block:
The NK example policy block is at lines 1180-1196. Government spending is a fixed share of output. Monetary policy sets a notional Taylor rate `Zt` and actual gross rate `Rt=max(Zt,1)`, equations (18)-(19). Lines 1470-1477 map the max operator into regimes.

constraints_and_timing:
Lines 121-182 define the generic piecewise-linear solution. Under M1 the constraint is slack, system `A Et X_{t+1}+B X_t+C X_{t-1}+E eps_t=0`; under M2 the constraint binds, with altered matrices and intercept. The function chooses a regime according to the constraint. Lines 183-247 define the guess-and-verify algorithm over regime sequences.

state_variables_and_controls:
Generic vector `X` collects endogenous variables. The NK example includes consumption, labor, bonds, inflation, notional/actual policy rates, output, price dispersion, auxiliary pricing variables, marginal costs, and discount-factor shock.

shock_processes:
The NK example uses a discount-factor shock, lines 1138-1143 and calibration lines 1479-1490. The general method permits arbitrary iid innovations in the linearized system.

solution_or_inference_method:
This is a solution-method paper. Lines 121-247 define the piecewise-linear solution and algorithm. Lines 247-254 describe MATLAB/Dynare implementation taking two Dynare model files, one for M1 and one for M2. Lines 1492-1524 compare OccBin to nonlinear collocation and first-order perturbation in the NK ZLB example. Lines 1755-1774 state strengths and limitations.

main_equations_read:
Generic M1/M2 systems, lines 121-160; solution functions (1)-(2), lines 163-182; algorithm steps and matrix recursions, lines 183-247; NK ZLB equations (15)-(24), lines 1124-1249 and 1457-1477.

appendix_equations_read_or_not_applicable:
The local extract references an online appendix for full NK conditions and collocation method at lines 1197-1200, but it is not in the local corpus. For Step 0, the paper's main method equations and NK example are enough to classify it as method foundation/comparator, not economic benchmark.

what_the_paper_claims_or_proves:
GI2015 claims a piecewise-linear perturbation method can handle OBCs in large models, is fast and easy to use, and compares reasonably with virtually exact solutions in examples. It also states limitations: first-order/piecewise methods discard future-shock uncertainty and may miss precautionary behavior.

what_follows_by_derivation_for_this_project:
BGS's ZLB treatment is in the same OBC family but uses Boehl's closed-form spell-duration method for speed in estimation. OccBin is a comparator and conceptual bridge, not the primary BGS economic foundation.

what_remains_empirical_or_unchecked:
No toolkit was downloaded or run. No exact BGS OBC solution comparison is performed. The online appendix is not locally inspected.

mapping_to_project_or_foundation:
Use GI2015 to explain why ZLB is an occasionally binding constraint requiring regime-dependent solution rather than ordinary linearization. Do not use it to choose the economic benchmark; it lacks QE/banks/SW macro-finance structure.

code_or_replication_evidence:
Corpus includes `OCCBIN_TOOLKIT_PAGE` and `DYNARE_OCCBIN_EXAMPLE_MOD`. Static inspection of the `.mod` shows Dynare OccBin syntax with named bind/relax equations and constraints. This is code-evidence for the method class, not BGS execution.

open_questions_or_blockers:
If later comparing BGS/pydsge against Dynare OccBin, a real executable comparison would require installs or environment setup, which is outside this task. For now use no-run static alignment only.
```

## Junior-PI Assessment

GI2015 should be in the review as the standard OccBin comparator and as a warning about what OBC solution evidence does and does not buy us. It is not a DSGE/QE foundation for BGS's economics.

This note does not certify literature review, foundation prose, thesis progress, Snapshot 08, or empirical validity.
