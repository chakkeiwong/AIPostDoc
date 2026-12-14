# REAL-DEEP-05 Packet: Capital Accumulation And Normalized Investment Share

Date: 2026-05-19
Primary node: `REAL-DEEP-01`
Child node: `CH-REAL-CAPITAL-ACCUMULATION-01`
Target chapter: Real side
Target class: `chapter_package`

## Operation Summary

This operation strengthens the real-side capital block by separating what is certified about the
normalized investment share from what remains blocked about the full investment-shock coefficient.

## Source Witnesses

- YAML capital accumulation:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:45`.
- YAML `parafunc` for `k_1`:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:174`.
- Trial-2 real-side proof ledger:
  `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_real_side_c58_c68/proof_obligation_ledger.md`.

## Certified Identity

YAML defines:

```text
k_1 = 1 - (1-delta)/gamma.
```

MathDevMCP certified:

```text
(1-(1-delta)/gamma)*gamma = gamma-(1-delta).
```

This shows that the normalized investment share times trend growth is the trend-growth replacement
gap:

```text
k_1*gamma = gamma - (1-delta)
```

under the YAML definition of `k_1`.

## Capital Law Boundary

YAML line 45 is:

```text
k = (1-k_1)k(-1) + k_1 i + (1+betabar*gamma)k_1 gamma^2 phiss eps_i.
```

The first two terms are consistent with a normalized partial-adjustment capital law where `k_1`
acts as the investment share. The investment-shock coefficient:

```text
(1+betabar*gamma)k_1 gamma^2 phiss
```

still requires an adjustment-cost primitive derivation.

## Proof-Tool Diagnostic

MathDevMCP did not apply the assumption:

```text
k = (1-k_1)k_lag + k_1 i + (1+B)k_1 gamma^2 S eps_i
```

as a rewrite when asked to transform the capital law. It also did not apply:

```text
k_1 = 1-(1-delta)/gamma
```

as a rewrite for `1-k_1 = (1-delta)/gamma`.

These failures reinforce the equality-assumption rewrite requirement. They are not evidence against
the hand derivation or the already certified normalized-share identity.

## Claim Status

| Claim | Status |
| --- | --- |
| normalized investment share identity | `certified` |
| `1-k_1` depreciation-survival mapping | `hand_derived_with_rewrite_tool_gap` |
| full capital accumulation law | `candidate_derivation` |
| investment-shock coefficient | `blocked_pending_adjustment_cost_primitive` |

## Chapter Readiness Delta

Real-side readiness improves from:

```text
structured_real_side_frontier_with_calvo_grouping_admitted_and_primary_template_mapping_required
```

to:

```text
structured_real_side_frontier_with_capital_share_identity_strengthened_and_shock_coefficient_blocked
```

The chapter gains a stronger capital-accumulation subclaim without promoting the investment FOC.
