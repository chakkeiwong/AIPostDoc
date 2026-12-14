# BANK-DEEP-02 Packet: C.77 Aggregate-Versus-Bank-Held Branch Pruning

Date: 2026-05-19
Primary node: `BANK-DEEP-01`
Child node: `CH-BANK-C77-BRANCH-PRUNE-01`
Target chapter: Banking mechanism
Target class: `chapter_package`

## Operation Summary

This operation deepens the banking chapter by certifying the residual between two C.77 worlds:

1. the paper-style bank-held asset entry law;
2. the YAML line-68 aggregate-asset entry law.

The result is not a final paper-error claim. It is a hypothesis-pruning result: the two worlds are
not generically equivalent once market clearing decomposes aggregate assets into household, bank,
and QE components.

## Source Witnesses

- YAML C.77 line:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:68`.
- YAML capital and bond market clearing:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:76-77`.
- Trial-2 banking chapter package:
  `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_banking_c71_c76/chapter_package_candidate.md`.
- Prior banking proposition packet:
  `docs/FullRealLifeCaseStudy/04_proposition_packets/banking_c71_c75_c76_c77_proposition_packet.md`.
- MathDevMCP equality check in this run.

## Competing Worlds

Paper-style bank-held world:

```text
N_N*nn = omega/gamma[
  KB_Y(q + kb)
  + QB*BB_Y(qb + bb)
].
```

YAML aggregate world:

```text
N_N*nn = omega/gamma[
  KB_Y(q + k)
  + QB*BB_Y(qb + b)
].
```

Market clearing gives:

```text
k = KH/K*kh + KB/K*kb + eps_qe_k,
b = BH/B*bh + BB/B*bb + eps_qe_b.
```

## Proposition: The Aggregate World Has A Nonzero Generic Residual

### Statement

After substituting market clearing into the YAML aggregate C.77 world and subtracting the bank-held
world, the residual is:

```text
omega/gamma * [
  KB_Y*(KH/K*kh + (KB/K - 1)*kb + eps_qe_k)
  + QB*BB_Y*(BH/B*bh + (BB/B - 1)*bb + eps_qe_b)
].
```

This residual is not generically zero. Equivalence requires additional restrictions.

### MathDevMCP Evidence

MathDevMCP certified the symbolic residual identity:

```text
omega/gamma*(KB_Y*(q+((KH/K)*kh+(KB/K)*kb+eps_qe_k))
  + QB*BB_Y*(qb+((BH/B)*bh+(BB/B)*bb+eps_qe_b)))
- omega/gamma*(KB_Y*(q+kb) + QB*BB_Y*(qb+bb))

=

omega/gamma*(KB_Y*((KH/K)*kh+(KB/K-1)*kb+eps_qe_k)
  + QB*BB_Y*((BH/B)*bh+(BB/B-1)*bb+eps_qe_b)).
```

Backend: `sympy`.
Status: `equivalent`.
Reason: simplified lhs-rhs to zero.

### Interpretation

The residual vanishes only under extra restrictions such as:

```text
KH/K*kh + (KB/K - 1)*kb + eps_qe_k = 0,
BH/B*bh + (BB/B - 1)*bb + eps_qe_b = 0.
```

Those restrictions are not generic market-clearing implications. Active QE terms make the gap
especially visible.

### Status

`proved_non_equivalence_under_generic_market_clearing`.

## Hypothesis-World Consequences

| World | Decision |
| --- | --- |
| `BANK-C77-PAPER-BANK-HELD` | strengthened as distinct primitive candidate. |
| `BANK-C77-YAML-AGGREGATE` | survives as implementation/source world, but not as generic alias. |
| `BANK-C77-ALIAS-SPECIAL-CASE` | expanded as child requiring explicit restrictions on household/bank/QE components. |
| `BANK-C77-PAPER-ERROR` | not admitted; evidence is branch non-equivalence, not authorial certainty. |
| `BANK-C77-CODE-BUG` | not admitted; source/runtime explanation remains open. |

## Chapter Readiness Delta

Banking readiness improves from:

```text
partial_chapter_package_with_certified_C71_C76_local_algebra
```

to:

```text
partial_chapter_package_with_certified_C71_C76_local_algebra_and_C77_generic_non_equivalence
```

The banking chapter remains blocked from acceptance because C.75 source/sign conventions, C.77
source/runtime explanation, and full timing/growth assumptions remain unresolved. But the C.77
branch is now sharper: it is no longer merely "different-looking"; it has a certified market-
clearing residual.
