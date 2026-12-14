# HH-DEEP-02 Packet: C.52 Euler Recursion And Sign-Sensitive Rejected World

Date: 2026-05-19
Primary node: `HH-DEEP-01`
Child nodes: `CH-HH-EULER-01`, `CH-HH-SDF-01`
Target chapter: Household block
Target class: `chapter_package`

## Operation Summary

This operation strengthens the household chapter by deriving the compact C.52 consumption Euler
recursion from a marginal-utility recursion and recording a sign-sensitive rejected world.

It does not prove the full household problem. It proves a local algebraic step: if the marginal
utility object has habit term `a = h/gamma`, labor term coefficient `zeta`, and intertemporal
condition with the correct real-return sign convention, then the C.52 lag/lead/labor/return
recursion follows.

## Source Witnesses

- YAML C.52 line:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:27`.
- Trial-2 household package:
  `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_household_c52_c57/chapter_package_candidate.md`.
- Previous household packet in this run:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/HH_DEEP_01_habit_sdf_packet.md`.

## Local Objects

Let:

```text
a = h/gamma,
rr_t = r_t - Pi_{t+1} + u_t,
zeta = (sig_c - 1)c_2.
```

Use the marginal-utility proxy:

```text
lambda_t = -sig_c(c_t - a c_{t-1}) + zeta l_t.
```

The C.52-style recursion is:

```text
c_t =
  a/(1+a) c_{t-1}
  + 1/(1+a)c_{t+1}
  + zeta/(sig_c(1+a))(l_t-l_{t+1})
  - (1-a)/(sig_c(1+a)) rr_t.
```

This is the YAML structure after substituting `a=h/gamma` and `zeta=(sig_c-1)c_2`.

## Proposition: Correct-Sign Intertemporal Condition Produces C.52

### Statement

Under the local marginal-utility object above, C.52 follows from:

```text
lambda_t = lambda_{t+1} + (1-a) rr_t.
```

### Proof

Start from:

```text
-sig_c(c_t-a c_{t-1}) + zeta l_t
= -sig_c(c_{t+1}-a c_t) + zeta l_{t+1} + (1-a)rr_t.
```

Collect terms in `c_t`:

```text
sig_c(1+a)c_t
= sig_c a c_{t-1} + sig_c c_{t+1}
   + zeta(l_t-l_{t+1}) - (1-a)rr_t.
```

Divide by `sig_c(1+a)`:

```text
c_t =
  a/(1+a)c_{t-1}
  + 1/(1+a)c_{t+1}
  + zeta/(sig_c(1+a))(l_t-l_{t+1})
  - (1-a)/(sig_c(1+a))rr_t.
```

This is the C.52/YAML line-27 recursion.

### MathDevMCP Evidence

MathDevMCP certified the equality after substituting the proposed `c_t` recursion into the two
sides of the intertemporal condition.

Backend: `sympy`.
Status: `equivalent`.
Reason: simplified lhs-rhs to zero.

## Rejected World: Opposite Return Sign

The run also tested the opposite sign convention:

```text
lambda_t = lambda_{t+1} - (1-a) rr_t.
```

With the same C.52 candidate recursion, MathDevMCP returned residual:

```text
2*rr_t*(1-a).
```

Therefore the opposite-sign Euler convention is rejected for this C.52 recursion except special
cases such as `rr_t=0` or `a=1`.

## Claim Status

| Claim | Status |
| --- | --- |
| `HH-C52-LOCAL-RECURSION` | `proved_under_marginal_utility_proxy_and_return_sign` |
| `HH-C52-OPPOSITE-RETURN-SIGN` | `rejected_except_special_cases` |
| `HH-FULL-HOUSEHOLD-FOC` | `blocked_pending_budget_constraint_and_multiplier_derivation` |
| `HH-SDF-SIGN-LINK-TO-BANKING-C75` | `strengthened_but_not_final` |

## Chapter Readiness Delta

Household readiness improves from:

```text
structured_chapter_frontier_with_habit_normalization_proof_and_sdf_dependency
```

to:

```text
structured_chapter_frontier_with_habit_normalization_and_C52_euler_recursion_proved_locally
```

The full chapter remains blocked because the budget constraint, exact utility aggregator, RANK/H2M
aggregation, and final C.57 source adjudication are still incomplete. But the parent chapter now has
a certified local Euler-recursion proposition rather than only a habit-normalization proposition.
