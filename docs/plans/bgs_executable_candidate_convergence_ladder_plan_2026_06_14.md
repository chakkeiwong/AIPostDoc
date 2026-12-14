# BGS Executable Candidate Convergence Ladder Plan

Date: 2026-06-14

Objective:

```text
BGS_EXECUTABLE_CANDIDATE_CONVERGENCE_LADDER
```

Master-program row:

```text
0.859BC
```

## Endpoint-Backward Contract

| field | value |
| --- | --- |
| endpoint | advance toward either `final_debugged_candidate_model` or `honest_non_identifiability_report_with_finite_candidate_family` |
| winning line | 8 finite candidates -> parser/resid -> steady/check -> survivor/blocker matrix -> common-blocker analysis -> next repair or final-report path |
| board state | authorable finite branches are `L64 A/B x L68 A/B x EQ8 A/B`; `L64-C` remains source-boundary blocker; CBL/OBC/QE guards remain unresolved |
| move value | reduce the candidate tree by classifying each finite candidate through the first executable ladder; identify survivors or common structural blockers |
| governance drift veto | no standalone interpretation package; this plan immediately generates and runs the finite candidate ladder |
| board-state update | close record must include per-candidate parser/resid/steady/check/model-diagnostics status, blocker, and next move |

## Objective Classification

```text
EXECUTABLE_DISCRIMINATION_OBJECTIVE_BLOCK
```

This package may generate isolated `.mod` files for the 8 finite branch vectors and run:

```text
parser -> resid(1) -> steady -> check -> model_diagnostics when available
```

It must not run simulation, estimation, likelihood/posterior, MCMC/HMC, empirical data/code, YAML
edits, branch-truth promotion, singleton/corrected-model claims, or final-report claims.

## Evidence Contract

| field | value |
| --- | --- |
| question | Which finite BGS branch candidates survive the first executable Dynare ladder, and what common or branch-specific blockers appear? |
| exact baseline | 0.859AY/0.859BB `BASE-A` residual-accepted draft, with documented L64/L68/EQ8 row edits only. |
| comparator set | `L64A/L64B x L68A/L68B x EQ8A/EQ8B = 8` candidates. |
| primary criterion | Every candidate is classified at parser, residual, steady, check, and model-diagnostics-if-available stages, or closed with a named environment/package blocker. |
| veto diagnostics | Any simulation, estimation, likelihood/posterior, MCMC/HMC, empirical code/data, YAML edit, undocumented branch edit, branch truth claim, BGS correctness claim, executable-readiness claim, runtime-readiness claim, final-report claim, or broad solver-debugging campaign after a failure. |
| explanatory diagnostics | parser exit, residual max/nonzero count, steady exit and residual summary, check exit/eigenvalue/determinacy snippets, model-diagnostics availability/output snippets, common failure rows. |
| artifact preserving result | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_executable_candidate_convergence_ladder_2026_06_14/` |
| not concluded | No branch truth, BGS correctness, singleton/corrected model, simulation validity, empirical replication, final report, executable readiness, runtime readiness, thesis progress, product capability, or unsupervised-autonomy certification. |

## Default And Assumption Audit

| assumption | provenance | status | failure mode | early diagnostic |
| --- | --- | --- | --- | --- |
| the finite branch set should be 8 candidates | 0.859BB branch-stress portfolio | baseline for this ladder | omits `L64-C` incorrectly | carry `L64-C` as source-boundary blocker, not executable candidate |
| all-zero initvals are still the first steady/check starting point | 0.859AY residual contract | convenience hypothesis | steady failure reflects bad starting values rather than structural invalidity | classify as first-executable-ladder evidence only, not final failure of scientific branch |
| `steady; check;` is the right first executable discriminator | endpoint-backward correction from PI discussion | hypothesis | check failure could come from OBC placeholder/CBL units rather than branch choice | classify common vs branch-specific blockers before repair |
| `model_diagnostics` may not be callable in Dynare 5.0 noninteractive route | environment uncertainty | optional diagnostic | command failure misread as model failure | record availability separately from scientific status |
| no simulation/estimation should run yet | evidence ladder and PI correction | reviewed boundary | debugging drifts to pydsge/empirical work before model candidates are ranked | hard veto in plan and run scripts |

## Skeptical Plan Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | `PASS`: starts from parser/resid accepted 0.859AY/0.859BB candidate lineage. |
| proxy metrics | `PASS_WITH_LIMITS`: steady/check survival is executable discrimination, not BGS truth. |
| missing stop condition | `PASS`: close after all 8 candidates are classified or environment blocker stops the ladder. |
| unfair comparison | `PASS`: all candidates use the same initvals, commands, and branch edit policy. |
| hidden assumptions | `PASS_WITH_LIMITS`: zero init, branch set, and optional diagnostics limits are explicit. |
| stale context | `PASS`: carries L64C source-boundary and CBL/OBC/QE guards. |
| environment mismatch | `PASS_WITH_LIMITS`: uses same Octave/Dynare 5.0 route, records environment warnings. |
| artifacts answer question | `PASS`: candidate matrix shrinks/organizes the path to final report. |

Audit verdict:

```text
PASS_TO_EXECUTE_BGS_EXECUTABLE_CANDIDATE_CONVERGENCE_LADDER_WITH_LIMITS
```

## Candidate Set

| candidate | L64 | L68 | EQ8 |
| --- | --- | --- | --- |
| `cand_l64a_l68a_eq8a` | A | A | A |
| `cand_l64a_l68a_eq8b` | A | A | B |
| `cand_l64a_l68b_eq8a` | A | B | A |
| `cand_l64a_l68b_eq8b` | A | B | B |
| `cand_l64b_l68a_eq8a` | B | A | A |
| `cand_l64b_l68a_eq8b` | B | A | B |
| `cand_l64b_l68b_eq8a` | B | B | A |
| `cand_l64b_l68b_eq8b` | B | B | B |

`L64-C` is not in this candidate set because it is not a precise single source equation.

## Required Artifacts

```text
runbook.md
endpoint_backward_board_state.md
candidate_generation_manifest.md
candidate_ladder_matrix.md
survivor_blocker_matrix.md
common_blocker_analysis.md
l64c_boundary_carry_forward.md
final_report_path_decision.md
local_review.md
senior_pi_readout.md
close_record.md
```

## Hard Stops

```text
NO_SIMULATION
NO_STOCH_SIMUL
NO_PERFECT_FORESIGHT_SIMULATION
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_MCMC_OR_HMC
NO_EMPIRICAL_CODE_OR_DATA
NO_YAML_EDIT
NO_UNDOCUMENTED_BRANCH_EDIT
NO_BROAD_DEBUGGING_AFTER_FIRST_FAILURE
NO_BRANCH_TRUTH_CERTIFIED
NO_BGS_CORRECTNESS_CLAIM
NO_FINAL_REPORT_CLAIM
NO_EXECUTABLE_READINESS_CLAIM
NO_RUNTIME_READINESS_CLAIM
```
