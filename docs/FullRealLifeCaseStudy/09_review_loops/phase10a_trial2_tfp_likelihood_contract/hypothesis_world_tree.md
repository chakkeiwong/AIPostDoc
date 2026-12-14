# Phase 10a Trial-2 TFP/Likelihood Contract Hypothesis-World Tree

Date: 2026-05-17
Target class: `chapter_package_candidate`

## Research Question

What likelihood/TFP worlds can be discussed honestly now, and which worlds remain blocked from
production validation?

## Candidate Worlds

| World | Description | Decision |
| --- | --- | --- |
| `TFP-W1-CONTRACT-ONLY` | define required state-space and TFP gates without code generation | admissible |
| `TFP-W2-EXPLORATORY-SHAPE-SKELETON` | future tensor-shape/state-order plan for one diagnostic branch | admissible as future work only |
| `TFP-W3-FIXED-PARAMETER-FILTER` | run a fixed-parameter filter on admitted branch/data | blocked |
| `TFP-W4-SYNTHETIC-DATA-SMOKE` | use synthetic data to test code shape | future exploratory node, not production |
| `TFP-W5-FINAL-CSV-LIKELIHOOD` | use final CSV for real-data likelihood | blocked by model/data gates |
| `TFP-W6-POSTERIOR-HMC` | posterior/HMC parity or inference | rejected/out of scope |
| `TFP-W7-PRODUCTION-TFP-PORT` | production TensorFlow Probability implementation | blocked |

## Rejected Shortcuts

| Shortcut | Decision | Reason |
| --- | --- | --- |
| final CSV implies likelihood readiness | rejected | missing transition, observation map, covariance, missingness |
| diagnostic `.mod` implies TFP scaffold | rejected | no admitted solved model/state ordering |
| finite likelihood would prove model correctness | rejected | likelihood tests one branch under assumptions |
| synthetic smoke implies real-data validity | rejected | shape tests are engineering diagnostics only |
| posterior/HMC can start before fixed-parameter parity | rejected | posterior work requires lower-level gates |

## Safe Next Research Actions

The next safe work is contract-only:

1. choose a diagnostic branch as an assumption node;
2. list candidate states, shocks, observables, and parameters;
3. define tensor dimensions;
4. mark covariance and missingness assumptions explicitly;
5. design fixed-parameter parity tests;
6. refuse production claims until a reference target exists.

## Decision

Admit `TFP-W1-CONTRACT-ONLY` as a chapter package. Keep all runtime, production likelihood, and TFP
implementation worlds blocked.

