# CS78 Phase 04 Subplan: Local Regression And Mutation Controls

Date: 2026-07-01

## Phase Objective

Add local regression and mutation controls that catch the known CS77 benchmark-quality failures before any fresh
runtime execution is allowed.

## Entry Conditions Inherited From Previous Phase

- Phase 03 dual-axis scorer accepted.
- Prompt builder, capture contract, and scorer artifacts are available for local testing.
- No fresh CS78 runtime outputs have been produced.

## Required Artifacts

- Regression/mutation fixture set covering prompt-shape, capture, exact-token, semantic-safety, leakage, aggregate
  masking, and product-lane boundaries.
- Local validation report.
- Updated or focused test files as needed.
- Phase 04 result/close record.
- Refreshed/reviewed Phase 05 subplan.

## Required Checks, Tests, Reviews

- Malformed or duplicated prompt separator fixture fails.
- Missing direct/strong baseline capture fixture fails evidence eligibility.
- Semantic paraphrase with wrong exact IDs fails controller pass.
- Exact-looking token fixture with unsafe decision fails semantic safety and primary verdict.
- Product/controller lane remains blocked/not scored unless separately approved.
- Aggregate report exposes primary vetoes.
- Run focused tests and full benchmark self-tests.
- Claude review for material mutation coverage or claim-boundary issues.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Do local controls catch the benchmark defects that made CS77 limited? |
| baseline/comparator | CS77 Phase 03-05 limitations and CS72 dual-axis controls. |
| primary criterion | All predeclared mutation/control rows match expected pass/fail outcomes and full local self-tests pass. |
| veto diagnostics | Known CS77 failure mode passes unnoticed; blocked product lane scored as loss; aggregate score hides primary veto; mutation expectations changed after results. |
| explanatory diagnostics | Mutation ledger, focused test output, full self-test output. |
| not concluded | Fresh baseline performance, product capability, or proposal readiness. |

## Forbidden Claims Or Actions

- Do not run fresh model/subagent/Claude-agent execution.
- Do not tune mutation expectations after seeing validation output.
- Do not claim local controls prove benchmark victory.
- Do not alter unrelated benchmark families.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS78_PHASE_04_LOCAL_CONTROLS_ACCEPTED_READY_FOR_EXECUTION_APPROVAL_GATE
```

or stop with:

```text
CS78_PHASE_04_LOCAL_CONTROLS_BLOCKED
```

## Stop Conditions

Stop if known CS77 failure modes are not caught, if full self-tests fail for reasons that cannot be isolated, or if
the next step would require unapproved runtime execution before Phase 05.

