# REAL-DEEP-18 Packet: Price Reset FOC Boundary

Date: 2026-05-19
Operation id: `OP-106`
Primary node: `REAL-DEEP-01`
Selected node: `CH-REAL-CALVO-PRICE-RESET-FOC-01`
Target chapter: Real side
Target class: `chapter_package`

## Operation Summary

This operation deepens the real-side Calvo branch after the coefficient algebra was proved in
`REAL_DEEP_08`. It inspects the nonlinear price-setting source and records exactly what is still
missing before the price Phillips curve can be called primitive-derived.

The result is a proof-boundary packet, not a full reset-price proof.

## Source Witnesses

- Paper price-setting problem C.12-C.13:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1852-1867`.
- Paper description of relative-price demand and Kimball aggregator:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1869-1875`.
- Paper aggregate price index C.14:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1877-1888`.
- YAML price Phillips equation and coefficient:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:40-41,184`.
- Prior coefficient proof:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/REAL_DEEP_08_calvo_price_coefficient_proof_packet.md`.

## Reset FOC Skeleton

The price-setting problem contains four required objects:

| Object | Source status | Chapter implication |
| --- | --- | --- |
| reset price `P*_t` | paper C.12-C.14 | reset-price FOC must be derived from objective and demand. |
| Calvo non-adjustment probability `zeta_p` | paper C.12 and YAML `zeta_p` | discounting weights must map to `betabar*gamma*zeta_p`. |
| price indexation `i_p` | paper source and YAML line 41 | lagged inflation term cannot be treated as cosmetic. |
| Kimball aggregator `G` | paper text and footnote | denominator in `kappa` needs curvature mapping, not just algebra. |

## MathDevMCP Residual-Form Attempt

I attempted a bounded residual-form check:

```text
(1 + bg*ip)*P - bg*Plead - ip*Plag - k*m = 0
```

under the equation-form assumption:

```text
P = (bg*Plead + ip*Plag + k*m)/(1 + bg*ip).
```

MathDevMCP/SymPy returned `unverified`: the backend did not apply the equation assumption as a
rewrite. This is diagnostic, not a mathematical disproof. It creates the same proof-tool need seen
in household scaling work: equation assumptions must be usable as explicit rewrite rules.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| price reset source problem exists | `admitted` |
| price coefficient algebra under BGS mapping | `proved_algebraically` |
| price Phillips residual form checked by direct rewrite | `blocked_by_equation_assumption_rewrite_gap` |
| nonlinear reset-price FOC fully derived | `blocked` |
| coefficient proof implies primitive proof | `rejected` |

## Child Work

The next price-Calvo child must derive:

```text
1. the reset-price FOC from C.12-C.13;
2. the aggregate index law from C.14;
3. the indexation terms from non-adjusting firms;
4. the Kimball denominator in YAML `kappa`;
5. all nonzero denominator restrictions.
```

## Chapter Readiness Delta

Real-side readiness improves from:

```text
price_calvo_coefficient_proved_primitive_debt_open
```

to:

```text
price_calvo_reset_source_and_rewrite_boundary_materialized
```

The chapter can now explain why the coefficient is algebraically supported while the primitive
reset-price derivation remains a named, testable child node.
