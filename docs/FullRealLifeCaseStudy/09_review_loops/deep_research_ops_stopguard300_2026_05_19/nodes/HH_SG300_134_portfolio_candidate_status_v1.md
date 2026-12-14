# HH-SG300-134: Household Portfolio Candidate Status V1

Selected node: `CH-HH-PORTFOLIO-FOC-TIMING-02`
Primary node: `HH-SG300-PORTFOLIO`
Operation type: `candidate_model_documentation_operation`
Target chapter: Household block
Review target: `documented_candidate_model`

## Research Question

Can the C.55/C.56 household portfolio FOC pair be committed as a documented candidate component?

## Candidate Component

Candidate id: `DCM-HH-PORTFOLIO-C55-C56-NO-ARBITRAGE`

Scope:

- household capital-asset no-arbitrage condition C.55;
- household government-bond no-arbitrage condition C.56;
- YAML lines 33-35;
- local RANK portfolio world only.

## Candidate Conditions

| Condition | Status |
| --- | --- |
| declared equation inventory | C.55/C.56 and YAML lines 33-35 |
| assumptions/timing | current stock choice, future risky return, current deposit return; timing still review debt |
| no internal contradiction | none found at local skeleton level |
| source/witness map | OP-131 source map |
| competing worlds | current-deposit timing vs alternate deposit timing; shared `pac` vs asset-specific curvature |
| rejected worlds | portfolio FOCs solved by C.52 alone |
| `.mod` disposition | diagnostic branch timing input only; no badge promotion |
| next tests | branch lead/lag census, exact adjustment-cost differentiation, asset-specific curvature audit |

## Status

`documented_candidate_model_pending_claude_review`.

The candidate is useful for documentation, but it is not a full household derivation and does not
settle C.57, C.52 labor normalization, or RANK/H2M aggregation.
