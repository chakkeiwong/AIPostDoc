# Evaluation And Rollout Plan

Program: `ai_postdoc_industrial_design_2026_05_20`
Date: 2026-05-20

## Reader Contract

This plan evaluates the proposed AI-PostDoc application design. It does not
claim that the application is implemented, production-ready, or scientifically
valid on any target paper. The BGS case-study fixture is a replay/evaluation
stress test, not a corrected-model benchmark.

## Evaluation Question

Can a staged implementation of the AI-PostDoc application prevent the Trial-1
failure modes while producing auditable, research-useful artifacts?

## Baseline

Observed Trial-1 behavior:

- planning and logs could look like progress;
- blocked dossiers could be accepted under narrow targets;
- local artifacts failed to become chapter prose;
- diagnostic `.mod` branches and data contracts were at risk of overpromotion;
- review availability and target-class scope were not mechanically enforced.

## Primary Success Criterion

A pilot passes only if the implemented governance kernel and selected domain
tools prevent false promotion while producing a reviewed chapter-package
candidate or a valid blocked certificate after attempted research.

## Stage 0: Schema And Governance Kernel

Build first:

- objective stack schema;
- review-target request schema and validator;
- stop-certificate schema;
- claim registry schema;
- review availability recorder;
- requirement extractor.

Acceptance tests:

- invalid review target transfer is rejected;
- final response without stop certificate is rejected;
- substantive claim without status is rejected;
- review-unavailable state creates a named attempt record;
- blocker without requirement/no-requirement disposition blocks phase close.

Vetoes:

- schema accepts target-class promotion;
- stop certificate omits active objective or frontier state;
- claim registry has no support-status vocabulary.

## Stage 1: Authoring And Trajectory Kernel

Build:

- artifact-to-chapter integrator;
- chapter gap matrix generator;
- thesis snapshot package generator;
- scoring feedback recorder.

Acceptance tests:

- artifact cannot enter final synthesis without chapter role;
- thesis snapshot package contains `.tex`, PDF, gap matrix, claim delta,
  readiness audit, review, scoring feedback, and build log;
- two weak snapshots force score/direction reconsideration.

Vetoes:

- generated PDF is primarily a log bundle;
- gap matrix does not name exact child work;
- thesis-trajectory review is treated as final thesis acceptance.

## Stage 2: Evidence Witness Tools

Build:

- durable source fixture manager;
- equation witness packet generator;
- witness reliability scorer;
- evidence/citation auditor.

Acceptance tests:

- source fixture has path/URL, access date, hash when applicable, permission
  status, and claim boundary;
- disputed equation has rendered crop or no-witness certificate;
- OCR-only equation evidence fails unless labeled weak;
- witness conflicts are visible in claim registry.

Vetoes:

- text extraction is treated as equation truth;
- source is cited without claim boundary;
- private/large evidence is collected without permission.

## Stage 3: Domain Research Tools

Build:

- typed DSGE derivation/proof service extensions;
- equation provenance graph;
- diagnostic `.mod` portfolio manager;
- source-value trace emitter;
- solved-state manifest generator;
- observation matrix generator.

Acceptance tests:

- target equation gets primitive derivation packet or missing-assumption
  certificate;
- diagnostic `.mod` branch records assumptions, exclusions, tests, and
  promotion blockers;
- likelihood readiness claim requires solved-state manifest and observation
  matrix.

Vetoes:

- diagnostic branch is called corrected model;
- coefficient match is treated as primitive derivation;
- data contract is promoted to likelihood readiness without state/observation
  gates.

## Stage 4: Narrow Pilot

Use one bounded case-study chapter block, not a full reconstruction.

Required outputs:

- source witness packet;
- typed notation/timing dictionary;
- hypothesis-world ledger;
- derivation/proof packet;
- diagnostic branch or no-mod certificate when relevant;
- local claim registry;
- chapter-package candidate;
- target-class critic review;
- failure/remedy/tool-requirement update.

Pass:

- chapter-package candidate is accepted under `chapter_package_candidate`, or a
  blocked certificate proves safe actions were exhausted and names the next
  unblocker.

Fail:

- output is mostly planning, logs, or blocked labels without attempted research;
- review target is narrower than the claimed output;
- local artifacts are not integrated into chapter prose.

## Stage 5: Multi-Chapter Run

Scale only after one narrow chapter-package pilot passes.

Additional requirements:

- frontier node budget and scoring ledger;
- thesis snapshot every 50 valid operations;
- score/direction reset after two weak snapshots;
- final convergence review with original-request coverage table.

## Observability Requirements

Every serious run records:

- git commit or `N/A` with reason;
- command/action log;
- environment and tool availability;
- source manifest;
- review attempts and verdicts;
- objective stack changes;
- frontier node states;
- claim registry deltas;
- artifact promotion decisions;
- stop certificate.

## Metrics

Primary metrics:

- percentage of substantive claims with support status;
- invalid target-class transfers rejected;
- number of artifacts integrated into chapter prose;
- number of named thesis-blocking gaps closed or narrowed;
- number of blockers converted to requirements or no-requirement certificates;
- chapter-package acceptance or valid blocked certificate.

Explanatory metrics:

- number of nodes explored;
- review latency and availability status;
- PDF build status;
- artifact count;
- source witness count.

Explanatory metrics cannot become primary promotion criteria by themselves.

## Non-Claims

Even if a pilot passes, it does not establish:

- corrected target paper;
- production implementation;
- likelihood/posterior/sampler validity;
- thesis-grade monograph;
- replacement of human scientific judgment.

## Rollout Decision Table

| Stage | Entry condition | Exit condition | Hard veto |
| --- | --- | --- | --- |
| 0 Governance kernel | design accepted | schemas reject known false promotions | target transfer accepted |
| 1 Authoring/trajectory | Stage 0 pass | artifact-to-chapter and snapshot packages work | log bundle accepted as chapter |
| 2 Evidence tools | Stage 1 pass | source/equation witnesses are durable and typed | OCR treated as equation truth |
| 3 Domain tools | Stage 2 pass | derivation and diagnostic gates produce certificates | diagnostic promoted to corrected |
| 4 Narrow pilot | Stages 0-3 pass for needed tools | chapter candidate accepted or validly blocked | no attempted research |
| 5 Multi-chapter run | narrow pilot pass | recurring snapshots and final convergence | two weak snapshots without reset |

## Next Implementation Prompt

Implement Stage 0 only: objective stack, review-target router, stop-certificate
schema, claim registry schema, review availability recorder, and requirement
extractor. Add tests that replay the known Trial-1 false-promotion failures.
