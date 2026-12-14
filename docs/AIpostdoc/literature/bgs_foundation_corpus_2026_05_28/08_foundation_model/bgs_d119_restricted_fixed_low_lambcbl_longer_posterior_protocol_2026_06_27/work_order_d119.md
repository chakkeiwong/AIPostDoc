# D119 Supervised Timed Worker Work Order

Date: 2026-06-27

Work order ID: `D119_RESTRICTED_FIXED_LOW_LAMBCBL_LONGER_POSTERIOR_PROTOCOL`

Supervisor: Codex

Worker: package-local D119 runner

Time box: 8 hours authorized by the PI, with bounded runtime nodes.

## Objective

Advance the BGS project toward final debugged code and final report by testing
whether the D117/D118 selected restricted fixed-low-`lamb_cbl` candidate can
support a longer posterior diagnostic and senior-PI-readable restricted-candidate
report.

## Endpoint And Winning Line

| field | value |
| --- | --- |
| endpoint advanced | `final_debugged_restricted_candidate_or_honest_blocked_report` |
| current board state | D117 repaired the DIME diagnostic contract; D118 rejected active `lamb_cbl` from the next main posterior lane. |
| winning line | Pass longer restricted-candidate diagnostics and write report/code paths, or close with exact blockers and next source-backed nodes. |
| current move value | D119 is the required posterior-diagnostic gate before any final empirical or shock/counterfactual claim. |

## Allowed Work

- Package-local Python scripts, HDF backends, TSV/JSON summaries, node cards,
  close records, and reports.
- Bounded pydsge/emcee/DIME diagnostics on the restricted 45-dimensional lane.
- Source/code inspection of local D117/D118/D114/D76/D110/D91 artifacts.
- Safe same-lane follow-up nodes if D119-A1 closes before the timebox and the
  evidence contract still has a useful frontier.

## Forbidden Work

- Source YAML/data/model edits.
- Branch deletion or destructive cleanup.
- Unbounded posterior/MCMC.
- Shock extraction or counterfactuals.
- External disclosure.
- Final active-54, active-`lamb_cbl`, QE/CBL headline, or unique BGS truth
  claims unless separate final gates pass.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the restricted fixed-low-`lamb_cbl` main lane support a longer bounded posterior diagnostic under the repaired D117 contract? |
| baseline/comparator | D117-A2 Lane-A four-replicate preflight and D114 current-best restricted candidate. |
| primary criterion | Longer independent DIME ensembles are finite/moving, have acceptable acceptance, interpretable tau diagnostics, compatible watched summaries, and no severe log-probability disagreement. |
| veto diagnostics | missing inputs, setup dimension mismatch, nonfinite log probabilities, zero movement, artifact overwrite, source edits, old R-hat gate overpromotion, or full-BGS overclaim. |
| explanatory diagnostics | acceptance, log-probability quantiles, tau, `nsteps/(50*tau)`, watched-spread tables, posterior summaries, run manifest. |
| not concluded | No full 54-row BGS, active `lamb_cbl` repair, shock extraction, counterfactual readiness, QE/CBL headline replication, or final unique BGS truth. |
| preserving artifact | this D119 package directory |

## Checkpoint Cadence

| checkpoint | worker artifact |
| --- | --- |
| start | D119 plan, work order, runner, and command log |
| runtime | heartbeat updates in the Codex session; HDF backend grows under `run/output/` |
| node close | JSON/TSV summaries and node card |
| end | phase close record and senior-PI readout |

## Close Requirements

The D119 close must include artifact manifest, decision table, evidence-contract
status, exact nonclaims, next frontier, and senior-PI readout. It must not call a
phase close overall project completion unless final code and final document gates
pass.
