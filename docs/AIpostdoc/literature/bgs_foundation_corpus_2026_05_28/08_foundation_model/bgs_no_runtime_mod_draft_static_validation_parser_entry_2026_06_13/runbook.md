# Runbook

Date: 2026-06-13

Objective:

```text
BGS_NO_RUNTIME_MOD_DRAFT_STATIC_VALIDATION_AND_PARSER_ENTRY_READINESS_PACKAGE
```

## Input Package

```text
../bgs_first_branch_preserving_mod_drafting_package_no_runtime_2026_06_13/
```

Primary model draft:

```text
../bgs_first_branch_preserving_mod_drafting_package_no_runtime_2026_06_13/bgs_first_branch_preserving_l64a_l68a_eq8a_first_draft_no_run.mod
```

## Execution Boundary

```text
NO_DYNARE_RUN
NO_PYDSGE_RUN
NO_PARSER_RUN
NO_PREPROCESSOR_RUN
NO_SOLVER_RUN
NO_STEADY_STATE_OR_RESIDUAL_DIAGNOSTIC
NO_LIKELIHOOD_OR_POSTERIOR
NO_MCMC_OR_HMC
NO_EMPIRICAL_CODE
NO_YAML_EDIT
```

## Phases

| phase | action | close condition |
| --- | --- | --- |
| `P1_STATIC_DECLARATION_AUDIT` | count declarations, model equations, and obvious structural sections | counts and section status recorded |
| `P2_SYMBOL_AUDIT` | scan undeclared symbols, duplicate declarations, and unassigned parameters | blockers repaired or named |
| `P3_BRANCH_GUARD_SURVIVAL_AUDIT` | confirm L64/L68/EQ8 branches and CBL/OBC/QE/YAML/runtime guards survive | missing items repaired or named |
| `P4_SAME_ARTIFACT_REPAIR` | repair only static/document-state issues visible without runtime | repair log written |
| `P5_PARSER_ENTRY_CONTRACT` | state exact later parser/preprocessor evidence contract | contract written |
| `P6_CLOSE` | decide parser-entry readiness or named static blocker | close record written |

## Non-Claims

```text
NO_BGS_CORRECTNESS_CLAIM
NO_EXECUTABLE_READINESS_CLAIM
NO_RUNTIME_READINESS_CLAIM
NO_BRANCH_TRUTH_CERTIFIED
NO_SINGLETON_BGS_MODEL
NO_CORRECTED_BGS_MODEL
```
