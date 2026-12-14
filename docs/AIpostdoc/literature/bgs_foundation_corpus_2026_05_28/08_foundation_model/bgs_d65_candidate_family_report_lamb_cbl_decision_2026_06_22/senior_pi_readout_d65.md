# Senior PI Readout: D65

Date: 2026-06-22

## Bottom Line

We now have two runnable BGS candidate families, not a final BGS model.

| family | active | fixed | code |
| --- | --- | --- | --- |
| D63 | `phi_y`, `LEV` | `lamb_cbl`, `pac`, `theta`, `zeta_w`, `rho_i`, `rho_w`, `rho_z` | `../bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40.mod` |
| D64 | `pac`, `theta` | `phi_y`, `LEV`, `lamb_cbl`, `zeta_w`, `rho_i`, `rho_w`, `rho_z` | `../bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40.mod` |

Both pass finite/PD and bounded 40-draw Dynare mechanics gates. Neither passes
posterior validity, pydsge-Dynare equivalence, shock extraction, or final BGS
truth gates.

## Main Decision

Do not run more blind active-`lamb_cbl` debugging.

The paper says `lambda_CBL=0` means liquidity injections have no effect and
reports a posterior close to zero. D64 lowered support below the old artificial
bound; active `lamb_cbl` moved to about `1e-6` and produced a full nonfinite
Hessian row/column. That is enough to classify it as a source-backed
boundary/identification blocker.

## What This Means For The Project

The practical next step is a final finite-family report/code package unless we
first create a new source-backed CBL measurement or boundary-parameterization
hypothesis.

D65 does not require senior-PI intervention. It does require discipline:
future `lamb_cbl` work must start from source/code/math, not another optimizer
restart.

## Recommended D66

```text
BGS_D66_FINAL_FINITE_FAMILY_REPORT_AND_OPTIONAL_LAMB_CBL_SOURCE_NODE
```

D66 should assemble the final senior-PI-readable finite-family report and only
open a new `lamb_cbl` node if it can state a concrete source-backed measurement
or boundary-parameterization hypothesis.

