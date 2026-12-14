# REAL-SG300-016: Investment C.58 Source And Coefficient Packet

Date: 2026-05-19
Operation id: `OP-016`
Selected node: `CH-REAL-INVESTMENT-FOC-LADDER-COMPLETION-02`
Primary node: `REAL-SG300-C58`
Target chapter: Real side
Review target: `chapter_package`

## Research Question

What part of the C.58 investment equation is already documentable after Stopguard150?

## Evidence

- Rendered C.58 source:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2260-2267`.
- YAML investment Euler:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:22-23`.
- Stopguard150 q-loading proof:
  `nodes/REAL_DEEP_10_investment_q_coefficient_proof_packet.md`.
- Stopguard150 investment ladder:
  `nodes/REAL_DEEP_21_investment_adjustment_ladder.md`.

## Documentable Subclaim

The rendered C.58 and YAML branch share the same linear investment Euler shape under the
`betabar*gamma` and `phiss = S''` mapping:

```text
i_t = a*i_{t-1} + b*E_t i_{t+1} + c*q_t + eps_i
```

with the q-loading already certified in prior packets.

## Claim Delta

The source/coefficient part of C.58 can enter a documented real-side candidate model. The full
nonlinear investment adjustment-cost FOC remains blocked.
