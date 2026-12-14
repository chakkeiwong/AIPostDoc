# BGS D80 Report: Option C `lamb_cbl` Debugging And Option B Protocol

## Bottom Line

D80 did **not** repair active `lamb_cbl`. It did produce a clearer and more
usable diagnosis.

Active `lamb_cbl` is not an SVD/Cholesky-overstrictness problem in the current
artifacts. The active matrix has nonfinite entries, with the full row/column
localized to `lamb_cbl`. SVD/eigendecomposition can diagnose this, but it cannot
turn an undefined Hessian row into a valid posterior covariance.

The current defensible path is:

1. keep D75-D as the leading restricted candidate;
2. treat `lamb_cbl` as fixed/profiled at the BGS low posterior anchor `0.149`;
3. run Option B posterior work only as a restricted D75-D posterior protocol;
4. state explicitly that active `lamb_cbl`, full 54-row BGS, and shock/
   counterfactual claims remain outside the gate.

## Candidate State After D80

| item | status |
| --- | --- |
| leading candidate | D75-D restricted matched candidate |
| active key dimensions | `phi_y`, `LEV`, `pac`, `theta` |
| fixed/profiled key dimension | `lamb_cbl=0.149` |
| estimated dimensions | 45 |
| Dynare mode/covariance | D75 finite/PD; `hh=2025/2025`, Cholesky pass |
| pydsge mapping | D76 45-row restricted surface |
| objective accounting | D76 posterior residual about `2.01`; likelihood residual about `0.24` |
| bounded mechanics | D77 MH200 finite mechanics |
| active `lamb_cbl` | still blocked |

## Option C Evidence

D80 rank-aware diagnostics inspected active/fixed `lamb_cbl` artifacts from
D75, D62, and D60.

Key result:

| artifact | classification | key fact |
| --- | --- | --- |
| D75 active `lamb_cbl` | nonfinite, not SVD-repairable | `lamb_cbl ~= 1e-6`; full nonfinite `lamb_cbl` row/column |
| D75 active after dropping `lamb_cbl` | finite positive definite | Cholesky pass; min eigenvalue about `0.8219` |
| D75-D fixed `lamb_cbl=0.149` | finite positive definite | Cholesky pass; min eigenvalue about `1.0841` |
| D62 active `lamb_cbl` | nonfinite, not SVD-repairable | lower-bound active failure repeats |
| D62 fixed source `lamb_cbl=2` candidate | finite positive definite | predecessor fixed-source control |

This separates two facts that were previously easy to blur:

- The rest of the D75 active candidate is numerically coherent after removing
  `lamb_cbl`.
- The active `lamb_cbl` direction itself is not a semidefinite rank-deficiency
  that can be sampled with an SVD square root.

## Profile Evidence

D80 also ran fixed-`lamb_cbl` profile replays from the D75-D active-parameter
mode at:

```text
0, 0.05, 0.149, 0.5, 1, 2, 3
```

All points printed finite initial log-posterior/log-likelihood and Laplace log
data density values. The printed values worsen as `lamb_cbl` rises:

| `lamb_cbl` | initial log posterior/likelihood | Laplace log data density |
| ---: | ---: | ---: |
| 0 | -1051.5573 | -1157.209898 |
| 0.05 | -1051.7959 | -1157.448534 |
| 0.149 | -1052.2719 | -1157.924502 |
| 0.5 | -1053.9965 | -1159.649149 |
| 1 | -1056.5533 | -1162.205894 |
| 2 | -1062.0190 | -1167.671661 |
| 3 | -1067.9541 | -1173.606771 |

The profile variants exit with return code `-11` after printing and do not write
`results.mat`, so this is log-output sensitivity evidence rather than a complete
replay gate. The already accepted runnable code gate remains D75/D76/D77.

## Interpretation

The profile and rank diagnostics are consistent with the BGS text: the paper
says `lambda_CBL=0` means liquidity injections have no effect, and reports a low
posterior estimate `0.149` with limited liquidity effects.

D80 therefore strengthens the current scientific story:

- the active `lamb_cbl` posterior direction is a boundary/nonidentification
  problem in our current reconstruction;
- the restricted D75-D candidate is usable as a finite code artifact only if
  `lamb_cbl` is fixed/profiled;
- posterior work should be explicitly labeled restricted/profiled.

## Option B Protocol

D80 wrote the posterior protocol here:

```text
option_b_posterior_protocol_d80.md
```

The next posterior run should be a D81 package, not an unbounded continuation
inside D80. It should start from D75-D and run:

1. B1 small reproducibility chains;
2. B2 four-chain diagnostic posterior;
3. B3 publication-grade candidate only if B2 passes.

The protocol requires finite chains, acceptance diagnostics, split R-hat, ESS,
trace inspection, and repeated nonclaims that `lamb_cbl` is fixed/profiled.

## Current Code Artifacts

| role | path |
| --- | --- |
| D75-D `.mod` | `bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_joint.mod` |
| D75-D mode | `bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_joint/Output/d75d_joint_mode.mat` |
| D76 restricted pydsge YAML | `bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml` |
| D77 MH200 `.mod` | `bgs_d77_leading_d75d_candidate_consolidation_and_posterior_preflight_2026_06_23/local_inputs/d77_d75d_mh200.mod` |
| D80 rank diagnostic | `run/d80_rank_aware_hessian_summary.tsv` |
| D80 profile diagnostic | `run/d80_lamb_cbl_profile_short_summary.tsv` |

## Remaining Blockers

| blocker | status |
| --- | --- |
| active `lamb_cbl` | unresolved; not SVD-repairable in current artifacts |
| full 54-row active surface | unresolved |
| profile variants writing `results.mat` | unresolved engineering issue; printed profile values are preserved |
| posterior convergence | not run |
| shock/counterfactual readiness | not authorized |
| final unique BGS truth | unsupported |

## Recommended Next Step

Run D81 Option B posterior protocol from D75-D as a restricted/profiled model.
Do not spend the next phase trying more blind active-`lamb_cbl` optimizer
branches. A future active-`lamb_cbl` repair should require a new source-backed
parameterization or transformation rationale.

## Verdict

`D80_ACTIVE_LAMB_CBL_RANK_AWARE_BOUNDARY_CLASSIFIED_D75D_OPTION_B_READY`

D80 is a phase close, not overall project completion.
