# Runbook

Date: 2026-06-13

Objective:

```text
BGS_PRE_RUNTIME_PARSED_STRUCTURE_AND_INITVAL_CONTRACT_GATE
```

## Inputs

Parser package:

```text
../bgs_parser_preprocessor_entry_2026_06_13/
```

Run copy:

```text
../bgs_parser_preprocessor_entry_2026_06_13/run/bgs_first_branch_preserving_l64a_l68a_eq8a_first_draft_no_run.mod
```

Generated parse JSON:

```text
../bgs_parser_preprocessor_entry_2026_06_13/run/bgs_first_branch_preserving_l64a_l68a_eq8a_first_draft_no_run/model/json/modfile.json
```

Branch and guard sidecars:

```text
../bgs_first_branch_preserving_mod_drafting_package_no_runtime_2026_06_13/branch_sidecar.md
../bgs_first_branch_preserving_mod_drafting_package_no_runtime_2026_06_13/guard_sidecar.md
```

## Allowed Command Classes

```text
read generated parse JSON
read source/sidecar documents
evaluate parameter-assignment expressions locally as a finiteness precheck
write document-mode contract artifacts
focused text checks
```

## Forbidden Command Classes

```text
resid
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
scientific branch-choice change
```

## Close Conditions

```text
BGS_FIRST_RUNTIME_GATE_AUTHORIZATION_READY_WITH_LIMITS
BGS_PRE_RUNTIME_GATE_BLOCKED_WITH_NAMED_STRUCTURE_OR_PARAMETER_BLOCKER
```
