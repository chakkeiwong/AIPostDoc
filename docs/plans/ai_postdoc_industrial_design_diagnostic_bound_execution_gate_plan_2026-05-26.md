# AI-PostDoc Industrial Design Diagnostic-Bound Execution Gate Plan

Date: 2026-05-26

Active lane:

```text
AI-PostDoc industrial design thesis writing/governance only.
```

Active artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/
```

## Decision Kernel / Objective-Output Contract

Objective:

```text
diagnostic_bound_execution_gate_and_path_a_builder_supplement
```

Concrete output that counts as progress:

1. v2 industrial design governance is patched so diagnostics are not review commentary but
   execution gates.
2. A Phase 10 subplan exists and requires each PATH-A builder unit to pass a binary diagnostic
   before the next unit begins.
3. The PATH-A builder execution supplement exists, with every section carrying its own contract,
   veto diagnostics, same-unit repair rule, and pass certificate.
4. The supplement is reviewed under a builder-actionability target.
5. Only after supplement acceptance, the thesis builder is edited and regenerated so the supplement
   enters the body.

Intended reader:

- PI / senior researcher judging whether the AI-PostDoc industrial design program now prevents
  diagnostic/execution drift.
- A small research-engineering team deciding whether PATH-A can enter first-sprint planning.

Prior artifact/state being improved:

```text
docs/AIpostdoc/reviews/closed_loop_industrial_design_2026_05_25/post_acceptance_mvp_spec_thesis_repair_completion_report.md
docs/AIpostdoc/reviews/closed_loop_industrial_design_2026_05_25/thesis_level_product_proposal_after_mvp_spec_claude_review.md
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_mvp_implementation_spec.md
```

Required new capability:

Diagnostics must control execution. A diagnostic can only return:

```text
PASS
BLOCK_WITH_SAME_UNIT_REPAIR
TRUE_BLOCKER_NO_SAFE_LOCAL_REPAIR
```

It cannot be merely narrative commentary. Advancement to the next unit is forbidden while a veto
diagnostic remains.

Fake-progress modes:

- adding another governance shell without changing stop/advance behavior;
- writing more thesis prose before unit gates exist;
- treating review comments as optional advice;
- recording an implementation-spec frontier without executing it;
- producing schemas with no payload/result examples, invariants, or failure cases;
- writing a golden path without negative cases;
- creating review prompts without binary negative controls;
- counting file, page, word, or review counts as progress.

Anti-success modes:

- making the gates so broad that every unit passes by sounding careful;
- making diagnostics so complex that no same-unit repair can be performed;
- requiring supplement acceptance but then integrating a weaker thesis summary;
- claiming implementation readiness because the supplement is builder-actionable;
- broadening into BGS foundation control, corrected-model status, or production readiness.

Quality standard:

The governance must behave like a build system: no passing unit diagnostic, no next stage. The
PATH-A supplement must contain exact examples, invariants, payload/result cases, persistence
linkage, and first-sprint module/test decomposition sufficient for a small engineering team to
begin design implementation planning without confusing that with implementation readiness.

Validation/review target:

```text
diagnostic_bound_execution_gate_plan_review
diagnostic_bound_execution_gate_governance_review
path_a_builder_execution_supplement_review
thesis_level_product_proposal_after_path_a_builder_supplement_review
```

Stop condition:

Stop only when one of these occurs:

- governance plan review blocks and no safe patch can be made locally;
- governance patch review blocks and no safe patch can be made locally;
- PATH-A supplement review blocks and the same-unit repair frontier is preserved;
- final thesis review accepts or blocks with classified next frontier, after the PATH-A supplement
  review has already accepted;
- user explicitly pauses.

Plan-level completion condition:

```text
PLAN_NOT_SATISFIED_BY_PLAN_ACCEPTANCE
```

This plan cannot be considered satisfied because a plan review accepts it, because a review count
increases, or because new governance files exist. The plan is satisfied only when all of the
following are true:

1. governance patches are applied to the v2 master program and Phase 9;
2. Phase 10 subplan exists;
3. `docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/path_a_builder_execution_supplement.md`
   exists;
4. that supplement contains all six Phase 10 units with actual recorded final verdicts;
5. every unit's final verdict is `PASS`;
6. any same-unit repair needed to reach `PASS` is recorded inside the same supplement unit;
7. supplement review returns `ACCEPT`;
8. only then, thesis integration may occur.

Blocked state rule:

```text
SUPPLEMENT_EXISTS_WITH_ANY_NON_PASS_UNIT = BLOCKED_STATE_NOT_PROGRESS
```

If the supplement file exists but any unit lacks a recorded final `PASS`, the result is not
progress. It is a blocked execution state with a same-unit repair frontier.

No proxy completion rule:

```text
ACCEPTED_PLAN_REVIEW_PLUS_UNEXECUTED_SUPPLEMENT = BLOCK
```

No review count, artifact count, file count, page count, word count, or accepted plan review can
substitute for executed supplement evidence inside the supplement artifact itself.

Selected action:

Patch the v2 master program and Phase 9, add Phase 10, execute the Phase 10 supplement unit by
unit, review it, then integrate it into the thesis body only if accepted.

Why this is the right lane:

The current failure is internal to AI-PostDoc industrial design execution: diagnostics were good,
but the agent could still advance with unresolved implementation-spec-frontier items. This is not
BGS foundation work, corrected-model work, or production engineering. It is governance and thesis
design work for the AI-PostDoc industrial proposal.

## Skeptical Plan Audit

| risk | audit result | repair in this plan |
| --- | --- | --- |
| Wrong lane | The active artifacts are industrial design master program, Phase 9, MVP spec, and thesis builder. | Explicitly forbids BGS/foundation/corrected-model/production lanes. |
| More proposal prose before gates | Material thesis edits are deferred until Phase 10 supplement passes review. | Part C creates supplement first; Part D integrates only after acceptance. |
| Review comments advisory only | Current weakness is exactly advisory review comments. | Adds PASS/BLOCK/TRUE_BLOCKER diagnostic return contract. |
| Advancement with veto remaining | The plan names this as primary veto. | Every unit has same-unit repair and integration condition. |
| Governance shell without behavior change | A shell would not execute the supplement. | Plan requires immediate PATH-A supplement execution and review. |
| Implementation-spec frontier optional | Existing review classifies it as mandatory. | Phase 10 is mandatory next frontier. |
| Schemas without payloads/invariants/failure cases | Existing MVP spec had schema rows but weak engineering contract. | Phase 10 requires invariants, payload/result examples, and failure cases. |
| Golden path without negative cases | A happy path alone would be another prose success. | Unit 1 includes before/blocked/repaired/pass; Unit 3 includes failing cases for each API. |
| Implementation readiness claimed | Builder actionability could drift into readiness. | Non-claims required in every unit and every review. |
| Review target too weak | Prior review accepted proposal-level spec. | New reviews target diagnostic-bound behavior and builder supplement actionability. |
| Unrelated dirty files | Worktree contains unrelated changes. | Touch only named industrial design plan/review/design files. |

Audit verdict:

```text
PASS
```

Reason: the plan changes the execution mechanism and immediately applies it to the named frontier
rather than stopping at plan prose.

## Evidence Contract

Scientific/engineering question:

Can the industrial design governance force diagnostics to control execution and use that control
to turn the current PATH-A implementation-spec frontier into a builder-actionable supplement?

Baseline/comparator:

Current accepted MVP-spec thesis repair and its remaining implementation-spec-frontier weaknesses:

- no invariant table / enum vocabulary / error-result payload shapes;
- no worked end-to-end defect example;
- persistence lacks versioning/linkage rules;
- no first-sprint module/test ownership.

Primary pass/fail criterion:

Governance now forces each diagnostic into pass/block/repair-same-unit behavior, and the PATH-A
builder supplement clears its own veto diagnostics before thesis integration.

Veto diagnostics:

- no unit-level contract;
- no binary veto diagnostics;
- no same-unit repair loop;
- diagnostic remains narrative commentary;
- advancement allowed with unresolved veto;
- no golden-path defect example;
- no state invariants/status transitions;
- no API payload/result examples;
- no failure cases;
- no first-sprint module/test decomposition;
- implementation readiness claimed.

Explanatory diagnostics only:

- file count;
- page count;
- word count;
- review count.

Non-claims even if the run passes:

- no Phase 7 acceptance;
- no monograph completion;
- no BGS correctness;
- no corrected-model status;
- no implementation readiness;
- no production readiness;
- no claim that PATH-A has been built or tested in code.

Artifact paths preserving result:

```text
docs/plans/ai_postdoc_industrial_design_diagnostic_bound_execution_gate_plan_2026-05-26.md
docs/plans/ai_postdoc_industrial_design_master_program_v2_closed_loop_product_design_2026-05-25.md
docs/plans/ai_postdoc_industrial_design_v2_phase_09_post_acceptance_mvp_spec_extraction_2026-05-25.md
docs/plans/ai_postdoc_industrial_design_v2_phase_10_diagnostic_bound_path_a_builder_supplement_2026-05-26.md
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/path_a_builder_execution_supplement.md
docs/AIpostdoc/reviews/closed_loop_industrial_design_2026_05_26/
```

## Execution Plan

### Part A: Review This Plan

Create a review prompt:

```text
docs/AIpostdoc/reviews/closed_loop_industrial_design_2026_05_26/diagnostic_bound_execution_gate_plan_review_prompt.md
```

Review target:

```text
diagnostic_bound_execution_gate_plan_review
```

The review must ask whether this plan genuinely changes execution behavior rather than adding
review prose.

### Part B: Patch Governance

Patch:

```text
docs/plans/ai_postdoc_industrial_design_master_program_v2_closed_loop_product_design_2026-05-25.md
docs/plans/ai_postdoc_industrial_design_v2_phase_09_post_acceptance_mvp_spec_extraction_2026-05-25.md
```

Create:

```text
docs/plans/ai_postdoc_industrial_design_v2_phase_10_diagnostic_bound_path_a_builder_supplement_2026-05-26.md
```

The patch must define the Diagnostic-Bound Execution Gate:

```text
unit contract -> execute one unit -> diagnostic -> same-unit repair -> rerun diagnostic -> integrate only on PASS
```

Create governance review prompt/result under:

```text
docs/AIpostdoc/reviews/closed_loop_industrial_design_2026_05_26/
```

The governance review must verify that advancement state is encoded in the patched governance
artifacts themselves, not only described in this plan. In particular, it must check that Phase 10
is mandatory after the current implementation-spec-frontier weaknesses and that the master program
forbids any final thesis-review state before supplement acceptance.

### Part C: Execute Phase 10 Supplement

Create:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/path_a_builder_execution_supplement.md
```

The supplement must include six diagnostic-bound units:

1. golden-path defect example;
2. core object invariants/status transitions;
3. API payload/result/failure cases;
4. persistence/versioning/linkage;
5. first-sprint module/test decomposition;
6. thesis integration unit.

Each section must include:

- unit contract;
- required artifact section;
- veto diagnostics;
- same-unit repair rule;
- actual diagnostic result, exactly one of `PASS`, `BLOCK_WITH_SAME_UNIT_REPAIR`, or
  `TRUE_BLOCKER_NO_SAFE_LOCAL_REPAIR`;
- pass condition;
- non-claims.

Artifact-level completion semantics:

- A Phase 10 unit may not be marked complete with placeholder language such as `pending`,
  `diagnostic to run`, `repair later`, or `veto remains`.
- If the first diagnostic blocks, the same artifact section must record the blocked fields, the
  same-unit repair, and the rerun diagnostic.
- A unit may advance only after its rerun diagnostic records `PASS`.
- `TRUE_BLOCKER_NO_SAFE_LOCAL_REPAIR` stops the supplement and preserves the minimal unblocker; it
  does not permit thesis integration.
- Creating a section is not execution. Execution means the section contains the required evidence
  and an actual verdict.

Supplement acceptance condition:

```text
ALL_SIX_PHASE_10_UNITS_PASS
```

The PATH-A supplement review must return `BLOCK` unless all six units individually record `PASS`
inside the supplement artifact.

## One-To-One Frontier Binding

| current implementation-spec-frontier weakness | required Phase 10 unit | unit-level acceptance evidence |
| --- | --- | --- |
| No worked end-to-end defect row from intake through veto, repair, review routing, and frontier persistence. | Unit 1: Golden-path defect example | Exact ObjectiveContract, incomplete DefectResponse, diagnostic BLOCK, same-row repair, diagnostic PASS, ReviewEvent, FrontierItem, and saved paths. |
| Schemas lack invariant table and enum vocabulary. | Unit 2: Core object invariants/status transitions | Invariants for ObjectiveContract, DefectResponse, ReviewEvent, FrontierItem, SurfaceSpec, MvpTicket; status enums; forbidden transitions. |
| Schemas lack error/result payload shapes. | Unit 3: API payload/result/failure cases | Passing and failing payload/result examples for admit_task, add_defect, evaluate_step, repair_defect, route_review, record_frontier. |
| No negative cases for the API/CLI beyond prose description. | Unit 3: API payload/result/failure cases | At least one failing example per API and explicit StepVerdict or error payload. |
| Persistence lacks migration/versioning and record-linkage rules. | Unit 4: Persistence/versioning/linkage | JSON layout, version field, append-only event log, record IDs, cross-object linkage, resume behavior. |
| PATH-A ticketing stops short of first-sprint file/module/test ownership. | Unit 5: First-sprint module/test decomposition | Proposed module/file layout, tests for EVAL-01 through EVAL-07, owner component, acceptance criterion, non-MVP exclusions. |
| Thesis integration could summarize weaker content than the supplement. | Unit 6: Thesis integration unit | Exact builder insertion plan, required body sections, no-appendix scan, non-implementation-readiness wording. |

### Part D: Review Supplement And Integrate Thesis

Create and run:

```text
path_a_builder_execution_supplement_review
```

If accepted, edit only:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/build_thesis_monograph.py
```

Regenerate TeX/PDF and run local diagnostics. Then create and run:

```text
thesis_level_product_proposal_after_path_a_builder_supplement_review
```

If any review blocks, write a repair memo and preserve the same-unit next frontier.

Same-unit repair memo location:

If a Phase 10 unit blocks and the repair cannot be completed immediately, write the repair memo in:

```text
docs/AIpostdoc/reviews/closed_loop_industrial_design_2026_05_26/path_a_builder_execution_supplement_repair_memo.md
```

The memo must name the unit, veto diagnostic, same-unit repair target, minimal unblocker, and
reason no safe local repair was completed in the current pass. External commentary does not close
the unit.
