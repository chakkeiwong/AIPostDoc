# Runbook

Date: 2026-06-13

Objective:

```text
BGS_FIRST_RESIDUAL_ONLY_RUNTIME_ENTRY_AND_RESIDUAL_FAMILY_TRIAGE
```

## Input

Parser-accepted source copy:

```text
../bgs_parser_preprocessor_entry_2026_06_13/run/bgs_first_branch_preserving_l64a_l68a_eq8a_first_draft_no_run.mod
```

Runtime copy:

```text
run/bgs_first_branch_preserving_l64a_l68a_eq8a_first_draft_resid_only.mod
```

## Allowed Command Classes

```text
runtime environment discovery
copy parser-accepted source into isolated runtime directory
append explicit zero initvals and zero shocks
run Dynare/Octave only far enough to execute resid(1)
capture logs
classify residual rows by equation family and branch/guard sensitivity
source-neutral runtime packaging repair if needed
```

## Forbidden Command Classes

```text
steady
check
stoch_simul
perfect_foresight
solver
simulation
estimation
likelihood
posterior
MCMC/HMC
empirical data/code
YAML edit
source-branch rewrite
scientific branch promotion
```

## Close Conditions

```text
BGS_RESIDUAL_ONLY_RUNTIME_ENTRY_EXECUTED_AND_CLASSIFIED_WITH_LIMITS
BGS_RESIDUAL_ONLY_RUNTIME_ENTRY_BLOCKED_WITH_NAMED_ENVIRONMENT_OR_PACKAGE_BLOCKER
BGS_RESIDUAL_ONLY_RUNTIME_ENTRY_REPAIRED_AND_CLASSIFIED_WITH_LIMITS
```
