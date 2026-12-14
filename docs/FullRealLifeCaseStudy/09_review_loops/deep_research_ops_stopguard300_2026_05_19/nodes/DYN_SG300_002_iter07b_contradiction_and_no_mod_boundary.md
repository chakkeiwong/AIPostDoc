# DYN-SG300-002: Iter07-b Contradiction Audit And No-Mod Boundary

Date: 2026-05-19
Operation id: `OP-002`
Selected node: `CH-DYN-STEADY-VECTOR-CANDIDATE-02`
Primary node: `DYN-SG300-ITER07B`
Target chapter: Dynare diagnostic portfolio
Review target: `documented_candidate_model`

## Research Question

Does documenting `bgs-branch-iter07-b` as a candidate model introduce a known internal contradiction,
or can the contradictions be converted into claim limits and child tests?

## Contradiction Audit

| Audit object | Finding | Candidate-model implication |
| --- | --- | --- |
| equation/variable count | branch report records 75/75 | coherent diagnostic inventory |
| timing | timing inspection reports no errors but heuristic limitations | acceptable for diagnostic documentation, not implementation readiness |
| residual smoke | zero-placeholder residual smoke passes except unsupported equations | not a steady-state proof |
| source calibration | Stopguard150 trace slices show branch/source value mismatches | source-calibrated world not admitted |
| OBC/QE | `x_bar`, `phi_qeb`, `phi_qek`, and regime metadata absent | OBC runtime/nonzero feedback worlds rejected for this branch |
| data/likelihood | solved-state order and production observation matrix absent | likelihood readiness rejected |
| hidden closure | real-side/labor boundary drivers are explicit in the `.mod` comments and equations | no hidden closure if documented as diagnostic only |

## No-Mod Boundary

The existing diagnostic `.mod` file is real and useful. The no-mod boundary applies to any *new*
source-calibrated or OBC/QE `.mod` candidate: a new file would be misleading until source-calibrated
steady values, OBC objects, policy-world labels, and data/state-order badges are explicit.

## Disposition

No unresolved internal contradiction blocks `documented_candidate_model` status for the narrow
diagnostic source/YAML-parity world. The same evidence blocks promotion to implementation-ready
`.mod`.

## Claim Delta

Contradictions are converted into branch-local forbidden claims and child tests rather than terminal
blockers.
