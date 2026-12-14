# BANK-DEEP-01 Proof Packet: C.71 And C.76 Hardening

Date: 2026-05-19
Primary node: `BANK-DEEP-01`
Child nodes: `CH-BANK-C71-PROOF-01`, `CH-BANK-C76-OLD-BANKER-01`
Target chapter: Banking mechanism
Target class: `chapter_package`

## Operation Summary

This packet strengthens the Trial-2 banking chapter package by separating two local proof objects:

1. the C.71 incentive-constraint coefficient grouping;
2. the C.76 old-banker balance-sheet substitution that turns gross lagged asset coefficients into
   excess-return coefficients.

It does not settle the full C.77 source/runtime question, the final C.75 paper-sign issue, or
implementation readiness.

## Source Witnesses

- YAML C.71 line 56:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:56`.
- YAML C.76 line 66:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:66`.
- Trial-2 banking chapter package:
  `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_banking_c71_c76/chapter_package_candidate.md`.
- Prior banking proposition packet:
  `docs/FullRealLifeCaseStudy/04_proposition_packets/banking_c71_c75_c76_c77_proposition_packet.md`.

## Proposition 1: C.71 Capital-Side Coefficients Are A First-Order Product Expansion

Let the capital-side incentive object be:

```text
A_t = (lambda_k,t - nu_k,t) Q_t K_{b,t}.
```

Under log deviations for `Q_t` and `K_{b,t}` around nonzero steady-state values, and level
deviation for the multipliers around steady values, the first-order deviation is:

```text
dA_t =
  K_B [LAMB_K*lamb_k,t - NU_K*nu_k,t]
  + (LAMB_K - NU_K) K_B [q_t + kb_t].
```

Output-normalizing `K_B` as `KB_Y` gives the left-hand side of YAML C.71:

```text
(LAMB_K-NU_K)*KB_Y*(q+kb)
  - KB_Y*NU_K*nu_k
  + KB_Y*LAMB_K*lamb_k.
```

### MathDevMCP Evidence

MathDevMCP checked the algebraic grouping:

```text
(LAMBK-NUK)*K*(q+kb) - K*NUK*nuk + K*LAMBK*lambk
= K*(LAMBK*lambk - NUK*nuk) + (LAMBK-NUK)*K*(q+kb)
```

Status: `equivalent`; backend: `sympy`; reason: simplified lhs-rhs to zero.

### Claim Status

`proved_under_linearization_convention`. The result proves the local coefficient grouping. It does
not prove the full incentive-constraint economics unless the binding constraint, multiplier
normalization, and zero-steady-state CBL convention are also admitted.

## Proposition 2: C.76 Excess-Return Coefficients Follow From Eliminating Deposit-Stock Deviations

Start with the old-banker payoff before eliminating deposits:

```text
RK*K*rk + RK*K*x
+ RB*QB*B*rb + RB*QB*B*y
- R*D*rd
- R*dstock
- RCBL*Lq.
```

Use the balance-sheet deviation:

```text
dstock = K*x + QB*B*y - N*n - Lq.
```

Substitution gives:

```text
RK*K*rk + (RK-R)*K*x
+ RB*QB*B*rb + (RB-R)*QB*B*y
- R*D*rd
+ R*N*n
+ (R-RCBL)*Lq.
```

This is exactly the coefficient logic of YAML C.76: lagged asset positions receive excess-over-
deposit coefficients, lagged net worth enters with `R*N_Y*n(-1)`, and liquidity enters with
`(R-RCBL)/Y*cbl(-1)`.

### MathDevMCP Evidence

MathDevMCP checked:

```text
RK*K*rk + RK*K*x - R*D*rd - R*(K*x + QB*B*y - N*n - Lq)
  + RB*QB*B*rb + RB*QB*B*y - RCBL*Lq
= RK*K*rk + (RK-R)*K*x + RB*QB*B*rb + (RB-R)*QB*B*y
  - R*D*rd + R*N*n + (R-RCBL)*Lq
```

Status: `equivalent`; backend: `sympy`; reason: simplified lhs-rhs to zero.

### Claim Status

`proved_under_balance_sheet_substitution`. This hardens Trial-2 C.76 proof status for the
coefficient transformation. It still does not prove the entire old-banker law because timing,
growth normalization, and source-sign conventions remain explicit assumptions.

## Hypothesis-World Consequences

| World | Update |
| --- | --- |
| `BANK-C71-LINEARIZED-FOC` | strengthened; coefficient grouping is certified locally. |
| `BANK-C71-CBL-ZERO-STEADY-STATE` | still an assumption; needs source/steady-state witness before full chapter admission. |
| `BANK-C76-DEPOSIT-SUBSTITUTION` | strengthened; balance-sheet substitution identity is certified locally. |
| `BANK-C76-FULL-OLD-BANKER-LAW` | still blocked pending timing/growth/source assumptions. |
| `BANK-C77-AGGREGATE-ALIAS` | unaffected; remains separate branch. |

## Chapter Readiness Delta

Banking chapter readiness improves from:

```text
partial_chapter_package_stronger_but_not_final
```

to:

```text
partial_chapter_package_with_certified_C71_C76_local_algebra
```

The chapter remains blocked from `chapter_package_accepted` because C.75 final source status, C.77
runtime/source explanation, and full timing/growth assumptions are not closed.

