# V2 Phase 10: Diagnostic-Bound PATH-A Builder Supplement

Date: 2026-05-26

Review target:

```text
path_a_builder_execution_supplement_review
```

Active artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/
```

## Objective

Convert the remaining `implementation-spec-frontier` weaknesses from the accepted MVP-spec thesis
repair into a PATH-A builder execution supplement whose units pass binary diagnostics before thesis
integration.

## Required Output

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/path_a_builder_execution_supplement.md
```

## Global Gate

Every unit must follow:

```text
unit contract -> execute unit -> diagnostic -> same-unit repair -> rerun diagnostic
-> integrate only on PASS
```

Allowed diagnostic outcomes:

```text
PASS
BLOCK_WITH_SAME_UNIT_REPAIR
TRUE_BLOCKER_NO_SAFE_LOCAL_REPAIR
```

Forbidden success states:

```text
section_created_without_final_pass
diagnostic_pending
repair_pending
veto_remains
accepted_plan_review_without_executed_supplement
supplement_exists_with_any_non_pass_unit
```

The supplement review must return `BLOCK` unless all six units individually record final `PASS`
inside the supplement artifact.

## Unit 1: Golden-Path Defect Example

Contract:

Create one worked defect row from intake to frontier persistence.

Required artifact section:

```text
## Unit 1: Golden-Path Defect Example
```

Veto diagnostics:

- no exact starting `ObjectiveContract`;
- no concrete case defect;
- no incomplete `DefectResponse` before repair;
- no diagnostic `BLOCK`;
- no same-row repair;
- no diagnostic `PASS`;
- no `ReviewEvent`;
- no `FrontierItem`;
- no saved artifact paths.

Same-unit repair rule:

Repair Unit 1 only; do not advance to Unit 2 until Unit 1 records final `PASS`.

Pass condition:

The section contains exact JSON-like objects and a before/block/repair/pass sequence.

Integration condition:

Unit 1 can be summarized in thesis only after supplement review accepts all units.

Non-claims:

The golden path is a design fixture, not a working CLI run.

## Unit 2: Core Object Invariants And Status Transitions

Contract:

Define invariants, status enums, allowed transitions, and forbidden transitions for each core
object.

Required artifact section:

```text
## Unit 2: Core Object Invariants And Status Transitions
```

Veto diagnostics:

- missing invariants for `ObjectiveContract`;
- missing invariants for `DefectResponse`;
- missing invariants for `ReviewEvent`;
- missing invariants for `FrontierItem`;
- missing invariants for `SurfaceSpec`;
- missing invariants for `MvpTicket`;
- no status enum vocabulary;
- no forbidden transitions.

Same-unit repair rule:

Repair Unit 2 only; do not advance to Unit 3 until Unit 2 records final `PASS`.

Pass condition:

Each object has invariants, allowed statuses/transitions, and at least one forbidden transition.

Non-claims:

These are proposed contract invariants, not implemented validators.

## Unit 3: API Payloads, Results, And Failure Cases

Contract:

Provide one passing and one failing payload/result example for each PATH-A MVP API.

Required artifact section:

```text
## Unit 3: API Payloads, Results, And Failure Cases
```

Required APIs:

- `admit_task`;
- `add_defect`;
- `evaluate_step`;
- `repair_defect`;
- `route_review`;
- `record_frontier`.

Veto diagnostics:

- any required API missing;
- any API lacks passing payload/result;
- any API lacks failing payload/result;
- failure payload does not produce an explicit error or `StepVerdict`;
- examples do not reference core object IDs.

Same-unit repair rule:

Repair Unit 3 only; do not advance to Unit 4 until Unit 3 records final `PASS`.

Pass condition:

All six APIs have both passing and failing examples tied to object IDs and result/error shapes.

Non-claims:

Payloads are implementation contracts, not live endpoints.

## Unit 4: Persistence, Versioning, And Linkage

Contract:

Define the repository-local persistence contract for PATH-A MVP state.

Required artifact section:

```text
## Unit 4: Persistence, Versioning, And Linkage
```

Veto diagnostics:

- no JSON file layout;
- no ID scheme;
- no version fields;
- no append-only event log;
- no linkage across `ObjectiveContract`, `DefectResponse`, `ReviewEvent`, and `FrontierItem`;
- no resume behavior;
- no migration/versioning rule.

Same-unit repair rule:

Repair Unit 4 only; do not advance to Unit 5 until Unit 4 records final `PASS`.

Pass condition:

The section defines file paths, IDs, versions, event-log entries, linkage, and resume behavior.

Non-claims:

Persistence is a proposed design, not a built storage subsystem.

## Unit 5: First-Sprint Module/Test Decomposition

Contract:

Translate PATH-A into first-sprint modules and tests.

Required artifact section:

```text
## Unit 5: First-Sprint Module And Test Decomposition
```

Veto diagnostics:

- no proposed module/file layout;
- EVAL-01 through EVAL-07 not mapped to tests;
- no owner component;
- no acceptance criterion;
- no non-MVP exclusions;
- implementation readiness claimed.

Same-unit repair rule:

Repair Unit 5 only; do not advance to Unit 6 until Unit 5 records final `PASS`.

Pass condition:

The section names modules/files, tests for EVAL-01 through EVAL-07, owner components, acceptance
criteria, and exclusions.

Non-claims:

This is sprint planning input, not proof code exists.

## Unit 6: Thesis Integration Unit

Contract:

Specify exactly how the accepted supplement enters the thesis body.

Required artifact section:

```text
## Unit 6: Thesis Integration Unit
```

Veto diagnostics:

- no builder insertion plan;
- no target thesis chapter/section;
- no list of supplement elements to include;
- no no-appendix preservation check;
- implementation readiness claimed;
- integration allowed before Units 1-5 pass.

Same-unit repair rule:

Repair Unit 6 only; do not edit the thesis builder until Unit 6 records final `PASS` and the
supplement review accepts.

Pass condition:

The section gives the builder insertion point, body content requirements, local diagnostics, and
non-claims.

Non-claims:

Thesis integration strengthens the proposal; it does not implement PATH-A.

## Supplement Review Gate

Create:

```text
docs/AIpostdoc/reviews/closed_loop_industrial_design_2026_05_26/path_a_builder_execution_supplement_review_prompt.md
```

The review must reject the supplement unless:

- all six units record final `PASS`;
- all known implementation-spec-frontier weaknesses have unit-level evidence;
- no unresolved diagnostic markers remain;
- a small engineering team could start PATH-A implementation planning;
- implementation readiness is not claimed.

If review blocks, write:

```text
docs/AIpostdoc/reviews/closed_loop_industrial_design_2026_05_26/path_a_builder_execution_supplement_repair_memo.md
```

## Non-Claims

This phase does not claim:

- Phase 7 acceptance;
- monograph completion;
- BGS correctness;
- corrected-model status;
- implementation readiness;
- production readiness;
- that PATH-A has been built or validated in code.
