# Senior PI Readout: D66

Date: 2026-06-22

D66 gives a clean endpoint for the current debugging run:

```text
We have a final finite-family code/report package, not a final fully estimated BGS model.
```

Use these as the current best code artifacts:

| family | use when | code |
| --- | --- | --- |
| D63 | you want active `phi_y` and active `LEV` | `../bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40.mod` |
| D64 | you want active `pac` and active `theta` | `../bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40.mod` |

Both run in Dynare with finite/PD and bounded 40-draw mechanics evidence. The
remaining hard problem is active `lamb_cbl`: the paper itself puts this
parameter near the zero-effect boundary, and our low-support active probe
collapses to that boundary with singular Hessian geometry.

Decision needed from senior PI:

```text
Do we accept a restricted finite-family replication-status report, or do we
authorize a focused CBL measurement/boundary-parameterization investigation?
```

No posterior/counterfactual/QE headline should be claimed from the current
package.

