# REAL-DEEP-11 Packet: Calvo Primitive Boundary After Coefficient Proofs

Date: 2026-05-19
Operation id: `OP-048`
Primary node: `REAL-DEEP-01`
Selected node: `CH-REAL-CALVO-PRIMITIVE-BOUNDARY-01`
Target chapter: Real side
Target class: `chapter_package`

## Operation Summary

This operation integrates the newly certified price and wage coefficient algebra with the paper's
nonlinear Calvo/Kimball source text. It does not count the prior coefficient proofs again. It
records the primitive derivation boundary that remains after the coefficient-form mismatch has been
removed.

## Source Witnesses

- Price-setting primitive problem:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1838-1902`.
- Wage-setting primitive problem:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1916-1940`.
- Price coefficient proof:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/REAL_DEEP_08_calvo_price_coefficient_proof_packet.md`.
- Wage coefficient proof:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/REAL_DEEP_09_calvo_wage_coefficient_proof_packet.md`.

## What Is Now Admitted

| Object | Status |
| --- | --- |
| BGS price-setting primitive source exists | `admitted` |
| BGS wage-setting primitive source exists | `admitted` |
| YAML price coefficient algebra matches C.67 under mapping | `proved_algebraically` |
| YAML wage coefficient algebra matches C.68 under mapping | `proved_algebraically` |
| `mc` and `(wh-w)` are the correct local drivers | `source_mapped` |

## What Remains Blocked

The full primitive derivation still requires:

```text
1. derive the price reset FOC from C.12-C.14;
2. loglinearize the indexed price problem under Kimball curvature;
3. derive the wage reset FOC from C.19-C.21;
4. loglinearize wage indexation and labor packer demand;
5. map every indexation and discounting convention into the BGS `betabar*gamma` notation;
6. record all nonzero denominators and parameter-domain assumptions.
```

## Rejected Shortcut

The following shortcut is rejected:

```text
coefficient algebra proved -> full Calvo primitive derivation proved
```

The coefficient proofs remove one blocker but do not replace the nonlinear FOC derivation.

## Chapter Readiness Delta

Real-side readiness improves from:

```text
price_wage_calvo_coefficient_algebra_proved_primitive_derivations_blocked
```

to:

```text
calvo_coefficient_mismatch_pruned_primitive_derivation_boundary_explicit
```

This is thesis-useful because the chapter can now present the certified coefficient map while
assigning the remaining work to exact primitive child nodes.

