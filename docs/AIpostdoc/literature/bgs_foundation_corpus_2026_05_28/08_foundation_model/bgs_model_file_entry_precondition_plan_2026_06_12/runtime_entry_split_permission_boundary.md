# Runtime Entry Split And Permission Boundary

Date: 2026-06-12

## Current Status

```text
RUNTIME_NO_RUN_BOUNDARY = active
```

No pydsge, Dynare, parser, solver, posterior, likelihood, MCMC, HMC, or empirical runtime is
authorized by this precondition package.

## Required Split

A future workflow must separate:

| layer | permitted by this package? | required future authority |
| --- | --- | --- |
| document-mode precondition planning | yes | current package |
| candidate model-file entry gate planning | later, if explicitly opened | new document-mode objective |
| model-file authoring | no | separate human-approved gate |
| YAML edit | no | separate human-approved gate |
| parser/solver runtime | no | separate runtime evidence contract and permission |
| empirical/posterior work | no | separate empirical evidence contract |

## Future Runtime Evidence Contract

Before any runtime command, a future plan must state:

```text
scientific or engineering question
exact candidate artifact under test
baseline/comparator
primary pass/fail criterion
veto diagnostics
explanatory diagnostics
environment and command class
artifact preserving result
what will not be concluded
```

## Fail-Closed Rule

If model-file entry and runtime execution are merged, the future gate fails as:

```text
runtime_boundary_merged_into_model_entry
runtime_readiness_claim_from_no_run_surface
```
