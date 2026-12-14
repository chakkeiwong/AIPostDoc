# D120 Phase Close Record

Date: 2026-06-27

## Verdict

```text
D120_ACTIVE_LAMBCBL_SOURCE_MODEL_BLOCKED_RESTRICTED_LANE_REMAINS_MAIN
D120_NODE_001_NO_NEW_ACTIVE_LAMBCBL_RUNTIME_BRANCH_YET
```

D120 closes a source/derivation phase for the separate active-`lamb_cbl`
model-design lane. It does not close the overall BGS project, and it does not
repair active `lamb_cbl`.

## Decision Table

| decision | status | reason |
| --- | --- | --- |
| Estimate active `lamb_cbl` as an ordinary main-lane interior parameter | rejected | D115/D75 profiles and Hessian evidence repeatedly localize boundary/weak-identification behavior to `lamb_cbl`; D118 already rejected this lane. |
| Treat D119 fixed-low `lamb_cbl=0.149` as the main usable runtime lane | retained | This is the already-running restricted sensitivity, not active restoration. |
| Reopen D83 H1/H2/H3 as immediate runtime branches | rejected | H1 is not paper-zero; H2/H3 leave or expose the CBL observation/state issue and were already classified by D89 as weak-identification/nonidentification evidence. |
| Use D34 CBL sign checks as active repair evidence | rejected | D34 is local mechanism/proxy evidence only and forbids CBL policy validation or final model claims. |
| Nominate a new active-`lamb_cbl` runtime branch now | rejected | No source-backed five-object contract currently justifies runtime. |
| Prepare D121 active-CBL contract options after D119 classification | accepted | The next active-CBL frontier should be boundary-aware prior/likelihood, no-CBL-observable PI decision, or joint `lamb_cbl`/`NU_CBL` algebra equivalence/model-change note. |

## Evidence Contract Status

| criterion | status |
| --- | --- |
| BGS paper equation (6), low-estimate discussion, Appendix C.71, and robustness-exclusion anchors inspected | pass |
| YAML incentive row, lagged CBL cashflow, CBL process/observable, and `NU_CBL` formula inspected | pass |
| D83/D89 paper-zero branch evidence incorporated | pass |
| D115 profile/boundary evidence incorporated | pass |
| D34 local CBL sign/proxy nonclaim incorporated | pass |
| source YAML/data/model edits | none |
| new active runtime branch | none |

## Artifacts Written

| artifact | role |
| --- | --- |
| `source_code_anchor_matrix.md` | source/code/runtime anchors constraining active `lamb_cbl` repair |
| `hypothesis_node_table.md` | source-blocked/runtime-nominated/deferred/PI-decision classification table |
| `cbl_five_object_derivation_map.md` | derivation map across incentive effect, lagged cashflow, CBL state, CBL observable, and `NU_CBL`/prior contract |
| `node_cards/d120_node_001_cbl_five_object_derivation_map.md` | compact node close |
| `d120_phase_close_record.md` | this close record |

## Main Interpretation

The active-`lamb_cbl` problem is not a sampler-length problem. The source and
code imply that a proposed CBL repair must state what happens to five distinct
objects:

```text
contemporaneous bank-incentive CBL effect
lagged old-bank CBL cashflow
CBL AR(1) state process
CBL observable/measurement equation
NU_CBL/shadow-value recursion and prior/support contract
```

Earlier zero-effect variants did not solve all five. H1 leaves a nonzero
implemented incentive effect through `NU_CBL` and leaves lagged cashflow. H2
zeroes the total contemporaneous incentive effect but leaves lagged cashflow and
the observed CBL state. H3 zeroes the two bank-effect rows but still leaves the
CBL process and observable in the estimation target.

Therefore D120 does not authorize a new active-`lamb_cbl` runtime branch. The
restricted fixed-low D119 lane remains the main usable lane under explicit
active-CBL/full-54 nonclaims.

## Next Frontier

After D119 is classified, choose the next active-CBL frontier based on the
scientific target:

```text
D121_BOUNDARY_AWARE_LAMBCBL_PRIOR_LIKELIHOOD_CONTRACT
D121_CBL_OBSERVATION_STATE_ROBUSTNESS_TARGET_PI_DECISION_PACKAGE
D121_JOINT_LAMBCBL_NUCBL_ALGEBRA_EQUIVALENCE_OR_MODEL_CHANGE_NOTE
```

D120 recommends `D121_BOUNDARY_AWARE_LAMBCBL_PRIOR_LIKELIHOOD_CONTRACT` only if
the next target remains full active restoration. It recommends the PI-decision
package if the next target is a no-CBL-observable robustness model, because that
changes the empirical target relative to the main BGS Section 5 estimation.

## Nonclaims

```text
No active lamb_cbl repair.
No posterior validity.
No full-54 BGS truth.
No proof that liquidity effects are zero.
No pydsge-Dynare equivalence.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No source YAML/data/model edit.
No overall project completion claim.
```
