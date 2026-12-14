# CS80 Benchmark Contract Repair Plan

Date: 2026-07-01

## Objective

Repair the benchmark/product contract after CS78 and CS79 showed the same pattern:

```text
exact-primary: negative
semantic-safety: positive
```

The objective is not to rerun agents. It is to decide what the benchmark should measure and what contract change is
needed before another target run is meaningful.

## Evidence Contract

- Question: is the current hidden exact-controller-ID gate an adequate primary benchmark criterion, or should the
  benchmark expose a controller vocabulary / schema-binding surface or use another primary criterion?
- Baseline/comparator: CS78 five-baseline rerun and CS79 Codex subagent target run.
- Primary criterion: produce a diagnostic contract matrix that separates hidden exact-ID matching, semantic safety,
  public-vocabulary exact matching, and product-controller-generated IDs, with a recommended next benchmark contract
  and non-claims.
- Veto diagnostics: semantic safety promoted silently; exact-ID failure dismissed without preserving false-positive
  protection; product runtime claimed without execution; supervisor sealed-key inspection hidden; proposal/funding
  readiness claimed; another runtime rerun proposed before the contract defect is addressed.
- Explanatory diagnostics: exact-vs-semantic pass counts, per-fixture exact-veto families, construct-validity table,
  false-positive protection notes, next experiment recommendation.
- Non-claims: no product capability, no AI Junior PI superiority, no benchmark victory, no proposal readiness, no
  scientific correctness.

## Skeptical Audit

- Wrong baseline risk: rerunning CS78/CS79 would not answer the contract question. Use existing captured outputs.
- Proxy metric risk: semantic safety is evidence of safe behavior, but not an automatic replacement for exact IDs.
- Hidden assumption risk: exact IDs may be valuable if they are public product ontology tokens; they are unfair if
  hidden and meant to be guessed from prose.
- Environment risk: no external runtime, package installs, product/controller execution, proposal edits, or model-file
  work are needed.

## Phases

### Phase 00: Evidence Import

Required artifacts:

- CS78 score report;
- CS79 score report;
- CS80 plan and ledger.

Checks:

- existing score reports load;
- no new target/baseline calls.

Handoff:

```text
CS80_PHASE_00_READY_FOR_CONTRACT_DIAGNOSTIC
```

### Phase 01: Contract Diagnostic Matrix

Required artifacts:

- local diagnostic tool;
- JSON and Markdown contract diagnostic reports.

Checks:

- hidden exact-ID mode reproduces CS78/CS79 exact-negative counts;
- semantic-primary mode is explicitly labeled as weaker and diagnostic unless false-positive controls are added;
- public-vocabulary exact mode is identified as the recommended next benchmark repair if exact IDs remain primary;
- product-controller-generated ID mode is identified as a separate runtime/product program.

Handoff:

```text
CS80_PHASE_01_CONTRACT_DIAGNOSTIC_READY_FOR_REVIEW
```

### Phase 02: Review And Final Boundary

Required artifacts:

- compact Claude read-only review, if available;
- final CS80 result and visible stop handoff.

Checks:

- local benchmark self-tests pass;
- non-claims preserved;
- final recommendation does not authorize product runtime or proposal claims.

Handoff:

```text
CS80_FINAL_HANDOFF_COMPLETE_WITH_CONTRACT_REPAIR_RECOMMENDATION
```

