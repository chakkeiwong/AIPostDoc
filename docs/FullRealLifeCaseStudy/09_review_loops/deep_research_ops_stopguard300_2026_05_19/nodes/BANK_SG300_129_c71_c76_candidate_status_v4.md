# BANK-SG300-129: C.71/C.76 Candidate Status V4

Selected node: `CH-BANK-C71-REWRITE-PROOF-02`
Primary node: `BANK-SG300-C71-C76`
Operation type: `candidate_model_documentation_operation`
Target chapter: Banking mechanism
Review target: `documented_candidate_model`

## Research Question

Can the local C.71/C.76 banking package be committed as a documented candidate component without
claiming a final banking block?

## Candidate Component

Candidate id: `DCM-BANK-C71-C76-LOCAL-INCENTIVE-NETWORTH`

This is not a whole model. It is a branch-local banking component consisting of:

- C.71 local incentive-constraint coefficient grouping;
- C.76 local old-banker net-worth balance-sheet substitution;
- explicit CBL/liquidity scaling uncertainty;
- explicit dependence on unresolved C.75 and C.77 adjacent worlds.

## Commitment Conditions

| Candidate-model condition | Status |
| --- | --- |
| declared scope and equation inventory | C.71 and C.76 only |
| assumptions/timing/units/closures | stated locally, with timing/CBL global gates blocked |
| no known internal contradiction | no local algebra contradiction found after OP-126 |
| source/witness map | C.27-C.33, C.69-C.77, YAML lines 50-68 |
| competing worlds | local proposition world vs global-admission shortcut |
| rejected worlds | local-static-FOC-implies-full-banking world rejected |
| `.mod` disposition | badge prerequisite only; no promotion |
| next-test ladder | branch timing, CBL scale, C.75/C.77 adjacency, residual tests |
| falsification rule | any branch-specific timing or CBL-scale audit that breaks the coefficient map demotes this component |

## Status

`documented_candidate_model_pending_claude_review`.

This status is branch/component-local and does not imply corrected banking, implementation-ready
Dynare, or thesis-grade chapter acceptance.
