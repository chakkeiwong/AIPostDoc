# T1 Structural Refactor Subplan

## Objective

Create a small `dynaremcp.audit` package containing generic domain, artifact,
event-store, workflow, and adapter contracts. Keep
`dynaremcp.audit_replicate` as a compatibility facade during migration. Do not
rewrite historical BGS behavior in this phase.

The refactor has eight non-optional parts:

1. `domain`: typed stages, outcomes, artifacts, evidence classes, and nonclaims;
2. `contracts`: evidence/default/assumption and adapter result contracts;
3. `store`: compact manifest, event log, materialized state, and artifact index;
4. `workflow`: target-neutral transition and gate interfaces;
5. `adapters`: corpus, research, runtime, and reviewed-package protocols;
6. `cases`: plugin registry boundary, with no case imports in the core;
7. `compatibility`: legacy public functions remain importable during migration;
8. `architecture enforcement`: tests reject case names, reverse imports, and
   direct legacy-core coupling.

## Entry Conditions

- Audit-Replicate mission validator accepts.
- Worktree changes outside this lane are present and preserved.
- Legacy import and focused CLI tests identify the compatibility surface.

## Required Artifacts

- `src/dynaremcp/audit/` package with no paper-specific imports;
- modules covering all eight refactor parts above;
- compatibility import tests;
- architecture boundary test or scanner;
- this subplan and `results/T1_result.md`.

## Checks And Reviews

- import `dynaremcp.audit` from a clean `PYTHONPATH=src` process;
- run focused Audit-Replicate CLI and quarantine tests;
- scan generic package text for `BGS`, `Aguiar`, `Gopinath`, `Born`, and
  `Pfeifer` identifiers;
- run `git diff --check`.

## Evidence Contract

The package boundary is real if generic types and persistence interfaces import
without importing the legacy controller, and existing public commands continue
to import through the facade.

## Forbidden Claims/Actions

- no claim of generic scientific execution;
- no deletion of `audit_replicate.py`;
- no changes to AI Junior PI or historical result artifacts;
- no new model/runtime launch.

## Handoff

T2 may begin when the package imports, legacy focused tests pass, and the core
contains no case-specific names.

## Stop Conditions

Stop if compatibility requires importing generic code back into the legacy
implementation in a cycle, or if another lane modifies the touched files.
