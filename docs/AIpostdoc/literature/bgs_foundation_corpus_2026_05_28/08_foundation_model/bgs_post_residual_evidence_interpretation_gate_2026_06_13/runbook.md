# Runbook

Date: 2026-06-13

Objective:

```text
BGS_POST_RESIDUAL_RUNTIME_EVIDENCE_AND_BRANCH_STRESS_GATE_PACKAGE
```

## Inputs

Residual-only runtime package:

```text
../bgs_first_residual_only_runtime_entry_2026_06_13/
```

Generated runtime files:

```text
../bgs_first_residual_only_runtime_entry_2026_06_13/run/+bgs_resid/
../bgs_first_residual_only_runtime_entry_2026_06_13/run/bgs_resid/
../bgs_first_residual_only_runtime_entry_2026_06_13/run/bgs_resid.log
```

Branch/guard sidecars:

```text
../bgs_first_branch_preserving_mod_drafting_package_no_runtime_2026_06_13/branch_sidecar.md
../bgs_first_branch_preserving_mod_drafting_package_no_runtime_2026_06_13/guard_sidecar.md
```

## Allowed Command Classes

```text
read generated code and logs
read sidecars and close records
parse residual logs and generated-file inventories
write interpretation and next-gate decision artifacts
focused text checks
```

## Forbidden Command Classes

```text
new Dynare/Octave runtime command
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
branch rewrite
```

## Close Conditions

```text
BGS_POST_RESIDUAL_EVIDENCE_INTERPRETED_AND_NEXT_GATE_SELECTED_WITH_LIMITS
BGS_POST_RESIDUAL_EVIDENCE_BLOCKED_BY_NAMED_GENERATED_ARTIFACT_GAP
```
