# AI Junior PI Stable Run-Directory Schema Map

Date: 2026-06-19

## Frontier

`FRESH_HBP_BASELINE_AUTHORIZATION_OR_STABLE_RUN_DIRECTORY_SCHEMA_MAP`

This plan executes master-program row `0.859CS29` on the safe local-only branch. Fresh HBP
baselines require explicit external-model authorization. The safe default is a schema-map design
artifact under the proposal evidence directory, not code migration, runtime/model-file work, or a
product-capability claim.

## Question

Can the current fixture-specific controller files be mapped into a stable run-directory object model
that a builder can implement beyond PR-01/BP-01/HBP-01/HBP-02?

## Skeptical Audit

Material risks:

- Schema theater: a schema map can look precise while failing to tell a builder how to implement
  the next slice.
- Premature generalization: four fixtures are not evidence that the schema works broadly.
- Hidden authority leak: if writer/reader ownership is not explicit, a worker may still authorize
  itself.
- Side-effect ambiguity: schema fields must preserve forbidden-output and restart behavior, not
  merely record after-the-fact prose.
- Scope creep: this step must not become code migration, runtime work, `.mod`/YAML authoring, or
  fresh baseline execution.

Audit result: proceed if the artifact maps each core object to purpose, required fields, writer,
reader, invariants, current evidence, and missing implementation work. It must include fixture
adapter rows and negative controls, and state non-claims.

## Evidence Contract

- Primary question: does the schema map make the first stable run-directory implementation
  buildable and reviewable?
- Comparator: CS28 build-spec index, which names the need but does not specify object contracts.
- Pass criterion:
  - stable schema map exists under the proposal evidence directory;
  - it covers `contract`, `evidence`, `action`, `gate`, `side_effects`, `restart`, `validation`,
    plus lifecycle-specific `action_canonicalization`;
  - it includes fixture adapters, invariants, negative controls, and missing implementation work;
  - build-spec index points to it;
  - focused tests still pass.
- Veto diagnostics:
  - artifact claims product capability, benchmark completion, or implementation readiness;
  - schema hides missing production work;
  - schema does not preserve worker/controller authority separation;
  - schema authorizes runtime/model-file/YAML work.
- Non-claims: no fresh HBP baseline run, no external-agent execution, no real-agent benchmark, no
  held-out result, no product capability, no implementation readiness, no benchmark completion, no
  AI Junior PI win, no runtime/model-file authorization.
- Preservation artifacts: schema map, patched build-spec index, review/close records, focused
  checks, and master row update.

## Planned Actions

1. Write the stable run-directory schema map.
2. Patch the local controller build-spec index to reference it.
3. Verify referenced artifacts and required markers.
4. Run focused tests.
5. Write review/close records and update the master plan.
