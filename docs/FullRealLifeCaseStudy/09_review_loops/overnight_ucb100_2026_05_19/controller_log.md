# Controller Log: Overnight UCB100

Date: 2026-05-19
Run label: `overnight_ucb100_2026_05_19`
Declared budget: `controller_ticks: 100`
Execution accounting: `20 selected nodes * local_round_budget 5 = 100 ticks`

## Canonical Score Fields

Each score is ordinal. `raw_value = thesis_value + chapter_completion_impact +
dependency_unlock + mod_candidate_unlock + uncertainty_reduction + exploration_bonus_capped +
evidence_availability - expected_cost - overclaim_risk - local_completion_risk`.

`selection_score = raw_value + ucb_bonus`. `ucb_bonus` is recorded as the ordinal UCB-style bonus
used for this documentation run; it rewards low `node_visits` relative to chapter-family
`parent_visits`.

## Selected Nodes And Scores

| Tick block | Node | Family | tv | ch | dep | mod | unc | exp | evid | cost | over | local | raw | ucb | score | Disposition |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1-5 | `CH-DYN-SS-01` | Dynare | 3 | 3 | 3 | 3 | 2 | 2 | 3 | 2 | 2 | 1 | 14 | 1.5 | 15.5 | expanded: steady-state badge remains blocked, assumptions packet created |
| 6-10 | `CH-HH-01a` | Household | 3 | 3 | 3 | 1 | 3 | 3 | 3 | 3 | 2 | 1 | 13 | 1.7 | 14.7 | admitted local derivation family, full chapter still partial |
| 11-15 | `CH-BANK-01a` | Banking | 3 | 2 | 3 | 2 | 3 | 2 | 3 | 3 | 2 | 1 | 12 | 1.6 | 13.6 | admitted local settlement worlds, expanded C.75 children |
| 16-20 | `CH-REAL-01a` | Real side | 3 | 2 | 2 | 2 | 2 | 2 | 3 | 2 | 1 | 1 | 12 | 1.5 | 13.5 | admitted investment FOC template, coefficient proof debt remains |
| 21-25 | `CH-DATA-01b` | Data | 2 | 3 | 2 | 2 | 3 | 4 | 3 | 1 | 1 | 0 | 17 | 1.8 | 18.8 | admitted extra-column policy classification |
| 26-30 | `CH-OBC-01a` | OBC | 3 | 2 | 2 | 3 | 3 | 3 | 3 | 2 | 2 | 1 | 14 | 1.7 | 15.7 | admitted typed contract design, runtime still blocked |
| 31-35 | `CH-BANK-01b` | Banking | 3 | 2 | 3 | 2 | 3 | 3 | 3 | 3 | 2 | 1 | 13 | 1.4 | 14.4 | C.77 worlds ranked, source/runtime child remains |
| 36-40 | `CH-REAL-01b` | Real side | 3 | 2 | 2 | 1 | 3 | 3 | 3 | 3 | 1 | 1 | 12 | 1.4 | 13.4 | Calvo price proof packet seed admitted, coefficient matching open |
| 41-45 | `CH-HH-01b` | Household | 3 | 2 | 2 | 1 | 3 | 3 | 3 | 2 | 2 | 1 | 12 | 1.3 | 13.3 | RANK/H2M mapping worlds clarified |
| 46-50 | `CH-DYN-BADGE-02` | Dynare | 2 | 2 | 3 | 3 | 2 | 2 | 3 | 2 | 2 | 1 | 12 | 1.2 | 13.2 | badge ledger updated, no candidate promoted |
| 51-55 | `CH-DATA-01c` | Data | 2 | 2 | 2 | 2 | 3 | 4 | 3 | 2 | 1 | 0 | 15 | 1.5 | 16.5 | measurement covariance policy node admitted as contract-only |
| 56-60 | `CH-REAL-01c` | Real side | 3 | 2 | 2 | 1 | 3 | 3 | 3 | 3 | 1 | 1 | 12 | 1.2 | 13.2 | Calvo wage packet seed admitted, coefficient matching open |
| 61-65 | `CH-BANK-01c` | Banking | 3 | 2 | 3 | 2 | 2 | 2 | 3 | 3 | 2 | 1 | 11 | 1.1 | 12.1 | C.71 coefficient route strengthened |
| 66-70 | `CH-HH-01c` | Household | 3 | 2 | 2 | 1 | 3 | 2 | 3 | 1 | 2 | 1 | 12 | 1.1 | 13.1 | C.57 normalization proof strengthened; typo claim still blocked |
| 71-75 | `CH-DATA-01d` | Data | 2 | 2 | 3 | 3 | 2 | 3 | 2 | 3 | 1 | 0 | 13 | 1.3 | 14.3 | state-observable order contract drafted, solved-state object blocked |
| 76-80 | `CH-OBC-01c` | OBC | 3 | 2 | 2 | 3 | 2 | 3 | 3 | 2 | 2 | 1 | 13 | 1.1 | 14.1 | Dynare translation alternatives ranked, runtime badge blocked |
| 81-85 | `CH-REAL-01d` | Real side | 2 | 2 | 2 | 1 | 2 | 2 | 3 | 2 | 1 | 1 | 10 | 1.0 | 11.0 | utilization/capital normalization packet admitted locally |
| 86-90 | `CH-BANK-01d` | Banking | 3 | 2 | 3 | 2 | 2 | 2 | 3 | 3 | 2 | 1 | 11 | 1.0 | 12.0 | C.76 timing/scale proof packet strengthened |
| 91-95 | `CH-TOOL-SCORE-01` | Tool | 2 | 2 | 3 | 2 | 2 | 4 | 3 | 1 | 0 | 0 | 17 | 1.6 | 18.6 | frontier scorecard schema requirement admitted |
| 96-100 | `CH-CROSS-PHASE10-01` | Cross | 3 | 3 | 3 | 2 | 2 | 2 | 3 | 2 | 2 | 1 | 13 | 1.0 | 14.0 | Phase 10 partial thesis candidate assembled |

Abbreviations: `tv` thesis value, `ch` chapter completion impact, `dep` dependency unlock,
`mod` `.mod` candidate unlock, `unc` uncertainty reduction, `exp` exploration bonus capped,
`evid` evidence availability, `over` overclaim risk, `local` local-completion risk.

## Frontier Recomputations

| After tick | Exploration pick forced? | Pick | Reason |
| ---: | --- | --- | --- |
| 5 | yes | `CH-HH-01a` | foundational but still multi-world and underexplored at primitive level |
| 10 | yes | `CH-BANK-01a` | central QE/banking ambiguity with unsettled settlement convention |
| 15 | yes | `CH-REAL-01a` | real-side proof debt was broad and needed primitive target |
| 20 | yes | `CH-DATA-01b` | underexplored extra-column policy can affect likelihood contract |
| 25 | yes | `CH-OBC-01a` | typed OBC contract is underexplored tooling path |
| 30 | yes | `CH-BANK-01b` | C.77 source/runtime worlds remain high-pruning |
| 35 | yes | `CH-REAL-01b` | Calvo price coefficient proof was underdeveloped |
| 40 | yes | `CH-HH-01b` | household type mapping remains a structural fork |
| 45 | no, badge exploitation | `CH-DYN-BADGE-02` | required `.mod` portfolio promotion evidence update |
| 50 | yes | `CH-DATA-01c` | covariance policy is underexplored and likelihood-critical |
| 55 | yes | `CH-REAL-01c` | wage Phillips proof packet was underexplored |
| 60 | no, banking exploitation | `CH-BANK-01c` | C.71 coefficient route unlocks banking chapter |
| 65 | no, household exploitation | `CH-HH-01c` | C.57 proof check has high pruning power |
| 70 | yes | `CH-DATA-01d` | state-observable order is high-uncertainty implementation blocker |
| 75 | yes | `CH-OBC-01c` | Dynare translation alternatives remain underexplored |
| 80 | yes | `CH-REAL-01d` | normalization worlds remain underexplored |
| 85 | no, banking exploitation | `CH-BANK-01d` | C.76 timing/scale proof needed for banking chapter |
| 90 | yes | `CH-TOOL-SCORE-01` | scorecard schema turns governance into tool requirement |
| 95 | no, synthesis | `CH-CROSS-PHASE10-01` | required Phase 10 assembly after budget |

## Stop Accounting

The run exhausts the declared budget and leaves a safe frontier open. The stop certificate therefore
uses `budget_exhausted_frontier_open`, not safe frontier exhaustion.

