# T7 Legacy Isolation Subplan

## Objective

Move BGS-specific behavior behind a legacy case adapter and make the public
legacy module a compatibility facade over stable APIs.

For this migration phase, "move" means the new generic workflow accesses BGS
only through a case plugin; it does not mean a risky mechanical relocation of
the validated 15,000-line historical implementation. The old public module
remains the stable legacy compatibility surface until all of its behavior has
independent replacement evidence.

## Entry Conditions

T6 generic close passes without paper-specific core logic.

## Required Artifacts

- BGS legacy adapter;
- facade parity tests;
- architecture scan;
- `results/T7_result.md`.

## Checks And Reviews

- all current BGS compatibility tests;
- no BGS identifiers in generic core;
- historical fixtures remain unchanged;
- no deletion before migration evidence.

## Evidence Contract

This phase establishes engineering compatibility only, not fresh BGS science.

## Forbidden Claims/Actions

Do not rewrite historical milestone records or promote BGS replay as fresh
replication.

## Handoff

T8 begins when BGS behavior is isolated and the facade contract is documented.

## Stop Conditions

Stop if compatibility requires preserving undocumented mutation of internal JSON
files rather than public behavior.
