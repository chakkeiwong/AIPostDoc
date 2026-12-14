# BGS Overnight Chapter-Completion MCTS Controller Plan

Date: 2026-05-18
Run label: `overnight_chapter_mcts_2026_05_18`
Target class: `research_process_test`
Controller: chapter-completion MCTS governance

## Skeptical Plan Audit

This run is allowed to proceed because the evidence contract is explicit and the baseline is the
previous six-node overnight run, not a clean BGS model. The main risk is repeating the old failure:
closing nodes without making chapters thesis-useful. The mitigation is to record chapter-readiness
before/after for every selected node and to run Claude reviews against `node_execution`,
`chapter_package`, or `final_thesis_artifact` explicitly.

Wrong-baseline risk:

- Baseline is not the original paper, pydsge, or a production Dynare model.
- Baseline is the previous run:
  `docs/FullRealLifeCaseStudy/09_review_loops/overnight_mcts_2026_05_18/`.

Proxy-metric risk:

- Branch counts, `.mod` existence, LaTeX length, and Claude `node_execution` acceptance are not
  promotion criteria for thesis quality.
- The primary promotion criterion is improved chapter package readiness.

Stop-condition risk:

- The run may stop only with budget exhaustion, safe frontier exhaustion, true veto,
  `scope_invalid`, `requires_human_decision`, or final Phase 10 stop certificate.

Hidden-assumption risk:

- Any hidden closure, normalization, timing, data, or settlement assumption must be recorded as a
  hypothesis node or a no-mod/no-promotion certificate.

Audit result: pass. The plan answers the stated process question without requiring source-code
edits, pydsge, cloning, package installation, long numerical jobs, or final implementation claims.

## Evidence Contract

Scientific/process question:

> Can the accepted chapter-completion MCTS governance push the BGS case study beyond node
> disposition and toward thesis-useful chapter packages?

Comparator:

- prior six-node overnight frontier run with `round_budget: 3`;
- `partial_thesis_candidate_v1_overnight_mcts_addendum.md`;
- existing Trial-2 chapter-package candidates and research dossiers.

Primary promotion criterion:

- At least one selected node materially improves a chapter package and receives target-class
  appropriate Claude review.

Veto diagnostics:

- final corrected BGS model claim without gates;
- paper-error certainty before alternative worlds are discharged;
- implementation-ready `.mod` claim without badge evidence;
- likelihood, TFP, or posterior readiness without data/state-space gates;
- node admitted/blocked before five rounds unless true veto/scope/human-decision certificate fires;
- raw logs or node dossiers stitched into final prose as chapter packages.

Explanatory diagnostics:

- branch report counts;
- static source witnesses;
- algebra checks;
- Claude reviewer comments;
- `.mod` promotion badge status.

What will not be concluded even if this run passes:

- no final corrected BGS model;
- no production Dynare implementation;
- no thesis-grade monograph unless final gates pass;
- no production likelihood/filter/TFP readiness.

Artifact preservation:

- controller records under
  `docs/FullRealLifeCaseStudy/09_review_loops/overnight_chapter_mcts_2026_05_18/`;
- review records under
  `docs/plans/reviews/bgs_overnight_chapter_mcts_2026_05_18/`;
- Phase 10 candidate artifact under
  `docs/FullRealLifeCaseStudy/10_final_latex/overnight_chapter_mcts_2026_05_18/`.

## Budget

```text
max_controller_ticks: 12
local_round_budget: 5
default_max_depth: 4
maximum_extended_depth: 6
```

Depth greater than 4 requires a depth-extension certificate. This run is expected to stay at depth
4 or below.

## Frontier Selection

Selection score:

```text
score =
  thesis_value
  + uncertainty
  + dependency_unlock
  + mod_unlock
  + chapter_completion_impact
  - cost
  - overclaim_risk
```

| Tick | Node | Parent | Target chapter | Question | Score | Depth | Max depth |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: |
| 1 | `CH-DYN-01` | `ON-DYN-01` | Dynare diagnostic portfolio | Can the admitted diagnostic portfolio become a full chapter-package input with badge ledger? | 17 | 2 | 4 |
| 2 | `CH-DATA-01` | `ON-DATA-01` | Measurement/data/likelihood | Can final CSV, YAML observable subset, and script semantics become a stronger partial chapter package? | 16 | 2 | 4 |
| 3 | `CH-TFP-01` | `ON-DATA-01` | TFP/readiness contract | Can likelihood/TFP readiness be admitted as a contract-only chapter section without overclaiming? | 14 | 2 | 4 |
| 4 | `CH-BANK-01` | `ON-BANK-01` | Banking mechanism | Can C.75 settlement and C.77 asset-base worlds be sharpened into chapter-ready hypothesis nodes? | 15 | 2 | 4 |
| 5 | `CH-REAL-01` | `ON-REAL-01` | Real side | Can investment/Calvo coefficient debts be converted into explicit proposition packets and children? | 13 | 2 | 4 |
| 6 | `CH-HH-01` | `ON-HH-01` | Household block | Can C.57 normalization and portfolio FOC evidence be upgraded while preserving review debt? | 14 | 2 | 4 |
| 7 | `CH-OBC-01` | `ON-OBC-01` | OBC/lower bound | Can max/complementarity semantics become a chapter package while runtime remains blocked? | 14 | 2 | 4 |
| 8 | `CH-MODBADGE-01` | `CH-DYN-01` | Dynare diagnostic portfolio | Can branch promotion badges be instantiated for leading candidates? | 16 | 3 | 4 |
| 9 | `CH-TOOL-01` | `CH-DYN-01` | Tool-design lessons | Can every observed failure be converted into owner/schema/test requirements? | 13 | 3 | 4 |
| 10 | `CH-CROSS-01` | `root` | Cross-package synthesis | Can admitted local subclaims be mapped to a partial thesis artifact without stitching logs? | 15 | 2 | 4 |
| 11 | `CH-READINESS-01` | `root` | Chapter readiness matrix | Can every chapter be classified as accepted, partial, or precisely blocked? | 15 | 2 | 4 |
| 12 | `CH-PHASE10-01` | `root` | Final artifact | Execute Phase 10 and assemble the strongest honest scholarly artifact label. | 18 | 2 | 4 |

## Per-Node Five-Round Contract

1. Round 1: source witnesses, competing hypotheses, notation/timing/measurement assumptions.
2. Round 2: derivations, proposition/proof attempts, diagnostics, candidate-world tests.
3. Round 3: provisional node disposition and child-node expansion/pruning.
4. Round 4: chapter-package integration attempt, claim-status audit, `.mod` or no-mod implications.
5. Round 5: Claude review, Codex response, final node disposition, and backpropagation.

## Artifact Classes

- `node_execution`: node was executed honestly; not chapter acceptance.
- `chapter_package`: chapter package candidate accepted or precisely blocked.
- `mod_candidate_promotion`: `.mod` badge/promotion review only.
- `final_thesis_artifact`: assembled Phase 10 artifact review only.

Target-class non-transferability:

```text
node_execution_ACCEPT != chapter_package_ACCEPT
chapter_package_ACCEPT != final_thesis_artifact_ACCEPT
mod_candidate_promotion_ACCEPT != thesis_grade_ACCEPT
```

## Stop Certificate Criteria

The run may stop only after one of:

- all 12 declared ticks receive disposition;
- budget exhaustion is certified;
- safe frontier exhaustion is certified;
- `true_veto`, `scope_invalid`, or `requires_human_decision` fires;
- Phase 10 final artifact or no-synthesis certificate is written.

The expected stop is:

```text
chapter_controller_budget_exhausted_with_phase10_partial_candidate
```
