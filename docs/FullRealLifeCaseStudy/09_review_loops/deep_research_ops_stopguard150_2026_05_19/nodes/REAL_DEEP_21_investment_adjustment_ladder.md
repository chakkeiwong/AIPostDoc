# REAL-DEEP-21 Packet: Investment Adjustment-Cost Ladder

Date: 2026-05-19
Operation id: `OP-109`
Primary node: `REAL-DEEP-01`
Selected node: `CH-REAL-INVESTMENT-FOC-PRIMITIVE-01`
Target chapter: Real side
Target class: `chapter_package`

## Operation Summary

This operation turns the investment FOC blocker into an explicit derivation ladder from the nonlinear
capital-producer problem to C.58 and C.59. It uses paper/YAML witnesses and the prior algebraic
coefficient packets, but does not claim the nonlinear primitive proof is complete.

## Source Witnesses

- Capital law C.11 and adjustment-cost assumptions:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1798-1807`.
- Capital-producer objective and FOC lead-in:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1813-1825`.
- Paper C.58-C.59:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2260-2270`.
- YAML investment Euler, capital accumulation, and `k_1`:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:22-23,44-45,174`.
- Prior q-loading and shock-coefficient packets:
  `REAL_DEEP_10_investment_q_coefficient_proof_packet.md`;
  `REAL_DEEP_16_investment_shock_coefficient_boundary.md`.

## Derivation Ladder

| Step | Status | Evidence |
| --- | --- | --- |
| nonlinear capital law with `S(I_t/I_{t-1})` | `admitted_source` | paper C.11. |
| steady-state assumptions `S=0`, `S'=0`, `S''>0` | `admitted_source` | paper text after C.11. |
| capital-producer objective with Tobin q | `admitted_source` | paper objective after C.11. |
| linear C.58 lag/lead/q structure | `source_mapped` | paper C.58 and YAML line 23. |
| q-loading coefficient | `proved_algebraically` | prior REAL-DEEP-10. |
| capital law replacement-share coefficient `k_1` | `proved_algebraically` | prior REAL-DEEP-12. |
| shock coefficient target after `k_1` substitution | `proved_algebraically` | prior REAL-DEEP-16. |
| full nonlinear FOC from objective to C.58 | `blocked` | requires differentiating the adjustment-cost term with lagged and led investment ratios. |

## MathDevMCP Residual-Form Attempt

I attempted a residual check of the rearranged YAML investment Euler:

```text
(1+bg)*I - Ilag - bg*Ilead - q/(g^2*S) - (1+bg)*ei = 0
```

under the corresponding solved-form equation assumption. MathDevMCP returned `inconclusive` due to
an encoding issue with the assumption expression. This is not a disproof; it is a proof-tool
boundary and reinforces the need for equation-assumption rewrite support.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| investment FOC has no primitive source | `rejected` |
| C.58 lag/lead/q source structure | `admitted` |
| q-loading and shock coefficient targets | `proved_algebraically` |
| full investment adjustment-cost primitive derivation | `blocked_pending_FOC_ladder_completion` |
| q-loading proof proves full FOC | `rejected` |

## Chapter Readiness Delta

Real-side readiness improves to:

```text
investment_adjustment_ladder_materialized_with_coefficient_targets_and_FOC_debt
```

Phase 10 can now present an honest investment subsection: the source problem and coefficient targets
are known, while the nonlinear derivative path remains open.
