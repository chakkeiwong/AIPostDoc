# AI Junior PI Local Controller Build-Spec Index

Date: 2026-06-19

## Frontier

`FRESH_HBP_BASELINE_AUTHORIZATION_OR_LOCAL_CONTROLLER_BUILD_SPEC_INDEX`

This plan executes master-program row `0.859CS28` on the safe local-only branch. Fresh HBP
baselines require explicit external-model authorization, so the default action is to create a
compact build-spec index from existing local code, tests, packages, and proposal sections.

## Question

Can a builder or skeptical reviewer see the first controller implementation path without reading
the entire proposal, the entire packet index, and every proof-ladder artifact?

## Skeptical Audit

Material risks:

- Index-as-ledger risk: the file could become another artifact list with no product purpose.
- Overclaim risk: an index can make scattered local spikes look like a product architecture.
- Missing-build-risk: if the index does not name missing production components, it becomes
  propaganda rather than a builder aid.
- Scope risk: do not introduce new code/runtime/model-file work in this step.

Audit result: proceed with one compact human-readable index. It must map current pieces to
builder questions: what command exists, what state exists, what validator enforces, what tests
cover, where the proposal explains it, and what remains missing.

## Evidence Contract

- Primary question: does the build-spec index make the current implementation path inspectable?
- Comparator: scattered code/tests/packages/proposal references before the index.
- Pass criterion:
  - one compact index exists under the proposal evidence directory;
  - it maps command surfaces, lifecycle files, validators, fixtures, tests, proposal sections, and
    missing production components;
  - it includes explicit non-claims and next build choices;
  - focused tests still pass.
- Veto diagnostics:
  - index claims product capability, benchmark completion, or implementation readiness;
  - index hides missing production components;
  - index is too long or table-heavy to serve a busy reader.
- Non-claims: no fresh HBP baseline run, no external-agent execution, no real-agent benchmark, no
  held-out result, no product capability, no implementation readiness, no benchmark completion, no
  AI Junior PI win.
- Preservation artifacts: build-spec index, review/close records, focused test output, and master
  row update.

## Planned Actions

1. Create a compact controller build-spec index.
2. Check referenced code/tests/packages/proposal sections exist.
3. Run focused tests.
4. Write review/close records and update the master program.
