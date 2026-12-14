# BGS D110 D107 Confirmatory Longer Protocol And Residual Stability Audit Plan

Date: 2026-06-26

## Phase Objective

D110 follows:

```text
D109_RISK_PREMIUM_SCALING_REJECTED_DOUBLE_COUNT_OR_MODEL_CHANGE
```

The objective is to rerun the D107 candidate with a bounded longer diagnostic
to determine whether the remaining residual rankings are stable, improve with
runtime length, or reveal a new source-backed next node.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Is the D107 SW executable capital-shock convention candidate robust enough under a longer bounded diagnostic to serve as the current best pydsge mechanics candidate? |
| baseline/comparator | D107 64-walker x 128-step candidate; D105 dual-QE sorted-root baseline. |
| primary criterion | finite log probabilities, movement, global and watched smoke R-hat movement versus D107, and residual-rank stability/change. |
| veto diagnostics | setup failure, nonfinite starts, no movement, global max worsening above D107 by more than `0.05`, or treating smoke R-hat as posterior convergence. |
| explanatory diagnostics | top residual rank table, watched parameters, accepted moves, D107-D110 movement, D105-D110 movement. |
| not concluded | no posterior convergence, no posterior validity, no final BGS truth, no final code/doc gate pass. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d110_d107_confirmatory_longer_protocol_2026_06_26/` |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| blind longer run | PASS: D108/D109 first exhausted the nearest small source-code edits; D110 asks residual stability. |
| overclaiming convergence | PASS: smoke R-hat remains diagnostic only. |
| moving away from source truth | PASS: D107 convention remains package-local candidate only. |
| stopping if a new safe node appears | PASS: nominate D111 and continue if evidence supports it. |

Audit verdict:

```text
D110_PLAN_AUDITED_BOUNDED_CONFIRMATORY_DIAGNOSTIC_ONLY
```

## Close Conditions

```text
D110_D107_CANDIDATE_STABLE_CURRENT_BEST_MECHANICS_SURFACE
D110_D107_CANDIDATE_UNSTABLE_NEEDS_NEW_SOURCE_NODE
D110_RUNTIME_BLOCKED_WITH_EXACT_REASON
```

Any close condition is a phase close only, not overall BGS completion.
