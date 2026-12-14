# Evidence Contract And Controller Seed: UCB150 Valid-Tick Redo

Date: 2026-05-19
Run label: `overnight_ucb150_2026_05_19`
Target: `substantive_research_progress`

## Question

Can the BGS AI-postdoc process spend a 150-tick budget on artifact-producing research rather than
repeating the UCB100 thin-synthesis failure?

## Baseline

The baseline is the previous `overnight_ucb100_2026_05_19` run. Its stop certificate counted
`20 selected nodes * local_round_budget 5 = 100` ticks. Under the revised law, that accounting is
not sufficient unless every counted round points to an artifact-producing row with a nonempty
research delta.

## Primary Criterion

The run may claim `serious_research_run` only if the valid-tick ledger contains up to 150 rows where
each row points to an actual artifact path and at least one nonempty research delta:

- new evidence or derivation;
- claim-status change;
- chapter-readiness delta;
- `.mod` badge delta;
- hypothesis-world delta;
- tool-requirement delta.

## Veto Diagnostics

- A row with no research delta is invalid.
- A scorecard-only row is invalid.
- A stop certificate is invalid unless paired with a concrete research artifact in the same tick.
- Claude acceptance of honest labeling is not enough; the review target must include
  `substantive_research_progress`.
- If fewer than 150 valid rows are produced, the stop state must be `budget_not_honestly_spent`,
  `thin_synthesis_batch`, or another honest demotion.

## Explanatory Diagnostics

- MathDevMCP algebra checks are explanatory unless they certify or refute a local equality.
- Static `.mod` inventories are explanatory unless tied to a badge change, no-mod certificate, or
  candidate-ranking update.
- CSV/YAML/script inspections are explanatory unless they change a data-contract claim or blocked
  gate.

## What Will Not Be Concluded

This run will not conclude corrected BGS model status, implementation-ready Dynare status,
paper-error certainty, OBC runtime validity, production likelihood readiness, TFP readiness, or
posterior/MCMC readiness.

## Six Primary Nodes

The run uses depth-before-width: six primary nodes, up to 25 valid ticks each.

| Primary node | Chapter family | Reason selected |
| --- | --- | --- |
| `CH-DYN-SS-01` | Dynare diagnostic portfolio | Highest implementation unlock; current lead branch is blocked by steady-state badges. |
| `CH-BANK-FULL-01` | Banking/QE mechanism | Central to paper mechanism; C.71/C.76/C.77 remain high-pruning. |
| `CH-HH-FULL-01` | Household block | Needed for primitive derivation and C.57/SDF settlement. |
| `CH-REAL-COEFF-01` | Real-side C.58-C.68 | Converts broad investment/Calvo/capital proof debt into coefficient-proof child nodes. |
| `CH-OBC-RUNTIME-01` | OBC/lower-bound semantics | Required for policy/QE runtime interpretation and `.mod` badge promotion. |
| `CH-DATA-CONTRACT-01` | Measurement/data | Required for likelihood readiness and chapter self-containment. |

Supplemental tool-design node:

| Supplemental node | Family | Why not counted in the 150 BGS substantive ticks |
| --- | --- | --- |
| `CH-TOOL-ORCH-01` | Tool design | It is required process evidence and tool-design output, but it is not counted toward BGS `substantive_research_progress`. |

## Anti-Drilling Status

Six BGS substantive nodes with 25 planned rows each gives each family 16.7 percent of the nominal
valid-tick budget. No family exceeds the 40 percent concentration cap. The OBC, data, household, and
real-side nodes satisfy the underexplored-node minimum. The tool node is tracked separately as
process/tool-design output.
