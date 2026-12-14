# P2 Subplan: Scientific Recipe And Adapters

Status: `PENDING_P1`

## Objective

Implement the versioned paper metadata/research recipe contract and real,
target-neutral adapters for corpus, research evidence, runtime, validation,
candidate ranking, and report/package production.

## Entry Conditions

- P1 passes;
- existing event/artifact store remains the restart/provenance substrate;
- arbitrary shell execution is forbidden.

## Required Artifacts

- recipe schema/parser and validation;
- manifest plugin and adapter implementations;
- generic JSON check/veto engine;
- bounded argv runtime with timeout and environment capture;
- candidate-ranking and report/PDF/package adapters;
- focused contract/adapter tests;
- `results/P2_result.md`.

## Checks And Review

- malformed paths, hashes, schemas, commands, checks, candidates, and report
  contracts fail closed;
- every accepted stage produces at least one provenance-bound artifact;
- runtime uses argv without a shell, records CPU policy, and never blind-retries
  an indeterminate non-idempotent command;
- core modules contain no HP, BGS, Born, Hansen, or Aguiar branches;
- material architecture review after implementation.

## Evidence Contract

Primary pass: a synthetic local recipe produces substantive fresh artifacts at
all nine stages using production adapters. Fake/reviewed adapters and protocol
conformance do not pass this phase.

## Forbidden Claims And Actions

- no unseen-paper or scientific-validity claim;
- no network, install, model execution, or external command beyond bounded
  locally authored test fixtures;
- no command string interpreted by a shell;
- no paper-specific branch in generic code.

## Handoff

P3 receives stable recipe/adapters plus exact rehydration requirements. Fixable
schema or implementation defects remain in the repair loop. Stop if safe local
runtime cannot be expressed without materially expanding authority.
