# D56D-A Matching Harness Readout

Date: 2026-06-20

## Verdict

```text
D56D_A_MATCHING_HARNESS_BUILT_WITH_BOUNDARY_BLOCKER_VISIBLE
```

The harness resolved all declared D55/D54/D56-C source artifacts and built
parameter, observable/data, and prior-boundary tables for the planning-leading
Dynare-pydsge comparison.

## Core Diagnostics

| item | value |
| --- | --- |
| source artifacts present | True |
| Dynare active estimated entries | 52 |
| D56-C mode parameter count | 52 |
| D56-C finite `xparam1` | 52/52 |
| D56-C finite `hh` | 2500/2704 |
| D56-C nonfinite `hh` entries | 204 |
| Dynare observables | 11 |
| matched observable/data columns | 11 |
| D56-C data rows | 187 |
| pydsge data rows | 187 |

## Boundary Interpretation

`rho_g` and `lamb_cbl` remain the direct D56-C boundary/Hessian suspects.
`theta` and `pac` are not active estimated rows in D56-C because they are under
the inherited D56-B prior-warning quarantine; they may still shape the surface
through calibration but are not the immediate nonfinite-Hessian row names.

The next safe frontier is to create explicit package-local repair variants for
the direct suspects and run bounded parser/mode diagnostics. These variants are
diagnostic hypotheses only, not production prior-policy changes.

## Preserved Non-Claims

This harness does not certify posterior validity, convergence, parameter
estimates, branch truth, final BGS model correctness, shock extraction,
counterfactual replication, QE/CBL headline validity, or pydsge-Dynare
equivalence.
