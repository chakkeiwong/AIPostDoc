# HH-DEEP-04 Packet: Household SDF To Banking C.75 Bridge

Date: 2026-05-19
Primary node: `HH-DEEP-01`
Child node: `CH-HH-SDF-TO-BANKING-01`
Target chapters: Household block; banking mechanism
Target class: `chapter_package`

## Operation Summary

This operation links two previously separate local results:

1. household intertemporal conditions determine the sign convention for a stochastic-discount-factor
   ratio;
2. banking C.75 uses that ratio to determine the deposit-return contribution to banker value.

The result is a cross-chapter dependency: final banking C.75 sign adjudication cannot be completed
without an explicit household SDF convention.

## Source Witnesses

- Household C.52 Euler packet:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/HH_DEEP_02_euler_recursion_packet.md`.
- Banking C.75 SDF sign packet:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/BANK_DEEP_03_c75_sdf_sign_packet.md`.
- YAML C.75:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:64`.

## Bridge Logic

The banker SDF identity used by the banking packet is:

```text
(Lambda_t/Lambda_{t-1}) R^d_t = 1.
```

In log deviations:

```text
Delta log Lambda_t + rd_t = 0,
Delta log Lambda_t = -rd_t.
```

The household Euler packet proved that the C.52 recursion is sign-sensitive: using the wrong
return sign leaves residual `2*rr*(1-a)`. The banking packet proved the same kind of sign
sensitivity for C.75: plus and minus deposit-return worlds differ by `2*OM*rd`.

Therefore, the household SDF convention is not a cosmetic notation choice. It is an upstream
dependency for the banking C.75 sign branch.

## Cross-Chapter Dependency

| Dependency | Status |
| --- | --- |
| household Euler return-sign convention | locally certified for C.52 recursion |
| household SDF ratio convention | partially derived; full multiplier normalization blocked |
| banking C.75 minus branch | strengthened under local SDF identity |
| banking C.75 final paper-sign adjudication | blocked until household SDF/source convention is explicit |

## Hypothesis-World Consequences

| World | Decision |
| --- | --- |
| `HH-SDF-RATIO-MINUS-DEPOSIT` | strengthened as cross-chapter bridge. |
| `BANK-C75-YAML-MINUS-PRIMITIVE` | remains dominant local branch. |
| `BANK-C75-PAPER-PLUS-LITERAL` | survives as source/sign-convention review debt. |
| `SDF-SIGN-IS-LOCAL-NOTATION-ONLY` | rejected; it changes certified residuals. |

## Chapter Readiness Delta

Household readiness improves from:

```text
structured_household_frontier_with_C52_and_portfolio_local_FOC_subclaims_admitted
```

to:

```text
structured_household_frontier_with_SDF_to_banking_dependency_explicit
```

Banking readiness also improves as a dependency map, but not as final sign admission.
