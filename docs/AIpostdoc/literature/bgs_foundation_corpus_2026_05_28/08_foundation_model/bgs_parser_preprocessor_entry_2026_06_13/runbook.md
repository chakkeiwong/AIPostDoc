# Runbook

Date: 2026-06-13

Objective:

```text
BGS_PARSER_PREPROCESSOR_ENTRY_AND_FIXABLE_SYNTAX_REPAIR_PACKAGE
```

## Input

Source draft:

```text
../bgs_first_branch_preserving_mod_drafting_package_no_runtime_2026_06_13/bgs_first_branch_preserving_l64a_l68a_eq8a_first_draft_no_run.mod
```

Run copy:

```text
run/bgs_first_branch_preserving_l64a_l68a_eq8a_first_draft_no_run.mod
```

## Allowed Command Classes

```text
tool discovery
version checks
file copy into isolated run directory
parser/preprocessor-only command if available
text log capture
```

## Forbidden Command Classes

```text
steady
check
stoch_simul
perfect_foresight
simulation
estimation
likelihood
posterior
MCMC/HMC
empirical data code
YAML edit
```

## Close Conditions

```text
BGS_PARSER_ENTRY_PASS_WITH_LIMITS
BGS_PARSER_ENTRY_REPAIRED_AND_PASS_WITH_LIMITS
BGS_PARSER_ENTRY_BLOCKED_WITH_NAMED_ENVIRONMENT_OR_SYNTAX_BLOCKER
```
