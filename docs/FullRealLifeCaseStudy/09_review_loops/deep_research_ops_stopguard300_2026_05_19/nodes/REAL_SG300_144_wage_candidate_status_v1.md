# REAL-SG300-144: Wage Phillips Candidate Status V1

Selected node: `CH-REAL-WAGE-RESET-FOC-DERIVATION-02`
Primary node: `REAL-SG300-CALVO-WAGE`
Operation type: `candidate_model_documentation_operation`
Target chapter: Real side and household bridge
Review target: `documented_candidate_model`

## Candidate Component

Candidate id: `DCM-REAL-C68-WAGE-PHILLIPS-TEMPLATE`

Scope:

- C.68 wage Phillips curve;
- YAML line 43;
- `kappa_w` parafunc;
- markup-gap bridge to `wh-w`.

## Candidate Conditions

| Condition | Status |
| --- | --- |
| equation inventory | C.68, YAML wage equation, `kappa_w` parafunc |
| assumptions | wage Calvo rigidity, indexation `i_w`, Kimball labor aggregator, `betabar*gamma` convention |
| no known internal contradiction | none at coefficient-ledger level |
| competing worlds | template-support world vs primitive-reset proof world |
| rejected worlds | wage template closes C.57 |
| `.mod` disposition | real-side/household bridge input only; no badge promotion |
| next tests | wage reset source proof, C.57 dependency review, branch residual badge |

## Status

`documented_candidate_model_pending_claude_review`.

This component is useful but cannot be promoted above local candidate status while the efficient-wage
normalization branch remains open.
