# BGS Current-Best Restricted Candidate Report: D114

Date: 2026-06-26

## Executive Readout

We stopped earlier because the controller closed D112 and failed to continue to
the next safe source-backed node. That stop was not a scientific blocker and
not an overall BGS goal completion. D112 had produced a valid phase result but
the continuation rule was not applied.

The current best BGS artifact is a restricted package-local candidate, not the
final fully debugged BGS model:

```text
current best: D75-D/D76 restricted candidate, updated by D105-D113 mechanics evidence
active dimensions: 45
key active repaired dimensions: phi_y, LEV, pac, theta
fixed/deferred core blocker: lamb_cbl = 0.149
runtime/mechanics status: finite and improved, but diagnostic only
final status: useful current-best restricted candidate, not final BGS truth
```

## What We Know Now

D75-D is the leading restricted candidate because it jointly activates
`phi_y`, `LEV`, `pac`, and `theta` while fixing the hard `lamb_cbl` blocker.
D76 maps this candidate into a package-local 45-row pydsge surface and gives a
near D73/D74 objective-accounting bridge. D77 shows bounded finite mechanics.

D110 then improves the pydsge mechanics surface after later source-backed
debugging:

| diagnostic | value |
| --- | ---: |
| chain shape | `256 x 64 x 45` |
| finite log probabilities | `16384 / 16384` |
| accepted moves | `5230` |
| D105 max smoke R-hat | `1.6163023460378547` |
| D107 max smoke R-hat | `1.498722706485617` |
| D110 max smoke R-hat | `1.3999056134183565` |
| D110 `sig_i` smoke R-hat | `1.2735385308521865` |

D112 tested the concrete labor-measurement ambiguity. It rejected a blind
`mean_l=0` freeze: the D76/D110 projected mode has
`mean_l=-0.7970421298061325`, and setting `mean_l=0` lowers the log probability
by `1.7391520473256605`.

D113 tested whether the remaining nominal-policy/labor residuals have a cheap
one-scalar repair. They do not. For `rho_r`, `rho_p`, `rho`, `phi_pi`, and
`sig_l`, the best deterministic profile point is the projected mode itself.

## Current Code Artifacts

| role | path |
| --- | --- |
| leading Dynare candidate | `bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_joint.mod` |
| D75-D mode | `bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_joint_mode.mat` |
| restricted pydsge YAML | `bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml` |
| matched-H Dynare replay | `bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/d76_d75d_matchedH_replay.mod` |
| bounded MH200 `.mod` | `bgs_d77_leading_d75d_candidate_consolidation_and_posterior_preflight_2026_06_23/local_inputs/d77_d75d_mh200.mod` |
| bounded MH200 chain | `bgs_d77_leading_d75d_candidate_consolidation_and_posterior_preflight_2026_06_23/local_inputs/d77_d75d_mh200/metropolis/d77_d75d_mh200_mh1_blck1.mat` |
| current-best pydsge smoke backend | `bgs_d110_d107_confirmatory_longer_protocol_2026_06_26/run/output/d110_d107_confirmatory_longer_64w256.h5` |
| D112 `mean_l` profile | `bgs_d112_current_best_consolidation_and_mean_l_normalization_preflight_2026_06_26/run/d112_mean_l_profile.tsv` |
| D113 scalar profiles | `bgs_d113_nominal_policy_labor_profile_and_current_best_decision_2026_06_26/run/d113_scalar_profiles.tsv` |

## Accepted Source/Code Delta Reasoning

| delta | status | reason |
| --- | --- | --- |
| D105 dual-QE sorted-root handling | current-best mechanics component | improves QE root geometry without source edits |
| D107 SW/Pfeifer executable capital-shock convention | current-best mechanics component | improves investment residual family; treated as executable-code convention sensitivity, not BGS typo proof |
| D109 risk-premium/deposit-wedge scaling | rejected | would double-count or alter BGS `u` wedge role |
| D112 `mean_l=0` freeze | rejected | worsens deterministic log kernel; active `mean_l` is likelihood-relevant |
| D113 scalar residual anchors | rejected as repair | no one-scalar source/prior/local anchor improves `rho_r`, `rho_p`, `rho`, `phi_pi`, or `sig_l` |

## Remaining Blockers

The current blockers are preserved in `blocker_table_d114.md`. The short
version is:

```text
active lamb_cbl remains blocked
full 54-row surface remains blocked
posterior convergence/validity is not established
nominal-policy/labor residual geometry remains diagnostic-only
mean_l remains active/watched, not frozen
pydsge-Dynare exact objective equivalence is not proven
shock/counterfactual replication is not authorized
```

## Nonclaims

```text
No final fully active BGS model is claimed.
No full 54-parameter estimation surface is established.
No posterior convergence or validity is established.
No shock extraction or counterfactual readiness is established.
No QE/CBL headline replication is claimed.
No unique final BGS truth is claimed.
```

## Next Meaningful Frontier

The next real decision is not another small scalar profile. It is one of:

1. Accept this as the current-best restricted candidate report and stop BGS
   debugging for now.
2. Launch a real posterior protocol for the restricted candidate, with explicit
   convergence diagnostics and budget.
3. Reopen the harder model-reconstruction problem: source-backed active
   `lamb_cbl` and full-54 restoration.

If the goal is final empirical replication, option 2 is required and option 3
may be required depending on whether the fixed `lamb_cbl` restriction is
acceptable.
