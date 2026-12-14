# Sprint Ticket / Module / Test Pack

Date: 2026-05-27

Artifact:

```text
sprint_ticket_pack.md
```

## Unit Contract

Convert the product package into first-sprint planning artifacts with module paths, owner
components, inputs/outputs, test files, acceptance criteria, linked EVAL fixtures, and non-MVP
exclusions.

## Proposed Module Layout

```text
src/ai_postdoc_workbench/__init__.py
src/ai_postdoc_workbench/contracts.py
src/ai_postdoc_workbench/defect_response.py
src/ai_postdoc_workbench/diagnostics.py
src/ai_postdoc_workbench/persistence.py
src/ai_postdoc_workbench/review_router.py
src/ai_postdoc_workbench/frontier_queue.py
src/ai_postdoc_workbench/design_doc_basis.py
src/ai_postdoc_workbench/cli.py
tests/eval/
```

These paths are proposed first-sprint targets, not existing code claims.

## First-Sprint Tickets

| ticket | module/file path | owner | input/output | test file | acceptance | linked eval |
| --- | --- | --- | --- | --- | --- | --- |
| S1-01 | `contracts.py` | IntakeContractController | ObjectivePayload -> ObjectiveContract | `tests/eval/test_eval_07_resume_frontier.py` | valid lane creates active contract; wrong lane errors | EVAL-07 |
| S1-02 | `defect_response.py`, `diagnostics.py` | ClosedLoopStepController | DefectResponse -> StepVerdict | `tests/eval/test_eval_01_missing_product_link.py` | missing surface/ticket blocks same row | EVAL-01 |
| S1-03 | `persistence.py` | FrontierQueue | state event -> JSONL event log | `tests/eval/test_eval_07_resume_frontier.py` | resume loads latest open frontier | EVAL-07 |
| S1-04 | `review_router.py` | ReviewAuthorityLedger | artifact set + target -> ReviewEvent | `tests/eval/test_eval_04_review_scope.py` | package ACCEPT cannot become readiness | EVAL-04 |
| S1-05 | `frontier_queue.py` | FrontierQueue | ReviewEvent -> FrontierItem | `tests/eval/test_eval_05_file_presence_not_quality.py` | file presence routes review, not quality claim | EVAL-05 |
| S1-06 | `design_doc_basis.py` | ProductDesignDocGenerator | accepted package -> section basis map | `tests/eval/test_eval_03_appendix_externalized.py` | no appendix basis; external archive note only | EVAL-03 |
| S1-07 | `diagnostics.py` | EvidenceDecisionFilter | EvidenceCard -> StepVerdict | `tests/eval/test_eval_06_evidence_requires_product_consequence.py` | no product consequence blocks body admission | EVAL-06 |
| S1-08 | `cli.py` | ProductResponseBoard | CLI command -> state update | `tests/eval/test_eval_01_missing_product_link.py` | CLI can start, add defect, diagnose, and show repair target | EVAL-01 |

## First Build Order

1. `contracts.py`: define `ObjectiveContract` and non-claim boundaries.
2. `defect_response.py`: define `DefectResponse` and required product links.
3. `diagnostics.py`: implement EVAL-01 block/pass behavior.
4. `persistence.py`: append event log and resume EVAL-07.
5. `frontier_queue.py`: prevent broad rewrite and overclaiming.
6. `review_router.py`: encode target-scoped review authority.
7. `cli.py`: expose the smallest Product Response Board flow.
8. `design_doc_basis.py`: export accepted artifact basis for prose generation.

## Non-MVP Exclusions

- web UI;
- cloud service;
- multi-user collaboration;
- full MCP orchestration;
- automated source/evidence retrieval;
- generated thesis integration;
- production deployment;
- readiness claims.

## Artifact-Local Diagnostics

| veto check | result |
| --- | --- |
| fewer than six first-sprint tickets | clear |
| ticket lacks module/file path | clear |
| ticket lacks owner component | clear |
| ticket lacks input/output | clear |
| ticket lacks test file | clear |
| ticket lacks acceptance criterion | clear |
| ticket lacks linked EVAL fixture | clear |
| no non-MVP exclusions | clear |

## Final Verdict

```text
PASS
```

## Explicit Non-Claims

These are planning tickets. They do not claim files exist, code is implemented, tests pass,
implementation readiness, production readiness, Phase 7 acceptance, BGS correctness, or
corrected-model status.
