# REAL-SG300-139: Price Phillips Candidate Status V1

Selected node: `CH-REAL-PRICE-RESET-FOC-DERIVATION-02`
Primary node: `REAL-SG300-CALVO-PRICE`
Operation type: `candidate_model_documentation_operation`
Target chapter: Real side
Review target: `documented_candidate_model`

## Candidate Component

Candidate id: `DCM-REAL-C67-PRICE-PHILLIPS-TEMPLATE`

Scope:

- C.67 price Phillips curve;
- YAML line 41;
- `kappa` parafunc;
- local Calvo/Kimball template world.

## Candidate Conditions

| Condition | Status |
| --- | --- |
| equation inventory | C.67, YAML price equation, `kappa` parafunc |
| assumptions | Calvo price rigidity, indexation `i_p`, Kimball curvature, `betabar*gamma` convention |
| no known internal contradiction | none at template/coefficient-ledger level |
| competing worlds | standard-template support vs full primitive proof |
| rejected worlds | template match equals primitive proof |
| `.mod` disposition | real-side equation-shape input only; no badge promotion |
| next tests | reset-price objective witness, coefficient derivation, branch residual badge |

## Status

`documented_candidate_model_pending_claude_review`.

This candidate is narrower than a full real-side chapter and does not settle C.58, C.59, or wage
Phillips curve proof debt.
