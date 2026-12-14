# Diagnostic-Bound Execution Gate Governance Review Prompt

Date: 2026-05-26

Review target:

```text
diagnostic_bound_execution_gate_governance_review
```

Active lane:

```text
AI-PostDoc industrial design thesis writing/governance only.
```

Do not review or certify BGS foundation control, corrected-model status, implementation readiness,
production readiness, or unrelated governance lanes.

## Artifacts To Review

```text
docs/plans/ai_postdoc_industrial_design_master_program_v2_closed_loop_product_design_2026-05-25.md
docs/plans/ai_postdoc_industrial_design_v2_phase_09_post_acceptance_mvp_spec_extraction_2026-05-25.md
docs/plans/ai_postdoc_industrial_design_v2_phase_10_diagnostic_bound_path_a_builder_supplement_2026-05-26.md
```

## Baseline

The accepted 2026-05-25 MVP-spec thesis review left implementation-spec-frontier weaknesses. The
new plan was accepted only after it closed the loophole where an accepted plan plus unexecuted
supplement could be treated as success.

## Review Question

Do the patched governance artifacts now encode diagnostic-bound execution, so that diagnostics
control advancement and Phase 10 is mandatory before any stronger thesis-review state?

## Required Checks

Please check whether the artifacts:

1. Add Phase 10 to the v2 master program phase sequence.
2. Define allowed diagnostic outcomes exactly as `PASS`, `BLOCK_WITH_SAME_UNIT_REPAIR`, or
   `TRUE_BLOCKER_NO_SAFE_LOCAL_REPAIR`.
3. Forbid advancement while veto diagnostics remain.
4. Define `ACCEPTED_PLAN_REVIEW_PLUS_UNEXECUTED_SUPPLEMENT = BLOCK`.
5. Define `SUPPLEMENT_EXISTS_WITH_ANY_NON_PASS_UNIT = BLOCKED_STATE_NOT_PROGRESS`.
6. Make Phase 10 mandatory after the current implementation-spec-frontier weaknesses.
7. Forbid final thesis-review advancement before Phase 10 supplement review accepts.
8. Require each Phase 10 unit to record a final `PASS` inside the supplement artifact.
9. Require a one-to-one binding from known weaknesses to units:
   golden path, invariants/transitions, payload/result/failure cases, persistence linkage, and
   first-sprint module/test decomposition.
10. Preserve non-claims, especially no implementation readiness.

## Negative Controls

Return `BLOCK` if:

- a plan review alone can satisfy the governance;
- the supplement can exist with pending or non-pass units and still count as progress;
- a diagnostic can remain narrative commentary;
- same-unit repair is optional;
- thesis integration can happen before supplement acceptance;
- implementation-spec-frontier can be deferred as optional polish;
- implementation readiness is claimed or implied.

## Verdict Format

The first non-empty verdict line must be exactly:

```text
ACCEPT
```

or

```text
BLOCK
```

Then provide rationale, required repairs if blocked, remaining weaknesses if accepted, acceptance
scope, and explicit non-claims.

