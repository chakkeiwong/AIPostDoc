# BANK-DEEP-03 Packet: C.75 SDF Sign And Paper-Sign Branch Boundary

Date: 2026-05-19
Primary node: `BANK-DEEP-01`
Child node: `CH-BANK-C75-SDF-SIGN-01`
Target chapter: Banking mechanism
Target class: `chapter_package`

## Operation Summary

This operation deepens the C.75 banking branch. It records the algebra behind the negative
deposit-return contribution implied by the primitive SDF identity and separates it from the final
paper-typo claim, which remains blocked.

The operation does not settle authorial intent or paper correctness. It narrows the live worlds:
the YAML-minus sign is primitive-dominant under the local SDF convention; the rendered paper-plus
world survives only as sign-convention/source-review debt.

## Source Witnesses

- YAML C.75 line:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:64`.
- Trial-2 banking hypothesis tree:
  `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_banking_c71_c76/hypothesis_world_tree.md`.
- Trial-2 banking proof ledger:
  `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_banking_c71_c76/proof_obligation_ledger.md`.
- Prior proposition packet:
  `docs/FullRealLifeCaseStudy/04_proposition_packets/banking_c71_c75_c76_c77_proposition_packet.md`.

## Local SDF Identity

The primitive identity used in the banking packet is:

```text
(Lambda_t/Lambda_{t-1}) R^d_t = 1.
```

Let `xhat_t` be the log deviation of `Lambda_t/Lambda_{t-1}` and `rd_t` be the log deviation of
the gross deposit return. First-order log-linearization gives:

```text
xhat_t + rd_t = 0,
xhat_t = -rd_t.
```

Multiplying by the banker SDF scale `OM` gives:

```text
OM*xhat_t = -OM*rd_t.
```

YAML C.75 contains this negative deposit-return contribution:

```text
omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu).
```

## MathDevMCP Evidence

MathDevMCP certified the direct substitution:

```text
OM*(-rd) = -OM*rd.
```

It also certified the difference between plus and minus sign worlds:

```text
OM*rd - (-OM*rd) = 2*OM*rd.
```

and:

```text
(-OM*rd) - (OM*rd) = -2*OM*rd.
```

Thus the two sign worlds are not equivalent except under special restrictions such as `OM=0` or
`rd=0`.

## Proposition: YAML-Minus C.75 Is Primitive-Dominant Under The Local Convention

### Statement

Under the SDF identity and log-deviation convention above, the deposit-return contribution to C.75
has a negative sign.

### Status

`proved_under_local_sdf_identity_and_log_deviation_convention`.

## Surviving And Rejected Worlds

| World | Decision |
| --- | --- |
| `BANK-C75-YAML-MINUS-PRIMITIVE` | strengthened as dominant local branch. |
| `BANK-C75-PAPER-PLUS-LITERAL` | survives as source/sign-convention review debt. |
| `BANK-C75-PLUS-EQUALS-MINUS` | rejected generically; difference is `2*OM*rd`. |
| `BANK-C75-FINAL-PAPER-TYPO` | not admitted; requires source TeX, page witness exclusion, or stronger author/source evidence. |

## Chapter Readiness Delta

Banking readiness improves from:

```text
partial_chapter_package_with_certified_C71_C76_local_algebra_and_C77_generic_non_equivalence
```

to:

```text
partial_chapter_package_with_C71_C76_C77_proofs_and_C75_sdf_minus_branch_strengthened
```

The banking chapter remains blocked from final acceptance because C.75 paper-sign adjudication,
CBL scale, full global timing, and implementation gates remain open. However, the branch portfolio
is sharper: plus and minus signs can no longer be treated as harmless notation variants under the
local SDF convention.
