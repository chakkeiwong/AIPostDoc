# SYNTH-SG300-255: Candidate-Model Ranking

Date: 2026-05-20
Operation id: `OP-255`
Selected node: `SYNTHESIS-CHAPTER-PACKAGE-INTEGRATION-01`
Primary node: `SYNTH-SG300-CANDIDATE-PORTFOLIO`
Operation type: `hypothesis_world_pruning_operation`
Review target: `documented_candidate_model`

## Ranking Rule

Rank by reader usefulness for a partial thesis artifact:

1. scope clarity;
2. source/proof support;
3. contradiction risk;
4. blocked-claim clarity;
5. ability to guide a next diagnostic `.mod` or tool test.

## Ranked Portfolio

| Rank | Candidate | Reason |
| ---: | --- | --- |
| 1 | `DCM-DYN-ITER07B-DIAGNOSTIC-SOURCE-PARITY` | It is the concrete carrier for diagnostic `.mod` badge discussion and ties many chapter components together. |
| 2 | `DCM-DATA-ELEVEN-OBS-DIAGNOSTIC-CONTRACT-V5` | It prevents likelihood overclaim and gives the most precise data/state-space next-test ladder. |
| 3 | `DCM-BANK-C77-BANK-HELD-NEW-BANKER-ENTRY-V4` | C.77 is central to the banking mechanism and now has a clear bank-held/aggregate residual split. |
| 4 | `DCM-HH-C52-SAVER-EULER-HABIT-RATE-V2` | C.52 bridges household and banking rates while preserving labor-scale proof debt. |
| 5 | `DCM-REAL-SIDE-LOCAL-COEFFICIENT-PORTFOLIO-V2` | It turns real-side fragments into a chapter-usable coefficient portfolio. |
| 6 | `DCM-BANK-C75-YAML-MINUS-SDF-RATIO` | High-value sign world, but final source convention remains blocked. |
| 7 | `DCM-HH-C57-YAML-H-OVER-GAMMA` | High-value normalization world, but final source-generation decision remains blocked. |
| 8 | `DCM-BANK-C71-C76-LOCAL-INCENTIVE-NETWORTH` | Useful local algebra component but dependent on wider banking closure. |
| 9 | `DCM-HH-PORTFOLIO-C55-C56-NO-ARBITRAGE` | Useful household portfolio component with exact differentiation still open. |
| 10 | `DCM-DATA-OBC-HELPER-CONTRACT-V2` | Useful tool-facing contract; less central to reader-facing model exposition. |
| 11 | `DCM-OBC-C80-SEMANTICS-PORTFOLIO` | Necessary OBC semantics boundary; runtime evidence remains absent. |
| 12 | `DCM-REAL-C58-LINEAR-INVESTMENT-Q-EULER` | Superseded for synthesis by the real-side wrapper candidate, but preserved as component evidence. |

## Pruning Delta

The ranking prunes the false choice between "one final corrected model" and "no useful model." The
appropriate artifact is a ranked portfolio of reasonable branch-local models with explicit
promotion barriers.
