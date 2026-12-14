# D59 Work Order

Date: 2026-06-21

## Objective

Repair or classify the six D58-blocked dimensions by first inspecting
source/code/YAML/mod evidence and then running only source-backed package-local
diagnostics:

```text
phi_y, LEV, rho_g, theta, lamb_cbl, pac
```

## Starting Bridges

| role | D58 artifact | D59 use |
| --- | --- | --- |
| fit-best reduced bridge | `../bgs_d58_full_surface_convergence_debugging_2026_06_21/local_inputs/d58k_w48_lcbl_low_pac050_m4cov.mod` | low objective W48 comparator; fixed `lamb_cbl` low and `pac=0.50` |
| source-`pac` reduced bridge | `../bgs_d58_full_surface_convergence_debugging_2026_06_21/local_inputs/d58m_w48_pac_source1_m4cov.mod` | source-`pac=1.0` W48 comparator; fixed low `lamb_cbl` |

## Required Sequence

1. Source/code witness for each blocked dimension.
2. Hypothesis node cards with source/code evidence.
3. Package-local variants only for accepted nodes.
4. Bounded parser/Dynare diagnostics.
5. Tiny mechanics only after finite/PD.
6. Phase result and senior-PI readout.

## Nonclaims

D59 does not claim posterior validity, convergence, final BGS truth,
pydsge-Dynare equivalence, shock extraction readiness, counterfactual readiness,
or QE/CBL headline claims unless final gates pass.

