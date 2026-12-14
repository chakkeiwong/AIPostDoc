# Claim Registry Delta

Snapshot: `thesis_snapshot_01`
Date: 2026-05-20

## New Or Promoted Reader-Facing Claims

| Claim id | Claim | Status in Snapshot 01 | Evidence location | Limits |
| --- | --- | --- | --- | --- |
| `CLAIM-S01-THESIS-01` | The right object after failed DSGE closure is a portfolio of documented candidate worlds, not a premature single corrected model. | `manuscript_thesis` | `thesis_snapshot_01.tex`, Chapter 1.2 | Does not imply any candidate is true or implementation-ready. |
| `CLAIM-S01-DCM-01` | A documented candidate model has declared scope, equation inventory, assumptions, witnesses, competing/rejected worlds, blockers, diagnostic disposition, next tests, and pruning rules. | `definition` | Chapter 2.3 | Branch-local only. |
| `CLAIM-S01-DYN-01` | `bgs-branch-iter07-b` can be used as a diagnostic carrier but not as an implementation-ready `.mod`. | `diagnostic_proposition` | Chapter 3 | No steady-state, determinacy, OBC runtime, data contract, or likelihood claim. |
| `CLAIM-S01-BANK-01` | The banking evidence supports a local mechanism portfolio, not a final banking block. | `local_proposition` | Chapter 4 | C.75/C.77/source/runtime gates remain open. |
| `CLAIM-S01-HH-01` | The household evidence supports local component candidates for C.52, C.57, and C.55/C.56, not a full household proof. | `local_proposition` | Chapter 5 | Labor-scale, multiplier, aggregation, and C.57 source-generation gates remain open. |
| `CLAIM-S01-REAL-01` | The real-side evidence supports local coefficient-shape candidates, not primitive real-side proofs. | `local_proposition` | Chapter 6 | Primitive investment, price reset, and wage reset derivations remain blocked. |
| `CLAIM-S01-DATA-01` | Data/OBC evidence supports a diagnostic contract, not likelihood or runtime readiness. | `diagnostic_proposition` | Chapter 7 | No production observation matrix, filter target, covariance policy, or OBC runtime validation. |
| `CLAIM-S01-TOOLS-01` | The run's blockers imply specific tool families and acceptance-test shapes for an AI PostDoc workflow. | `tool_design_claim` | Chapter 9 | Design implications only; no tool implementation claim. |

## Claims Explicitly Not Promoted

| Forbidden claim | Snapshot 01 treatment |
| --- | --- |
| Corrected BGS model found | Explicitly rejected. |
| Implementation-ready Dynare `.mod` exists | Explicitly rejected. |
| Final C.57/C.75/C.77 paper-error claim | Explicitly rejected. |
| Production likelihood readiness | Explicitly rejected. |
| TFP/posterior/HMC readiness | Explicitly rejected. |
| OBC runtime validity | Explicitly rejected. |
| Thesis-grade status | Explicitly rejected. |

## Delta Assessment

Snapshot 01 changes the claim registry mainly by promoting implicit governance lessons into explicit
reader-facing thesis claims, definitions, propositions, and forbidden-claim boundaries. It does not
promote any economic block to final correctness.
