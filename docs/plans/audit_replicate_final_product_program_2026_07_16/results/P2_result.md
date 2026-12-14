# P2 Result: Scientific Recipe And Adapters

Date: 2026-07-16  
Status: `PASS_PRODUCTION_ADAPTER_MECHANISM`

## Decision

Accept the versioned manifest-recipe contract and production adapter set for
intake, corpus, foundation, candidates, bounded local runtime/no-run,
JSON-pointer veto validation, candidate ranking, reader report/PDF, code
package, and close.

## Material Repair

The first runtime test produced identical empty stdout/stderr bytes with
different roles. The content-only artifact ID collided and correctly exposed a
store design defect. Artifact identity now hashes content plus role, producer,
inputs, evidence class, validators, and claim metadata; the separate SHA-256
continues to bind bytes. Identical content with distinct scientific roles is
now representable, while replay of the same artifact metadata remains
idempotent.

## Evidence

- strict paper and recipe parsing with source/artifact hashes and path
  containment;
- only hash-bound `locally_authored` Python commands may execute, with argv,
  timeout, CPU hiding, declared outputs, stdout/stderr, and no shell;
- public/third-party code must use a no-run route in this product path;
- accepted stages cannot be artifact-empty;
- validation vetoes block before reconstruction ranking;
- reports preserve evidence classes and nonclaims.

## Checks

- manifest production tests plus core/restart/architecture: included in P3
  combined gate, `36 passed`;
- compile and diff hygiene: passed.

## Decision Table

| Field | Result |
| --- | --- |
| Decision | production recipe/adapters accepted for unseen-paper testing |
| Primary criterion | passed on synthetic fresh computation |
| Veto status | path/hash/trust/runtime/veto/replay checks passed |
| Main uncertainty | real-paper usability not yet established |
| Next action | prove CLI bootstrap, rehydration, and real-stage restart |
| Not concluded | unseen-paper capability, scientific correctness, mission closure |

## Handoff

P3 receives stable production interfaces. Controller gaps remain open/partial
until the HP behavioral proof.
