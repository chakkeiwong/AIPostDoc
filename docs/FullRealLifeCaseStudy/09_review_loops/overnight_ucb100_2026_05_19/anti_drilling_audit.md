# Anti-Drilling Audit: Overnight UCB100

Date: 2026-05-19
Run label: `overnight_ucb100_2026_05_19`

## Budget Accounting

```text
declared_controller_ticks: 100
selected_nodes: 20
local_round_budget_per_node: 5
ticks_accounted_for: 100
```

## Chapter/Problem Family Shares

| Family | Selected nodes | Tick share | Cap status |
| --- | ---: | ---: | --- |
| Dynare portfolio | 2 | 10% | pass |
| Household | 3 | 15% | pass |
| Banking | 4 | 20% | pass |
| Real side | 4 | 20% | pass |
| Data/measurement | 3 | 15% | pass |
| OBC/policy | 2 | 10% | pass |
| Tool design | 1 | 5% | pass |
| Cross-synthesis | 1 | 5% | pass |

No chapter/problem family exceeds the 40 percent concentration cap. No concentration certificate is
required.

## Exploration Minimum

Exploration-oriented nodes:

- `CH-HH-01a`
- `CH-BANK-01a`
- `CH-REAL-01a`
- `CH-DATA-01b`
- `CH-OBC-01a`
- `CH-BANK-01b`
- `CH-REAL-01b`
- `CH-HH-01b`
- `CH-DATA-01c`
- `CH-REAL-01c`
- `CH-DATA-01d`
- `CH-OBC-01c`
- `CH-REAL-01d`
- `CH-TOOL-SCORE-01`

Exploration share: `14/20 = 70%`, exceeding the 25 percent serious-run minimum.

## Five-Tick Recompute Check

The controller recomputed the frontier after every selected node/five-tick block. Exploration picks
were made in most windows. Exploitation windows were justified by `.mod` badge, banking coefficient,
household C.57, and final synthesis obligations.

## Local-Completion Risk Audit

No selected node has `local_completion_risk = 3`. Nodes with overclaim risk were demoted to local
or diagnostic claims and reviewed under target-specific labels.

## Verdict

```text
anti_drilling_status: pass
concentration_certificate_required: false
exploration_minimum_status: pass
budget_exhaustion_interpretation: budget_exhausted_frontier_open
```

