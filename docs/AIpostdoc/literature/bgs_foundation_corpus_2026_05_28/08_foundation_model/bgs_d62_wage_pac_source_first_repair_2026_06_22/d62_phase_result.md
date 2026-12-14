# D62 Phase Result

Date: 2026-06-22

## Verdict

```text
D62_PHASE_CLOSE_PARTIAL_CANDIDATE_REPAIR_NOT_OVERALL_GOAL_COMPLETE
```

D62 did not produce final debugged BGS code or a final report/doc. It did
produce a coherent source-calibrated partial candidate: active `phi_y` and
active `LEV` can pass the Dynare finite/PD covariance gate together when
`zeta_w`, `lamb_cbl`, `pac`, `theta`, and key persistence parameters are kept
at source-supported values.

## What D62 Repaired

D61 left active `LEV` failing through a full `zeta_w` row. D62 inspected the
SW-inherited wage block and found a source-supported diagnostic: BGS calibrates
`zeta_w=0.7`, while the estimated prior is centered at `0.5` and D61 failure
modes pushed `zeta_w` near the upper region. Fixing source `zeta_w=0.7` repairs
active `LEV`.

The stronger D62 candidate is:

```text
d62i_phiy_lev_lcblsrc_zwsrc
```

It passes finite/PD covariance with:

- active `phi_y`;
- active `LEV`;
- fixed source `zeta_w=0.7`;
- fixed source `lamb_cbl=2`;
- fixed source `pac=1`;
- fixed source `theta=0.95`;
- fixed source `rho_i=0.5`, `rho_w=0.7`, and `rho_z=0.7`.

## What D62 Did Not Repair

| front | D62 result |
| --- | --- |
| active `lamb_cbl` | still fails; mode pushes `lamb_cbl` to the lower bound and Hessian has a full `lamb_cbl` row |
| active `pac` | still fails; mode pushes `pac` to the lower bound and Hessian has a full `pac` row |
| active `theta` | not run; still requires admissible support/parameterization because D60/D61 showed banker-admissibility failures |
| final code/report | not reached; no bounded mechanics confirmation or final senior-PI-readable report yet |

## Current Best Artifacts

| role | path |
| --- | --- |
| D62 package | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d62_wage_pac_source_first_repair_2026_06_22/` |
| merged evidence | `d62_merged_evidence_table.md` |
| gap ledger | `d62_gap_ledger.md` |
| best D62 candidate `.mod` | `local_inputs/d62i_phiy_lev_lcblsrc_zwsrc.mod` |
| best D62 candidate mode | `local_inputs/d62i_phiy_lev_lcblsrc_zwsrc/Output/d62i_phiy_lev_lcblsrc_zwsrc_mode.mat` |

## Next Frontier

The next justified block is D63: package-local final-candidate mechanics and
report assembly for `d62i_phiy_lev_lcblsrc_zwsrc`, with explicit nonclaims for
fixed `lamb_cbl`, fixed `pac`, fixed `theta`, posterior validity, and
pydsge-Dynare equivalence. D63 should not attempt active `lamb_cbl`, active
`pac`, or active `theta` without a new support derivation.

