# Documented Candidate Model: DCM-REAL-C58-LINEAR-INVESTMENT-Q-EULER

Date: 2026-05-19
Operation id: `OP-018`
Source node: `CH-REAL-INVESTMENT-FOC-LADDER-COMPLETION-02`
Target chapter: Real side
Review target: `documented_candidate_model`
Status: `documented_candidate_model_pending_claude_review`

## Scope

This candidate documents the linear C.58 investment-q Euler branch under the BGS/YAML coefficient
mapping. It is a local real-side candidate, not a full investment adjustment-cost derivation.

## Equation Inventory

Core YAML equation:

```text
i = (1/(1+betabar*gamma)) *
    (i(-1) + betabar*gamma*i(+1) + (1/(gamma^2*phiss))*q) + eps_i
```

Witness path:
`docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:22-23`.

Rendered source:
`/tmp/dynaremcp_qe_bgs_layout.txt:2260-2267`.

## Assumptions, Timing, Units, Normalizations, Conventions, Closures

- `betabar*gamma` corresponds to the rendered effective discount object in C.58.
- `phiss` maps to steady adjustment-cost curvature `S''`.
- Timing uses lagged investment, expected future investment, and current Tobin's q.
- The branch is linear and local; it does not derive the nonlinear adjustment-cost FOC.

## Contradiction Audit

No internal contradiction is known for the local linear equation. The gap is missing primitive
derivation, not a detected algebraic inconsistency.

## Source/Witness Map

| Component | Witness |
| --- | --- |
| rendered C.58 | `/tmp/dynaremcp_qe_bgs_layout.txt:2260-2267` |
| YAML C.58 counterpart | `00_sources/projectlib_yamls/bgs_rnk_exo.yaml:22-23` |
| q-loading proof | `deep_research_ops_stopguard150_2026_05_19/nodes/REAL_DEEP_10_investment_q_coefficient_proof_packet.md` |
| investment ladder | `deep_research_ops_stopguard150_2026_05_19/nodes/REAL_DEEP_21_investment_adjustment_ladder.md` |

## Competing And Rejected Worlds

| World | Disposition |
| --- | --- |
| local linear C.58 q-Euler world | documented candidate model |
| q-loading mismatch world | rejected under current mapping |
| full primitive FOC world | blocked pending derivation |
| q-loading proof implies full FOC | rejected |

## `.mod` Disposition

This local equation appears in diagnostic `.mod` branches, but it does not promote any `.mod` file.
Promotion still depends on steady-state, determinacy, OBC/data, and full-branch gates.

## Next-Test Ladder

1. Materialize the nonlinear adjustment-cost objective.
2. Derive the investment FOC with lagged and forward investment ratios.
3. Derive the investment-shock coefficient in C.59 from the same primitive.
4. Connect the result to capital accumulation and utilization equations.

## Falsification Or Pruning Rule

Demote this candidate if a primitive derivation shows a different coefficient or timing convention
for the linearized investment Euler under the declared BGS normalization.

## Forbidden Claims

No full investment FOC derivation, full real-side derivation, corrected model, implementation-ready
`.mod`, likelihood readiness, or TFP readiness.
