# REAL-DEEP-20 Packet: Wage Reset FOC Boundary

Date: 2026-05-19
Operation id: `OP-108`
Primary node: `REAL-DEEP-01`
Selected node: `CH-REAL-CALVO-WAGE-RESET-FOC-01`
Target chapter: Real side
Target class: `chapter_package`

## Operation Summary

This operation deepens the wage-Calvo branch by separating the labor-packer demand system from the
union reset-wage problem. It records the exact source objects that must be linked before the YAML
wage Phillips curve can be called primitive-derived.

## Source Witnesses

- Labor packer problem C.17-C.18:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1916-1929`.
- Wage markup and wage aggregator description:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1931-1934`.
- Union reset-wage problem C.19-C.20:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1935-1953`.
- Definition of household marginal rate of substitution wage `W^h_t`:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1955-1958`.
- Aggregate wage index C.21:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1961-1974`.
- YAML wage equation and coefficient:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:42-43,185`.
- Prior coefficient proof:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/REAL_DEEP_09_calvo_wage_coefficient_proof_packet.md`.

## Wage Primitive Boundary

The wage equation has at least five distinct source objects:

| Object | Required role |
| --- | --- |
| labor-packer aggregator `G_w` | maps relative union labor into labor demand. |
| union reset wage `W*_t` | source of forward-looking wage FOC. |
| marginal-rate-of-substitution wage `W^h_t` | source of the YAML driver `(wh-w)`. |
| wage indexation `i_w` | source of lagged wage and inflation-indexation terms. |
| wage markup shock / `lambda_w` | source of the YAML `kappa_w` denominator. |

## MathDevMCP Residual-Form Attempt

I attempted a residual-form check of the rearranged YAML wage equation. MathDevMCP/SymPy returned
`unverified` because the equation assumption was not applied as a rewrite. This is the same proof
tool limitation as OP-106 and does not refute the algebraic coefficient proof already recorded in
`REAL_DEEP_09`.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| wage coefficient algebra under BGS mapping | `proved_algebraically` |
| labor-packer source problem exists | `admitted` |
| union reset-wage source problem exists | `admitted` |
| `(wh-w)` is the correct local wage-markup driver | `source_mapped` |
| residual-form proof via equation assumption rewrite | `blocked_by_equation_assumption_rewrite_gap` |
| full wage-Calvo primitive derivation | `blocked` |

## Rejected Shortcut

The following shortcut is rejected:

```text
wage coefficient proof + source existence -> full wage Calvo derivation
```

The primitive proof still needs a reset-wage FOC, labor demand elasticity mapping, wage index law,
and denominator restrictions.

## Chapter Readiness Delta

Real-side readiness improves to:

```text
wage_calvo_reset_source_and_labor_packer_boundary_materialized
```

This supports a thesis-useful wage-Calvo subsection without upgrading the real-side chapter to
accepted primitive status.
