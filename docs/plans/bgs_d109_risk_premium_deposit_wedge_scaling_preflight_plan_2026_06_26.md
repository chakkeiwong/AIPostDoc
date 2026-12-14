# BGS D109 Risk-Premium/Deposit-Wedge Scaling Preflight Plan

Date: 2026-06-26

## Phase Objective

D109 follows:

```text
D108_RISK_PREMIUM_SCALING_NODE_NOMINATED
```

The objective is to determine whether the SW/Pfeifer executable risk-premium
scaling convention has a valid BGS analogue, given that BGS uses the `u` wedge
both in the consumption Euler and in the deposit-rate equation.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can a package-local BGS risk-premium/deposit-wedge scaling transformation be defined without double-counting, deleting, or misplacing the wedge? |
| baseline/comparator | D107 SW executable capital-shock convention candidate; BGS YAML risk-premium/deposit equations; SW/Pfeifer risk-premium convention note and code equations. |
| primary criterion | a source/code transformation table that either defines an exact safe runtime node or rejects the edit with exact reason. |
| veto diagnostics | changing both economics and units at once, removing `u` from the banking deposit wedge without derivation, direct SW copy despite BGS bank block, or proposing runtime before transformation accounting. |
| explanatory diagnostics | coefficient mapping around BGS `c_2`, consumption Euler, `rd=rr+u`, capital return/q equation, prior/covariance name mapping for `sig_u`/`rho_u`. |
| not concluded | no runtime improvement, no posterior validity, no final BGS truth, no BGS source correction. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d109_risk_premium_deposit_wedge_scaling_preflight_2026_06_26/` |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| blindly importing the SW risk-premium convention | PASS: D109 is preflight-only unless exact BGS mapping is shown. |
| confusing variable scaling with model change | PASS: D109 must identify whether scaling preserves all equations or changes economics. |
| ignoring BGS banking wedge | PASS: `rd=rr+u` is a hard audit item. |
| stopping at D109 if a safe runtime node exists | PASS: phase close is not overall completion. |

Audit verdict:

```text
D109_PLAN_AUDITED_RISK_PREMIUM_PREFLIGHT_ONLY
```

## Close Conditions

```text
D109_RISK_PREMIUM_SCALING_RUNTIME_NODE_NOMINATED
D109_RISK_PREMIUM_SCALING_REJECTED_DOUBLE_COUNT_OR_MODEL_CHANGE
D109_RISK_PREMIUM_PREFLIGHT_BLOCKED_WITH_EXACT_REASON
```

Any close condition is a phase close only, not overall BGS completion.
