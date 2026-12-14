# BGS D118 Active `lamb_cbl` Model-Design Decision Package Plan

Date: 2026-06-27

## Phase Objective

D118 follows the D117 repaired diagnostic-contract close. D117 showed that
Lane A and B16 no longer have an evidence-backed short-run DIME method blocker
under the repaired diagnostic contract, but active `lamb_cbl` remains a separate
model-design/source-identification blocker.

D118 asks whether active `lamb_cbl` should remain outside the main usable
posterior lane, or whether current source/runtime evidence justifies bringing
it back into the main active-54 lane.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the current BGS source/YAML/runtime evidence justify estimating active `lamb_cbl` as an ordinary interior parameter in the next main posterior protocol? |
| baseline/comparator | D117 repaired diagnostic-contract close; D115-B1/B2/B6b `lamb_cbl` source/profile evidence; D65/D66 finite-family `lamb_cbl` boundary reports; BGS paper text/YAML anchors. |
| primary criterion | A source- and evidence-grounded lane decision: either active `lamb_cbl` is admitted to the main posterior lane, or it remains a separate model-design/boundary-identification lane while the fixed-low/restricted candidate proceeds. |
| veto diagnostics | source-free model redesign, source YAML/data/model edits, treating conditional profiles as posterior validity, treating boundary evidence as proof that liquidity effects are zero, or launching another sampler rung before resolving the model-design boundary. |
| explanatory diagnostics | BGS paper statements, YAML/source equation rows, D64/D65/D66 boundary evidence, D115 conditional profiles, D89 H2/H3 CBL observation-state audit, and D117 repaired sampler-diagnostic evidence. |
| not concluded | No posterior validity, final BGS code/doc, active `lamb_cbl` repair, full-54 BGS truth, shock extraction, counterfactual readiness, QE/CBL headline replication, or claim that true liquidity effects are zero. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| turning a decision package into a final model claim | PASS: D118 can route lanes only; it cannot certify posterior validity or final BGS truth. |
| using the BGS low estimate as proof of zero liquidity effects | PASS: D118 treats low/boundary estimates as identification/model-design evidence, not economic truth. |
| ignoring the paper's economic role for `lambda_CBL` | PASS: the package must include BGS source anchors where `lambda_CBL` relaxes the bank incentive constraint and where the paper says `lambda_CBL=0` removes liquidity effects. |
| ignoring runtime/profile evidence | PASS: the package must include D64/D65/D66 and D115 profile evidence, including boundary movement and monotone profile deterioration away from the boundary. |
| running a blind posterior/sampler rung | PASS: D118 is no-new-runtime. A later posterior protocol must be separately declared after the lane decision. |
| silently editing source/YAML/model files | PASS: D118 writes documentation artifacts only. |

Audit verdict:

```text
D118_PLAN_AUDITED_NO_RUNTIME_MODEL_DESIGN_DECISION_ONLY
```

## Work Order

1. Build a source/runtime evidence matrix for active `lamb_cbl`.
2. Decide whether active `lamb_cbl` belongs in the main posterior lane or a separate model-design lane.
3. Write a senior-PI-readable decision package with exact nonclaims and next nodes.
4. Patch the master program row for D118.

## Close Conditions

```text
D118_ACTIVE_LAMBCBL_DECISION_PACKAGE_ACCEPTS_RESTRICTED_MAIN_POSTERIOR_LANE_WITH_SEPARATE_MODEL_DESIGN_LANE
D118_ACTIVE_LAMBCBL_DECISION_PACKAGE_ADMITS_ACTIVE_LAMBCBL_TO_MAIN_POSTERIOR_LANE
D118_BLOCKED_PENDING_SOURCE_EVIDENCE_OR_PI_DECISION
```

D118 is not the overall BGS endpoint unless final code and final document gates
pass, which this plan does not assume.
