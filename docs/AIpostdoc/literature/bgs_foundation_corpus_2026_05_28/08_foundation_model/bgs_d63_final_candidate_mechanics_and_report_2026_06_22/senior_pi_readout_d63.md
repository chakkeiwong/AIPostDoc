# Senior PI Readout: D63

Date: 2026-06-22

D63 gives us the first coherent package-local Dynare candidate that has both a
finite/PD mode and bounded short-MH mechanics.

Current best code artifact:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40.mod
```

Runtime evidence:

```text
mode/covariance: inherited from D62, finite/PD
MH mechanics: 40 x 43 finite chain entries, 40/40 finite log-kernel values
```

What is active:

```text
phi_y, LEV
```

What is fixed by source-calibrated restriction:

```text
lamb_cbl=2, pac=1, theta=0.95, zeta_w=0.7, rho_i=0.5, rho_w=0.7, rho_z=0.7
```

Remaining blockers:

| blocker | status |
| --- | --- |
| active `lamb_cbl` | still lower-bound/full-row blocked |
| active `pac` | still lower-bound/full-row blocked |
| active `theta` | requires admissible-support derivation |
| pydsge-Dynare equivalence | not certified |
| posterior/convergence | not established |
| shock/counterfactuals | not authorized or supported |

Recommended next step: write the model/documentation chapter around this
restricted candidate family and its blockers, or authorize a new support
derivation specifically for active `lamb_cbl`, active `pac`, and active
`theta`.

