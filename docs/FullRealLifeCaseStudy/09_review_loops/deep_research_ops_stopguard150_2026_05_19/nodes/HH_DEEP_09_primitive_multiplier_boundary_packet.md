# HH-DEEP-09 Packet: Household Primitive Multiplier Boundary

Date: 2026-05-19
Operation id: `OP-046`
Primary node: `HH-DEEP-01`
Selected node: `CH-HH-SDF-MULTIPLIER-01`
Target chapter: Household block
Target class: `chapter_package`

## Operation Summary

This operation deepens the household chapter by tying the local C.52/C.57/SDF packets back to the
paper's nonlinear household primitives. It does not complete the full nonlinear-to-linear
derivation. It identifies the exact primitive multiplier boundary that still blocks a thesis-grade
household package.

## Source Witnesses

- Household utility and budget primitives:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1673-1728`.
- Prior C.52 Euler packet:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/HH_DEEP_02_euler_recursion_packet.md`.
- Prior budget source packet:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/HH_DEEP_05_budget_source_witness_packet.md`.
- C.57 rendered witness:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/HH_DEEP_08_c57_rendered_witness_packet.md`.

## Admitted Primitive Route

The paper gives:

- utility with external habit `C_i,t - h C_{t-1}`;
- a real household budget constraint with deposits, bonds, capital assets, taxes, wages, and profits;
- Euler condition C.3;
- marginal-rate-of-substitution wage condition C.4;
- no-arbitrage conditions C.5-C.6.

This admits the primitive route:

```text
utility + budget constraint
-> Lagrangian multiplier Lambda_t
-> Euler/SDF condition
-> wage MRS condition
-> portfolio no-arbitrage conditions
```

## Remaining Multiplier Boundary

The full chapter remains blocked because the current artifact set does not yet provide a complete
mapping from the nonlinear multiplier:

```text
Lambda_t = marginal utility of consumption under external habit and labor disutility
```

to every linearized object used in YAML:

```text
c_r, c_h2m, l_r, l_h2m, wh, r, Pi(+1), u, rd, and the h/gamma normalization.
```

The current packets prove local steps under explicit proxies, but they do not yet prove the full
budget-multiplier scaling and RANK/H2M aggregation.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| nonlinear household primitives exist in paper source | `admitted` |
| route from primitives to C.52/C.57/C.55/C.56 is identified | `admitted_route` |
| local C.52 recursion under marginal-utility proxy | `inherited_proved` |
| full multiplier normalization | `blocked_pending_complete_derivation` |
| full household chapter package | `blocked` |

## Chapter Readiness Delta

Household readiness improves from:

```text
C57_rendered_hgamma_vs_yaml_h_over_gamma_split_isolated
```

to:

```text
household_primitive_route_admitted_multiplier_boundary_explicit
```

This is useful because the blocker is no longer "derive household FOCs" in the abstract. It is the
specific missing multiplier-normalization and aggregation bridge.

