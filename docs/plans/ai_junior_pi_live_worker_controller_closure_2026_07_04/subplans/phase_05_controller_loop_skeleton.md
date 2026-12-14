# Phase 05 Subplan: Controller Loop Skeleton

## Phase Objective

Build or specify the minimal visible controller-loop skeleton around assignment, worker output capture, gate
decision, restart packet, and next-action queue. If implementation is blocked, write a design-only
blocker that cannot pass as a controller-loop skeleton.

## Entry Conditions Inherited From Previous Phase

- Finalization protocol is accepted.
- Wrapper CLI and validation remain passing.
- Live-worker evidence is accepted or explicitly blocked with a reason.

## Required Artifacts

- Controller-loop state schema.
- Minimal loop skeleton code and schema, or a design-only blocker if code is not feasible in scope.
- Loop-state example using the accepted wrapper run tree.
- Validation/check result.
- Phase result / close record.

## Required Checks / Tests / Reviews

- If code is added, run focused tests.
- Validate loop state points to wrapper artifacts and non-claims.
- Review for product-boundary safety.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the wrapper be placed inside a minimal visible controller-loop state without claiming product readiness? |
| Baseline/comparator | Accepted wrapper run tree and finalization protocol. |
| Primary criterion | Executable/local skeleton code plus state schema records assignment, output, capture, gate, restart, and next safe action with no worker authority leakage. A design-only package is allowed only as a blocker/handoff, not a passed skeleton. |
| Veto diagnostics | Loop skips wrapper validation, treats worker as authority, creates forbidden artifacts, or implies autonomous product readiness. |
| Explanatory diagnostics | Example loop ledger and state transitions. |
| Not concluded | No sustained autonomy or full product UI. |
| Artifact | Loop skeleton package and result. |

## Forbidden Claims / Actions

- Do not claim unsupervised autonomy.
- Do not treat a design-only document as a passed controller-loop skeleton.
- Do not launch repeated workers unless explicitly approved.
- Do not create a product UI unless a separate product phase authorizes it.
- This is not product capability, not benchmark completion, and not runtime/model-file authorization.
- Approval is required for any live repeated-worker execution beyond local skeleton artifacts.

## Exact Next-Phase Handoff Conditions

- Loop skeleton accepted with code/schema/checks, or blocker written as design-only.
- Phase 06 can state benchmark/product boundary.

## Stop Conditions

- Stop if implementation would require broad refactor or new dependencies.
- Stop if loop needs live worker execution beyond approved scope.
- Stop if the loop skeleton implies runtime/model-file execution or benchmark/product readiness.

## End-Of-Phase Procedure

1. run the required local checks;
2. write a phase result / close record;
3. draft or refresh the next subplan;
4. review the next subplan for consistency, correctness, feasibility, artifact coverage, and boundary safety.

## Local Review / Repair Loop

Patch schema/design/code defects and rerun focused checks. Keep scope to a visible skeleton.

## Skeptical Plan Audit

Loop skeleton acceptance is engineering structure, not product capability.
