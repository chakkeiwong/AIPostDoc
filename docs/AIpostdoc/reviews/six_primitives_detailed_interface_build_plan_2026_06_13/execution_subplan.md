# Six-Primitives Detailed Interface And Agent-Building Plan

Date: 2026-06-13

Master-plan row:

```text
0.859AX
```

Selected frontier:

```text
SEPARATELY_REVIEWED_IMPLEMENTATION_PRECONDITION_PLAN
```

## Objective

Write the next Russian-doll layer for the AI-Postdoc Workbench product design: a concrete,
human-readable building plan for the six primitives. The artifact should let a skeptical PI or
future builder see the interface, usage, state, failure behavior, and first implementation path for
each function without reading a dry schema dump.

## Skeptical Plan Audit

Potential wrong baseline:

```text
Mistake: treat the previous build-substance pack as already enough.
Repair: this pass must add deeper interface and agent-building detail, not merely restate the six
primitive summaries.
```

Potential proxy metric:

```text
Mistake: count fields, APIs, or tables as product substance.
Repair: every primitive needs a human usage scene, visible interface, state transition, failure
story, and builder sequence.
```

Hidden assumption:

```text
Mistake: imply that proposed schemas, validators, or commands already exist.
Repair: label every interface as proposed design and avoid code-existence, test-pass, or sprint
approval claims.
```

Environment mismatch:

```text
Mistake: drift into BGS runtime/model-file work or platform implementation.
Repair: document-design only; no `.mod`, YAML, runtime, or code artifact creation.
```

Artifact-answer test:

```text
The final packet answers: "What would an agent actually see and do for each Workbench primitive,
and how would a builder build the first honest slice?"
```

Audit verdict:

```text
PASS_TO_EXECUTE_DESIGN_ONLY
```

## Work Items

1. Create `artifact_pack/detailed_interface_build_plan.md`.
2. Cover all six primitives:
   - Contract Register.
   - Decision Boundary and Claim Gate.
   - Durable State and Handoff Ledger.
   - Drift / Blocker Analyzer and Safe Repair Loop.
   - Human Decision Inbox.
   - Evaluation and Negative-Control Fixture Support.
3. For each primitive, include:
   - user-facing purpose;
   - operator interface;
   - agent-facing contract;
   - input and output objects;
   - state transition;
   - failure modes and repair behavior;
   - first build sequence;
   - first acceptance test;
   - self-contained usage example.
4. Include a cross-primitive first-slice sequence and explicit non-MVP boundary.
5. Run focused local checks.
6. Run local common-sense review for readability and substance.
7. Ask Claude for read-only review when available.
8. Apply bounded repairs if needed.
9. Close 0.859AX with next-frontier options.

## Stop Conditions

Stop for human direction if the pass would authorize code implementation, platform build,
scientific/BGS direction, runtime/model-file work, external publication claims, or funding/panel
readiness claims.

## Non-Claims

This subplan does not certify product capability, implementation readiness, production readiness,
proposal acceptance, funding readiness, thesis progress, BGS correctness, runtime/model-file
authorization, `.mod`/YAML authorization, or unsupervised autonomy.
