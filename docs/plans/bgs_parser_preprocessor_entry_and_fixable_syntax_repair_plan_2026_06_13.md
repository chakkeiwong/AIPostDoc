# BGS Parser/Preprocessor Entry And Fixable Syntax Repair Plan

Date: 2026-06-13

Objective:

```text
BGS_PARSER_PREPROCESSOR_ENTRY_AND_FIXABLE_SYNTAX_REPAIR_PACKAGE
```

Master-program row:

```text
0.859AV
```

## Objective Classification

```text
MEETING_SCALE_OBJECTIVE_BLOCK
```

This package executes the user-authorized parser/preprocessor entry gate for the first
branch-preserving BGS `.mod` draft. It may discover available tools, copy the draft into an isolated
run directory, run parser/preprocessor-only commands if available, triage parser/preprocessor
errors, repair local syntax/declaration issues that do not change scientific branch choices, and
rerun parser/preprocessor-only attempts after such repairs.

It must not run steady state, residual diagnostics, solver, simulation, estimation, likelihood,
posterior, MCMC/HMC, or empirical code.

## Evidence Contract

| field | value |
| --- | --- |
| question | Can the first branch-preserving BGS `.mod` draft pass a parser/preprocessor entry gate, or can parser/preprocessor errors be repaired without changing scientific branch choices? |
| exact candidate artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_first_branch_preserving_mod_drafting_package_no_runtime_2026_06_13/bgs_first_branch_preserving_l64a_l68a_eq8a_first_draft_no_run.mod` |
| isolated run artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_parser_preprocessor_entry_2026_06_13/run/bgs_first_branch_preserving_l64a_l68a_eq8a_first_draft_no_run.mod` |
| baseline/comparator | Baseline is static validation package `0.859AU`, which found no static declaration/symbol blocker. Comparator is skipping parser/preprocessor and moving directly to runtime/residual work. |
| primary criterion | Parser/preprocessor completes without errors, or all errors are classified with allowed syntax/declaration repairs or named blockers. |
| veto diagnostics | Any steady/residual/solver/simulation/estimation/likelihood/posterior/MCMC/HMC/empirical command; YAML edit; branch truth claim; scientific branch-choice change; parser output treated as BGS correctness or runtime readiness. |
| explanatory diagnostics | parser warnings, generated model structure files, unused declarations, missing init/shocks/varobs warnings, environment availability. |
| artifact preserving result | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_parser_preprocessor_entry_2026_06_13/` |
| not concluded | No BGS correctness, branch truth, singleton/corrected model, steady-state/residual validity, solver validity, simulation validity, OBC/ZLB method validity, QE measurement validity, empirical replication, executable readiness, runtime readiness, thesis progress, product capability, funding readiness, or autonomy certification. |

## Default And Assumption Audit

| assumption | provenance | status | failure mode | early diagnostic |
| --- | --- | --- | --- | --- |
| Dynare or an equivalent parser route may be available | local repo has Dynare/Pfeifer `.mod` witnesses | hypothesis | environment unavailable is misreported as model failure | environment discovery report separates route absence from model syntax |
| parser/preprocessor only can be separated from solver/runtime | Dynare workflow usually has preprocessing before solving | hypothesis to verify | command accidentally runs more than parser/preprocessor | command review and logs; no `steady`, `check`, `stoch_simul`, or estimation |
| syntax repairs can be local | 0.859AU static validation | hypothesis | parser errors require scientific branch changes | repair log classifies allowed vs forbidden changes |
| generated files may be useful evidence | parser/preprocessor behavior | explanatory only | generated output treated as model correctness | non-claims in result package |

## Skeptical Plan Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | `PASS`: starts from 0.859AU parser-entry readiness, not raw YAML or older failed candidates. |
| proxy metrics | `PASS_WITH_LIMITS`: parser success only proves parser acceptance, not economic correctness. |
| missing stop condition | `PASS`: close must be pass-with-limits, repaired pass-with-limits, or named blocker. |
| unfair comparison | `PASS`: compares parser-entry gate to premature residual/runtime work. |
| hidden assumptions | `PASS_WITH_LIMITS`: parser route availability and parser-only separability must be documented. |
| stale context | `PASS`: uses master-program row 0.859AV and current first draft. |
| environment mismatch | `PASS_WITH_LIMITS`: environment discovery is first-class evidence. |
| artifact mismatch | `PASS`: outputs directly answer parser/preprocessor entry readiness. |

Audit verdict:

```text
PASS_TO_EXECUTE_BGS_PARSER_PREPROCESSOR_ENTRY_AND_FIXABLE_SYNTAX_REPAIR_PACKAGE
```

## Required Artifacts

```text
runbook.md
environment_discovery.md
parser_attempt_01_log.md
parser_attempt_01_result.md
syntax_repair_log.md
parser_attempt_02_log.md, if needed
parser_attempt_02_result.md, if needed
local_review.md
senior_pi_readout.md
close_record.md
```

## Hard Stops

```text
NO_STEADY
NO_CHECK
NO_STOCH_SIMUL
NO_PERFECT_FORESIGHT
NO_SIMULATION
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_MCMC_OR_HMC
NO_EMPIRICAL_CODE
NO_YAML_EDIT
NO_BRANCH_TRUTH_CERTIFIED
NO_SCIENTIFIC_BRANCH_CHOICE_CHANGE
NO_SINGLETON_BGS_MODEL
NO_CORRECTED_BGS_MODEL
NO_EXECUTABLE_READINESS_CLAIM
NO_RUNTIME_READINESS_CLAIM
NO_BGS_CORRECTNESS_CLAIM
```
