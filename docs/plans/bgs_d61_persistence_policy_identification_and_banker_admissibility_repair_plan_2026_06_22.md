# BGS D61 Persistence/Policy Identification And Banker-Admissibility Repair Plan

Date: 2026-06-22

Protocol:

```text
SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL
SINGLE_AGENT_MULTI_FRONT_DEBUGGING
CLOSEST_KNOWN_ANSWER_DELTA_DEBUGGING_PROTOCOL
SOURCE_FIRST_RUNTIME_SECOND_DEBUGGING
```

Package:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d61_persistence_policy_identification_and_banker_admissibility_repair_2026_06_22/
```

## Objective

Run an 8-hour single-agent multi-front D61 debugging block. Pursue all
D61-admissible source-backed fronts from D60 until either:

```text
A. final debugged package-local BGS code plus final senior-PI-readable report
   pass final gates; or
B. every declared D61 front is repaired, merged into a better candidate, or
   blocked by a genuine senior-PI intervention requirement.
```

Do not mark the overall BGS project complete unless final code and final doc
gates pass. A resolved-or-blocked D61 phase report is not overall completion.

## Starting Evidence

| evidence | status |
| --- | --- |
| D60 source calibration | finite banker chain: `OM_den ~= 0.03451`, `OM ~= 1.45`, `N_N/N_Y ~= 0.03409` |
| D59F finite/PD base | near singular: `OM_den ~= 0.000109`, `OM ~= 457`, `NU_CBL ~= 1252` |
| D60 active `theta` | finite mode, nonfinite Hessian full row `theta`, `theta ~= 0.985`, negative `N_N`, negative `OM_den` |
| D60 active `LEV` with source banker support | finite modes, nonfinite Hessian; row `rho_z` then migration to `rho_i` after source `rho_z` support |
| D60 active `lamb_cbl` with source banker support | finite modes, nonfinite Hessian; `rho_z`, then `rho_i/rho_p/rho_w` after source `rho_z` support |
| D60 stop rule | no more blind row-freeze cascade without source/code/data-identification rationale |

## Declared Fronts

| front | question | first action |
| --- | --- | --- |
| F1 banker admissibility / `theta` | what source-backed support or transformation keeps `N_N > 0`, `OM_den > 0`, finite `OM`, finite `NU_CBL`? | derive admissibility inequalities from source/code chain and D60 modes |
| F2 persistence-policy/data identification | why do `rho_i`, `rho_z`, `rho_p`, `rho_w` repeatedly hit upper-bound covariance failures? | inspect policy rule, persistence equations, observables, data scaling, priors, and mode artifacts |
| F3 CBL amplification | is `lamb_cbl` independently blocked, or only coupled through `NU_CBL` and persistence-boundary geometry? | inspect CBL equation/source chain and compare D60 `lamb_cbl` modes |
| F4 `LEV` / term-spread / banker balance sheet | why are source term-spread and source `LEV` finite while active `LEV` still fails through persistence rows? | inspect leverage identity, spread chain, active/fixed surfaces, and D60 chain values |
| F5 `phi_y` and `pac` residual blockers | do policy and portfolio-adjustment blockers reduce to persistence/root geometry? | inspect source equations and D59/D60 failure rows before any runtime |

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Can D61 convert D60 blocker diagnosis into a source-backed repaired candidate, or prove every D61 front requires genuine senior-PI intervention? |
| exact baseline/comparator | D59F finite/PD base, D60-D/E source-support modes, BGS YAML source witness, D56-D60 matching/code artifacts. |
| primary pass criterion | PASS only if final code and final doc gates pass. Otherwise close as D61 resolved-or-blocked with every front classified. |
| veto diagnostics | source YAML/data/model edits; branch deletion; external disclosure; unbounded posterior/MCMC; shock extraction/counterfactuals; blind row-freeze cascade; final BGS truth claims before final gates; stopping after one front fails while another declared front remains admissible. |
| explanatory diagnostics | source/code/math witnesses, admissibility inequalities, front ledgers, node cards, package-local variants, bounded Dynare/pydsge logs, mode/covariance inspections, chain diagnostics, merged evidence table. |
| not concluded | no posterior validity, convergence, final BGS truth, pydsge-Dynare equivalence, shock extraction, counterfactual readiness, or QE/CBL headline claim unless final gates pass. |
| preserving artifact | D61 package with plan, source witnesses, node cards, front ledgers, scripts, logs, merged evidence, gap ledger, phase result, and senior-PI readout. |

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | PASS: starts from D60 close and D59F/D60 modes, not stale D56-only reduced surfaces. |
| proxy metrics as promotion | PASS: finite mode or row localization cannot certify BGS truth; only final gates can. |
| missing stop conditions | PASS: ordinary failures trigger front switch; only final gates, true forbidden boundary, PI decision boundary, or all-front exhaustion close the phase. |
| unfair comparison | PASS: every runtime candidate must name baseline and fixed/active delta. |
| hidden assumptions | PASS with risk: source YAML is a target witness, not an oracle; D61 must separate source-backed admissibility from empirical posterior validity. |
| stale context | PASS: D60 supersedes D59 for remaining blocker classification. |
| environment mismatch | PASS: bounded package-local Dynare/pydsge diagnostics only; no source edits. |
| artifact mismatch | PASS: required artifacts answer front-level source/code/math questions and merge them toward final code/doc gates. |

Verdict:

```text
PASS_TO_EXECUTE_D61_AFTER_PACKAGE_AND_FRONT_LEDGERS_EXIST
```

## Genuine Senior-PI Intervention Blockers

```text
source edit authorization required
scientific identification choice has multiple plausible paths with no local evidence to choose
long posterior/MCMC or counterfactual authorization required
external/private source access required
final truth/claim boundary would be crossed
all declared source-backed fronts are exhausted
```

## Not Genuine Blockers

```text
failed Dynare variant
row migration
timeout with useful logs
missing helper script that can be package-locally repaired
need to inspect another source/code block
need to switch to another declared front
Claude unavailable when independent local work remains
```

## Execution Ladder

| step | task | continue condition |
| --- | --- | --- |
| D61-A | Create package, front ledgers, and source/code/math witness scaffolds. | all five fronts have a ledger row and first source target. |
| D61-B | Derive F1 banker admissibility inequalities and compute D60 mode margins. | if usable repair hypothesis exists, create node card; otherwise classify F1 blocker and switch front. |
| D61-C | Audit F2 persistence-policy/data identification from YAML, `.mod`, priors, varobs/data, and D60 modes. | if source-backed repair candidate exists, create node card; otherwise classify and switch. |
| D61-D | Audit F3 CBL amplification and F4 `LEV` balance-sheet chain. | merge with F1/F2 before runtime. |
| D61-E | Audit F5 `phi_y` and `pac` residual blockers. | merge with F2 and create only source-backed runtime nodes. |
| D61-F | Run bounded runtime only for reviewed nodes. | continue to next front/node after ordinary failure; stop only at final gates or genuine PI boundary. |
| D61-G | Merge evidence across fronts and write D61 result/readout. | every front classified and next senior-PI decisions named. |

## Closure Rule

At 8 hours or earlier final-gate success, produce either:

```text
A. final code/doc candidate if gates pass; or
B. D61 resolved-or-blocked report with every front classified and exact
   remaining senior-PI decisions.
```

Do not call B overall project completion.
