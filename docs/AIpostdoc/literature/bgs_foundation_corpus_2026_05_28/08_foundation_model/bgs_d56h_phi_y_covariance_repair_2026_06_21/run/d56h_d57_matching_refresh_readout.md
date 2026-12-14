# D56H-D57 Matching Refresh Readout

Date: 2026-06-21

## Verdict

```text
D56H_D57_REDUCED_DYNARE_RUNTIME_PASS_WITH_LIMITS_FINAL_EQUIVALENCE_BLOCKED
```

D56H repaired the reduced Dynare runtime surface enough to produce a finite/PD
input mode and a finite tiny MH mechanics chain. It does not produce a final
matched BGS posterior because the working Dynare surface is reduced and
diagnostic.

## Core Evidence

| item | value |
| --- | --- |
| pydsge prior surface count | 54 |
| D56H Dynare active estimated count | 48 |
| D56H mode parameter count | 48 |
| D56H mode finite `xparam1` | 48/48 |
| D56H mode finite `hh` | 2304/2304 |
| D56H mode Cholesky | pass |
| D56H tiny MH chain shape | [40, 48] |
| D56H tiny MH log posterior finite | 40/40 |
| D56H tiny MH accepted draws | 38.0 |
| matched observables/data columns | 11/11 |
| pydsge/Dynare data rows | 187/187 |

## Remaining Restrictions

The working Dynare runtime surface freezes or quarantines six pydsge-prior
quantities:

```text
phi_y, LEV, rho_g, lamb_cbl, theta, pac
```

These restrictions are diagnostic. They are why D56H is a useful reduced
runtime surface, not a final BGS posterior model.

## Blocking Gaps

See `run/d56h_d57_final_gap_ledger.tsv`. The live blockers are reduced
parameter surface, tiny-chain-only evidence, post-MH covariance/marginal-density
warnings, and missing pydsge-Dynare likelihood/posterior/OBC equivalence.

## Non-Claims

No posterior validity, convergence, parameter estimate, final BGS model,
pydsge-Dynare equivalence, shock extraction, counterfactual, or QE/CBL headline
claim is made.
