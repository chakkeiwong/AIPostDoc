# HH-DEEP-05 Packet: Household Budget Source Witness And No-Arbitrage Boundary

Date: 2026-05-19
Primary node: `HH-DEEP-01`
Child nodes: `CH-HH-BUDGET-FOC-01`, `CH-HH-PORTFOLIO-FOC-01`
Target chapter: Household block
Target class: `chapter_package`

## Operation Summary

This operation upgrades the household chapter from local Euler/portfolio equations toward a
primitive budget source packet. It does not complete the household derivation. It identifies the
source objects needed for the Lagrangian route and separates admitted asset-timing evidence from
still-blocked multiplier normalization.

## Source Witnesses

- Paper text source:
  `docs/AIpostdoc/run_records/phase10a_postdoc_round_03/qe_bgs_pdftotext.txt:2268-2325`.
- YAML household block:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:27-35`.
- Prior household local FOC packet:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/HH_DEEP_03_portfolio_budget_boundary_packet.md`.

## Primitive Objects Admitted

The source text states that households save in:

- one-period deposits with real return `R^d_t`;
- government bonds `B_{h,t}` with return `R^b_t`;
- capital assets `K_{h,t}` with return `R^k_t`;
- long-term bond/capital claims using end-of-period stock notation.

It also states that deposit returns include the wedge `v_{u,t}` and that government-bond and
capital-asset holdings carry quadratic portfolio adjustment costs above target levels.

This admits the following primitive-source objects for the chapter:

| Object | Status | Why |
| --- | --- | --- |
| end-of-period asset timing | `source_witness_admitted` | Text explicitly describes deposit, bond, and capital stocks as end-of-period objects. |
| real-return convention | `source_witness_admitted` | Text says the relevant asset returns are already real. |
| deposit wedge | `source_witness_admitted` | Text links `R^d_t` to a wedge over the risk-free real rate. |
| quadratic portfolio costs | `source_witness_admitted` | Text introduces common adjustment parameter over target bond/capital holdings. |
| full multiplier normalization | `blocked_pending_derivation` | The text source alone does not provide the exact linearized multiplier scaling used in YAML. |

## No-Arbitrage Boundary

The paper source gives no-arbitrage conditions for capital and bonds after the budget problem. YAML
lines 34-35 implement the local linearized portfolio conditions:

```text
pac*KH*kh = (RK/R)*(rk(+1)-rd)
pac*BH*bh = (RB/R)*(rb(+1)-rd)
```

The source witness supports treating C.55-C.56 as household portfolio FOC candidates, but it does
not by itself certify the exact steady-state scaling from nonlinear costs to `pac*KH` and `pac*BH`.

## Hypothesis-World Consequences

| World | Decision |
| --- | --- |
| `HH-BUDGET-SOURCE-EXISTS` | admitted. |
| `HH-ASSET-TIMING-END-OF-PERIOD` | admitted as source witness. |
| `HH-C55-C56-PORTFOLIO-COST-ORIGIN` | strengthened as primitive-source candidate. |
| `HH-C55-C56-FULL-SCALING-PROVED` | still blocked pending exact loglinear scaling proof. |
| `HH-FULL-MULTIPLIER-DERIVATION` | remains blocked. |

## Chapter Readiness Delta

Household readiness improves from:

```text
structured_household_frontier_with_SDF_to_banking_dependency_explicit
```

to:

```text
household_frontier_with_budget_source_and_asset_timing_admitted
```

This is thesis-useful because a reader can now see which primitive objects support the local
portfolio equations and which multiplier/scaling steps remain unproved.
